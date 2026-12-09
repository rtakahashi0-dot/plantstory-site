#!/bin/bash
# usage: ./freeze.sh   (run once, after the user approves the rubric; writes FROZEN.sha256)
set -eu
cd "$(dirname "$0")"
PL=/workspace/owner-eng-harness/plugins/owner-eng/content/must-check-general.md
python3 arms/make_scorer_rubric.py >/dev/null
sha256sum rubric-requirements.md scorer-rubric.md request.md prompt-common.txt arms/prompt-A.txt arms/prompt-B.txt arms/prompt-C.txt arms/owner-proxy-AB.md arms/guard_ab.py arms/run_arm.sh arms/score_run.sh build_blind_input.py owner-materials/*.md "$PL" /workspace/ai-design-log-beer/kit/owner-answers.md /workspace/ai-design-log-beer/kit/must-check.md > FROZEN.sha256
git -C /workspace/owner-eng-harness rev-parse HEAD >> FROZEN.sha256
echo frozen
