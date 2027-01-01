#!/usr/bin/env python3
"""fix48 SciFact frozen sample generator. Protocol: fix48-human-protocol.md.

Reads claims_dev.jsonl and corpus.jsonl from the primary SciFact tarball
(extracted outside the article folder, abstracts are not redistributed),
draws a stratified sample, seed 20270101, 30 per class, writes a blind
file (claim plus cited abstract titles and sentences, no labels) to the
path given by --blind, and the sealed gold file (sample id, SciFact claim
id, claim text, human label; CC BY 4.0 with attribution to Wadden et al.
2020) to --gold. Prints only counts and sha256 hashes, never label pairs.
"""
import argparse
import hashlib
import json
import random
from collections import Counter, defaultdict
from pathlib import Path

SEED = 20270101
PER_CLASS = 30
CLASSES = ["SUPPORT", "CONTRADICT", "NEI"]


def human_label(claim):
    labels = {e["label"] for v in claim["evidence"].values() for e in v}
    if not labels:
        return "NEI"
    if len(labels) == 1:
        return labels.pop()
    raise ValueError(f"mixed labels for claim {claim['id']}: {labels}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--claims", required=True)
    ap.add_argument("--corpus", required=True)
    ap.add_argument("--blind", required=True)
    ap.add_argument("--gold", required=True)
    args = ap.parse_args()

    claims = [json.loads(line) for line in Path(args.claims).read_text().splitlines() if line.strip()]
    corpus = {d["doc_id"]: d for d in
              (json.loads(line) for line in Path(args.corpus).read_text().splitlines() if line.strip())}
    assert len(claims) == 300, len(claims)
    assert len({c["id"] for c in claims}) == 300

    by_class = defaultdict(list)
    for c in claims:
        by_class[human_label(c)].append(c)
    print("pool", dict(Counter(human_label(c) for c in claims)))

    rng = random.Random(SEED)
    picked = []
    for cls in CLASSES:
        pool = sorted(by_class[cls], key=lambda c: c["id"])
        picked.extend(rng.sample(pool, PER_CLASS))
    rng.shuffle(picked)
    assert len(picked) == 90 and len({c["id"] for c in picked}) == 90

    blind_rows, gold_rows = [], []
    for i, c in enumerate(picked, 1):
        sid = f"F48-S{i:03d}"
        abstracts = []
        for doc_id in c["cited_doc_ids"]:
            doc = corpus[doc_id]
            abstracts.append({"title": doc["title"], "sentences": doc["abstract"]})
        blind_rows.append({"id": sid, "claim": c["claim"], "abstracts": abstracts})
        gold_rows.append({"id": sid, "scifact_claim_id": c["id"],
                          "claim": c["claim"], "human_label": human_label(c)})

    for path, rows in [(args.blind, blind_rows), (args.gold, gold_rows)]:
        text = "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows)
        Path(path).write_text(text, encoding="utf-8")
        print(path, len(rows), hashlib.sha256(text.encode()).hexdigest())
    print("sample classes", dict(Counter(r["human_label"] for r in gold_rows)))


if __name__ == "__main__":
    main()
