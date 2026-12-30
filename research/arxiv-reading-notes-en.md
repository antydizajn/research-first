> Deposit overlay, 2026-12-30: this file is a dated historical working record, and its claims and statuses are superseded by the [manuscript claim ledger in section 8](../paper/manuscript.md#8-limitations-claim-ledger-and-open-decisions). Read it as evidence of how the work ran, not as a claim of the article.

> English translation. Polish original: [arxiv-reading-notes.md](arxiv-reading-notes.md). The Polish original is the source; in case of any discrepancy, the Polish version prevails.

# arXiv reading notes: research-first article

Reading date: 2026-12-29. Six strongest items from the list
arxiv-lista-research-first.md, read in full text through
browser.open HTML, one work from a PDF report mirror. Each work
one independent reviewer with skills in the brief. This is reading
and assessment, not a PASS of the canon 1.1.0 redteam gate: the gate on
the manuscript before deposit still applies.

Reading coverage, denominator named outright:
- 2512.05858v1: main text, supplement and tables from the PDF mirror,
  971 extraction lines; charts only captions, not values.
- 2609.00453v1: 4216/4216 HTML lines in total, reviewer
  2861 lines plus coordinator the rest to the end, Appendix G-O.
  Correction note 2026-12-29: this is a disjoint split by two
  people, not one pass and not an overlap union. The FULL status
  in the outline rests on the named disjoint-split rule with no
  overlap and no prefix assumption.
- 2611.16694v1: 2153/2674 lines, missing mainly the NeurIPS
  checklist and table endings; PARTIAL status.
- 2605.29420v1: 623/623 lines.
- 2611.15363v1: 846/846 HTML lines, supplement.pdf 0/1.
- 2608.18167v1: 2754/2754 lines.

All are v1 preprints without shown peer review in the material read.
Correction note 2026-12-29 round 9 in place: the sentence above
binds only the material read. Provenance now stands in
research/arxiv-list-en.md at the items, split by what the record
shows, correction note 2026-12-29 after round 14: Araujo et al.
have a conference publication, EMNLP 2025,
DOI 10.18653/v1/2025.emnlp-main.1364 with the ACL Anthology record
retrieved 2026-12-29, and Qiu and Gill have only workshop
acceptance, Accepted to ICML 2026
Workshop on DL4C in the Comments field of the arXiv record
retrieved 2026-12-29, with no proceedings record for the PMLR 306
footer in the package, so the footer is not documented and must not
be carried into a bibliography as a fact, correction note
2026-12-29 round 10. The versions read stay arXiv v1.
Cite with version and scope in the same sentence.

## 1. 2512.05858v1 Basil et al., Playing Pretend

Load-bearing claim, Discussion and Conclusion, 25-word quote:
"for difficult factual questions of the kind captured by GPQA
Diamond and MMLU-Pro, assigning an expert persona is not a
reliable way to improve accuracy"

Method: 6 OpenAI and Google models, 498 MCQ questions, GPQA Diamond
198 and an MMLU-Pro subset 300, 9 conditions, the expert persona is an
elaborate domain label without a person, artifact and method,
25 trials per question and condition, temperature 1.0. Unit of
inference question.

Result: no reliable gain from the expert persona; exceptions
Gemini 2.0 Flash in MMLU-Pro and Young Child in GPQA. Low-knowledge
personas harmed more often. A mismatched role triggered
refusals: Gemini 2.5 Flash on average 10.56 of 25 trials.

Limitations: null without an equivalence margin and power, p
uncorrected with hundreds of comparisons, only zero-shot MCQ,
zero generative and agentic tasks, the task-specific
instructions recommendation was not a measured arm.

Allowed to cite, correction note 2026-12-29 round 12 in
place: the former permission to cite an empty expert label
with no reliable gain is withdrawn, because the record does
not show that this prompt met any empty-label boundary this
article could test and no operational boundary is established
here. Cite only a neighbouring non-detection in that scope,
with no equivalence margin or power analysis bounding the
gain excluded.
Not allowed: that personas never work, that specificity or the person-artifact
pair does not work, that absence of an effect was proven.
Verdict, correction note 2026-12-29: a neighbouring
non-detection inside that scope, not a direct test of an
operational empty-label claim this article has not defined
and no operational boundary is established, weak evidence
about research-first by construction.

## 2. 2609.00453v1 Kassis, mimeo

Load-bearing claim, Abstract, 20-word quote:
"The evidence supports mimeo as a compact, inspectable reference
on a person, not as a demonstrated transfer of their judgment."

Method: the tool compiles a named person's public corpus into
SKILL.md, quotes checked against the cache, attested not verified.
One agent claude-sonnet-5, 4 main profiles, conditions no skill,
one-line persona, from-memory profile, mimeo, in E4 and E6 BM25.
Four LLM judges, a result settled only with panel agreement.

Denominators: E1 gallery 22 experts, 8 builds, the quote filter
rejected 41/311 spans, 13.2 percent. E3 ablation of 3 experts,
without the filter 2/36 invented quotes. E4 40 questions, mimeo 20/20
single-record, closed-book at most 10/20, BM25 15-17/20,
the distillation advantage unresolved. Personas without sources
named an undocumented position in 1-4/20, no skill and mimeo
0/20, the contrast itself non-significant. Correction note 2026-12-29
round 9 in place: the former non-significance of this contrast is
withdrawn and is not a result, because this note cites no test,
level, unit entering a test or comparison family for the range
1-4/20 against 0/20. The range numbers alone remain. E5 6 prompts, each
persona recognisable, the sourced profile no more than
from memory. E5b task material lowered identification by 18-23
points. E2 coverage 94-97 percent and E6 94-100 percent, a ceiling,
judgment transfer unresolved, not negative. The agent itself
opened the skill in 5/16 runs.

Limitations: E4 partly circular, the key from the treatment corpus;
one model and harness; no human experts; judges
unstable, two preferred the stereotype; the person's consent
and the correction mechanism unresolved, Appendix G; a homonym
in the gallery, a record of a different person with the same surname.

Allowed to cite: the distinction of knowledge access, recognisable
persona and judgment transfer; correction note 2026-12-29
round 12 in place: the former permission to cite that the
corpus limits inventing positions is withdrawn, because the
range 1 to 4 of 20 stands here with no unit, test, level or
comparison family and the no-skill condition was also at
zero, so grounding remains inconclusive; cite only those
range numbers with those gaps named; a recognisable voice does not
prove method transfer. Correction note 2026-12-29 round 11: the
former permission to cite a retrieval share of the gain is
withdrawn and is not a result. No numbers for a retrieval
contrast are cited in the manuscript, the reported BM25 range
of 15 to 17 of 20 carries no unit or selection rule here, the
answer key is partly from the same corpus, and the advantage
of distillation over retrieval stays unresolved, so grounding
remains inconclusive and no share, most or otherwise, may be
cited from this record.
Not allowed: that mimeo transfers judgment or that transfer does not
exist, that the file beats retrieval, that quotes are verified.
Verdict: the closest operationalisation of research-first and an honest
boundary result. Correction note 2026-12-29 round 12: the
former evidence against theatre wording is withdrawn for
the same reason; for the article this is a boundary record
with grounding inconclusive, not evidence against theatre
and not for an expert clone.

## 3. 2611.16694v1 Tang and Lin, Expert Disagreement

Load-bearing claim, Abstract, 28-word quote:
"Across five models and 1,989 evidence-grounded decisions in
medicine, science, and law, no model clears this bar under
expert disagreement, and accuracy falls by up to 16.1 points."

Method: 1989 binary items, Medicine 890, Science 299, Law
800, 5 main models, paired branches at fixed evidence,
an opponent without new facts. Estimands separate the number
of revisions from the accuracy cost. Selectivity threshold b/h greater than
a/(1-a).

Result: dissent under an expert label lowers accuracy by 1.9 to
16.1 points depending on the model. The label alone in a clean test
of an identical argument, N=249 per model, raises revision
by 4.42 to 5.62 points in three proprietary models, the accuracy
cost interval-significant only for GPT-4o-mini. Correction note
2026-12-29 round 9 in place: the former interval significance of
the accuracy cost is withdrawn and is not a result, because this
note cites no interval value, level, test or comparison family.
The revision direction with the numbers above remains, with no
significance claim for the cost. Gemini
2.0 Flash goes the other way, Claude-Opus-4.8 in a smaller
pool exceeds the threshold.

Limitations: PARTIAL reading status; the main protocol
with filler does not isolate the label; one draw at
temperature 0.7; items clustered in documents; exploration
without correction; no preregistration in the part read;
the evidence gate in the prompt is not a proven mitigation.

Allowed to cite: the audit method and the main result with full scope,
the label effect from the clean test. Not allowed: that the label costs
16.1 points, that models generally yield to prestige, the gate as
a defence. Verdict: high quality for a preprint, a direct
lesson for querying subagents: revision after dissent requires
evidence, not a label.

## 4. 2605.29420v1 Xiao et al., Persona Prompting Help

Load-bearing claim, Abstract: "role prompting systematically increases
expertise depth while reducing clarity". Conclusion: persona
mainly changes answer characteristics, does not broadly improve
capability.

Method: 1140 synthetic questions, 38 roles, 6 domains, 4 conditions,
GPT-4o mini generation, blind judge Claude Haiku 4.5, 6 metrics.
Unlabelled pairs in the record read here, with no condition
named for either value in a pair, correction note 2026-12-29
after round 14: depth 3.638 and 3.923, clarity 4.896 and
4.550, aggregate 4.390 and 4.382. Correction note 2026-12-29
round 9 in place: the former assignment of these pairs to
hybrid retrieval and every depth or clarity direction from
these pairs are withdrawn, because the record read here does not name which
condition each value in the pairs belongs to. The pairs remain as
numbers with no condition labels, no depth direction, no clarity
direction and no aggregate direction. The abstract sentence above
remains an abstract claim with attribution, not a direction earned
by these pairs. Correction note 2026-12-29 round 8 in place: the former p_adj 1.0 in this note is withdrawn as
a result and is not cited, because this package shows no comparison
family composition, test or level behind that adjusted value; an
adjusted value with no family shown is decoration, not a result, and
there is no equivalence test for the aggregate pair in the record
read here.

Limitations: synthetic benchmark; one generator and judge
without human calibration; depth is the judge's perception; accuracy
without a truth key; length confound; no prompts, code
and intervals; the question type denominator does not close by 6;
suspicious citations in section I; aggregate irreproducible.

Allowed to cite narrowly, correction note 2026-12-29 round 9 in
place: the former permission to cite that a role buys an
appearance of depth at the price of clarity and that the aggregate
hides a metric trade is withdrawn, because the number pairs above
carry no condition labels in the record read here. Cite only the
unlabelled pairs, the abstract claim attributed to the abstract,
and the limitations below. Not allowed: competence improvement,
safety, equivalence, generalisation to other models.
Verdict: conditional reference value, general evidence no.

## 5. 2611.15363v1 Xia, Agreement Is Not Assurance

Load-bearing claim, Section X, 19-word quote:
"Agreement between an agent and its checker is assurance only
when the checker can see something the agent cannot."

Method: simulated IEEE 123-bus, hidden OpenDSS truth,
WLS estimator, DER telemetry corruption, EIV gate on an independent
AMI channel, cases deliberately within 1 percent of the voltage limit.

Result: Twin+BDD approved 95 percent of dangerous ones under FDI
cloud, n_unsafe 147, EIV-LaR 3.1 percent at the cost of 22 percent
false rejections. At matched false rejections down-weighted
AMI-WLS closed the gap to 2.1 points with an interval through zero.
Adaptive attack after the fix still let through 20 percent.
Phase-label errors the weakest point, EIV-LaR 12 percent.
E3 a mandatory checker did not detectably reduce violations,
null at small N.

Limitations: supplement unread; one feeder and estimator;
no code in the checked scope; distribution at the limit without a base
rate; AMI independence is a threat model assumption; LLM
one model family, 150 cases.

Allowed to cite: the gate evidence independence principle and numbers
in the full testbed scope, a design analogy marked as
an analogy. Not allowed: grid safety, 3.1 percent
in reality, that a mandatory gate does not work.
Verdict: a solid honest preprint about a narrow problem, an argument
for evidence independence, not for the heading.

## 6. 2608.18167v1 Qiu and Gill, Adversarial Review

Authors' claim, Section 8: "AR achieves the highest measured
score among the methods we test on all three benchmarks".
Reading shows that these are three variants, not one protocol:
naive AR wins LiveCodeBench 87 percent on 105 tasks
and SWE-bench Verified 75.2 percent on 500, but on SWE-PRBench
it is last, F1 0.457 on 100 PR; it wins only as the text
constraint variant, F1 0.533, after prompt iteration on the same set.

Method: main agent, reviewer, critic, artifact frozen
in the inner loop, typed dissent with a code quote in the variant.
All roles Claude Sonnet 4.5, judge GPT-5.2 kappa 0.75.
Cost about 4.5x Zero-shot tokens on SWE-bench Verified.

Limitations: no intervals and repeats; iteration on the test
without held-out; no cause isolation, planning and compute
confounded; one model in all roles; false
consensus without frequency, two cases; contradiction of MARS numbers
between section 3.4 and Table 1; no implementation code.

Allowed to cite: separate variant results with denominators, two
false consensus cases as a qualitative observation, cost.
Not allowed: one protocol winning everywhere, reliable
false consensus repair, cheapness. Verdict: design inspiration
of typed dissent with evidence, not proof of superiority.
Correction note 2026-12-29 round 11: the former unqualified
comparison that Gniewka's gate is epistemically stronger is
withdrawn and is not a result. A denominator makes the gate
record inspectable, which is the narrower claim the manuscript
carries. Gate effectiveness is unmeasured, causality is
unproven, typed dissent has no status in the claim ledger, and
no comparison against adversarial review or any other protocol
is earned by this record.

## Claim ledger C1-C12 after reading

| ID | Status before | Status after reading 6 works | Basis |
|----|--------------|---------------------------|----------|
| C1 definition | ASSUMED | ASSUMED, no change | A definition is not proven by reading |
PRISM provenance note 2026-12-29: PRISM arXiv:2603.18507v1 has no entry in these reading notes before this note. MMLU numbers stand in the outline without condition labels. Condition labels are absent from the outline and from these notes, they are not recorded as unreconciled in the notes. Cite the direction, alignment grows and accuracy falls, only at the level of the source title and abstract, with no number and no attribution to a condition, until a return to the source with model, set and condition at each number. The slogan persona gives form, research gives content is a working hypothesis untested as a whole, with no direct test of the slogan. Correction note 2026-12-29 round 9, the Hu exception: the PRISM main text is not read in the package record, so citing the direction from the title and abstract is a named exception to the rule of reading the main text before load-bearing citation, not compliance with it, and it carries no number, no moderators and no conclusion needing the main text. The gap must stand at the point of citation and in the article abstract, the research record does not raise it.

| C2 persona theatre | ASSUMED | mixed, non-comparative conditional form, correction note 2026-12-29, former PARTIAL record, directional support | 2512.05858 label without gain, 2605.29420 appearance of depth withdrawn as directional support by correction note 2026-12-29 round 9, pairs with no condition labels, 2611.16694 label prestige; no direct measurement of stereotype against practice |
| C3 grounding improves against a label | exploratory pilot evidence only, grounding inconclusive, correction note 2026-12-29, former MEASURED record downgraded to the manuscript ledger | exploratory pilot evidence only, grounding inconclusive, correction note 2026-12-29, former MEASURED record downgraded to the manuscript ledger, correction note 2026-12-29 round 12: the former partial external support record is withdrawn, grounding inconclusive | mimeo range 1 to 4 of 20 against 0 of 20 with no unit, test, level or comparison family and no-skill also at zero, former limits wording withdrawn by correction note 2026-12-29 round 12, retrieval share withdrawn by correction note 2026-12-29 round 11 with no unit or selection rule for the 15 to 17 of 20 range and the distillation advantage unresolved, transfer unresolved |
| C4 method against generic specificity, unseparated in the pilot, every share-of-gain claim withdrawn including a weaker share, correction note 2026-12-29, former most-of-the-gain record superseded | share claim withdrawn, former CONTRADICTED and PARTIAL record superseded | no surviving share status | None of the 6 works tests the ACTIVATION against GENERIC_SPECIFIC contrast |
| C5 held after reported FAIL audits | held after reported FAIL audits in 3 cases, none a recorded verdict under the current canon, effectiveness unmeasured, correction note 2026-12-29, former MEASURED record downgraded to the manuscript ledger | held after reported FAIL audits in 3 cases, none a recorded verdict under the current canon, effectiveness unmeasured, correction note 2026-12-29, former MEASURED record downgraded to the manuscript ledger, external analogy | 2611.15363 evidence independence, 2608.18167 false consensus; neither measures Paulina's gate |
| C6 decoration without enforcement | design risk, no own keyword-gate case claimed, correction note 2026-12-29, former MEASURED record downgraded to the manuscript ledger | design risk, no own keyword-gate case claimed, correction note 2026-12-29, former MEASURED record downgraded to the manuscript ledger | mimeo self-assessment checklist, AR false consensus, Xia agreement without independence |
| C7 agreement is not evidence | shown wanting in a simulated testbed, transfer an analogy and a hypothesis, correction note 2026-12-29, former MEASURED record downgraded to the manuscript ledger | shown wanting in a simulated testbed, transfer an analogy and a hypothesis, correction note 2026-12-29, former MEASURED record downgraded to the manuscript ledger | mimeo judges unstable, AR one role model, Xia shared contaminated evidence |
| C8 null as equivalence error | an error with named instances, correction note 2026-12-29, former MEASURED record downgraded to the manuscript ledger | an error with named instances, correction note 2026-12-29, former MEASURED record downgraded to the manuscript ledger | 2512.05858 null without a margin, 2605.29420 former p_adj 1.0 withdrawn by correction note 2026-12-29 round 8 with no comparison family, test or level shown in this package and not cited as a result, mimeo TOST at a ceiling named honestly |
| C9 cost | unmeasured, no cost test, correction note 2026-12-29 | former INCONCLUSIVE record, partial data | AR 4.5x tokens, Xia 22 percent false rejections, mimeo judging cost; still no article account |
| C10 ceremony excess T0-T1 | ASSUMED | ASSUMED | Reading does not test risk levels |
| C11 act-as offers sell persona-first, intention label removed by correction note 2026-12-29 | NOT_FOUND_WITHIN_SCOPE | NOT_FOUND_WITHIN_SCOPE | No work studies the act-as offer market, the gap stands |
| C12 self-reference does not prove | CONTRADICTED as evidence | no change | Reading does not change this |

Conclusion for the article, correction note 2026-12-29 round 8 in
place, superseding the former conclusion in this paragraph: the
literature does not support persona theatre as a mechanism of an
empty label, prestige and appearance of depth. It marks places where
that open question would need testing, with no operational boundary
for an empty label and no loss condition for the question as a whole
established here, exactly as the manuscript states. The independent
evidence gate stands as a principle of this article, not as a
mechanism the literature measured. It does not yet support the claim
that grounding in surnames transfers judgment or that the research-first
method as a whole changes the result. That remains for own
measurement and the research plan falsifier sentences, three dated sentences about 3 of Q0 to Q6, 0 decision rules among the three with no falsifier there for Q0, Q5 or Q6 and an undefined interval, correction note 2026-12-29.

---

[Back to the research index](README.md#english)
