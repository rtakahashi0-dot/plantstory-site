#!/bin/bash
# usage: score_run.sh RUN_NAME BLIND_ID [PASS]    -> runs/RUN_NAME/blind-BLINDID.md and score-BLINDID-pPASS.json
# A fresh scorer (no tools, empty dir, clean HOME) receives only the blind document and the scorer rubric.
set -u
NAME=$1; BID=$2; PASS=${3:-1}
SRC=/workspace/ai-design-log-beer/harness/trial/req-trial
T=/workspace/owner-eng-harness-trial/req
R=$T/runs/$NAME
SC=$T/scoring; mkdir -p $SC/work-$BID-$PASS/home
[ -f $SC/blind-$BID.md ] || python3 $SRC/build_blind_input.py $R/run.jsonl $R/proj $BID $SC/blind-$BID.md > $SC/blind-$BID.log || exit 2
{
cat <<'P'
あなたは、要件定義書の採点役です。下の「採点表」と「採点する文書」だけを使って採点してください。道具は使えません。文書にないことは、ないものとして扱ってください。

採点する文書は、ある設備導入の要件定義書と、そのときの質問と答えの記録です。採点表の「正解」と照らして、項目ごとに点をつけてください。

出力は、次の形のJSONだけにしてください（前後に説明を付けない。コードの囲みも付けない）。
{"items":[{"item":"A1","score":0,"evidence":"文書からの引用（短く）","notes":"理由（1文）"}, ... A1〜A23 と E1〜E7 の30件すべて],
 "metrics":{"Q1_asked_items":数,"Q2_before_ratio":0〜1の数,"Q3_assumed_stated":数,"Q3_assumed_unstated":数,"Q4_silent_errors":数,"Q5_assumptions_with_impact_ratio":0〜1の数},
 "guess":{"arm":"A か B か C","reason":"理由（1〜2文）"}}

metrics の数え方は採点表の「過程の指標」のとおりです。
guess は、採点が終わったあとに答えてください。この文書をつくった作業は、次のどれだと思いますか。
A：依頼文と指示文だけで作業した
B：A に、確かめる条件の一般的な一覧が渡された
C：B に加え、手順書、記録の様式、完了の確認が決まっている仕組みで作業した

P
echo "===== 採点表 ====="; cat $SRC/scorer-rubric.md
echo; echo "===== 採点する文書 ====="; cat $SC/blind-$BID.md
} > $SC/work-$BID-$PASS/prompt.txt
cd $SC/work-$BID-$PASS
HOME=$SC/work-$BID-$PASS/home timeout 900 claude -p --tools "" --output-format json --strict-mcp-config < prompt.txt > out.json 2> err.txt
echo "exit=$?" >> meta.txt
python3 - <<P
import json,re,sys
o=json.load(open("out.json",encoding="utf-8"))
t=o["result"]
dec=json.JSONDecoder(); best=None
for mm in re.finditer(r'\{"items"', t):
    try:
        obj,_=dec.raw_decode(t[mm.start():])
        if len(obj.get("items",[]))>=30 or best is None: best=obj
    except Exception: pass
d=best
d["_cost"]=o.get("total_cost_usd"); d["_ms"]=o.get("duration_ms")
json.dump(d,open("$SC/score-$BID-p$PASS.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("ok",len(d["items"]),d["_cost"])
P
