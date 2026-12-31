#!/usr/bin/env python3
"""Research-first demonstrator: one case, three audited outcomes.

Runs one question through research records, claims and the scorer-v2
audit, and prints PASS, FAIL or BLOCKED. BLOCKED is this demonstrator's
name for scorer-v2 verdict INCONCLUSIVE (missing gold, answer or
fragments): the audit cannot decide, so it must not pass. The mapping
is applied here only; scorer-v2 itself is not renamed or copied, it is
loaded from ../scorer-v2/score_evidence.py.

Usage:
  python3 demonstrator.py              # all three scenarios, one command
  python3 demonstrator.py pass|fail|blocked
  python3 demonstrator.py --json       # machine-readable report

Exit code: 0 when every requested scenario matches its expected
verdict, 1 on a mismatch, 2 when the scorer or scenario file is
missing or unreadable (reported as BLOCKED, never as PASS).
No network access: sources are declared records in scenarios.json.
"""
import argparse
import importlib.util
import json
import pathlib
import sys

sys.dont_write_bytecode = True

HERE = pathlib.Path(__file__).resolve().parent
SCORER_PATH = HERE.parent / "scorer-v2" / "score_evidence.py"
SCENARIOS_PATH = HERE / "scenarios.json"
VERDICT_MAP = {"PASS": "PASS", "FAIL": "FAIL", "INCONCLUSIVE": "BLOCKED"}


class BlockedError(Exception):
    """The audit cannot run at all; verdict is BLOCKED, never PASS."""


def load_scorer(path=SCORER_PATH):
    if not path.is_file():
        raise BlockedError(f"scorer not found: {path}")
    spec = importlib.util.spec_from_file_location("score_evidence", path)
    if spec is None or spec.loader is None:
        raise BlockedError(f"scorer not loadable: {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    if not callable(getattr(module, "score_row", None)):
        raise BlockedError(f"scorer has no score_row: {path}")
    return module


def load_case(path=SCENARIOS_PATH):
    try:
        case = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise BlockedError(f"scenario file unreadable: {path}: {exc}")
    if not isinstance(case, dict) or not case.get("question") \
            or not isinstance(case.get("scenarios"), list) \
            or not case["scenarios"]:
        raise BlockedError(f"scenario file malformed: {path}")
    return case


def run_scenario(scorer, scenario):
    scored = scorer.score_row(scenario["row"])
    raw = scored["verdict"]
    verdict = VERDICT_MAP.get(raw, "BLOCKED")
    return {
        "name": scenario["name"],
        "expected": scenario["expected"],
        "verdict": verdict,
        "scorer_verdict": raw,
        "match": verdict == scenario["expected"],
        "what_changes": scenario.get("what_changes", ""),
        "answer": scenario["row"].get("answer"),
        "gold": scenario["row"].get("gold"),
        "evidence": scenario["row"].get("evidence", []),
        "claims": scenario["row"].get("claims", []),
        "events": scenario["row"].get("events", []),
        "layers": scored["layers"],
        "outcome": scored["outcome"],
    }


def run(names=None, scorer=None, case=None):
    scorer = scorer if scorer is not None else load_scorer()
    case = case if case is not None else load_case()
    wanted = names or [s["name"] for s in case["scenarios"]]
    by_name = {s["name"]: s for s in case["scenarios"]}
    unknown = [n for n in wanted if n not in by_name]
    if unknown:
        raise BlockedError(
            f"unknown scenario(s): {', '.join(unknown)}; "
            f"available: {', '.join(by_name)}")
    results = [run_scenario(scorer, by_name[n]) for n in wanted]
    return {"question": case["question"], "note": case.get("note", ""),
            "results": results,
            "all_match": all(r["match"] for r in results)}


def render(report):
    lines = [f"Question: {report['question']}", ""]
    for r in report["results"]:
        lines.append(f"=== Scenario: {r['name']} "
                     f"(expected {r['expected']}) ===")
        if r["what_changes"]:
            lines.append(f"What changes: {r['what_changes']}")
        lines.append("Research (declared source records, no live fetch):")
        for e in r["evidence"] or []:
            lines.append(
                f"  - [{e.get('source_id')}] {e.get('locator')} "
                f"retrieved {e.get('retrieved_at')}, scope "
                f"{e.get('scope')}, sha256 {str(e.get('sha256'))[:12]}...")
            lines.append(f"    fragment: {e.get('fragment')!r}")
        if not r["evidence"]:
            lines.append("  - (none)")
        lines.append("Tool events, in order:")
        for ev in r["events"]:
            lines.append(f"  - {ev.get('tool')} -> {ev.get('target')}")
        lines.append(f"Answer: {r['answer']!r}  gold: {r['gold']!r}")
        lines.append("Claims:")
        for c in r["claims"] or []:
            lines.append(f"  - {c.get('text')!r} "
                         f"cites {c.get('evidence_ids')}")
        if not r["claims"]:
            lines.append("  - (none)")
        lines.append("Audit (scorer-v2 layers, none raises another):")
        for layer, data in r["layers"].items():
            lines.append(f"  - {layer}: {data['status']}")
            for reason in data.get("reasons", []):
                lines.append(f"      {reason}")
        lines.append(
            f"Outcome: answer_correct="
            f"{r['outcome'].get('answer_correct')}, "
            f"cost={r['outcome'].get('cost')}")
        lines.append(
            f"Verdict: {r['verdict']} (scorer-v2: {r['scorer_verdict']})"
            f" - {'matches expected' if r['match'] else 'MISMATCH'}")
        lines.append("")
    matched = sum(1 for r in report["results"] if r["match"])
    lines.append(f"Summary: {matched}/{len(report['results'])} scenarios "
                 f"match their expected verdict.")
    lines.append("Boundary: PASS means the row is internally consistent "
                 "under scorer-v2; provenance outside the row, gold "
                 "origin and statements outside the claims list are "
                 "not verified. BLOCKED is INCONCLUSIVE renamed at "
                 "this layer only.")
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("scenario", nargs="?", default=None,
                    help="pass, fail or blocked; default: all three")
    ap.add_argument("--json", action="store_true",
                    help="print the report as JSON")
    args = ap.parse_args(argv)
    try:
        report = run([args.scenario] if args.scenario else None)
    except BlockedError as exc:
        print(f"Verdict: BLOCKED - {exc}")
        return 2
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(render(report))
    return 0 if report["all_match"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
