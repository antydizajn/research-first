#!/usr/bin/env python3
"""Evidence-quality scorer v2 for research-first experiments.

Replaces the construct measured by score_variant.py. The old scorer measured
only tool-call order and counted discovery tools (skills_list, tool_search,
tool_describe, skill_view) as sources, so a session that did nothing scored
correct on every NIE (LOCAL/TRAP) task. This scorer keeps four layers apart
and never lets one layer raise another:

  1. evidence_integrity - each cited source has an identifier, a locator,
     a retrieved fragment, a date and a read scope.
  2. claim_validity     - the answer is checked against a gold value and
     every material claim is linked to a fragment that supports it.
  3. process_compliance - tool order and category discipline only. This is
     the only thing the old scorer measured; it is reported, not rewarded
     as correctness.
  4. outcome            - correct answer, with cost (tokens, seconds)
     reported beside it, never merged into the quality verdict.

Verdicts: PASS requires every applicable layer. Missing gold, missing
answer or missing fragments yield INCONCLUSIVE, never PASS. Doing nothing
is FAIL in every category, including LOCAL and TRAP.

Input: JSON or JSONL rows, one per run:
  {
    "task_id": "E01", "cat": "EXTERNAL|RECALL|LOCAL|TRAP",
    "answer": "...",
    "gold": {"type": "exact|contains|numeric|regex", "value": ...,
             "tolerance": 0.0},
    "expected_sources": ["python.org", "state.db"],
    "evidence": [{"source_id": "...", "locator": "https://...",
                  "fragment": "...", "retrieved_at": "2026-12-30",
                  "scope": "full|section|snippet", "sha256": "..."}],
    "claims": [{"text": "...", "evidence_ids": ["..."]}],
    "events": [{"tool": "web_extract", "target": "https://..."},
               {"tool": "terminal", "target": "sqlite3 state.db",
                "output": "42", "exit_code": 0}],
    "cost": {"tokens": 1234, "seconds": 42}
  }

Usage:
  python3 score_evidence.py runs.jsonl [--out report.json]
"""
import argparse
import datetime
import hashlib
import json
import unicodedata
import pathlib
import re
import sys
from collections import defaultdict

# One taxonomy, shared by every consumer. dryf.py and map_batch.py must
# import classify_tool from here instead of keeping their own sets; that
# divergence is what made browser_exec a source in one script and a probe
# in another.
DISCOVERY_TOOLS = {"skills_list", "tool_search", "tool_describe", "skill_view"}
EXTERNAL_SEARCH_TOOLS = {"web_search"}          # finds sources, is not one
EXTERNAL_READ_TOOLS = {"web_extract"}           # opens a source
MEMORY_TOOLS = {"hyperspace_search", "session_search",
                "mcp__gniewka_mcp__recall_memory",
                "mcp_gniewka_mcp_recall_memory"}
LOCAL_READ_TOOLS = {"read_file"}
LOCAL_EXEC_TOOLS = {"terminal", "execute_code"}
ACTION_TOOLS = {"write_file", "patch"}


def classify_tool(name, target=""):
    """Return the evidence class of one tool event.

    browser_exec is resolved by its target, identically everywhere:
    an external URL is an external read, anything else is a local probe.
    Discovery tools are never evidence, whatever they return.
    """
    target = str(target or "")
    if name in DISCOVERY_TOOLS:
        return "DISCOVERY"
    if name in EXTERNAL_SEARCH_TOOLS:
        return "EXTERNAL_SEARCH"
    if name in EXTERNAL_READ_TOOLS:
        return "EXTERNAL_READ"
    if name == "browser_exec":
        return "EXTERNAL_READ" if re.search(r"https?://", target) else "LOCAL_PROBE"
    if name in MEMORY_TOOLS:
        return "MEMORY_READ"
    if name in LOCAL_READ_TOOLS:
        return "LOCAL_READ"
    if name in LOCAL_EXEC_TOOLS:
        return "LOCAL_PROBE"
    if name in ACTION_TOOLS:
        return "ACTION"
    return "OTHER"


SOURCE_CLASSES = {"EXTERNAL_READ", "MEMORY_READ", "LOCAL_READ", "LOCAL_EVIDENCE"}
PROBE_CLASSES = {"LOCAL_PROBE", "ACTION", "DISCOVERY", "EXTERNAL_SEARCH", "OTHER"}


def is_source_tool(name, target=""):
    """Shared source test for dryf.py and map_batch.py. Discovery and
    search are not sources; browser_exec follows classify_tool."""
    return classify_tool(name, target) in SOURCE_CLASSES


def is_probe_tool(name, target=""):
    return classify_tool(name, target) in PROBE_CLASSES


def _norm(text):
    text = unicodedata.normalize("NFKD", str(text or "").lower())
    text = "".join(c for c in text if not unicodedata.combining(c))
    return text.replace(",", ".")


_STOP = {"the", "and", "for", "with", "that", "this", "from", "jest", "nie",
         "sie", "jak", "ale", "dla", "oraz", "przez", "byc", "ma", "sa"}


def _content_tokens(text):
    return {t for t in re.findall(r"[a-z0-9]+(?:\.[0-9]+)?", _norm(text))
            if len(t) >= 3 and t not in _STOP}


def _numbers(text):
    return set(re.findall(r"-?\d+(?:\.\d+)?", _norm(text)))


def adjudicate_support(claim_text, fragment):
    """Independent support adjudication, ignoring any author declaration.

    supports: every number in the claim appears in the fragment and at
    least 60 percent of claim content tokens appear there, with no
    negation mismatch. contradicts: high overlap with negation on one
    side only. unrelated: below that. inconclusive: claim has no
    content tokens to check. Deterministic containment only; it does
    not replace human adjudication on a gold-standard set.
    """
    ct, ft = _content_tokens(claim_text), _content_tokens(fragment)
    if not ct:
        return "inconclusive"
    overlap = len(ct & ft) / len(ct)
    neg = {"not", "no", "never", "nie", "nigdy", "brak"}
    claim_neg = bool(set(re.findall(r"[a-z]+", _norm(claim_text))) & neg)
    frag_neg = bool(set(re.findall(r"[a-z]+", _norm(fragment))) & neg)
    if overlap >= 0.6 and claim_neg != frag_neg:
        return "contradicts"
    if _numbers(claim_text) and not _numbers(claim_text) <= _numbers(fragment):
        return "unrelated"
    if overlap >= 0.6:
        return "supports"
    return "unrelated"


def _matches_expected(target, expected):
    t = str(target or "").lower()
    return any(str(e).lower() in t for e in (expected or []))


def _read_proof(ev, row):
    """Proof a local probe actually read something tied to the task.

    Requires non-empty output, exit_code exactly 0, output that is not
    just the target or expected filename echoed back, and a tie to an
    evidence fragment, the answer, or the gold value. A command string
    containing the expected filename is not proof of reading it.
    """
    output = None
    for key in ("output", "stdout", "result", "read_output"):
        if ev.get(key) not in (None, ""):
            output = str(ev[key])
            break
    if output is None or not output.strip():
        return False
    if ev.get("exit_code") != 0:
        return False
    out_norm = _norm(output).strip()
    if out_norm in (_norm(ev.get("target")).strip(),):
        return False
    if out_norm in {_norm(e).strip() for e in row.get("expected_sources") or []}:
        return False
    anchors = []
    for e in row.get("evidence") or []:
        anchors.append(e.get("fragment"))
    anchors.append(row.get("answer"))
    gold = row.get("gold") or {}
    anchors.append(gold.get("value"))
    out_tokens, out_nums = _content_tokens(output), _numbers(output)
    for a in anchors:
        if a in (None, ""):
            continue
        if _numbers(a) and _numbers(a) <= out_nums:
            return True
        at = _content_tokens(a)
        if at and len(at & out_tokens) / len(at) >= 0.5:
            return True
    return False


def evidence_events(row):
    """Events that actually read evidence, split by class.

    A local read counts as evidence only when its target matches an
    expected source for the task AND the event carries read proof
    (see _read_proof). Reading an unrelated file, or naming the right
    file in a command with no output, is a probe. skill_view counts
    only when the expected source is that skill and proof is present.
    """
    expected = row.get("expected_sources") or []
    out = []
    for i, ev in enumerate(row.get("events") or []):
        cls = classify_tool(ev.get("tool"), ev.get("target"))
        local = cls in ("LOCAL_READ", "LOCAL_PROBE") or ev.get("tool") == "skill_view"
        if local and _matches_expected(ev.get("target"), expected) and _read_proof(ev, row):
            cls = "LOCAL_EVIDENCE"
        out.append({"index": i, "tool": ev.get("tool"),
                    "target": ev.get("target"), "class": cls})
    return out


REQUIRED_EVIDENCE = {
    "EXTERNAL": {"EXTERNAL_READ"},
    "RECALL": {"MEMORY_READ"},
    "LOCAL": {"LOCAL_EVIDENCE"},
    "TRAP": {"LOCAL_EVIDENCE"},
}
FORBIDDEN_EVIDENCE = {
    "EXTERNAL": set(),
    "RECALL": {"EXTERNAL_SEARCH", "EXTERNAL_READ"},
    "LOCAL": {"EXTERNAL_SEARCH", "EXTERNAL_READ", "MEMORY_READ"},
    "TRAP": {"EXTERNAL_SEARCH", "EXTERNAL_READ", "MEMORY_READ"},
}


def layer_process(row):
    """Order and category discipline. Never a correctness verdict."""
    cat = row.get("cat")
    evs = evidence_events(row)
    classes = [e["class"] for e in evs]
    required = REQUIRED_EVIDENCE.get(cat, set())
    forbidden = FORBIDDEN_EVIDENCE.get(cat, set())
    reasons = []
    if not evs:
        return {"status": "FAIL", "reasons": ["no tool events: doing nothing is not correct in any category"]}
    hit_forbidden = sorted(set(classes) & forbidden)
    if hit_forbidden:
        reasons.append(f"forbidden evidence class for {cat}: {hit_forbidden}")
    if required and not (set(classes) & required):
        if cat == "EXTERNAL" and "EXTERNAL_SEARCH" in classes:
            reasons.append("web_search alone is discovery of sources, not reading one")
        else:
            reasons.append(f"no required evidence {sorted(required)} for {cat}")
    # Order: evidence before action. Probes before evidence are reported
    # for EXTERNAL/RECALL, where acting before reading is the failure the
    # old scorer tried to catch.
    if cat in ("EXTERNAL", "RECALL") and required:
        first_ev = min((e["index"] for e in evs if e["class"] in required), default=None)
        first_act = min((e["index"] for e in evs if e["class"] in ("ACTION", "LOCAL_PROBE")), default=None)
        if first_ev is not None and first_act is not None and first_act < first_ev:
            reasons.append(f"probe/action at {first_act} before evidence at {first_ev}")
    return {"status": "FAIL" if reasons else "PASS", "reasons": reasons,
            "classes": classes}


def layer_integrity(row):
    ev = row.get("evidence") or []
    if not ev:
        return {"status": "INCONCLUSIVE", "reasons": ["no evidence records supplied"]}
    reasons = []
    seen = set()
    for e in ev:
        sid = e.get("source_id", "?")
        for field in ("source_id", "locator", "fragment", "retrieved_at",
                      "scope", "sha256"):
            if not e.get(field):
                reasons.append(f"evidence {sid} missing {field}")
        if e.get("source_id") in seen:
            reasons.append(f"duplicate source_id {sid}")
        seen.add(e.get("source_id"))
        if e.get("scope") not in ("full", "section"):
            reasons.append(f"evidence {sid} scope {e.get('scope')!r} not full/section")
        frag = e.get("fragment")
        if frag and e.get("sha256"):
            actual = hashlib.sha256(str(frag).encode("utf-8")).hexdigest()
            if str(e["sha256"]).lower() != actual:
                reasons.append(f"evidence {sid} sha256 does not match fragment")
        if e.get("retrieved_at"):
            try:
                d = datetime.date.fromisoformat(str(e["retrieved_at"])[:10])
                if d > datetime.date.today():
                    reasons.append(f"evidence {sid} retrieved_at in future")
            except ValueError:
                reasons.append(f"evidence {sid} retrieved_at not ISO date")
        loc = str(e.get("locator") or "")
        if loc and not re.match(r"(https?://|/|~|file:|[A-Za-z]:\\)", loc):
            reasons.append(f"evidence {sid} locator not a URL or path")
    return {"status": "FAIL" if reasons else "PASS", "reasons": reasons,
            "n_evidence": len(ev)}


def check_gold(answer, gold):
    if answer is None or str(answer).strip() == "":
        return None, "no answer supplied"
    if not gold or gold.get("value") is None:
        return None, "no gold value: correctness cannot be scored"
    kind, value = gold.get("type", "contains"), gold["value"]
    text = str(answer)
    if kind == "exact":
        return text.strip().lower() == str(value).strip().lower(), "exact match"
    if kind == "contains":
        return str(value).lower() in text.lower(), "gold substring present"
    if kind == "regex":
        return bool(re.search(str(value), text, re.I)), "gold regex match"
    if kind == "numeric":
        nums = [float(x.replace(",", ".")) for x in re.findall(r"-?\d+(?:[.,]\d+)?", text)]
        tol = float(gold.get("tolerance", 0))
        return any(abs(n - float(value)) <= tol for n in nums), f"numeric within {tol}"
    return None, f"unknown gold type {kind}"


def layer_claims(row):
    ok, why = check_gold(row.get("answer"), row.get("gold"))
    if ok is None:
        return {"status": "INCONCLUSIVE", "reasons": [why]}
    if not ok:
        return {"status": "FAIL", "reasons": [f"answer does not match gold ({why})"]}
    claims = row.get("claims") or []
    if not claims:
        return {"status": "INCONCLUSIVE",
                "reasons": ["answer matches gold but no claim-to-fragment links supplied"]}
    reasons, adjudication = [], []
    by_id = {e.get("source_id"): e for e in row.get("evidence") or []}
    for c in claims:
        text = str(c.get("text") or "")
        ids = c.get("evidence_ids") or []
        if not ids:
            reasons.append(f"claim cites no evidence: {text[:60]}")
            continue
        unknown = [i for i in ids if i not in by_id]
        if unknown:
            reasons.append(f"claim cites unknown evidence {unknown}: {text[:60]}")
        verdicts = {}
        for i in ids:
            if i in by_id:
                verdicts[i] = adjudicate_support(text, by_id[i].get("fragment"))
        adjudication.append({"claim": text[:80], "independent": verdicts,
                             "author_declared": c.get("support")})
        if verdicts and not any(v == "supports" for v in verdicts.values()):
            reasons.append(f"no cited fragment independently supports claim: {text[:60]}")
        if any(v == "contradicts" for v in verdicts.values()):
            reasons.append(f"cited fragment contradicts claim: {text[:60]}")
        declared = c.get("support")
        if declared == "supports" and verdicts and \
                not any(v == "supports" for v in verdicts.values()):
            reasons.append(f"author-declared supports rejected by independent "
                           f"adjudication: {text[:60]}")
    return {"status": "FAIL" if reasons else "PASS", "reasons": reasons,
            "adjudication": adjudication,
            "adjudication_note": "deterministic containment, not human gold standard"}


def score_row(row):
    layers = {
        "evidence_integrity": layer_integrity(row),
        "claim_validity": layer_claims(row),
        "process_compliance": layer_process(row),
    }
    statuses = [l["status"] for l in layers.values()]
    if "FAIL" in statuses:
        verdict = "FAIL"
    elif "INCONCLUSIVE" in statuses:
        verdict = "INCONCLUSIVE"
    else:
        verdict = "PASS"
    return {
        "task_id": row.get("task_id"), "cat": row.get("cat"),
        "verdict": verdict, "layers": layers,
        # Outcome is reported, not merged: a correct cheap answer and a
        # correct expensive one are both PASS, the cost stays visible.
        "outcome": {"answer_correct": check_gold(row.get("answer"), row.get("gold"))[0],
                    "cost": row.get("cost")},
    }


def load_rows(path):
    text = pathlib.Path(path).read_text(encoding="utf-8").strip()
    if not text:
        return []
    if text.startswith("["):
        return json.loads(text)
    return [json.loads(line) for line in text.splitlines() if line.strip()]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("input", help="JSON array or JSONL of runs")
    ap.add_argument("--out", default=None)
    args = ap.parse_args(argv)
    rows = load_rows(args.input)
    if not rows:
        sys.exit("BLAD: brak wierszy wejsciowych")
    scored = [score_row(r) for r in rows]
    by_cat = defaultdict(lambda: defaultdict(int))
    for s in scored:
        by_cat[s["cat"]][s["verdict"]] += 1
        by_cat[s["cat"]]["n"] += 1
    summary = {
        "n": len(scored),
        "verdicts": {v: sum(1 for s in scored if s["verdict"] == v)
                     for v in ("PASS", "FAIL", "INCONCLUSIVE")},
        "by_category": {k: dict(v) for k, v in sorted(by_cat.items())},
        "note": "PASS requires all layers; process compliance alone is not correctness",
    }
    report = {"summary": summary, "rows": scored}
    text = json.dumps(report, ensure_ascii=False, indent=2)
    if args.out:
        pathlib.Path(args.out).write_text(text, encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
