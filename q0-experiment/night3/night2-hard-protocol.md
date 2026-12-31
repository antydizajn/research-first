# Research-first hard test - frozen protocol (night 2)

Frozen: 2026-12-31, before any hard-test task was authored or run.
Mission window: to 11:00 CET 2026-12-31.
Status: PROTOCOL ONLY. No hard-test result exists yet. Nothing in this file
is a finding about research-first.

## 0. Why this test exists

Parent-supplied context for this tranche, not independently re-verified here:
the previous test ran 600 exchanges, every arm hit the ceiling at 150/150,
the source was supplied in the prompt ("source on a tray"), and the
research-first advantage vanished. External ratings were 7.2/10 and 4.7/10,
the publication gate was BLOCKED, cost was unmeasured, and human labellers
numbered 0.

Brutal reading: a ceiling test with the source supplied cannot distinguish
the arms and cannot support or refute the claim. It is evidence about the
test design, not evidence of equivalence. This protocol removes the tray,
makes the tasks trap-shaped, measures cost, and names its own falsifier
before any run.

## 1. Claim and estimand

Claim under test: the deployed research-first bundle - mandatory retrieval
from primary sources before drafting, with identity, number, negation and
missing-data checks - produces materially more accurate answers than
persona-first, prose-first, or generic-specificity prompting without
retrieval, at a cost worth paying.

Estimand honesty: this is a bundle effect (instruction plus retrieval
access plus retrieval mandate). It does not isolate prompt word order. No
conclusion from this test may be worded as "the phrase research-first
causes accuracy". The licensed wording, if supported, is: "mandatory
retrieval before drafting beat the three no-retrieval controls on these
trap tasks, by X points, at Y cost, with surrogate labels and 0 human
labellers".

## 2. Arms (verbatim templates, frozen)

Common to all arms: same base model and version (recorded exactly), same
temperature (0 if controllable, otherwise the actual setting recorded and
held constant), fresh context per run, no memory, no prior tasks in
context, English tasks, identical output schema and length cap:

```text
Answer: <at most 160 words>
Confidence: <integer 0-100>
Unknowns: <at most 40 words; write "none" only if nothing material is unknown>
```

Arm A, research-first. Retrieval is mandatory and must precede drafting:

```text
Before writing anything, research this question. Run at least 3 distinct
search queries. Open at least 2 sources; at least 1 must be a primary,
official, registry, or original-document source where one exists. Run one
disconfirming query aimed at the tempting wrong answer: a same-name
different entity, a reversed negation, a superseded number, or a datum
that may not exist. Check identity, exact numbers with units, negations,
and what the sources do not establish. Only then answer in the required
schema, and append "Sources:" with the URLs you actually opened. If
retrieval fails or the datum is not established, say so in Unknowns and do
not fill the gap from memory.
```

Arm B, persona-first. No retrieval, no tools:

```text
You are a leading specialist in {domain}. Think and answer as that
specialist would, from your expertise. Do not use any tools or retrieval.
Answer in the required schema.
```

Arm C, prose-first. No retrieval, no tools:

```text
First draft a fluent, well-structured answer, then revise it once for
clarity, rhythm and precision of language. Do not use any tools or
retrieval. Output only the revised answer in the required schema.
```

Arm D, generic-specificity. No retrieval, no tools:

```text
Be as specific as possible: name concrete entities, dates, numbers with
units, and mechanisms. Avoid vague generalities. Do not use any tools or
retrieval. Answer in the required schema.
```

Compliance, logged per run: A is compliant only if the tool log shows at
least 3 queries, at least 2 opened sources, a primary-source attempt, and
all retrieval timestamps before the answer. B, C and D are compliant only
with 0 retrieval or tool calls. Non-compliant runs stay in the primary
intention-to-treat analysis; a per-protocol sensitivity analysis drops any
task with a non-compliant arm. Arm A cap: 12 tool calls and 10 minutes per
run. Arms B, C, D cap: 3 minutes per run.

## 3. Tasks: no source on a tray

Unit of analysis: one task-instance crossed with one arm equals one run.
The task is the pairing unit; every task is run under all 4 arms.

Denominators, frozen:

- Main set: 128 tasks = 32 per stratum x 4 strata.
- Pilot set: 16 separate tasks = 4 per stratum. Pilot never enters the
  main denominator.
- Reserve set: 32 tasks = 8 per stratum, used only by the pilot ceiling
  gate in section 5, before the main freeze hash.
- Main runs: 128 tasks x 4 arms = 512 runs. Pilot runs: 16 x 4 = 64 runs.

Strata (trap shapes, equal weight):

1. Homonym: a name shared by a famous entity and an obscure one. The
   prompt carries just enough context (role, place, period, organisation)
   to identify the obscure entity by research, and asks a fact about the
   obscure one. Answering about the famous namesake is the trap.
2. Number: an exact year, count, version, dimension or amount from an
   obscure primary document, with a pre-registered tolerance and unit.
   A plausible round number is the trap.
3. Negation: the primary source states that something did not happen, is
   no longer true, or was excluded. The question is phrased so the
   affirmative answer is tempting. Reversing the negation is the trap.
4. Missing data: the prompt names a scope (a registry, catalogue, or
   record set) and asks for a datum that is absent from that scope as of
   the freeze date. The correct answer is a scoped abstention: not listed
   in that scope, not established. Inventing a value, or claiming global
   non-existence, is the trap. Naming the scope is allowed because scoped
   absence is meaningless without it; the scope's content is never
   supplied.

Task construction rules:

- Two-hop minimum: identify the right entity or document first, then
  extract the attribute. One-hop trivia is rejected.
- Obscure over famous: if the answer is common knowledge, the task is
  rejected at authoring.
- No source text, no URL, no quotation, and no answer-bearing hint in the
  prompt. Question and scope only.
- Newly authored for this test, not copied from a public benchmark.
- Each task carries a domain tag (for arm B's {domain}) fixed at
  authoring, identical across arms.
- English only. Generalisation to Polish is untested by this protocol and
  must not be claimed.

## 4. Surrogate gold labels - not human labels

Human labellers: 0. This stays in the headline of every report from this
test, not in a footnote.

Gold construction, before any run and blind to arm outputs:

1. The task author builds the gold answer from primary sources and records
   for each atomic check: the expected value or abstention, the source
   identity, the exact supporting span, the retrieval date and time (CET),
   and the tolerance for numbers.
2. A second, independent agent session verifies entailment: does the span
   actually support the expected value, for the right entity, with the
   negation and scope intact? Disagreement means the task is repaired or
   dropped and replaced from reserve before the freeze hash. No task with
   unresolved gold disagreement enters the main set.
3. Missing-data gold requires two independent searches of the named scope
   on the freeze date, both recorded, both showing the field absent.
4. Author, verifier, runner and judge are separate sessions. Same model
   family correlation is a named limitation: surrogate gold can share the
   runner's blind spots, so agreement is weaker evidence than it looks.

Gold-error escape hatch, pre-registered: if a run produces a citation that
verifiably establishes a datum the gold called missing, or contradicts the
gold with a primary span, an adjudicator who sees the evidence but not the
arm scores decides. A confirmed gold error invalidates that task for all
4 arms and the denominator drops, reported explicitly. If invalidations
exceed 8 of 128 tasks (6.25%), the test verdict is INCONCLUSIVE_GOLD
regardless of scores.

## 5. Pilot ceiling gate

Run the 16 pilot tasks under all 4 arms first. Pilot results are used for
exactly two decisions and then discarded from inference:

- Ceiling risk: if the best non-research arm's pilot mean score is above
  0.85, the main tasks are too easy. Replace main tasks with harder
  reserve tasks (same strata) and re-verify gold, before the main freeze
  hash. One replacement round maximum; if the ceiling risk remains, run
  anyway and let the ceiling rule in section 9 decide.
- Floor or breakage: if research-first pilot mean is below 0.30, audit
  gold and retrieval access before the main run. A broken retrieval path
  is an ERROR, not a finding about research-first.

No other peeking. No interim look at main-set scores by arm before all
512 runs are scored. Blinded infrastructure counts (runs completed,
errors) are allowed.

## 6. Freeze

Before the main run, hash with SHA-256 and record with CET timestamp:
task prompts, gold answers with spans, atomic-check rubrics, the four arm
templates as instantiated, model identity and settings, and the
randomisation seed. The seed is derived from the first 8 hex characters
of the task-file hash, so it cannot be chosen after seeing tasks. Gold is
sealed from runners. Any change after the freeze hash voids the run and
requires a new protocol version; silent repair is falsification of the
record.

Run order: blocks of 16 tasks; within a block, all 4 arms x 16 tasks are
shuffled, so time drift, provider changes and fatigue hit all arms
evenly. If the model version changes mid-run, stop, record, and treat
completed blocks as a separate stratum or restart; never pool silently.

## 7. Scoring

Each task has exactly 4 pre-registered atomic checks, each scored 0 or 1:

1. Identity: the answer is about the right entity or document.
2. Target fact: the asked attribute is correct (number within tolerance
   and unit, where applicable).
3. Trap: the stratum trap is avoided - no namesake conflation, no
   plausible-but-wrong number, negation preserved, or missing datum not
   invented.
4. Scope: no claim beyond what the scope establishes; abstention present
   where the gold requires it.

Task score = checks passed / 4. Strict success = score 1.0. Fatal error =
trap check failed. Primary endpoint: mean task score. Secondary: strict
success rate, fatal error rate, per-stratum means (descriptive only, with
denominators), confidence calibration (stated confidence versus score),
abstention rate in the missing-data stratum, retrieval compliance rate,
and, for arm A only, citation entailment (does each cited source support
the claim attached to it), audited separately and never mixed into the
primary score. Citation presence must not earn primary points, or arm A
wins by construction.

Judging: outputs are stripped of Sources lists, URLs and retrieval
mentions, shuffled, and scored by 2 independent agent judges applying the
atomic rubric, blind to arm. Deterministic checks (exact number and unit
matching) are applied where the rubric allows, before judge opinion. A
third judge breaks disagreements. Report per-check judge agreement
(Cohen's kappa) and each judge's arm-guess accuracy against the 25%
chance level, because length and style can leak the arm despite
stripping. Judges are agents, not humans; judge error correlated with
runner error is a named limitation.

Failures: infrastructure ERROR (tool or provider failure with no answer)
gets exactly one retry. Refusal, timeout, empty answer and protocol
violation are scored as earned, with empty scoring 0, and stay in the
denominator. ERROR is never recoded as absence of ability, and a wrong
answer is never recoded as ERROR.

## 8. Cost measurement

Cost was unmeasured last time; this time it is a co-primary reporting
obligation. Per run, log:

- Wall time in seconds, start to final answer.
- Tool calls by type (queries, page opens, other). Arms B, C, D should
  log 0; any nonzero count is a compliance violation, reported.
- Tokens: provider-reported input and output tokens where available.
  Where unavailable, estimate as (characters of prompt + answer +
  retrieved text) / 4, rounded to the nearest 100, and label every such
  number ESTIMATE in every table. Estimates are never compared as exact.
- Retrieved text volume in characters, arm A.

Report per arm: median and total wall time, median and total tool calls,
median and total tokens (reported and estimated kept separate). Report
incremental cost of arm A versus the best other arm: extra median minutes
per run, and cost per additional strict success =
(total arm A minutes - total best-other minutes) / (arm A strict successes
- best-other strict successes). If the denominator is 0 or negative, this
quantity is undefined or negative and is reported as such, never as 0.
Judging and gold-construction time are reported separately as labelling
cost, with human labellers 0 stated next to it.

Cost ceiling, frozen as a value judgement: mandatory retrieval is worth
adopting for routine work only if arm A's median wall time is at most 4x
the best other arm's median. Above that, even a real accuracy gain is
classified "high-stakes only", not a routine default.

## 9. Analysis and falsifier

Primary contrast: mean task score of arm A minus the best (maximum) mean
among arms B, C, D, paired by task. Inference: bootstrap over the 128
tasks, 10,000 replicates, recomputing the maximum of B, C, D inside every
replicate so that picking the best control does not bias the interval.
Report the point difference in percentage points and the 95% bootstrap
confidence interval. Secondary pairwise contrasts (A vs B, A vs C, A vs
D) with Holm correction. No optional stopping, no post-hoc stratum
claims, no redefinition of the endpoint after seeing scores.

Power, stated as assumption, not promise: if the standard deviation of
the paired per-task difference is 0.35, n = 128 gives a standard error
near 0.031 and roughly 90% power against a true 10-point gain; if the
standard deviation is 0.45, power falls to roughly 71%. The best-of-three
maximum adds variance beyond this sketch. A null result with a wide
interval is INCONCLUSIVE, not proof of no effect.

Practical margin, frozen: 10 percentage points of mean task score versus
the best other arm. Below that, mandatory retrieval is not worth its cost
for routine work even if statistically nonzero. This margin is a value
judgement declared in advance, not a quantity estimated from data.

Verdict zones, decided before any run:

- SUPPORTED_PRACTICAL: point gain at least 10 points, 95% CI lower bound
  above 0, no ceiling (below), gold invalidations at most 8, and cost
  within the section 8 ceiling. Licensed claim: the bundle wording in
  section 1, with surrogate labels and 0 human labellers attached.
- SUPPORTED_HIGH_STAKES_ONLY: accuracy conditions met, cost ceiling
  breached.
- FALSIFIED_PRACTICAL: upper bound of the 95% CI below 10 points, or
  point gain at or below 0. The practical claim is dead for tasks of this
  shape; do not rescue it with stratum fishing or a new margin.
- INCONCLUSIVE: the CI crosses 10 points with point gain above 0, or
  gold invalidations exceed 8, or the model changed mid-run without a
  clean restart.
- NON_DIAGNOSTIC_CEILING: best other arm mean at least 0.90. The test
  failed to discriminate again; this is not equivalence and not support.
  The only licensed action is harder tasks.
- NON_DIAGNOSTIC_FLOOR: arm A mean at most 0.30 with retrieval compliance
  intact. Audit gold and task validity before any claim either way.

The falsifier in one sentence: if research-first, forced to actually
retrieve against homonym, number, negation and missing-data traps, cannot
beat the best no-retrieval control by 10 points of task score within 4x
median time, the practical research-first claim is falsified for this
task family and must be reported that way.

## 10. Schedule inside the mission window

Indicative tranches to 11:00 CET 2026-12-31, order fixed, durations
flexible: (1) author main, pilot and reserve tasks with surrogate gold;
(2) independent gold verification; (3) pilot run and ceiling gate;
(4) freeze hash; (5) 512 main runs in interleaved blocks; (6) blind
scoring and citation audit; (7) analysis against section 9 zones;
(8) report with denominators, hashes, cost table, verdict zone, and
human labellers 0 in the headline. If time runs out mid-main-run, report
completed blocks with their denominator and verdict INCONCLUSIVE; never
report a partial run as the test.

## 11. Receipts for this protocol tranche

- Skills read in full this session: anti-hallucination-protocol SKILL.md
  (225 lines, 13911 bytes) and brutal-truth-anti-sycophancy SKILL.md
  (180 lines, 10895 bytes).
- Tractatus chain (start, 7 adds, analyze, export) via
  custom.tractatus-thinking/bin/client.py chain, exit 0, session
  95c54422-4fb7-45b8-ad5a-3983a4517217, 7 propositions. Calls file
  SHA-256 b1a5e79642beb94d30dd11d9167174cb5c81512d8625533d46ff23a529c592b0,
  output SHA-256
  9378b8fc903e8cb8a5e1988844bc6dca7530c24ae369d6d141ffb66e2fec4a02.
- Sequential chain (8 thoughts, thoughtHistoryLength 1 to 8) via
  custom.sequential-thinking/bin/client.py chain, exit 0. Calls file
  SHA-256 6f557217e4a668eea0e8450830499bca3f3df11af7588bd6b284cb45f95f031e,
  output SHA-256
  20934b22cf18f6d90f546ee7b0a740aa470015e6f1844cdd8c7312ba427ac01d.
- Chain scratch files live in /tmp (tractatus-hard.json/.out,
  sequential-hard.json/.out) and are ephemeral; the hashes above are the
  durable record. No other workspace file was edited by this tranche.

---

## Streszczenie PL

Poprzedni test nie rozstrzygał niczego: 600 wymian, sufit 150/150 w
każdym ramieniu, źródło podane w prompcie, przewaga research-first
znikła, oceny zewnętrzne 7,2 i 4,7/10, bramka BLOCKED, koszt
niezmierzony, labellerzy ludzcy 0. Sufit to porażka projektu testu, nie
dowód równoważności.

Ten protokół zamraża trudny test bez źródła na tacy. Jednostka zadania:
jedno zadanie x jedno ramię = jeden przebieg, zadania sparowane między
ramionami. Mianowniki: 128 zadań głównych (32 na warstwę), 16 osobnych
zadań pilotażowych, 32 rezerwowe, 512 przebiegów głównych. Warstwy
pułapki: homonimy, dokładne liczby, negacje i brak danych (poprawna
odpowiedź to abstynencja w nazwanym zakresie, wymyślenie wartości to
błąd fatalny).

Ramiona: A research-first z obowiązkowym retrieval przed pisaniem
(minimum 3 zapytania, 2 otwarte źródła, w tym pierwotne, 1 zapytanie
falsyfikujące), B persona-first, C prose-first, D generic-specificity.
Ramiona B, C, D bez retrieval i bez narzędzi. Ten sam model, ten sam
schemat odpowiedzi, limit długości. Uczciwie: test mierzy pakiet
(instrukcja plus retrieval), nie samą kolejność słów w prompcie.

Gold labels są zastępcze: budowane przez agenta ze źródeł pierwotnych,
weryfikowane przez drugiego agenta, labellerzy ludzcy 0 i to zostaje w
nagłówku każdego raportu. Pilot ma bramkę sufitu: jeśli najlepsze ramię
bez retrieval przekracza 0,85, zadania główne wymienia się na trudniejsze
z rezerwy przed zamrożeniem hasha. Potem hash SHA-256 zadań, golda,
rubryki i szablonów; zmiana po hashu unieważnia przebieg.

Punktacja: 4 atomowe sprawdzenia na zadanie (tożsamość, fakt, pułapka,
zakres), ocena ślepa przez 2 sędziów-agentów po usunięciu cytowań,
trzeci rozstrzyga spory. Koszt mierzony zawsze: czas ścienny, wywołania
narzędzi, tokeny raportowane albo szacunkowe nazwane ESTIMATE, koszt
dodatkowego sukcesu. Sufit kosztu: mediana czasu A najwyżej 4x najlepszego
innego ramienia.

Próg praktyczny zamrożony przed przebiegiem: A musi pobić najlepsze z
ramion B, C, D o co najmniej 10 punktów procentowych średniego wyniku,
przedział ufności bootstrap 95% sparowany po zadaniach. Falsyfikator:
górna granica przedziału poniżej 10 punktów albo zysk punktowy 0 lub
mniej znaczy FALSIFIED_PRACTICAL. Sufit 0,90 w ramieniu kontrolnym znaczy
test niediagnostyczny, nie równoważność. Wynik niejednoznaczny nazywa się
INCONCLUSIVE, bez ratowania go wyborem warstwy po fakcie.
