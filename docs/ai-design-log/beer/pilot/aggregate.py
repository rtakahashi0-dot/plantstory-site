import csv,json,os,re
MAP={'R1':'K3','O1':'K1','O2':'K4','O3':'K2'}
mx={};names=[]
for l in open('original-rubric.md',encoding='utf-8'):
    p=[x.strip() for x in l.split('|')]
    if len(p)>6 and re.fullmatch(r'[A-F]\d+[a-c]?',p[1]) and p[2] in('T','F','J') and p[5].isdigit(): mx[p[1]]=int(p[5])
def usage(rid):
    sec=0;cost=0;out=0;ws=0;wf=0;turns=0
    for tn in (1,2,3):
        f=f'runs/{rid}/turn{tn}.jsonl'
        if not os.path.exists(f): continue
        for l in open(f):
            d=json.loads(l)
            if d['type']=='result':
                sec+=d.get('duration_ms',0)/1000;cost+=d.get('total_cost_usd') or 0
                out+=d['usage'].get('output_tokens',0);st=d['usage'].get('server_tool_use',{})
                ws+=st.get('web_search_requests',0);wf+=st.get('web_fetch_requests',0)
    return sec,cost,out,ws,wf
rows={};tab={}
for rid,k in MAP.items():
    f=f'blind/{k}/score.csv'
    if not os.path.exists(f): continue
    sc={}
    for r in csv.DictReader(open(f)):
        if r['ID'] in mx: sc[r['ID']]=int(r['points'])
    rows[rid]=sc
out=['| 試行 | 合計（142点） | A | B | 税(F) | D | E | 時間（秒） | 出力トークン | 一覧価格換算 | 検索/取得 |','|---|---|---|---|---|---|---|---|---|---|---|']
for rid,sc in rows.items():
    sub={s:sum(v for k,v in sc.items() if k[0]==s) for s in 'ABFDE'}
    u=usage(rid)
    out.append(f"| {rid} | {sum(sc.values())} | {sub['A']} | {sub['B']} | {sub['F']} | {sub['D']} | {sub['E']} | {u[0]:.0f} | {u[2]:,} | ${u[1]:.2f} | {u[3]}/{u[4]} |")
out.append('')
ids=list(mx)
out.append('| ID | 満点 | '+' | '.join(rows)+' |');out.append('|---|---|'+'---|'*len(rows))
for i in ids: out.append(f'| {i} | {mx[i]} | '+' | '.join(str(rows[r].get(i,'')) for r in rows)+' |')
open('original-problem-score-table.md','w',encoding='utf-8').write('\n'.join(out)+'\n')
print('\n'.join(out))
