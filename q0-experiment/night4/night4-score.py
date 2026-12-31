#!/usr/bin/env python3
import json, re, glob, math, collections, sys
import os
base=os.path.dirname(os.path.abspath(__file__))+'/'
gold={}
for f in sorted([base+'night4-gold-all.jsonl']):
    for line in open(f):
        if line.strip():
            r=json.loads(line); gold[r['id']]=r
arms=['research','persona','prose','generic']
res={}
for arm in arms:
    rows=[]
    for f in sorted(glob.glob(base+f'night4-ans-{arm}-all.jsonl')):
        for line in open(f):
            if line.strip(): rows.append(json.loads(line))
    res[arm]=rows
def score(ans,g):
    a=ans.lower()
    acc=g.get('accept') or []
    rej=g.get('reject') or []
    hits=sum(1 for p in acc if re.search(p,a,re.I))
    bad=sum(1 for p in rej if re.search(p,a,re.I))
    strict=1 if acc and hits==len(acc) and bad==0 else 0
    partial=(hits/len(acc) if acc else 0)
    if bad: partial=min(partial,0.5)
    return strict,partial,hits,len(acc),bad
out={}
per={}
for arm in arms:
    ss=[]; ps=[]; chars=[]; calls=[]
    for r in res[arm]:
        g=gold.get(r['id'])
        if not g: continue
        s,p,h,n,b=score(r.get('answer',''),g)
        ss.append(s); ps.append(p); chars.append(len(r.get('answer','')))
        calls.append(r.get('tool_calls',0) or 0)
        per.setdefault(r['id'],{})[arm]=s
    n=len(ss); k=sum(ss)
    # Wilson
    if n:
        ph=k/n; z=1.96; d=1+z*z/n; c=(ph+z*z/(2*n))/d; w=z*math.sqrt(ph*(1-ph)/n+z*z/(4*n*n))/d
        lo,hi=max(0,c-w),min(1,c+w)
    else: lo=hi=0
    out[arm]={'n':n,'strict':k,'strict_rate':round(k/n,4) if n else None,'wilson95':[round(lo,4),round(hi,4)],'partial_mean':round(sum(ps)/n,4) if n else None,'mean_chars':round(sum(chars)/n,1) if n else None,'tool_calls_total':sum(calls),'calls_per_strict':round(sum(calls)/k,2) if k else None}
print(json.dumps({'gold_n':len(gold),'arms':out},indent=1))
# paired research vs best baseline
base_arms=['persona','prose','generic']
best=max(base_arms,key=lambda a:out[a]['strict_rate'] or 0)
ids=[i for i in per if 'research' in per[i] and best in per[i]]
diff=[per[i]['research']-per[i][best] for i in ids]
print('best_baseline',best,'paired_n',len(ids),'diff_pp',round(100*sum(diff)/len(ids),2) if ids else None,'research_only',sum(1 for d in diff if d==1),'baseline_only',sum(1 for d in diff if d==-1))
# layer breakdown research
layers=collections.defaultdict(lambda:[0,0])
for r in res['research']:
    g=gold.get(r['id'])
    if g:
        s, *_ = score(r.get('answer',''),g); layers[g.get('layer','?')][0]+=s; layers[g.get('layer','?')][1]+=1
print('research_layers',dict(layers))
