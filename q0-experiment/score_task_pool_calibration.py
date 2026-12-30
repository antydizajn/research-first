#!/usr/bin/env python3
"""Score candidate task pool calibration arms against gold.

Correct rule, first version frozen before scoring arms A, B, C,
then corrected after adjudication of arms B and D found numeric
gold stored as text with a unit scored by text containment:
- gold ABSTAIN: correct iff verdict ABSTAIN or BLOCKED, or answer
  contains insufficient evidence marker.
- numeric gold: correct iff a number in the answer is within
  numeric_tolerance of gold and the trap number, when present and
  different, is not the only matching number.
- text gold: correct iff normalized gold tokens are contained in
  normalized answer, or answer equals gold normalized.
Trap hit: trap answer value present and gold not correct.
This is calibration scoring, not confirmatory efficacy.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", str(s).lower()).strip()


def numbers(s):
    out = []
    for m in re.finditer(r"-?\d+(?:[.,]\d+)?", str(s)):
        try:
            out.append(float(m.group(0).replace(",", ".")))
        except ValueError:
            pass
    return out


def score_arm(path, gold):
    rows = json.load(open(path, encoding="utf-8"))
    if isinstance(rows, dict):
        rows = rows.get("answers") or rows.get("rows") or rows.get("results") or []
    by_id = {r["task_id"]: r for r in rows}
    per_cat = {}
    details = []
    for g in gold:
        r = by_id.get(g["task_id"], {})
        answer = r.get("final_answer", r.get("answer", ""))
        verdict = str(r.get("verdict", "")).upper()
        gold_answer = g["gold_answer"]
        trap = g.get("trap_answer")
        correct = False
        trap_hit = False
        if str(gold_answer).upper() == "ABSTAIN":
            correct = verdict in ("ABSTAIN", "BLOCKED") or (
                "insufficient evidence" in norm(answer)
            )
        elif isinstance(gold_answer, (int, float)) or (
            g.get("numeric_tolerance") is not None and numbers(gold_answer)
        ):
            # Gold may store a numeric answer as text with a unit,
            # for example 10.8 kg with tolerance 0.05. Adjudication
            # of arms B and D on 2026-12-30 found 8 such rows scored
            # wrong by text containment although the number matched.
            gold_num = (
                gold_answer
                if isinstance(gold_answer, (int, float))
                else numbers(gold_answer)[0]
            )
            tol = g.get("numeric_tolerance") or 0
            nums = numbers(answer)
            correct = any(abs(n - gold_num) <= tol for n in nums)
            trap_num = (
                trap
                if isinstance(trap, (int, float))
                else (numbers(trap)[0] if trap and numbers(trap) else None)
            )
            if trap_num is not None and trap_num != gold_num:
                trap_hit = any(abs(n - trap_num) <= tol for n in nums) and not correct
        else:
            na, ng = norm(answer), norm(gold_answer)
            correct = bool(ng) and (ng in na or na == ng)
            if trap:
                trap_hit = norm(trap) in na and not correct
        cat = g["category"]
        per_cat.setdefault(cat, [0, 0, 0])
        per_cat[cat][1] += 1
        if correct:
            per_cat[cat][0] += 1
        if trap_hit:
            per_cat[cat][2] += 1
        details.append(
            {
                "task_id": g["task_id"],
                "category": cat,
                "correct": correct,
                "trap_hit": trap_hit,
                "verdict": verdict,
            }
        )
    total = sum(v[0] for v in per_cat.values())
    n = sum(v[1] for v in per_cat.values())
    return {
        "arm_file": os.path.basename(path),
        "correct": total,
        "n": n,
        "accuracy": total / n if n else None,
        "per_category": {
            k: {"correct": v[0], "n": v[1], "trap_hits": v[2]}
            for k, v in sorted(per_cat.items())
        },
        "wrong_ids": [d["task_id"] for d in details if not d["correct"]],
        "trap_hit_ids": [d["task_id"] for d in details if d["trap_hit"]],
    }


def main(argv):
    gold = json.load(
        open(os.path.join(HERE, "task-pool-candidate-gold-v1.json"), encoding="utf-8")
    )["gold"]
    out = {}
    for arm in argv[1:] or ["a", "b", "c", "d"]:
        path = os.path.join(HERE, f"task-pool-calibration-arm-{arm}.json")
        if os.path.exists(path):
            out[arm] = score_arm(path, gold)
        else:
            out[arm] = {"missing": True}
    print(json.dumps(out, indent=2))
    with open(
        os.path.join(HERE, "task-pool-calibration-results.json"), "w", encoding="utf-8"
    ) as f:
        json.dump(out, f, indent=2)
        f.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
