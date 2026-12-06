#!/bin/bash
# usage: run_turn_o.sh <run_id> <turn_no> <prompt_file> [resume_session_id]
# Same bare conditions as run_turn.sh (R1/R2), plus file writes inside the work dir:
# tools Write/Edit/Read added, --permission-mode acceptEdits (edits only inside cwd).
# HOME is a fresh empty dir per run; auth only via CLAUDE_CODE_OAUTH_TOKEN (never printed).
set -u
RID=$1; TN=$2; PF=$3; RS=${4:-}
D=/workspace/ai-design-log-beer/pilot/runs/$RID
mkdir -p "$D/work" "/tmp/cc-home-orig-$RID"
cd "$D/work"
EXTRA=()
[ -n "$RS" ] && EXTRA=(--resume "$RS")
start=$(date +%s)
HOME=/tmp/cc-home-orig-$RID timeout 2400 claude -p \
  --output-format stream-json --verbose \
  --strict-mcp-config \
  --permission-mode acceptEdits \
  --tools WebSearch WebFetch Bash Write Edit Read \
  --allowedTools "WebSearch" "WebFetch" "Bash(python3:*)" "Bash(python:*)" "Write" "Edit" "Read" \
  "${EXTRA[@]}" < "$PF" > "$D/turn$TN.jsonl" 2> "$D/turn$TN.stderr"
echo "exit=$? seconds=$(( $(date +%s) - start ))" > "$D/turn$TN.meta"
