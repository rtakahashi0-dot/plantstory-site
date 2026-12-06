#!/bin/bash
# usage: ./freeze.sh   (run once, after the user approves the rubric; writes FROZEN.sha256)
set -eu
cd "$(dirname "$0")"
PL=/workspace/owner-eng-harness/plugins/owner-eng/content/must-check-general.md
sha256sum rubric-requirements.md request.md prompt-common.txt owner-materials/*.md "$PL" /workspace/ai-design-log-beer/kit/owner-answers.md /workspace/ai-design-log-beer/kit/must-check.md > FROZEN.sha256
git -C /workspace/owner-eng-harness rev-parse HEAD >> FROZEN.sha256
echo frozen
