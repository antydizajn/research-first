#!/usr/bin/env python3
"""Frozen sample for human-label calibration. Seed 20261231.
AVeriTeC dev minus ready-set 32 claims; auditor sample 31 per class.
HaluEval general human labels; auditor sample 80 yes / 80 no.
Blind files carry no label, justification, URL or span. Gold sealed apart.
"""
import json, pathlib, random, hashlib, collections
base = pathlib.Path(__file__).parent
rng = random.Random(20261231)

dev = json.loads((base/'ready-set-raw/averitec/dev.json').read_text())
ready_claims = {json.loads(l)['claim'] for l in open(base/'ready-set-gold.jsonl')
                if json.loads(l)['dataset'] == 'averitec'}
pool = [r for r in dev if r['claim'] not in ready_claims]
assert len(pool) == 468, len(pool)

by_label = collections.defaultdict(list)
for r in pool:
    by_label[r['label']].append(r)
sample_a = []
for label in sorted(by_label):
    rows = sorted(by_label[label], key=lambda r: r['claim'])
    rng.shuffle(rows)
    sample_a.extend(rows[:31])
rng.shuffle(sample_a)
assert len(sample_a) == 124

blind_a, gold_a = [], []
for i, r in enumerate(sample_a, 1):
    hid = f'HL-A{i:03d}'
    evidence = [{'question': q['question'],
                 'answers': [a['answer'] for a in q['answers']]}
                for q in r['questions']]
    blind_a.append({'id': hid, 'claim': r['claim'], 'evidence': evidence})
    gold_a.append({'id': hid, 'dataset': 'averitec', 'human_label': r['label'],
                   'required_reannotation': r['required_reannotation']})

halu = [json.loads(l) for l in open(base/'human-labels-raw/halueval-general_data.json')]
by_h = collections.defaultdict(list)
for r in halu:
    by_h[r['hallucination']].append(r)
sample_h = []
for label in ['yes', 'no']:
    rows = sorted(by_h[label], key=lambda r: (r['user_query'], r['chatgpt_response']))
    rng.shuffle(rows)
    sample_h.extend(rows[:80])
rng.shuffle(sample_h)
assert len(sample_h) == 160

blind_h, gold_h = [], []
for i, r in enumerate(sample_h, 1):
    hid = f'HL-H{i:03d}'
    blind_h.append({'id': hid, 'user_query': r['user_query'],
                    'chatgpt_response': r['chatgpt_response']})
    gold_h.append({'id': hid, 'dataset': 'halueval-general',
                   'human_label': r['hallucination']})

def dump(name, rows):
    p = base/name
    p.write_text(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in rows))
    print(name, len(rows), hashlib.sha256(p.read_bytes()).hexdigest())

dump('human-labels-blind-averitec.jsonl', blind_a)
dump('human-labels-blind-halueval.jsonl', blind_h)
dump('human-labels-gold-sealed.jsonl', gold_a + gold_h)
print('averitec pool', {k: len(v) for k, v in sorted(by_label.items())})
print('halueval pool', {k: len(v) for k, v in sorted(by_h.items())})
