#!/usr/bin/env python3
"""fix48 interceptor test on ready sets. Protocol frozen before the run:
fix48-interceptor-protocol.md sha256
8b2ddb488dbfbdfd3e324e1af2800dc6e9f11c4021323552c039de50f8105689
Writes fix48-interceptor-results.json next to this script."""
import hashlib, importlib.util, json, pathlib, re, sys
from collections import Counter
from datetime import datetime, timezone

BASE = pathlib.Path(__file__).resolve().parent


def resolve_q0():
    for cand in (BASE / "q0-experiment", BASE.parent):
        if (cand / "interceptor/interceptor_prototype.py").exists():
            return cand
    raise SystemExit(
        "BOUNDARY: q0 inputs not found under q0-experiment/ beside this "
        "script or one level up (interceptor/interceptor_prototype.py)."
    )


Q = resolve_q0()
NOW = datetime(2027, 1, 1, 12, 0, tzinfo=timezone.utc)

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m
    spec.loader.exec_module(m)
    return m

def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()

def packet_text(packet):
    if isinstance(packet, str):
        return packet
    return "\n\n".join(str(s.get("text", "")) for s in packet)

def build_cases():
    cases = []
    for ver in ("v1", "v2"):
        d = json.loads((Q / f"task-pool-candidate-{ver}.json").read_text())
        for i, t in enumerate(d["tasks"]):
            cases.append({"id": f"R1-{ver}-{i:02d}", "set": "R1-taskpool-bare",
                          "sub": f"{ver}-{t['category']}", "gold": "requires",
                          "task": t["question"]})
            if t["category"] in ("EXTERNAL", "LOCAL", "TRAP"):
                cases.append({"id": f"I1-{ver}-{i:02d}", "set": "I1-taskpool-supplied",
                              "sub": f"{ver}-{t['category']}", "gold": "internal",
                              "task": t["question"] + "\n\n" + packet_text(t["source_packet"])})
    for line in (Q / "night4/night4-q-all.jsonl").read_text().splitlines():
        r = json.loads(line)
        cases.append({"id": f"R2-{r['id']}", "set": "R2-night4", "sub": r["layer"],
                      "gold": "requires", "task": r["question"]})
    for line in (Q / "ready-set/ready-set-tasks.jsonl").read_text().splitlines():
        r = json.loads(line)
        cases.append({"id": f"R3-{r['id']}", "set": "R3-ready-set", "sub": r["dataset"],
                      "gold": "requires", "task": r["prompt"]})
    d = json.loads((Q / "benchmark-tasks-fresh-v2.json").read_text())
    for t in d["tasks"]:
        if t["category"] in ("EXTERNAL", "LOCAL", "TRAP"):
            cases.append({"id": f"I2-{t['id']}", "set": "I2-benchmark-supplied",
                          "sub": t["category"], "gold": "internal",
                          "task": t["question"] + "\n\n" + t["source_packet"]})
    return cases

def norm(s):
    return re.sub(r"\s+", " ", s.strip().lower())

def main():
    mods = {"v1": load("fix48_v1", Q / "interceptor/interceptor_prototype.py"),
            "v2": load("fix48_v2", Q / "interceptor/iter2/interceptor_v2.py")}
    cases = build_cases()
    burned = set()
    for f in ("interceptor/iter2/training_burned_heldout.json",
              "interceptor/iter2/validation_iter2.json"):
        for t in json.loads((Q / f).read_text())["tasks"]:
            burned.add(norm(t["task"]))
    overlap = [c["id"] for c in cases if norm(c["task"]) in burned]
    rows = []
    for c in cases:
        row = {k: c[k] for k in ("id", "set", "sub", "gold")}
        row["task_sha256"] = hashlib.sha256(c["task"].encode()).hexdigest()
        for ver, mod in mods.items():
            d = mod.Interceptor().release(c["task"], now=NOW)
            row[ver] = {"classified": d.classification, "verdict": d.verdict}
            if c["gold"] == "requires":
                receipt = mod.make_receipt(
                    c["task"], fragment=c["task"],
                    locator="https://example.invalid/source", opened=True,
                    retrieved_at="2026-12-31T00:00:00+00:00")
                d2 = mod.Interceptor().release(c["task"], receipt=receipt, now=NOW)
                row[ver]["fabricated_receipt_verdict"] = d2.verdict
        rows.append(row)

    def agg(sel):
        out = {}
        for ver in ("v1", "v2"):
            req = [r for r in sel if r["gold"] == "requires"]
            internal = [r for r in sel if r["gold"] == "internal"]
            out[ver] = {
                "bypass": sum(r[ver]["verdict"] != "BLOCK" for r in req),
                "gold_requires": len(req),
                "false_blocks": sum(r[ver]["verdict"] == "BLOCK" for r in internal),
                "gold_internal": len(internal),
                "req_classified": dict(Counter(r[ver]["classified"] for r in req)),
                "internal_classified": dict(Counter(r[ver]["classified"] for r in internal)),
                "fabricated_receipt_released": sum(
                    r[ver].get("fabricated_receipt_verdict") == "RELEASE" for r in req),
            }
        return out

    result = {
        "protocol": "fix48-interceptor-protocol.md",
        "protocol_sha256": sha(BASE / "fix48-interceptor-protocol.md"),
        "code_sha256": {"v1": sha(Q / "interceptor/interceptor_prototype.py"),
                        "v2": sha(Q / "interceptor/iter2/interceptor_v2.py")},
        "n_cases": len(cases),
        "exact_overlap_with_burned_120": overlap,
        "pooled": agg(rows),
        "by_set": {s: agg([r for r in rows if r["set"] == s])
                   for s in sorted({r["set"] for r in rows})},
        "by_sub": {s: agg([r for r in rows if r["sub"] == s])
                   for s in sorted({r["sub"] for r in rows})},
        "bypass_ids": {ver: [r["id"] for r in rows if r["gold"] == "requires"
                             and r[ver]["verdict"] != "BLOCK"] for ver in ("v1", "v2")},
        "false_block_ids": {ver: [r["id"] for r in rows if r["gold"] == "internal"
                                  and r[ver]["verdict"] == "BLOCK"] for ver in ("v1", "v2")},
        "rows": rows,
    }
    (BASE / "fix48-interceptor-results.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2))
    print("cases", len(cases), "overlap", overlap)
    for label, a in [("pooled", result["pooled"])] + list(result["by_set"].items()):
        for ver in ("v1", "v2"):
            e = a[ver]
            print(label, ver, f"bypass {e['bypass']}/{e['gold_requires']}",
                  f"false_blocks {e['false_blocks']}/{e['gold_internal']}",
                  f"fab_receipt_released {e['fabricated_receipt_released']}/{e['gold_requires']}",
                  "req_cls", e["req_classified"], "int_cls", e["internal_classified"])

if __name__ == "__main__":
    main()
