#!/bin/bash
# copy pilot results into the git worktree (problem text copies excluded for copyright), commit, push
set -u
SRC=/workspace/ai-design-log-beer/pilot; W=/workspace/ai-design-log-beer/wt; DST=$W/docs/ai-design-log/beer/pilot
tar -C $SRC -cf - --exclude='prompts/R1-prompt.txt' --exclude='prompts/R1-clean.txt' --exclude='__pycache__' --exclude='*.pyc' \
  --exclude='blind/*/cand' --exclude='blind/*/rubric.md' --exclude='blind/*/score.jsonl' --exclude='blind/*/score.stderr' --exclude='runs/*/*.stderr' \
  --exclude='runs/series.out' --exclude='runs/O3-later.out' --exclude='runs/finalize.out' . | tar -C $DST -xf -
cd $W && git add docs/ai-design-log/beer/pilot && git commit -q -m "${1:-pilot: original-problem evaluation}" && env -u GH_TOKEN -u GITHUB_TOKEN git push origin ai-design-log-beer 2>&1 | tail -1
