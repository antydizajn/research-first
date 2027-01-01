#!/usr/bin/env python3
"""fix48 SciFact calibration scorer and metrics. Protocol:
fix48-human-protocol.md. Run only after auditor predictions are frozen.

Runs adjudicate_support from scorer-v2 on every sentence of the cited
abstracts for all 300 dev claims, frozen aggregation S/C/both/neither to
SUPPORT/CONTRADICT/CONFLICT/NEI, writes scorer predictions, then computes
confusion matrices, accuracy with majority baseline, balanced accuracy,
macro F1, Cohen kappa with row-bootstrap 95 percent interval (2000 draws,
seed 20270101) and per-class TP/FP/FN/TN with denominators for the blind
auditor on the 90 sample and the scorer on the sample and on the full
300 pool. Asserts exact id sets and denominators; prints the raw report.
"""
import argparse
import importlib.util
import json
import random
from collections import Counter
from pathlib import Path

CLASSES = ["SUPPORT", "CONTRADICT", "NEI"]
SEED = 20270101


def load_jsonl(path):
    return [json.loads(line) for line in Path(path).read_text().splitlines() if line.strip()]


def human_label(claim):
    labels = {e["label"] for v in claim["evidence"].values() for e in v}
    return labels.pop() if labels else "NEI"


def kappa(pairs):
    n = len(pairs)
    po = sum(1 for g, p in pairs if g == p) / n
    gold = Counter(g for g, _ in pairs)
    pred = Counter(p for _, p in pairs)
    pe = sum(gold[c] / n * pred[c] / n for c in set(gold) | set(pred))
    return (po - pe) / (1 - pe) if pe < 1 else 1.0


def bootstrap_kappa(pairs, draws=2000):
    rng = random.Random(SEED)
    n = len(pairs)
    vals = sorted(kappa([pairs[rng.randrange(n)] for _ in range(n)]) for _ in range(draws))
    return vals[int(0.025 * draws)], vals[int(0.975 * draws) - 1]


def report(name, pairs):
    """pairs: list of (human_label, prediction)."""
    n = len(pairs)
    correct = sum(1 for g, p in pairs if g == p)
    majority = max(Counter(g for g, _ in pairs).values())
    k = kappa(pairs)
    lo, hi = bootstrap_kappa(pairs)
    lines = [f"## {name}, n={n}",
             f"accuracy {correct}/{n} = {correct/n:.4f}; majority baseline {majority}/{n} = {majority/n:.4f}",
             f"Cohen kappa {k:.4f}, bootstrap 95% interval {lo:.4f} to {hi:.4f}"]
    pred_classes = CLASSES + (["CONFLICT"] if any(p == "CONFLICT" for _, p in pairs) else [])
    lines.append("confusion, rows predicted, columns human: " + " | ".join(CLASSES))
    for pc in pred_classes:
        row = [sum(1 for g, p in pairs if p == pc and g == gc) for gc in CLASSES]
        lines.append(f"pred {pc}: " + " | ".join(str(x) for x in row) + f" | row total {sum(row)}")
    f1s, recalls = [], []
    for cls in CLASSES:
        tp = sum(1 for g, p in pairs if g == cls and p == cls)
        fp = sum(1 for g, p in pairs if g != cls and p == cls)
        fn = sum(1 for g, p in pairs if g == cls and p != cls)
        tn = n - tp - fp - fn
        prec = tp / (tp + fp) if tp + fp else 0.0
        rec = tp / (tp + fn) if tp + fn else 0.0
        f1 = 2 * prec * rec / (prec + rec) if prec + rec else 0.0
        f1s.append(f1)
        recalls.append(rec)
        lines.append(f"{cls}: TP {tp}, FP {fp}, FN {fn}, TN {tn}; "
                     f"precision {tp}/{tp+fp} = {prec:.4f}, recall {tp}/{tp+fn} = {rec:.4f}, F1 {f1:.4f}")
    lines.append(f"macro F1 {sum(f1s)/len(f1s):.4f}; balanced accuracy {sum(recalls)/len(recalls):.4f}")
    lines.append("")
    return lines


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--claims", required=True)
    ap.add_argument("--corpus", required=True)
    ap.add_argument("--gold", required=True)
    ap.add_argument("--auditor-pred", required=True)
    ap.add_argument("--scorer-pred-out", required=True)
    ap.add_argument("--raw-out", required=True)
    ap.add_argument("--scorer-module", required=True)
    args = ap.parse_args()

    spec = importlib.util.spec_from_file_location("score_evidence", args.scorer_module)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    claims = load_jsonl(args.claims)
    corpus = {d["doc_id"]: d for d in load_jsonl(args.corpus)}
    assert len(claims) == 300

    scorer_by_claim_id = {}
    signal_counts = Counter()
    for c in claims:
        signals = set()
        for doc_id in c["cited_doc_ids"]:
            for sentence in corpus[doc_id]["abstract"]:
                signals.add(module.adjudicate_support(c["claim"], sentence))
        s, contra = "supports" in signals, "contradicts" in signals
        pred = ("CONFLICT" if s and contra else "SUPPORT" if s
                else "CONTRADICT" if contra else "NEI")
        scorer_by_claim_id[c["id"]] = pred
        signal_counts[pred] += 1

    gold = load_jsonl(args.gold)
    auditor = load_jsonl(args.auditor_pred)
    assert len(gold) == 90 and len({r["id"] for r in gold}) == 90
    assert {r["id"] for r in auditor} == {r["id"] for r in gold}, "auditor id set mismatch"
    assert all(r["prediction"] in CLASSES for r in auditor)
    gold_by_id = {r["id"]: r for r in gold}

    scorer_rows = [{"id": r["id"], "scifact_claim_id": r["scifact_claim_id"],
                    "prediction": scorer_by_claim_id[r["scifact_claim_id"]]}
                   for r in sorted(gold, key=lambda r: r["id"])]
    Path(args.scorer_pred_out).write_text(
        "".join(json.dumps(r) + "\n" for r in scorer_rows), encoding="utf-8")

    lines = ["fix48 SciFact human-label calibration, raw metrics",
             f"pool 300 dev claims, human labels {dict(Counter(human_label(c) for c in claims))}",
             f"scorer prediction distribution on pool {dict(signal_counts)}", ""]
    lines += report("blind model auditor, sample",
                    [(gold_by_id[r["id"]]["human_label"], r["prediction"]) for r in auditor])
    lines += report("deterministic scorer component, sample",
                    [(r["human_label"], scorer_by_claim_id[r["scifact_claim_id"]]) for r in gold])
    lines += report("deterministic scorer component, full dev pool",
                    [(human_label(c), scorer_by_claim_id[c["id"]]) for c in claims])
    text = "\n".join(lines)
    Path(args.raw_out).write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
