import json,sys,glob,os
for r in sys.argv[1:]:
    for f in sorted(glob.glob(f'{r}/turn*.jsonl')):
        out=f.replace('.jsonl','.result.md')
        for l in open(f):
            d=json.loads(l)
            if d['type']=='result':
                open(out,'w').write(d.get('result') or '')
                print(f, d.get('num_turns'), d.get('duration_ms'), d.get('total_cost_usd'), d['usage'].get('output_tokens'), d['usage'].get('server_tool_use'))
