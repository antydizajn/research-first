#!/usr/bin/env python3
"""Regenerate the blind sample from night4 files. Seed 20261231.
Writes items.json (blind, URLs stripped, no gold/layer/arm/task), /tmp/gold-map.json and /tmp/arm-map.json (SECRET, deployment env only, never commit)
and /tmp/arm-map.json (SECRET: deployment env only, never commit the map)."""
import json, random, collections, pathlib, re, sys
base = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.')
q = [json.loads(l) for l in open(base/'night4-q-all.jsonl')]
gold = {json.loads(l)['id']: json.loads(l) for l in open(base/'night4-gold-all.jsonl')}
arms = ['research', 'persona', 'prose', 'generic']
ans = {a: {json.loads(l)['id']: json.loads(l)['answer']
           for l in open(base/f'night4-ans-{a}-all.jsonl')} for a in arms}
rng = random.Random(20261231)
bylayer = collections.defaultdict(list)
for x in q: bylayer[x['layer']].append(x)
sets = [[] for _ in range(4)]
for items in bylayer.values():
    items = items[:]; rng.shuffle(items); per = len(items)//4
    for i in range(4): sets[i] += items[i*per:(i+1)*per]
records, mapping, n = [], {}, 0
for ai, arm in enumerate(arms):
    for task in sets[ai]:
        n += 1; bid = f"R{n:03d}"; g = gold[task['id']]
        records.append({"blind_id": bid, "question": task['question'],
                        "answer": re.sub(r'\s*https?://\S+', '', ans[arm][task['id']]).strip(),
                        "gold": g['gold'], "source_url": g['source_url']})
        mapping[bid] = {"task_id": task['id'], "arm": arm, "layer": task['layer']}
rng.shuffle(records); newmap = {}
for i, r in enumerate(records, 1):
    newmap[f"R{i:03d}"] = mapping[r['blind_id']]; r['blind_id'] = f"R{i:03d}"
gold = {r['blind_id']: {'gold': r.pop('gold'), 'source_url': r.pop('source_url')} for r in records}
(pathlib.Path(__file__).parent/'items.json').write_text(json.dumps(records, ensure_ascii=False, indent=1))
pathlib.Path('/tmp/gold-map.json').write_text(json.dumps(gold, ensure_ascii=False))
pathlib.Path('/tmp/arm-map.json').write_text(json.dumps(newmap))
print(len(records), collections.Counter(v['arm'] for v in newmap.values()))
