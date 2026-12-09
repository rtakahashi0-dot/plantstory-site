#!/usr/bin/env python3
"""Resumable driver for the 15-run requirements-only trial. Safe to start again at any time (state is read from disk).
Batch k (k=1..5) = A-k, B-k, C-k run in parallel. After each run it is scored blind by a fresh scorer.
If a usage limit is hit, the affected run directory is renamed limit-* and the driver waits (wall-clock polling) until the reset time, then retries.
usage: driver.py [--batches 1-5] [--no-score]"""
import json, os, random, re, subprocess, sys, time, datetime, shutil
from pathlib import Path

T = Path("/workspace/owner-eng-harness-trial/req")
SRC = Path("/workspace/ai-design-log-beer/harness/trial/req-trial/arms")
RUNS = T / "runs"; SC = T / "scoring"
MAP = T / "blind-map.json"
LOG = T / "driver.log"
FIRST, LAST = 1, 5
for i, a in enumerate(sys.argv):
    if a == "--batches":
        FIRST, LAST = map(int, sys.argv[i + 1].split("-"))
NOSCORE = "--no-score" in sys.argv


def log(*a):
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(time.strftime("%m-%d %H:%M:%S ") + " ".join(map(str, a)) + "\n")


def blind_map():
    if MAP.exists():
        return json.load(open(MAP))
    names = [f"{a}-{k}" for a in "ABC" for k in range(1, 6)]
    ids = [f"R{n:02d}" for n in random.sample(range(10, 100), 15)]
    m = dict(zip(names, ids))
    json.dump(m, open(MAP, "w"))
    return m


def run_state(name):
    d = RUNS / name
    meta = d / "run.meta"
    if not meta.exists():
        return "none" if not d.exists() else "running"
    txt = (d / "run.jsonl").read_text(encoding="utf-8", errors="ignore") if (d / "run.jsonl").exists() else ""
    err = (d / "run.stderr").read_text(encoding="utf-8", errors="ignore") if (d / "run.stderr").exists() else ""
    if re.search(r"hit your (session|usage|weekly)? ?limit|usage limit reached|limit reached", txt[-6000:] + err, re.I) and not (d / "proj" / "requirements.md").exists() \
            and not (d / "proj" / "deliverables" / "requirements.md").exists():
        return "limit"
    return "done"


def reset_wait(name):
    d = RUNS / name
    txt = (d / "run.jsonl").read_text(encoding="utf-8", errors="ignore")[-6000:] + (d / "run.stderr").read_text(encoding="utf-8", errors="ignore")
    m = re.search(r"resets? (?:at )?(\d{1,2})(?::(\d{2}))?\s*(am|pm)", txt, re.I)
    now = datetime.datetime.now()
    if m:
        h = int(m.group(1)) % 12 + (12 if m.group(3).lower() == "pm" else 0)
        t = now.replace(hour=h, minute=int(m.group(2) or 0), second=0, microsecond=0)
        if t <= now: t += datetime.timedelta(days=1)
        return t + datetime.timedelta(minutes=5)
    return now + datetime.timedelta(minutes=90)


def wait_until(t):
    log("waiting until", t)
    while datetime.datetime.now() < t:
        time.sleep(60)


def score_ok(out):
    try:
        d = json.load(open(out, encoding="utf-8"))
        ids = {i.get("item") for i in d.get("items", [])}
        return len(ids) >= 30 and "metrics" in d and "guess" in d
    except Exception:
        return False


def score(name, bid, p=1):
    if NOSCORE: return
    out = SC / f"score-{bid}-p{p}.json"
    if out.exists() and score_ok(out): return
    for attempt in range(4):
        if out.exists():
            out.rename(SC / f"score-{bid}-p{p}.incomplete{attempt}.json")
        r = subprocess.run(["bash", str(SRC / "score_run.sh"), name, bid, str(p)], capture_output=True, text=True)
        log("score", name, bid, p, r.stdout.strip()[-80:], r.stderr.strip()[-120:])
        if out.exists() and score_ok(out): return
        if "session limit" in (SC / f"work-{bid}-{p}" / "out.json").read_text(encoding="utf-8", errors="ignore") if (SC / f"work-{bid}-{p}" / "out.json").exists() else False:
            log("scorer hit limit; will retry on next pass"); return


def main():
    m = blind_map(); SC.mkdir(exist_ok=True)
    for k in range(FIRST, LAST + 1):
        names = [f"{a}-{k}" for a in "ABC"]
        while True:
            procs = {}
            for n in names:
                st = run_state(n)
                if st == "none":
                    arm = n[0]
                    procs[n] = subprocess.Popen(["bash", str(SRC / "run_arm.sh"), arm, n],
                                                stdout=open(T / f"{n}.out", "w"), stderr=subprocess.STDOUT)
                    log("start", n)
                elif st == "running":
                    log("run dir without meta (interrupted?) ->", n); shutil.move(RUNS / n, RUNS / f"interrupted-{n}-{int(time.time())}")
                    procs[n] = subprocess.Popen(["bash", str(SRC / "run_arm.sh"), n[0], n],
                                                stdout=open(T / f"{n}.out", "w"), stderr=subprocess.STDOUT)
            for n, p in procs.items(): p.wait()
            lim = [n for n in names if run_state(n) == "limit"]
            for n in names:
                if n not in lim and run_state(n) == "done":
                    score(n, m[n])
            if not lim:
                break
            t = max(reset_wait(n) for n in lim)
            for n in lim:
                shutil.move(RUNS / n, RUNS / f"limit-{n}-{int(time.time())}")
            log("limit hit:", lim)
            wait_until(t)
        log("batch done", k)
        if k < LAST:
            wait_until(datetime.datetime.now() + datetime.timedelta(minutes=45))  # cooldown between batches (shared usage limit)
    log("all requested batches done")


if __name__ == "__main__":
    main()
