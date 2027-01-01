#!/usr/bin/env python3
"""fix48 cost measurement from existing run files. Read-only recomputation.

Correct-answer denominators come from the published result files of each run
(night4-results.md, ready-set-results.md, night9-results.md,
night2-hard-results.md, night2b-hard-results.md). Everything else is summed
from the raw JSONL rows in the article folder. No token or money figure is
produced: no provider receipt exists in these files (checked below).

Layouts: this script sits either in the article folder itself or in
q0-experiment/fix48/ inside that folder, and it resolves the article
folder in both layouts. In the repository layout after a push, the
article folder and its JSONL census sit outside the repository, so the
script stops with a named boundary instead of counting the wrong folder.
"""
import glob
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))


def resolve_article_folder():
    candidates = [HERE, os.path.dirname(os.path.dirname(HERE))]
    for cand in candidates:
        if os.path.exists(os.path.join(cand, "night4-ans-generic-all.jsonl")):
            return cand
    raise SystemExit(
        "BOUNDARY: article-folder inputs not found beside this script or "
        "two levels up (night4-ans-generic-all.jsonl). The JSONL census "
        "behind the 6509-row denominator lives in the article folder "
        "outside the repository; run this script from that folder or "
        "from q0-experiment/fix48/ inside it."
    )


ARTICLE = resolve_article_folder()


def load(name):
    with open(os.path.join(ARTICLE, name), encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def per(total, correct):
    return round(total / correct, 4) if correct else None


# Token / money receipt census over every JSONL row in the article folder.
rows = 0
receipt_rows = 0
pattern = re.compile(
    r'"(tokens?(_in|_out)?|input_tokens|output_tokens|cost_usd|usd)"\s*:\s*[0-9]'
)
for path in glob.glob(os.path.join(ARTICLE, "*.jsonl")):
    with open(path, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            if line.strip():
                rows += 1
            if pattern.search(line):
                receipt_rows += 1
print(f"jsonl_rows={rows} numeric_token_or_cost_field_rows={receipt_rows}")

# night4: 128 fresh tasks x 4 arms, strict regex scorer.
correct4 = {"generic": 42, "persona": 40, "prose": 37, "research": 111}
for arm, correct in correct4.items():
    final = load(f"night4-ans-{arm}-all.jsonl")
    spent = load(f"night4-ans-{arm}-a.jsonl") + load(f"night4-ans-{arm}-b.jsonl")
    fix = f"night4-ans-{arm}-fix.jsonl"
    if os.path.exists(os.path.join(ARTICLE, fix)):
        spent += load(fix)
    tc = sum(r["tool_calls"] for r in final)
    tc_spent = sum(r["tool_calls"] for r in spent)
    chars = sum(len(r["answer"]) for r in final)
    chars_spent = sum(len(r["answer"]) for r in spent)
    print(
        f"night4 {arm} n={len(final)} correct={correct} tool_calls={tc} "
        f"tool_calls_spent_incl_rerun={tc_spent} calls_per_correct={per(tc, correct)} "
        f"answer_chars={chars} answer_chars_spent={chars_spent} "
        f"chars_per_correct={per(chars, correct)}"
    )
print(
    "night4 incremental research vs generic: extra_correct=69 "
    f"calls_per_extra_correct={round(275/69, 4)}"
)

# ready-set: 64 public tasks x 4 arms, equal retrieval. elapsed_seconds in
# each row repeats the whole arm-session wall time; count it once per arm.
strict = {"research": 42, "persona": 43, "prose": 41, "generic": 43}
semantic = {"research": 57, "persona": 59, "prose": 56, "generic": 57}
for arm in strict:
    data = load(f"ready-set-ans-{arm}.jsonl")
    tc = sum(r["tool_calls"] for r in data)
    chars = sum(len(r["answer"]) for r in data)
    elapsed_values = sorted({r["elapsed_seconds"] for r in data})
    arm_seconds = elapsed_values[0] if len(elapsed_values) == 1 else None
    print(
        f"ready-set {arm} n={len(data)} strict={strict[arm]} semantic={semantic[arm]} "
        f"tool_calls={tc} calls_per_strict={per(tc, strict[arm])} "
        f"calls_per_semantic={per(tc, semantic[arm])} answer_chars={chars} "
        f"chars_per_strict={per(chars, strict[arm])} "
        f"elapsed_distinct_values={elapsed_values} arm_seconds_counted_once={arm_seconds} "
        f"seconds_per_strict={per(arm_seconds, strict[arm]) if arm_seconds else None} "
        f"row_sum_elapsed_would_overcount={sum(r['elapsed_seconds'] for r in data)}"
    )

# night9: 32 tasks x 4 arms factorial. elapsed_seconds is 0 in every row.
correct9 = {"rr": 32, "pr": 32, "r0": 0, "p0": 0}
for arm, correct in correct9.items():
    data = load(f"night9-ans-{arm}.jsonl")
    tc = sum(r["tool_calls"] for r in data)
    chars = sum(len(r["answer"]) for r in data)
    print(
        f"night9 {arm} n={len(data)} correct={correct} tool_calls={tc} "
        f"calls_per_correct={per(tc, correct)} answer_chars={chars} "
        f"chars_per_correct={per(chars, correct)} "
        f"elapsed_distinct={sorted({r['elapsed_seconds'] for r in data})}"
    )

# night2 + night2b: 40 tasks x 4 arms, ceiling 40/40 in every arm.
for arm in ["generic", "persona", "prose", "research"]:
    data = load(f"night2-arm-{arm}-answers.jsonl") + load(
        f"night2b-arm-{arm}-answers.jsonl"
    )
    tc = sum(r["tool_calls"] for r in data)
    retrieval = sum(
        len(r["retrieval_events"])
        if isinstance(r["retrieval_events"], list)
        else r["retrieval_events"]
        for r in data
    )
    chars_prompt = sum(r["chars_prompt"] for r in data)
    chars_answer = sum(r["chars_answer"] for r in data)
    verified = all(
        r["chars_prompt"] == len(r["prompt_pl"])
        and r["chars_answer"] == len(r["answer_pl"])
        for r in data
    )
    print(
        f"night2+2b {arm} n={len(data)} correct=40 tool_calls={tc} "
        f"calls_per_correct={per(tc, 40)} retrieval={retrieval} "
        f"retrieval_per_correct={per(retrieval, 40)} "
        f"chars_prompt_per_correct={per(chars_prompt, 40)} "
        f"chars_answer_per_correct={per(chars_answer, 40)} "
        f"char_fields_match_text={verified}"
    )
