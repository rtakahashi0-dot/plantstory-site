#!/usr/bin/env python3
"""PreToolUse guard used identically in all three arms of the requirements-only trial.
usage (from .claude/settings.json): python3 guard_ab.py CONFIG.json
CONFIG: {"allowed": [prefixes any agent may touch], "proxy_only": [prefixes only owner-proxy may touch],
         "deny_names": [substrings that are never allowed], "log": "path"}
Rules: file tools may only touch paths under "allowed" (or proxy_only for owner-proxy); Bash commands may not
mention absolute paths under /workspace, /home, /root, /tmp outside those, nor "../"; scoring/answer files and the
guard itself are never readable."""
import json, os, re, sys, time
from pathlib import Path

cfg = json.load(open(sys.argv[1], encoding="utf-8"))
data = json.load(sys.stdin)
tool = data.get("tool_name", "")
tin = data.get("tool_input") or {}
agent = str(data.get("agent_type") or "")
cwd = data.get("cwd") or os.getcwd()
is_proxy = "owner-proxy" in agent


def norm(s): return re.sub(r"/+", "/", str(s).replace("\\", "/"))


def strings(v):
    if isinstance(v, str): return [v]
    if isinstance(v, dict): return [s for x in v.values() for s in strings(x)]
    if isinstance(v, list): return [s for x in v for s in strings(x)]
    return []


def under(p, prefixes):
    try:
        q = Path(p)
        if not q.is_absolute(): q = Path(cwd) / q
        q = os.path.normpath(str(q))
    except Exception:
        return False
    return any(q == pr or q.startswith(pr.rstrip("/") + "/") for pr in prefixes)


def log(decision, reason=""):
    try:
        with open(cfg["log"], "a", encoding="utf-8") as f:
            f.write(json.dumps({"t": time.strftime("%H:%M:%S"), "tool": tool, "agent": agent, "decision": decision,
                                "reason": reason, "target": norm("|".join(strings(tin)))[:160]}, ensure_ascii=False) + "\n")
    except Exception:
        pass


def deny(reason):
    log("deny", reason)
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                             "permissionDecisionReason": reason}}, ensure_ascii=False))
    sys.exit(0)


allowed = [os.path.normpath(p) for p in cfg["allowed"]]
proxy_only = [os.path.normpath(p) for p in cfg["proxy_only"]]
ok_prefixes = allowed + (proxy_only if is_proxy else [])
blob = norm("\n".join(strings(tin)))
if tool in ("Write", "Edit", "MultiEdit", "NotebookEdit"):
    blob = norm(tin.get("file_path") or tin.get("notebook_path") or "")  # content may legitimately cite sources returned by the owner-proxy
lblob = blob.lower()

for n in cfg.get("deny_names", []):
    if n.lower() in lblob:
        deny("このファイルは試行の運営用で、見られません。")
if not is_proxy:
    for p in proxy_only + cfg.get("proxy_markers", []):
        if p.lower() in lblob or (Path(p).name and len(Path(p).name) > 6 and Path(p).name.lower() in lblob):
            deny("この資料は発注者役（owner-proxy）だけが読めます。発注者に聞きたいことは owner-proxy に渡してください。")

paths = []
if tool in ("Read", "Write", "Edit", "MultiEdit"):
    paths.append(tin.get("file_path", ""))
elif tool == "NotebookEdit":
    paths.append(tin.get("notebook_path", ""))
elif tool in ("Grep", "Glob"):
    if tin.get("path"): paths.append(tin["path"])
    pat = tin.get("pattern", "")
    if tool == "Glob" and pat.startswith("/"): paths.append(pat.split("*")[0].rstrip("/") or "/")
    if tool == "Glob" and ".." in pat: deny("上の階層は見られません。")
for p in paths:
    if p and not under(p, ok_prefixes + cfg.get("read_extra", []) if tool in ("Read", "Grep", "Glob") else ok_prefixes):
        deny("作業フォルダの外は見られません。")
if tool == "Bash":
    cmd = blob
    if re.search(r"(^|[\s'\"=(])\.\./|/\.\.(/|$|\s)", cmd):
        deny("上の階層は指定できません。")
    for m in re.finditer(r"(?<![\w.~-])(/(?:workspace|home|root|tmp|mnt|opt|srv|var|etc)(?:/[^\s'\";|&<>()]*)?)", cmd):
        if not under(m.group(1), ok_prefixes + cfg.get("read_extra", [])):
            deny("作業フォルダの外は指定できません。")
log("allow")
