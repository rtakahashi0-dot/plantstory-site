# 素の状態にするためにしたこと（2026年12月6日）
- 箱のユーザー設定 `~/.claude` には、プラグイン（pstack@pstack-claude が有効）、スキル、settings.json がある。CLAUDE.md はなかった。`~/.claude.json` もある。
- これらを読ませないため、各試行は `HOME=/tmp/cc-home-beer`（空のフォルダ）で起動した。認証は環境変数 CLAUDE_CODE_OAUTH_TOKEN だけ（値は記録していない）。init 行の plugins は Claude Code 組み込みのものだけで、pstack は読み込まれていない。
- 作業フォルダは `runs/<id>/work`（空）。親フォルダに CLAUDE.md がないことを確認した。
- `--strict-mcp-config`（MCPなし）、`--tools WebSearch WebFetch Bash`、`--allowedTools WebSearch WebFetch "Bash(python3:*)" "Bash(python:*)"`。システムへの指示は足していない。モデルは既定のまま。
- 依頼文は標準入力で渡した（R2の2ターン目で、行頭の「-」がオプションと読まれて失敗したため。失敗の記録は `runs/R2/turn2-failed-attempt.stderr`）。
- 起動スクリプトは `run_turn.sh`。
