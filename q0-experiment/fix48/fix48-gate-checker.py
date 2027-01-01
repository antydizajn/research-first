#!/usr/bin/env python3
"""fix48 gate checker: deterministic validation of gate ledger entries v2.

What this proves: structure, hash chain, time ordering (plan frozen and
externally anchored before the attack window), denominator arithmetic,
verdict recomputation from per-attack verdicts, and - when the artefact
file is supplied - that every cited quote occurs verbatim inside the
claimed line range of the exact artefact bytes.

What this does NOT prove: that a quote semantically supports a verdict,
that reviewers were independent in the real world (only that distinct
reviewer/session identifiers were declared), or that an external anchor
exists live (only that a receipt hash and locator were recorded and the
commitment binds plan hash + artefact hash). Live anchor verification is
a separate step against the named external system.

Stdlib only. Exit 0 = valid, 1 = rejected, 2 = usage/IO error.
"""
import argparse
import hashlib
import json
import re
import sys
from datetime import datetime

SCHEMA_VERSION = "fix48-gate/2"
HEX64 = re.compile(r"^[0-9a-f]{64}$")
PLACEHOLDERS = ("quote unavailable", "unavailable", "tbd", "todo", "n/a", "none", "-")
FORBIDDEN_ANCHOR_SYSTEMS = {"self", "local", "repo", "repository", "none", "ledger", ""}
TOP_FIELDS = {
    "schema_version", "entry_type", "round_id", "artefact", "canon", "plan",
    "external_anchor", "reviewers", "attack_window", "attacks",
    "denominator", "verdict", "verdict_time", "waiver",
    "prev_entry_sha256", "prev_hash_basis", "entry_sha256",
}
PREV_BASIS = "sha256 of previous ledger line bytes without newline; null for first entry"


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def canonical(obj) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False).encode("utf-8")


def entry_hash(entry: dict) -> str:
    return sha256_hex(canonical({k: v for k, v in entry.items()
                                 if k != "entry_sha256"}))


def commitment(plan_sha256: str, artefact_sha256: str) -> str:
    return sha256_hex(f"{plan_sha256}:{artefact_sha256}".encode("ascii"))


class Reject(Exception):
    pass


def fail(code, msg):
    raise Reject(f"{code}: {msg}")


def parse_time(value, field):
    if not isinstance(value, str):
        fail("TIME", f"{field} must be an ISO-8601 string")
    try:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        fail("TIME", f"{field} is not ISO-8601: {value!r}")
    if dt.tzinfo is None:
        fail("TIME", f"{field} lacks a timezone: {value!r}")
    return dt


def require(cond, code, msg):
    if not cond:
        fail(code, msg)


def check_hex(value, field):
    require(isinstance(value, str) and HEX64.match(value), "HASH",
            f"{field} must be 64 lowercase hex chars")


def validate_entry(e, artefact_bytes=None):
    require(isinstance(e, dict), "SCHEMA", "entry must be a JSON object")
    unknown = set(e) - TOP_FIELDS
    require(not unknown, "SCHEMA", f"unknown top-level fields: {sorted(unknown)}")
    require(e.get("schema_version") == SCHEMA_VERSION, "SCHEMA",
            f"schema_version must be {SCHEMA_VERSION}")
    require(e.get("entry_type") in ("plan_frozen", "verdict"), "SCHEMA",
            "entry_type must be plan_frozen or verdict")
    require(isinstance(e.get("round_id"), str) and e["round_id"], "SCHEMA",
            "round_id required")
    require(e.get("prev_hash_basis") == PREV_BASIS, "CHAIN",
            "prev_hash_basis must declare the exact basis")
    prev = e.get("prev_entry_sha256")
    require(prev is None or (isinstance(prev, str) and HEX64.match(prev)),
            "CHAIN", "prev_entry_sha256 must be null or sha256 hex")
    check_hex(e.get("entry_sha256"), "entry_sha256")
    require(e["entry_sha256"] == entry_hash(e), "ENTRY_HASH",
            "entry_sha256 does not recompute from canonical JSON")

    art = e.get("artefact") or {}
    require(isinstance(art.get("path"), str) and art["path"], "SCHEMA",
            "artefact.path required")
    check_hex(art.get("sha256"), "artefact.sha256")
    if artefact_bytes is not None:
        require(sha256_hex(artefact_bytes) == art["sha256"], "ARTEFACT_HASH",
                "supplied artefact bytes do not hash to artefact.sha256")

    canon = e.get("canon") or {}
    require(canon.get("name") and canon.get("version"), "SCHEMA",
            "canon.name and canon.version required")
    check_hex(canon.get("body_sha256"), "canon.body_sha256")

    plan = e.get("plan") or {}
    require(isinstance(plan.get("path"), str) and plan["path"], "SCHEMA",
            "plan.path required")
    check_hex(plan.get("sha256"), "plan.sha256")
    frozen = parse_time(plan.get("frozen_time"), "plan.frozen_time")
    attack_ids = plan.get("attack_ids")
    require(isinstance(attack_ids, list) and attack_ids
            and all(isinstance(a, str) and a for a in attack_ids), "PLAN",
            "plan.attack_ids must be a non-empty list of strings")
    require(len(set(attack_ids)) == len(attack_ids), "PLAN",
            "plan.attack_ids contain duplicates")
    classes = plan.get("classes")
    require(isinstance(classes, list) and classes
            and all(isinstance(c, str) and c for c in classes), "PLAN",
            "plan.classes must be a non-empty list of strings")
    require(len(set(classes)) == len(classes), "PLAN",
            "plan.classes contain duplicates")

    anchor = e.get("external_anchor") or {}
    system = str(anchor.get("system", "")).strip().lower()
    require(system not in FORBIDDEN_ANCHOR_SYSTEMS, "ANCHOR",
            "external_anchor.system must name a system outside this repo")
    locator = anchor.get("locator", "")
    require(isinstance(locator, str)
            and (locator.startswith("https://") or locator.startswith("urn:")),
            "ANCHOR", "external_anchor.locator must be an https URL or URN")
    check_hex(anchor.get("commitment_sha256"), "external_anchor.commitment_sha256")
    require(anchor["commitment_sha256"] == commitment(plan["sha256"], art["sha256"]),
            "ANCHOR", "commitment does not bind plan sha256 + artefact sha256")
    check_hex(anchor.get("receipt_sha256"), "external_anchor.receipt_sha256")
    anchored = parse_time(anchor.get("anchored_time"),
                          "external_anchor.anchored_time")
    require(frozen <= anchored, "TIME_ORDER",
            "anchor time precedes plan freeze time")

    if e["entry_type"] == "plan_frozen":
        for banned in ("attacks", "verdict", "verdict_time", "attack_window",
                       "denominator"):
            require(banned not in e, "SCHEMA",
                    f"plan_frozen entry must not carry {banned}")
        return

    # verdict entry
    reviewers = e.get("reviewers")
    require(isinstance(reviewers, list) and reviewers, "REVIEWERS",
            "reviewers must be a non-empty list")
    by_id = {}
    for r in reviewers:
        require(isinstance(r, dict) and r.get("reviewer_id")
                and r.get("session_id"), "REVIEWERS",
                "each reviewer needs reviewer_id and session_id")
        require(r.get("role") in ("independent", "author_self_check"),
                "REVIEWERS", "reviewer role must be independent or author_self_check")
        require(r["reviewer_id"] not in by_id, "REVIEWERS",
                "duplicate reviewer_id")
        by_id[r["reviewer_id"]] = r
    sessions = [r["session_id"] for r in reviewers]
    require(len(set(sessions)) == len(sessions), "REVIEWERS",
            "reviewers share a session_id; declared independence fails")
    independent = [r for r in reviewers if r["role"] == "independent"]

    window = e.get("attack_window") or {}
    started = parse_time(window.get("started"), "attack_window.started")
    finished = parse_time(window.get("finished"), "attack_window.finished")
    require(anchored < started, "TIME_ORDER",
            "attack window must start after the external anchor")
    require(frozen < started, "TIME_ORDER",
            "attack window must start after the plan freeze")
    require(started <= finished, "TIME_ORDER", "attack window inverted")
    verdict_time = parse_time(e.get("verdict_time"), "verdict_time")
    require(finished <= verdict_time, "TIME_ORDER",
            "verdict_time precedes end of attack window")

    attacks = e.get("attacks")
    require(isinstance(attacks, list), "ATTACKS", "attacks must be a list")
    seen = []
    for a in attacks:
        require(isinstance(a, dict), "ATTACKS", "attack must be an object")
        aid = a.get("attack_id")
        require(aid in attack_ids, "ATTACKS",
                f"attack {aid!r} was not in the frozen plan")
        require(aid not in seen, "ATTACKS", f"duplicate attack {aid!r}")
        seen.append(aid)
        require(a.get("class") in classes, "ATTACKS",
                f"attack {aid} class not in frozen plan classes")
        require(a.get("verdict") in ("PASS", "FAIL", "BLOCKED"), "ATTACKS",
                f"attack {aid} verdict must be PASS, FAIL or BLOCKED")
        require(isinstance(a.get("failure_scenario"), str)
                and len(a["failure_scenario"].strip()) >= 20, "ATTACKS",
                f"attack {aid} needs a failure_scenario of >=20 chars")
        reviewer = by_id.get(a.get("reviewer_id"))
        require(reviewer is not None, "REVIEWERS",
                f"attack {aid} reviewer_id not declared")
        evidence = a.get("evidence")
        require(isinstance(evidence, list) and evidence, "EVIDENCE",
                f"attack {aid} has no cited evidence")
        for ev in evidence:
            require(isinstance(ev, dict), "EVIDENCE", "evidence must be an object")
            require(ev.get("artefact_sha256") == art["sha256"], "EVIDENCE",
                    f"attack {aid} evidence cites a different artefact hash")
            quote = ev.get("quote")
            require(isinstance(quote, str) and len(quote.strip()) >= 20,
                    "EVIDENCE", f"attack {aid} quote missing or under 20 chars")
            require(quote.strip().lower() not in PLACEHOLDERS
                    and "unavailable" not in quote.lower(), "EVIDENCE",
                    f"attack {aid} quote is a placeholder")
            check_hex(ev.get("quote_sha256"), "evidence.quote_sha256")
            require(ev["quote_sha256"] == sha256_hex(quote.encode("utf-8")),
                    "EVIDENCE", f"attack {aid} quote_sha256 mismatch")
            ls, le = ev.get("line_start"), ev.get("line_end")
            require(isinstance(ls, int) and isinstance(le, int)
                    and 1 <= ls <= le, "EVIDENCE",
                    f"attack {aid} line range invalid")
            if artefact_bytes is not None:
                lines = artefact_bytes.decode("utf-8").splitlines()
                require(le <= len(lines), "EVIDENCE",
                        f"attack {aid} line_end beyond artefact")
                span = "\n".join(lines[ls - 1:le])
                require(quote in span, "EVIDENCE",
                        f"attack {aid} quote not verbatim in claimed lines")

    denom = e.get("denominator") or {}
    require(denom.get("planned") == len(attack_ids), "DENOMINATOR",
            "denominator.planned must equal frozen plan attack count")
    require(denom.get("executed") == len(attacks), "DENOMINATOR",
            "denominator.executed must equal attacks present")
    covered = {a["class"] for a in attacks}
    if denom["executed"] == denom["planned"]:
        require(set(seen) == set(attack_ids), "DENOMINATOR",
                "executed attacks differ from frozen plan attack_ids")
        require(covered == set(classes), "DENOMINATOR",
                "a planned class has no executed attack")

    verdicts = [a["verdict"] for a in attacks]
    if "FAIL" in verdicts:
        expected = "FAIL"
    elif "BLOCKED" in verdicts or denom["executed"] < denom["planned"]:
        expected = "BLOCKED"
    else:
        expected = "PASS"
    require(e.get("verdict") == expected, "VERDICT",
            f"declared verdict {e.get('verdict')!r} != recomputed {expected!r}")
    if expected == "PASS":
        require(len(independent) >= 2, "REVIEWERS",
                "PASS needs at least two independent reviewers")
        for a in attacks:
            require(by_id[a["reviewer_id"]]["role"] == "independent",
                    "REVIEWERS", "PASS attack executed by non-independent reviewer")
        require(e.get("waiver") is None, "WAIVER",
                "PASS with a waiver is not a PASS; record FAIL/BLOCKED plus waiver")


def no_dup_object(pairs):
    obj = {}
    for k, v in pairs:
        if k in obj:
            fail("SCHEMA", f"duplicate JSON key {k!r}")
        obj[k] = v
    return obj


def validate_ledger(path, artefact_bytes=None):
    raw = open(path, "rb").read()
    lines = [l for l in raw.split(b"\n") if l.strip()]
    require(lines, "SCHEMA", "ledger is empty")
    prev_line_hash = None
    frozen_rounds = {}
    for i, line in enumerate(lines, 1):
        try:
            entry = json.loads(line.decode("utf-8"),
                               object_pairs_hook=no_dup_object)
        except Reject:
            raise
        except Exception as exc:
            fail("SCHEMA", f"line {i} is not valid UTF-8 JSON: {exc}")
        try:
            validate_entry(entry, artefact_bytes)
        except Reject as r:
            fail(str(r).split(":", 1)[0], f"line {i}: {r}")
        require(entry["prev_entry_sha256"] == prev_line_hash, "CHAIN",
                f"line {i} prev_entry_sha256 does not match previous line hash")
        prev_line_hash = sha256_hex(line)
        if entry["entry_type"] == "plan_frozen":
            frozen_rounds[entry["round_id"]] = entry
        else:
            plan_entry = frozen_rounds.get(entry["round_id"])
            require(plan_entry is not None, "PLAN",
                    f"line {i} verdict has no earlier plan_frozen entry")
            require(plan_entry["plan"]["sha256"] == entry["plan"]["sha256"]
                    and plan_entry["artefact"]["sha256"]
                    == entry["artefact"]["sha256"]
                    and plan_entry["external_anchor"]["commitment_sha256"]
                    == entry["external_anchor"]["commitment_sha256"],
                    "PLAN", f"line {i} verdict plan/artefact/anchor differ "
                            "from the frozen entry")
    return len(lines)


# --- legacy inventory -------------------------------------------------------
QUOTE_RE = re.compile(r"(verbatim quote|evidence quote|quote)\s*:", re.I)


def legacy_cited(value):
    """Cited evidence inside one legacy per-attack string: a quote marker
    with at least 10 chars of quoted text, 'unavailable' never counts."""
    if not isinstance(value, str) or "unavailable" in value.lower():
        return False
    m = QUOTE_RE.search(value)
    return bool(m) and len(value[m.end():].strip()) >= 10


def inventory(paths):
    out = {}
    for path in paths:
        rows = [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]
        verdict_rows = [(i, r) for i, r in enumerate(rows, 1) if r.get("verdict")]
        attacks = cited = full = zero = 0
        with_denom = 0
        pass_rows = []
        for i, r in verdict_rows:
            m = re.match(r"(\d+)/(\d+)", str(r.get("denominator", "")))
            c = sum(1 for f in ("per_attack", "per_attack_quoted_evidence")
                    if isinstance(r.get(f), dict)
                    for v in r[f].values() if legacy_cited(v))
            if r["verdict"] == "PASS":
                pass_rows.append({"entry": i, "round": r.get("round"),
                                  "denominator": r.get("denominator"),
                                  "cited_in_entry": c,
                                  "report": r.get("report")})
            if not m:
                continue
            with_denom += 1
            n = int(m.group(2))
            attacks += n
            cited += min(c, n)
            full += c >= n
            zero += c == 0
        out[path] = {
            "rows": len(rows),
            "sha256": sha256_hex(open(path, "rb").read()),
            "verdict_rows": len(verdict_rows),
            "verdict_rows_with_denominator": with_denom,
            "attacks_in_denominator": attacks,
            "cited_evidence_in_verdict_entry": cited,
            "verdict_entries_fully_cited": full,
            "verdict_entries_zero_cited": zero,
            "pass_entries": pass_rows,
            "external_anchor_fields": sum(
                1 for r in rows if r.get("external_anchor") or r.get("anchor")),
        }
    return out


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check", help="validate a v2 ledger JSONL")
    c.add_argument("ledger")
    c.add_argument("--artefact", help="artefact file; quotes checked verbatim")
    inv = sub.add_parser("inventory", help="count cited evidence in legacy ledgers")
    inv.add_argument("ledgers", nargs="+")
    com = sub.add_parser("commitment", help="hash plan + artefact, print commitment")
    com.add_argument("--plan", required=True)
    com.add_argument("--artefact", required=True)
    seal = sub.add_parser("seal", help="read entry JSON on stdin, print sealed line")
    args = p.parse_args(argv)
    try:
        if args.cmd == "check":
            artefact = open(args.artefact, "rb").read() if args.artefact else None
            n = validate_ledger(args.ledger, artefact)
            print(f"OK {n} entries"
                  + (" quotes verified verbatim" if artefact else
                     " structure only, no artefact supplied"))
        elif args.cmd == "inventory":
            print(json.dumps(inventory(args.ledgers), indent=2,
                             ensure_ascii=False, sort_keys=True))
        elif args.cmd == "commitment":
            plan_h = sha256_hex(open(args.plan, "rb").read())
            art_h = sha256_hex(open(args.artefact, "rb").read())
            print(json.dumps({"plan_sha256": plan_h, "artefact_sha256": art_h,
                              "commitment_sha256": commitment(plan_h, art_h)},
                             indent=2))
        elif args.cmd == "seal":
            entry = json.loads(sys.stdin.read(), object_pairs_hook=no_dup_object)
            entry.pop("entry_sha256", None)
            entry["entry_sha256"] = entry_hash(entry)
            print(canonical(entry).decode("utf-8"))
    except Reject as r:
        print(f"REJECT {r}", file=sys.stderr)
        return 1
    except OSError as exc:
        print(f"ERROR {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
