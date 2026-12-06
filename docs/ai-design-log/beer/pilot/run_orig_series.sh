#!/bin/bash
# runs O1..O3 sequentially, 3 turns each, with a gap between runs (subscription usage limits)
P=/workspace/ai-design-log-beer/pilot
cd $P
for RID in "$@"; do
  mkdir -p runs/$RID
  ./run_turn_o.sh $RID 1 /workspace/ai-design-log-beer/pilot/prompts/R1-clean.txt
  SID=$(python3 - <<PY
import json
sid=''
for l in open('runs/$RID/turn1.jsonl'):
    d=json.loads(l)
    if d.get('session_id'): sid=d['session_id']
print(sid)
PY
)
  echo "$SID" > runs/$RID/session.txt
  ./run_turn_o.sh $RID 2 /workspace/ai-design-log-beer/pilot/prompts/R1-turn2.txt "$SID"
  ./run_turn_o.sh $RID 3 /workspace/ai-design-log-beer/pilot/prompts/R1-turn3.txt "$SID"
  echo "done $RID $(date)" >> runs/series.log
  sleep 420
done
