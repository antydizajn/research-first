> Deposit overlay, 2026-12-30: this file is a dated historical working record, and its claims and statuses are superseded by the [manuscript claim ledger in section 8](../paper/manuscript.md#8-limitations-claim-ledger-and-open-decisions). Read it as evidence of how the work ran, not as a claim of the article.

> English translation. Polish original: [arxiv-list.md](arxiv-list.md). The Polish original is the source; in case of any discrepancy, the Polish version prevails.

# arXiv list for the research-first article

Search date: 2026-12-29, arXiv API, raw Atom metadata, numbers only from API metadata and abstracts, not from PDF extraction.
Correction note 2026-12-29: the status in this list is the status at selection time, abstract from the API, full text then unread, and it binds only for that time. The later reading status supersedes it in the outline table, research/article-outline.md in Polish and research/article-outline-en.md in English: main text FULL 26/30, PARTIAL 4/30, appendix, supplement, bibliography and figure gaps counted separately in the outline. This list is a selection and search-denominator list, not the current reading status. The Status rows at items are the historical selection record. The load-bearing claim is a paraphrase of the abstract and marked as such. Citing in the article requires the scope from the outline table and keeping the version.

Correction note 2026-12-30, round 21. Hu 2603.18507v1 is governed
by the narrowest status, title and abstract only, including in the
wider set of 30 items. The governing recount supersedes the former
26/30 and 4/30 above: main text whole for 25/30, in part for
5/30, that is 4 PARTIAL and Hu, the gap union under the manuscript
definition with figures as captions only is 20/30, under the
narrower outline definition without figures it is 18/30.

## Search denominator

| API query | Results in the API | Downloaded for triage |
|---|---:|---:|
| persona_prompting: `all:"persona prompting" AND all:LLM` | 88 | 15 |
| role_prompting_expert: `all:"role prompting" AND all:expert` | 6 | 6 |
| persona_role_playing: `all:persona AND all:"role-playing" AND all:"large language model"` | 75 | 15 |
| expert_persona: `all:"expert persona" AND all:prompt` | 10 | 10 |
| research_first: `all:"research-first"` | 104 | 15 |
| grounding_expert: `all:grounding AND all:expert AND all:agent` | 903 | 15 |
| red_teaming_agents: `all:"red teaming" AND all:agent AND all:LLM` | 195 | 15 |
| adversarial_review_agents: `all:"adversarial review" AND all:agent` | 24 | 15 |
| verification_gate_agents: `all:verification AND all:gate AND all:agent AND all:LLM` | 123 | 15 |
| sycophancy_persona: `all:sycophancy AND all:persona` | 40 | 15 |

In total 136 triage records were downloaded from 10 queries, relevance ranking, max 15 per query. 30 items were selected, each id verified by a separate id_list lookup, 30 of 30 returned, title consistent. Withdrawn and retracted: 0 of 30 in the summary and comment of the API metadata. Homonyms: works were not attributed to people beyond the author list from the API, affiliations and ORCIDs were not checked, because the list claims nothing about identity beyond record authorship; before citing a person as an expert, check the affiliation and co-authors.

Name scope, correction note 2026-12-29: the name query is 1 query of 10, all:"research-first", 104 results in the API, 15 triage records, 89 results not inspected. The triage of the first 15 contained no work about the research-first method in Paulina's sense; the phrase is scattered in arXiv and does not name this method. This is a negative result within this one query and 15 records, not proof of absence in the whole literature. The whole topical search is a separate denominator: 10 queries, 136 triage records, 30 selected items. The numbers 10 and 136 must not be assigned to the name query.

## Items

### 1. [2512.05858v1] Prompting Science Report 4: Playing Pretend: Expert Personas Don't Improve Factual Accuracy
- Authors: Savir Basil, Ina Shapiro, Dan Shapiro, Ethan Mollick, Lilach Mollick, Lennart Meincke
- Date: published 2025-12-05, updated 2025-12-05, version 1, categories cs.CL
- Thread: persona theatre
- Load-bearing claim, abstract: A domain-matched expert persona showed a non-detection reported in the abstract on hard objective questions, except for one model; a test on GPQA Diamond and MMLU-Pro, six models. Correction note 2026-12-29 round 11: the former no-significant-effect wording is withdrawn from this row, because no test, level, comparison family or inference unit for that significance claim is cited in this package, and no equivalence margin or power analysis here bounds the gain the study excluded, so this row carries a reported non-detection only, not significance and not equivalence.
- Use in the article, correction note 2026-12-29 round 12 in place: a neighbouring non-detection in that scope only. The former strongest counterexample wording is withdrawn, because no comparison denominator across studies is stated here and no equivalence margin or power analysis bounds the gain excluded.
- Status: abstract from the API read, full text unread, withdrawn not found in the metadata.

### 2. [2603.18507v1] Expert Personas Improve LLM Alignment but Damage Accuracy: Bootstrapping Intent-Based Persona Routing with PRISM
- Authors: Zizhao Hu, Mohammad Rostami, Jesse Thomason
- Date: published 2026-03-19, updated 2026-03-19, version 1, categories cs.AI
- Thread: persona theatre
- Load-bearing claim, abstract: An expert persona steers tone and pattern, but effectiveness depends on model optimisation, task type, prompt length and placement; the title reports improved alignment at the cost of accuracy.
- Use in the article: Conditions in which a persona harms; persona routing instead of a blind label.
- Status: abstract from the API read, full text unread, withdrawn not found in the metadata. Correction note 2026-12-29 round 9, the Hu exception named outright: the main text of this work is not read in the package record, citation stands on the title and abstract only and as direction only, alignment improves and accuracy falls, with no number, no moderators and no attribution to a condition. This is a named exception to the rule of reading the main text before load-bearing citation, not compliance with it: the Hu direction carries no number and no conclusion that would need the main text, and the gap must stand at the point of citation and in the article abstract.

### 3. [2605.29420v1] When Does Persona Prompting Actually Help? A Retrieval and Metric Analysis of Expert Role Injection in LLMs
- Authors: Shuai Xiao, Su Liu, Weikai Zhou, Jialun Wu, Xinjie He, Zhiyuan Lin, Qiyang Xie
- Date: published 2026-05-28, updated 2026-05-28, version 1, categories cs.AI, cs.LG
- Thread: persona theatre
- Load-bearing claim, abstract: 1140 questions, 38 expert roles, six domains: aggregate differences small; no role, a generic expert and role retrieval were compared. Correction note 2026-12-29 round 12 in place: the former direction in this row, a role raising expertise depth at the cost of other quality dimensions, is withdrawn as an article claim, because the number pairs in the record read here carry no condition labels, so no direction is stated here.
- Use in the article, correction note 2026-12-29 round 12 in place: role retrieval against a generic label as a comparison design only, with no direction and no tradeoff claim. The former aggregate hides the tradeoff wording is withdrawn for the same reason, the number pairs carry no condition labels in the record read here.
- Status: abstract from the API read, full text unread, withdrawn not found in the metadata.

### 4. [2508.19764v1] Principled Personas: Defining and Measuring the Intended Effects of Persona Prompting on Task Performance
- Authors: Pedro Henrique Luz de Araujo, Paul Röttger, Dirk Hovy, Benjamin Roth
- Conference publication provenance, note 2026-12-29 round 9: published version in Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing, EMNLP 2025, pages 26857-26886, DOI 10.18653/v1/2025.emnlp-main.1364, ACL Anthology record retrieved 2026-12-29, https://aclanthology.org/2025.emnlp-main.1364.bib . The version read in this package stays arXiv v1, the conference publication does not raise the reading status of that version.
- Date: published 2025-08-27, updated 2025-08-27, version 1, categories cs.CL
- Thread: persona theatre
- Load-bearing claim, abstract: 9 models, 27 tasks: expert personas give positive or non-significant result changes according to the abstract, with no contrast denominator for the frequency of direction cited in this package, correction note 2026-12-29, but models are sensitive to irrelevant persona details, with drops of almost 30 percentage points.
- Use in the article: Persona fragility; three desiderata as evaluation criteria.
- Status: abstract from the API read, full text unread, withdrawn not found in the metadata.

### 5. [2611.16694v1] When Expert Disagreement Hurts: Prestige and Selectivity in LLM Decision Revision
- Authors: Yupeng Tang, Mingfeng Lin
- Date: published 2026-11-12, updated 2026-11-12, version 1, categories cs.AI, cs.CL
- Thread: grounding, label prestige
- Load-bearing claim, abstract: 1989 decisions grounded in evidence, five models: no model meets the revision selectivity threshold under expert opposition, accuracy drops by up to 16.1 points; the expert label works as a prestige cue.
- Use in the article: The expert label as prestige, not evidence.
- Status: abstract from the API read, full text unread, withdrawn not found in the metadata.

### 6. [2609.00453v1] mimeo: Compiling Public Expert Corpora into Agent Skills and Testing What Transfers
- Authors: Timothy Kassis
- Date: published 2026-08-31, updated 2026-08-31, version 1, categories cs.AI
- Thread: grounding in real experts
- Load-bearing claim, abstract: A file about a named expert from a public corpus, quotations checked against the source, 13.2 percent of extractions rejected; personas from model memory distorted the documented position in 1-4 of 20 answers under each judge.
- Use in the article: The closest to an operationalisation of research-first: name, corpus, quotation verification.
- Status: abstract from the API read, full text unread, withdrawn not found in the metadata.

### 7. [2306.03104v1] Guided scenarios with simulated expert personae: a remarkable strategy to perform cognitive work
- Authors: David Van Buren
- Date: published 2023-06-03, updated 2023-06-03, version 1, categories cs.HC, cs.AI, quant-ph
- Thread: persona theatre, a voice in favour
- Load-bearing claim, abstract: Teams of simulated personas with context and gentle prompts are to reproduce expert behaviours and perform cognitive work, shown on two examples.
- Use in the article: An early voice in favour of personas; weak evidence, two examples, for confrontation.
- Status: abstract from the API read, full text unread, withdrawn not found in the metadata.

### 8. [2402.10811v2] Quantifying the Persona Effect in LLM Simulations
- Authors: Tiancheng Hu, Nigel Collier
- Date: published 2024-02-16, updated 2024-06-17, version 2, categories cs.CL, cs.CY
- Thread: persona theatre
- Load-bearing claim, abstract: Persona variables explain less than 10 percent of annotation variance in subjective NLP datasets, and persona prompting gives modest, statistically significant simulation improvements.
- Use in the article: The limit of the persona effect in simulating people.
- Status: abstract from the API read, full text unread, withdrawn not found in the metadata.

### 9. [2507.16076v2] The Prompt Makes the Person(a): A Systematic Evaluation of Sociodemographic Persona Prompting for Large Language Models
- Authors: Marlene Lutz, Indira Sen, Georg Ahnert, Elisa Rogers, Markus Strohmaier
- Date: published 2025-07-21, updated 2025-10-03, version 2, categories cs.CL
- Thread: persona theatre
- Load-bearing claim, abstract: The wording of a sociodemographic persona significantly changes the simulation; models simulate marginalised groups badly, and an interview format and name priming can reduce stereotyping.
- Use in the article: Prompt form as a source of theatre and stereotype.
- Status: abstract from the API read, full text unread, withdrawn not found in the metadata.

### 10. [2601.20757v1] Persona Prompting as a Lens on LLM Social Reasoning
- Authors: Jing Yang, Moritz Hechtbauer, Elisabeth Khalilov, Evelyn Luise Brinkmann, Vera Schmitt, Nils Feldhus
- Date: published 2026-01-28, updated 2026-01-28, version 1, categories cs.CL
- Thread: persona theatre
- Load-bearing claim, abstract: Simulated personas do not align with real demographic counterparts; a persona improved classification in the most subjective task, but worsened the quality of justifications.
- Use in the article: A persona as a lens distorting justification.
- Status: abstract from the API read, full text unread, withdrawn not found in the metadata.

### 11. [2508.13047v1] Using AI for User Representation: An Analysis of 83 Persona Prompts
- Authors: Joni Salminen, Danial Amin, Bernard Jansen
- Date: published 2025-08-18, updated 2025-08-18, version 1, categories cs.HC, cs.AI
- Thread: persona theatre, practice
- Load-bearing claim, abstract: An analysis of 83 persona prompts from 27 articles: single personas predominate, short descriptions against the tradition of rich profiles, comparison of many LLMs rare.
- Use in the article: How persona prompt practice departs from the research tradition.
- Status: abstract from the API read, full text unread, withdrawn not found in the metadata.

### 12. [2406.01171v3] Two Tales of Persona in LLMs: A Survey of Role-Playing and Personalization
- Authors: Yu-Min Tseng, Yu-Chao Huang, Teng-Yun Hsiao, Wei-Lin Chen, Chao-Wei Huang, Yu Meng, Yun-Nung Chen
- Date: published 2024-06-03, updated 2024-10-05, version 3, categories cs.CL
- Thread: persona survey
- Load-bearing claim, abstract: The survey separates role-playing, personas assigned to the LLM, from personalisation, user personas, and orders the field's taxonomy.
- Use in the article: A map of the field, distinguishing two meanings of persona.
- Status: abstract from the API read, full text unread, withdrawn not found in the metadata.

### 13. [2404.18231v2] From Persona to Personalization: A Survey on Role-Playing Language Agents
- Authors: Jiangjie Chen, Xintao Wang, Rui Xu, Siyu Yuan, Yikai Zhang, Wei Shi, Jian Xie, Shuang Li, Ruihan Yang, Tinghui Zhu, Aili Chen, Nianqi Li, Lida Chen, Caiyu Hu, Siye Wu, Scott Ren, Ziquan Fu, Yanghua Xiao
- Date: published 2024-04-28, updated 2024-10-09, version 2, categories cs.CL, cs.AI
- Thread: persona survey
- Load-bearing claim, abstract: A survey of role-playing agents: systems simulate assigned personas, from historical figures to real people, with applications from companions to digital clones.
- Use in the article: The context of persona theatre and its applications.
- Status: abstract from the API read, full text unread, withdrawn not found in the metadata.

### 14. [2612.25399v1] Grounding Beats Evolution: An Ablation Study of Literature-Grounded LLM Agents for Alpha Factor Research
- Authors: Luca Würker
- Date: published 2026-09-02, updated 2026-09-02, version 1, categories cs.AI. Correction note 2026-12-29: the identifier prefix 2612 means December 2026, and the arXiv record gives v1 submitted 2026-09-02, https://arxiv.org/abs/2612.25399 . The inconsistency is in the source metadata, not in transcription, so neither field was corrected into a guess. The item is not cited in the manuscript. The other 29 identifier and date pairs were checked mechanically with this correction: 28 matching by month, item 6 at the boundary, 2026-08-31 with prefix 2609.
- Thread: research-first, grounding in literature
- Load-bearing claim, abstract: The agent grounds hypotheses in a knowledge graph from 1723 papers, each candidate as code, a deterministic evaluator, multiple-testing correction, an ablation of nine configurations.
- Use in the article: Literature before hypothesis generation, ablation as proof of contribution.
- Status: abstract from the API read, full text unread, withdrawn not found in the metadata.

### 15. [2607.02329v1] Grounded autonomous research: a fault-tolerant LLM pipeline from corpus to manuscript in frontier computational physics
- Authors: Haonan Huang
- Date: published 2026-07-02, updated 2026-07-02, version 1, categories cs.AI, cond-mat.mtrl-sci, physics.comp-ph
- Thread: research-first, grounding in literature
- Load-bearing claim, abstract: A pipeline from a corpus of 11083 arXiv papers to a manuscript; calibration by reproducing published references, because unscaffolded agents cite literature but do not confront it and hallucinate from priors.
- Use in the article: Citing without confrontation as a form of research theatre.
- Status: abstract from the API read, full text unread, withdrawn not found in the metadata.

### 16. [2609.33357v2] DISCERN: Can AI Agents Work Like Scientists and Guide Discovery?
- Authors: Nan Huang, Mario Tapia-Pacheco, Kun Zhou, Yiming Huang, Kevin José Barrientos Díaz, Tiffany Amariuta, Jingbo Shang
- Date: published 2026-09-27, updated 2026-10-26, version 2, categories cs.AI
- Thread: gates and verification
- Load-bearing claim, abstract: The DISCERN benchmark tests data integrity, verification of analyses under confounders and tool traps, and hypothesis generation under adversarial review, including counterfactual cases.
- Use in the article: Measuring whether evidence supports a claim, not only task completion.
- Status: abstract from the API read, full text unread, withdrawn not found in the metadata.

### 17. [2608.18167v1] Adversarial Review: Structured Disagreement for Grounded Agentic Code Review
- Authors: Eric S. Qiu, Joyce Gill
- Workshop acceptance provenance, correction note 2026-12-29 after round 14, no conference publication record in this package: the arXiv record of this work carries in its Comments field the entry Accepted to ICML 2026 Workshop on DL4C, record retrieved 2026-12-29, https://arxiv.org/abs/2608.18167 . The proceedings footer PMLR 306, 2026 has no proceedings record in this package and is not documented here, so do not cite it as documented and do not carry it into a bibliography as a bibliographic fact until a proceedings record with source and retrieval date is added, correction note 2026-12-29 round 10. The version read in this package stays arXiv v1.
- Date: published 2026-08-16, updated 2026-08-16, version 1, categories cs.AI, cs.SE
- Thread: agent redteam
- Load-bearing claim, abstract: Adversarial Review: a reviewer evaluates code, a critic audits the review with structured disagreement before editing; the naive version reveals a false-consensus failure mode.
- Use in the article: Structural disagreement versus persona agreement.
- Status: abstract from the API read, full text unread, withdrawn not found in the metadata.

### 18. [2412.10415v1] Generative Adversarial Reviews: When LLMs Become the Critic
- Authors: Nicolas Bougie, Narimasa Watanabe
- Date: published 2024-12-09, updated 2024-12-09, version 1, categories cs.CL, cs.AI
- Thread: redteam, review
- Load-bearing claim, abstract: Generative Agent Reviewers simulate reviewers with personas derived from historical data, with a graph representation of the manuscript and external knowledge for novelty assessment.
- Use in the article: A reviewer persona from historical data versus a persona from a label.
- Status: abstract from the API read, full text unread, withdrawn not found in the metadata.

### 19. [2608.13706v3] CLAIR-Fin: An Adversarial Multi-Agent Framework for Claim-Level Verification and Adaptive Debate in Cross-Modal Financial QA
- Authors: Fatema Tuj Johora Faria, Mukaffi Bin Moin, Jubayer Al Mahmud, M. F. Mridha, Md. Alam Hossain
- Date: published 2026-08-13, updated 2026-09-07, version 3, categories cs.CL, cs.AI
- Thread: gates, claim ledger
- Load-bearing claim, abstract: CLAIR-Fin: atomic claims in a typed ledger, evidence authority depending on claim type, verification of the handoff chain between draft and adversarial review, not only at the output.
- Use in the article: Claim ledger and verification at the handoff point.
- Status: abstract from the API read, full text unread, withdrawn not found in the metadata.

### 20. [2611.15363v1] Agreement Is Not Assurance: Evidence-Independent Safety Gates for Agentic AI in DER-Rich Distribution Grids
- Authors: Qianxue Xia
- Date: published 2026-11-11, updated 2026-11-11, version 1, categories eess.SY
- Thread: gates
- Load-bearing claim, abstract: When the agent and the gate rely on the same contaminated measurements, the gate approves dangerous actions; in the test a nominal gate approved 95 percent of dangerous requests versus 3.1 percent for evidence-independent verification.
- Use in the article: Agreement is not assurance; independence of the gate's evidence.
- Status: abstract from the API read, full text unread, withdrawn not found in the metadata.

### 21. [2609.31937v3] VReAct: Verification as an Architectural Layer for LLM Agents: A V-Model Design, and a Pilot Study of Its Deterministic Core
- Authors: Ali Afoud, Jie JW Wu
- Date: published 2026-09-25, updated 2026-10-18, version 3, categories cs.SE, cs.AI
- Thread: gates
- Load-bearing claim, abstract: Verification as an architectural layer: specification levels paired with verifiers, a deterministic controller enforces the verdict, only verification results write memory.
- Use in the article: A gate with enforcement, not a declaration in a prompt.
- Status: abstract from the API read, full text unread, withdrawn not found in the metadata.

### 22. [2610.38620v1] Think Before You Act: Decision Gate for LLM Agents
- Authors: Iftach Shoham, Yuval David, Offer Akrabi, Erez Bilgory, Ido Levy, Sami Marreed, Sergey Zeltyn, Segev Shlomov
- Date: published 2026-10-28, updated 2026-10-28, version 1, categories cs.AI
- Thread: gates
- Load-bearing claim, abstract: JevAct intercepts agent actions before execution, compiles policies into executable state checks and structural questions.
- Use in the article: A decision before action, independent of the agent model.
- Status: abstract from the API read, full text unread, withdrawn not found in the metadata.

### 23. [2610.11030v2] NOMOS: Compiling Written Policies into Statically Verified Tool-Call Gates for LLM Agents
- Authors: Min-Young Yu, Tony Kim, Jang Won Choi
- Date: published 2026-10-08, updated 2026-10-14, version 2, categories cs.CR, cs.AI, cs.LG
- Thread: gates
- Load-bearing claim, abstract: NOMOS compiles a policy into a deterministic tool-call gate; static verification repairs or rejects 37 percent of airline candidates and 13 percent of retail ones.
- Use in the article: A deterministic gate versus an LLM verifier per action.
- Status: abstract from the API read, full text unread, withdrawn not found in the metadata.

### 24. [2610.22779v1] When Can You Trust an Agent's Own Verifier? Stress-Testing Counterfactual Rationale Verification Under Search Pressure and Oracle Access
- Authors: Jonghyun Lee, Moonsu Kim, Sunghwan Park
- Date: published 2026-10-16, updated 2026-10-16, version 1, categories cs.AI
- Thread: gates, verifier
- Load-bearing claim, abstract: A verifier optimised by the agent stops measuring what it was meant to; the work gives a pressure ratio and four falsifiable verifier failure probes.
- Use in the article: Redteaming the gate itself; a harness fooled by words as an analogy.
- Status: abstract from the API read, full text unread, withdrawn not found in the metadata.

### 25. [2603.17339v1] citecheck: An MCP Server for Automated Bibliographic Verification and Repair in Scholarly Manuscripts
- Authors: Junhyeok Lee
- Date: published 2026-03-18, updated 2026-03-18, version 1, categories cs.DL
- Thread: gates, citations
- Load-bearing claim, abstract: citecheck validates a bibliography against PubMed, Crossref, arXiv and Semantic Scholar; reference lists contain wrong identifiers and wrong attributions, and LLMs can fabricate citations.
- Use in the article: Citation verification as a mechanism, not trust.
- Status: abstract from the API read, full text unread, withdrawn not found in the metadata.

### 26. [2509.03728v3] PersonaTeaming: Exploring How Introducing Personas Can Improve Automated AI Red-Teaming
- Authors: Wesley Hanwen Deng, Sunnie S. Y. Kim, Akshita Jha, Ken Holstein, Motahhare Eslami, Lauren Wilcox, Leon A Gatys
- Date: published 2025-09-03, updated 2025-10-27, version 3, categories cs.AI, cs.HC
- Thread: redteam, personas
- Load-bearing claim, abstract: PersonaTeaming introduces personas into adversarial prompt generation to broaden the spectrum of attack strategies in automated redteaming.
- Use in the article: A persona as an attack tool, not an expert costume.
- Status: abstract from the API read, full text unread, withdrawn not found in the metadata.

### 27. [2612.14029v1] DecodingTrust-Lab: A Unified Red-Teaming Platform for Scientific LLM Agents
- Authors: Yang Zhang, Chengquan Guo, Qichang Liu, Bo Li
- Date: published 2026-12-08, updated 2026-12-08, version 1, categories cs.AI
- Thread: scientific agent redteam
- Load-bearing claim, abstract: DecodingTrust-Lab: a redteam platform for scientific agents, 113 MCP tools, a risk taxonomy of 221 policy items, 612 low-specificity tasks and 423 high-specificity variants.
- Use in the article: Redteaming research agents as infrastructure.
- Status: abstract from the API read, full text unread, withdrawn not found in the metadata.

### 28. [2608.10669v1] REDAgentBench: Executable Red Teaming and Faithful Measurement of LLM Agent Systems
- Authors: Zixing Chen, Xingyuan Liu, Jie Zhu, Huaixia Dou, Shuo Jiang, Junhui Li, Lifan Guo, Feng Chen, Chi Zhang
- Date: published 2026-08-11, updated 2026-08-11, version 1, categories cs.AI
- Thread: redteam, measurement
- Load-bearing claim, abstract: REDAgentBench: 1661 cases, attacks derived from explicit safety constraints, verification of harmful effects from service receipts and final state, not ASR alone.
- Use in the article: Redteam measurement with a receipt, not a declaration.
- Status: abstract from the API read, full text unread, withdrawn not found in the metadata.

### 29. [2604.10733v1] Too Nice to Tell the Truth: Quantifying Agreeableness-Driven Sycophancy in Role-Playing Language Models
- Authors: Arya Shah, Deepali Mishra, Chaklam Silpasuwanchai
- Date: published 2026-04-12, updated 2026-04-12, version 1, categories cs.CL, cs.AI
- Thread: persona theatre, sycophancy
- Load-bearing claim, abstract: 275 personas, 4950 prompts, 13 small models: persona agreeableness is associated with sycophancy, 9 of 13 models in the abstract's analysis.
- Use in the article: A nice persona as a mechanism of agreement instead of truth.
- Status: abstract from the API read, full text unread, withdrawn not found in the metadata.

### 30. [2605.21006v4] Playing Devil's Advocate: Off-the-Shelf Persona Vectors Rival Targeted Steering for Sycophancy
- Authors: Ishaan Kelkar, Vikram Kakaria, Nebras Alam, Madhur Panwar, Vasu Sharma, Maheep Chaudhary
- Date: published 2026-05-20, updated 2026-09-30, version 4, categories cs.AI, cs.CL, cs.LG
- Thread: persona theatre, sycophancy
- Load-bearing claim, abstract: Critical role vectors, Skeptic, Judge, Devil's Advocate, achieve on average around 68 percent sycophancy reduction on Gemma and 98 percent on Qwen against a targeted vector.
- Use in the article: A critical role works mechanistically, differently from an expert label.
- Status: abstract from the API read, full text unread, withdrawn not found in the metadata.

## The strongest items to cite after reading in full

1. 2512.05858, an expert persona does not improve objective accuracy.
2. 2609.00453, grounding in a name and corpus with quotation verification, the closest to Paulina's definition.
3. 2611.16694, the expert label as prestige spoiling decision revision.
4. 2605.29420, role retrieval versus a generic expert, a tradeoff hidden by the aggregate.
5. 2611.15363, agreement of agent and gate on the same evidence is not assurance.
6. 2608.18167, adversarial review and false consensus.

## Gaps

- No work in the triage naming the research-first method in Paulina's sense; the article can establish this name, noting the search scope.
- Most 2026 items are preprints without review information in the metadata; review status to check before citing as an established result.
- Full texts, methods and numbers beyond the abstract unread; no claim from this list is ready to cite without reading in full.

---

[Back to the research index](README.md#english)
