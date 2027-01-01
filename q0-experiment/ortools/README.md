# OR-Tools design logistics and hook receipt

CP-SAT optimisation of design logistics for section 13 of the
manuscript, plus the read-only receipt for the Hermes hook
research_first_interceptor.py. Results EN and PL, raw JSON, the
optimisation script, and the hook receipt EN and PL. The hook source
itself is not redistributed here; the receipt records its size, line
count, hash, dates, behaviour and the 2 of 12 docstring measurement
with its gaps.

The rater assignment for the blind human-eval v2 survey, measured in
section 14, also sits here: ortools-assignment.py, results EN and PL,
ortools-assignment-raw.json and the blind public file
ortools-assignment-blind.csv with 192 rows and no arm names, task ids
or dataset names. The private map linking codes to internal rater
slots and the code seed is not in this folder and is not published.
Arm balance per rater is not enforced and not verified, the assignment
has not been distributed, and independent human ratings remain 0.

MANIFEST.sha256 at the repository root covers the 58 package files,
not this folder. Package files and q0-experiment/ sit side by side at
the repository root, so the package verification script in the main
README must run on a package-only tree, not on the whole repository
root; SHA256SUMS here covers this folder.

ortools-optimize.py needs OR-Tools installed and runs in the article
workspace layout. It reads ready-set-tasks.jsonl,
../human-eval-v2/items.json, human-labels-scorer-pred.jsonl and
ready-set-ans-research.jsonl, ready-set-ans-persona.jsonl,
ready-set-ans-prose.jsonl and ready-set-ans-generic.jsonl beside
itself, and writes ortools-results-raw.json, ortools-results.md and
ortools-results-pl.md beside itself. Those input files are not in
this folder, items.json sits in ../human-eval-v2/ since
2026-12-31, so the script does not rerun from this folder alone
without copying inputs in.
The published results come from the recorded execution in
ortools-results.md; a full rerun takes about 3 to 7 minutes.
