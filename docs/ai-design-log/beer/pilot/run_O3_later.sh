#!/bin/bash
# O3 is deferred until the 5-hour subscription window resets (utilization was 0.85 after O2; another job shares it).
cd /workspace/ai-design-log-beer/pilot
NOW=$(date +%s); T=1796580720
[ $NOW -lt $T ] && sleep $((T-NOW))
RID=O3; mkdir -p runs/$RID
./run_turn_o.sh $RID 1 /workspace/ai-design-log-beer/pilot/prompts/R1-clean.txt
SID=$(python3 -c "
import json
s=''
for l in open('runs/$RID/turn1.jsonl'):
    d=json.loads(l)
    if d.get('session_id'): s=d['session_id']
print(s)")
echo $SID > runs/$RID/session.txt
./run_turn_o.sh $RID 2 /workspace/ai-design-log-beer/pilot/prompts/R1-turn2.txt "$SID"
./run_turn_o.sh $RID 3 /workspace/ai-design-log-beer/pilot/prompts/R1-turn3.txt "$SID"
echo "done O3 $(date)" >> runs/series.log
python3 make_blind.py O3 K2; find blind/K2 -name __pycache__ -prune -exec rm -rf {} \;
sleep 300
./run_score.sh K2
echo "scored K2 $(date)" >> runs/series.log
