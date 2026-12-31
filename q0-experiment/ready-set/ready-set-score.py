#!/usr/bin/env python3
import json, pathlib, re, unicodedata, collections
base = pathlib.Path(__file__).parent
gold = {json.loads(l)['id']: json.loads(l) for l in open(base/'ready-set-gold.jsonl')}
def norm(s):
    s = unicodedata.normalize('NFKD', str(s)).casefold()
    s = ''.join(c for c in s if not unicodedata.combining(c))
    return ' ' + re.sub(r'[^a-z0-9]+', ' ', s).strip() + ' '
def correct(g, ans):
    a = norm(ans)
    if g['dataset'] == 'averitec':
        return norm(g['gold']) in a
    cands = [g['gold']] + g.get('aliases', [])
    return any(norm(c).strip() and norm(c) in a for c in cands)
for arm in ['research','persona','prose','generic']:
    rows = [json.loads(l) for l in open(base/f'ready-set-ans-{arm}.jsonl')]
    per = collections.Counter(); tot = collections.Counter(); fails = []
    for r in rows:
        g = gold[r['id']]; tot[g['dataset']] += 1; tot['all'] += 1
        if correct(g, r['answer']): per[g['dataset']] += 1; per['all'] += 1
        else: fails.append(r['id'])
    calls = sum(r.get('tool_calls',0) for r in rows)
    chars = sum(len(r['answer']) for r in rows)
    elapsed = max((r.get('elapsed_seconds',0) for r in rows), default=0)
    print(arm, f"all {per['all']}/{tot['all']}", f"averitec {per['averitec']}/{tot['averitec']}",
          f"freshqa {per['freshqa']}/{tot['freshqa']}", 'calls', calls, 'chars', chars,
          'elapsed_s', elapsed, 'calls_per_correct', round(calls/per['all'],2) if per['all'] else None,
          'fails', ','.join(fails))
