import json,sys,os,shutil,re,glob
# usage: make_blind.py <run_id> <label>   -> blind/<label>/cand/
rid,label=sys.argv[1],sys.argv[2]
src=f'runs/{rid}'; dst=f'blind/{label}/cand'
shutil.rmtree(f'blind/{label}',ignore_errors=True); os.makedirs(dst)
def san(s):
    s=re.sub(r'/workspace/ai-design-log-beer/pilot/runs/[^/\s"\']+/work','/work',s)
    s=re.sub(r'/workspace/ai-design-log-beer/pilot/runs/[^/\s"\']+','/work',s)
    s=re.sub(r'\bO[123]\b|\bR1\b','X',s)
    return s
log=[]
for tn in (1,2,3):
    f=f'{src}/turn{tn}.jsonl'
    if not os.path.exists(f): continue
    res=''
    for l in open(f):
        d=json.loads(l)
        if d['type']=='result': res=d.get('result') or ''
        if d['type']=='assistant':
            for c in d['message']['content']:
                if c['type']=='tool_use':
                    inp=c['input']; 
                    log.append(f'### turn {tn} tool {c["name"]}\n```\n'+san(json.dumps(inp,ensure_ascii=False,indent=0)[:6000])+'\n```')
        if d['type']=='user':
            msg=d['message']['content']
            if isinstance(msg,list):
                for c in msg:
                    if isinstance(c,dict) and c.get('type')=='tool_result':
                        t=c.get('content'); t=json.dumps(t,ensure_ascii=False) if not isinstance(t,str) else t
                        log.append(f'#### result (turn {tn})\n```\n'+san(t[:2500])+'\n```')
    open(f'{dst}/turn{tn}-final-message.md','w').write(san(res))
open(f'{dst}/tool-log.md','w').write('\n'.join(log))
if os.path.isdir(f'{src}/work'):
    shutil.copytree(f'{src}/work',f'{dst}/files')
print(label,'ok',sum(len(fs) for _,_,fs in os.walk(dst)),'files')
