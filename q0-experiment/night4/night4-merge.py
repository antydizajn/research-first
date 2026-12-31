import json,os
base=os.path.dirname(os.path.abspath(__file__))+'/'
for arm in ['research','persona','prose','generic']:
 rows={}
 files=[f'night4-ans-{arm}-a.jsonl',f'night4-ans-{arm}-b.jsonl']
 if arm!='prose': files.append(f'night4-ans-{arm}-fix.jsonl')
 for f in files:
  for l in open(base+f):
   r=json.loads(l); rows[r['id']]=r
 with open(base+f'night4-ans-{arm}-all.jsonl','w') as o:
  for id in sorted(rows): o.write(json.dumps(rows[id],ensure_ascii=False)+'\n')
 print(arm,len(rows),sum(r.get('tool_calls',0) for r in rows.values()))
