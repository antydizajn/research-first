# Human-label calibration protocol, frozen 2026-12-31 18:51 CET

Question: how well do our deterministic scorer component and a blind model
auditor agree with ready human labels from public datasets, measured now
without recruiting raters? Boundary named before any prediction: other
people's human labels are not labels of our answers. This calibrates tools
against a foreign rubric on foreign material. It does not validate our
arm answers, the ordering, or the method.

Sources, licences, denominators: human-labels-sources.md. AVeriTeC dev,
CC BY-NC 4.0, Schlichtkrull, Guo and Vlachos 2023, human label plus human
evidence questions and answers. HaluEval general, MIT repository licence
with the seed boundary named in the sources file, Li et al. 2023, human
hallucination labels, 4507 records in the downloaded file against 5000 in
the paper. HaluEval QA and summarization pairs are construction labels,
not human labels, and are excluded. FEVER is inventoried in the sources
file and not run here: its evidence is Wikipedia sentence identifiers,
so a blind run would measure retrieval, not adjudication.

Frozen sample, seed 20261231, generator human-labels-make-sample.py.
AVeriTeC: dev 500 minus the 32 ready-set claims leaves 468; auditor sample
124, 31 per class, stratified. Blind file sha256
26ced6700be59291791b1ae3dee6b8386a03e1464f4bc3018239236f8bb02274.
HaluEval general: auditor sample 160, 80 yes and 80 no, balanced by
design against a pool prevalence of 815 yes in 4507. Blind file sha256
ca15b65d48a8ab092bd59cc9dfaf15e08137b932985e253b942ac539711d5e7b.
Sealed gold, 284 rows, sha256
cf16ed05fd32bed27dc48988a243c3bbe7e1caa356dbfdfd5ac523d0b5221741.
Blind files carry no label, justification, URL or hallucination span.

Deterministic scorer: only adjudicate_support(claim, fragment) from
scorer-v2, rule frozen in human-labels-scorer-design.md before any result.
Fragments are answers[].answer only. S without C predicts Supported, C
without S Refuted, both Conflicting Evidence/Cherrypicking, neither Not
Enough Evidence. Run on all 468 pool claims, and reported on the 124
auditor sample for a like-for-like denominator. score_row as a whole is
not calibrated: the datasets lack its process fields, and fabricating them
would measure an adapter. On HaluEval general there is no reference
fragment, so the scorer verdict is INCONCLUSIVE by construction, coverage
0 of 160, named as a limit, not scored as accuracy.

Model auditor: two independent sessions per dataset, blind to labels,
forbidden to open the gold file, the raw datasets or the article. AVeriTeC
input is claim plus human evidence questions and answers, no URLs; output
one of the four labels per id. HaluEval input is user query plus response;
output yes or no for hallucination, defined as unverifiable, non-factual
or irrelevant content in the response. No retrieval. Same model family as
the arm runners: transcript independence, not model independence. Public
datasets may be in training data; contamination cannot be excluded.

Metrics, named before predictions: confusion matrix, accuracy with the
majority or balanced baseline beside it, Cohen kappa against human labels
with a bootstrap interval, per-class precision, recall, F1, false
positives and false negatives one-versus-rest, macro F1 and balanced
accuracy. Inter-auditor kappa. HaluEval balanced accuracy is primary
because the sample is balanced by design; prevalence-weighted accuracy at
815 in 4507 is secondary. No threshold tuning after seeing results: any
change consumes the sample and needs a fresh one.

Arms are not run. Ready human labels calibrate the scorer and the auditor;
they say nothing about research, persona, prose or generic answers. The
blind survey of our own answers still needs independent human raters.
