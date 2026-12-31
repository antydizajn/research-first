#!/usr/bin/env python3
"""Cohen kappa (pairwise) + coverage from human-eval export CSV. Usage: kappa.py export.csv"""
import csv, sys, collections, itertools
rows=[r for r in csv.DictReader(open(sys.argv[1],encoding='utf-8')) if '--include-test' in sys.argv or not r['rater'].lower().startswith('test-')]
by=collections.defaultdict(dict)
for r in rows: by[r['blind_id']][r['rater']]=r['answer_label']
raters=sorted({r['rater'] for r in rows})
print(f"ratings={len(rows)} raters={raters} records_with_2plus={sum(1 for v in by.values() if len(v)>=2)}/128")
for a,b in itertools.combinations(raters,2):
    pairs=[(v[a],v[b]) for v in by.values() if a in v and b in v]
    if not pairs: continue
    n=len(pairs); po=sum(x==y for x,y in pairs)/n
    pe=sum((sum(x==c for x,_ in pairs)/n)*(sum(y==c for _,y in pairs)/n) for c in ('correct','borderline','wrong'))
    print(f"{a} vs {b}: n={n} agreement={po:.3f} kappa={'n/a' if pe==1 else round((po-pe)/(1-pe),3)}")
for arm in sorted({r['arm'] for r in rows}):
    c=collections.Counter(r['answer_label'] for r in rows if r['arm']==arm)
    print(arm,dict(c))
