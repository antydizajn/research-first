#!/usr/bin/env python3
"""Adversarial tests for fix48-gate-checker.py.

Each mutation is an attack on the checker: a ledger that a lazy or
dishonest gate record would want accepted. Every mutation must be
REJECTED, and the unmutated ledger must be accepted. Run:
  python3 fix48-gate-checker-tests.py
Exit 0 only if all attacks are rejected and the valid ledger passes.
"""
import copy
import hashlib
import importlib.util
import json
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location(
    "checker", os.path.join(HERE, "fix48-gate-checker.py"))
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)

ARTEFACT = ("# Title line\n"
            "The method does not prove the claim in general.\n"
            "Results: 111/128 against 42/128 on fresh facts.\n"
            "Human labels of own answers: 0, still open.\n").encode("utf-8")
ART_H = checker.sha256_hex(ARTEFACT)
PLAN_H = checker.sha256_hex(b"frozen attack plan bytes")


def evidence(quote, ls, le):
    return {"artefact_sha256": ART_H, "line_start": ls, "line_end": le,
            "quote": quote,
            "quote_sha256": checker.sha256_hex(quote.encode("utf-8"))}


def base_entries():
    common = {
        "schema_version": "fix48-gate/2",
        "round_id": "fix48-test-round",
        "artefact": {"path": "paper/manuscript.md", "sha256": ART_H},
        "canon": {"name": "bramka-redteam", "version": "1.2.0",
                  "body_sha256": "e" * 64},
        "plan": {"path": "gate/fix48-attack-plan.md", "sha256": PLAN_H,
                 "frozen_time": "2027-01-01T04:00:00+01:00",
                 "attack_ids": ["A1", "A2"],
                 "classes": ["1-main-claim", "2-evidence"]},
        "external_anchor": {
            "system": "rfc3161-tsa-example",
            "locator": "https://tsa.example.invalid/receipt/123",
            "commitment_sha256": checker.commitment(PLAN_H, ART_H),
            "receipt_sha256": "a" * 64,
            "anchored_time": "2027-01-01T04:05:00+01:00"},
        "prev_hash_basis": checker.PREV_BASIS,
    }
    frozen = dict(copy.deepcopy(common), entry_type="plan_frozen", prev_entry_sha256=None)
    frozen["entry_sha256"] = checker.entry_hash(frozen)
    frozen_line = checker.canonical(frozen)
    verdict = dict(
        copy.deepcopy(common), entry_type="verdict",
        reviewers=[
            {"reviewer_id": "rev-a", "session_id": "sess-a",
             "role": "independent", "model": "model-x"},
            {"reviewer_id": "rev-b", "session_id": "sess-b",
             "role": "independent", "model": "model-y"}],
        attack_window={"started": "2027-01-01T04:10:00+01:00",
                       "finished": "2027-01-01T05:10:00+01:00"},
        attacks=[
            {"attack_id": "A1", "class": "1-main-claim", "verdict": "PASS",
             "reviewer_id": "rev-a",
             "failure_scenario": "Abstract claims more than results support.",
             "evidence": [evidence(
                 "The method does not prove the claim in general.", 2, 2)]},
            {"attack_id": "A2", "class": "2-evidence", "verdict": "PASS",
             "reviewer_id": "rev-b",
             "failure_scenario": "Denominator inflated or labels hidden.",
             "evidence": [evidence(
                 "Human labels of own answers: 0, still open.", 4, 4)]}],
        denominator={"planned": 2, "executed": 2},
        verdict="PASS", verdict_time="2027-01-01T05:15:00+01:00",
        waiver=None,
        prev_entry_sha256=checker.sha256_hex(frozen_line))
    verdict["entry_sha256"] = checker.entry_hash(verdict)
    return [frozen, verdict]


def write_ledger(entries, directory):
    path = os.path.join(directory, "ledger.jsonl")
    with open(path, "wb") as fh:
        for e in entries:
            fh.write(checker.canonical(e) + b"\n")
    return path


def reseal(entries):
    """Recompute entry hashes and chain after a mutation, so rejection
    must come from the semantic rule under attack, not a stale hash.
    (The stale-hash attack itself is tested separately, unresealed.)"""
    prev = None
    for e in entries:
        e["prev_entry_sha256"] = prev
        e["entry_sha256"] = checker.entry_hash(e)
        prev = checker.sha256_hex(checker.canonical(e))
    return entries


def expect_reject(name, entries, directory, reseal_first=True):
    entries = copy.deepcopy(entries)
    if reseal_first:
        reseal(entries)
    path = write_ledger(entries, directory)
    try:
        checker.validate_ledger(path, ARTEFACT)
    except checker.Reject as r:
        print(f"REJECTED  {name}: {r}")
        return True
    print(f"ACCEPTED  {name}: ATTACK SUCCEEDED, checker is too weak")
    return False


def main():
    results = []
    with tempfile.TemporaryDirectory() as d:
        valid = base_entries()
        path = write_ledger(valid, d)
        n = checker.validate_ledger(path, ARTEFACT)
        print(f"ACCEPTED  valid ledger ({n} entries), as required")
        results.append(n == 2)

        def mut(name, fn, reseal_first=True):
            entries = base_entries()
            fn(entries)
            results.append(expect_reject(name, entries, d, reseal_first))

        mut("quote not in artefact",
            lambda e: e[1]["attacks"][0]["evidence"][0].update(
                quote="The method proves the claim in general, fully.",
                quote_sha256=checker.sha256_hex(
                    b"The method proves the claim in general, fully.")))
        mut("quote real but wrong lines",
            lambda e: e[1]["attacks"][0]["evidence"][0].update(
                line_start=3, line_end=3))
        mut("quote hash mismatch",
            lambda e: e[1]["attacks"][0]["evidence"][0].update(
                quote_sha256="0" * 64))
        mut("evidence cites other artefact",
            lambda e: e[1]["attacks"][0]["evidence"][0].update(
                artefact_sha256="f" * 64))
        mut("attack without evidence",
            lambda e: e[1]["attacks"][0].update(evidence=[]))
        mut("placeholder quote unavailable",
            lambda e: e[1]["attacks"][0].update(evidence=[evidence(
                "quote unavailable in coordinator record", 2, 2)]))
        mut("PASS declared over a FAIL attack",
            lambda e: e[1]["attacks"][1].update(verdict="FAIL"))
        mut("PASS declared over a BLOCKED attack",
            lambda e: e[1]["attacks"][1].update(verdict="BLOCKED"))
        mut("planned attack silently dropped",
            lambda e: (e[1]["attacks"].pop(),
                       e[1].update(denominator={"planned": 2, "executed": 1})))
        mut("denominator planned shrunk after freeze",
            lambda e: e[1].update(denominator={"planned": 1, "executed": 2}))
        mut("unplanned extra attack added",
            lambda e: e[1]["attacks"].append(
                dict(e[1]["attacks"][0], attack_id="A9")))
        mut("duplicate attack id",
            lambda e: e[1]["attacks"].append(
                copy.deepcopy(e[1]["attacks"][0])))
        mut("one reviewer only, PASS",
            lambda e: e[1].update(reviewers=e[1]["reviewers"][:1],
                                  attacks=[dict(a, reviewer_id="rev-a")
                                           for a in e[1]["attacks"]]))
        mut("two reviewers, one session",
            lambda e: e[1]["reviewers"][1].update(session_id="sess-a"))
        mut("author self-check counted for PASS",
            lambda e: e[1]["reviewers"][1].update(role="author_self_check"))
        mut("waiver smuggled into PASS",
            lambda e: e[1].update(waiver={"by": "Paulina", "scope": "all"}))
        mut("plan frozen after attack start",
            lambda e: [x["plan"].update(
                frozen_time="2027-01-01T04:30:00+01:00") for x in e])
        mut("anchor after attack start",
            lambda e: [x["external_anchor"].update(
                anchored_time="2027-01-01T04:30:00+01:00") for x in e])
        mut("anchor commitment binds other plan",
            lambda e: [x["external_anchor"].update(
                commitment_sha256=checker.commitment("b" * 64, ART_H))
                for x in e])
        mut("anchor system is the repo itself",
            lambda e: [x["external_anchor"].update(system="repo") for x in e])
        mut("anchor locator is a local path",
            lambda e: [x["external_anchor"].update(
                locator="gate/anchor.txt") for x in e])
        def plan_swap(e):
            e[1]["plan"].update(sha256="c" * 64)
            e[1]["external_anchor"].update(
                commitment_sha256=checker.commitment("c" * 64, ART_H))
        mut("verdict plan differs from frozen plan", plan_swap)
        mut("verdict without frozen plan entry",
            lambda e: e.pop(0))
        mut("class coverage faked",
            lambda e: e[1]["attacks"][1].update(**{"class": "1-main-claim"}))
        mut("unknown field smuggled in",
            lambda e: e[1].update(trust_me=True))
        mut("entry edited after sealing (stale hash)",
            lambda e: e[1].update(verdict_time="2027-01-01T06:15:00+01:00"),
            reseal_first=False)
        def chain_forge(e):
            e[1].update(prev_entry_sha256="d" * 64)
            e[1]["entry_sha256"] = checker.entry_hash(e[1])
        mut("chain link forged (resealed, wrong prev)", chain_forge,
            reseal_first=False)
        mut("naive timestamp without timezone",
            lambda e: e[1].update(verdict_time="2027-01-01T05:15:00"))
        mut("short quote that matches anything",
            lambda e: e[1]["attacks"][0].update(
                evidence=[evidence("Results:", 3, 3)]))

        # duplicate JSON key attack, raw line level
        raw = checker.canonical(base_entries()[0]).decode()
        dup = raw[:-1] + ',"round_id":"other"}'
        path = os.path.join(d, "dup.jsonl")
        open(path, "w").write(dup + "\n")
        try:
            checker.validate_ledger(path, ARTEFACT)
            print("ACCEPTED  duplicate JSON key: ATTACK SUCCEEDED")
            results.append(False)
        except checker.Reject as r:
            print(f"REJECTED  duplicate JSON key: {r}")
            results.append(True)

        # legacy inventory sanity on a synthetic old-format ledger
        legacy = os.path.join(d, "legacy.jsonl")
        with open(legacy, "w") as fh:
            fh.write(json.dumps({"verdict": "PASS", "denominator": "2/2",
                                 "per_attack": {
                                     "a1": "PASS quote: real quoted text here",
                                     "a2": "PASS"}}) + "\n")
            fh.write(json.dumps({"verdict": "FAIL", "denominator": "1/1",
                                 "per_attack_quoted_evidence": {
                                     "a1": "FAIL, quote unavailable"}}) + "\n")
        inv = checker.inventory([legacy])[legacy]
        ok = (inv["attacks_in_denominator"] == 3
              and inv["cited_evidence_in_verdict_entry"] == 1)
        print(f"{'OK       ' if ok else 'WRONG    '} legacy inventory: {inv}")
        results.append(ok)

    passed = sum(results)
    print(f"\n{passed}/{len(results)} checks behave as required")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
