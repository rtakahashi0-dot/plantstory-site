#!/bin/bash
# usage: run_turn.sh <run_id> <turn_no> <prompt_file> [resume_session_id]
# Isolated, untuned Claude Code run. HOME is a clean dir (no plugins, skills, CLAUDE.md, settings);
# auth comes only from CLAUDE_CODE_OAUTH_TOKEN in env. No system prompt additions.
set -u
RID=$1; TN=$2; PF=$3; RS=${4:-}
D=/workspace/ai-design-log-beer/pilot/runs/$RID
mkdir -p "$D/work"
cd "$D/work"
EXTRA=()
[ -n "$RS" ] && EXTRA=(--resume "$RS")
start=$(date +%s)
HOME=/tmp/cc-home-beer timeout 1800 claude -p \
  --output-format stream-json --verbose \
  --strict-mcp-config \
  --tools WebSearch WebFetch Bash \
  --allowedTools "WebSearch" "WebFetch" "Bash(python3:*)" "Bash(python:*)" \
  "${EXTRA[@]}" < "$PF" > "$D/turn$TN.jsonl" 2> "$D/turn$TN.stderr"
echo "exit=$? seconds=$(( $(date +%s) - start ))" > "$D/turn$TN.meta"
