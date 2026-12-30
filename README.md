<div align="center">

<img src="assets/logo-antydizajn.svg" alt="ANTYDIZAJN - Paulina Janowska" width="320">

# Research-first

**Paulina Janowska and Gniewka (AI agent), together.**

A working article in English and Polish, with the research and
gate records listed below.

[![Version 2026-12-29](https://img.shields.io/badge/version-2026--12--29-black?style=flat-square)](#status)
[![License all rights reserved](https://img.shields.io/badge/license-all_rights_reserved-black?style=flat-square)](#license)

Research-first is an ordering rule for agent work: name who
does this work, what they made, what they got wrong and what
numbers their work produced, before writing. A persona label
such as "marketing specialist" supplies none of that. This
package holds the article in English and Polish, the research
record and the gate record, with the open questions stated
before the evidence.

**English** · [Polski](README.pl.md) ·
[Paper EN](paper/manuscript.md) · [Paper PL](paper/manuscript-pl.md) ·
[The problem](#the-problem) · [How it works](#how-it-works) ·
[Evidence](#evidence-with-denominators) · [Status](#status)

</div>

---

## Status

Status as of 2026-12-29, for the version packaged here: a working
manuscript, with no journal submission and no deposit claimed for
it. Paulina Janowska and Gniewka are the authors of the article,
together, in both languages.

The gate record is in `gate/`; [`MANIFEST.sha256`](MANIFEST.sha256)
lists every other file hash as packaged, and historical verdicts
cover those exact hashes.

---

## The problem

Picture a founder at 23:40, asking for a launch plan with a prompt
that opens "you are a marketing specialist". Fluent text comes
back, channels and all, while the customer stays unnamed, the
failed launch stays unmentioned and no number from her own shop
appears anywhere. The scene is invented, a variant of the opening
scene in the manuscript, and the missing parts are exactly the
work the label was supposed to supply.

Paulina Janowska named this pattern persona theatre: in her
definition the label is a costume with no actor inside it. The
market sample below gives the pattern a denominator. Of 12 sampled
pages, 11 opened whole and 1 returned metadata only, and
classification covered 7 pages opened whole, among them 5 paid
offers and 2 advice pages. The metadata-only page carried a price
in its metadata and stayed outside the classification, so it is
counted separately, not folded into the classified offers.

Research-first reverses the order of work. The agent first names
who does this work, what those people made and what they got
wrong, and records the numbers their work produced. Writing comes
after that, and its job is to report the research, including the
places where the evidence runs out.

Evidence therefore stands before the claim, and it has to be able
to stop a claim before deposit. That is the rule the article
proposes, stated as a rule, not as a measured guarantee,
because our own record contains the failure mode. Claims reached
prose stronger than the evidence allowed. In the pilot case the
audit summary reports 51 of 51 planned attacks executed [Record](paper/manuscript.md#L437)
and a FAIL verdict with deposit held.
The frozen plan and gate ledger for that audit are absent from
this package, so the case illustrates the stopping mechanism as
a reported event, at the strength the record can carry.

---

## Persona theatre

The article keeps a weaker, conditional claim, and states its
status plainly: the slogan "persona gives form, research gives
content" is a working hypothesis, untested as a whole. Persona
prompting can trade one judged surface quality against another,
and the studies read here count only weakly against the claim
that it is empty in every case. Three refusals stand together:
no direct test of the slogan, no cited study comparing
research-first against persona prompting on content accuracy
directly, with parts tested separately below, and no measured
counterexample claimed where only direction and an unresolved
prompt identity are in hand.

The main question, Q0, is wider than the slogan. It compares whole
orderings: does research-first, with a gate that has consequences,
change work outcomes against persona-first and prose-first
orderings, or does it change only the language of reporting?
Open question Q0a asks about the activation package against
generic specificity, and about grounding against method-only.
Generic specificity means equally specific instructions with
no named person, artefact or method; activation means the
full grounded condition, role, named person, artefacts and
method together; method-only means the method instructions
without the person and artefacts. It is
an incomplete proposal, with no operational threshold or decision
rule stated. No contrast in
Q0a isolates reading sources from the rest of the package.
An answer to Q0a alone would leave Q0 itself open.

| Failure | What the record shows |
|---|---|
| Expert persona labels, neighbouring test, result | In the 498-question test, no reliable factual accuracy gain on difficult factual questions of the kind tested, and no empty-label boundary is established in the article for that prompt to meet [evidence](paper/manuscript.md#L207) |
| Expert persona labels, neighbouring test, design | Six models, 498 multiple-choice questions, 198 from GPQA Diamond and 300 from an MMLU-Pro subset, twelve conditions in total, nine prompts per benchmark, 25 trials per question and condition, question as inference unit [evidence](paper/manuscript.md#L207) |
| Role prompting, result | Hybrid retrieval contrast only: judged depth reported from 3.638 to 3.923, judged clarity from 4.896 to 4.550, aggregate from 4.390 to 4.382, comparator condition unnamed in the package record [evidence](paper/manuscript.md#L232) |
| Role prompting, design | 1140 synthetic questions, 38 roles, six domains, four conditions, six metrics, one generator and one judge without human calibration [evidence](paper/manuscript.md#L230) |
| Undocumented positions | Personas without sources named undocumented positions in a reported range of 1 to 4 of 20 cases, unit behind the range unrecorded in this package [evidence](paper/manuscript.md#L308) |
| Undocumented positions, comparison | The no-skill condition and mimeo, a tool that compiles a named person's public corpus into agent skills, named 0 of 20, contrast not significant, retrieval recovery not numbered in the package record [evidence](paper/manuscript.md#L309) |
| Act-as products, sample | 11 of 12 pages opened whole, 1 page metadata only, classification covers 7 pages opened whole under the stated rule: persona-first outright when the main mechanism is sold or recommended, borderline when persona is one element of a broader course, framework or syntax example [evidence](paper/manuscript.md#L269) |
| Act-as products, counts | Persona-first outright 4/7, borderline 3/7, expert claim with no persona measurement 5/7, persona outcome measurement shown on the page 0/7; among the 7, 5 paid offers and 2 advice pages; counting the counterexample course as an eighth page gives 4/8, 3/8 and 1/8 [evidence](paper/manuscript.md#L269) |
| Volume as evidence | Source count, URL count and agent agreement raise a claim only with independence and quality behind them |

The 12 sampled pages came from 38 triage records returned by
8 queries [Evidence](paper/manuscript.md#L249), and the sample
is purposive, so it speaks about existence inside the sample,
not about the size of a market. The article maps
the units behind those denominators. A table of 10 rows holds
the 7 classified offer and advice pages, the metadata-only page,
a GitHub profile and an article exposing the scheme. A university
page and a counterexample course stand outside the table. That
is how 12 sampled pages, 10 table rows, 7 pages classified whole
and 5 paid offers among them fit together. A later identity
check covered the 10 table rows. It verified legal identity
independently for 0 of them [Evidence](paper/manuscript.md#L285),
so brand, page claim, URL and retrieval date form the citation
unit.

Seller and brand names stay only inside the research records,
as labels claimed on the offer pages themselves. That is the
provenance: page claim plus URL plus retrieval date, with
legal identity verified independently for 0 of 10 rows, 5 rows
naming a person and 1 hard homonym among those 5. A name in
those records asserts no legal identity, affiliation, track
record or intent, and the article names no seller. Removing
the labels would break the citation unit and make the sample
uncheckable; keeping them under this scope is the disclosure
decision recorded here.

Seller intent, market scale and the question whether persona
prompting sometimes helps content all stay outside what this
sample can settle, and the article leaves them there.

---

## How it works

Research-first is an ordering rule in five steps, and the prose
sits inside the ordering, not after it. The claim ledger
and the measurement plan come before writing, the written draft
is the artefact the gate then attacks, and the deposit decision
comes separately, after the gate verdict.

```text
1 QUESTION, CRITERIA, INCOMPLETE OPEN QUESTIONS
  -> 2 PRIMARY SOURCES BEFORE LOAD-BEARING CITATION, STATUS PER SOURCE
  -> 3 CLAIM LEDGER BEFORE PROSE
  -> 4 MEASUREMENT: INFERENCE UNIT, INTERVALS, COMPARISON FAMILY
  -> PROSE DRAFT, the artefact to be attacked
  -> 5 ADVERSARIAL GATE: FROZEN PLAN, DENOMINATOR, VERDICT
then DEPOSIT DECISION, separately, after the gate
```

Step 5 attacks the exact draft, with reviewers who did not write
it, a plan frozen before the attacks and executed attacks reported
over planned attacks. A FAIL verdict holds deposit until the
claim is repaired or weakened, the new version gets a new hash,
and a fresh attack covers the mandatory classes on that hash.

Three failures stay apart throughout the article, because they
have different remedies. A label can fail to add competence. Form
can improve while content stands still. A check can exist on
paper and stop nothing in practice. The gate is aimed at the
third failure, grounding roles in named people and artefacts at
the first, and for the second the rule simply refuses to count
form as content. Aim, in each case, is design intent, and the
article keeps it in a separate column from measured effect.

A null result without an equivalence margin or a power analysis
is a non-detection inside its stated scope, and the scope has to
travel with it. Read that way it leaves both absence of effect
and equivalence undecided, which is the honest reading. A log,
likewise, earns the name preregistration only when it was frozen
before the data, and agreement between agents of one model counts
as one line of evidence, not several.

Q0, the whole-ordering question from the persona section, is
stated before the evidence as an open question, with four incomplete sub-questions [Evidence](paper/manuscript.md#L111).
They state no operational thresholds,
margins, sample sizes or decision zones, so they are not
falsifiers with decision rules. A negative answer under a future
complete design, frozen before data, would count as a result of
the study rather than as a failure to produce one.

---

## Evidence with denominators

What the method is worth has to come from the evidence further
down, where the numbers keep their denominators. The numbers below come from the records in `research/` and
`gate/`. Each row links into the paragraph that carries its
numbers, at a line holding at least one of them. Each number is
stated only in the scope of that paragraph, with missing
denominators named where the record has none to give.

| Evidence | Denominator and result |
|---|---|
| arXiv selection | Thematic search: 10 queries, 136 triage records, 30 selected, 30 of 30 identifiers verified [evidence](research/arxiv-list-en.md#L23) |
| arXiv name query | 1 query among the 10 thematic queries, 104 results, 15 inspected in triage inside the 136, 89 not inspected, none of the 15 named this method [evidence](paper/manuscript.md#L688) |
| Reading | Main text whole 26 of 30, partial 4 of 30, appendix or supplement gaps for 12 of 30, partial bibliography for 2 of 30, figures as captions for 3 of 30, union of any named gap 19 of 30 in that table [evidence](paper/manuscript.md#L844) [evidence](paper/manuscript.md#L845) [evidence](paper/manuscript.md#L848) |
| Cited in the paper, reading | 7 preprints: main text read whole for 6, covered in a disjoint split pass at 4216 of 4216 lines by two readers for Kassis, Hu read whole at 1258 of 1258 lines and cited at title and abstract level only for absent condition labels [evidence](paper/manuscript.md#L838) |
| Cited in the paper, gaps | 5 cited items carrying reading or citation-scope gaps, 6 gap instances in all, 0 demonstrated peer review in the material read [evidence](paper/manuscript.md#L851) [evidence](paper/manuscript.md#L720) |
| Act-as market sample | 8 queries, 38 triage records, 12 pages sampled, 11 opened whole, 1 metadata only, classification of 7 whole pages: persona-first outright 4/7, borderline 3/7 [evidence](paper/manuscript.md#L269) |
| Own priming pilot, values | Experiment 6 audit values: activation against generic specificity +0.46 points as a difference of means, with no interval or test in the audit record; method-only against generic specificity +0.29, interval [-0.19, +0.75] [evidence](paper/manuscript.md#L395) [evidence](paper/manuscript.md#L391) |
| Own priming pilot, status, exploratory, FAIL | Unit 24 briefs; earlier +0.48 and Holm values withdrawn, no adjusted values reported [evidence](paper/manuscript.md#L337) |
| Own artefact, priming pilot | 51 of 51 planned attacks reported executed in its audit, reported FAIL verdict, frozen plan and gate ledger not in this package, canon version unnamed at the verdict, deposit held [evidence](paper/manuscript.md#L437) |
| Own artefact, born-rule selectors | Artefact the record calls born selectors: 44 reported attacks, FAIL verdict, planned denominator, frozen plan and artefact hash not recorded, submission, publication and promotion held [evidence](paper/manuscript.md#L496) |
| Own artefact, Ramsey bounds | Artefact the record calls Ramsey v2: 32 reported attacks, FAIL verdict, same missing denominator record, new deposit, publication and promotion held [evidence](paper/manuscript.md#L501) |
| Manuscript gate | Gate record with attack plans, denominators and verdicts per round, historical verdicts covering the exact hashes recorded there [gate index](gate/README.md) |
| Cost, unmeasured | Claim C9, that the ordering is worth its cost, is unmeasured, with no cost test run [evidence](research/tranche-b-market-cost-en.md#L92) |
| Cost, receipt snapshot | Snapshot 2026-12-29 19:08 CET: 0/43 counted ledger entries with money, token or tool-call receipts, over mixed event types, eligible subset among the 43 unrecorded, so no eligible denominator and no rate [evidence](research/tranche-b-market-cost-en.md#L85) |
| Cost, attack proxy, counts | Frozen at manuscript round 15 on 2026-12-29, rounds 14 and 15 recorded at 19:14 CET: outline 7 rounds, 63/63 reported executed; earlier manuscript 15 rounds, 123/135 reported executed [evidence](paper/manuscript.md#L623) |
| Cost, attack proxy, wider counter | Wider procedure counter of 494 attack instances documented numerically, extended from the 19:08 CET cost snapshot, where the manuscript component stood at 105 through round 13, by the 18 attacks of rounds 14 and 15, with 196 under direct ledger coverage, 63 plus 123 plus 10 [evidence](paper/manuscript.md#L629) |
| Cost, conclusion | The 494-instance proxy is not a price [evidence](paper/manuscript.md#L629) |

The pilot intervals above are the audit intervals as reported.
No adjusted values are reported for the pilot. Earlier documents
carried Holm families of six and eight contrasts. A recomputation
after the results were seen carried nine. The composition and
raw values of every one of those families are not recorded, so
adjusted values from them are withdrawn rather than
used. The authoritative version of the experiment 6 data is
likewise unresolved, and the estimator and judge aggregation
behind the audit intervals are not deposited.

Activation means the full grounded condition in the pilot, role,
named person, their artefacts and method instructions together.
Generic specificity is equally specific instruction with no named
person, artefact or method. Activation against generic
specificity therefore tests the whole package, method included.
The contrast that isolates grounding is activation against
method-only, the same method instructions without the named
person and artefacts.

Reviewers are counted as one line of evidence, because the
package record carries no roster of reviewers with model
identifiers. Agreement is therefore treated as independence of
transcript, not independence of model, as a caution and not a
recorded fact.

From these experiment 6 point estimates [Evidence](paper/manuscript.md#L395), the article draws no claim
about any share of a gain, and the manuscript reports no
interval for such a share. The pilot keeps
its FAIL verdict in the text, next to its numbers.

---

## Verify the package

[`MANIFEST.sha256`](MANIFEST.sha256) in this package lists every
file except the manifest itself. The package includes
`.gitattributes`, which pins LF line endings, and in an export
without that file LF endings are the ones to use, because CRLF
changes file bytes and the check then fails on line endings
rather than on content. From a checkout on GNU/Linux:

```bash
sha256sum -c MANIFEST.sha256
```

Stock macOS ships without GNU coreutils, so the same check there
runs through the system tool:

```bash
shasum -a 256 -c MANIFEST.sha256
```

A clean check shows internal consistency with that manifest. The
truth of the claims inside the files needs the evidence sections,
and publication of the hashes needs an anchor outside the
package, since a file and its manifest entry can be replaced
together.

Gate ledgers in `gate/` record attack plans, denominators and
verdicts per round, and historical verdicts cover the exact
hashes recorded in those ledgers. The gate index names the ledger
gaps in one place, incomplete completeness records for all 3 ledgers among
them, together with missing frozen-plan fields and bare per-attack
verdicts. See
[`gate/README.md`](gate/README.md). The ledgers are evidence with
gaps, and the article treats them that way.

---

## Package scope

This package contains the included research record, listed
exactly below and in the repository map, and included means those
files and no more. Earlier attack plans beyond those listed,
manuscript backups, other working files outside this package and
files that existed in this repository before the 2026-12-29
package stay outside it and outside its claims.

Bilingual scope, exactly: the article pair and the README pair,
plus four index files in three directories. Research pairs and
gate pairs are listed in the table. The Polish pairs of the gate
ledgers carry every field of every entry in the same order, with
Polish field names, while quoted evidence stays in the language
of the artefact it quotes. The logo file is an SVG wrapper with
an embedded JPEG and the manifest is hashes, so neither carries
a language claim.

| Part | Files | Languages |
|---|---:|---|
| Root: both READMEs, `CITATION.cff`, `LICENSE.md`, `MANIFEST.sha256`, `.gitattributes` | 6 | EN and PL, plus LF pin |
| `assets/`: logo | 1 | no language claim |
| `paper/`: index, English manuscript, Polish manuscript | 3 | EN and PL |
| `research/`: index, 17 Polish originals, 17 English files with `-en.md` | 35 | PL original, EN pair |
| `gate/`: 2 indexes (`README.md`, `README.pl.md`), 6 English originals, 6 Polish files with `-pl.md` | 14 | EN original, PL pair |
| Total | 59 | EN and PL |

Indexes: [Paper](paper/README.md) · [Research](research/README.md) ·
[Gate](gate/README.md) · [Gate PL](gate/README.pl.md) ·
[Citation](CITATION.cff). The research index lists every language
pair by name. See
[`research/README.md`](research/README.md). The gate indexes do
the same in [`gate/README.md`](gate/README.md) and
[`gate/README.pl.md`](gate/README.pl.md). The paper index
is [`paper/README.md`](paper/README.md).

Start with the definition in
[`research/research-first-definition.md`](research/research-first-definition.md)
or its English pair,
[`research/research-first-definition-en.md`](research/research-first-definition-en.md).
Questions and claims sit in
[`research/research-plan-and-claim-ledger.md`](research/research-plan-and-claim-ledger.md)
and
[`research/research-plan-and-claim-ledger-en.md`](research/research-plan-and-claim-ledger-en.md).

---

## What remains open

Whether research-first works, as a whole ordering against
persona-first and prose-first alternatives, is the open question.
Whether the ordering improves outcomes is still open, and its
cost is unmeasured. Those questions are incomplete proposals,
with no operational thresholds stated for them yet, and they are
not falsifiers with decision rules.
The incomplete sub-questions state no operational thresholds or
decision rules, so they do not yet answer it. The same goes for
the parts:
whether grounding a role in named people transfers their
judgment, whether a gate stops errors the authors would have
missed anyway, and whether the ordering is worth its cost at a
stated risk level. Seven cited preprints leave the persona
literature largely unsettled, a purposive market sample leaves
the market unmeasured, and agreement among reviewers counted as one
line remains one line of evidence, with their model composition
unrecorded in this package. A gate verdict on a manuscript
hash, finally, certifies the record of attacks on those bytes,
and the claims inside still stand or fall on their evidence.

Closing those questions takes fresh-task measurement against
generic specificity, audit in use with an opportunity denominator,
and cost receipts. In the 19:08 CET snapshot named above,
0/43 counted entries carried such receipts [Evidence](research/tranche-b-market-cost-en.md#L85)
in any category, over mixed event types with the eligible
subset unrecorded, so that count is no rate. That snapshot
counted 7 outline, 12 priming and 24 manuscript entries, and
the priming ledger itself sits outside this package.

---

## Repository map

<details>
<summary>Repository map, 59 files</summary>

```text
research-first/
├── .gitattributes
├── README.md
├── README.pl.md
├── CITATION.cff
├── LICENSE.md
├── MANIFEST.sha256
├── assets/  # 1 file
│   └── logo-antydizajn.svg
├── paper/  # 3 files
│   ├── README.md
│   ├── manuscript-pl.md
│   └── manuscript.md
├── research/  # 35 files
│   ├── README.md
│   ├── article-outline-en.md
│   ├── article-outline.md
│   ├── article-research-continuation-en.md
│   ├── article-research-continuation.md
│   ├── arxiv-list-en.md
│   ├── arxiv-list.md
│   ├── arxiv-reading-notes-en.md
│   ├── arxiv-reading-notes.md
│   ├── audit-gaps-en.md
│   ├── audit-gaps.md
│   ├── born-ramsey-audits-en.md
│   ├── born-ramsey-audits.md
│   ├── four-hour-writing-mission-en.md
│   ├── four-hour-writing-mission.md
│   ├── mission-final-report-en.md
│   ├── mission-final-report.md
│   ├── outline-gate-report-en.md
│   ├── outline-gate-report.md
│   ├── priming-audit-en.md
│   ├── priming-audit.md
│   ├── persona-first-market-sample-en.md
│   ├── persona-first-market-sample.md
│   ├── research-first-definition-en.md
│   ├── research-first-definition.md
│   ├── research-plan-and-claim-ledger-en.md
│   ├── research-plan-and-claim-ledger.md
│   ├── tranche-a-reading-en.md
│   ├── tranche-a-reading.md
│   ├── tranche-b-market-cost-en.md
│   ├── tranche-b-market-cost.md
│   ├── tranche-c-deepening-en.md
│   ├── tranche-c-deepening.md
│   ├── tranche-d-polish-deposit-en.md
│   └── tranche-d-polish-deposit.md
└── gate/  # 14 files
    ├── README.md
    ├── README.pl.md
    ├── manuscript-attack-plan-round22-pl.md
    ├── manuscript-attack-plan-round22.md
    ├── manuscript-gate-ledger-pl.md
    ├── manuscript-gate-ledger.jsonl
    ├── manuscript-pl-attack-plan-round1-pl.md
    ├── manuscript-pl-attack-plan-round1.md
    ├── manuscript-pl-attack-plan-round3-pl.md
    ├── manuscript-pl-attack-plan-round3.md
    ├── manuscript-pl-gate-ledger-pl.md
    ├── manuscript-pl-gate-ledger.jsonl
    ├── outline-gate-ledger-pl.md
    └── outline-gate-ledger.jsonl
```

</details>

Files that existed in this repository before the 2026-12-29
package are outside this package. They are also outside the
manifest.

---

## Authors

**Paulina Janowska and Gniewka, together.** Paulina decided the
authorship of this work on 2026-12-29, in the words "Paulina
i Gniewka razem", Polish for Paulina and Gniewka together, and
that decision, as cited in the package, covers the article.

Gniewka is an AI agent, and the disclosure of her involvement
covers the whole package: article, both READMEs, indexes,
metadata in [`CITATION.cff`](CITATION.cff), and the research and
gate records. Hermes and subagents contributed reviews and
records, and those contributions are named as contributions.
Authorship of the article stays Paulina and Gniewka, together.
No decision cited in this package extends that joint authorship
to every research record, gate record or the logo, so this README
makes no such claim for them.

Paulina Janowska here is the ANTYDIZAJN artist and researcher in
Poznań, Poland. She publishes as `antydizajn` on GitHub. Gniewka
here is the AI co-author of the article.

"Hermes" in `research/` names a second, separately running agent
instance. It contributed reviews and inventory counts. The name
is a working name in the record. The research record resolves
its model identity for that contribution: the runtime was a
free model while the configuration named a different model,
the divergence was reported in every substantive reply, and
the contribution is cited as a session on the free runtime
model, not as the configured model. Provider and model names
are removed from this package surface, so no name here
identifies the provider. Whether reviews contributed by
Hermes sit inside the gate record is unresolved here. Model
and vendor names that remain in the article and the research
records name the generators, judges and guidance sources of
cited studies and sampled pages. They stay as provenance of
those numbers and claims, not as our provider, and removing
them would hide which systems produced the cited values.

"Research-first" names the ordering rule defined in the research
record. One arXiv name query was searched, with the scope in
the evidence table above, and prior work outside that searched
scope stays unclaimed either way.

---

## License

All rights reserved. The article is Paulina Janowska and Gniewka,
together, and no open license is granted for this package. See
[`LICENSE.md`](LICENSE.md) for the scope of the reservation,
including the records and the logo.
