"""Nominal Krippendorff alpha for Q0 v13, clustered bootstrap by task.
Input JSONL records: {"task_id":..., "ratings":[0/1,0/1]} two independent ratings.
Alpha computed on independent ratings only, never adjudication."""
import json, random, sys
from collections import Counter

def alpha_nominal(units):
    # units: list of rating lists (>=2 each); coincidence matrix method
    vals=sorted({v for u in units for v in u})
    o={ (c,k):0.0 for c in vals for k in vals }
    n=0.0
    for u in units:
        m=len(u)
        if m<2: continue
        cnt=Counter(u)
        for c in vals:
            for k in vals:
                pairs=cnt[c]*(cnt[k]-(1 if c==k else 0))
                o[(c,k)]+=pairs/(m-1)
        n+=m
    if n==0: raise ValueError("no pairable ratings")
    nc={c:sum(o[(c,k)] for k in vals) for c in vals}
    do=sum(o[(c,k)] for c in vals for k in vals if c!=k)/n
    de=sum(nc[c]*nc[k] for c in vals for k in vals if c!=k)/(n*(n-1))
    if de==0: return 1.0
    return 1-do/de

def clustered_bootstrap(records, reps=2000, seed=20270102):
    by={}
    for r in records: by.setdefault(r["task_id"],[]).append(r["ratings"])
    tasks=list(by)
    rng=random.Random(seed); stats=[]
    for _ in range(reps):
        units=[]
        for _ in tasks: units+=by[rng.choice(tasks)]
        try: stats.append(alpha_nominal(units))
        except ValueError: pass
    stats.sort()
    return stats[int(0.025*len(stats))], stats[int(0.975*len(stats))-1]

def gate(a):
    return "PASS" if a>=0.800 else ("TENTATIVE" if a>=0.667 else "FAILED_MEASUREMENT")

if __name__=="__main__":
    recs=[json.loads(l) for l in open(sys.argv[1]) if l.strip()]
    a=alpha_nominal([r["ratings"] for r in recs])
    lo,hi=clustered_bootstrap(recs)
    flat=[v for r in recs for v in r["ratings"]]
    print(json.dumps({"alpha":a,"ci95_clustered_by_task":[lo,hi],"gate":gate(a),
      "records":len(recs),"raw_agreement":sum(r["ratings"][0]==r["ratings"][1] for r in recs)/len(recs),
      "prevalence_correct":sum(flat)/len(flat),"marginals":dict(Counter(flat))},indent=2))
