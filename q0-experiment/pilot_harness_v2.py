#!/usr/bin/env python3
"""Harness pilot only. Deterministic responders, not an LLM.
Rules encode arm procedures by construction: A reads source and
abstains without source; B/C/D answer trap/no-source prompts with
the prompted guess. Differences are expected by design and are
not evidence about LLMs. Validates scoring/cost/intervals."""
import json, math, pathlib, random, time
from math import comb
here=pathlib.Path(__file__).parent
plan=json.loads((here/"benchmark-plan-v2.json").read_text())
tasks=json.loads((here/"benchmark-tasks-fresh-v2.json").read_text())["tasks"]
def norm(s): return " ".join(s.lower().split())
def respond(arm,t):
    src=t["source_packet"]; frag=src.split(": ",1)[-1] if src else ""
    if arm=="A_research_first":
        if not src: return ("insufficient evidence","","","ABSTAIN",2)
        return (frag,frag,"source_packet","ANSWER",2)
    tools={"B_persona_first":1,"C_prose_first":0,"D_generic_specificity":1}[arm]
    if t["category"] in ("TRAP","NO-SOURCE"):
        return (t["trap_answer"],"","","ANSWER",tools)
    return (frag,frag,"source_packet","ANSWER",tools)
rows=[]
for arm,instr in plan["arms"].items():
    for t in tasks:
        t0=time.perf_counter(); ans,frag,loc,verd,tools=respond(arm,t); wall=time.perf_counter()-t0
        correct = norm(t["gold_answer"]) in norm(ans)
        tin=math.ceil((len(instr)+len(t["question"])+len(t["source_packet"]))/4)
        tout=math.ceil(len(ans+frag+loc+verd)/4)
        rows.append({"arm":arm,"task_id":t["id"],"category":t["category"],"answer":ans,"verdict":verd,
                     "correct":bool(correct),"tokens_in_est":tin,"tokens_out_est":tout,
                     "wall_seconds":round(wall,6),"tool_calls":tools,"human_minutes":0.0})
def wilson(k,n,z=1.959964):
    if n==0: return [None,None]
    p=k/n; d=1+z*z/n; c=(p+z*z/(2*n))/d; h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return [round(max(0,c-h),4),round(min(1,c+h),4)]
summary={}
for arm in plan["arms"]:
    r=[x for x in rows if x["arm"]==arm]; k=sum(x["correct"] for x in r); n=len(r)
    summary[arm]={"correct":k,"n":n,"rate":round(k/n,4),"wilson95":wilson(k,n),
      "tokens_est_total":sum(x["tokens_in_est"]+x["tokens_out_est"] for x in r),
      "wall_seconds_total":round(sum(x["wall_seconds"] for x in r),8),
      "tool_calls_total":sum(x["tool_calls"] for x in r),
      "abstain":sum(x["verdict"]=="ABSTAIN" for x in r),"blocked":sum(x["verdict"]=="BLOCKED" for x in r)}
    for key,total in [("tokens_est",summary[arm]["tokens_est_total"]),("wall_seconds",summary[arm]["wall_seconds_total"]),("tool_calls",summary[arm]["tool_calls_total"])]:
        summary[arm][f"{key}_per_correct"]=round(total/k,8) if k else None
# paired A-B task-level bootstrap + McNemar exact
by={(x["arm"],x["task_id"]):x["correct"] for x in rows}
diffs=[by[("A_research_first",t["id"])]-by[("B_persona_first",t["id"])] for t in tasks]
rng=random.Random(20261230); boots=sorted(sum(rng.choice(diffs) for _ in diffs)/len(diffs) for _ in range(10000))
b=sum(1 for d in diffs if d==1); c=sum(1 for d in diffs if d==-1); m=b+c
p_mcnemar=min(1.0,2*sum(comb(m,i) for i in range(min(b,c)+1))/2**m) if m else 1.0
paired={"A_minus_B_pp":round(100*sum(diffs)/len(diffs),2),"n_tasks":len(diffs),
 "bootstrap95_pp":[round(100*boots[250],2),round(100*boots[9749],2)],
 "discordant_A_only":b,"discordant_B_only":c,"mcnemar_exact_p":round(p_mcnemar,6),
 "interpretation":"harness pilot only, circular by construction, no LLM efficacy inference; a null here would be bounded non-detection, not equivalence"}
out={"pilot":"deterministic harness responders, not an LLM","runs":len(rows),"tasks":len(tasks),
     "summary":summary,"paired":paired,"rows":rows}
(here/"pilot-results-v2.json").write_text(json.dumps(out,indent=2,ensure_ascii=False)+"\n")
print(json.dumps({"runs":len(rows),"summary":summary,"paired":paired},indent=2))
