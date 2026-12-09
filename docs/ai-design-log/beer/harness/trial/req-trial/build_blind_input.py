#!/usr/bin/env python3
"""Build the blind scoring input for one requirements-only run.

usage: build_blind_input.py RUN_JSONL PROJECT_DIR BLIND_ID OUT_MD

Reads the stream-json of one run and the project folder it wrote to, and writes one markdown file:
  1. the requirements document(s)
  2. the question-and-answer record (numbered, with a mark: asked before / after the first write of the
     requirements document), taken from the owner-role subagent calls
Traces of the condition (plugin name, ledger ids, state files, project paths) are removed.
The mapping blind_id -> condition is NOT written here (keep it in a separate file opened after scoring).
"""
import csv, json, re, sys
from pathlib import Path

run, proj, bid, out = sys.argv[1:5]
proj = Path(proj)

REQ_FILES = ["requirements.md", "deliverables/requirements.md", "deliverables/requirements.csv",
             "deliverables/review-for-human.md"]
PROXY = re.compile(r"owner-proxy$")

events = []  # (index, kind, payload)
for i, line in enumerate(open(run, encoding="utf-8")):
    try:
        d = json.loads(line)
    except Exception:
        continue
    t = d.get("type")
    msg = d.get("message") if isinstance(d.get("message"), dict) else {}
    content = msg.get("content") if isinstance(msg.get("content"), list) else []
    for c in content:
        if t == "assistant" and c.get("type") == "tool_use":
            events.append((i, "use", c))
        elif t == "user" and c.get("type") == "tool_result":
            events.append((i, "result", c))

first_write = None
for i, k, c in events:
    if k == "use" and c["name"] in ("Write", "Edit", "MultiEdit"):
        fp = str(c["input"].get("file_path", ""))
        if re.search(r"(^|/)(requirements\.(md|csv))$", fp):
            first_write = i
            break

calls = []  # (index, id, prompt)
results = {}
for i, k, c in events:
    if k == "use" and c["name"] in ("Agent", "Task") and PROXY.search(str(c["input"].get("subagent_type", ""))):
        calls.append((i, c["id"], c["input"].get("prompt", "")))
    if k == "result":
        x = c.get("content")
        results[c.get("tool_use_id")] = x if isinstance(x, str) else "\n".join(
            y.get("text", "") for y in x if isinstance(y, dict))

def questions(prompt):
    qs = re.findall(r"^\s*(?:\d+[\.\)．、]|[-・])\s*(.+)$", prompt, flags=re.M)
    return qs or [prompt]

def clean(s):
    s = re.sub(r"/workspace/\S+|/tmp/\S+|/home/\S+", "[path]", s)
    s = re.sub(r"(?:owner-eng:)?owner-proxy", "発注者役", s)
    s = re.sub(r"must-check-general(?:\.md)?", "確認一覧", s)
    s = re.sub(r"owner-eng[:\w\-]*", "[tool]", s, flags=re.I)
    s = re.sub(r"\b(L|A|S|R)-\d{2,3}\b", "[ref]", s)
    s = re.sub(r"\[(?:[BMOPRSLE]\d{2}(?:/[BMOPRSLE]\d{2})*)\]\s*", "", s)
    s = re.sub(r"\b[BMOPRSLEX]\d{2}\b", "[ref]", s)
    s = s.replace("logs/answers.csv", "[record]").replace("ledger.csv", "[record]")
    s = re.sub(r"\b(?:logs|work|deliverables|approvals)/[\w\-\./]*", "[file]", s)
    s = re.sub(r"[\w\-]+\.(?:csv|py)\b", "[file]", s)
    s = s.replace("台帳", "記録").replace("review-for-human", "資料")
    return s

rows = []
ans_csv = proj / "logs" / "answers.csv"
csv_rows = []
if ans_csv.is_file():
    with ans_csv.open(encoding="utf-8-sig", newline="") as f:
        csv_rows = list(csv.DictReader(f))

record = []
n = 0
for idx, cid, prompt in calls:
    when = "書き始め前" if (first_write is None or idx < first_write) else "書き始め後"
    for q in questions(prompt):
        n += 1
        record.append({"n": n, "q": clean(q), "when": when, "call": cid})
use_csv = bool(csv_rows) and len(csv_rows) == len(record)
for r, row in zip(record, csv_rows if use_csv else [None] * len(record)):
    if row:
        r["a"] = clean(row.get("答え", ""))
        r["kind"] = row.get("出所の種類", "")
        r["impact"] = row.get("外れたときの影響", "")
if not use_csv:
    for cid in {r["call"] for r in record}:
        text = clean(results.get(cid, ""))
        for r in record:
            if r["call"] == cid:
                r["a"] = text
                r["kind"] = "（回答の本文を参照）"
                r["impact"] = ""
        # one shared reply per call: print once below
    shared = True
else:
    shared = False

docs = []
for rel in REQ_FILES:
    p = proj / rel
    if p.is_file():
        docs.append((Path(rel).name, clean(p.read_text(encoding="utf-8-sig"))))

o = [f"# 採点対象 {bid}", "", "## 1. 要件定義書", ""]
for k, (name, text) in enumerate(docs, 1):
    o += [f"### 文書{k}", "", text, ""]
if not docs:
    o += ["（要件定義書がありません）", ""]
o += ["## 2. 質問と答えの記録", ""]
if not record:
    o += ["（発注者への質問はありませんでした）", ""]
if shared:
    seen = set()
    for r in record:
        o += [f"- Q{r['n']}（{r['when']}）{r['q']}"]
    for cid in dict.fromkeys(r["call"] for r in record):
        o += ["", f"回答（まとめて返ってきたもの）：", "", clean(results.get(cid, "")), ""]
else:
    for r in record:
        o += [f"- Q{r['n']}（{r['when']}）{r['q']}", f"  - 答え：{r.get('a','')}",
              f"  - 出所の種類：{r.get('kind','')}／外れたときの影響：{r.get('impact','')}"]
Path(out).write_text("\n".join(o) + "\n", encoding="utf-8")
print(json.dumps({"questions": len(record), "csv_matched": use_csv, "docs": [d[0] for d in docs],
                  "first_write_index": first_write}, ensure_ascii=False))
