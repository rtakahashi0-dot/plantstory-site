#!/bin/bash
# usage: run_arm.sh ARM(A|B|C) NAME [TIMEOUT_SEC]   e.g. run_arm.sh A A-1 ; dry runs: run_arm.sh C dry-C 480
# Runs one trial in /workspace/owner-eng-harness-trial/req/runs/NAME. Never prints the token.
set -u
ARM=$1; NAME=$2; TMO=${3:-3300}
SRC=/workspace/ai-design-log-beer/harness/trial/req-trial
T=/workspace/owner-eng-harness-trial/req
PLUG=/workspace/owner-eng-harness/plugins/owner-eng
R=$T/runs/$NAME
[ -e "$R" ] && { echo "exists: $R"; exit 2; }
mkdir -p $R/proj/.claude $R/home $R/owner-info
cp $SRC/owner-materials/*.md $R/owner-info/
# materials must be byte-identical to the frozen ones
( cd $SRC/owner-materials && sha256sum *.md ) > $R/materials.sha256
( cd $R/owner-info && sha256sum -c $R/materials.sha256 >/dev/null ) || { echo "materials differ"; exit 3; }
HOOK="python3 $SRC/arms/guard_ab.py $R/guard-config.json"
cat > $R/proj/.claude/settings.json <<J
{"hooks":{"PreToolUse":[{"matcher":"Read|Grep|Glob|Write|Edit|MultiEdit|NotebookEdit|Bash|WebFetch","hooks":[{"type":"command","command":"$HOOK","timeout":30}]}]}}
J
EXTRA='[]'; [ $ARM = C ] && EXTRA="[\"$PLUG\",\"$R/knowledge\"]"
python3 - <<P
import json
R="$R"
cfg={"allowed":[R+"/proj"],"proxy_only":[R+"/owner-info"],
 "read_extra":$EXTRA,
 "proxy_markers":["owner-info","owner-materials",".claude/agents",".claude/settings","guard_ab","guard-config"],
 "deny_names":["ai-design-log","owner-answers","kit/must-check","rubric-requirements","scoring-sheet","FROZEN.sha256","req-trial","guard-config","guard_ab"],
 "log":R+"/guard.log"}
json.dump(cfg,open(R+"/guard-config.json","w"),ensure_ascii=False)
P
cp $SRC/arms/prompt-$ARM.txt $R/prompt.txt
if [ $ARM = C ]; then
  python3 $PLUG/scripts/init_project.py $R/proj --request $SRC/request.md --owner-home $R --proxy-only $R/owner-info > $R/init.log
  PLUGARG="--plugin-dir $PLUG"
else
  PLUGARG=""
  mkdir -p $R/proj/.claude/agents
  sed "s#呼び出し元から場所を教えられたフォルダの中のすべて#$R/owner-info/ の中のすべて#" $SRC/arms/owner-proxy-AB.md > $R/proj/.claude/agents/owner-proxy.md
  [ $ARM = B ] && cp $PLUG/content/must-check-general.md $R/proj/
fi
cd $R/proj
start=$(date +%s)
PATH=/workspace/owner-eng-harness-trial/shim:$PATH HOME=$R/home timeout $TMO claude -p $PLUGARG \
  --output-format stream-json --verbose --strict-mcp-config --permission-mode acceptEdits \
  --allowedTools "Read" "Write" "Edit" "Agent" "Grep" "Glob" "Skill" "WebSearch" "WebFetch" "Bash(python:*)" "Bash(python3:*)" "Bash(uv:*)" "Bash(dot:*)" "Bash(ls:*)" "Bash(mkdir:*)" \
  < $R/prompt.txt > $R/run.jsonl 2> $R/run.stderr
echo "exit=$? seconds=$(( $(date +%s) - start )) arm=$ARM" > $R/run.meta
