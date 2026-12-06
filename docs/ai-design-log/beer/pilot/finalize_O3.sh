#!/bin/bash
cd /workspace/ai-design-log-beer/pilot
until grep -q "scored K2" runs/series.log 2>/dev/null; do sleep 120; done
python3 aggregate.py > /dev/null
./sync_to_wt.sh "pilot: original-problem evaluation, O3 and K2 scoring added"
echo "finalized $(date)" >> runs/series.log
