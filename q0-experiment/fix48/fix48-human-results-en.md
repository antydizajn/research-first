# fix48 ready human labels: SciFact calibration of auditor and scorer


## Repair round r9 addendum, 2027-01-01

The SciFact kappa interval is a row bootstrap: resampling the 90
claim rows with replacement, sample size kept, no restratifying,
2000 draws, seed 20270101, 95 percent interval 0.6825 to 0.8990
at kappa 0.8000, sample 90 with 30 per class, recall 26 of 30 in
every class. FEVER is another claim-verification set; paper_dev
is its development part, distinct from the test part. Zero push.
No own verdict.

Protocol frozen before predictions: fix48-human-protocol.md. Source and
licence: fix48-human-sources-licenses.md. Freeze receipt:
fix48-human-freeze-receipt.md. Raw metrics: fix48-human-results-raw.txt,
reproduced by fix48-human-score.py. Boundary, unchanged: other people's
human labels are not labels of our answers. This calibrates two tools on
foreign biomedical material against a foreign rubric. It does not
validate our arm answers, the ordering, or the method. Human labels of
our own answers remain 0 and open.

## What was run

SciFact dev from the authors' primary tarball, Wadden et al. 2020.
Claims and evidence annotations CC BY 4.0; abstracts are S2ORC material
under ODC-By 1.0 and are not redistributed here, so the blind file stays
outside the package with its sha256 and regeneration script published.
Pool 300 dev claims, human labels SUPPORT 124, CONTRADICT 64, NEI 112,
where NEI means no rationale sentence in any cited abstract. Frozen
stratified sample, seed 20270101: 30 per class, 90 total. Every claim,
including NEI, carries at least one cited abstract, so evidence presence
does not leak the label. FEVER remains not run, 0 of 9,999 paper_dev
claims: its evidence is sentence identifiers into a roughly 1.7 GB
Wikipedia archive and NOT ENOUGH INFO has no evidence pointer, so an
evidence-given run would leak the label by presence and a claim-only run
would measure memorised Wikipedia knowledge. That gap stays open and
named, not painted over.

## Blind model auditor, sample 90

One auditor session, claim plus cited abstracts, no labels, no retrieval,
judgement against the cited abstracts only. Accuracy 78 of 90, 0.8667,
against a sample majority baseline of 30 of 90. Cohen kappa 0.8000,
bootstrap 95 percent interval 0.6825 to 0.8990, macro F1 0.8668,
balanced accuracy 0.8667. Per class FP/FN: SUPPORT 4/4, CONTRADICT 3/4,
NEI 5/4, each on a human denominator of 30. Recall is 26 of 30 in every
class, so prevalence-weighted accuracy at the pool mix is also 0.8667;
the balanced sample does not inflate this number. Errors are spread
across all class pairs, with no single collapsed class: the 4 missed
SUPPORT claims were read as NEI 3 times and CONTRADICT once, and NEI
precision is the weakest at 26 of 31. Read plainly: on this rubric, with the cited abstract in hand, the
model auditor reproduces human verdicts well. That is a statement about
adjudicating foreign claims against given abstracts, not about judging
our answers against the open web, where retrieval and source choice are
part of the task and are not measured here.

## Deterministic scorer component, sample 90 and pool 300

adjudicate_support with the frozen aggregation over cited-abstract
sentences. On the sample: accuracy 33 of 90, 0.3667, barely above the
30 of 90 majority baseline; kappa 0.0500, interval -0.0774 to 0.1748,
which includes zero; macro F1 0.2924. On the full 300 pool: accuracy
106 of 300, 0.3533, below the always-SUPPORT majority baseline of 124 of
300; kappa 0.0601, interval 0.0031 to 0.1210; macro F1 0.2764, balanced
accuracy 0.3735. It never predicted SUPPORT in 300 claims: SUPPORT TP 0,
FP 0, FN 124, precision 0 of 0 counted as 0 in macro F1 by the frozen
convention. CONTRADICT TP 26, FP 89, FN 38, precision 26 of 115, recall
26 of 64. NEI TP 80, FP 105, FN 32, precision 80 of 185, recall 80 of
112. The out-of-set CONFLICT prediction never occurred, 0 of 300. The
lexical containment component, used this way, does not reproduce human
verdicts on SciFact either, consistent with AVeriTeC kappa 0.0329 on 468
claims in the previous tranche. Two foreign datasets, same verdict: this
component is a structure and containment signal, not an adjudicator, and
no wording in the article may present it as one. score_row as a whole is
still not calibrated, because SciFact lacks its process fields.

## Limits

One auditor, same model family as the arm runners, transcript
independence only, no inter-auditor kappa in this tranche. SciFact is
public since 2020 and may sit in training data; contamination cannot be
excluded, so auditor agreement is an upper-bound-flavoured number, not a
clean generalisation estimate. Blindness was procedural: the sealed gold
sat in the same folder, and the freeze hashes match the receipt at read time; a writable receipt does not prove the order against the start of labelling, and it does not prove the auditor never looked. Claims
are citation-derived and biomedical; NEI means the cited abstracts do
not settle the claim, not that it is false. The sample is burned for
blind reuse by this auditor now that labels and predictions are
published together. The Hugging Face card states CC BY-NC 2.0 for the
dataset as a whole while the authors' LICENSE.md splits claims CC BY 4.0
and abstracts ODC-By 1.0; this tranche follows the primary licence file
and names the disagreement. FEVER stays open at 0 of 9,999 run, and human
labels of our own answers stay at 0: the blind survey still needs
independent human raters, and no ready dataset closes that.
