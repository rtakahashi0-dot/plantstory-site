# 要件フェーズの手順（発注者側の設備導入）

この手順は道具に依存しない書き方にしています。Claude Code では、プラグインのフックがこの手順の確認と繰り返しを受け持ちます。

## 最初に毎回やること
1. `.owner-eng/state.json` を読む（何回目か、上限、止まった理由、ファイルの場所）
2. `logs/progress.md` と `logs/decision-log.md` を読む
3. 確認スクリプトの結果（フックが返す「未達の項目」）を見て、前提がそろった未達の手順を1つか2つ選ぶ
4. 作業し、`logs/progress.md` に1回分を追記して、その回を終える（終えるとフックが確認し、未達なら続きを指示する）

## 守ること
- 出典のない数値を書かない。計算はコード（Python）で行う
- 検索した語・件数・URLは必ず `logs/search-log.csv` に残す
- 発注者に聞くことは、発注者役のサブエージェント（owner-proxy）に聞く。人には聞かない。質問はまとめて出す（1回10問まで）。答えを待ってから次へ進むため、Agent ツールは前景で呼ぶ（run_in_background は false）
- 答えを台帳（`logs/ledger.csv`）に取り込むまで、`deliverables/` には書けない
- 供給者の調査と、自分側のエージェントの設計成果物の水準（O01）の記録が終わるまで、`work/procurement.md` は書けない
- `.owner-eng/` と `approvals/` は書けない。`logs/answers.csv` は発注者役だけ、`work/redteam.csv` の判定は見直し役だけが書く
- 作図と文書作成は、人に頼らずエージェントが自律的に行う。技術的にできないものだけを `work/routing.csv` に理由つきで記録し、別の方法に切り替える。作れるものを人に回さない
- 社外への送信、費用のかかる操作、削除が必要になったら、`work/stop-request.md` に理由を書いて終える

## 手順
| # | 手順 | 成果物 | 完了の確かめ方（確認スクリプトの番号） |
|---|---|---|---|
| 1 | 依頼の受付。依頼文を原文で残し、手元の資料で分かることを拾う | `logs/ledger.csv` | C01 |
| 2 | 依頼の目的を事業の数字（売上、利益、原価、人、品質）まで分ける。QCDMSE の6つの軸に条件か「該当なし」を書く | `work/purpose.md` | C02 |
| 3 | 売れる理由と競合を調べる。ウェブ検索は必須。競合を3社以上、同じ表で比べる。やめる条件も書く | `work/competitors.csv`、`work/market.md` | C03、C09 |
| 4 | 確かめる条件を洗い出し、発注者役に質問する。一般の一覧（must-check-general.md）の全項目を、聞く／調べる／仮置き／現場で確かめる、に分ける。O01 は発注者役に聞かず、能力の記録から台帳に入れる（出所「能力評価」）。ほかの答えを台帳に取り込む | `logs/answers.csv`（発注者役が書く）、`logs/ledger.csv` | C07、C08 |
| 5 | 供給者の調査（supplier-survey.md）。設計の問いと必要な能力を `work/design-question.md` に書いてから、候補の技術ごとに装置メーカー、エンジニアリング会社、ユニットで出す会社をその都度調べる | `work/design-question.md`、`work/suppliers.csv` | C04 |
| 6 | 発注の形と自社の範囲を決める（procurement-forms.md）。まず、標準の成果物10個（schemas.md）のそれぞれを「エージェントが作る」か「技術的な理由つきで別の方法」かに分けて `work/routing.csv` に書く（基本は全部エージェントが作る）。自分側のエージェントが作れる水準（O01、agent-capability.md の記録から台帳へ）を必ず踏まえ、水準が支える形から選ぶ。依頼主には設計能力を聞かない | `work/procurement.md`、`work/routing.csv` | C05、C06、C16 |
| 7 | 法令・規格・税を条文と公的資料で確かめる | `work/legal.md` | C10 |
| 8 | 既存設備との取り合いと制約を書く | `work/interfaces.md` | C11 |
| 9 | 能力と採算の桁を計算で確かめる。入力は台帳の値だけ。台帳の番号を計算書に書く | `work/calc/*.py`、`work/sizing-check.md` | C12 |
| 10 | 要求一覧と受け入れ基準を書く | `deliverables/requirements.csv`、`deliverables/requirements.md` | C13 |
| 11 | 見直し役（redteam-reviewer）に原ファイルを読ませ、指摘をもらう。全指摘を処理する | `work/redteam.csv` | C15 |
| 12 | 人に見せる一覧を作る。発注者役が仮定で答えた影響の大きいものを先頭に並べる | `deliverables/review-for-human.md` | C14 |

全部が合格すると、状態が「要件の承認待ち」になり、繰り返しが止まります。人の確認はここで1回だけです。
