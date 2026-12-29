<div align="center">

<img src="assets/logo-antydizajn.svg" alt="ANTYDIZAJN - Paulina Janowska" width="320">

# Research-first

**Evidence before the costume.**

[![Version](https://img.shields.io/badge/version-2026--12--29-black?style=flat-square)](paper/manuscript.md)
[![Gate EN](https://img.shields.io/badge/gate_EN-PASS_9%2F9_round_22-black?style=flat-square)](gate/manuscript-gate-ledger.jsonl)
[![Gate PL](https://img.shields.io/badge/gate_PL-PASS_9%2F9_round_3-black?style=flat-square)](gate/manuscript-pl-gate-ledger.jsonl)
[![License](https://img.shields.io/badge/license-all_rights_reserved-black?style=flat-square)](#license)

An article and its whole research record, for the moment between
**"you are a marketing specialist"** and **writing as if the label
were a competence.**

[Paper EN](paper/manuscript.md) · [Paper PL](paper/manuscript-pl.md) ·
[The problem](#the-problem) · [Persona theatre](#persona-theatre) ·
[How it works](#how-it-works) · [Evidence](#evidence-with-denominators) ·
[Limits](#what-this-does-not-prove) · [Repository map](#repository-map)

</div>

---

## Status

Working manuscript, version 2026-12-29, published here with the
research record that produced it. No journal submission and no
deposit are claimed. The article does not prove the method. It
states the method, the evidence for its parts, its cost unknown,
and the measurements that would falsify it.

| Artefact | Gate | Hash |
|---|---|---|
| [`paper/manuscript.md`](paper/manuscript.md) | PASS 9/9, round 22 | `edb0c6b1f6e733eab97646b856723fec91878bedbdfd2e11c28d6f80f92018d1` |
| [`paper/manuscript-pl.md`](paper/manuscript-pl.md) | PASS 9/9, round 3 | `ba197575ff6fb85b19c3c3fff36c59f316940de5fe1cd7f5a1595b40e919f178` |

A gate PASS covers the exact hash attacked. It is not a proof that
the method works, and the reviewers were lenses of one model:
transcript independence, not model independence.

---

## The problem

Tell a language model it is a marketing specialist, a world-class
reviewer or an expert, and it performs what it imagines such a
person does. The performance is smooth, confident and often empty,
because the label carries no person, no artefact, no method and
no error history.

Paulina Janowska named this the **theatre of persona**: a costume
with no actor inside it. The pseudo-guru market sells the costume
as a product: act-as prompts, expert personas on demand, accuracy
promised with no measurement behind the promise.

Research-first is the opposite ordering. Before the agent writes
as anyone, it establishes who actually does this work, what they
did, what they decided, what they got wrong and what numbers
their work produced. The role is grounded in real names and
actions, or it is not claimed.

> **Evidence precedes the claim, and evidence can stop the claim.**

That second clause is the method. Research that cannot stop the
prose is decoration with citations.

---

## Persona theatre

The strong form of the theatre thesis, persona prompting is empty
theatre full stop, falls on the evidence read for this article.
Persona can help form. The conditional form is the one defended
here: **persona gives form, research gives content.** A label is
not a competence, and the appearance of depth is not depth.

| Failure | What the record shows |
|---|---|
| Empty expert label | No reliable factual accuracy gain on difficult factual questions of the kind tested, six models, 498 questions |
| Role prompting | Judged depth up, clarity down, aggregate hiding the trade, 1140 questions, 38 roles |
| Prestige label in a panel | Expert label as a prestige cue lowered decision revision accuracy in the study read |
| Named-person grounding | Directional support on invented positions, key contrast not significant, transfer of judgment not demonstrated |
| Act-as products | 12 pages opened whole from 38 triage records and 8 queries, accuracy claims without measurement in the offers sampled |
| Volume as evidence | Source count, URL count and agent agreement do not raise a claim without independence and quality |

The market sample is purposive, not a census. It does not prove
market scale, seller intent, or that persona never helps.

---

## How it works

Research-first is an ordering rule with five steps. Writing comes
last and reports the research.

```text
QUESTION, CRITERIA, FALSIFIERS FROZEN
  -> PRIMARY SOURCES READ WHOLE, STATUS PER SOURCE
  -> CLAIM LEDGER BEFORE PROSE
  -> MEASUREMENT: INFERENCE UNIT, INTERVALS, FROZEN FAMILY
  -> ADVERSARIAL GATE: FROZEN PLAN, DENOMINATOR, VERDICT
  -> PROSE
  -> DEPOSIT ONLY AFTER PASS AND AUTHORSHIP DECISION
```

Three failures are kept apart throughout:

1. A label can fail to add competence.
2. Form can improve while content does not.
3. A check can exist without stopping anything.

Research-first claims to address the third directly, the first by
grounding, and the second only by refusing to count form as
content. A null result is bounded non-detection with an interval,
not absence of effect and not equivalence without a pre-stated
margin. A log is not a preregistration. Agreement between agents
of one model is not independent evidence.

The main question is Q0: does the ordering change the outcome, or
only the language of reporting? A negative answer is a result.
The falsifiers are stated before the evidence sections in the
paper, and the claim ledger says which claims are measured, which
are partial and which are assumed.

---

## Evidence with denominators

Numbers below are the record as published in `research/` and
`gate/`. Each keeps the scope that earned it.

| Evidence | Denominator and result |
|---|---|
| arXiv selection | 10 queries, 141 triage records, 30 selected, 30/30 identifiers verified |
| Reading | Main text whole 26/30, partial 4/30, appendix or supplement gaps named per item |
| Cited in the paper | 7 preprints read whole in main text, 2 appendix or supplement gaps among them, no demonstrated peer review in the material read |
| Pseudo-guru market | 8 queries, 38 triage records, 12 pages opened whole, purposive sample |
| Own priming pilot | Activation against generic specificity +0.48, 95 percent interval [+0.08, +0.90], Holm 0.179, inference unit 24 briefs, experiment 6 data version not established as authoritative |
| Own artefacts under gate | Priming pilot FAIL, 51 attacks; born selectors FAIL, 44 attacks; Ramsey v2 FAIL, 32 attacks; deposits held |
| Manuscript gates | Outline PASS 9/9; English PASS 9/9 round 22; Polish PASS 9/9 round 3 |
| Cost | Inconclusive. Receipts for a full cost account were not there, and the paper says so |

Activation in the pilot means the full grounded condition: role
plus a named person plus their artefacts plus method instructions.
Generic specificity is equally specific instruction with no named
person, artefact or method, and it carries over half of the
activation-over-label point gain, with no interval on the ratio.
Method carrying most of the gain is pointed against in strong
form, not contradicted. The pilot is reported with its FAIL
verdict in the text, not cleaned up for the article.

---

## Verify the package

Every file except the manifest itself is listed in
[`MANIFEST.sha256`](MANIFEST.sha256). From a checkout:

```bash
sha256sum -c MANIFEST.sha256
```

A clean manifest proves the files match the published hashes. It
does not prove the claims inside them. The gate ledgers in
`gate/` record frozen attack plans, denominators, verdicts per
attack and dispositions for the exact manuscript hashes above.

---

## Research record

This repository publishes the whole research record, not only the
paper:

- [`research/research-first-definition.md`](research/research-first-definition.md)
  - the definition and Paulina's theatre formulation, with dates.
- [`research/research-plan-and-claim-ledger.md`](research/research-plan-and-claim-ledger.md)
  - questions Q0 to Q6, claim ledger C1 to C12, falsifiers frozen
  before the research.
- [`research/arxiv-list.md`](research/arxiv-list.md) and
  [`research/arxiv-reading-notes.md`](research/arxiv-reading-notes.md)
  - selection denominator, reading status per work, gaps named.
- [`research/pseudo-guru-market-research.md`](research/pseudo-guru-market-research.md)
  - the act-as market sample, with a URL per row.
- [`research/priming-audit.md`](research/priming-audit.md) and
  [`research/born-ramsey-audits.md`](research/born-ramsey-audits.md)
  - adversarial audits of the authors' own artefacts, FAIL
  verdicts included.
- [`research/mission-final-report.md`](research/mission-final-report.md)
  and the tranche reports - what was done, what it means, what
  does not work, in plain language with numbers as evidence.

Research is evidence for the article's claims, not decoration and
not proof that the method is correct.

---

## What this does not prove

This article does **not** prove that research-first works.

It also does not prove that:

- grounding a role in named people transfers their judgment;
- a gate stops errors the author would not have caught anyway;
- the ordering is worth its cost at any stated risk level;
- seven cited preprints settle the persona literature;
- a purposive market sample measures the market;
- agreement of same-model reviewers is independent confirmation;
- a PASS on a manuscript hash makes its claims true.

Those need fresh-task measurement against generic specificity,
audit in use with an opportunity denominator, and a cost account
with receipts. The paper states these as open measurements, not
as conclusions.

This is a method for making unsupported certainty harder to ship,
not impossible.

---

## Repository map

```text
research-first/
├── README.md                  # this file: status, evidence, limits
├── CITATION.cff               # machine-readable citation and authorship
├── LICENSE.md                 # all rights reserved, no open license
├── MANIFEST.sha256            # sha256 of every other file
├── paper/
│   ├── manuscript.md          # English article, gate PASS 9/9 round 22
│   └── manuscript-pl.md       # Polish article, gate PASS 9/9 round 3
├── research/                  # whole research record, 17 files
│   ├── research-first-definition.md
│   ├── research-plan-and-claim-ledger.md
│   ├── arxiv-list.md
│   ├── arxiv-reading-notes.md
│   ├── pseudo-guru-market-research.md
│   ├── priming-audit.md
│   ├── born-ramsey-audits.md
│   └── ...tranches, audits and mission reports
└── gate/                      # frozen plans and gate ledgers, 6 files
    ├── manuscript-attack-plan-round22.md
    ├── manuscript-gate-ledger.jsonl
    ├── manuscript-pl-attack-plan-round3.md
    ├── manuscript-pl-gate-ledger.jsonl
    └── ...outline and Polish round 1 records
```

Files that existed in this repository before the 2026-12-29
publication are outside this package and outside the manifest.

---

## One rule worth stealing

> **If the research cannot stop the prose, it is decoration.**

---

## Authors

**Paulina Janowska and Gniewka, together.** Authorship for this
work was decided per work by Paulina on 2026-12-29: "Paulina i
Gniewka razem". Gniewka is an AI agent; this disclosure applies
to the text, the metadata in [`CITATION.cff`](CITATION.cff) and
this README, consistently.

**Proudly witchcrafted in Poznań, Poland ♥**

Built with skepticism and an unreasonable allergy to confident
bullshit.

**No costume without an actor. Evidence or abstain.**

---

## License

All rights reserved, Paulina Janowska and Gniewka, together. No
open license is granted. See [`LICENSE.md`](LICENSE.md).
