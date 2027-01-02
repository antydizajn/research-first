# Krippendorff amendment to Q0 protocol v13, MERGED into protocol 2027-01-02, protocol still not frozen

Date: 2027-01-02. Authors: Paulina Janowska and Gniewka.
Polish twin: `KRIPPENDORFF-AMENDMENT-PL.md`.
Basis: `pro-standards-b.md` section 5 in the article folder;
Hayes and Krippendorff 2007, doi:10.1080/19312450709336664;
Krippendorff 2004, doi:10.1111/j.1468-2958.2004.tb00738.x.

## Status and conflict, named plainly

`PROTOCOL-v13-EN.md` section 2 still says: agreement gate is Cohen
kappa at least 0.60, raw agreement beside it. That text is wrong for
this design and this amendment replaces it in intent. The protocol
bytes are not edited by this file, because `SHA256SUMS` in this
folder hashes them and a silent edit would break the receipt chain.
Until the amendment is merged into the protocol, rehashed, and the
freeze checklist is completed, Q0 v13 is not frozen and the kappa
0.60 gate must not be used. Freeze is blocked on this merge.

Why kappa fails here, in one paragraph: 16 raters rotate in pairs,
each record gets exactly 2 raters, any pair co-rates at most 8
records (unfrozen proposal numbers from section 6 of the protocol).
There is no single rater pair whose Cohen kappa the design defines.
A kappa pooled over 120 different pairs is a number about an unnamed
population, and 0.60 sits below Krippendorff's 0.667 floor for even
tentative conclusions. Nominal Krippendorff alpha handles any number
of raters and missing data by construction, which is this design.

## Replacement text for protocol section 2, agreement gate

Merge verbatim, numbers marked proposal stay proposal until freeze:

> Each record gets exactly 2 independent raters. The agreement gate
> is nominal Krippendorff alpha over all ratings, reported with a
> 95 percent confidence interval from a bootstrap clustered by task,
> because the two arm records of one task are not independent.
> Raw agreement, class marginals and the prevalence of correct
> ratings are reported beside alpha; without marginals a weak rubric
> cannot be told apart from the prevalence paradox. Cohen kappa may
> be reported descriptively only, with its pair population named,
> and never as the gate.
>
> Consequences by interval, fixed before data: alpha at least 0.800
> passes the gate for the primary claim. Alpha from 0.667 to below
> 0.800 demotes the primary claim to tentative, named tentative in
> the report title, abstract and label sentence, and the PASS, FAIL
> or INCONCLUSIVE label carries that demotion wherever it appears.
> Alpha below 0.667 fails measurement: labelling stops, raters are
> retrained and all records are relabelled, no record deleted for
> disagreement. At most 2 retraining and relabelling cycles; if
> alpha is still below 0.667 after the second cycle, the run is
> reported as a failed measurement and no correctness claim is made
> from it. A record is correct when both raters mark it correct, or
> when a third adjudicator, seeing the same stripped answer and
> packet, resolves a split as correct after the gate result is
> known. Adjudication never feeds back into alpha: alpha is computed
> on the two independent ratings only.
>
> The thresholds 0.800 and 0.667 are Krippendorff's convention, not
> a law of nature. They are adopted because the cost of a false
> correctness claim here is a published claim about the authors' own
> norm. If a measurement pilot on separate tasks shows 0.800 is
> unreachable for this rubric, that is information about the rubric;
> the threshold is not lowered quietly. Lowering it takes a dated
> amendment before the freeze, with the demoted claim wording
> written out.

## Consequential edits elsewhere in the protocol

1. Section 3, falsifier 2: replace "kappa below 0.60 after the
   second relabelling cycle" with "alpha below 0.667 after the
   second relabelling cycle, or alpha 0.667 to below 0.800 with the
   tentative demotion refused". Consequence unchanged: failed
   measurement or demoted claim, no silent pass.
2. Section 6, schedule: the `kappa_analysis` step becomes
   `alpha_analysis`, same window, coordinator owned; bootstrap
   clustered by task is part of that step, code deposited with the
   analysis code.
3. Section 6, assignment reporting: arm balance per rater is
   reported beside alpha, not beside kappa.
4. Section 10, freeze checklist: replace the kappa gate item with
   "alpha gate 0.800 / 0.667 with tentative demotion, clustered
   bootstrap interval, marginals and prevalence reporting,
   relabelling cycle cap 2, adjudication rule, alpha code hashed".
5. Manuscript sections 13 and 19 and both READMEs in this folder:
   every "kappa at least 0.60" sentence about Q0 measurement becomes
   the alpha gate above. Kappa values about the containment
   component in section 12 are a different measurement and stay.

## What this amendment does not do

It does not freeze v13, recruit raters, create labels, or change
the estimand, the 312 proposed complete pairs, the decision label
rule, or the power arithmetic. Human labellers still number 0.
It also does not settle calibration before the main rating
(training set outside the confirmatory sample, qualification
threshold, drift-control records), which `pro-standards-b.md`
section 4 requires before freeze; that is a separate amendment or
a freeze-checklist item with the same blocking force.
