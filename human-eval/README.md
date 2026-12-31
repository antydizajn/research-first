# Human eval: blind rating survey

Live: https://research-first-human-eval-antydizajns-projects.vercel.app/

Polish version: [README.pl.md](README.pl.md)

## What this is

A blind human evaluation layer for the night4 main set. 128 records,
32 per arm (research, persona, prose, generic), stratified by layer
(12 identity, 12 number, 4 negation, 4 missing per arm, seed 20261231).
Task sets are disjoint across arms, so no question appears twice in the
survey; arm comparison therefore carries task-set variation, reduced by
stratified random assignment, not removed.

The rater sees one record at a time. First only question and answer,
judged correct / borderline / wrong; gold and its source link are
revealed only after that judgement locks, then gold is judged true
yes / no / unknown after opening the source. No arm name, no task id,
no layer. Order is shuffled per rater code. URLs were stripped from
answers before rating: in the raw night4 answers a URL was a perfect
separator, present in 32 of 32 research answers and 0 of 96 others. Progress is kept in
the browser under the rater code; ratings are stored server-side in a
private Vercel Blob store, one JSON object per rater and record.
Each record needs at least 2 independent raters by design; the export
reports coverage against that denominator.

## Limits, plainly

- Blindness is partial and procedural, not cryptographic. After URL
  stripping, style fingerprints remain measurable: abstention phrasing
  and answer length differ by arm, so a rater who rates many records
  can learn to guess arms better than chance. A determined rater could
  also search the public repository by question text. The survey asks
  raters not to; it cannot prevent it, and it cannot enforce that two
  rater codes are two people. Independence is recruited, not proven: one person with two codes can close the 2-rater coverage alone and produce kappa with themselves, and nothing in the export would show it. Measured fingerprints in the 128 answers: the substring Unknown in 60, best estimate or best guess in 58, an Unknowns: tail in 25. Correctness itself is a channel, since research answers in this set are usually right and baselines often abstain. A rater code is bound on first contact, including a gold reveal or a failed submit, so it can be squatted before its owner rates anything, and losing the browser token locks the code with no recovery. Gold can be harvested programmatically record by record under a throwaway code, after which a second code can rate perfectly; the lock holds per code, not per person. Ratings are append-only: a submitted record cannot be overwritten through the API. There is no rate limit or captcha, so throwaway codes can flood the store and make the owner export slow or time out; that availability risk is accepted for a recruited survey, not solved.
- The arm mapping lives only in a Vercel environment variable, never in
  this repository. Publishing it would unblind the survey.
- Test ratings (rater codes starting with test-) were written during
  end-to-end and redteam checks on 2026-12-31. The export excludes
  them and any invalid record id from rows, coverage and kappa;
  kappa.py also excludes them by default.
- No name or email is asked. The rater code is invented by the rater
  and bound to a browser token on first contact, so another browser
  cannot overwrite that code's ratings. Timestamps are stored, the
  comment is free text, and platform logs sit outside this code.

## Export for the owner

GET /api/export with header x-export-key returns JSON with
coverage, pairwise Cohen kappa and rows joined with task, arm and layer.
Add format=csv for CSV. Without the key the endpoint returns 401.
kappa.py recomputes pairwise Cohen kappa and per-arm label counts from
the CSV, excluding test raters.

## Files

index.html survey page PL and EN, items.json the 128 blind records,
api/gold.js server-side gold reveal with judgement lock, api/submit.js rating write, api/export.js owner export, generate-items.py sample regeneration, kappa.py
agreement from CSV. Deployment: Vercel project
research-first-human-eval, private Blob store
research-first-human-eval-ratings, region fra1.
