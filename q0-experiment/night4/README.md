# Night4 sources

Night4 main set: 128 fresh tasks, 4 arms, 512 exchanges, surrogate gold, 0 human labellers.

This folder holds copies of the 48 night4 source files from the
article workspace, copied here on 2026-12-31 so the manuscript
pointer to `q0-experiment/night4/` names files that are actually
here. Of the 48, 45 are byte-identical and 3 carry one redaction each,
the home-directory path replaced by `<home>` on 2026-12-31,
so a strict home-path scan of this folder is clean. The originals
stay where they were and stay unredacted; nothing was deleted.
../check_copy_drift.py compares every copy with its original and
fails on any other difference. This folder adds no human labels
and raises no manuscript claim: the limits written in the protocol,
results and redteam files below stay the limits of record.

Contents, 48 source files plus this README, README.pl.md and
SHA256SUMS:

- `night4-ans-generic-a.jsonl`
- `night4-ans-generic-all.jsonl`
- `night4-ans-generic-b.jsonl`
- `night4-ans-generic-fix.jsonl`
- `night4-ans-persona-a.jsonl`
- `night4-ans-persona-all.jsonl`
- `night4-ans-persona-b.jsonl`
- `night4-ans-persona-fix.jsonl`
- `night4-ans-prose-a.jsonl`
- `night4-ans-prose-all.jsonl`
- `night4-ans-prose-b.jsonl`
- `night4-ans-research-a.jsonl`
- `night4-ans-research-all.jsonl`
- `night4-ans-research-b.jsonl`
- `night4-ans-research-fix.jsonl`
- `night4-arm-prompts.md`
- `night4-gold-1.jsonl`
- `night4-gold-2.jsonl`
- `night4-gold-3.jsonl`
- `night4-gold-4.jsonl`
- `night4-gold-5.jsonl`
- `night4-gold-6.jsonl`
- `night4-gold-7.jsonl`
- `night4-gold-8.jsonl`
- `night4-gold-all.jsonl`
- `night4-merge.py`
- `night4-protocol.md`
- `night4-push-receipt.md`
- `night4-q-1.jsonl`
- `night4-q-2.jsonl`
- `night4-q-3.jsonl`
- `night4-q-4.jsonl`
- `night4-q-5.jsonl`
- `night4-q-6.jsonl`
- `night4-q-7.jsonl`
- `night4-q-8.jsonl`
- `night4-q-all.jsonl`
- `night4-redteam-r2.md`
- `night4-redteam-r3.md`
- `night4-redteam-r4.md`
- `night4-redteam-r5.md`
- `night4-redteam-r6.md`
- `night4-redteam1.md`
- `night4-redteam2.md`
- `night4-results-raw.txt`
- `night4-results.md`
- `night4-score.py`
- `night4-semantic-audit.md`

MANIFEST.sha256 at the repository root covers the 58 package files,
not this folder. Package files and q0-experiment/ sit side by side
at the repository root, so the package verification script in the
main README must run on a package-only tree, not on the whole
repository root; SHA256SUMS here covers this folder, and
../SHA256SUMS covers q0-experiment/ as a whole. Verify with
sha256sum -c SHA256SUMS inside this folder.
