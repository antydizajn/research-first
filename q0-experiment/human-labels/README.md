# Human-label calibration

Protocol, sources, licences, results EN and PL, scripts, blind AVeriTeC
sample, sealed gold, auditor predictions and receipt. The blind HaluEval
responses are not redistributed, seed licences unverified, see
human-labels-licenses.md. MANIFEST.sha256 at the repository root covers the 58 package files, not this folder. Package files and q0-experiment/ sit side by side at the repository root, so the package verification script in the main README must run on a package-only tree, not on the whole repository root; SHA256SUMS here covers this
folder. Third-party material here stays outside the package reservation
in LICENSE.md. human-labels-score.py runs in the article workspace layout
and needs scorer-v2/, ready-set-raw/averitec/dev.json,
ready-set-gold.jsonl, human-labels-raw/halueval-general_data.json and
both blind files. human-labels-make-sample.py needs
ready-set-raw/averitec/dev.json, ready-set-gold.jsonl and
human-labels-raw/halueval-general_data.json. human-labels-scorer-pred.jsonl
is not published here because it repeats all 468 pool claim texts.
