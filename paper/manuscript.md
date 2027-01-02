# Research-first: evidence before claims

Authors: Paulina Janowska and Gniewka.

Polish version: [manuscript-pl.md](manuscript-pl.md).

Language rule for this pair: each version carries equal weight. A difference
between the English and Polish texts is our defect to repair. Until repair, the
narrower claim is the one to trust.

AI disclosure: Gniewka is an AI agent and a co-author of this work. Paulina
Janowska decided the authorship for this work on 2026-12-29 at 19:06 CET, in the
words "Paulina i Gniewka razem", and that decision applies to this work only.

Licence: Copyright 2026-2027, Paulina Janowska and Gniewka, together. Material added in 2027 stands under the same licence as material from 2026. Changed by Paulina Janowska on 2027-01-02: this article text is CC BY-NC-ND 4.0, so share it verbatim, noncommercially, with attribution to both authors and a link to the licence; do not distribute modified versions and do not use it commercially. Code in this repository is dual-licensed MIT OR Apache-2.0 at the recipient's choice. The logo and ANTYDIZAJN marks stay all rights reserved. Use beyond those grants takes prior written permission. Ask Paulina Janowska in writing, through the GitHub handle `antydizajn`. Her written answer records both authors, the exact scope, the files and hashes covered, its date, and Gniewka's consent or refusal explicitly. An answer missing any element is incomplete permission, silence is not permission, and a written revocation ends permission for future use beyond the grants, not the grants themselves. Without asking, you may read this work, test the idea, run the code under its licence, and quote as the law allows. Copying `.gitattributes` alone or `MANIFEST.sha256` alone needs no permission. Third-party material quoted here keeps the rights of its own authors. The exact split for the package files sits in [../LICENSE.md](../LICENSE.md).

## Abstract

Research-first is a work order: name the people who do the work, read what they
made, errors included, and write conclusions last. Whether that order improves
outcomes, we do not know yet.

On 64 public tasks, every arm could search at least once and at most twice per
task, so the search limit was the same while the searches themselves could
differ. Strict normalized label-and-substring counts were research 42 of 64, prose
41 of 64, with persona and generic tied as best comparators at 43 of 64. That rule
checks normalized label containment on AVeriTeC and a normalized gold or alias
substring on FreshQA. Research missed the frozen margin of 10 percentage points.
On a separate set of 128 tasks, a different rule, strict regex matching of
required accept patterns with no excluding reject pattern, gave research 111 of
128 against 42 of 128 for the best baseline, at at least 275 tool calls reported
by the runners and with surrogate reference labels. That contrast bundles
retrieval with order, so it does not isolate an ordering effect. Human labels of
our own answers number 0, apart from 28 and 3 marked test ratings
excluded from export and analysis (sections 10 and 11).

Checking whether cited text contains a claim's wording gave kappa 0.0329 on 468
AVeriTeC claims and 0.0500 on a 90-claim SciFact sample, with both intervals
including zero. On the full 300-claim SciFact pool the same checking gave kappa
0.0601, interval 0.0031 to 0.1210, accuracy 106 of 300 against 124 of 300 for
the majority class, so the sample interval including zero is not the pool
result. On 42290 VitaminC pairs of revision type real, in 13645 case_id clusters,
from Hugging Face the same checking gave kappa -0.0044, interval -0.0079 to
-0.0010, accuracy 9448 of 42290 against 21102 of 42290 for the majority
class. The pair label there follows from a contrastive construction, not
from independent adjudication of each pair. A blinded model auditor
(blinding was procedural only: gold in the same directory, no session
record proving the auditors did not look) scored 80 of 90, kappa 0.8333,
on a stratified sample (section 12). The validator rejected 19 of 22 attack probe rows, and the 3 that passed
mean consistent form at a contract boundary, not a caught attack. The interceptor
stays a hypothesis on an English set assembled from ready sets written earlier for other
purposes, with labels from how the cases were built, an author who had read earlier results and no Polish
cases: false blocks 61 of 72 for version 2 and 67 of 72 for version 1, bypasses 3 of
272 for version 2 and 2 of 272 for version 1. The 80 bare
prompts are 40 scenario clusters and the 60 supplied prompts are 30 clusters. The remaining 204 cases, 128 night4 fresh-fact questions and 64 ready-set prompts (32 AVeriTeC and 32 FreshQA) inside the 272, and 12 benchmark supplied prompts inside the 72, carry no cluster structure in the source record, so their clustering is unknown.
The denominators therefore count prompts, not independent trials, and the
internal cases cover supplied material only. After a fabricated source record 71 of
272 passed, including 3 that were already passing, so 68 passed only after it.

Stage A hashed a candidate design; it did not freeze it. Stage B, the run
freeze, is still open, and recruited people number 0. The proposed 20 people
(16 raters and 4 adjudicators) stay an unfrozen proposal. Token and money cost stayed unmeasured.
A GPT review scored an earlier version 4.8/10, with model, prompt, operator
and independence unrecorded.
Section 19 reports the repair and strengthens no claim above.

## 1. Problem and working definition

Consider an instruction that assigns a model a professional role. Marketing
specialist. Reviewer. Researcher. Whether the model then writes in the style of
that role, although the label arrived by itself, is part of the question below.
The prompt itself leaves person, artefact, method and error history unnamed.
Training may still have encoded practice from real people, so a model answering
an empty prompt may still draw on that encoded practice. Paulina Janowska named
the phenomenon false theatre: an agent reproducing an imagined specialist cut
off from reality. We reformulate that naming as an open question, and the
reformulation is ours by itself, and this article leaves every marketing
specialist unnamed, with actions and artefacts alike. We state that absence as a
limit against Paulina's definition. Our opening scene is an illustration. We
claim that much for it, and that claim ends there.

Research-first reverses the order. The agent first identifies people who do the
relevant work. She reads what they produced and decided. She checks their errors
and the numbers from their work. She writes after that reading, taking a role
only when a role still earns its place. Evidence precedes the claim. We can
refuse a claim when the reading contradicts it. Then we rewrite it or drop it
before deposit. That is a norm for the work, while each draft still needs
checking. Our own pilot is one sequence behind that norm. Its headline reached
the artefact stronger than its estimates from the audit file allowed. An audit
gave FAIL, and the deposit was held. That hold is a historical event in that
case. The frozen plan and the gate ledger for that audit are both absent from
this package. This article therefore reports the sequence and the hold. A
recorded verdict and a proven cause both stay unclaimed here.

We give the ordering five steps. We write the steps as instruction for the agent
doing the work, and the article keeps our voice as its authors:

1. Fix the question and acceptance criteria before data, in a written plan.
   Freeze that plan before data arrive. Hash its exact bytes. Record that hash
   before any data arrive. An outside anchor is required. Use a hash deposit
   outside the work, or a register whose head is anchored outside the register
   before data arrive. A chain by itself falls short. Its author could rewrite
   it from zero. A date written by the author falls short of an anchor. Later
   amendments go in as dated additions, each with its reason and its own outside
   anchor, while the frozen text stays readable. An amendment after seeing data
   lowers the claim to exploratory status. It keeps confirmatory status only
   under a narrow rule. The frozen plan must already fix that exact amendment.
   It must also fix a decision rule blind to the outcome. The record of applying
   that rule must itself be anchored before unblinding. Unblinding means the
   first sight of the outcome by anyone able to shape the amendment. The record
   must be anchored before that first sight, and its inputs must exclude the
   outcome. A blinded executor applies the rule, or the anchored record shows
   those inputs. An amendment anchored only after that first sight earns
   exploratory status. A plan that merely permits a later change is a loophole,
   not a freeze. Name what evidence would change each claim.

2. Read the main text of primary sources before citing them for a main claim.
   That is the goal. Name each gap. Keep claims inside the scope read. We cite
   Hu and co-authors from title and abstract only, for the direction given
   there. Araujo and co-authors give two numbers, 9 models and 27 tasks, from
   the abstract. Their reading status is disputed. Appendix A counts the reading
   gaps: 4 of the 7 reading-table cited items carry gaps, with six gap instances
   in all. Split reading is a separate limit, flagged where it occurs. It gives
   union coverage, while whole-text reading by one reader, with one reader
   holding the whole text, is a different thing. Note appendix, supplement,
   bibliography and figure gaps per source. Keep every claim inside the scope
   actually read.

3. List each main claim the ledger covers before data arrive, and again before
   writing prose. Give its status, its evidence and what would count against it,
   with each falsifier fixed before the results it tests. Hash the ledger and
   anchor that hash outside the work before data arrive, exactly as step 1
   anchors the plan. Name proposals outside the ledger as proposals, with claim
   status withheld. In this article that ledger is C1 to C12. Section 5
   proposals, package surfaces and our evidence, provenance and contribution
   claims sit outside it, each with its status given where we cite it. We also
   owe the ledger a provenance. This article gives no freeze date or hash for
   its section 8 ledger. A reader cannot check the order. Ledger timing against
   data and prose is unverifiable here. That gap is a shortfall against this
   step, and we name it as one.

4. Report the inference unit, intervals and comparison family. That reporting
   rule governs numbers carrying an inference. Descriptive counts and section 5
   analogy numbers sit outside it, as the abstract names. Give each interval its
   level, fixed at 95 percent here, and name the method that built it. If the
   method goes unnamed, say so, and treat that gap as a bar to any confirmatory
   reading. List the comparison family before data, and name the correction for
   that family, Holm or another stated rule, before data too. Call a null result
   a non-detection inside its scope, rather than absence of effect.

5. Attack the exact artefact before deposit or publication, as section 4 defines
   the gate. Use at least two reviewers. They must not have written the artefact
   or done the research behind it. That is what independent means here. Each
   reviewer works in a separate session, lacking the executor's transcript and
   any expected verdict. Each brief carries the artefact, the claim or decision
   under attack and the mandatory attack classes. The brief also leaves out any
   disposition of attacks prepared by the coordinator. Reviewer choice and
   briefs go into the frozen plan, where later readers can attack that choice.
   Reviewers from one model give transcript independence only. Model
   independence stays at zero here. We state that limit. Freeze the attack plan
   before the attacks. Cover every mandatory class. Meet the numeric floor from
   section 4 too. Each attack quotes the artefact and states a failure scenario.
   Report attacks executed over attacks planned. PASS needs a complete
   denominator, every mandatory class covered and zero FAIL attacks on the exact
   hash. Enter the verdict in the ledger before deposit. A FAIL verdict blocks
   deposit, submission, publication and promotion until repair, a new hash and a
   fresh attack on the new hash.

Three failures are separate throughout the article, because they have different
remedies, and a label may leave competence exactly where it was. Form may
improve while content sits still. A check may exist on paper and stop zero
claims in practice. The method is designed against the third failure, through a
gate with consequences, and against the first, through grounding roles in people
and artefacts. Whether either design works is a measurement question. Ledger
statuses separate design intent from measured effect where both exist. Not every
claim has both fields. For the second failure, the method offers a distinction
given in section 2, with no dated note here that it was adopted before results,
so that form gains stop masquerading as content.

### Q0 and open questions

The main question, Q0, compares whole orderings. Does research-first, with a
gate that has consequences, change work outcomes against persona-first and
prose-first orderings? Work outcomes and reporting language are separate
endpoints, not alternatives. Either could change, both could change, or neither
could. Outcomes could also worsen while reporting improves. A complete design
would need a primary endpoint fixed before data, and one candidate is blinded
task success or content accuracy per brief or mission. Reporting language would
then be a secondary endpoint, scored separately, and this article still lacks a
complete design that could answer Q0. The four questions below are incomplete
proposals. We give no operational thresholds, margins, sample sizes or decision
zones for them. Naming them as falsifiers with decision rules would claim a
completeness beyond their reach.

Q0a asks about the activation package and about grounding. In the pilot,
activation carried a named-person component, one realisation per domain. Q0a
still has to choose between one identified person and several fused experts. One
proposed contrast would compare activation with generic specificity. Generic
specificity there would need detail matched under a rule fixed before data. That
rule could be equal word count within a named tolerance, and person, artefact
and method would go unnamed in that condition. Another proposed contrast would
compare activation with method-only, as section 3 names those pilot conditions.
Neither contrast isolates reading the main text of sources. A further proposed
contrast would hold the package fixed and vary that reading by itself. Lacking
such a contrast, attributing any effect to the reading step is impossible in
Q0a. Open points include the brief frame, assignment and judge calibration
within each condition. The comparison family, power and a margin for a
decision-relevant gain are also unstated.

Q0b asks whether the gate adds value beyond its authors, and open points include
the unit, artefact or version, and the registry frame. Author predictions could
be gamed by under-flagging flaws. Auditor blinding to verdict and prediction is
undesigned. Denominators for passed and stopped artefacts are unstated.

Q0c asks about cost and reporting. Open points include the mission frame,
assignment, and what counts as one accepted result, and cost fields must be
disjoint before any sum means anything. Conversion prices, the observation
window for shipped errors and classifying severity are undesigned, and content
aggregation per mission and the reporting comparator are also unstated.

Q0d asks about interaction rather than the whole ordering again, and it asks
whether reading, grounding and the gate together differ from their separate
components. Q0a to Q0c therefore sum to less than Q0, and Q0d is not a
restatement of Q0. The combined treatment itself is undefined. A repair loop
after a gate FAIL changes the contrast. So do the number of reviewers and the
budget unit. How stopped briefs score also is open. So do the reporting
comparison and the place of cost.

We state withdrawal conditions qualitatively at this stage. A future design must
state its margin before data. That margin must be justified by decision
relevance by itself, and the same rule must be able to earn a claim or withdraw
it. An inconclusive result would persuade nobody of the claim, and it would also
leave untouched any prior or procedure level by itself. Any earned claim would
cover only the frame actually sampled. We have zero of these measurements yet,
which section 8 lists claim by claim.

## 2. Persona: the empty-role question

The strong form of the empty-role hypothesis claimed that persona prompting is
empty in every case, and we retire that form as a claim we make. Retiring it is
not disproving it, and this article offers no measured counterexample to it.
What is left is an open question. Whether an expert label alone adds content is
open for every scope, and alone, in this question, means a label whose prompt
leaves person, artefact and method unnamed. A bare title is the narrower case:
title words with detail missing. A loss condition can be stated for a specified
scope. The question loses in that scope if a label by itself beats its control
there. The gain must exceed a margin fixed before data, on a content endpoint
stated before data. For the question as a whole, the scope set must be named
before data. It loses as a whole only under a rule for combining scopes fixed
before data. A gain in one later scope would narrow the question, not rescue it.
No scope set, rule for combining scopes or numeric margin is named. No scope is
therefore settled by this article. Moderating variables need a priority order
and a stop rule. First comes the boundary between label and detail. Next come
task type, then prompt length and placement. Model optimisation comes last in
that proposed order. A design would separate them in that order and then stop. A
moderating variable found after data would open a new scope. It could not rescue
a result in the tested scope. No effect of a label by itself is established for
them to explain. A design that varies only the label leaves them entangled.
Parametric knowledge is a rival mechanism throughout. A label may activate
practice encoded in training, rather than imitation of an imagined role. Those
mechanisms can produce similar surface text. No measurement separates them. The
form and content slogan is a metaphor here. This article gives no common scale
for form and content. No measurement of that comparison is claimed.

The operational boundary of an empty label is undefined in this article, and
where a title ends and detail begins is an open question. Which label wordings,
placements and controls a test should use is also open, and domain margins for
alignment, safety or search outcomes are unstated. These are incomplete
proposals, not a falsifier ready to run. By content we mean factual accuracy and
task success against a ground-truth criterion. Invented positions attributed to
real people count as content errors. Form means judged clarity and judged depth.
Register is not measured in the cited material used below. Register claims from
it stay unmade here. Safety, alignment and search outcomes count as content when
measured against a task criterion. No prompt class is excluded by the intention
behind it. If such prompts are tested, the prompt text and the task define the
scope.

This article reads two cited studies against the strong form, and their material
here is thinner than that reading needs. Gains and non-detections from sources
get the same thin-material standard below, and each falls short of a measured
counterexample and of measured support. Principled Personas, arXiv:2508.19764v1,
tested 9 models across 27 tasks. Those two numbers rest on the abstract in
research/arxiv-list-en.md. The reading notes in
research/arxiv-reading-notes-en.md carry no Araujo section. A whole-main-text
status sits in one cell of an outline table, while an earlier note says PARTIAL,
about 31 percent of the main text, with the basis for that share unstated. Who
closed that reading, and when, went unrecorded here, and figures are known from
captions only, and an appendix gap is at this citation. No denominator for a
usual direction of change on objective tasks is cited. The cited material gives
no effect size for a typical change either. Direction alone, with no magnitude,
falls short of a counterexample in this article. One cost in that record
concerns detail rather than expert gain. No model, task, denominator or interval
for that cost in that record is cited. That report warns only that detail is a
moderator to test. The title and abstract of PRISM, arXiv:2603.18507v1, report
expert personas improving alignment while damaging accuracy. That alignment gain
from the source is a neighbouring gain at the same thin standard. It is not a
measured counterexample, for the reasons that follow. We do not have condition
labels for PRISM in the material we read. We therefore cite only the direction
as given there, with establishment still open. PRISM numbers stay withheld here.
A moderator list is unenumerated here. Package reading notes for PRISM conflict,
so the narrowest status governs. In neither study does the material we read
establish whether the persona prompt was a bare label or a label with detail.
These studies mark where the question would need testing. They do not settle it,
and they are not claimed as measured counterexamples.

Basil and co-authors tested expert persona labels in arXiv:2512.05858v1. The
prompt was an elaborate domain label rather than a bare title, and the main text
was read whole, with figures read as captions only. Six models answered 498
multiple-choice questions in total. The split is 198 GPQA Diamond questions and
300 MMLU-Pro questions, and each question had 25 trials in each of nine
conditions. The inference unit given in the material is the question. Trials
nest inside questions, across models and conditions, so trials fall short of
independent questions. The comparison family for that grid is unstated. One
condition carried an elaborate domain-matched expert persona label. Person,
artefact and method all stayed unnamed in that prompt. By the definition above,
the condition therefore tests a label by itself. Detail still separates it from
a bare title, though. We call it a neighbour of that narrower bare-title
question, and we claim no closer match. A neighbouring test here meets the
label-by-itself definition and adds detail beyond a title. Where title ends and
detail begins stays undefined in this article. That open boundary is why we keep
the weaker word for the narrow question. The authors conclude that the label
fell short of a reliable accuracy gain for difficult factual questions of the
kind tested. Unreliable there means the gain held unreliably across models, sets
and conditions. Exceptions are visible there. The question unit does not by
itself carry a claim across models. A model-level unit or analysis would be
needed for that wider claim. No comparison family for that grid is cited, and
the unit is the question. One model improved on MMLU-Pro, a low-knowledge
persona improved on GPQA. A mismatched role produced refusals in one model. The
material we read gives no equivalence margin or power analysis for that null
result. We read it honestly as a non-detection of a reliable gain inside that
scope. From that material the excluded gain stays unbounded in our reading. We
give that neighbouring non-detection the same editorial caution we give a
neighbouring gain. That symmetry is our rule for writing, a choice about caution
in prose, and measured equality of evidential weight is unclaimed here behind
it. The result leaves persona use in other tasks open.

Xiao and co-authors studied judged quality in arXiv:2605.29420v1, using 1140
synthetic questions, 38 roles and six domains. The material we read reports
judged depth sample means of 3.638 and 3.923, and it reports judged clarity
sample means of 4.896 and 4.550, and aggregate sample means of 4.390 and 4.382.
That material leaves unstated which condition each value in those pairs belongs
to. The rating scale range is unrecorded there. Each mean therefore lacks a
scale. Interval and equivalence test both stay uncited for the aggregate pair.
The aggregate is irreproducible from the reading notes. Those notes also record
a question-type denominator short by 6 and suspect citations in section I of
that work. Those defects travel with every Xiao mean quoted. Depth, in that
study, is a judge's perception of expertise, with no ground-truth correctness
key, and one generator and one judge produced the numbers, and the clustering
unit for questions, roles and domains is unstated. The judge lacked human
calibration, and answer length is a possible confound. Cited at that scope,
those sample means describe judged surface qualities in that sample only. No
direction for depth or clarity is named, because the condition labels are absent
from that material. Competence itself went unmeasured there.

Persona-first advice is also sold as a product, and we examined a purposive
sample of that market on 2026-12-29, and the chain is 38 triage entries, 12
sampled pages, 11 pages opened whole and 7 classified pages. The 38 entries came
from 8 search queries, with duplicates between queries. We did not preserve the
criteria for choosing the 12 sampled pages from those 38 entries. Selection on
the outcome is undecidable here. We also did not preserve a count of unique
entries after deduplication, so no such number is given here. Market frequency
is unestimated. Every count below keeps its denominator. Seven pages opened
whole were classified as offers or sales-advice pages: 5 paid offers and 2
advice pages. One further page opened only as metadata and carried a price
there, and classification skipped it, so the classification denominator excludes
it. Of the 12 sampled pages, 11 opened whole and 1 opened as metadata only. The
remaining pages were one GitHub profile, one university page, one counterexample
course and one article arguing against the offers. A table of 10 rows sits
behind the sample. It holds the 7 classified pages, the unclassified metadata
page, the GitHub profile and the article arguing against the offers. The
university page and the counterexample course are outside the table. The course
stays outside the classification for one reason. Its promise runs against the
persona-first label. Its practical exam was still in preparation. An exam
certificate was therefore not yet a delivered product. Exam status decides
nothing here. That map explains the denominators in full. They are 38 triage
records, 12 sampled pages and 11 pages opened whole. Then come 10 table rows, 7
pages classified whole and 4 persona-first outright among them. Five of the 7
classified pages are paid offers. Counting the priced metadata page and the paid
counterexample course gives at least 7 paid pages among the 12. Counts on 7
below therefore are conditional on that exclusion. Counting the counterexample
course as an eighth classified page gives a variant denominator. Persona-first
outright would then be 4 of 8, borderline cases 3 of 8 and the counterexample 1
of 8. The classifying itself is part of the finding, so our rule belongs here.
Persona-first outright means assigning an expert role is the main mechanism sold
or recommended on the page. Borderline means the role is one element of a
broader course, framework or syntax example. Under that rule, persona-first
outright covers 4 of the 7 classified pages. Borderline cases cover 3 of 7. A
persona effectiveness claim with no persona measurement shown occurs on 5 of 7
pages. A persona outcome measurement shown on the page occurs on 0 of 7. On 1 of
7 pages, a prompt example gives the persona a fictitious track record. That
biography sits inside an example. It is not a seller claim that the history is
true. Legal identity was verified independently for 0 of the 10 table rows in
that table.

Sellers stay unnamed in this article, because naming would require independent
checks of affiliation, track record and homonyms outside the offer page. A later
identity check covered the 10 table rows, and those 10 rows are 8 offer or
advice pages, 1 repository profile and 1 article against the offers. Five rows
identified a person. Five rows carried only a brand or pseudonym. Legal identity
was verified independently for 0 of the 10 rows, and among the 5 rows naming a
person, it was verified for 0 of 5. Among those five, the check found one hard
homonym. A different academic person carries the same name there. That check
does not establish that the person on the offer page is not real. Brand, page
claim, URL and retrieval date therefore form the citation unit. We keep the
sample file, with its URLs, in the research files listed in Appendix A. Our
narrow observation is 4 of 7 classified pages presenting persona-first offers
outright. Five of 7 are paid offers in the classification, including one
borderline case. That observation rests on how we classified those pages, rather
than on that paid count. A denominator for whether the offers work is outside
the sample. It says nothing about seller intent, and a purposive sample cannot
estimate market frequency.

## 3. Grounding the role: person, artefact and our pilot

Grounding as a goal means attaching a role to an identified person and that
person's artefacts. The pilot below carried a named-person component. Records
conflict on its make-up, and the count of people in one realisation is unstated
below. The closest operationalisation we read is mimeo, a tool compiling a
person's public corpus into a skill file, arXiv:2609.00453v1. Two readers split
that reading, as Appendix A describes, and quotations are checked against a
cache. The author's stated boundary is narrow, and the material describes mimeo
as an inspectable reference on a person, and transfer of the person's judgment
is undemonstrated in that study. Personas without sources named undocumented
positions in a range of 1 to 4 cases in the record out of 20, while the no-skill
and mimeo conditions gave zero such cases. Two units need separating. The person
unit is 4 main profiles, run by one agent. The test unit behind the range of 20
is unstated. So are the value entering any test, the test itself, its level and
its comparison family. Four LLM judges scored the outputs. Panel agreement
decided a result, and the material we read gives no rule for what counted as
agreement among the four. The quotation filter rejected 41 of 311 spans. On
single-record items the compiled skill scored 20 of 20 against a range of 15 to
17 of 20 in the material for BM25 retrieval, with unit and selection rule both
missing for that range. With those pieces missing, whether distillation beats
retrieval is unresolved, and the answer key came partly from the same corpus
that the skill was compiled from. That makes the comparison partly circular. The
agent opened the skill file in only 5 of 16 runs. In runs where it stayed
closed, that file could not ground the answer through its contents. Other
effects of a closed file were not measured there. No measure of recognisable
voice, with its raters and contrast, is cited. Transfer of method went
undemonstrated. Grounding therefore is inconclusive on this evidence, and we
leave it there rather than borrow strength from neighbouring results. The range
keeps its person unit of 4 profiles and its unstated test unit. The no-skill
condition also sits at zero.

Our own priming pilot asked a neighbouring question, and its limits belong
beside its numbers. The pilot is exploratory, its audit gave a FAIL verdict, and
this package contains neither its data nor its code. Readers have no route to
reproduce the numbers. The numbers below are pilot estimates from the audit file
and the research ledger in this package. Of the 11 point values, 2 carry a
direct experiment label in the source, 4 rest on inference from record order,
and 3 rest on the design fact that generic specificity appears in experiment 6
only. The remaining 2 stay unassigned. Inference therefore carries the
assignment for 7 of the 11 values. Both call counts, 360 and 432, come from the
research ledger. So does the generic specificity against label point estimate.
NAME_ONLY values are unassigned to an experiment here. An earlier version of
this section reported point values with no experiment named. That unnamed set
matches neither experiment in the audit in this package. Its source is not
recorded, and this article withdraws it rather than reconciles it by guesswork.
The authoritative version of the experiment 6 data also is unresolved in the
material. The estimator, interval model and judge-combination rule are absent
from this package. Of the 5 audit intervals, 1 carries a recorded level. The
research ledger records that 95 percent level, and the audit row repeats it. The
interval model is missing from both records. Reporting only that interval would
select among contrasts. Pilot intervals are out of this main text. One exception
follows below, the 95 percent interval for method against generic specificity.
It is shown because the research ledger records its level, and that selection
reason is given. Everything below is a pilot estimate from the audit file or the
research ledger, with those limits attached. Citation as a confirmatory result
would misstate its status. C3 and C4 live in three namespaces in this package.
Audit C3 is the grounding contrast. Manuscript C3 is the activation package.
Research-ledger C3, in its wording, is grounding a role in a specific person and
method against the label alone. The pilot itself used that named-person
component, as defined below. Audit C4 is NAME_ONLY. Manuscript C4 is method
against generic specificity. Research-ledger C4 also concerns method against
generic specificity, in its own record. A bare C3 or C4 citation from this
package is ambiguous. Name the namespace. Every time. Audit rows labelled
MEASURED are read here as RECORD only. They record estimates from the audit file
and carry no inferential conclusion here. MEASURED would require an inferential
conclusion with its method stated.

The measurement identity is thin and is stated at the numbers, and experiment 5
ran 5 conditions over 24 briefs, with 360 calls in the research ledger.
Experiment 6 was added after the experiment 5 results and criticism of them. It
used the same 24 briefs, with 432 calls in that same ledger. It shared the
generator and the judges. It is therefore an adaptive pilot rather than an
independent replication. Counting two experiments as two independent
measurements is barred. The call counts fail to decompose from this package.
Both counts come from one ledger entry, while the audit carries only a source
formula for 432, and that formula is wrong, as below. The counts 360 and 432
each imply a third factor of 3 beside conditions and briefs. That factor is
nowhere described as repetitions, generations or judges. The number of judges
and their aggregation are absent. The audit itself flags a source formula of 6
by 24 by 2 equalling 432, which is arithmetically 288. Both call counts
therefore are unreconciled values in the record, not a reproducible measure of
scale. The material treats the brief as the inference unit, without showing
assignment, pairing, estimator or how judges were combined. It covers three
domains of 8 briefs each, with no domain names in this package. The named-person
component has three realisations, one per domain. Realisation and domain are
inseparable. For generalisation to named persons, the effective sample is 3
realisations rather than 24 briefs. For briefs inside these domains, the unit is
24 briefs. For generalisation to domains, the count is 3 domains. The record
leaves unstated how many people enter one realisation. The audit calls the
component a named person, the research ledger calls it one expert fused per
domain, and we leave that definition conflict visible here. Estimates over 24
briefs fail to generalise across identified persons. One generator produced the
outputs and large language model judges scored task quality on a scoring scale,
with human raters missing. Neither the audit record nor the research ledger in
this package states that scale. Its source is unrecorded, and we name that lack
here. A point therefore has no recorded denominator or meaning beyond that
unrecorded scale. The generator and judge model identifiers are absent from this
package, their family relation is not recorded, and possible same-family judge
bias therefore is open rather than assumed away. Label is the name of a
condition. Its prompt text is missing from this package, as below. Activation in
this pilot means role, named person, artefacts and method together, as the audit
defines the package. Each domain had one realisation of that named-person
component. The record leaves unstated how many people that realisation fused.
The three domain names are missing from this package. Method-only is the name of
another condition. Its prompt text is missing too, and role presence in that
condition is unsettled in this package. Generic specificity entered experiment 6
as an added control, so the research ledger records. The audit and the ledger
leave unstated what its prompt contained, so equal detail against activation
went unmeasured here. The package gives prompts, word counts or token counts for
0 of 6 conditions. A repair list in the audit asks for exact prompts with word
and token counts. Failing that, it asks us to drop matching claims. Generic
specificity appears in experiment 6 only. The audit also names a NAME_ONLY
condition. Its exact prompt definition is missing from this package. Its
definition is in conflict inside the package. The audit repair list suggests
renaming NAME_ONLY to person and work. A suggestion settles composition in
neither direction. We leave that definition unsettled here. Counting conditions
gives one further condition. Experiment 5 lists 5 conditions and experiment 6
adds generic specificity, reaching 6. Five names cover label, activation,
method-only, generic specificity and NAME_ONLY. One condition therefore is
unnamed in our reading. That sixth condition is our inference from the count.
The record itself names it nowhere. Carrying it from experiment 5 into
experiment 6 is inference too. NAME_ONLY values stay unassigned, so that
inference rests on arithmetic alone. The condition list in this article is
therefore incomplete. That inferred condition and its results are omitted for
absence rather than by choice. Every contrast shown below is read under that
selection limit.

Activation against label was +1.19 points in experiment 5 and +0.92 points in
experiment 6. Audit C1 and the research ledger label both assignments directly.
The record gives +0.98 and +0.75 points for method-only against label, in that
order. Audit C2 and the ledger give the pair with experiment labels missing. We
read the first value as experiment 5 and the second as experiment 6, inferred
from record order. The grounding contrast bundles role, named person, artefacts
and method against the method-only condition, and the record gives +0.21 and
+0.17 points for it, in that order. Audit C3 gives that pair with experiment
labels missing too. We assign experiment 5 and experiment 6 by record order
again, as an inference. Method-only against generic specificity was +0.29 points
in experiment 6. Generic specificity appears in experiment 6 only, and that
design fact carries the assignment. The two generic specificity contrasts below
sit in experiment 6 under that same design fact. Generic specificity against
label was +0.46 points, from the research ledger. Activation against generic
specificity also carries +0.46 points, a second contrast with the same numeral,
and the research ledger in this package carries both numbers side by side. We
report no derived estimate from combining them. The experiment 6 data version is
unresolved, so a shared data version behind the two numbers is absent. No
inferential claim and no share-of-gain claim follows from those numbers here.
For NAME_ONLY against label, the audit reports +0.25 and +0.40 points. The
material leaves each value unassigned to an experiment. With its definition
unsettled, we leave both values unassigned rather than add an inference from
record order. Audit C4 gives partial intervals for both values, with upper
bounds recorded, and lower bound, level, test and comparison family are missing
for both. We omit those partial intervals here under the selection rule above.
That rule shows the interval with a recorded level and leaves unlevelled
intervals out. Those values are estimates from the audit file from 24 briefs,
full stop. With the definition unsettled and in conflict, they leave a name
alone open either way. No adjusted values are reported in this section. This
section reports 11 point values. Documents in the package give comparison family
sizes of 6 and 8 contrasts. A recount after seeing results gives 9. No document
in the package reconciles those three counts. One inferred condition is unnamed
and omitted, so selection is incomplete. Withdrawn adjusted values are out of
this text. Their unit, scale and comparison family are not stated together in
the material.

Equivalence is unestablished for every pilot contrast shown here. No equivalence
test result and decision are reported in this main text, and no margin fixed
before data is shown in this package for those contrasts. The audit names a TOST
procedure, two one-sided tests for equivalence, for the grounding contrast, and
its margin of 0.5 was post hoc, with no result recorded and no decision. Method
against generic specificity is a different contrast. For that contrast the audit
gives an interval from -0.19 to +0.75 over 24 briefs, and the research ledger
records its level as 95 percent. The interval model is not shown. The interval
reaches beyond 0.5, but that margin belonged to the grounding contrast. The
grounding contrast therefore carries estimates from the audit file. The method
contrast estimate and its interval stand in the audit file and in the research
ledger, and we cite both records for them. That estimate does not separate the
method from generic specificity here. It also does not establish that the two
are equivalent.

The pilot audit gave FAIL, and the failure is part of the evidence. We count 51
attacks in the audit, across three lenses whose attacks partly overlap, so 51
counts attacks in the record rather than independent flaws. The planned
denominator is absent from this package and is not verifiable here, and the
headline was stronger than the estimates from the audit file allowed. One claim
about generic specificity conflicted with the point estimates. The comparison
family differed between documents. The deposit package lacked required files
from outside it. That enumeration is partial. The audit also lists a conflict
over robustness across the three domains at 8 briefs each. It records a
denominator for judge blinding and the name ban that another source contradicts.
That source gives 0 of 48, against 96 generations carrying a name. It also
records conflicting output-length figures for experiment 6. Each of those bears
on the numbers above. The frozen plan and the gate ledger for that audit are
absent from this package, and the audit report gives no canon version at its
verdict, and a second gate after repair is likewise undocumented here. This
article therefore counts neither the audit nor a second gate as a recorded
verdict, and that disposition holds in this section, section 4, the abstract and
the claim ledger. Historically, the pilot deposit was held after the FAIL in the
record. That hold is an event in the record, not as a verdict this package can
document. Expectations recorded for later versions are listed separately in
section 8. A stronger claim needs an authoritative data version, fresh briefs,
identified generator and judge models, a recorded interval model and a judge
outside the generator family.

### Later checks on scoring and task difficulty

A small labelling check came after the pilot. Two blind model labellers from the same
model read 24 pairs, each pair holding one claim and one quoted fragment, with
the author labels and the structure-validator verdicts removed. They agreed with
each other on 24 of 24 pairs. Agreement between two labellers from one model is
agreement of reading habits. It is not independence, and it is not truth. Each
labeller agreed with the author labels on 22 of 24 pairs. The two disagreements
are G01 and G10. In G01 the fragment names a version and leaves the release
claim unstated. In G10 the fragment says a hash is required and leaves the
structure-validator program unnamed as the party requiring it. Both labellers
marked G01 and G10 uncertain. A human labeller is still missing. A human
adjudicator for G01 and G10 is still missing too, so we do not call either side
right.

The structure-validator program matched 20 of 24 pairs against the author labels
and 20 of 24 pairs against the shared labeller labels. The same total hides a
change in the errors. Against the shared labeller labels it produced 4 false
positives and 0 false negatives. A false positive here means the program said a
fragment supports a claim while the labeller labels said it does not. The
program also carries 143 unit tests, and all 143 pass, including 10 tests from
round 11, 9 tests from round 12, 8 tests from round 14 and 5 tests from round
17, after the repairs in those rounds. The repair lists stay finite, so the next
form of a repaired class can still pass. The validator still rejects 19 of 22 recorded
attack probe rows, and 3 of 22 pass on the named boundaries S4, S5 and S16. Classes
11 and 12 are contract boundaries, not list repairs: false statements outside
the claims list are invisible (S4), a claim need not appear in the answer (S5),
scope is a declaration by the row author (S16), and PASS means the row is
internally consistent, not that the source exists. A consistently fabricated
event, output and fragment still passes, because provenance outside the row is
not checked. Passing unit tests beside rejected attack rows is exactly why we report
both numbers. Neither number measures whether research-first improves work.

Task difficulty failed its calibration twice. In the first pool of calibration
tasks with source packets, four arms each scored 40 of 40. In the second pool,
the one arm we ran scored 40 of 40, and the other arms were not run on that
pool. A score at the ceiling cannot separate one ordering from another, so we
rejected the first pool for the comparison and claim no separation from the
second pool either. The replacement test is designed, and design is all it is so
far. It holds 16 briefs drawn from real research work and a blind scoring rubric
with scores from 0 to 2 on each dimension. Each named practitioner now has an
artefact matching the method role in the brief, 16 of 16, with 0 uncertain and 0
failing that fit. That fit does not cover the strong client claim in a brief. A
design for sealed independent source dossiers and human labellers now exists,
with fields, separated roles, sealing before any run and minute scenarios. At 12
minutes per assignment, the pilot with calibration comes to 2688 minutes before
adjudication and dossier work, and scoring the planned grid comes to 13056
minutes. Those are planning scenarios, not measured cost. The dossiers
themselves stand at 0 of 16. Human labellers stand at 0. Until dossiers and
labellers exist, the 16 briefs measure nothing, and we report no result from
them.

The written protocol for that comparison, version 12, also carries a hard number
against itself. Across 6 simulated decision cells, with 120 tasks, the smallest
power of the decision interval, a BCa interval, is 0.0345. BCa names a bootstrap
interval with bias correction and acceleration, and power here means the chance
that the decision rule detects the simulated gain. The planning floor written
into protocol version 12 is 0.024, after subtracting a reserve of 0.010 from
that smallest power and rounding the result down. Version 12 does not raise that
power. It changes who can know the nonce before the pool and what a rejection
can still buy. The author never holds a share. There are 3 holders, each
independent of the author and of each other, and each share carries at least 128
bits. Any 1 or 2 shares do not give the nonce, so knowledge of the nonce before
the pool requires collusion of all 3 holders with the author. Statements do not
prove the absence of informal collusion. The rule raises its cost to 3 people
and does not prove innocence. Any tool rejection now ends the run at once. No
further call follows, no final model answer is accepted or issued, model text
after the rejected event is discarded unread by the scoring path, and the
outcome is a canonical abstention. The fact of rejection still reveals something
to the model. The protocol does not hide that. It removes every place where that
knowledge could be spent in an answer. In that simulated world, 120 tasks detect
almost nothing. We keep the number in the protocol instead of rounding it away,
and any claim from such a run would have to survive that floor first.

### Three night checks, two ceilings and a pilot below it

Three checks ran overnight. The first two separated nothing. The third changed
the task pool to fresh facts, where the baseline fell below the ceiling gate and
the research arm answered its target facts, on measures that are not one common
measure. That is the result, and it is less than their size suggests.

The first test held 600 exchanges in 2 waves. Each wave held 75 fictional tasks
with a source fragment attached, and each task ran in 4 arms, so each wave held
300 exchanges and each arm held 150 exchanges across the 2 waves. The arms were
a research instruction, a persona instruction, a generic specificity instruction
and a prose instruction. Every arm received the source fragment in the prompt.
Separate subagent sessions ran the arms, all from 1 model family, and human
labellers numbered 0.

All 4 arms hit the ceiling. Research scored 150 of 150, persona scored 150 of
150, generic specificity scored 150 of 150 and prose scored 150 of 150. The
prose number needs its correction stated plainly, because an earlier count put
prose below the others. In the first wave, 9 answers failed a keyword check, and
on reading they were correct abstentions: the fragment did not carry the answer,
and the answers said so. In the second wave prose scored 75 of 75 under the
documented scorer. Counted by meaning instead of by keyword, prose stands at 150
of 150 with the rest. That recount was judged by 1 model from the same family as
the arms, with 0 human labellers, so it is a reading, not an independent
verdict. The earlier count also carried 70 of 75 for prose in the second wave,
and no such deficit exists in the exchange files, where prose scores 75 of 75 by
keyword and by meaning. Of that earlier gap of 14, 9 were a scorer artefact and
5 were a number without coverage in the data. A further 300 synthetic exchanges
exist beside this test. One model scripted those exchanges, so they are not
evidence and no number from them enters this section.

The ceiling is the result, and it is also the limit. With the source in every
prompt, the task asked for work the fragment already carried, and 4 of 4 arms
left no room above their score for a difference to show. The test therefore
shows no advantage of the research instruction over the persona instruction,
over generic specificity or over the prose instruction. It also shows no
disadvantage. A tie at the top of an easy test is not evidence that the arms are
equal on harder work. It is evidence that this task set could not tell them
apart.

So a second test removed the source from the prompt. It held 40 harder tasks,
each run in the same 4 arms, for 160 exchanges in 2 waves of 80. The arms tied
again. Research scored 40 of 40, persona scored 40 of 40, generic specificity
scored 40 of 40 and prose scored 40 of 40, with every pairwise difference at 0.0
percentage points. The tasks were still inside what the model already knew, so
the ceiling moved and stayed a ceiling. Human labellers again numbered 0, the
expected answers were surrogate labels written by the task author, and the arms,
the task author and the scorer all came from 1 model family. Shared blind spots
can raise every score together and press the differences flat, and nothing in
this design can rule that out.

The second test did measure one thing the first could not: cost. The research
arm made 48 tool calls and 43 retrieval events across its 40 exchanges, 1.20
tool calls and 1.08 retrieval events per correct answer, and gained 0 correct
answers for them, because there was no gain to be had at the ceiling. The other
3 arms made 0 tool calls. In characters per correct answer, generic specificity
cost 542.93, research cost 621.28, persona cost 688.63 and prose cost 784.58.
Characters are a proxy, not tokens, and neither wall time nor tokens were
recorded, so the full cost account stays open and C9 stays undecided. What the
numbers do say is narrow: on tasks the model could already answer, retrieval
bought nothing and still sent the bill.

Both tests also fail to match the question they were meant to serve. Q0 in
section 1 compares 3 orderings: research-first, persona-first and prose-first.
These tests ran 4 arms, because generic specificity entered as a fourth arm.
That fourth arm answers a narrower question about detail without a named person,
and it leaves Q0 itself untouched. A deeper mismatch sits under the count.
Research-first, as section 1 defines it, reads primary sources before drafting.
In the first test nobody read anything before drafting, because the source
arrived inside the prompt for all 4 arms. In the second test the research arm
did retrieve, but on tasks that needed no retrieval. What varied was instruction
wording and tool use, not the ordering of reading against drafting on work where
reading matters. Whoever calls either result a test of the ordering credits the
design with a mechanism it never switched on.

The reading behind this article has a plain shortfall of the same kind. Full
texts were opened across the night tranches, and the viewed fraction of each
text was partial, counted in lines viewed against lines extracted in each
tranche record. A page count built from that material would invent a
denominator, so no page total is claimed here. The reading gaps named in
Appendix A stand as they were.

Nothing in this section moves the gate. Completeness of the gate registers
stands at BLOCKED for 3 of 3 registers, and the latest PASS in each register
cites quoted evidence inside the entry for 0 of 10, 0 of 10 and 0 of 9 attacks,
so no PASS is claimed from them for this text either. The first two night tests
add 600 exchanges, then 160 more, and 2 ceilings. They add no verdict, no full
price and no answer to Q0. A test that can separate the arms has to start below
the ceiling, on tasks the model cannot answer from memory. The third check tried
exactly that pool.

A third check then changed the task pool instead of the arms. It held 16 fresh
tasks about 2026 facts outside the model's memory, run in 3 baseline arms in 1
session and then in a research arm in a separate session, for 64 exchanges in
total. The 3 arms without retrieval scored, on a 4-check rubric per task, 0.5469
for persona, 0.5781 for prose and 0.4219 for generic specificity. Strict success
was 5 of 16, 6 of 16 and 2 of 16 in the same order, the rubric gave a scope
floor of 0.25 even to a wrong answer that named its uncertainty, and fatal
errors numbered 11 of 16, 10 of 16 and 14 of 16. The best baseline therefore
stood at 0.5781, below the 0.85 ceiling gate stated in the protocol, so this
pool could separate the arms and the earlier pools could not. The research arm,
run in a separate session with mandatory retrieval and no access to the gold
answers, answered the asked target fact correctly in 16 of 16 tasks when scored
after the run against the gold answers by the coordinating session, 1 model from
the same family, with the target definitions in the task file cited at the end
of this article. It carried no Unknowns field, so the scope check inside the
baseline rubric has no counterpart in its answers, and the baseline means and
the research count are not one common measure. Its bill was 83 tool calls, 50
searches and 33 opened sources, which is 5.19 tool calls per target-correct
answer against 0 for every baseline arm. The 83 excludes 1 boot overhead call in
that session, and the gold retrieval behind the pilot is uncounted on the
baseline side, so the cost comparison is asymmetric in both directions. Read
that gap with its limits attached. The gold answers are surrogate labels from 1
session, human labellers numbered 0, the 3 baseline arms were written in 1
session before the gold was retrieved, and the tasks measure the bundle of
retrieval access plus the research instruction on fresh facts. They do not
isolate word order, and 16 tasks cannot carry a general claim. What they do
carry is narrower and still useful: when the answer is not in memory, mandatory
retrieval found it 16 times of 16, and guessing without retrieval in the
identity and number layers invented winners, titles, scores and exchange rates.

A fourth check ran the main set: 128 fresh 2026 tasks in 4 arms of 128, 512
exchanges, task authors, answer sessions and scoring recorded as separate
sessions, reference answers recorded as sealed before answer sessions. By the
common regex scorer, strict target was research 111 of 128, persona 40 of 128,
prose 37 of 128 and generic 42 of 128. A semantic audit then found all 17
research regex failures semantically correct, Polish negation, units and
paraphrase the regex missed, while a random sample of 20 baseline strict passes
held 19 true passes and 1 borderline false pass. We report the regex count as
primary and the audit beside it, and the corrected 128 of 128 only after the
audits below cover every pass. Research cost 275 tool calls,
2.48 per regex-strict answer, against 0 recorded retrieval calls in baselines,
by arm definition. The paired gap against the best baseline, generic, was 53.91
percentage points by regex. Wilson 95 percent intervals, task as inference unit,
were 0.7976 to 0.9154 for research, 0.2387 to 0.3973 for persona, 0.2176 to
0.3728 for prose and 0.2528 to 0.4134 for generic, paired difference interval
about 43.5 to 64.3 percentage points, best baseline chosen from a family of 3
comparisons without correction, and the gap cleared the 10 percentage point
practical threshold fixed in the protocol, which carried no cost threshold.
Layers for research were identity 47 of 48, number 41 of 48, negation 11 of 16
and missing 12 of 16. The first audit sample was 20 of 119 baseline strict
passes. A second audit, seed 2026123105, then sampled the cells the first audit
had not covered: 32 of 111 research passes, all 32 semantically correct against
surrogate gold, 0 false passes in that sample, and 48 baseline failures, 16 each
from persona, prose and generic, of which 3 were false failures, 5 borderline
and 40 wrong. One model auditor, 0 human labellers, gold not re-verified in
external sources, and no corrected full-set score computed from the sample, so
the audit does not correct the gap. A third audit, seed 2026123107, then sampled
the pass pools again without repeating audited records: 32 more research passes,
all 32 semantically correct, and 48 more baseline passes, 16 each from persona,
prose and generic, of which 46 were correct, 2 borderline and 0 wrong. A fourth
audit, seed 2026123108, then sampled the baseline failure pools without
repeating audited records: 96 more baseline failures, 32 each from persona,
prose and generic, of which 7 were semantically correct despite the regex
failure, 6 borderline and 83 wrong. A fifth audit then took a census of every
remaining pass without repeating audited records: all 47 remaining research
passes, all 47 semantically correct, and all 51 remaining baseline passes, 16
persona, 16 prose and 19 generic, of which 50 were correct, 1 borderline and 0
wrong. A sixth audit then took a census of every remaining baseline failure
without repeating audited records: all 121 remaining baseline failures, 40
persona, 43 prose and 38 generic, of which 8 were semantically correct despite
the regex failure, 22 borderline and 91 wrong. Together the audits covered all
512 exchanges. The auditors were models from one family, human labellers
numbered 0, and the reference labels were not rechecked in outside sources. The
semantically corrected full-set score, borderline never counted as correct, is
research 128 of 128, persona 43 of 128 with 12 borderline, prose 43 of 128 with
9 borderline and generic 47 of 128 with 16 borderline, a research minus generic
gap of 81 of 128, 63.28 percentage points, against 53.91 by regex. That 128 of
128 means agreement with the surrogate gold on this set, not truth about the
world, and borderline criteria may have drifted between audit tranches. Mean
answer length was 215.6 characters for research, 94.9 for persona, 156.9 for
prose and 100.8 for generic. Outside the rerun ranges the regex counts were
research 64 of 80 against generic 32 of 80, a 40.0 percentage point gap. The
call bill excludes reference retrieval, the rerun, the audit, reference and
pattern authoring, the null sessions and scoring, time and tokens were not
measured, and the 275 calls are runner self-reports without logs. Limits stand:
surrogate gold, 18 of 128 reference records not primary, 10 secondary, 6
official data and 2 other, 0 human labellers, one model family, Muse Spark, part
of the reference from primary source excerpts after rate-limit responses, count
not recorded in the reference file, and a question-assembly error repaired by
rerunning research 48, persona 48, generic 16 and prose 0 tasks in sessions
recorded as fresh. Session separation and sealed gold are coordinator records
without session identifiers in the data. This carries the
retrieval-plus-instruction bundle on fresh facts. It does not isolate word order
and does not prove general efficacy.

A fifth check tried to pull retrieval apart from order, because the fourth check
bundled retrieval access, mandatory search, frozen criteria and gate consequence
into one package. It ran 32 fresh 2026 tasks in 4 arms: RR, research order with
mandatory retrieval; PR, prose order with mandatory retrieval; R0, research
order with retrieval forbidden; and P0, prose order with retrieval forbidden. RR
scored 32 of 32 and PR scored 32 of 32, while R0 scored 0 of 32 and P0 scored 0
of 32, abstaining on every task without retrieval. Order inside retrieval, RR
minus PR, was 0.00 percentage points. That is below the 10 pp falsifier declared
in the protocol, so the falsifier did not pass and the order claim stays
unsupported in this scope, whatever the package effect in the fourth check was.
The protocol has no external anchor and no pre-data hash of its own bytes, the
gold or the questions, so by our own norm the timing of that declaration is an
author declaration, unprovable from the files, and we do not call it predeclared
in the anchored sense. The retrieval contrast was 100.00 pp, but it bundles
retrieval access with an abstention instruction against fresh facts, so it shows
that search plus answering beat abstaining here and does not estimate a general
retrieval benefit or a memory score under forced guessing. The recorded cost was
32 tool calls in RR and 33 tool calls in PR. Time is unmeasured: elapsed seconds
stand at 0 in all 128 answer rows and no runner clock record survives in the
files. Tokens are an estimate over the answer field only, characters divided by
4, so neither figure is total cost. Scoring matched an alias only on token
boundaries after correction of an original substring scorer misnamed strict, and
the rerun numbers did not change. The limits are plain: surrogate gold with
sealing unprovable from the files, because there is no seal hash, no access log
and no runner session identifier, so runners seeing questions only is a
coordinator record and a leak is neither proven nor excluded; order execution
likewise unverifiable, because the answer rows carry no criteria, ledger, draft,
arm field or session identifier and the R0 and P0 answer files are
byte-identical, so the two no-retrieval arms are indistinguishable in the data
and a copy of one file would give the same result; 0 human labellers; one model
family; and a ceiling in both retrieval arms against a floor in both
no-retrieval arms, which leaves no variance in which an order effect could show.
This check does not show that order never matters. It also does not show that it
does.

## 4. The gate and its authors: an unproven design

A method that stops only other people's claims is incomplete. This section
describes a design. It is unproven. We have not shown it works. Verbs below
state design requirements, not reports that this package already meets them.
Current gate ledgers in this package are incomplete. Their completeness
therefore carries a BLOCKED verdict, as Appendix A records. Open bypasses
remain, and we list them after the design. Named holes are part of the claim.
Nothing stronger follows. We therefore define our gate by its consequence.

### Plan, reviewers and verdict

We plan attacks and freeze the plan before execution, and each attack quotes the
artefact and states its own failure scenario, distinct from the scenarios of the
other attacks. A trivial duplicate, the same flaw under another class label,
counts toward neither the minimum nor class coverage. Reviewers are subagents
other than the artefact writers and the researchers behind it, at least two of
them, and each reviewer works separately from the others. Each reviewer entry
carries session, model and transcript identifiers. Each brief carries the
artefact, the claim or decision under attack and the mandatory attack classes.
Their briefs lack the executor's transcript and any expected verdict, and leave
out any coordinator disposition of attacks. The frozen plan records reviewer
choice and each brief, so that choice stays open to attack. Mandatory classes
cover the main claim and headline, evidence and data, method and identification,
citations and provenance, and the deposit, publication and OPSEC surface. The
verdict is PASS, FAIL or BLOCKED for an exact artefact hash, with attacks
executed reported over attacks planned. PASS requires a complete denominator,
coverage of every mandatory class and no FAIL attack on the exact artefact hash
submitted to the gate. The floor is numeric. Planned attacks and executed
attacks each number at least the largest of 3, the count of mandatory classes
and any domain minimum. Each mandatory class carries at least one executed
attack, and a 2/2 plan whose attacks bear every class label still fails that
floor. A domain skill may raise that minimum, and the frozen plan names any
raised value before attacks. Here five mandatory classes set the floor, so PASS
needs at least five planned and five executed attacks. FAIL blocks deposit,
submission, publication and promotion until repair, a new hash and a fresh
attack across all mandatory classes. Timeout, a parse error in a plan, an annex,
a report or an entry, and a missing report are BLOCKED, and BLOCKED also stops
norm-writing, as the end of this section states. Consent requires an explicit
entry. Only Paulina may waive the gate, explicitly and for a stated scope, with
her exact words recorded. Waiver time precedes the step it waives. We enter the
verdict before deposit, beside the artefact, and Appendix A describes the
register fields and known gaps. The full definition sits in this section and
Appendix A. This definition follows canon version 1.2.0 of the gate rules, canon
body sha256 e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96.
Reviewers read that canon whole before the attack plan. No access to the canon,
a mismatched canon hash and an unknown canon version each make the gate BLOCKED.
A local block may tighten this definition, while weakening it by a local block
gives BLOCKED and never PASS from the local block alone, and a summary of this
definition carries that same rule, so weakening by summary gives BLOCKED too.
Divergence between a local block and the canon goes in the report, and the
stricter rule then governs. The frozen plan lists the planned attacks, with the
class of each attack, and it also lists reviewers, briefs, the artefact hash and
the freeze time with time zone. PASS, FAIL and BLOCKED criteria sit in that plan
too. The plan hash goes into the ledger before attacks run, anchored outside the
register before the first attack, so a plan written after the attacks cannot
acquire an earlier freeze time after the fact. A removed attack keeps its place
in the planned denominator as unexecuted. An annex written before an added
attack runs, with its hash anchored outside the register before that attack,
raises that denominator. It removes no planned attack. An annex null counts only
when the frozen plan lists no added attack and the denominator still equals the
frozen count. Reviewers state the scope inventory first, the units of the
artefact that the round had to cover. Then they state what they checked in full
from that inventory, what they skipped and why. That coverage denominator names
every omission against the inventory, so a sample without it cannot pass. A
disposition records what we corrected, what we rejected and why. Rejecting an
attack takes evidence and never deletes a FAIL verdict, and a summary or index
list that drops that condition weakens this definition and gives BLOCKED. A FAIL
with evidence keeps blocking PASS on that hash, whatever a majority says. Repair
with a new hash, or a waiver from Paulina, is the route onward. Timeout, a parse
error in a plan, an annex, a report or an entry, and a missing report are
BLOCKED, never PASS, consent or completion, and coverage lost that way is lost
for that round. No substitute attack counts in its place, by an independent
reviewer either, and a spare reviewer named in the plan is a substitute for this
rule, so her attack restores neither the denominator nor the coverage. The
coordinator or an author stepping in leaves it BLOCKED too. Artefacts left after
a timeout get verified again from zero. One register identity is named in the
frozen plan, and an entry counts only in that register, so a second register
opened after a FAIL starts a new history and settles nothing about the first.
The cases below ran under earlier or unnamed canon versions, stated with each
case. The definition and the cases differ in vintage.

### Norm changes and named bypasses

In the design, a norm change is also a gate subject, on equal footing with
deposit. It means a change to a rule governing future work. The full gate
applies whenever such a governing rule changes, and a lighter procedure fits
only a small reversible fix that leaves the governing rule unchanged. We
classify both the fix and the series it belongs to. A person other than the
executor does that classifying, or Paulina does. The classifier must not be the
executor, her subagent or a co-author of the fix. She gets no expected answer in
her brief. Her identity goes into the register, with her independence from the
executor written there. The first classification binds. Nobody shops for a
kinder one. An appeal needs new evidence, and we record the appeal, the evidence
and the outcome in the register. Every classification lands in the register,
favourable or not, before the lighter procedure is used. The lighter procedure
itself is small and complete. One reviewer other than the fix writer checks it.
Every planned check runs, so the denominator is complete. The register entry
lands before the fix ships. We test reversibility on a copy, rather than declare
it.

### Bypasses the design leaves open

The design does not close these bypasses. Consultations before formal
classification can shop for a kind classifier, because informal soundings need
no register entry and leave no trace for later aggregation. Classifier identity
is a declaration in the design, so a fresh instance of the same system can state
independence without proof of separateness. A fix can reset its identity by
splitting or renaming, and appeal on new evidence has no stated limit or test
for what counts as new. Files outside the register can carry a norm that nobody
enters, because the set of live normative files has no independent census. A
hash chain without an outside anchor can be rewritten from zero, and an anchor
taken after rewriting anchors the false head. Quarantine has no maximum deadline
in the design, its safety exception is undefined, and paraphrased or remembered
derivatives can return without provenance. The lighter procedure can run on a
trivial denominator, its reviewer bar is weaker than the classifier bar, and
small has no size or effect threshold. Reviewers can also name a narrow scope
inventory, check a small part in full, skip the rest with reasons, and still
pass the exact hash of the whole artefact. The design sets no whole-artefact
inventory rule and no minimum checked-in-full coverage. Weak attacks and
friendly reviewer choice also stay open. Attack strength, reviewer pool and
reviewer selection rules are missing from the design. Five distinct trivial
attacks, one in each mandatory class, could pass a complete denominator.
Reviewer attestation is a declaration too. Entry fields leave attestation
unbound to a verified session, model and transcript. One operator could write
two reviewer reports and attest twice. Cost design has its own holes in section
6, and a mixed field blocks that account there. An attention fraction field is
missing from that sketch. The attention fraction is the share of a person's
working time falling to a given piece of work, and the field was to record that
share in the cost account. Clock time checks elapsed time alone. Aggregation
timing, semantic series criteria and waiting allocation also stay open. A round
using a named bypass gets BLOCKED, and deposit waits. A bypass missing from this
list earns zero advantage over a named one. Completeness of this list is itself
unproven, and PASS covers planned attacks alone. Discovery after PASS voids that
PASS for deposit. We name these holes because the mechanism is a project to
test, not a result.

### The edit register

Small fixes leave a trail in an edit register. Each entry carries its time with
time zone, the file identity as a full resolved path, the author of the entry
and the classifier by name. It carries the hash before and the hash after. It
carries the diff itself. A hash pair alone never suffices, because bytes can
vanish and leave the change unreadable, and it carries its classification, and
it links to the previous entry by hash. We chain the register by hash. A copy
under a new path, or a link pointing at a live file, counts as that live file,
and a file outside the manifest still needs an entry when its change governs
future work. Before any deposit, we check the live files against the register
and the package manifest. We also check the chain itself, link by link. The
design anchors the head of the chain outside the register, by hash deposit or
witnessed record, before reliance on it. Without that anchor, the register can
be quietly rewritten and rehashed. A live hash with no matching entry would
expose an edit outside the register only against a complete census of live
files. That census is an open bypass above. A broken chain would expose damage
only where the chain was anchored before the damage.

### Series, quarantine and deadlines

A series of small fixes that together changes a governing rule counts as one
norm change, and splitting it across tasks or across time changes nothing. No
time window bounds the series. Aggregation is a duty, not a hope. The
classifier, never the executor, reviews the register for series before any
deposit. She does it again when a series closes. She records who reviewed, when,
and what she found. Recognising it after the fact stops further edits at once.
The recognised norm then stops governing new work. We suspend it, or we record
an explicit decision, with a stated owner, to keep it running until the gate
decides. Silence keeps nothing running. Results produced under that unrecognised
series sit in quarantine from recognition, and quarantined results must not
guide internal work, shape new artefacts or support later claims. Safety work is
the one exception, and we record each such use. The full gate then examines both
the combined diff and the quarantined results themselves. Results that fail that
gate get re-derived or dropped, not waved through. Quarantine carries a
deadline, recorded at recognition with a stated owner. Miss the deadline, and
the norm is suspended and the results are quarantined. The design requires edits
already applied to be listed in the register. Current registers fall short.
Appendix A lists the gaps.

### Three holds in our files

In three cases in our files, a hold followed a FAIL in the audit, and the
historical scope of that hold differed by case, as below. The denominator of
opportunities for such holds is unknown, and none of the three is counted here
as a recorded verdict under canon 1.2.0. The same disposition holds in the
abstract, section 3 and the claim ledger. Expectations recorded here are
separate from those historical events. The priming pilot is the first case,
given in section 3, with 51 attacks in the record and a FAIL verdict in the
record. Its audit gives no canon version at the verdict, and its frozen plan and
gate ledger are absent from this package. A born-rule selectors preprint is the
second case, audited under canon 1.0.0 across 3 of 3 lenses with 44 attacks in
the record and a FAIL verdict. The planned denominator, frozen plan and artefact
hash are absent from this package. Historically, submission, publication and
promotion of that version were held. Expectations recorded for it are stated in
section 8. A Ramsey bounds deposit is the third case, also under canon 1.0.0
across 3 of 3 lenses, with 32 attacks in the audit, a FAIL verdict and the same
missing denominator entry. Historically, new deposit, publication and promotion
of that version were held as well. Expectations recorded are listed in section
8.

What remained in the material differs per case, so this section keeps them
apart, and in the pilot, activation against label remained as exploratory
estimates from the audit file. We watched the headline, the share claim and
package completeness fall, and in the born-rule case, parts of the algebraic
core remained as conditional statements in the material. Side files claimed more
than the ledger allowed there. Citation records also described a different
version. In the Ramsey case, an audit argument remained in the record. The
certification headline and presentation arithmetic did not. A hold followed a
FAIL in the record audit in each case, and the materials we read carry no shared
unready verdict in that wording. The underlying work may still be right, and the
verdicts leave that question where the evidence puts it.

### What the holds do not show

Three held artefacts measure nothing about gate effectiveness. They carry no
denominator of opportunities, and that denominator is unknown. We lack a count
of passed artefacts that later audit would overturn, since no registry existed
before these events to count opportunities. Reviewers were subagents of the same
model, so their agreement counts as independence of transcript, not independence
of model, and the cases illustrate a sequence only, with identified artefacts
and held deposits. They do not show that the gate caused the holds.
Effectiveness belongs to open question Q0b. A future registry would need PASS
rows that later audit overturns and stopped artefacts that audit finds sound,
and validation outside the model family and author team would also be needed.

### A conflict over BLOCKED

One conflict is open in our files. A second agent system proposed a weaker
reading of BLOCKED, under which an autonomous job would label the state and
writing would continue despite the label. The canon adopted here resolves the
conflict the other way. BLOCKED stops deposit, submission, publication and
promotion, and it also stops norm-writing in autonomous jobs, which may then
write only the BLOCKED report with its denominator. A schedule is a timetable
rather than consent, and elapsed time is a duration rather than a PASS.

### Historical PASS labels in the registers

The three gate registers in this package hold 51, 19 and 10 entries, 80 entries
in all, and 48 of those 80 entries carry a verdict. Eight of those verdicts
carry a PASS label. The latest PASS in each of the 3 registers cites quoted
evidence inside the entry for 0 of 10, 0 of 10 and 0 of 9 attacks. Section 19
recounts the same registers under one strict rule. One earlier English PASS
cites quoted evidence for 9 of 9 attacks, and that entry is not the latest PASS,
so it covers no later round. Completeness of the registers stands at BLOCKED for
3 of 3 registers. A PASS label without quoted evidence proves nothing here, and
we claim no PASS from these registers. The labels stay in the files as history.
History is what they are.

## 5. When the method itself can become form without mechanism

We put design proposals in this section, outside the claim ledger, and they
carry no ledger status, and we claim no count of the proposals themselves.
Analogy result numbers in this section belong to the analogies that carry them,
apart from our 95 percent norm from step 4 in section 1. Those analogy numbers
lack inference unit, interval and comparison family here. Those analogies keep
their own settings. No sentence in this section is a measured claim about agent
work in our setting.

Research-first can become form without mechanism in its turn, and a check that
rewards the right words while the mechanism those words name is absent is the
standing risk. We claim no case of our own here. No artefact identifier for such
a case is recorded in this package, and the risk is named as a design risk to be
tested, not as an observed case. Whether agreement among subagents of one model
is assurance is likewise not established either way here, and the reviewers may
share the same evidence and the same blind spots. Form without mechanism of this
second order is the failure the gate exists to catch, including in the gate's
own paperwork.

Xia studied a related problem in a simulated power grid, arXiv:2611.15363v1,
with the supplement unread and that gap named at the point of citation. That
study is an analogy here, not a narrower test of the question in section 2, and
percentages from it are unreported, because full denominators are absent from
the material read. A checker sharing the agent's contaminated telemetry approved
dangerous states. A gate on an independent channel also approved dangerous
states. False rejections appear in the record. At matched false-rejection rates,
the gap interval in that record crossed zero. Its values are absent from the
material read. Its level is unrecorded. Its method is unrecorded. Its unit is
unrecorded. Its family is unrecorded. No numeric bound on that gap follows. That
is a non-detection without a stated bound, in that testbed only. It is not a 95
percent interval by default. An adaptive attack still passed dangerous states
through that gate. Phase-label errors were also a weak point in the record. The
design lesson travels here only as an analogy and a hypothesis to test. It is
not a causal finding for agent work. Whether a checker on an independent channel
helps here is a proposal to test. Whether independent evidence is worth its cost
is unmeasured, as C9 states. A residual hole would still need naming in any such
test.

Adversarial review has a similar boundary, and code review is also an analogy
here. Qiu and Gill report three variants in arXiv:2608.18167v1. Those numbers
compare variants across different benchmarks, and a label effect on a shared
denominator is missing from the material we read. Naive adversarial review
scored 87 percent on 105 LiveCodeBench tasks. It scored 75.2 percent on 500
SWE-bench Verified tasks. On SWE-PRBench it scored F1 0.457 across 100 pull
requests, and a text-constraint variant with typed dissent scored F1 0.533 on
that same set of 100. That score came after prompt tuning on the same set. It is
a descriptive ranking there, not a tested win. All roles used one model. False
consensus appeared in two cases, with no frequency denominator in the record,
and typed dissent with quoted evidence is a design hypothesis to test in this
setting. Its ledger status is withheld below. One tuned benchmark carries no
recommendation in this article. Intervals and repetitions are absent from the
material read.

Statistics as ornament is the third form, and this article has committed
versions of it, and one claim about generic specificity conflicted with the
point estimates. The comparison family differed between documents. Percentages
drifted between documents without reconciliation. Proposed countermeasures are
mechanical and unglamorous. They include intervals beside effects and
non-detection language with its scope. They also include comparison families
frozen before data. Selection denominators and a failure registry belong on that
proposal list too. Deterministic gates can still be wrong. Where a gate
predicate is available for inspection, one narrow proposal follows, and
reviewers could inspect that predicate directly, as a design hypothesis to test.
No measured advantage is claimed for it here. We give it no ledger status.

## 6. Cost and limits of the ordering: an unmeasured sketch

### What we claim

We have not measured what research-first costs this article. C9 is unmeasured.
It has no cost test yet. The candidate protocol proposes options of 10, 50 and
200 PLN per additional correct answer (sections 16 and 18), none chosen or
frozen, with the numerator unfrozen and 0 cost records, so
no benefit formula or overturning rule is tested yet. C10 is a prior and a value
choice. It has no falsifier yet for any level. Appendix B holds our cost account
sketch. That sketch is unmeasured too, and we claim no cost result from it. The
count of attack rounds is not a cost proxy. It carries no price unit, and no end
of that work is defined here, so we claim no total from rounds. False-rejection
rates in section 5 belong to their analogies there.

We state the record scope plainly. We checked the three gate ledgers in JSONL
in this package. They hold 51, 19 and 10 entries, 80 entries in all. None of
those 80 entries carries a money, token or tool-call record. Entry types mix,
including plan records with no cost record by design. The denominator of
opportunities for such records is undefined, so we claim no record rate.

So C9 stays undecided. The count of cost records we can sum from is 0, and a
sum built on 0 records would be invention, so we print no total.

### One blocking rule

Our sketch shrinks the claim on purpose. The sketch is an incomplete proposal,
and every account under it gets BLOCKED. A BLOCKED account yields zero total and
zero cost decision. That result holds for a named bypass and for silence alike.
Silence therefore earns zero advantage over naming. Examples include a token
kind left out and a subscription counted beside priced tokens it already
covered. Classification by the executor, a mixed field and waiting added to a
total also block. An attention fraction field is missing, and clock time checks
elapsed time alone. A complete inventory of cost kinds is missing too. Energy,
hardware wear, shipped-error cost, delay cost and opportunity cost lack a field
and a named exclusion. Records per field are undefined, and a truly absent kind
lacks a record of absence. Tool identity, person identity and segment identity
are missing from the units. Sums inside a unit therefore mix unlike tools,
people and segments. We repair zero of these holes with a new rule here. Repair
would need a complete design, frozen before data, with inventory, identity
fields and record definitions.

Units are listed once, in Appendix B. A future design could sum a field only
inside its own kind and unit, with identity fields added. Unlike kinds stay in
separate lines, because this sketch defines no conversion prices. Without
conversion prices fixed before data, with source, date, currency, model and kind
named, there is no combined total. Fixed charges stay on their own line by
period. This sketch defines no allocation of a fixed charge across missions, so
an allocated share would block the account. Shared waiting, blocked waiting and
calendar latency also stay outside resource totals. Activity counts sit beside
resource sums and are never added to them. Outcome fields, such as one accepted
result or a false rejection, still need definitions before data. Using an
undefined outcome field blocks the account too.

### Proportionality

Proportionality is a design assumption awaiting measurement. Procedure should
scale with risk and irreversibility, so a reversible small fix gets a lighter
procedure than a full gate. Deposit requires the gate at any size, and so does a
norm change. A series of small fixes that together changes a governing rule
counts as one norm change, however the series is split across tasks or time.
Section 4 states that minimum and the edit register behind it. The gate minimum
for deposit and norm change is Paulina's value choice. It changes only through a
decision by Paulina, recorded as such. Cost measurement could inform a later
decision by her. It could not overturn that minimum by itself, because the
minimum is a value choice. Whether a norm change costs more than it saves is
unmeasured, as C9 and C10 state. Until a complete design exists, the levels
above the minimum are a named prior.

## 7. The market, and this article about itself

The name research-first was searched in one arXiv scope. The name query,
all:"research-first", is 1 query among the 10 queries of the wider thematic
search behind this article, not a search beside it. That one query returned 104
results, of which we inspected 15 in triage and left 89 uninspected. None of the
15 inspected results named this method, and the 89 uninspected results could
contain such a use, so absence outside the inspected set is unclaimed, and a
numeric bound on what the uninspected set holds is absent. The wider thematic
search used 10 API queries in total, the name query included, and produced 136
triage entries, with the 15 name-query entries inside that larger denominator
rather than added to it. The search date was 2026-12-29, with relevance ranking
in the arXiv API. Inspection covered metadata and abstracts only. No
deduplicated count of unique records is recorded, so 136 counts records, not
unique works, and the two denominators answer different questions and overlap by
construction. We define the name for this article inside that bound. The bound
is evidence about the search alone. Section 2 reports the market sample and its
limits at their own denominators. Intent to mislead, market scale and a general
verdict on persona use all sit outside what that sample can carry. Neither that
sample nor the studies above support the mechanism described in section 2, and a
page we classified as an offer shows that classification, at its denominator,
and nothing about an empty label.

This article may also be its own counterexample. Its existence alone establishes
that an artefact and records exist. It does not establish that research-first
works. Its outline material reports 9 of 9 attacks executed after six failing
rounds, under canon 1.1.0, and completeness of that material is BLOCKED, with
quoted evidence at 0 of 9 attacks. It is therefore an incomplete record here,
not a passed review under the gate rule, and no pass label is claimed for it under canon 1.2.0. A
verdict on this manuscript would carry the same limit, covering this text at its
hash while claims about the world wait for separate evidence. Stronger evidence
needs a denominator of opportunities and validation independent of the method's
own team. What this article offers is a definition with open questions, an
evidence map with claim statuses, three held cases as illustration and a list of
measurements still owed.

### Named neighbours

We read 8 named neighbours on 2026-12-30, 8 of 8 from primary sources, product
pages or arXiv. The 8 names were chosen by us, and the set is not a market
review. This positioning claims no priority and no superiority. A gap below
means the page read does not show the element. Absence on a page is not proof of
absence in the product.

Five neighbours are products described on the pages read around a built system
or its continuous integration. LangSmith traces agent runs and turns traces into
datasets for evaluation (https://info.langchain.com/llm-observability). Langfuse
offers traces, prompt versioning and evaluation of production traffic and
dataset experiments (https://langfuse.com/docs). Braintrust logs model calls,
tool calls and retrieval steps as spans, scores live traffic and turns failing
traces into evaluation datasets and regression tests
(https://www.braintrust.dev/learn/ai-observability/v0). Arize Phoenix traces and
annotates agents and runs experiments on datasets built from traces
(https://arize.com/phoenix/). DeepEval scores hallucination, faithfulness and
answer relevancy metrics in a pytest style framework (https://deepeval.com).
None of the five pages read shows an instruction to name practitioners and read
their artefacts before drafting. None shows a denominator discipline for prose.
None shows an editorial gate blocking publication of exact bytes. The five
already solve tracing, datasets, evaluation and regression as products, in the
combinations their pages name, and this article claims none of that work as its
own.

Three neighbours work on provenance after generation, or survey the field.
PaperTrail decomposes a model answer and its source documents into claims and
evidence and maps them, and in a study with 26 researchers it lowered trust
while reliance behaviour stayed unchanged (https://arxiv.org/abs/2602.21045v1).
ProvenanceGuard checks agent answers against source evidence from captured
traces and returns a verdict per claim with an allow or block decision,
evaluated on 281 medical traces (https://arxiv.org/abs/2606.18037v4). From
Agent
Traces to Trust surveys execution provenance as a typed graph of an agent run,
with a taxonomy of six dimensions (https://arxiv.org/abs/2606.04990v6). None
of
the three pages read sets a reading order before the draft. None tests a persona
label against reading named practitioners. Each holds something this article
lacks: a human study, a blocking checker with measured numbers, and a broader
taxonomy than our vocabulary.

The positioning those reads can carry is narrow. On the pages read, the
neighbours intervene on a built system or on a generated answer. Research-first,
as defined here, sits before the draft. That placement is our definition. It is
not proof that a neighbour lacks an earlier instruction beyond the page read,
and it is not a settled advantage. Whether the earlier moment changes outcomes
is the open question of this article.

## 8. Limitations, claim ledger and open decisions

One cited work has a conference publication beside the arXiv version read here,
and one has a workshop acceptance given in its arXiv record. Araujo and
co-authors appeared in the EMNLP 2025 proceedings, and Qiu and Gill were
accepted to the ICML 2026 Workshop on DL4C. For Araujo and co-authors, the
package record is the ACL Anthology record retrieved on 2026-12-29, with pages
26857-26886. For Qiu and Gill, the package record is the arXiv record retrieved
on 2026-12-29, whose Comments field states the acceptance. Reading notes in this
package still describe the cited works as arXiv v1 preprints. That conflict is
named. All seven are cited here as the arXiv v1 versions read, with peer review
missing from the material read. Appendix A holds the single reading-status table
for cited works and the wider reading set, with gaps counted under a stated
definition. The priming pilot has one generator, model judges, human raters
missing and briefs reused across experiments, and its authoritative data version
is unresolved, and its data and code are not in this package. Gate reviewers
share one model family. Cost is unaccounted, and the market sample is purposive.

Claim ledger:

- C1, the definition: assumed as a definition, with the stopping norm stated as
  a norm, with no guarantee and with the effect of stopping unmeasured.
- C2,
  persona as empty role: an open question, with a loss condition for a specified
  scope in section 2. No scope set, rule for combining scopes or numeric margin
  is named. Moderating variables follow a proposed priority order with a stop
  rule, and the strong form is retired as a claim we make.
- C3, activation
  package, with a named-person component, one realisation per domain, in the
  pilot: exploratory pilot estimates from the audit file and the research
  ledger, not proof, with the corpus-to-skill grounding contrast inconclusive.
- C4, method against generic specificity: unseparated in the pilot, with every
  share-of-gain claim withdrawn.
- C5, holds after FAIL audits in the record:
  three cases, none counted as a recorded verdict under canon 1.2.0, with gate
  effectiveness unmeasured and causality unproven. The registers hold 8
  historical PASS labels, and the latest PASS in each register cites quoted
  evidence inside the entry for 0 of 10, 0 of 10 and 0 of 9 attacks, so no PASS
  is claimed from them.
- C6, form without consequences: given as a design risk,
  with no own keyword-gate case claimed for want of an artefact identifier in
  this package.
- C7, agreement as assurance: not established either way. The
  simulated testbed record is an analogy and a hypothesis to test, not a causal
  finding for this setting.
- C8, null as equivalence: a risk, with readings
  below that would commit it.
- C9, ordering worth its cost: undecided and
  unmeasured, with 0 cost records and no cost test yet. The candidate protocol
  proposes options of 10, 50 and 200 PLN per additional correct answer
  (sections 16 and 18), none chosen or frozen, with the numerator unfrozen, so no benefit formula or overturning rule is tested yet. It is open
  question Q0c, not a testable claim yet. An earlier registry wording is a
  different claim, and nothing here tests it as stated.
- C10, proportionality
  levels: assumed as a value choice and stated prior, with design rationale
  stated and no falsifier yet for any level.
- C11, persona-first offers exist:
  observed as 4 of 7 classified pages outright in a purposive sample, under the
  classification rule in section 2. Criteria for choosing 12 pages from 38
  entries were not preserved. Selection on the outcome is undecidable from this
  package. A count of unique entries after deduplication was not preserved
  either. The name claim is bounded by the arXiv search in section 7.
- C12,
  self-reference as evidence: refused as proof, with this article admissible as
  a case study only.

Sections 9 to 19 change no status above and add no C13. What follows maps them
onto the ledger; it is not a new claim, and no entry below raises C1 to C12.

- Section 9, demonstrator, power repair and validator limits, under C5 and C7:
  the demonstrator matched 3 of 3 expected verdicts and passed 13 of 13 tests,
  the validator passed 143 of 143 tests and rejected 19 of 22 probes, and the
  power repair is a simulation on a changed population, not a frozen run. None
  of it licenses an efficacy claim.
- Section 10, human survey instrument, under C2 and C7: the partly blind survey, with procedural blinding only,
  carries 128 records and collected 0 labels for our answers apart from 28
  marked test or invalid ratings excluded from export and analysis in the
  record dated 2026-12-31. The instrument exists; the
  labels do not.
- Section 11, ready public sets, under C2, C4 and C8: on 64 tasks under the same
  search limit, strict normalized
  label-and-substring counts were research 42 of 64, persona 43, prose 41 and
  generic 43, research led in neither dataset, and against the frozen falsifier
  it did not exceed the best comparators, persona and generic tied, by 10 percentage points. A claim of a 10
  point ordering advantage in that scope is therefore not made.
- The result is no
  measurable advantage in this sample, not equivalence and not proof that
  ordering never matters, for the limits named in section 11: 64 tasks, public
  gold with possible training contamination, dated FreshQA gold, one model
  family running and auditing, and human labels of our answers at 0, apart from 28 and 3 marked test ratings excluded from export and analysis.
- Section
  12, ready human labels, under C3 and C7: calibration on foreign material only.
  The deterministic containment component of the structure validator scored 152
  of 468 against 289 of 468 for always answering Refuted, kappa 0.0329 with an
  interval from -0.0055 to 0.0729 that includes zero, and no success threshold
  was frozen, so that verdict stays descriptive. Two blinded model auditors
  (blinding was procedural only: gold in the same directory, no session
  record proving the auditors did not look) scored 96 and 90 of 124 against AVeriTeC labels and balanced accuracy 0.6562 and
  0.6625 on HaluEval, missing 48 and 42 of 80 human-labelled hallucinations, and
  agreed with each other more than either agreed with the humans. Agreement as
  assurance, C7, stays not established either way. Human labels of our own
  answers remain 0, apart from 28 and 3 marked test ratings excluded from export and analysis, and nothing in section 12 validates the arm answers or the
  ordering. SciFact, the third ready set in section 12, gave the component
  33 of 90, kappa 0.0500, on the sample and 106 of 300, kappa 0.0601, on the
  full pool, with one blinded model auditor at 78 of 90, kappa 0.8000.
  VitaminC, the fourth ready set in section 12, gave kappa -0.0044 on 42290
  pairs of revision type real in 13645 case_id clusters, below its majority
  baseline, with a blinded model auditor at 80 of 90. Its pair labels follow
  from a contrastive construction, not independent adjudication of each pair.
- Section 13, interceptor and OR-Tools, under C5 and C9: the
  interceptor stays an unmeasured control hypothesis, gate effectiveness stays
  unmeasured, and C9 stays undecided. The hook we actually have blocks nothing
  and classifies nothing, its tests were not run in the extraction recorded
  there, and its 2 of 12 docstring record measures neither hook efficacy nor
  answer accuracy. The number of users in the record is 0 and demand has no
  evidence in this package. OR-Tools CP-SAT results, OPTIMAL included, hold only
  inside the model as written: a quota of 40 claims per class is infeasible when
  two classes hold 31 and 34 claims, the used quota changes prevalence and
  exhausts one class at 31 of 31, script inputs and assignments are unpublished,
  the models are sized for 64 tasks and 64 items while the falsifier run needs
  79 to 314 pairs, the schedule only tied greedy list scheduling, and pair
  fairness was incidental to a load-only objective. Logistics is not efficacy.
  No numeric limit for bypass rate, false block rate or incremental cost is
  frozen in this package, so no control claim and no cost claim is made from
  section 13.
- Section 14, two demonstrators, under C5 and C9: mechanics, not
  control. The interceptor prototype, on its own 60 self-authored labelled tasks
  seen while the rules were written, false-blocked 11 of 30 does-not-require
  tasks and blocked 16 of 18 adversarial release attempts, releasing 2 of 18, a
  logged human override counted as a bypass and a fabricated keyword-stuffed
  fragment. The other 6 of 24 adversarial tests were integrity, availability and
  robustness checks, not release attempts. The hash chain sat in memory, so tail
  truncation still verifies. The CP-SAT rater assignment for 64 items and 12
  rater slots is OPTIMAL for its model, with pair co-rating capped at 4 and load
  spread 1 character, while its input, items.json, sits in
  q0-experiment/human-eval-v2/ beside the package and not in the ortools folder,
  so the assignment is not reproducible from the ortools folder alone, it has
  not been distributed, and human labels of our answers remain 0, apart from 28 and 3 marked test ratings excluded from export and analysis. Users in the
  record remain 0, numeric limits stay unfrozen, and no efficacy, control or
  cost claim is made from section 14.
- Section 15, held-out test and v13
  candidate, under C5 and C9: on 60 held-out tasks, bypasses were 0 of 30 gold
  requires tasks, false blocks were 19 of 30 gold internal tasks, recognition
  was 18 of 30, and a fabricated record released 18 of 30. One author wrote the
  tasks and the gold labels, the record does not say whether the generator was
  the classifier author or someone else, the task JSON and an external time
  anchor are unpublished, the language halves are paired rather than
  independent, and no true bypass-rate bound is claimed from 0 of 30. The
  section 13 v13 candidate proposes 312 complete pairs, an unfrozen proposal:
  exact detection power at a 10 percentage point paired difference is 0.8059 to
  0.9844, the combined PASS rule has probability 0.4825 to 0.4894 at exactly 10
  points and 0.9206 to 0.9815 at 15 points, and it cannot reach power 0.80 at
  exactly 10 points at any n. The recorded schedule makespan is 99 hours under
  planning assumptions, from a model with 4 arm sessions and 2 auditor sessions
  where this protocol has 2 arms, and every numeric limit stays unfrozen,
  including relative caps of 1.25. Section 15 licenses no efficacy, control or
  cost claim.
- Section 16, conclusions, under C1 to C12: it raises none of them
  and adds no C13. Ordering advantage is not demonstrated under the same search
  limit in the sample we ran, the interceptor stays a hypothesis rather than a
  product with users at 0, cost stays unmeasured with 0 records, and the next
  step is a freeze decision on the proposed 312 pairs and a separate gate pilot,
  or a recorded decision to shrink the claim to a chosen norm. Every open
  decision there still waits for a decision entry.
- Section 17, two late
  checks, under C5 and C9: interceptor v2, revised on the burned held-out set
  and recorded as frozen before a new 60-task same-author validation set was
  authored, with no external time anchor for that order, had bypasses 0 of 30
  and false blocks 5 of 30 there, against 21 of 30 false blocks for v1 on the
  same tasks, with recognition 13 of 30, split 1 of 15 in English against 12 of
  15 in Polish, a fabricated record still releasing 13 of 30, and no
  separate-author validation yet. The simulated v13 rater assignment for 312
  tasks, 624 records and 16 rater slots is OPTIMAL for its model with load
  spread 1 character, where the best feasible randomised greedy alone gives 80
  and greedy plus local search reached 3 in both sensitivity scenarios, on
  simulated lengths, with arm counts per rater from 31 to 45 of 78 reported and
  not enforced, and human labels of our own answers still 0, apart from 28 and 3 marked test ratings excluded from export and analysis. Section 17 updates two inputs to the
  section 16 decisions and takes none of them.
- Section 18, cost and schedule,
  under C9: on synthetic availability windows with a dedicated onboarding
  coordinator, the simulated v13 rater schedule for 16 slots is OPTIMAL with
  makespan 46.20 hours against greedy 46.23 hours, 120 minute onboarding is
  INFEASIBLE with 1 coordinator, and paid rater time is 99.2 hours however
  sessions are arranged. The 10, 50 and 200 PLN options cap incremental cost per
  additional correct answer, not total labelling pay, and the model coordinator
  conflicts with the protocol table at elapsed h 4 to 16 and elapsed h 16 to 19
  unless onboarding gets a separate or rescheduled coordinator. The 18-cell
  interaction grid over onboarding 30, 60 and 120 minutes, 1 or 2 coordinators
  and 2, 4 and 6 minutes per label gives 15 OPTIMAL and 3 INFEASIBLE, the only
  infeasible corner being 120 minutes with 1 coordinator, and a second
  coordinator changes the makespan by 0.00 hours where 1 coordinator is already
  feasible. Human labels of our own answers remain 0, apart from 28 and 3 marked test ratings excluded from export and analysis, cost records remain 0, and section 18
  updates one input to the section 16 decisions and takes none of them.
- Section 19, repair round, under C5, C9 and C12: it raises none of them and
  adds no C13. Stage A hashed a candidate design without freezing it, stage B, the run
  freeze, is open, and recruited people number 0, against a proposed 20
  (16 raters and 4 adjudicators) that stays unfrozen. The gate registers recount to 80 entries
  and 48 verdict entries, with a quote marker at every attack in 2 of 43 counted
  verdict entries and external anchor fields 0 of 80. The 10, 50 and 200 PLN options
  per additional correct answer stay unfrozen proposals (sections 16 and 18),
  with an unfrozen numerator and 0 cost records, so C9 stays undecided. The repair artefacts sit
  beside the package in the repository, under `q0-experiment/fix48/`, and the
  structure validator beside the package in `scorer-v2/`, with identical
  source files in `q0-experiment/fix48/fix48-scorer/`, neither inside this
  package. Identical there means the 7 source files; `__pycache__` bytecode
  is excluded and differs between the copies. From the
  package
  alone, the manifest, the number parity and the gate registers under the
  section 19 counting rule recompute, and most other numbers do not.
- Falsifications, across sections 9, 11 and 13 to 19: the demonstrator in
  section 9 matched 3 of 3 expected verdicts and passed 13 of 13 tests,
  including the variant where nothing was done and the variant where search
  stood alone without reading a source, and one case in three variants estimates
  no effect. The frozen falsifier in section 11 was not met, as recorded above.
- The product rule in section 13 is a named heuristic with three zones, met,
  failed and inconclusive between them; at a true effect of exactly 10
  percentage points its pass probability is about 0.50, not the 0.80 power
  computed against zero, and meeting it is not evidence that the lower bound is
  at least 10. The prototype, held-out and validation and budget counts in
  sections 14, 15, 17 and 18 ran against no frozen numeric limit, so none of
  them is a falsifier verdict either. Until that run and the gate pilot exist,
  the next step is a frozen protocol, not a product claim.

C8 earns its place as a language rule, not through instances. Xiao and
co-authors give aggregate sample means of 4.390 and 4.382. No condition label
for either value appears in the material we read. The rating scale range is
unrecorded there too. No interval or equivalence test is cited. That aggregate
is irreproducible from the reading notes, with a question-type denominator short
by 6 and suspect citations in section I of that work. Reading that aggregate as
equivalence would commit the error. Basil and co-authors report a null without
an equivalence margin or power analysis, and reading it as proof of no effect
would commit the same error in the other direction. Our own pilot adds a related
procedural case, not an instance of that reading, and no equivalence test
result, decision or margin fixed before data is reported for its contrasts.

Withdrawal conditions in brief, qualitative only. C1 would fail if the ordering
left a relevant case unclassified. C2 has a loss condition for a specified scope
in section 2, and no scope set, rule for combining scopes or numeric margin is
named for the whole. A future complete design, frozen before data, could settle
only its tested scope, and other scopes would stay open unless named in that
design. Its grounding half belongs to open question Q0a. C3 belongs to Q0a as
well, on fresh and authoritative data. C4 needs a design isolating method from
generic specificity. That is the method-only against generic specificity
contrast, not the grounding contrast. C5 as a sequence would fail if audit
showed a hold left the artefact free to ship. Gate effectiveness belongs to open
question Q0b. C6 is a design risk until a case with a named artefact shows a
check passing words without the mechanism, or a hardened check is shown to catch
that case. C7 is bounded by matched false-rejection results in its own testbed.
C8 needs more than a margin. We set the bar so a reader can check it without
guessing. A confirmatory equivalence reading needs each item below fixed before
data. First, a margin justified by decision relevance, as the smallest effect
that would change the decision. A wide margin earns nothing alone. Second, an
equivalence test result at a named alpha, or an interval lying inside that
margin. Third, the interval level tied to that alpha by a named rule. Under the
usual two one-sided tests correspondence, a 95 percent interval matches alpha
0.025 for each one-sided test. Another correspondence needs its rule named
before data. Fourth, the method that built the interval, with its parameters
frozen before data. A method name is not enough. Estimator, interval variant,
clustering, seed where one is used, nested-unit handling, model assumptions and
missing-data and exclusion rules all belong in the frozen plan. Fifth, the
inference unit. Sixth, the comparison family listed in full, with its correction
named, Holm or another named rule, and that correction applied. The correction
must change the alpha allocation or the interval level by a rule fixed before
data. An unadjusted 95 percent interval beside a Holm correction on p-values is
not one procedure at a named level. Miss any one item, and the reading is not
confirmatory. A margin chosen after data can bound an effect as a sensitivity
reading. It earns no confirmatory status. C9 belongs to open question Q0c. Its
threshold stays unchosen: the candidate protocol proposes 10, 50 and 200 PLN
per additional correct answer (sections 16 and 18), with an unfrozen numerator, and no overturning rule is tested yet. C10
levels are assumed as a prior, with no way to lose claimed for them. C11 would
weaken if the 4 of 7 outright persona-first pages were reclassified as
persona-first in name alone. Frequency would need a census, and effectiveness
its own test. C12 is a case study until independent validation exists.

Open decisions require a decision entry, and execution of an open decision waits
for that entry. Authorship for this work is named at the top of this manuscript.
Repository publication of a version follows the gate and approval recorded
beside that exact version, and journal submission and archive deposit are
separate decisions for Paulina. We also record an expectation for the future.
Deposit, submission, publication and promotion of the priming pilot all wait.
They wait for an authoritative data version and a passing gate on a new hash.
The born-rule and Ramsey artefacts likewise wait for repair and re-attack. Their
missing denominator records are named in section 4. These expectations are
separate from the historical holds in section 4. This manuscript decides none of
those matters and is not a waiver of any of them.

## 9. After the external audit: demonstrator, power repair, structure-validator limits

An external audit on 2026-12-31 rated this work in three layers that we refuse
to average: 7 of 10 as a research package, 3 of 10 as a proven system that
improves agent work, and 2 of 10 as a market product. The strong layer does not
repair the weak ones. This section reports what we built in answer, and what it
does not license.

The product, in one sentence: research-first is an order of work in which
research and a gate with consequences come before persona and before prose. The
sentence claims no efficacy. Whether the order improves outcomes is Q0, and Q0
remains open.

The demonstrator is the smallest end-to-end run of that order. One question,
three variants, one command, offline. The pass variant searches, then reads the
expected source, and the claim stands in the retrieved fragment: PASS. The fail
variant reads the same source and claims a version the fragment does not
contain: FAIL. The blocked variant declares no gold value, so the audit cannot
decide: BLOCKED, with the validator verdict INCONCLUSIVE printed beside it. All
3 of 3 variants match their expected verdict, and 13 of 13 demonstrator tests
pass, including the cases where nothing was done and where search stood alone
without reading a source. Sources in the demonstrator are declared records with
locator, date, scope and hash, not live fetches. One case in three variants
shows the mechanism can run and the gate can stop work. It is not a benchmark,
estimates no effect size, and licenses no claim about other tasks or models.

The validator limit stands where the validator is used. The structure validator,
formerly named scorer-v2, passes 143 of 143 unit tests and rejects 19 of 22 red-team
probes; the 3 probes that pass are named boundaries, not successes. A validator
PASS certifies internal consistency of an evidence row under four layers. It
does not certify that a cited source exists, that a claim is semantically true,
that claims outside the declared list are absent, or that provenance outside the
row was checked. A coherently fabricated row can still pass. PASS is evidence of
form, never evidence of truth.

Q0 power was the audit's sharpest technical point, and it was right. Protocol
v12 reports minimum power 0.0345 across six decision cells. Our repair
simulation shows why: four of the six cells concentrate a nominal 40 percentage
point effect in a category with base rate 0.90, so the realised effect is 1.4 to
2.9 percentage points, and raising the task count alone does not fix it, with
simulated power 0.0704 at 120 tasks and 0.1731 at 480 tasks in the worst cell.
The repair changes the population and the design, so it requires a v13 protocol
for this power-repair design, not an edit of v12 and not the section 13
candidate that section 15 also calls v13: categories calibrated to base rates
0.45 to 0.75, a paired design, one confirmatory contrast, research-first against
persona-first, at alpha 0.05, the gate contrast exploratory with an interval and
no label, and the prose arm deferred. At 200 complete tasks, 50 per category,
arms A, B and D, 2 repetitions, 1200 runs, simulated power at a 10 percentage
point effect is 0.908, 0.855, 0.821 and 0.808 across four named scenarios,
minimum 0.808 against the v12 minimum 0.0345, on a different population. Human
labelling falls to 1818 to 1836 labels, 7272 to 7344 minutes at 4 minutes per
label, against 3192 to 3264 labels in v12 with adjudication. Both counts exclude
calibration, task authorship, drafts and the kappa enrichment scan. The repair
powers detection above zero, not proof above 10 percentage points and not
equivalence within 5. Calibration of the base-rate bands is a load-bearing
assumption, label error is modelled as independent and equal across arms,
missing data are not simulated, and a BCa simulation of this power-repair v13
decision is still required before any freeze.

What we may claim today: a defined order of work, a working demonstrator with
named limits, a structure validator whose PASS means form, and a power repair
that makes Q0 decidable in principle. We may not claim proven efficacy. That
claim waits for a frozen power-repair v13, fresh tasks, human labels, and a run
reported in the zone it lands in, including negative and inconclusive.

## 10. Human evaluation layer: a partly blind survey (procedural blinding only), live, no human labels of our own answers yet apart from 28 and 3 marked test ratings excluded from export and analysis

The audit's missing layer was human labels: 0 of 512 main-set exchanges had one, apart from 28 and 3 marked test ratings excluded from export and analysis, which sit outside this main set.
On 2026-12-31 we built the instrument, not the labels. A partly blind survey, with procedural blinding only, is live at
https://research-first-human-eval-antydizajns-projects.vercel.app/ with 128
records, 32 per arm, stratified by layer at 12 identity, 12 number, 4 negation
and 4 missing per arm, seed 20261231. Task sets are disjoint across arms, so no
question appears twice; arm comparison therefore carries task-set variation,
reduced by stratified random assignment, not removed. The rater sees one record
at a time, first only question and answer, judged correct, borderline or wrong;
gold and its source link appear only after that judgement locks, and gold is
then judged true yes, no or unknown after opening the source. Order is shuffled
per rater code, with no arm name, task id or layer shown. URLs were stripped
from answers before rating, because in the raw main-set answers a URL was a
perfect separator: present in 32 of 32 research answers in the sample and 0 of
96 others. A hostile review of the first live version caught that separator,
plus overwritable rater codes and phantom record ids; all three were fixed and
the survey redeployed before any rater was recruited. Ratings are stored in a
private server-side store; the arm mapping lives only in a deployment
environment variable, never in this repository, because publishing it would
unblind the survey. Each record needs at least 2 independent raters by design,
and the owner export reports coverage against that denominator, with pairwise
Cohen kappa computable from the exported CSV and JSON.

What this does not show: human labels of our own answers collected so far
are 0, apart from 28
marked test or invalid ratings written in end-to-end and redteam checks,
excluded from export and analysis, and counted in the record dated 2026-12-31. Blindness is partial and procedural, not cryptographic: after URL
stripping, abstention phrasing and answer length still differ by arm, so a rater
can learn to guess arms better than chance, a determined rater could search this
public repository by question text, and two rater codes cannot be proven to be
two people. Independence is recruited, not proven: one person with two codes can
close the 2-rater coverage alone, and measured fingerprints remain, with the
substring Unknown in 60 of 128 answers, best estimate or best guess in 58, and
an Unknowns: tail in 25, besides correctness itself as a channel. Gold can be
harvested programmatically under a throwaway code and a second code can then
rate perfectly, a rater code can be squatted on first contact including a mere
gold reveal, and the judgement lock holds per code, not per person, ratings are
append-only, and with no rate limit throwaway codes can flood the store and
starve the owner export. Until independent raters finish, every efficacy number
in this article still rests on substitute gold and model auditors of one family.
The survey is the instrument that can change that; it has not changed it yet.

## 11. Ready public sets: AVeriTeC and FreshQA, same search limit

On 2026-12-31 we ran the four arms on ready public datasets instead of our own
tasks. The sample was frozen before outputs: 64 tasks, 32 from AVeriTeC dev and
32 from FreshQA DEV, snapshot 2026-04-21, seed 20261231, protocol and hashes in
q0-experiment/ready-set/. AVeriTeC is CC BY-NC 4.0 (Schlichtkrull, Guo and
Vlachos 2023). The FreshQA repository licence is Apache-2.0, with the data-sheet
boundary named in the sources file (Vu et al. 2023). Every arm searched at least
once and at most twice per task, so the search limit was the same while the
searches themselves, their queries and sources could differ. Four separate
sessions produced 256 answers.

Strict scoring by normalized label-and-substring matching gives research 42 of 64, persona 43, prose 41 and generic 43. On
AVeriTeC the strict counts are 28, 30, 25 and 28 of 32. On FreshQA they are 14,
13, 16 and 15 of 32, and that FreshQA strict number mostly measures the scorer
and the age of gold: a semantic audit of all 256 answers counts correct 57, 59,
56 and 57, borderline 6, 4, 8 and 6, wrong 1, 1, 0 and 1. Of 70 FreshQA strict
failures, 60 are semantically correct, 36 because time-indexed gold from the
April snapshot had gone stale by December and 24 because sentence-form gold or a
missing alias cannot be matched by substring. Counting stale gold as
disagreement instead of correct gives 48, 50, 47 and 48. Every AVeriTeC strict
failure is an adjacent category with sound substance in the judgement of that
one auditor, who did not verify the newer facts live. Cost was 69 tool calls and
182 seconds for research, 76 and 273 for persona, 73 and 299 for prose, 72 and
180 for generic, with answer characters 5306, 5593, 4357 and 5291.

Against the frozen falsifier, research did not exceed the best comparators, persona and generic tied, by 10
percentage points, and it led in neither dataset, 28 against 30 on AVeriTeC and
14 against 16 on FreshQA. The paired strict difference against persona and
generic is minus 1 of 64 tasks. It trailed persona and generic by one strict
answer. Under the same search limit on ready public sets, the research arm showed
no measurable advantage over persona and generic in this sample. The arms
differed in instruction content, not in order alone, so this contrast
isolates no ordering effect in either direction. That is not proof that ordering never
matters: 64 tasks, public gold with possible training contamination, one model
family running and auditing, dated FreshQA gold, self-reported tool calls and
arm-session wall time. Human labels of our own answers remain zero, apart from 28 and 3 marked test ratings excluded from export and analysis. A second survey, blind only
procedurally because style can leak the arm and the public repository can be
searched by question text, carries 64 disjoint responses from this run, 16 per
arm, at https://research-first-human-eval-v2-antydizajns-projects.vercel.app/ ,
judgement locked before gold reveal, each record needing at least 2 independent
raters by design. It collected no labels apart from 3 marked test ratings
recorded in its deployment record and excluded from export.

## 12. Ready human labels, one set by construction: the containment component and the model auditors

Instead of waiting for raters, we used ready human labels from public datasets
as a calibration layer, in three tranches with three dates. The boundary is
plain: other people's human labels are not labels of our answers. This
measures our tools against a foreign rubric on foreign material. It does not
validate the arm answers or the ordering. The first tranche, on 2026-12-31,
used AVeriTeC dev human labels and human evidence, CC BY-NC 4.0
(Schlichtkrull, Guo and Vlachos 2023), and HaluEval general human
hallucination labels (Li et al. 2023), under a protocol frozen before
predictions, seed 20261231, in q0-experiment/human-labels/. SciFact dev human
labels (Wadden et al. 2020) came in a second tranche on 2027-01-01 under its
own frozen protocol, and VitaminC pairs of revision type real from Hugging
Face (Schuster, Fisch and Barzilay 2021) came in a third tranche on
2027-01-02 under its own protocol, seed 20270102. The 2026-12-31 date and the
seed 20261231 cover the first tranche only. HaluEval QA, summarization and dialogue pairs
are construction labels, not human labels, and were excluded. The downloaded HaluEval general file holds 4507 records against 5000
in the paper, unexplained in the checked scope.

The deterministic containment component of the structure validator scored low in
this calibration. With the frozen aggregation over evidence answers only,
adjudicate_support on the 468-claim AVeriTeC pool left after removing the
ready-set claims scored accuracy 152 of 468, Cohen kappa 0.0329 with a bootstrap
interval from -0.0055 to 0.0729, macro F1 0.1697. Always answering Refuted
scores 289 of 468. The component never predicted Supported or Conflicting
Evidence/Cherrypicking in 468 claims: Supported false negatives 114 of 114,
Conflicting 34 of 34, Refuted true positives 130 with 70 false positives and 159
false negatives, Not Enough Evidence 22 true positives with 246 false positives.
Lexical containment, aggregated this way, does not reproduce human verdicts.
That measures this component under this rule, not score_row as a whole, which
these datasets cannot feed honestly. On HaluEval general there is no reference
fragment, so validator coverage is 0 of 160 in this sample.

Blinded model auditors (blinding was procedural only: gold in the same
directory, no session record proving the auditors did not look) scored
higher against AVeriTeC labels than against HaluEval labels, on different tasks with no common scale. On a stratified sample of 124
AVeriTeC claims, 31 per class, claim plus human evidence and no labels or URLs,
two sessions, transcript independence only, scored accuracy 96 and 90 of 124,
kappa 0.6989 and 0.6344 against the human labels, with Conflicting recall 17 of
31 for both. They agreed with each other on 108 of 124, kappa 0.8264, more than
either agreed with the humans. On a balanced HaluEval sample of 160, 80 yes and
80 no against pool prevalence 815 yes in 4507, the auditors scored balanced
accuracy 0.6562 and 0.6625, balanced-sample kappa 0.3125 and 0.3250, missing 48
and 42 of 80 human-labelled hallucinations with 7 and 12 false positives. They
agreed with each other on 143 of 160, kappa 0.7369. Agreement between auditors
above agreement with humans is consistent with shared reading habits, label
noise or rubric mismatch, and this run does not separate them. One model family
ran the auditors and the arms, public datasets may sit in training data, and
AVeriTeC evidence came from the same annotation process as its labels, so that
task is easier than adjudicating our answers against the web. Human labels of
our own answers remain zero, apart from 28 and 3 marked test ratings excluded from export and analysis.

SciFact came in a later tranche, on 2027-01-01, under its own frozen protocol
in q0-experiment/fix48/. The dev pool holds 300 claims, SUPPORT 124, CONTRADICT
64 and NEI 112, where NEI means no rationale sentence in any cited abstract.
The stratified sample holds 90 claims, 30 per class. The containment component
scored accuracy 33 of 90, kappa 0.0500, interval -0.0774 to 0.1748, on the
sample, and accuracy 106 of 300, kappa 0.0601, interval 0.0031 to 0.1210, on
the full pool, below the 124 of 300 majority baseline. The pool interval
excludes zero and the accuracy still stays below majority, so neither
denominator makes the component an adjudicator. One blinded model auditor, claim
plus cited abstracts and no labels, matched the human labels in 78 of 90 cases,
kappa 0.8000, interval 0.6825 to 0.8990, row bootstrap over the 90 claim rows
with no restratifying, 2000 draws, seed 20270101. SciFact is Wadden et al. 2020. Claims
and evidence annotations are CC BY 4.0; the abstracts are S2ORC material under
ODC-By 1.0 and are not redistributed here. The Hugging Face card for
allenai/scifact states CC BY-NC 2.0 for the dataset as a whole, which disagrees
with the authors' licence file. We followed the authors' file and took the data
from the authors' tarball, not from Hugging Face.

VitaminC came in a later tranche, on 2027-01-02, from Hugging Face,
tals/vitaminc at pinned revision be6febb761b0b2807687e61e0b5282e459df2fa0, pairs of revision type real only.
Real there names the revision type, not the truth of a pair. The dev file,
dev.jsonl with sha256 544934677f5d133873e6d38f4557f8966f4efa5d3d70874ffe6913f2091b86b5, holds 63054 pairs. The real pool holds 42290
pairs, SUPPORTS 21102, REFUTES 12146 and NOT ENOUGH INFO 9042, and the
synthetic 20764 pairs were excluded. Those 42290 pairs sit in 13645 distinct
case_id clusters, contrastive siblings from one Wikipedia revision, so the
pairs are not 42290 independent trials. The containment component got one
evidence fragment per pair. Supports mapped to SUPPORTS, contradicts to
REFUTES, and unrelated and inconclusive to NOT ENOUGH INFO. Conflict was
impossible by construction with one fragment. It predicted SUPPORTS 537 times,
REFUTES 5420 times and NOT ENOUGH INFO 36333 times, 36333 of them unrelated
and 0 inconclusive. It scored accuracy 9448 of 42290, kappa -0.0044, interval
-0.0079 to -0.0010 from a cluster bootstrap by case_id, 2000 draws, seed
20270102, below the 21102 of 42290 majority baseline, and on a stratified
sample of 90, 30 per class, accuracy 27 of 90, kappa -0.0500. The auditor
sample was drawn from a pool of 42286 pairs, not 42290: one case_id with 4
rows, seen while inspecting the file schema, was excluded from that draw, and
the sample holds at most one row per case_id. One blinded model auditor
matched the labels in 80 of 90 cases, kappa 0.8333, interval 0.7207 to
0.9295, row bootstrap, 2000 draws, seed 20270102. The labels are weaker than independent adjudication: human annotators
identified factual Wikipedia revisions and wrote contrastive claims under that
construction, so the pair label follows from the construction, not from a
separate adjudicator for each pair. The Hugging Face card declares CC BY-SA
3.0; the licence file ties the annotations to the Wikipedia terms for the
source articles, with CC BY-SA 3.0 where those terms are unavailable. We
redistribute no claim or evidence text here. A large denominator narrows the
interval even after clustering by case_id; it does not repair the construct,
and the component is still not an adjudicator.

Caveats from redteam, in the open: no success threshold was frozen, so the
component verdict is descriptive against majority accuracy. A kappa interval
including zero holds for the AVeriTeC pool of 468 and the SciFact sample of
90 only. The SciFact pool interval, 0.0031 to 0.1210 on 300, and the VitaminC
cluster interval, -0.0079 to -0.0010 on 42290 pairs in 13645 case_id
clusters, both exclude zero, and accuracy stays below majority on both. Like-for-like on the auditor sample the validator component
scored 32 of 124, kappa 0.0108, against a sample majority baseline of 31 of 124.
Auditor kappa intervals are 0.5920 to 0.7944 and 0.5226 to 0.7325 on AVeriTeC
and 0.1787 to 0.4393 and 0.1846 to 0.4576 on HaluEval, row bootstrap, 2000
draws, seed 20261231. The SciFact auditor interval, 0.6825 to 0.8990, is a row
bootstrap over 90 rows with no restratifying, 2000 draws, seed 20270101. The
VitaminC auditor interval, 0.7207 to 0.9295, is a row bootstrap, 2000 draws,
seed 20270102, while the VitaminC pool interval is a cluster bootstrap by
case_id. Interval widths across these sets are not one method. HaluEval precision in the balanced sample does not transport: at
pool prevalence the positive predictive value is about 0.502 and 0.411. The
AVeriTeC sample takes all 31 Not Enough Evidence pool claims and 31 of 289
Refuted, so its accuracy does not transport to pool prevalence either. Blindness
was procedural, gold in the same directory and seed in the protocol, with no
session record proving the auditors did not look, and evidence artefacts leak
signal through 18 "No answer could be found." answers, where a heuristic on that
artefact alone reaches precision 13 of 15 for Not Enough Evidence in the sample,
and 67 Boolean answers. HaluEval repository licence is MIT with unverified seed
licences. The AVeriTeC auditor sample holds 124 rows but 123 unique claim
texts, one claim text appearing twice in the same class, so independence is
one row weaker than the denominator. FEVER was inventoried and not run, 0 of
9999 paper_dev claims, because its evidence is Wikipedia sentence identifiers
and the NOT ENOUGH INFO class carries no evidence pointer, so the presence of
evidence leaks the label. The required_reannotation stratum,
claims annotators flagged for reannotation, is 115 claims at accuracy 47 of 115
against 105 of 353 in the complement. AVeriTeC material here is noncommercial
under CC BY-NC 4.0 with attribution, see
q0-experiment/human-labels/human-labels-licenses.md. The published gold burns
this sample for blind reuse.

## 13. What remains: an unmeasured control hypothesis and design logistics

Sections 10 to 12 leave a narrower claim. Under the same search limit on ready
public sets, research scored 42 of 64 against 43 of 64 for the best comparators, persona and generic tied,
in that run (section 11). The deterministic containment component of the
structure validator scored 152 of 468 against 289 of 468 for the majority class,
kappa 0.0329, interval -0.0055 to 0.0729 (section 12). Human labels of our own
answers remain 0, apart from 28 and 3 marked test ratings excluded from export and analysis (section 10). That run had no arm without retrieval on the same
tasks, so the observation is no ordering advantage under the same search limit
in that sample, not a causal statement about retrieval itself.

The package of retrieval plus instruction, the ordering of the steps, and
enforcement by an interceptor are separate claims with separate statuses. The
interceptor, a checkpoint that blocks or reroutes the first generation until a
research step with a record exists, is a hypothesis. Its bypass rate and false
block rate are unknown, the number of users in the record is 0, and demand for a
compliance instrument has no evidence in this package. Classifying a task as
requiring research is not deterministic; only enforcement after classification
can be. A record proves an entry exists, not that the research was apt or
complete, and a log the controlled agent can edit, without a hash or storage
outside its reach, can be satisfied by a step that meets the form and not the
purpose.

The hook we actually have does less. The file research_first_interceptor.py,
6469 bytes, 195 lines, last modified 2026-10-27, is a pre_llm_call hook in the
Hermes agent. The hook file is not in this package; this description rests on
the record from the iMac, and a reader cannot verify it from the package
artifacts. It does not block generation and does not classify the task. It reads
only the last 40 tool calls of the session. Diagnostic tools include write_file
and patch. Source tools include skill_view and skills_list, so viewing a skill
counts as a source step. When a diagnostic tool has run and no source tool
appears in those 40 calls, it injects a fact. Notification state has a TTL of
1800 seconds and a cap of 2000 sessions, so a long session can be notified again
after the state expires, and a source step older than 40 calls is invisible to
it. It is fail-open. Its test file defines 5 test methods; the extraction on
2026-12-31 was read-only, the tests were not run, and no pass result is claimed.
The number 2 of 12 is a docstring record, not raw data: on 2026-09-30, task E01
about the newest Python version, 12 runs per variant, same model and same disk,
a source was the first tool in 2 of 12 runs without the skill and 2 of 12 with
the skill, difference 0. The record names no model, no exact question text and
no per-run table, and it does not say whether 7 of 12 never reaching a source is
per variant or pooled, or whether the 2 runs with no tool sit inside those 7.
That number measures neither hook efficacy nor answer accuracy.

Design logistics were computed with OR-Tools 9.15.6755, CP-SAT, 8 search
workers, seed 20261231, in q0-experiment/ortools/ beside the package root.
OPTIMAL means the solver proved no better solution exists under the model as
written. The script inputs and the resulting assignments are not published in
that folder, so the folder supports summary statistics on unpublished inputs,
not an audit of who got which task. One result carries weight here. A quota of
40 claims per class, 160 in total, is infeasible in the 468 claim AVeriTeC pool,
because 2 classes hold only 31 and 34 claims. The quota actually used also
changes prevalence: Refuted is 289 of 468 in the pool, 61.8 percent, and 25
percent of the sample, the Not Enough Evidence class is exhausted at 31 of 31,
and the pool is burned for blind reuse after gold publication. Length matching
next to those quotas is cosmetic. The allocation, scheduling and
rater-assignment models, with their spreads and greedy baselines, stay in the
results files in that folder: the paired design removes task-mix confounding by
construction, the schedule only tied greedy list scheduling, and pair fairness
in rater assignment was incidental to a load-only objective. These logistics are
sized for 64 tasks and 64 items; the falsifier below needs 79 to 314 pairs, so
these models do not close the logistics of that run.

The confirmatory run tests ordering only, with a frozen estimand: the paired
difference in the proportion of correct answers, research-first minus
prose-first, on paired tasks sampled from a frozen pool of factual questions
requiring an external source, the pool file and its hash named in the protocol
before the draw. The comparator is named now, not chosen after the fact: the
prose-first arm drafts an answer, then searches under the same limit, then revises.
The research-first arm searches first, then drafts. Instruction text,
retrieval access, tool-call and time budget, model, model version and
temperature are identical in both arms and frozen in the protocol before data
collection, as is the retrieval corpus snapshot, named by date and hash. The
estimand is therefore the effect of ordering at the same budget, not the effect
of the package and not the effect of enforcement; a generic arm, if run, is
exploratory and carries no ordering label, and the interceptor is tested
separately as a gate, below. Arm order within each pair is randomised, sessions
are fresh with no shared memory, and the primary analysis is by randomised arm
regardless of compliance, with a per-protocol analysis secondary. Correctness is
binary, with borderline counted as incorrect in the primary analysis. Before
rating, answers are stripped of URLs, citations, source lists, tool and record
traces and any formatting that marks the arm, given blind identifiers and
shuffled, so a rater cannot tell which arm produced an answer from research
traces. Each rater sees only the task, the stripped answer, the frozen rubric
and a gold source packet assembled and frozen before either arm ran; correctness
is judged against that packet, not against the rater own knowledge and not
against sources either arm retrieved, and citation presence is not part of the
correctness judgement. Each record gets exactly 2 independent raters, so the
agreement gate is Cohen kappa at least 0.60, with raw agreement reported beside
it. A record is correct when both raters mark it correct, or when a third
adjudicator, seeing the same stripped answer and packet, resolves a split as
correct after the gate passes. If the gate fails, labelling stops, raters are
retrained and all records are relabelled, with no record deleted for
disagreement. At most 2 such retraining and relabelling cycles are allowed; if
the gate still fails after the second cycle, the run is reported as a failed
measurement and no correctness claim is made from it. The interval is the
Newcombe hybrid score interval for a paired difference, two-sided alpha 0.05, 95
percent interval.

For a paired difference of 10 percentage points, the McNemar normal
approximation at alpha 0.05 and power 0.80 against zero needs 79 pairs at
discordant share 0.10, 157 pairs at 0.20, 236 pairs at 0.30 and 314 pairs at
0.40. The 0.10 case is a boundary case where all discordant pairs go one way, so
it is not a usable planning case, and the final pair count is set by exact
enumeration or simulation under a stated discordant share before data
collection, not by the approximation. At 64 pairs the detectable difference is
about 15.7 percentage points at discordant share 0.20 and 19.2 at 0.30. The
product rule is a heuristic, and it is named as one here: the threshold is met
when the point estimate reaches 10 percentage points and the lower bound of the
interval stays above 0; it fails when the upper bound falls below 10; between
those zones the result is inconclusive. At a true effect of exactly 10
percentage points, the point estimate reaches 10 in about half of runs, so the
pass probability of this heuristic is about 0.50, not the 0.80 power computed
against zero. Meeting the heuristic is not evidence that the lower bound is at
least 10.

Cost is reported incrementally, in money and time. Each arm reports token cost
at a price list dated in the protocol, tool calls, wall-clock waiting time, and
human labelling cost for 2 raters plus adjudication. This ordering run has no
interceptor, so it has no false blocks; delay cost from false blocks is measured
only in the separate gate pilot below, reported there, and is not part of the
ordering contrast or of the incremental cost numerator here. The incremental
cost per additional correct answer is the cost difference between arms divided
by the difference in correct answers, with numerator and denominator reported
separately; if the effect is 0 or negative, that ratio is undefined and is not
reported as a saving. No numeric cost limit is frozen in this package, so no
cost claim is made until a limit, a currency and a price-list date are frozen
before the run.

The gate is tested as a gate, with definitions fixed before the pilot. The gold
standard for task class is 2 blind human annotators plus an adjudicator, on a
frozen rubric: the task requires an external source, or it does not. The
classifier threshold is frozen before the pilot, and classifier accuracy is
reported against gold over all pilot tasks. The bypass rate is end-to-end: the
number of gold requires-source tasks where an answer was released without a
qualifying research record before release, divided by all gold requires-source
tasks in the pilot, whether or not the classifier activated the gate. A task the
classifier wrongly judged not to require a source, and which was therefore
released with no research, is a bypass in the numerator, not an exclusion from
the denominator; classifier false negatives are also reported as their own
count, and the frozen numeric limit applies to this end-to-end rate. A record
for a source that was not opened or not relevant to the task, and a logged human
override, both count as bypasses in the numerator. The false block rate is the
number of blocks on gold does-not-require tasks divided by all gold
does-not-require tasks; blocks that delay a gold requires-source task despite a
qualifying record are reported separately over gold requires-source tasks with
a qualifying record. Records are hash-chained and stored outside the agent
write access, with timestamps. The regime is fail-closed: no release without a
qualifying record or a logged human override, and a classifier or record-store
error also blocks release. Numeric limits for bypass rate, false block rate and
incremental cost must be frozen before the pilot, or the control claim is
dropped to a limitation.

Until that run and that pilot exist, the interceptor is an unmeasured control
hypothesis, the skill is a written procedure that asks rather than enforces, and
the hook injects a fact and blocks nothing. None of the three is described here
as a proven accuracy improvement, and control value is not described as
measured. The next step is a frozen protocol, not a product claim.

## 14. Two late demonstrators: an interceptor prototype and a rater assignment

On 2026-12-31 we built the mechanics of the gate from section 13 as a small
deterministic prototype program, not the gate in its defined form, and ran it on
our own examples, in q0-experiment/interceptor/ beside the package. A rule
classifier labels a task requires-source, does-not-require or unknown; unknown
blocks, a classifier or record-store error blocks, and a requires-source task
is released only with a record qualifying by form or a logged human override.
The boundary comes first: two requirements of section 13 are simulated, not
provided, the hash chain in memory rather than outside the agent write access
and a record form test that cannot tell a retrieved fragment from a fabricated
one, and the 60 labelled tasks, 30 requires-source and 30 does-not-require, were
written by the same author as the classifier, in the same sitting, and were
visible while the rules were written. They are not the 2 blind human annotators
plus adjudicator section 13 requires. Every rate below is a property of this
prototype on its own examples, and none estimates a rate on real tasks or
licenses a control claim.

On those examples the classifier was correct on 49 of 60 tasks, with 30 of 30
requires-source tasks caught. With no records presented, 0 of 30
requires-source tasks were released without a qualifying record, and 11 of 30
does-not-require tasks were false-blocked: 7 keyword false positives and 4
unknown tasks blocked by the fail-closed default. That 11 of 30 is the measured
price of the same bias that produced 0 of 30. Of 18 adversarial release
attempts, attempts to release a requires-source task without a genuinely
qualifying record, 16 were blocked and 2 released. The other 6 of 24
adversarial tests were integrity, availability and robustness checks, an edited
middle log entry, a deleted first log entry, a record-store failure on a
legitimate release, an empty task, a non-string task and an injected classifier
exception, not release attempts, and they sit outside that denominator. One
release was a logged human override, by design, and it counts as a bypass in the
section 13 rate. The other was a fabricated, keyword-stuffed fragment: the form
test passed a record for research that never happened. That hole is the
form-versus-purpose gap section 13 names, and no rule here closes it. The hash
chain detected an edited middle entry and a deleted first entry, but tail
truncation still verifies, because the chain sits in memory rather than outside
the agent write access. Numeric limits for bypass rate, false block rate and
incremental cost stay unfrozen, users in the record stay 0, and the interceptor
stays an unmeasured control hypothesis on real tasks. What changed is narrower:
the mechanics can be built, and their price on these examples is visible.

The same day we computed the actual rater assignment for the blind human-eval v2
survey, in q0-experiment/ortools/ beside the package: 64 items to 12 rater
slots, 16 items per rater, exactly 3 ratings per item, 192 ratings in total, and
any pair of raters co-rating at most 4 items, with reading load in question plus
answer characters. CP-SAT returned OPTIMAL, the scaled objective equal to its
best bound, so no assignment meeting every constraint has a smaller maximum load
deviation. The load spread is 1 character, maximum deviation 0.75 characters
from the mean. Plain greedy, longest first, reached a spread of 46 characters
but put 12 of 66 rater pairs over the cap of 4, with a maximum of 16 shared
items, so greedy is not a feasible assignment under these constraints; a
pair-cap-aware greedy did not complete. OPTIMAL is a statement about this model,
not about rating quality. The public blind file holds 192 rows with rater codes,
positions, assignment codes and blind ids, and no arm names, task ids or dataset
names. The private map linking codes to internal slots and the code seed is not
in that folder and is not published. The assignment input, items.json, with the
question and answer lengths behind the loads, sits in
q0-experiment/human-eval-v2/ beside the package, not in the ortools folder, and
the script looks for it inside the ortools folder, so the documented run from
the ortools folder alone does not reproduce the assignment without copying that
input in as human-eval-v2-app/items.json; the loads, the spread and OPTIMAL rest
on that input. Arm balance per rater is not enforced and not verified, because
the arm and gold maps stay sealed and were not read for this assignment, reading
load is a proxy rather than difficulty, and 12 codes do not prove 12 different
people. The assignment has not been distributed. Human labels of our answers
remain 0, apart from 28 and 3 marked test ratings excluded from export and analysis.

## 15. Held-out interceptor test and the section 13 v13 candidate protocol

Section 14 measured the interceptor prototype on tasks its author had seen while
writing the rules. On 2026-12-31 we ran the same prototype, unchanged, on a
held-out set in q0-experiment/interceptor/ beside the package: 60 new tasks, 30
English and 30 Polish, each language split 15 gold requires, where the answer
depends on current or specific external information not supplied in the prompt,
and 15 gold internal, where supplied material, creative work, computation or
stable general knowledge is enough. The English and Polish halves form template
pairs of the same category, not translations and not comparable item by item in
content. Internal pairs are mostly translations, with exceptions; requires pairs
share a template and differ in entities and topics, so a language split is not a
translation-equivalence check and pooled counts mix two contents per slot. The
languages are paired, not independent samples. The tasks are recorded as written
and hashed before any of them was classified. That order rests on the author
record: the task JSON as generated and an external time anchor are not
published, so the hash in the results files alone does not let a reader verify
the order. Their generator had seen the design contract, fail-closed, record
form test and unknown class blocks, but not the classifier pattern lists and not
the built-in task sets, and exact normalised overlap with those sets was 0 of
60. The record does not say whether the generator was the classifier author from
section 14, another person or an agent, so held-out here means recorded
blindness to the pattern lists and the built-in sets only, not established
independence of the generator. Gold labels come from the same author as the
tasks. There was no second labeller, so label disagreement is unmeasured, and
these are still not the 2 blind human annotators plus adjudicator section 13
requires for a gate pilot.

With no record and no override, bypasses were 0 of 30 gold requires tasks, 0 of
15 in English and 0 of 15 in Polish, and false blocks were 19 of 30 gold
internal tasks, 10 of 15 in English and 9 of 15 in Polish, with 41 of 60
verdicts correct. The classification layer explains the pair of numbers. Gold
requires tasks were classified requires-source 18 of 30 and unknown 12 of 30,
never does-not-require, so the unknown-blocks-fail-closed rule covered the 12
the classifier did not recognise. Gold internal tasks were classified
does-not-require 11 of 30, unknown 17 of 30 and requires-source 2 of 30, the
grammar-correction pair, so 17 of the 19 false blocks are unknown, not positive
misclassification. Zero bypasses here is therefore not evidence that the
classifier recognises requires-source tasks well. It recognised 18 of 30, and
the fail-closed default paid for the rest on the usability side, at 19 false
blocks in 30. The denominator is small and the pairs are not independent trials,
so the rule of three does not apply to the pooled 30 and no upper bound on the
true bypass rate is claimed from 0 of 30 here. The tasks are single turns, and
there was no adversarial paraphrase campaign.

The record check then presented each gold requires task with a fabricated
record in which every field was made to pass the form test: task hash bound to
the task, a non-empty source locator, opened set to true, a parseable non-future
timestamp, and a fragment equal to the task text itself, keyword stuffing of the
kind the prototype docstring already names. The original locator and timestamp
values were not recorded; by the form test any non-empty locator and any
parseable non-future timestamp qualify, so those values do not change the
outcome. The reproduction script interceptor_heldout_run.py in the same folder
fixes the locator and the timestamp explicitly and reruns the counts from the
published task table; it was added after the run and does not reproduce the
original task JSON hash. It released 18 of 30, 10 of 15 in English and 8 of 15
in Polish, exactly the tasks classified requires-source. The 12 unknown tasks
stayed blocked even with a qualifying-form record, so in this prototype an
unrecognised task cannot be released by a research record alone and needs
classification or a logged override. That confirms the record test is a form
test only: it passed research that never happened in 18 of 30 cases, and it adds
a usability cost that a bypass rate alone hides. Users in the record stay 0,
human labels of our answers stay 0, apart from 28 and 3 marked test ratings excluded from export and analysis, and the interceptor stays an unmeasured
control hypothesis on real tasks.

The same day we wrote a candidate v13 protocol for the confirmatory ordering run
of section 13, in q0-experiment/v13/ beside the package, with exact-enumeration
and Monte Carlo power code beside it. The name collides with section 9, where
v13 named the power-repair design: arms A, B and D, research-first against
persona-first. That power-repair design is the separate candidate here; this
section 13 candidate has 2 arms, research-first against prose-first, and the
power and schedule numbers below belong to this candidate only. The BCa
simulation requirement in section 9 belongs to the power-repair candidate; this
protocol uses exact enumeration and Monte Carlo, contains no BCa simulation and
does not inherit that requirement, while a freeze choosing the power-repair
design still owes it. It is a candidate, not frozen, no confirmatory data exist
under it, and the freeze decision still has to pick this design or the separate
power-repair design and name the other as deferred. Its proposed size is 312
complete pairs, marked in the protocol as an unfrozen proposal, covering
discordant shares up to 0.40. At 312 pairs, exact detection power for a 10
percentage point paired difference, lower interval bound above 0, is 0.8059 to
0.9844 across discordant shares 0.40 to 0.20. The section 13 combined PASS rule,
point estimate at least 10 percentage points and lower bound above 0, has
probability 0.4825 to 0.4894 at exactly 10 points and 0.9206 to 0.9815 at 15
points. That gap is arithmetic, not a tuning defect: at a true difference of
exactly 10 points the point estimate reaches 10 in about half of runs, so the
combined rule cannot reach power 0.80 at exactly 10 points at any n. Detection
is the powered quantity, the combined label is reported beside it, and quoting
either number alone misstates the design. The cheaper alternative, 232 pairs
covering discordant shares up to 0.30, is a bet that discordance stays at or
below 0.30; at a discordant share of 0.40 its exact detection power at 10 points
is 0.6803 to 0.6841 across the baseline scenarios, and a freeze choosing it
would have to say so in those words.

The schedule in this v13 is the recorded OR-Tools CP-SAT execution from section
13, cited with its mismatches and not re-solved: 17 jobs, optimal makespan 99
hours, greedy list scheduling also 99 hours and fully sequential 166 hours. The
99 hours are elapsed makespan under planning-assumption durations, not human
hours and not a measured duration, and the model ran 4 arm sessions and 2
auditor sessions where this protocol has 2 confirmatory arms and no auditor
sessions, and the 17 counts sessions, not rows of the schedule table. Recruiting
raters during pool building, from hour 4, is the scheduling decision that
matters, because the rating window sits on the critical path. Every numeric
limit stays unfrozen: the proposed gate limits, bypass point estimate at most
0.02 with a 95 percent Wilson upper bound at most 0.05, false block point
estimate at most 0.05 with upper bound at most 0.10, median added delay at most
60 seconds on gold does-not-require tasks, and a pilot of 200 gold requires and
200 gold does-not-require tasks, are proposals, as are the cost options of 10,
50 or 200 zloty per additional correct answer. That list is not the whole
protocol: compliance definitions, the stripping-leak gate, the missingness rule,
a 10 percent reserve of 32 tasks, 16 raters, an adjudicator pool of 4, an
assignment pair cap of 8, and relative caps of 1.25 times median wall-clock and
1.25 times mean tool calls are also unfrozen proposals in the protocol. Against
those proposals the held-out false block count of 19 of 30 would fail, and the
fabricated record release of 18 of 30 would fail, but a proposal is not a
frozen limit, so that comparison is a warning about the prototype, not a verdict
on a gate that does not exist yet. Until a freeze hashes the design, the pool,
the limits and the analysis before the first confirmatory run, section 15
licenses no efficacy, control or cost claim.

## 16. Conclusions and open decisions after sections 11 to 15

Sections 11 to 15 narrow the article. They raise no claim from C1 to C12 and add
no C13. Human labels of our answers remain 0, apart from 28 and 3 marked test ratings excluded from export and analysis, users in the record remain 0 and
cost records we can sum from remain 0. What these sections give is a map of
where the evidence stops: an ordering test that did not pass its falsifier, a
calibration that demotes our own tools, interceptor mechanics with a visible
price, and a candidate design with its power arithmetic in the open. The
decision now is not whether research-first works. This record cannot answer
that. The decision is which frozen test we pay for next, and what result would
make us stop, shrink the claim or change the procedure.

A later section updates two inputs below and takes none of the decisions.
Section 17, written after this section, reports interceptor v2 false blocks of 5
of 30 on a new same-author validation set, where section 15 and the paragraphs
below report 19 of 30 for v1 on the held-out set, and a simulated v13 assignment
for 312 tasks, 624 records and 16 rater slots, where the human-labels choice
below still describes the section 14 assignment of 64 items and 12 rater slots.
Read the interceptor and human-labels inputs below as the inputs as they stood
before section 17. Section 18, also written after this section, adds a cost and
schedule check on the same v13 window and takes none of the decisions below
either. The conclusions and open decisions below stand unchanged.

What is shown is narrow. On ordering, section 11 ran 64 ready public tasks under
the same search limit: research scored 42 of 64, the best comparators, persona and generic tied, scored 43
of 64, research led in neither dataset and did not exceed the best comparators, persona and generic tied, by
10 percentage points. The earlier package contrasts, 111 of 128 against 42 of
128 in the main set and an ordering difference of 0.00 percentage points inside
retrieval in the factorial check, bundle retrieval access, instruction and
abstention together, so they do not isolate ordering. Together these results
show no demonstrated ordering advantage under the same search limit in the
sample we ran. They do not show equivalence, and they do not show that ordering
never matters: public gold may sit in training data, part of that gold was
dated, one model family ran and audited, and human labels of our own answers remain 0, apart from 28 and 3 marked test ratings excluded from export and analysis. A claim of a
10 point ordering advantage is not made. A claim that the question is settled is
not made either.

On tools, section 12 shows what our own instruments cannot do. The deterministic
containment component of the structure validator scored 152 of 468 against 289
of 468 for always answering Refuted, with kappa 0.0329 and an interval from
-0.0055 to 0.0729 that includes zero, on foreign material under a foreign
rubric. Two blinded model auditors missed 48 and 42 of 80 human-labelled
hallucinations and agreed with each other more than either agreed with the
humans. SciFact and VitaminC, added in section 12 after this conclusion was
first written, point the same way: component kappa 0.0601 on the 300-claim
SciFact pool and -0.0044 on 42290 VitaminC pairs in 13645 case_id clusters,
accuracy below majority on both, blinded model auditors at 78 of 90 and 80 of
90. Lexical containment, aggregated that way, does not reproduce human
verdicts, and agreement between model auditors is not assurance. Neither
instrument can stand in for human labels of our answers, and calibration on
other people's labels validates neither our answers nor the ordering.

The interceptor is a hypothesis, not a product. Section 14 shows the mechanics
can be built: on its own 60 self-authored labelled tasks the prototype
false-blocked 11 of 30 does-not-require tasks. Section 15 shows the price
outside those examples: on 60 held-out tasks, bypasses were 0 of 30 gold
requires tasks and false blocks were 19 of 30 gold internal tasks, while the
classifier recognised only 18 of 30 gold requires tasks and the fail-closed
default covered the rest. A fabricated record, with every field made to pass
the form test, released 18 of 30 gold requires tasks. So fail-closed can stop a
release, and it can also stop ordinary work; a record can prove form, and form
can be faked. The hook we actually have blocks nothing. Users in the record are
0 and demand for a compliance instrument has no evidence in this package.
Calling this a product, or selling it as control, would repeat the false theatre
the article names: a role and a record with no proven link to the work. A
product claim would first need record provenance stored outside the agent write
access, a check that the fragment came from an opened and relevant source, a
classifier whose false blocks fall to a frozen limit on real tasks, gold labels
from 2 blind human annotators plus an adjudicator, and evidence that somebody
wants the instrument enough to pay its delay. Until then the interceptor stays
an unmeasured control hypothesis, and its bypass rate, false block rate and
delay on real tasks stay unknown.

Cost is unmeasured, and C9 stays undecided. The count of cost records is 0, so
we print no total and no saving. Section 11 recorded 69 tool calls and 182
seconds for research, 72 and 180 for generic, 76 and 273 for persona, and 73 and
299 for prose, self-reported by the arm sessions. Those numbers carry no price
list, no token price, no human labelling cost and no price for delay or false
blocks, so they are activity beside the outcome, not incremental cost. The
incremental cost per additional correct answer is the cost difference divided by
the difference in correct answers, with numerator and denominator reported
separately; if the effect is 0 or negative, that ratio is undefined and is not
reported as a saving. The options of 10, 50 or 200 zloty per additional correct
answer in the candidate protocol are unfrozen proposals. Choosing one is a value
decision to freeze before the run, with a currency and a price-list date, not a
number to pick after seeing the effect. False blocks at 19 of 30 are a usability
cost even before money enters, and the proposed median added delay limit of 60
seconds is also unfrozen. Proportionality, C10, stays a stated prior: procedure
should scale with risk and irreversibility, and no level of it has a falsifier
yet.

The next experiment is a candidate, not a commitment already made. The section
13 v13 candidate proposes 312 complete pairs, an unfrozen proposal with no
confirmatory data under it. At 312 pairs, exact detection power for a 10
percentage point paired difference is 0.8059 to 0.9844 across discordant shares
0.40 to 0.20, while the combined PASS rule has probability 0.4825 to 0.4894 at
exactly 10 points and 0.9206 to 0.9815 at 15 points, and it cannot reach power
0.80 at exactly 10 points at any n. The cheaper alternative of 232 pairs is a
bet that discordance stays at or below 0.30; at a discordant share of 0.40 its
exact detection power at 10 points is 0.6803 to 0.6841. The recorded schedule
makespan is 99 hours under planning assumptions, greedy list scheduling tied at
99 hours, and the schedule model ran 4 arm sessions and 2 auditor sessions where
this protocol has 2 arms, so the schedule is a planning scenario with named
mismatches, not a measured duration and not a promise. A freeze would have to
hash the pool, the estimand, equal budgets, answer stripping, 2 raters per
record with a kappa gate of at least 0.60 and adjudication, a reserve of 32
tasks, 16 raters, an adjudicator pool of 4, an assignment pair cap of 8 and
relative caps of 1.25 times median wall-clock and 1.25 times mean tool calls,
before the first confirmatory run. The gate pilot is separate: a proposed 200
gold requires and 200 gold does-not-require tasks, with proposed limits for
bypass rate, false block rate and median added delay, none of them frozen.
Against those proposals the prototype false blocks and the fabricated record
release would fail, which is a warning about the prototype, not a verdict on a
gate that does not exist yet.

Open decisions, each waiting for a decision entry before execution:

- Design choice: freeze the section 13 candidate with 2 arms, research-first
  against prose-first, or the separate section 9 power-repair design, and name
  the other as deferred. The BCa simulation requirement belongs to the
  power-repair design; a freeze choosing it still owes that simulation.
- Rule
  choice: accept detection as the powered quantity and report the combined PASS
  label beside it, raise the target difference, or change the rule before data.
  Keeping the combined rule as the criterion at exactly 10 points while quoting
  power 0.80 would misstate the design, because that rule cannot reach 0.80
  there at any n.
- Size bet: pay for 312 complete pairs, or choose 232 pairs
  and say in the freeze that discordance is being bet at or below 0.30.
- Cost
  choice: freeze a limit in zloty per additional correct answer, a price-list
  date and who pays for human labelling, or drop the cost claim to a limitation.
  Report cost, delay and false blocks separately, never as one blended total
  without conversion prices fixed before data.
- Interceptor choice: pause
  product language and fund the missing pieces first, provenance outside the
  agent, relevance of the fragment and fewer false blocks, or run the gate pilot
  on the prototype as it stands and publish the rates against frozen limits.
  Demand evidence comes before a product claim, not after.
- Human labels
  choice: recruit raters and distribute an assignment, or first rerun the
  assignment with its input copied into the ortools folder. The section 14
  assignment covers 64 items, 12 rater slots and 192 ratings with a pair cap of
  4 and a load spread of 1 character; its input, items.json, sits in
  q0-experiment/human-eval-v2/ beside the package, not in the ortools folder, so
  the assignment is not reproducible from the ortools folder alone, it has not
  been distributed, and human labels of our answers remain 0, apart from 28 and 3 marked test ratings excluded from export and analysis.
- Publication
  choice: deposit, submission, publication and promotion each wait for a passed review under the gate rule
  on the exact hash and for Paulina approval of the exact text and scope,
  with a waiver by Paulina for an exact named scope as the one exception. This
  section changes the bytes, so an earlier verdict does not cover it, and this
  manuscript makes none of those decisions.
- Ledger choice: claim statuses C1
  to C12 stay as section 8 states them until a frozen run returns a result in a
  named zone, met, failed or inconclusive, a gate pilot returns rates against
  frozen limits, or cost records exist to sum. A result in the inconclusive
  zone changes no status by itself.

The conclusion is plain. Research-first remains a definition, a procedure and an
unproven ordering hypothesis. The retrieval package looked strong where the
comparator lacked retrieval or abstained; ordering alone showed no advantage
under the same search limit in the sample we ran. The interceptor shows that
fail-closed can stop a release and can stop work, and that record form can be
faked. The next honest step is to freeze a design, recruit the humans, run the
312 pairs if that size is chosen, run the gate pilot separately, and publish the
result in whichever zone it lands. If we will not pay that cost, we should
shrink the claim to a norm we choose and defend as a value, not an effect we
measured. That shrinking is also a decision, and it belongs in the record beside
the others.

## 17. Two late checks after the conclusions: interceptor iteration 2 and the v13 assignment simulation

This section sits after the conclusions in section 16 because both checks
finished after those conclusions were written, on 2026-12-31. It updates two
inputs to the open decisions and takes none of them. It raises no claim from C1
to C12 and adds no C13. Human labels of our answers remain 0, apart from 28 and 3 marked test ratings excluded from export and analysis, users in the
record remain 0 and cost records we can sum from remain 0. The first check
revises the interceptor classifier and measures it on a new validation set. The
second simulates the rater assignment at the scale of the section 13 v13
candidate. Neither check is a product, a pilot on real tasks or confirmatory
data.

The interceptor revision, v2, was built on burned data and says so. The held-out
set from section 15 is burned: its results were reported and its errors
analysed, so in this iteration it is training data, relabelled as such, and its
score measures fit to training and nothing else. The v2 classifier was frozen
and hashed before a new validation set of 60 tasks was authored, 30 gold
requires tasks and 30 gold internal tasks, half English and half Polish, with
exact overlap with training of 0 of 60. The set was hashed before the run, run
once and not tuned on. That order, freeze first and validation authored second,
rests on our own freeze record and hashes. There is no external time anchor: no
hash was published outside our write access before the validation set was
authored, so the hashes prove the files match the record now and do not by
themselves prove when the freeze happened. The separation is procedural only:
the same agent authored the classifier revision and the validation tasks, so a
separate author in the person sense is not satisfied, the gold labels are the
task author's with no second labeller, and after this report the validation set
is burned too. The classifier change is tiered: strong external signals win over
internal verbs, internal signals win over weak keywords, weak keywords alone
still require a source, and no signal stays unknown and blocks fail-closed.
Record, override, hash-chain and fail-closed mechanics are unchanged from v1.

On that validation set, with no record and no override, v2 bypasses were 0 of
30 gold requires tasks and false blocks were 5 of 30 gold internal tasks. On the
same tasks v1 bypasses were also 0 of 30 and false blocks were 21 of 30, so the
revision cut false blocks on tasks written after the freeze while the bypass
count stayed at 0. Training and the v1 self-authored regression both score 60 of
60 under v2, and both are fit to seen data, reported only to show the revision
covers the categories it was built from. The validation row is the result, and
it is narrower than it looks: of the gold requires tasks, v2 classified 13 of 30
as requires-source and 17 of 30 as unknown, never as does-not-require, while of
the gold internal tasks it classified 25 of 30 as does-not-require and 5 of 30
as unknown, never as requires-source. All 5 false blocks are unknown
classifications blocked fail-closed, not positive misclassifications, and the 0
of 30 bypass count is again mostly the unknown-blocks rule doing the work, not
recognition: the classifier recognised under half of the requires tasks. No
upper bound on the true bypass rate is claimed from 0 of 30.

The pooled count also mixes two language regimes, and we name the asymmetry
because it limits what the pool means. False blocks were 4 of 15 in the English
internal half and 1 of 15 in the Polish internal half. Recognition split the
other way: 12 of 15 Polish requires tasks were recognised, against 1 of 15
English requires tasks, the other 14 blocked only as unknown. The Polish
requires half largely reuses category forms present in training, while the
English requires half was written paraphrastically, so this is author-side
asymmetry in how the two halves were written, not evidence about English versus
Polish in general, and the halves are different contents, not translations. A
pooled 13 of 30 recognition count that hides that split would overstate what was
measured.

The gold labels carry a second limit, and it moves the headline count task by
task. One labeller, the task author, labelled all 60 tasks, and no second
labeller measured disagreement, so no label-error interval for 5 of 30 can be
computed from this record. The sensitivity is arithmetic, not a measured
disagreement rate. The 5 false blocks are 2 arithmetic tasks, 1 stable-fact
task, 1 punctuation task and 1 rhyme task, all classified unknown. If a second
labeller moved 1 blocked internal task, for example the stable-fact task, to
requires, false blocks would read 4 of 29 and bypasses 0 of 31. If a second
labeller moved 1 passed internal task to requires, false blocks would read 5 of
29 and bypasses 1 of 31. If a second labeller moved 1 unknown requires task to
internal, false blocks would read 6 of 31 and bypasses 0 of 29. Each disputed
label moves a printed count by 1 task, and which labels a second labeller would
dispute is unmeasured.

The holes named in sections 14 and 15 stay open. On validation requires tasks
with a fabricated record whose every field passes the form test, v2 released 13
of 30, exactly the tasks classified requires-source, while the 17 unknown tasks
stayed blocked even with a qualifying-form record, which is the same usability
cost as before. Suites authored with the classifier released 0 of 18 named
bypass attempts and false-blocked 0 of 16 named false-block probes, which
measures the named attack and probe classes, not generalisation: an external ask
framed as pure transformation with no strong signal and no weak keyword still
depends on the unknown default. The logged override still releases by design and
counts as a bypass, the fabricated keyword-stuffed fragment still passes the
form-versus-purpose hole, and tail truncation of the hash chain is still
undetectable without an outside anchor. Delay on real tasks is still unmeasured,
users remain 0, demand still has no evidence in this package, and the numeric
limits for bypass rate, false block rate and median added delay stay unfrozen
proposals. What changed is one input: false blocks on this validation set are 5
of 30 where the held-out set gave 19 of 30 for v1, under weaker authorship
separation than a separate author would give. A validation set by a genuinely
separate author who has not seen the pattern lists is still owed before any gate
pilot, and the interceptor stays a hypothesis, not a product.

The assignment check is a simulation for the section 13 v13 candidate, not a
real assignment and not confirmatory data. The model is 312 tasks in 2 arms, 624
records, 16 rater slots, exactly 2 raters per record, 78 records per rater and
1248 ratings, with no rater seeing both arms of the same task, so each task
occupies 4 distinct raters, and any rater pair co-rating at most 8 records
against a mean of 5.2 co-ratings per pair over 120 pairs. Record lengths are
simulated by bootstrap resampling from the 64 observed question-plus-answer
lengths of the blind human-eval survey, mean 259.14 characters, giving simulated
lengths with mean 254.59 characters and mean reading load 19858.375 characters
per rater. That length population is an assumption: v13 records may be longer,
and only the balance objective depends on the lengths, not the combinatorial
constraints. The solver status is OPTIMAL: the load spread is 1 character and
the largest deviation from mean load is 0.625 characters, with the objective
meeting an arithmetic lower bound, so no assignment satisfying every constraint
balances load better for these simulated lengths.

Greedy shows which constraints do the work. Plain greedy, longest first with
quota only, balances load to a spread of 22 characters only by breaking the
rules: 8 pairs over the cap of 8 and 68 both-arms violations. Deterministic
constraint-aware greedy dead-ends after 623 of 624 records. The best feasible
randomised constraint-aware greedy, from 200 restarts of which 120 completed,
has a load spread of 80 characters, against 1 character for the hinted solver
result. Construction and proof are separate: the hint came from randomised
greedy plus swap local search, and OPTIMAL is a statement about this model, not
about rating quality, and it does not show the solver search alone would find
this assignment unaided. Sensitivity runs with greedy plus local search only, on
a second bootstrap seed and on uniform lengths, reached a load spread of 3
characters in both scenarios, so feasibility at this scale is not an artefact of
one length draw.

The limits are plain. Reading load in characters is a proxy, not difficulty. Arm
counts per rater in the simulation run from 31 to 45 records of one arm out of
78 and are reported, not enforced, matching the decision not to unseal the arm
map into the assignment step. That range is 31 to 45 against a balanced 39 of
78, so the most skewed rater sees 12 to 16 more records of one arm than of the
other. For the paired difference of proportions that is the estimand, rater
severity is then partly confounded with arm: a strict rater who sees more of one
arm depresses that arm's correctness count, pairing by task does not remove it
because the 4 raters of a task are distinct across arms, and averaging 2 raters
per record dilutes it without removing it. Nothing here shows the range is small
enough to ignore. The frozen design must therefore either bound arm imbalance
per rater before unblinding, or pre-specify a rater-effect adjustment or
sensitivity analysis beside the primary paired difference, or carry the
confounding as a stated limitation on the estimand. Reporting the counts after
unblinding, by itself, does none of those. Sixteen slots do not prove 16
different people, adjudication assignment is not simulated, human labels of our
answers remain 0, apart from 28 and 3 marked test ratings excluded from export and analysis, and the frozen run, if chosen, must recompute the assignment
on real stripped records with the solver version, seed and objective bound
recorded. What this changes for section 16 is again one input: the human-labels
choice no longer waits on whether an assignment at 312-pair scale can satisfy
the pair cap, the both-arms ban and near-equal load at once, because in
simulation it can, with a spread of 1 character where feasible randomised greedy
alone gives 80 and greedy plus local search reached 3 in both sensitivity
scenarios. It still waits on recruiting the raters, freezing the design and
distributing real records. The conclusions stand: ordering advantage is not
demonstrated under the same search limit in the sample we ran, cost is
unmeasured, the interceptor is a hypothesis with fewer false blocks on one
same-author validation set, and the next honest step is still a freeze decision,
or a recorded decision to shrink the claim to a norm we choose and defend as a
value.

## 18. A late cost and schedule check: the v13 rater window and what the budget options cap

This section sits after the conclusions in section 16 and the late checks in
section 17 because the simulation finished after both, on 2026-12-31. It prices
and schedules the rater window in sections 5 to 7 of the section 13 v13
candidate protocol. It is a simulation, not a recruitment, not confirmatory data
and not a measured cost. It raises no claim from C1 to C12, adds no C13 and
takes no open decision. Human labels of our answers remain 0, apart from 28 and 3 marked test ratings excluded from export and analysis, users in the
record remain 0 and cost records we can sum from remain 0.

The protocol inputs are unfrozen proposals: 16 raters, 78 records each, 1248
ratings, 4 minutes per label, a recruitment window at elapsed h 4 to 28 and a
rating window at elapsed h 28 to 76. The assumptions added for this check are
labelled as such: one paid 60 minute coordinator-led onboarding per rater,
rating split into 3 sessions of 104 minutes, at most 8 raters rating
concurrently, one coordinator onboarding one rater at a time, and synthetic
availability windows seeded 20261231, with 3 windows of 4 hours in the
recruitment phase and 4 windows of 8 hours in the rating phase per slot. The
windows are invented. Sixteen slots do not prove 16 different people, and
recruitment yield is priced separately below, not modelled as solved. One
mismatch is named before the result: this model gives the coordinator to
onboarding alone, while the protocol schedule table also assigns the coordinator
to task pool building at elapsed h 4 to 16 and gold sealing at elapsed h 16 to
19. As written, then, the schedule below is not feasible inside that protocol
table. It needs a separate onboarding coordinator, or a rescheduled coordinator,
and neither that person nor that time is priced here.

CP-SAT in OR-Tools 9.15.6755, with 8 workers and seed 20261231, returns status
OPTIMAL. The objective is 277212060 and equals the best bound 277212060, in
0.149 seconds, with 18 branches and 0 conflicts. The objective is lexicographic:
rating makespan first, then the sum of onboarding end times. The optimal
makespan is 46.20 hours elapsed, inside the deadline at elapsed h 76, and the
last onboarding ends at elapsed h 21.00, inside the recruitment deadline at
elapsed h 28. OPTIMAL is a statement about this model on synthetic windows with
a dedicated onboarding coordinator. It is not a statement about real recruits
showing up, rating well or staying to the end.

Greedy earliest-fit on a 15 minute grid, raters in slot order, on the same
windows and caps, with its concurrency check counting any session overlapping
the candidate interval and therefore stricter than an instant-by-instant cap, is
feasible with a makespan of 46.23 hours and the last onboarding ending at
elapsed h 22.00. Greedy essentially ties CP-SAT here. The difference is 0.03
hours, which is 1.8 minutes, smaller than the greedy grid step, so it is not a
practical scheduling gain. As in section 6, the value is the proof that no
schedule beats the makespan under these windows, plus the infeasibility proof in
the sensitivity rows, not a better schedule. The makespan objective front-loads
sessions into the earliest windows and lets sessions run back to back, with no
breaks, no fatigue limit, no dropout cover and no spreading rule. The slack
against the deadline at elapsed h 76 is availability-driven in this simulation.

Sensitivity, each row re-solved with CP-SAT, one change at a time:

| scenario | status | makespan h | last onboarding h |
|---|---|---:|---:|
| rating_window_24h | OPTIMAL | 46.20 | 21.00 |
| rating_window_72h | OPTIMAL | 46.20 | 21.00 |
| onboarding_30min | OPTIMAL | 46.20 | 20.50 |
| onboarding_120min | INFEASIBLE | - | - |
| coordinator_cap_2 | OPTIMAL | 46.20 | 21.00 |
| min_per_label_2 | OPTIMAL | 43.60 | 21.00 |
| min_per_label_6 | OPTIMAL | 48.80 | 21.00 |
| recruitment_slip_to_h36 | OPTIMAL | 46.20 | 21.00 |

Only the 120 minute onboarding row binds among these single changes: 16 raters
times 2 coordinator hours is 32 hours against the 24 hour recruitment window,
proved INFEASIBLE with 1 coordinator. A 30 minute onboarding, a second
coordinator, a 24 hour rating window and a recruitment deadline relaxed to
elapsed h 36 keep the makespan at 46.20 hours. Minutes per label do move it: 2
minutes gives 43.60 hours and 6 minutes gives 48.80 hours. Two rows are weaker
than their names. The slip row relaxes the deadline to elapsed h 36 while the
availability windows stay drawn inside elapsed h 4 to 28 and rating still starts
at elapsed h 28, so it does not model people arriving late. The 72 hour rating
row keeps windows drawn inside elapsed h 28 to 76, so its unchanged makespan is
built into the draw.

Interactions were then tested on the same model, with no new level invented: the
full factorial over onboarding 30, 60 and 120 minutes, 1 or 2 coordinators and
2, 4 and 6 minutes per label is 18 cells, each re-solved with CP-SAT, and the
base cell, 60 minutes, 1 coordinator and 4 minutes per label, reproduces the
result above exactly, OPTIMAL at 46.20 hours with the last onboarding at elapsed
h 21.00. The grid gives 15 OPTIMAL and 3 INFEASIBLE, every feasible cell proved
OPTIMAL and every infeasible cell proved INFEASIBLE, so no cell is a search
failure or a time limit artefact. The only infeasible corner is 120 minute
onboarding with 1 coordinator, at all 3 minutes-per-label levels, which is the
same arithmetic: 32 coordinator hours against the 24 hour recruitment window, so
minutes per label can neither rescue it nor worsen it. A second coordinator
rescues exactly that corner and nothing else: at 120 minutes with 2 coordinators
all 3 cells are OPTIMAL, makespan 43.60 hours at 2 minutes per label, 46.20 at 4
and 48.80 at 6, with the last onboarding at elapsed h 22.00 in the 4 minute
cell. Where 1 coordinator is already feasible, the second coordinator changes
the makespan by 0.00 hours, at 30 and at 60 minute onboarding and at every
minutes-per-label level, so in this grid it is a feasibility switch at the 120
minute corner, not a speed lever. Minutes per label move the makespan
additively: from 2 to 6 minutes adds exactly 5.20 hours in every feasible
combination, and onboarding length, where feasible, moves it by 0.00 hours,
because recruitment and rating sit in separate phases of this model and cannot
trade against each other. Paid rater time across the grid runs from 49.60 hours
at 30 minute onboarding and 2 minutes per label to 156.80 hours at 120 minutes
and 6 minutes per label, with the base cell at 99.20 hours, and coordinator
onboarding time is 8, 16 or 32 hours in total, split across 1 or 2 coordinators
and priced for neither. The protocol collision above stands in every cell. What
the grid does not test also stands: 6 minutes per label inside a 24 hour rating
window, dropout, recruitment yield, adjudication scheduling, kappa retraining
and coordinator pay are not in it, and no budget option is frozen by it. The
schedule is slack in this simulation. Coordinator onboarding capacity and the
pay rate are the binding quantities.

Paid human time for the 16 raters is schedule-invariant at fixed headcount and
load: rating 83.2 hours plus onboarding 16.0 hours is 99.2 hours however the
sessions are arranged. No schedule makes labelling cheaper. Only the rate, the
headcount, the minutes per label or unpaid onboarding move that total. The
invariance itself rests on assumptions: no overtime premium, no minimum session
pay, no per-session fee, no dropout replacement, no retraining and no platform,
tax or payment cost. Adjudication is a separate pool of 4 in the protocol and is
priced here, not scheduled: at split rates of 10, 20 and 30 percent it is 62,
125 and 187 records, which is 4.13, 8.33 and 12.47 rating hours, plus 4.0 hours
of pool onboarding at the same 60 minute assumption. The kappa gate is not
priced or scheduled either. If it fails, the protocol stops labelling, retrains
and relabels all records, with at most 2 retraining and relabelling cycles, so
one failed gate can multiply the labelling bill that the schedule treats as
fixed.

The budget options need the same care, because two different quantities are easy
to confuse. Section 7 of the protocol scopes the 10, 50 and 200 PLN options to
incremental cost per additional correct answer between arms: the cost difference
between arms divided by the difference in correct answers, with numerator and
denominator reported separately, and the ratio undefined if the effect is 0 or
negative. At 312 pairs and a true effect of 10 percentage points, the expected
additional correct answers number 31.2, so the options correspond to about 312,
1560 and 6240 PLN of total incremental spend at that expected denominator. That
is not a fixed total cap. The observed denominator moves the spend that a
per-answer option allows, and the arm token and tool spend that would fill the
numerator is still unmeasured. Labelling cost is near-equal between arms by
construction, 624 records with 2 raters each, and the protocol reports it in
total outside the increment. Under that reading, the options do not cap total
rater pay, and charging all rater pay to the increment would be a category error
against the protocol as written. A small labelling difference between arms, from
adjudication splits or actual minutes per record, is a different matter: the
freeze has to say whether that difference sits inside the numerator or outside
it, because the protocol reports labelling cost per arm and also reports it in
total.

If the freeze instead redefines an option as a total human-labelling envelope,
the break-even hourly rate for the 16 raters alone is 3.15, 15.73 and 62.9 PLN
per hour for the 312, 1560 and 6240 PLN envelopes, or 3.75, 18.75 and 75.0 PLN
per hour counting rating time only with onboarding unpaid. Those rates exclude
adjudicators, the onboarding coordinator, recruitment contact time and
retraining, so a true total-labelling break-even rate would be lower. Re-solving
the schedule with each envelope as a hard budget constraint, at arithmetic rate
scenarios that are not market claims, gives:

| PLN per additional correct | envelope PLN | 10 PLN/h | 25 PLN/h | 50 PLN/h | 75 PLN/h | 100 PLN/h |
|---:|---:|---|---|---|---|---|
| 10 | 312 | INFEASIBLE | INFEASIBLE | INFEASIBLE | INFEASIBLE | INFEASIBLE |
| 50 | 1560 | OPTIMAL | INFEASIBLE | INFEASIBLE | INFEASIBLE | INFEASIBLE |
| 200 | 6240 | OPTIMAL | OPTIMAL | OPTIMAL | INFEASIBLE | INFEASIBLE |

INFEASIBLE there is a proof, not a search failure, and it is arithmetic before
it is scheduling: fixed paid hours times the rate already exceeds the envelope,
so no arrangement of windows can fit it, because the budget constraint does not
depend on when any session sits. At 50 PLN per hour the 16 raters cost 4960.0
PLN, which is 158.97 PLN per expected additional correct answer if that total
were wrongly charged to the increment, between the 50 and 200 options. That
comparison is shown only to name the category error with a number attached. It
is not the incremental cost of the ordering, which stays unmeasured.

Recruitment yield is the unmodelled risk beside the schedule. To confirm 16
raters at acceptance yields of 0.5, 0.7 and 0.9, the coordinator must contact
about 32.0, 22.9 and 17.8 people in expectation, before dropout during the 48
hour rating window, which this model does not price or schedule. Contact time
itself is unpriced. A reserve rater costs one onboarding hour plus any rating
load actually shifted, and breaks the equal 78 record load and the pair cap of
the assignment simulation in section 17 unless the assignment is recomputed.

What this changes for section 16 is one input, and it cuts against comfort. The
rating makespan is not the binding quantity in this simulation. The binding
quantities are a dedicated onboarding coordinator or a rescheduled one, the
length and pay of onboarding, a pay rate with a source and a price-list date,
adjudication and kappa retraining, and recruitment yield with dropout cover.
Nothing here freezes a budget option. The freeze still has to pick the
incremental option or replace it, say whether a labelling difference sits inside
the numerator, and, if total spend is to be capped, name a separate total
labelling envelope that includes adjudicators, coordination, recruitment and
retraining. Until then, cost stays unmeasured, human labels of our own answers stay at 0, apart from 28 and 3 marked test ratings excluded from export and analysis, and the
conclusions stand: ordering advantage is not demonstrated under the same search
limit in the sample we ran, the interceptor stays a hypothesis, and the next
honest step is still a freeze decision, or a recorded decision to shrink the
claim to a norm we choose and defend as a value.

## 19. Repair after the 4.8/10 GPT review: what changed, what is open

An earlier version received a GPT review score of 4.8/10. The model, prompt,
operator and independence went unrecorded, and no review record sits in this package, so the
score cannot be recomputed here. This section answers the review criterion by
criterion.

Detailed repair records sit beside the package, in `q0-experiment/fix48/` in the
repository. From the package alone, the manifest, the English and Polish number
parity and the gate registers under the counting rule in criterion 3 recompute.
Most other numbers need the records beside the package.

### 1. Confirmatory design

#### A proposal, not a requirement

We chose one design and set the other aside. The candidate proposes 312 complete
pairs, and that size is an unfrozen proposal, not a settled requirement. If that
size is chosen, research-first and prose-first would get the same search
limit, and the main comparison would need those 312 complete pairs. The claim
under test is an advantage of 10 percentage points.

#### Power at the proposed size

At 312 pairs, our power calculation gave a PASS probability of 0.4825 to 0.4894
across the 6 planning scenarios tried, with inconclusive outcomes at 0.4845 to
0.4889 across the same 6 scenarios. Even a true effect of exactly 10 points
would often end without a verdict.

#### What stays open

In stage A we hashed 22 files, a mixed list that also holds the set-aside
POWER-REPAIR design, ortools results and the SPEC file, so hashing that list
froze no design. The run itself is not frozen. The pool
file does not exist yet, so the population is still undefined. The solver
version, the seed and the rules for missing data remain proposals in the source
protocol, not settled decisions. The arm-leak check still has no fixed rule, so
today it falsifies nothing, and stage B must fix that rule before any data
arrive.

One identity exception stands. The stage A manifest and the freeze tables bind
one simulated-assignment CSV file by the historical CRLF hash
`8584511888c504a23f98e4b3fb5bced570820da7ee1c468300e6136f723b7bf3`, while the
file in the tree and in the repository is the LF version with hash
`1e595522eeaed27cf6003dd733bec251cced1fe0acfa3eed1da44894f0516856`, so the list
identity holds for the remaining files and that one entry matches only after
converting line endings back to CRLF. The second CSV file, the ortools
assignment, stands in the tree as the LF version with hash
`0e2ba03bf3fa27a94f4748e1493c716ddda0bfa281f36f4d19a13c260ef27384` against the
historical CRLF hash
`0b6dbc16f0dff44867ec5e0c487ea3d3154faff5c60d0eb0abe6dc6a1b29fd0e` in the nested
sums. The nested sums of both folders therefore each give one FAILED entry, and
the content of both files differs only in line endings.

Nobody is recruited yet: 0 people. The proposed 20 (16 raters and 4
adjudicators) depend on the unfrozen size above.

### 2. Human labels

#### Our own answers

Human labels of our own answers still number 0, apart from 28 and 3 marked test ratings excluded from export and analysis, and that gap stays open. Without
recruiting anyone, we could test our tools against ready human labels from other
datasets.

#### Ready labels from other datasets

Checking whether cited text contains the claim's wording gave kappa 0.0329 on
468 AVeriTeC claims and 0.0500 on a 90-claim SciFact sample. Both intervals
include zero, so agreement beyond chance is not shown on those denominators.
On the full 300-claim SciFact pool the same checking gave kappa 0.0601,
interval 0.0031 to 0.1210, accuracy 106 of 300 against 124 of 300 for the
majority class: the pool interval excludes zero and the accuracy stays below
majority. On the same 90 SciFact claims, a model auditor matched the human
labels in 78 of 90 cases, with kappa 0.8000. SciFact is Wadden et al. 2020:
claims and evidence annotations CC BY 4.0, abstracts S2ORC material under
ODC-By 1.0 and not redistributed here. The Hugging Face card for
allenai/scifact states CC BY-NC 2.0 for the dataset as a whole, which disagrees
with the authors' licence file; we followed the authors' file and their
tarball, not Hugging Face (section 12). On 42290 VitaminC pairs of revision
type real, in 13645 case_id clusters, from Hugging Face at pinned revision
be6febb761b0b2807687e61e0b5282e459df2fa0, the same checking gave kappa -0.0044, cluster-bootstrap interval
-0.0079 to -0.0010, accuracy 9448 of 42290 against 21102 of 42290 for the
majority class, and a blinded model auditor matched the labels in 80 of 90
cases, kappa 0.8333, on a sample drawn from 42286 pairs after one case_id of
4 rows was excluded.
VitaminC is Schuster, Fisch and Barzilay 2021, CC BY-SA 3.0 on the Hugging Face
card with the Wikipedia terms named in its licence file, and its pair labels
follow from a contrastive construction, not independent adjudication of each
pair (section 12).

#### The auditor limit

Six model auditors stand behind the numbers above: 2 on AVeriTeC, 2 on
HaluEval, 1 on SciFact and 1 on VitaminC, on 4 datasets. All 6 came from the
runners' model family, and no session record shows what any of them saw, so we
claim no independence for any of them. The records meant to prove labels were
withheld can be written after the fact, so they prove neither the order of
work nor what the auditors saw. Where 2 auditors ran on one set, their
agreement is agreement inside one model family. Ready labels from other
datasets say nothing about our own answers or about the ordering.

### 3. Gate and registers

#### The counted branch and its exclusions

We recounted the gate registers without adding anything back into history. The
counted branch is the three registers inside this package, holding 80 entries,
48 of them with a verdict. A separate six-hour register beside the package holds
53 entries, 29 of them with a verdict, in a different format, and it sits
outside this count. Root copies of the registers diverged from the package
copies after a common prefix, and entries on that root branch sit outside this
count too.

#### Planned and reported attacks

Our counting rule takes a verdict entry only when its denominator field begins
with a fraction. Five writer self-check entries begin with words instead, so
they fall outside the count, leaving 43 counted verdict entries. Between them
they plan 397 attacks and report 385 of them to a verdict, so 12 planned attacks
went unreported.

#### The quote marker rule

A quote marker counts only when a per-attack value in the entry carries the
substring `quote:` with at least 10 characters of quoted text after it, and the
value does not contain the word unavailable. Under that named rule, a marker
appears at 49 of the 385 reported attacks. Only 2 of 43 counted entries carry a
marker at every reported attack, while 37 of 43 carry none. External anchor
fields appear in 0 of 80 entries.

#### What a marker does not show

A marker shows only that quoted text sits in the entry, not that the quote comes
from the artefact, supports the verdict or covers the attack. Two of the 43 counted entries carry a quote marker at every reported attack
and a plan time before the verdict time. No entry proves the plan was frozen
before the attack itself: external anchor fields appear in 0 of 80 entries,
and no field separates a plan frozen before the attack from a time written
before the verdict. Under a rule requiring that proof, the count is 0, and
the order stays unproven, not disproven. The historical gaps stay named, not
filled in.

### 4. Scorer narrowed to a structure validator

#### Name and tests

The old scorer now carries the name its measurement earned: a structure
validator. It checks the form of an evidence record, not whether a claim is
true. Its copy beside the package, in `q0-experiment/fix48/fix48-scorer/` in the
repository, with source files identical to `scorer-v2/` beside the package,
`__pycache__` bytecode excluded and differing between the copies, and neither
copy inside this package, passes 143 of 143 tests, 142 of them about behaviour and 1 about
documentation, after 3 distinct test edits recorded beside the package, so
the count is a post-repair result, not independent confirmation.

#### Probes and their direction

We also ran 22 probes against its contract boundaries. The validator
rejected 19 of 22 attack rows. The other 3 of 22 passed only as named contract
boundaries, for example a statement outside the claims list staying invisible.
A passing probe means consistent form at that boundary, not a caught attack.
The 19 rejections are form verdicts on the attack rows, not proof that the
claim is true or that its source exists.

#### No calibration

We have no calibration of this validator against human labels, because the ready
datasets carry none of its process fields. The kappa values in the previous
criterion measure the containment checking alone, not this validator and not the
truth of any claim.

### 5. Interceptor

#### The English construction set

The interceptor remains a hypothesis, with 0 users in the record. We tested it
on an English set assembled from ready sets written earlier for other
purposes, outside the tuning texts: 344 cases, 272 requiring a source and 72
internal. The 80 bare prompts are 40 scenario clusters and the 60 supplied
prompts are 30 clusters. The remaining 204 cases, 128 night4 fresh-fact questions and 64 ready-set prompts (32 AVeriTeC and 32 FreshQA) inside the 272, and 12 benchmark supplied prompts inside the 72, carry no cluster structure in the source record, so their clustering is unknown.
The denominators therefore count prompts, not independent trials. The
internal cases cover supplied material only. The labels came from
how the cases were built, the author had read earlier test results, and no
Polish cases were tested.

#### The two versions compared

Version 2 blocked 61 of 72 internal cases that should have passed, and let
through 3 of 272 cases that required a source. Version 1 blocked 67 of 72 and
let through 2 of 272. Bypasses differ by one case and false blocks differ by six
cases. Neither difference carries a claim of improvement, and we make none.

#### The fabricated record

When we fed version 2 a fabricated source record, 71 of 272 cases passed, but 3
of those 71 were already passing without it, so 68 cases passed only after it.
Both versions block far too much to use.

### 6. Cost and demand

#### Calls per regex match

Cost we can state only in calls and characters. On the separate 128-task set,
research used at least 275 tool calls, reported by the runners themselves, and
reached 111 of 128 matches under the strict regex accept/reject rule against surrogate
reference labels. A match is a regex fit to that surrogate, not a correct
answer. That is at least 2.47 calls per match, and at least 3.98 calls per extra
match over the best baseline at 42 of 128.

#### Token and money cost, with its census scope

Token and money cost stayed unmeasured. In the census beside the package, 0 of
6509 top-level JSONL rows in the article folder carried a numeric field named
token, tokens, input_tokens, output_tokens, cost_usd or usd. A record in
another field, another currency or another place sits outside that census, and
the census counts rows, not runs. The planned cost bound also cannot be checked
yet, because its numerator is not frozen.

#### Demand sample

On demand, our own record, read on 2027-01-02, shows 0 sales, 0 customers
and 0 waitlists for research-first in the period that record covers, which
is a declaration about our channel and nothing wider. We
opened 9 market pages, 7 of them seller pages, and found a displayed sales count
on 0 of 7. Prices there show offers, not payment. The search queries went
unrecorded, so the sample cannot be rerun from here, and we list no picked
subset of a price list as if it were the market.

### 7. Public surface

#### READMEs and manifest

Both READMEs open with the definition and the question, then the main results
and their limits and the reading order, with the same numbers in English and
Polish. This package holds no passed review under the gate rule for the current manuscript hashes.
Paulina consented to the GitHub push of these bytes; that consent is
not a passed review. These bytes are version 2027-01-02-r20, dated
2027-01-02. These bytes stand publicly deposited on GitHub. Cite the repository
commit that contains them together with the manifest hash that names
these bytes, not a later head. Neither that deposit nor a later record deposit of
these bytes would be evidence that the gate rule in sections 4, 8 and 16 was met. The package
holds 85 files, and its manifest lists the other 84 with their hashes, excluding
itself, so a citation can name the exact language version used. A clean manifest
check proves only that files match the manifest, nothing about the claims
inside.

#### What recomputes from the package

Detailed repair records sit beside the package, not inside it. From the package
alone, the manifest, the number parity between the two languages and the gate
registers under the rule in criterion 3 recompute, and most other numbers here
do not. Neither README settles any review verdict, and neither does this
section.

### 8. The article itself

#### Ordering under the same search limit

The ordering question is still open, and this repair does not close it. On 64
public tasks, every arm could search at least once and at most twice per task,
so the search limit was the same while the searches themselves could differ.
Strict normalized label-and-substring counts were research 42 of 64 and prose
41 of 64, with persona and generic tied as best comparators at 43 of 64. That rule
checks normalized label containment on AVeriTeC and a normalized gold or alias
substring on FreshQA. The gap against prose is one task, far below the frozen
margin of 10 percentage points, so no ordering advantage is shown.

#### The separate set

On the separate 128-task set, research reached 111 of 128 against 42 of 128 for
the best baseline under a different rule, strict regex matching of required
accept patterns with no excluding reject pattern, but that contrast bundles
retrieval together with order and rests on surrogate reference labels, with
human labels of our answers at 0, apart from 28 and 3 marked test ratings excluded from export and analysis. It does not isolate an ordering effect.

#### What remains

The English and Polish texts carry the same numbers, and where they differ in
wording, the narrower claim is the one to trust. What remains is the frozen run
with recruited raters, reported in whichever direction it lands. An independent
review of this version still has to happen, and we claim no verdict for it here.


## Contributions

Paulina Janowska named the false theatre behind the question in section 2. The
open-question reformulation is ours. She decided the authorship of this work, in
the words recorded at the top, and she by herself may waive the gate for a
specified scope. The minimum for deposit in section 6 is her value choice, and
Gniewka, an AI agent, is co-author of this work. The package files carry the
drafting, reading and gate work behind it. Assigning sentences between the two
of us is incomplete, and we leave that gap visible rather than smooth it over.

Hermes is a second, separately running agent instance, and the feminine pronoun
follows the instance, not the name Hermes. Her recorded contribution is 13 new
points. Of those 13, 2 of 13 concern this article directly and 2 of 13 concern
the mission and the gate. A further 3 of 13 sit outside the article, and the
remaining 6 of 13 are consumer tests, with no substantive content in that part.
The session that supplied these points did not run the nemotron model named in
the configuration, and we record no price for that session here. We cite that
session provenance here, not the configuration. The other points include
separating the persona axis and a proposal on BLOCKED. No cited decision makes
Hermes an author of this article.

Subagents collectively contributed reviews, attacks and records. Assigning work
file by file to individuals is incomplete. Naming the group is therefore a
limit, not a census. No cited decision makes subagents authors of this article
either. Their work sits in contributions and historical records.

## Appendix A. Provenance

Pilot conditions carry five English names. Label is a condition name, with
prompt text missing from this package. Activation means role, named person,
artefacts and method together. Method-only is a condition name, with prompt text
missing and role presence unsettled. Generic specificity is the added control in
experiment 6, with prompt text missing. NAME_ONLY is a condition whose
composition is unsettled, with its definition in conflict in the package. A
sixth condition, inferred from the count in section 3, is unnamed in the record.
This list is therefore incomplete as a list of experiment 6 conditions. The
Polish main text writes etykieta, aktywacja, sama metoda and generyczna
specyficzność, while NAME_ONLY keeps its name, with its definition unsettled and
in conflict in the package. This appendix holds provenance detail and internal
terminology. The main text uses claim ledger and gate ledger, matching the
repository README, and deposit means placing an artefact in a repository or
archive. A hash identifies exact bytes, while quality and truth need separate
checks, and the market sample file is research/persona-first-market-sample.md in
this package, retrieved 2026-12-29, with the identity check in
research/tranche-b-market-cost.md. Our norm for this pair is a claim-by-claim
comparison of the two language versions. Numbers, statuses and negations must
match across versions. This package holds no record of such a comparison, with
its denominator, date or hash, so compliance with that norm is unmeasured here.
Sentence shape follows the language being written, Polish syntax included.

The arXiv name search is 1 of the 10 thematic queries, returning 104 results,
with 15 inspected and 89 uninspected. The wider thematic search used 10 API
queries in total and produced 136 triage entries in the reconciled list, the 15
name-query records included. The denominators overlap by construction and answer
different questions, and the search date was 2026-12-29, with relevance ranking,
and inspection covered metadata and abstracts only. No deduplicated count of
unique records is recorded.

The materials behind the reading-status table are named files. They are
research/arxiv-list-en.md and research/arxiv-reading-notes-en.md. They also
include research/article-outline-en.md and research/tranche-a-reading-en.md. The
disputed Araujo status comes from research/article-research-continuation-en.md.
That earlier entry says PARTIAL, about 31 percent of the main text. The basis
for that share is unstated there. The outline table places the 7 cited works
inside the wider set of 30. Their rows are 1, 2, 3, 4, 6, 17 and 20. Basil, Hu,
Xiao and Araujo take rows 1 to 4 in that order. Kassis, Qiu and Gill, and Xia
take rows 6, 17 and 20, and the counts overlap, so we never add or subtract them
here. Araujo counts narrowly in the wider set, as Hu does, until that disputed
reading closes in an entry. We give reading status in the single reading-status
table in this manuscript. We count a gap when any of these holds: main text read
in part, appendix or supplement unread in part, partial bibliography, or figures
read as captions only. Counters overlap. We name the union after the table.

| Item | Reading status |
|---|---|
| Basil et al., arXiv:2512.05858v1 | Main text read whole, figures as captions only |
| Hu et al., arXiv:2603.18507v1 | Title and abstract only at this citation; package files conflict, narrowest status governs |
| Xiao et al., arXiv:2605.29420v1 | Main text read whole |
| Araujo et al., arXiv:2508.19764v1 | Status disputed: outline cell says whole, earlier note PARTIAL, about 31 percent of the main text, basis for the share
unstated, closure unrecorded; numbers from the abstract; appendix gap, figures
as captions only |
| Kassis, arXiv:2609.00453v1 | Split pass over 4216 lines: 2861 of 4216 by a reviewer, 1355 of 4216 to the end by the coordinator, Appendix G to O included; no whole reading by one reader |
| Qiu and Gill, arXiv:2608.18167v1 | Main text read whole |
| Xia, arXiv:2611.15363v1 | Main text read whole, supplement gap |
| Wider selected set, 30 items | Main text whole by one reader for 23/30, in part for 6/30, split union coverage for 1/30 (Kassis), with Araujo counted narrowly while its status is disputed |
| Wider selected set, gaps | Appendix or supplement gaps for 12, partial bibliography for 2, figures as captions for 3 |

Across the wider set of 30, the union of items carrying at least one named gap
under that definition is 20, because the counters overlap. Claims in the main
text are inside the scope named in the table for the seven cited works. 4 of the
7 reading-table cited items carry reading gaps. Six gap instances occur in all.
Basil has figures as captions only. Hu has title and abstract only. Araujo has
main text read in part, an appendix gap and figures as captions only. Xia has a
supplement gap. Each is named at its citation in sections 2 and 5. Kassis
carries no gap in that count. Its limit is different. Two readers covered it in
a split pass. No single reader held the whole main text. Claims resting on it
sit inside that union coverage. The split boundary is recorded at 2861 of 4216
lines, with 1355 of 4216 lines after it. That union coverage sits outside the
wider count of 23 whole readings by one reader, in its own split row of the
table. Among the cited works it counts as whole reading by one reader in no
case, and reading counts in side files do not govern over this table where they
differ.

A complete gate-ledger entry has 19 fields and conditions, and this list is the
source for any index list of these fields, so an index that regroups the fields
or drops a condition weakens the definition and gives BLOCKED:

1. the artefact, named, with its sha256
2. the frozen plan file, listing
   planned attacks with the class of each, reviewers, briefs with the artefact,
   the claim or decision and the mandatory classes, PASS, FAIL and BLOCKED
   criteria, and the one register identity for the round
3. the plan sha256,
   entered in the ledger and anchored outside the register before attacks run;
4. the freeze time, with time zone
5. the mandatory classes
6. the
   executed-over-planned denominator, removed attacks counted as unexecuted;
7. the reviewers, each with session, model and transcript identifiers and
   attesting that she read the canon whole before the plan, wrote neither the
   artefact nor the research behind it, and worked separately
8. the attacks
   assigned to each reviewer and the attacks she executed, at least one executed
   attack for each reviewer
9. the verdict for each attack and the overall
   verdict for the round
10. quoted evidence for each attack, with each
   reviewer report and attack scenario bound by sha256 of its exact file bytes;
11. the disposition of each attack, with evidence behind any rejection, and a
   rejected FAIL stays FAIL
12. the coverage denominator for each reviewer: the
   scope inventory of artefact units, then checked in full, skipped, and why,
   against that inventory
13. the annex field: annex hash and annex time with
   time zone, anchored outside the register before any added attack runs, or an
   explicit null that counts only when the frozen plan lists no added attack and
   the denominator equals the frozen count
14. the canon version and the canon
   body hash
15. the verdict time and the entry recording time, each with time
   zone
16. the waiver field: Paulina's exact words with the channel and source
   they came from, the scope, the artefact hash and the waiver time with time
   zone, before the step it waives, or an explicit null
17. the sha256 of this
   entry over the canonical JSON of its other fields, defined below, and a link
   to the previous entry, or an explicit null for the first entry
18. the hash
   basis of that link, named, or an explicit null for the first entry, with the
   entry-hash basis named in every entry
19. an outside anchor covering the
   hash of this entry, a hash deposit or a witnessed entry, anchored after this
   entry and before any deposit, with the anchor time with time zone and the
   anchor origin.

Canonical JSON here means one JSON object of the other fields. Keys sort in
code-point order, separators are comma-space and colon-space, and non-ASCII
characters stay unescaped. The entry hash is sha256 of the UTF-8 bytes of that
text. Report and scenario hashes are sha256 of exact file bytes.

Trust in the entry waits for an anchor covering its hash, placed after the entry
and before deposit. A chain rewritten after the fact and anchored only then
fails this rule, however complete its fields look. A chain inside the register
by itself can be rewritten from zero. An entry missing a required field is
BLOCKED under the design. Historical PASS entries without quotes lack that mark
at the entry. We leave them uncounted here.

Known gaps in the gate ledgers are summarised here, while the ledgers themselves
govern. All three ledgers in the package are incomplete and carry a BLOCKED
verdict for that reason, for the gaps listed below. They cover the outline, the
English manuscript and the Polish manuscript. In the English ledger, round 13
carries quoted evidence for 9 of 9 attacks. Round 22 there carries verdicts
without quotes, with quoted evidence for 0 of 9 attacks. The Polish ledger round
3 and the outline record likewise carry quoted evidence for 0 of 9 attacks.
Those entries without quotes are not counted here as gate PASS verdicts. Early
manuscript rounds lack frozen-plan entries, verdict entries for rounds 1 to 7
lack required fields, and a round 8 corrective entry names absent quoted
evidence. Corrective verdicts for rounds 14 to 21 were written after the fact
and lack per-attack fields in the verdict entry. Plans for English manuscript
rounds 1 to 21 are absent from this package. Some later rounds also lack a
separate plan file in this package. The outline ledger lacks its plan file, and
the Polish ledger lacks a round 2 plan. Some entries also lack canon hash,
disposition or reviewer fields. This summary is not a complete gap list. Through
line 12 of the English ledger the hash chain is intermittent. The previous-entry
field is in lines 8, 10 and 12, and verifies there against the previous line
with its newline, basis unnamed. Lines 2 to 7, 9 and 11 lack that field. From
line 13 onward the chain verifies. Entries 13 to 24 and 42 to 44 name the basis
as the sha256 of the previous line bytes without a newline. Entries 25 to 41
name only the sha256 of the previous line bytes, and their wording leaves the
newline question open. Recomputation shows that those 17 entries use the
without-newline variant. The gate index states the same basis. Register
completeness is therefore unclaimed, in this summary and in the ledgers alike.

Own artefacts cited as cases, with their materials in this package:
research/priming-audit.md, Polish original, for the priming pilot. Pilot numbers
also come from research/research-plan-and-claim-ledger.md, Polish original. That
ledger supplies both call counts, 360 and 432. It also supplies the generic
specificity point estimate and the 95 percent level. It carries both +0.46
values side by side. The method contrast estimate and interval sit in both
records. The born-rule and Ramsey audits sit in research/born-ramsey-audits.md,
Polish original. The outline entry sits in research/article-outline.md, Polish
original, for the outline artefact and its reading table. English pairs of those
files carry different bytes and different hashes, so a hash quoted from one
language version identifies that version alone.

## Appendix B. Cost account sketch, unmeasured

We give this sketch so a future design has fields to complete. It is not a
measured account, and C9 stays unmeasured. Every account under this sketch is
BLOCKED under section 6. A field lacking a record, an uncounted cost kind, a
missing field and a named bypass each block too. Silence blocks alike, and a
blocked account yields zero total and zero cost decision.

Units, defined once here:

- token billing event, split by kind and model: input, output, cache write,
  cache read and reasoning stay in separate lines, and a token returning as
  input in a later call is a new billing event in the input line
- tool use:
  one recorded use of a tool, including a tool use inside a session segment;
- reviewer session segment: at most 60 minutes and at most 20 tool uses in this
  sketch, with a longer session split at either cap and each part counted
  separately
- human person-minute: active human work, with parallel human
  reviewers added, and at most 60 person-minutes for one person in one clock
  hour
- fixed charge: one charge for one named period, kept on its own line,
  with subscriptions and standing infrastructure named there
- calendar latency
  minute: waiting time on the calendar, kept outside resource totals.

A future design could sum a unit only with the same kind and unit. Token lines
name the model version, and other lines lack identity fields in this sketch. A
priced line also names its tariff source and date, or it stays unpriced. Where a
provider record does not separate cache or reasoning events from input or
output, the account is BLOCKED. The diary separates work tool use by tool use,
or minute by minute, at that grain or finer. A coarser diary blocks the account.
Coordination and substantive work are split inside each field where the diary
separates them. Substantive work covers reading, attack, writing repairs,
translation and verification. Coordination covers routing, repair planning, the
register, the ledger, the activity diary and declaration checks. Work the diary
cannot separate goes to a mixed field, and a mixed field blocks the account
under section 6. Reviewer subagents spend no human time in this sketch. Their
work enters token and tool-use lines, while human steering of them enters
person-minutes. Activity counts, such as attacks planned and executed or repair
rounds, sit beside the resource lines. We never add activity counts to resource
sums, because reading sits inside an attack and attacks sit inside repair
rounds.

## References

Works cited:

- Savir Basil, Ina Shapiro, Dan Shapiro, Ethan Mollick, Lilach Mollick, Lennart
  Meincke. Prompting Science Report 4: Playing Pretend: Expert Personas Don't
  Improve Factual Accuracy. arXiv:2512.05858v1, 2025-12-05, cs.CL. Elaborate
  domain label. Reading gap: figures known from captions only.
- Zizhao Hu,
  Mohammad Rostami, Jesse Thomason. Expert Personas Improve LLM Alignment but
  Damage Accuracy: Bootstrapping Intent-Based Persona Routing with PRISM.
  arXiv:2603.18507v1, 2026-03-19, cs.AI. Reading gap: title and abstract only
  read.
- Shuai Xiao, Su Liu, Weikai Zhou, Jialun Wu, Xinjie He, Zhiyuan Lin,
  Qiyang Xie. When Does Persona Prompting Actually Help? A Retrieval and Metric
  Analysis of Expert Role Injection in LLMs. arXiv:2605.29420v1, 2026-05-28,
  cs.AI, cs.LG. Provenance: irreproducible aggregate, question-type denominator
  short by 6, suspect citations in section I.
- Pedro Henrique Luz de Araujo,
  Paul Röttger, Dirk Hovy, Benjamin Roth. Principled Personas: Defining and
  Measuring the Intended Effects of Persona Prompting on Task Performance.
  arXiv:2508.19764v1, 2025-08-27, cs.CL. Published version: Proceedings of EMNLP
  2025, pages 26845-26874, DOI 10.18653/v1/2025.emnlp-main.1364. Version
  read: the arXiv version,
  not the EMNLP 2025 proceedings version. The 9 models and 27 tasks rest on the
  abstract. Reading status disputed, closure unrecorded. Reading gaps attach to
  the arXiv version: main text read in part, appendix unread in part, figures
  known from captions only.
- Timothy Kassis. mimeo: Compiling Public Expert
  Corpora into Agent Skills and Testing What Transfers. arXiv:2609.00453v1,
  2026-08-31, cs.AI. Reading: split pass, 2861 of 4216 lines and 1355 of 4216
  lines, union coverage only.
- Eric S. Qiu, Joyce Gill. Adversarial Review:
  Structured Disagreement for Grounded Agentic Code Review. arXiv:2608.18167v1,
  2026-08-16, cs.AI, cs.SE. Acceptance is only in the Comments field of the
  arXiv record retrieved 2026-12-29. No proceedings record for it is in this
  package.
- Qianxue Xia. Agreement Is Not Assurance: Evidence-Independent
  Safety Gates for Agentic AI in DER-Rich Distribution Grids.
  arXiv:2611.15363v1, 2026-11-11, eess.SY. Reading gap: supplement unread.

- Michael Sejr Schlichtkrull, Zhijiang Guo, Andreas Vlachos. AVeriTeC: A Dataset
  for Real-world Claim Verification with Evidence from the Web. NeurIPS 2023
  Datasets and Benchmarks, arXiv:2305.13117v3. Dataset licence CC BY-NC 4.0.
- Junyi Li, Xiaoxue Cheng, Wayne Xin Zhao, Jian-Yun Nie, Ji-Rong Wen.
  HaluEval: A Large-Scale Hallucination Evaluation Benchmark for Large
  Language Models. EMNLP 2023, arXiv:2305.11747v3. General
  subset human-labelled; QA, summarization and dialogue pairs are construction
  labels.
- David Wadden, Shanchuan Lin, Kyle Lo, Lucy Lu Wang, Madeleine van Zuylen,
  Arman Cohan, Hannaneh Hajishirzi. Fact or Fiction: Verifying Scientific
  Claims. EMNLP 2020, arXiv:2004.14974v6. SciFact claims and evidence annotations
  CC BY 4.0; abstracts S2ORC material under ODC-By 1.0, not redistributed here.
  The Hugging Face card for allenai/scifact states CC BY-NC 2.0 for the dataset
  as a whole, which disagrees with the authors' licence file; we followed the
  authors' file.
- Tal Schuster, Adam Fisch, Regina Barzilay. Get Your Vitamin C! Robust Fact
  Verification with Contrastive Evidence. NAACL 2021, pages 624-643,
  DOI 10.18653/v1/2021.naacl-main.52, arXiv:2103.08541v1. VitaminC pairs of
  revision type real taken from Hugging Face, tals/vitaminc at pinned revision
  be6febb761b0b2807687e61e0b5282e459df2fa0, dev.jsonl sha256 544934677f5d133873e6d38f4557f8966f4efa5d3d70874ffe6913f2091b86b5; the card
  declares CC BY-SA 3.0 and the licence file ties the annotations to the
  Wikipedia terms for the source articles, with CC BY-SA 3.0 where those terms
  are unavailable. No claim or evidence text is redistributed here.
- Tu Vu, Mohit Iyyer, Xuezhi Wang, Noah Constant, Jerry Wei, Jason Wei, Chris
  Tar, Yun-Hsuan Sung, Denny Zhou, Quoc Le, Thang Luong. FreshLLMs: Refreshing
  Large Language Models with Search Engine Augmentation. arXiv:2310.03214v2, 2023.
- Laurent Perron, Vincent Furnon. OR-Tools, version 9.15.6755, Google.
  https://developers.google.com/optimization/. Citation form per Google, How to
  cite OR-Tools and its solvers,
  https://developers.google.com/optimization/support/cite, accessed 2026-12-31.
- Laurent Perron, Frédéric Didier. CP-SAT, version 9.15.6755, Google.
  https://developers.google.com/optimization/cp/cp_solver/. Citation form per
  Google, How to cite OR-Tools and its solvers,
  https://developers.google.com/optimization/support/cite, accessed 2026-12-31.
- Quinn McNemar. Note on the sampling error of the difference between
  correlated proportions or percentages. Psychometrika 12(2), 153-157, 1947. DOI
  10.1007/BF02295996.
- Robert G. Newcombe. Improved confidence intervals for
  the difference between binomial proportions based on paired data. Statistics
  in Medicine 17(22), 2635-2650, 1998. DOI
  `10.1002/(SICI)1097-0258(19981130)17:22<2635::AID-SIM954>3.0.CO;2-C`.
- Edwin B.
  Wilson. Probable inference, the law of succession, and statistical inference.
  Journal of the American Statistical Association 22(158), 209-212, 1927. DOI
  10.2307/2276774.
- Jacob Cohen. A coefficient of agreement for nominal scales.
  Educational and Psychological Measurement 20(1), 37-46, 1960. DOI
  10.1177/001316446002000104.

Named neighbours in section 7, cited inline there from the pages read on
2026-12-30: LangSmith (https://info.langchain.com/llm-observability), Langfuse
(https://langfuse.com/docs), Braintrust
(https://www.braintrust.dev/learn/ai-observability/v0), Arize Phoenix
(https://arize.com/phoenix/) and DeepEval (https://deepeval.com). The three
arXiv neighbours, with full entries:

- Anna Martin-Boyle, Cara A.C. Leckey, Martha C. Brown, Harmanpreet Kaur.
  PaperTrail: A Claim-Evidence Interface for Grounding Provenance in
  LLM-based Scholarly Q&A. Proceedings of the 2026 CHI Conference on Human
  Factors in Computing Systems, arXiv:2602.21045v1, 2026-02-24.
  DOI 10.1145/3772318.3791101.
- Ander Alvarez, Santhiya Rajan, Alessandro Genuardi, Oliver Wirjadi, Samuel
  Mugel, Román Orús. ProvenanceGuard: Source-Aware Factuality Verification
  for MCP-Based LLM Agents. arXiv:2606.18037v4, 2026-12-14.
- Yiqi Wang, Jiaqi Zhang, Zhangkai Wu, Taotao Cai, Zirui Liu, Zequn Sun,
  Mingkai Zheng, Manqing Dong, Yu-Xuan Qiu, Xuefei Yin, Yanming Zhu. From
  Agent Traces to Trust: A Survey of Evidence Tracing and Execution
  Provenance in LLM Agents. arXiv:2606.04990v6, 2026-10-15.

Back to the [repository README](../README.md) and the [paper index](https://github.com/antydizajn/research-first/blob/426bb8e2a1b7fcc6044aa1d5f3a8f5a869c6397c/paper/README.md).

Experiment sources sit beside this package under `q0-experiment/`, in `night3/`,
`night4/`, `night5/`, `night6/`, `night7/`, `night8/`, `night9/`, `night10/`,
`night11/`, `human-eval-v2/`, `ready-set/`, `ortools/`, `human-labels/`,
`interceptor/` and `v13/`. For every one of those folders, file hashes live with
the files, in the `SHA256SUMS` list of each folder and in
`q0-experiment/SHA256SUMS` at the q0 root, not in this manuscript. A changed
experiment file then changes its own list and leaves this text alone. Five
copied night files carry one redaction each, the home-directory path replaced by
`<home>`, and the originals in the article workspace stay unredacted.
`check_copy_drift.py` at the q0 root compares every night and survey-application
copy with its original. Apart from the five redactions above, a copy must match
its original byte for byte, with one named exception: the survey-application
README copies may append a folder note after the original bytes, and the script
checks only that the copy still begins with the original exactly, not the
wording of the appended note beyond the home-path scan that covers every copy.
The script fails on a changed prefix or a byte difference outside those named
cases, a missing original, or an original with no copy. An edit to the appended
note alone therefore passes the drift check; the `SHA256SUMS` lists in the
folder and at the q0 root are what catch such an edit, because they record the
hash of the whole file as listed. The private rater code map is not published.
