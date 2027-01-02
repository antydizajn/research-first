# OSF preregistration plan for Q0 v13, plan only, nothing filed

Date: 2027-01-02. Authors: Paulina Janowska and Gniewka.
Polish twin: `osf-preregistration-plan-pl.md`.
Basis: `pro-standards-b.md` section 1; Q0 candidate
`q0-experiment/v13/PROTOCOL-v13-EN.md` with
`q0-experiment/v13/KRIPPENDORFF-AMENDMENT-EN.md` (both external
to this deposit package, in the repository beside the package,
not in MANIFEST.sha256);
`CURRENT-STANDARD-EN.md` of 2027-01-02.

## Status, plainly

No preregistration exists. No OSF registration, no DOI, no
independent timestamp. Q0 v13 is a candidate, not frozen, with
0 confirmatory data and 0 human labellers. This file is the plan
for filing, with every field either filled from the candidate
protocol or marked FREEZE DECISION. Filing is an external act on
Paulina's account and needs her explicit go on the exact final
text; nothing in this plan authorizes filing by itself.

Practical warning carried from `pro-standards-b.md`: OSF is
retiring projects as file space (no new projects from 2026-11-16,
existing projects read-only from 2027-02-19, per OSF help article
725). Registrations continue. So: OSF for the timestamped plan,
a separate DOI repository for data and code, cross-linked by
identifiers. Do not plan an OSF project as the data home.

## Order of operations, dependencies first

1. Merge the Krippendorff amendment into protocol v13, rehash,
   update `SHA256SUMS` and both READMEs. Done in the repository
   on 2027-01-02, external to this package; verify the hashes
   again before filing. A registration pointing at a protocol
   whose agreement gate the authors already disown is worse
   than no registration.
2. Close every FREEZE DECISION below in one dated freeze record.
   A preregistration with open numbers registers intent, not a plan.
3. Deposit the frozen protocol, analysis code and power code in a
   DOI repository; get the DOI. Deposit before registration so the
   registration can cite it.
4. File the OSF registration with the fields below, protocol as
   attachment, DOI cited in the registration, registration number
   written back into the protocol, manuscript and
   `CURRENT-STANDARD-EN.md` in the same change.
5. Only then: draw tasks, recruit raters, run. First confirmatory
   run after the registration timestamp, or the word confirmatory
   is a declaration by the authors, not a property of the record.
6. Report the result under the registered label rule whatever it
   says, with a deviation log; deviations after registration are
   visible as deviations, which is the point.

Embargo: public at filing is the default. If embargo is used, it
needs a named public release date before results are reported;
an embargo without a release date before analysis cancels the
evidential value of the timestamp for the reader.

## Registration fields, filled from the candidate

Template: OSF preregistration (hypotheses, design, sampling plan,
variables, analysis plan), filled field by field so a reviewer can
compare plan and report without reading the attachment first.

### Hypotheses

H1, the only confirmatory hypothesis: on paired factual tasks
requiring an external source, at equal retrieval access, tool-call
budget, time budget, model and corpus snapshot, the research-first
order (retrieval, then draft) yields a higher proportion of correct
answers than the prose-first order (draft, then the same retrieval,
then revise). Decision label by the registered rule: PASS if the
paired difference point estimate is at least 10 percentage points
and the 95 percent interval lower bound is above 0; FAIL if the
interval upper bound is below 10 percentage points; INCONCLUSIVE
otherwise. The label is a product heuristic, named as one in the
registration: PASS is not evidence the lower bound reaches 10
points, FAIL is not evidence of zero effect, no equivalence claim
is licensed. Detection (lower bound above 0) is reported beside
the label and is not PASS.

Prior knowledge declaration, mandatory in substance: exploratory
runs Night4 (111/128 vs 42/128, retrieval plus instruction bundle,
surrogate gold, 0 human labellers), Night9 (32/32 vs 32/32 with
retrieval, order contrast 0.00 points at ceiling) and Night11
(audit of Night4, 512/512) exist, are exploratory, and shaped this
design: the equal-retrieval two-arm estimand, the 10-point margin
and the blinding procedure all come from those runs. This
registration does not pretend a virgin start. FREEZE DECISION:
justify the 10-point margin as a smallest effect of interest tied
to the cost boundary (at 312 pairs, 10 points is 31.2 expected
additional correct answers), or rename it an unargued convention
in the registration.

### Design plan

Two arms, paired by task, arm order randomised within pair, fresh
sessions, neither arm sees the other answer, the gold packet or
the rubric. Primary analysis by randomised arm regardless of
compliance; per-protocol secondary, labelled secondary wherever
it appears. Compliance definitions FREEZE DECISION (candidate:
research-first complies when a qualifying retrieval record
precedes the first draft token; prose-first when a complete draft
precedes the first retrieval call and a revision follows).
Blinding: answers stripped of URLs, citations, source lists and
tool traces, blind identifiers, shuffled; raters see task,
stripped answer, frozen rubric, frozen gold packet. Stripping-leak
falsifier FREEZE DECISION (candidate: pooled arm-guess accuracy
above 0.60 with 95 percent Wilson lower bound above 0.50 demotes
the primary claim to exploratory). Randomisation seed committed
by hash before the draw, revealed after; FREEZE DECISION to add
this, the candidate does not yet require it. Analysis blinding:
FREEZE DECISION, key held outside the result authors, analysis
run on blind arm labels before unblinding.

### Sampling plan

Population: factual questions requiring an external source, drawn
from a frozen pool file whose hash is recorded before the draw,
reserve tasks drawn in the same operation in pre-drawn order.
Pool construction and contamination control FREEZE DECISION:
how tasks were built, freshness against the model cutoff date,
leak check of answers into gold. Size: 312 complete pairs is an
unfrozen proposal. FREEZE DECISION: confirm 312 with the psi
assumption stated as a bet (psi at most 0.40, price of losing is
INCONCLUSIVE), or run a measurement pilot on separate tasks first
and register the size after it. Planning values p2 and psi,
power by exact enumeration with Monte Carlo check, sensitivity
table: from `q0-experiment/v13/power-results-v13.json` (external
to this package, in the repository), cited in
the registration with denominators. Stopping rule: fixed size,
no optional stopping, no re-run at larger n under the same freeze
after INCONCLUSIVE. Missingness FREEZE DECISION (candidate:
pre-answer technical losses replaced from reserve in order, blind
to outcome; post-answer losses counted per arm, arm-differential
loss above 2 percentage points reported with best-case and
worst-case bounds).

### Variables

Outcome: binary correctness against the frozen gold source packet,
borderline counts as incorrect in the primary analysis, judged by
2 independent blind raters per record plus adjudication of splits.
Measurement gate: nominal Krippendorff alpha, at least 0.800 for
the primary claim, 0.667 to below 0.800 demotes to tentative,
below 0.667 after at most 2 retraining and relabelling cycles is
a failed measurement with no correctness claim; interval from a
bootstrap clustered by task; raw agreement, marginals and
prevalence reported beside alpha. Secondary variables: compliance
per arm, tool calls, token and money cost with currency and price
list date FREEZE DECISION, wall-clock, stripping-leak guess
accuracy, rater load in minutes. Estimand name: effect of the
single-run ordering policy, unless repeat runs on a subsample are
added FREEZE DECISION; one run per task and arm mixes ordering
with model sampling noise and the registration must say so.

### Analysis plan

Paired difference of proportions, Newcombe hybrid score interval
for a paired difference, two-sided alpha 0.05, 95 percent interval.
Exactly one confirmatory contrast. Falsifiers with consequences
fixed in advance, from protocol section 3 as amended: ordering
FAIL, measurement alpha failure or refused tentative demotion,
cost above the frozen limit or undefined ratio, gate bypass or
false-block rate above frozen limits, any freeze item changed
after the first confirmatory run without a dated deviation entry
demotes the run to exploratory. Expected interval width under the
psi scenarios reported beside power FREEZE DECISION to add.
Analysis code deposited with DOI before filing; the registration
names the code version hash. Task flow diagram in the report:
pool, drawn, reserve, complete pairs, lost per arm, analysed
primary and per-protocol, denominators at every step.

### Other

Raters: 16 raters and 4 adjudicators is an unfrozen proposal,
0 recruited today. FREEZE DECISIONS: recruitment route,
independence record (task and gold authors excluded, no rater
sees both arms of one task, pair co-rating cap), calibration on
material outside the confirmatory sample with a qualification
threshold, drift-control records, consent text, compensation at
or above local minimum wage, load cap and withdrawal right,
ethics review or exemption determination. Funding and conflicts:
who pays for tokens and labelling, and the authors of the norm
evaluating their own norm, named in the registration, not hidden.
Data and code: DOI deposit linked both ways, data dictionary,
label-data licence separate from the CC BY-NC-ND 4.0 text licence,
gold-packet redistribution exception named with its substitute
form (source metadata, hashes, locators). Per-record logging:
model version returned by the API, time window, decoding
parameters, corpus snapshot hash; a mid-window version change is
a deviation entry, not a curiosity. Publication commitment:
result reported regardless of label; Registered Report stage 1
is the stronger route and, if chosen, replaces this filing order
with journal review before data, exploratory background disclosed
either way.

## What filing does not fix

Preregistration timestamps a plan; it does not make the rubric
valid, the pool uncontaminated, psi small, or 0.800 reachable.
Those are measurement questions the pilot and the alpha gate
answer. A filed registration with a failed alpha gate is a
successful registration and a failed measurement, and both halves
get reported.
