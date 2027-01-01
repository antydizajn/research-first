# Ready human labels: scorer and auditor calibration, 2026-12-31

Protocol frozen before predictions: human-labels-protocol.md. Sources and
licences: human-labels-sources.md. Raw metrics: human-labels-results-raw.txt,
reproduced by human-labels-score.py. Boundary: other people's human labels
are not labels of our answers. This calibrates tools on foreign material.
It does not validate our arm answers or the ordering.

## Deterministic scorer component, AVeriTeC human labels

adjudicate_support with the frozen aggregation rule, fragments
answers[].answer only, on the 468-claim pool (dev minus ready-set 32):
accuracy 152 of 468, 0.3248, Cohen kappa 0.0329, bootstrap 95 percent
interval -0.0055 to 0.0729, macro F1 0.1697, balanced accuracy 0.2899.
The majority baseline, always Refuted, is 289 of 468, 0.6175, so the
scorer is far below a constant prediction on accuracy and its kappa
interval includes zero. It never predicted Supported or Conflicting
Evidence/Cherrypicking in 468 claims: Supported TP 0, FP 0, FN 114;
Conflicting TP 0, FP 0, FN 34; Refuted TP 130, FP 70, FN 159; Not Enough
Evidence TP 22, FP 246, FN 9. On the 124 auditor sample: accuracy 32 of
124, kappa 0.0108, interval -0.0646 to 0.0891. The lexical containment
component, used this way, does not reproduce human verdicts. That is a
measurement of this component under this aggregation, not of score_row as
a whole, which the datasets cannot feed honestly. On HaluEval general
there is no reference fragment, so scorer coverage is 0 of 160,
INCONCLUSIVE by construction.

## Blind model auditors, AVeriTeC human labels, sample 124

Two sessions, transcript independence only, claim plus human evidence questions and answers,
no labels, no URLs, no retrieval. Auditor A1: accuracy 96 of 124, 0.7742,
kappa 0.6989, interval 0.5920 to 0.7944, macro F1 0.7663. Per class
FP/FN: Supported 7/1, Refuted 11/4, Conflicting 5/14, Not Enough
Evidence 5/9. Auditor A2: accuracy 90 of 124, 0.7258, kappa 0.6344,
interval 0.5226 to 0.7325, macro F1 0.7230. FP/FN: Supported 5/2,
Refuted 13/7, Conflicting 12/14, Not Enough Evidence 4/11. Inter-auditor
agreement 108 of 124, kappa 0.8264. The auditors agree with each other
more than with the human labels, and Conflicting is the weakest class for
both, recall 17 of 31 each.

## Blind model auditors, HaluEval general human labels, sample 160

Balanced sample, 80 yes and 80 no, against pool prevalence 815 yes in
4507. Auditor H1: balanced accuracy 0.6562, kappa 0.3125, interval
0.1787 to 0.4393; hallucination yes TP 32, FP 7, FN 48, recall 0.400,
precision 0.821. Auditor H2: balanced accuracy 0.6625, kappa 0.3250,
interval 0.1846 to 0.4576; yes TP 38, FP 12, FN 42, recall 0.475,
precision 0.760. Inter-auditor agreement 143 of 160, kappa 0.7369.
Prevalence-weighted accuracy is 0.8198 and 0.7822, which mostly reflects
the majority class and is not the headline. Both auditors miss over half
the human-labelled hallucinations while agreeing strongly with each
other: consistent with shared reading habits, label noise or rubric mismatch, not separated here.

## Limits

One model family for auditors and arm runners, transcript independence
only. Public datasets may be in training data. AVeriTeC evidence was
written by the same annotation process that produced the labels, so the
auditor task is easier than adjudicating our answers against the web.
HaluEval general in the downloaded file has 4507 records against 5000 in
the paper, unexplained in the checked scope. HaluEval QA and
summarization pairs are construction labels, not human labels, excluded.
FEVER was inventoried and not run. Human labels of our own answers remain
zero; the blind survey still needs independent raters.

## Repairs after redteam round 1, named plainly

No success threshold was frozen, so the low-score wording above is descriptive against
two named yardsticks, majority accuracy and a kappa interval including
zero, not a gate verdict. Like-for-like on the auditor sample the scorer
scored 32 of 124, kappa 0.0108, against a sample majority baseline of 31
of 124. Auditor kappa intervals: A1 0.5920 to 0.7944, A2 0.5226 to
0.7325, H1 0.1787 to 0.4393, H2 0.1846 to 0.4576. Bootstrap is row
resampling, 2000 draws, seed 20261231, percentile interval; a cluster
bootstrap by claim text gives a materially identical scorer interval.
Precision 0.000 in the raw output for never-predicted classes is 0 of 0,
counted as 0 in macro F1 by convention. The required_reannotation=true
stratum in the raw output, 115 of 468, accuracy 0.4087, kappa 0.0188, was
reported in the design file and not in the protocol; its complement is
353 claims at accuracy 105 of 353, 0.2975. HaluEval precision 0.821 and
0.760 is balanced-sample precision; at pool prevalence 815 in 4507 the
positive predictive value is about 0.502 and 0.411. The AVeriTeC sample
takes 31 of 31 Not Enough Evidence and 31 of 34 Conflicting pool claims
but 31 of 289 Refuted, so sample accuracy does not transport to pool
prevalence; prevalence-weighted auditor accuracy on the pool mix is
0.8604 and 0.7885 by per-class recall. One claim text is duplicated in
the sample, HL-A001 and HL-A043, same human class. Blindness was
procedural: the sealed gold sat in the same directory, the seed and
quotas were in the protocol, and no session receipt proves the auditors
did not look; auditor prompt substance, hashes and limits are in
human-labels-auditor-receipt.md. Evidence artefacts leak signal: 18
"No answer could be found." answers and 67 Boolean Yes/No answers sit in
the blind AVeriTeC file. Shared reading habits is a hypothesis; label
noise and rubric mismatch are not excluded. HaluEval repository licence
is MIT with unverified seed licences, named in the sources file, and
AVeriTeC CC BY-NC 4.0 means this package use is noncommercial with
attribution to Schlichtkrull, Guo and Vlachos 2023. FEVER was inventoried
and not run. After publication of the gold file this sample is burned
for blind reuse.

Round 2 repairs: score.py now asserts exact prediction id sets per
dataset, duplicate-free gold and computed denominators. The blind
HaluEval file is excluded from the published package because seed
licences are unverified; predictions and human labels are published, the
blind responses are not redistributed. required_reannotation is the
dataset flag marking claims the annotators flagged for reannotation; the
complement stratum is 353 claims. The cluster-bootstrap interval quoted
in round 1, -0.0073 to 0.0726 for scorer kappa, is the redteam
recomputation, not a run of the published script, which uses row
resampling. Deviations from the design file: row bootstrap 2000 instead
of cluster 10000, no claim_types stratum, no question-plus-answer sensitivity run from the design.
