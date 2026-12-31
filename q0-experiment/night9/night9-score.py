#!/usr/bin/env python3
"""Night9 scorer: token-boundary alias match, factorial contrasts, cost.

An alias matches only as whole normalised tokens inside the normalised
answer, so alias 4 does not match answer 40 and alias India does not
match answer Indian. The original run used plain substring containment
and was misnamed strict; this corrected scorer was rerun on the same
data and the numbers did not change.
"""
import json, pathlib, re, unicodedata, math, sys
base = pathlib.Path(__file__).parent
def norm(s):
    s = unicodedata.normalize("NFKD", str(s)).casefold()
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", " ", s).strip()
gold = {}
for line in open(base/"night9-gold.jsonl"):
    r = json.loads(line); gold[r["id"]] = r
arms = {}
for arm in ["rr","pr","r0","p0"]:
    rows = [json.loads(l) for l in open(base/f"night9-ans-{arm}.jsonl")]
    ok = {}
    for r in rows:
        g = gold[r["id"]]
        aliases = [g["answer"]] + g.get("aliases", [])
        ans = norm(r.get("answer",""))
        ok[r["id"]] = any(norm(a) and f" {norm(a)} " in f" {ans} " for a in aliases)
    arms[arm] = (rows, ok)
    n = sum(ok.values()); N = len(rows)
    calls = sum(r.get("tool_calls",0) for r in rows)
    secs = sum(r.get("elapsed_seconds",0) for r in rows)
    chars = sum(len(str(r.get("answer",""))) for r in rows)
    print(f"{arm}: {n}/{N} = {n/N:.4f} calls={calls} secs={secs} chars={chars} "
          f"est_tokens={chars/4:.0f} calls_per_correct={calls/n if n else float('nan'):.2f} "
          f"secs_per_correct={secs/n if n else float('nan'):.1f}")
def rate(a): return sum(arms[a][1].values())/len(arms[a][0])
rr,pr,r0,p0 = rate("rr"),rate("pr"),rate("r0"),rate("p0")
print(f"primary order inside retrieval RR-PR = {(rr-pr)*100:.2f} pp")
print(f"retrieval main = {((rr+pr)/2-(r0+p0)/2)*100:.2f} pp")
print(f"order main = {((rr+r0)/2-(pr+p0)/2)*100:.2f} pp")
print(f"interaction = {((rr-pr)-(r0-p0))*100:.2f} pp")
# paired RR vs PR discordants
a,b = arms["rr"][1], arms["pr"][1]
print("RR only", sum(1 for k in a if a[k] and not b[k]),
      "PR only", sum(1 for k in a if b[k] and not a[k]))
for arm in arms:
    fails = [k for k,v in arms[arm][1].items() if not v]
    print(arm, "fails", fails)
