import json,random,pathlib,re,collections
base=pathlib.Path.home()/'workspace/artykuly-pauliny/research-first-article'
tasks=[json.loads(l) for l in open(base/'ready-set-tasks.jsonl')]
gold={json.loads(l)['id']:json.loads(l) for l in open(base/'ready-set-gold.jsonl')}
arms=['research','persona','prose','generic']
ans={a:{json.loads(l)['id']:json.loads(l)['answer'] for l in open(base/f'ready-set-ans-{a}.jsonl')} for a in arms}
rng=random.Random(20261232)
sets=[[] for _ in range(4)]
for ds in ['averitec','freshqa']:
 pool=[t for t in tasks if t['dataset']==ds];rng.shuffle(pool)
 for i in range(4): sets[i]+=pool[i*8:(i+1)*8]
records=[];armmap={};goldmap={}
for ai,arm in enumerate(arms):
 for t in sets[ai]:
  records.append({'question':t['prompt'],'answer':re.sub(r'\s*https?://\S+','',ans[arm][t['id']]).strip(),'_task':t['id'],'_arm':arm,'_ds':t['dataset']})
rng.shuffle(records);items=[]
for i,r in enumerate(records,1):
 bid=f'V2R{i:03d}';items.append({'blind_id':bid,'question':r['question'],'answer':r['answer']})
 g=gold[r['_task']]
 goldmap[bid]={'gold':g['gold'],'source_url':g['source_url']}
 armmap[bid]={'task_id':r['_task'],'arm':r['_arm'],'layer':r['_ds']}
(base/'human-eval-v2-app/items.json').write_text(json.dumps(items,ensure_ascii=False,indent=1))
pathlib.Path('/tmp/gold-map-v2.json').write_text(json.dumps(goldmap,ensure_ascii=False))
pathlib.Path('/tmp/arm-map-v2.json').write_text(json.dumps(armmap))
print(len(items),collections.Counter(v['arm'] for v in armmap.values()),collections.Counter(v['layer'] for v in armmap.values()))
