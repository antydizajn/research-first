# Ready sets: AVeriTeC and FreshQA, four arms, equal retrieval

Run record for section 11 of the manuscript. Protocol frozen before
outputs on 2026-12-31: ready-set-protocol.md. Sample 64 tasks,
32 AVeriTeC dev and 32 FreshQA DEV snapshot 2026-04-21, seed
20261231. Four separate arm sessions, 256 exchanges, every arm
searched at least once per task and at most twice. Sources, licences
and citations: ready-set-sources.md. AVeriTeC is CC BY-NC 4.0,
Schlichtkrull, Guo and Vlachos 2023. The FreshQA repository licence
is Apache-2.0 with the sheet boundary named in the sources file,
Vu et al. 2023. Third-party material here stays outside the package
reservation in LICENSE.md.

Strict scorer: research 42/64, persona 43/64, prose 41/64, generic
43/64. Research led in neither dataset, 28/32 against 30/32 on
AVeriTeC and 14/32 against 16/32 on FreshQA, and did not exceed the
best comparator by the 10 percentage points fixed before the run.
With equal retrieval on ready public sets, the ordering added no
measurable advantage in this sample. That does not prove the
ordering never matters: the sample is 64 tasks, gold is public so
contamination is possible, one model family ran and audited
everything, FreshQA gold is dated 2026-04-21, tool calls are
self-reported, and elapsed time is arm-session wall time. Human
labels are still 0. Full results: ready-set-results.md and
ready-set-results-pl.md, raw scorer output in
ready-set-results-raw.txt.

Contents: protocol and persona brief, sources, tasks and gold
(64 rows each), four answer files (64 rows each), the prose draft
(64 rows), the semantic audit (256 rows) with its summary EN,
results EN and PL, the scorer, the thinking record and the survey
deployment receipt. The raw dataset downloads are not in this
folder. The survey application sits in ../human-eval-v2/ since
2026-12-31, not in this folder. The survey receipt
names deployment identifiers and environment variable names; it
carries no secret values, no export key and no secret maps.

MANIFEST.sha256 at the repository root covers the 58 package files,
not this folder. Package files and q0-experiment/ sit side by side
at the repository root, so the package verification script in the
main README must run on a package-only tree, not on the whole
repository root; SHA256SUMS here covers this folder, and
../SHA256SUMS covers q0-experiment/ as a whole. Verify with
sha256sum -c SHA256SUMS inside this folder.

ready-set-score.py reruns from this folder alone: it reads
ready-set-gold.jsonl and the four ready-set-ans-*.jsonl files
beside itself and prints the strict counts recorded in
ready-set-results-raw.txt. It needs only python3 and the standard
library.
