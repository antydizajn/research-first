# fix48 human labels, protocol frozen before predictions, 2027-01-01 CET

Question: how well do the deterministic scorer component and one blind
model auditor agree with ready human labels on a third foreign dataset,
SciFact dev, after AVeriTeC and HaluEval general in the previous tranche?
Boundary named before any prediction: other people's human labels are not
labels of our answers. This calibrates two tools against a foreign rubric
on foreign material. It does not validate our arm answers, the ordering,
the research-first method, or prose quality. Human labels of our own
answers remain 0 and open.

## Why SciFact, why FEVER still not run

FEVER paper_dev (9,999 claims, 3,333 per class) was downloaded and
inventoried in the previous tranche; licence CC BY-SA 3.0 with Wikipedia
terms, see human-labels-sources.md. It is still not run here, for a design
reason, not a licence reason: FEVER evidence is Wikipedia page and
sentence identifiers, the preprocessed wiki-pages archive is about 1.7 GB,
and NOT ENOUGH INFO claims carry no evidence pointer. Giving the auditor
gold evidence sentences only for SUPPORTS and REFUTES would leak the label
by presence of evidence, and inventing candidate sentences for NOT ENOUGH
INFO would contaminate the human rubric. A claim-only FEVER run would
measure memorised Wikipedia knowledge, not adjudication against evidence.
SciFact avoids the leak: every dev claim, including the no-evidence class,
has at least one cited abstract, so the auditor and the scorer always see
claim plus cited abstract text and the presence of evidence text carries
no label signal.

## Source, licence, denominators

Primary source: Allen Institute for AI, github.com/allenai/scifact,
dataset tarball https://scifact.s3-us-west-2.amazonaws.com/release/latest/data.tar.gz
linked from the authors' README, downloaded 2027-01-01 CET. Paper:
Wadden, Lin, Lo, Wang, van Zuylen, Cohan and Hajishirzi, "Fact or
Fiction: Verifying Scientific Claims", EMNLP 2020, arXiv:2004.14974.
Claims are atomic rewrites of citation sentences; human annotators marked
rationale sentences in the cited abstracts as SUPPORT or CONTRADICT, and
a claim with no rationale in any cited abstract is the no-evidence class,
called NEI here. Licence per the authors' LICENSE.md: claims and evidence
annotations CC BY 4.0; abstracts are S2ORC material under ODC-By 1.0 for
the database, which does not by itself clear underlying abstract
copyright. Consequence, frozen: abstracts are used locally for the run
and are NOT redistributed in this package. The blind file stays outside
the article folder; only its sha256, the regeneration script, claim ids,
claim texts, human labels, predictions and metrics are published, with
attribution to Wadden et al. 2020. Full detail:
fix48-human-sources-licenses.md.

Downloaded files, sha256 before any prediction: data.tar.gz
11c621288d41ac144d29b13b0f8503b3820b7d6e8b1f6ff24dff335c196d76be;
data/claims_dev.jsonl, 300 claims,
86f0435d08fdb65d1aa41d1472684f57e6e71930626497bdf4d7a9ec1a632217;
data/corpus.jsonl, 5,183 abstracts,
b8d6c89624cb2ed74dee8938effc4f5d8bd2086887880af8110d64be4ceade62.
Dev label distribution, derived from the evidence field, known before
sampling and named here: SUPPORT 124 of 300, CONTRADICT 64 of 300,
NEI 112 of 300. No claim mixes SUPPORT and CONTRADICT rationales.
Cited abstracts per claim: 1 for 276 claims, 2 to 5 for 24 claims.
No duplicate claim ids or claim texts in dev. Test split labels are not
public and are not used. Train split is not used.

## Frozen sample

Generator: fix48-human-make-sample.py, seed 20270101, stratified random
sample without replacement, 30 SUPPORT, 30 CONTRADICT, 30 NEI, total 90,
drawn from the 300 dev claims. Blind rows carry only a sample id
(F48-S001 and so on, shuffled order), the claim text, and for each cited
abstract its title and sentences. No label, no rationale sentence indices,
no doc ids, no evidence field. The sealed gold file
fix48-human-gold-scifact.jsonl carries sample id, SciFact claim id, claim
text and human label. Hashes of blind and gold files are recorded in
fix48-human-freeze-receipt.md before the auditor reads the blind file and
before the scorer is run. Any change to sample, rubric or mapping after
seeing predictions consumes the sample and needs a fresh one.

## Model auditor

One auditor session, the author of this tranche, blind to labels,
forbidden to open the gold file, the raw claims file or the article
manuscript during labelling. Input per row: claim plus cited abstract
titles and sentences. Output exactly one label per sample id:
SUPPORT if the cited abstracts provide evidence that the claim is true;
CONTRADICT if they provide evidence that the claim is false; NEI if the
cited abstracts do not settle the claim, including a claim that
generalises beyond what the abstracts show. Judgement is against the
cited abstracts only, not world knowledge; no retrieval. Same model
family as the arm runners and as the previous auditors: transcript
independence only, not model independence. One auditor only in this
tranche, so no inter-auditor kappa is claimed. SciFact is public since
2020 and may be in training data; contamination cannot be excluded.
Blindness is procedural: the gold file exists in the same folder, and no
receipt proves the auditor did not look; the freeze hashes prove only agreement with the receipt at read time, not the order against the start of labelling.

## Deterministic scorer

Only adjudicate_support(claim, fragment) from scorer-v2, file
scorer-v2/score_evidence.py sha256
d37755e6ea8112cc745e5d66532a1388701ac7452466aa6ffb1849838a33ee08,
unchanged in this tranche. Fragments are single sentences of the cited
abstracts, titles excluded. Frozen aggregation, same shape as the
AVeriTeC tranche: S means at least one sentence returns supports, C means
at least one returns contradicts. S without C predicts SUPPORT, C without
S predicts CONTRADICT, neither predicts NEI, both predicts CONFLICT.
SciFact has no conflicting class, so CONFLICT is an out-of-set prediction:
scored incorrect, counted in every denominator, reported as its own row,
never silently remapped after results. score_row as a whole is not
calibrated: SciFact lacks its process fields and fabricating them would
measure an adapter. The scorer runs on all 300 dev claims and is also
reported on the 90-claim auditor sample for a like-for-like denominator.
The scorer runs only after auditor predictions are frozen by hash, so its
output cannot steer the auditor.

## Metrics, named before predictions

Per instrument: confusion matrix with human labels as columns, accuracy
with the majority baseline beside it (sample majority 30 of 90 by design;
pool majority SUPPORT 124 of 300), balanced accuracy, macro F1, Cohen
kappa against human labels with a row-bootstrap 95 percent interval,
2,000 draws, seed 20270101, percentile interval. Per class one-versus-rest
TP, FP, FN, TN with denominators, precision, recall, F1. Precision for a
never-predicted class is 0 of 0, counted as 0 in macro F1 by convention,
named where it occurs. The sample is balanced by design against pool
prevalence 124/64/112 of 300, so sample accuracy does not transport to
pool prevalence; balanced accuracy and per-class recall are the transport
quantities. No threshold tuning, no label remapping, no sample repair
after results. Arms are not run.
