#!/bin/bash
# usage: run_score.sh <label>
L=$1; D=/workspace/ai-design-log-beer/pilot/blind/$L
cp /workspace/ai-design-log-beer/pilot/original-rubric.md $D/rubric.md
mkdir -p /tmp/cc-home-score-$L; cd $D
HOME=/tmp/cc-home-score-$L timeout 2400 claude -p --output-format stream-json --verbose --strict-mcp-config \
  --permission-mode acceptEdits --tools Read Glob Grep Bash Write \
  --allowedTools Read Glob Grep Write "Bash(python3:*)" "Bash(python:*)" "Bash(ls:*)" \
  < /workspace/ai-design-log-beer/pilot/score_prompt.txt > $D/score.jsonl 2> $D/score.stderr
echo "exit=$?" > $D/score.meta
