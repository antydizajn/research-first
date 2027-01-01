# Night3 thinking chains, tranche D: a research-first test off the ceiling

Date: 2026-12-31, 02:49:18-02:49:20 CET.
Scope: thinking only. No experiment was run here, no model was
tested here, no gold was labelled here. Design, receipts and a
falsifier only. Volume of thinking is not an effect.

Starting fact, from the earlier files in this folder: research
150/150, persona 150/150, generic 150/150, prose 136/150, and
in the hard-task waves 40/40 in every arm. That is a ceiling.
The leading arms differ by 0, so the test cannot rank them,
and the incremental cost per extra correct answer is undefined
because its denominator is 0. A ceiling is a failed ruler,
not evidence for research-first and not evidence against it.

## Receipt

Method, in the required order: tractatus chain first, then
sequential chain. Chain only, no single call-tool, so history
stayed inside one server process per chain. Boot before work:
BOOT_KERNEL_PASS, manifest_sha256
5c8b814c80cc0d59bb649f810ba2357ba328fe68859a03c96fba9d3ceb18eb60,
matching the anchor in the task.

- Tractatus client:
  `~/workspace/custom-connectors/custom.tractatus-thinking/bin/client.py chain --calls-file /tmp/night3-tractatus-calls.json`
  Exit code 0. Calls 26 of 26: start, 23 add, analyze, export.
  Session: 471723c0-3dcf-4a72-be12-02d53acc2f97.
  Output 37393 bytes, stderr 0 bytes.
  Calls sha256:
  a517de7ea97af1cb0e718c6fa6e4a54a352373892e40400d92e2bcb39575e49a
  Output sha256:
  e543c16d2170a96dae2f44c087d1f2d192765333d59bac82e9b9fd8a99083b2c
  Analyze metrics as returned: 23 propositions, maximum depth 2,
  root propositions 5, average branching 3.60, atomic
  propositions 0 of 23, logical completeness 100.0 percent in
  the analyze block, bundling flagged in 12 of 23 propositions,
  17 decomposition opportunities, independence violations in
  5 branches. The export block separately said 21.7 percent
  complete and shallow structure. Both numbers are reported
  as returned. Neither measures truth.
  Errors: no call failed, exit 0, stderr empty. Inside the
  successful adds the server printed 44 independence [ERROR]
  term-reference flags and 30 [WARNING] flags. Those are
  structure complaints about shared terms between siblings,
  not execution failures, and they stay on the record: the
  decomposition is bundled, 12 of 23, not atomic.

- Sequential client:
  `~/workspace/custom-connectors/custom.sequential-thinking/bin/client.py chain --calls-file /tmp/night3-sequential-calls.json`
  Exit code 0. Calls 12 of 12, thoughtHistoryLength rising
  1 to 12, final nextThoughtNeeded false, one revision at
  thought 10 revising thought 1, one branch defeat-branches
  from thought 9. Output 4989 bytes, stderr 0 bytes.
  Calls sha256:
  4131aa4b06d7dc09d536f21cf84f94cf11b79f103dd4a1a179ed2a57b431ec26
  Output sha256:
  913e8091762144bccfecee2001221d072dfd64357dba73b28feae6500a5e0929
  Errors: none. No call failed.

Signal, named plainly: success of execution, 2 of 2 chains,
exit 0, history preserved inside each chain. Failure of
evidence: 0 of 1 experiments run, 0 model runs, 0 gold labels
in this tranche.

## Tractatus decomposition, what the test is

1 A ceiling result is a failed measurement, not evidence for
or against research-first.
1.1 150/150 and 40/40 give zero paired difference between
the leading arms.
1.2 Zero observed difference at a ceiling does not prove
equality outside the sample. Wilson 95 percent lower bounds:
150/150 is compatible with true accuracy from 0.975, 40/40
from 0.912. Equality is not shown either way.
2 Baseline at most 0.85 is a calibration gate fixed before
the main run.
2.1 Difficulty is estimated on a disjoint calibration pool,
never from the main-run answers.
2.2 Tasks are selected without looking at the research-first
arm outcome. Selecting on the treatment arm would rig the
test. Selecting hard tasks at all narrows the population:
any conclusion covers hard tasks only, and says so.
2.3 The strongest baseline arm must score at most 0.85 in
calibration, in total and per stratum. Per stratum matters:
a 0.85 mean can hide a 1.00 stratum that again cannot rank
arms.
2.4 Hard means multi-hop evidence, conflicting sources,
stale facts, near-miss entities, traps, and no-source
abstention.
2.5 Hard must not mean ambiguous wording or broken gold.
Ambiguity lowers every arm and measures the task author,
not the method.
3 Gold is independent of every arm and frozen before any
main run.
3.1 Two blind labellers label each task and a third
adjudicates disagreements.
3.2 Gold, prompts, scorer, and task hashes are frozen and
gold never enters a prompt.
3.3 Ambiguous tasks are excluded before the run by blind
criteria, with the excluded count reported.
4 Cost is a co-primary endpoint, not a footnote after
accuracy.
4.1 Cost counts input and output tokens, tool calls,
retrievals, wall seconds, and human minutes.
4.2 Report cost per correct answer and incremental cost per
extra correct answer.
4.3 Incremental cost is undefined when the correctness
difference is zero, and the zero denominator is shown. That
is exactly the ceiling case already on record.
4.4 A cost budget cap is registered before data and
breaking it defeats the claim at that budget.
5 The falsifier is registered before data and cannot move
after results.
5.1 Research-first is falsified for hard tasks if its gain
over the best baseline excludes the practical threshold.
5.2 A win only through abstention, blocking, or extra cost
beyond budget is not an improvement.
5.3 A repeated ceiling makes the test inconclusive, neither
support nor falsification.
5.4 An effect that vanishes on fresh tasks or a second
model was harness, leakage, or labeller artefact.

## Sequential plan, the test step by step

1. Freeze the claim and the population: hard tasks only,
   research-first versus the strongest baseline. Revision at
   thought 10: beating persona or prose is not enough, the
   primary contrast is the best baseline including generic
   specificity, because beating only weak arms is how a
   ceiling result can look like progress while showing
   nothing.
2. Build a candidate pool at least 3 times the main size.
   Strata: multi-hop external, local files, conflicting or
   stale sources, near-miss entities, traps, no-source
   abstention. Difficulty from evidence work, never from
   ambiguity.
3. Calibrate on a disjoint pool with independent solvers or
   pilot runs that are then discarded. Never select main
   tasks by the research-first outcome.
4. Baseline gate: strongest baseline at most 0.85 overall
   and per stratum in calibration, target band about
   0.60-0.85. Above 0.85 means redesign and recalibrate.
   Do not start the main run and hope. If the main run still
   lands above 0.95 for the best baseline, the verdict is
   inconclusive ceiling, back to calibration, counted for
   neither side. A main-run baseline of 0.86-0.95 is a gate
   miss on the record and downgrades any claim.
5. Size for a stated effect, computed here, unpaired
   approximation, alpha 0.05, power 0.80: 0.75 to 0.85 needs
   about 248 tasks per arm, 0.80 to 0.85 needs about 903.
   So either register a practical threshold near 10 points
   with about 300 paired tasks, or pay for about 900 tasks
   to chase 5 points. Paired analysis may help, but the
   correlation is not assumed for free. The sequential chain
   said 247 and 902 from memory of the formula, the computed
   ceilings are 248 and 903, the computed values stand.
6. Gold: two blind labellers, third adjudicator, agreement
   reported with its denominator, for example kappa and raw
   agreement x/y. If agreement is too low to trust, repair
   gold before runs, never after seeing arm results.
   Ambiguous tasks excluded blind before runs, excluded
   count shown. Freeze gold, task, prompt and scorer hashes.
7. Pre-register arms, budgets, stopping: matched instruction
   length and tool budget, abstentions, blocks and schema
   errors stay in the denominator, no peeking for efficacy,
   halt only for leakage or harness defect, any repair is a
   new version never pooled with the old.
8. Cost ledger from the first run: input tokens, output
   tokens, tool calls, retrievals, wall seconds, human
   minutes, per arm and per task. Report cost per correct
   and incremental cost per extra correct versus the best
   baseline. Register the cap before data, for example cost
   per correct at most 1.5 times the best baseline, the
   exact cap is a decision to freeze, not a fact. Breaking
   the cap defeats the claim at that budget even if accuracy
   rises. Also show the accuracy-cost Pareto points, so a
   cheaper arm at equal accuracy is visible, as generic was
   at the ceiling.
9. Score blind to arm: correctness against frozen gold,
   unsupported claims, omissions, abstention, blocking.
   Analyse paired by task, bootstrap interval for
   research-first minus best baseline, Holm correction for
   secondary contrasts, interval bounds stated for any null.
   A null is never called equivalence unless a TOST-style
   interval sits inside a registered margin, for example
   plus/minus 5 points.
10. Defeat branches: gain interval excluding the practical
    threshold, equivalence inside the margin, cost cap
    broken, or a win only by abstaining, each falsifies the
    claim for hard tasks at that budget. Supported only if
    the point estimate reaches the threshold, the interval
    is wholly above zero, and cost stays in budget.
    Anything else is inconclusive with bounds stated.
11. Replicate on fresh tasks and a second model before any
    general sentence. Publish protocol hash, task hashes,
    prompts, scorer, raw runs, failures and the cost ledger
    so a hostile reader can rerun the defeat.

## Conclusion EN

The ceiling was not bad luck, it was the design: tasks the
best baseline already solves cannot show whether research
helps, and at 150/150 the cost per extra correct answer does
not even exist. The fix is a gate, not more volume of the
same tasks: calibrate difficulty on a disjoint pool, refuse
to start while the strongest baseline is above 0.85 overall
or in any stratum, freeze independent gold before runs,
ledger cost as a co-primary endpoint with a registered cap,
and register the falsifier against the best baseline before
data. Until that grid runs, the honest sentence stays:
whether research-first improves outcomes off the ceiling is
untested, and its cost at scale is unmeasured. These chains
only make the next test harder to dodge.

---

# Noc3 łańcuchy myślenia, transza D: test research-first poza sufitem

Data: 2026-12-31, 02:49:18-02:49:20 CET.
Zakres: samo myślenie. Żaden eksperyment tu nie poszedł,
żaden model nie był tu testowany, żadne gold nie powstało.
Projekt, receipti i falsyfikator. Wolumen myślenia to nie
efekt.

Fakt startowy z wcześniejszych plików w tym folderze:
research 150/150, persona 150/150, generic 150/150, prose
136/150, a w falach trudnych zadań 40/40 w każdym ramieniu.
To jest sufit. Czołowe ramiona różnią się o 0, więc test nie
umie ich ustawić w kolejności, a koszt dodatkowej poprawnej
odpowiedzi jest nieokreślony, bo jego mianownik wynosi 0.
Sufit to zepsuta linijka, nie dowód za research-first ani
przeciw niemu.

## Receipt

Metoda, w wymaganej kolejności: najpierw tractatus chain,
potem sequential chain. Tylko chain, zero pojedynczych
call-tool, historia w jednym procesie serwera na łańcuch.
Boot przed pracą: BOOT_KERNEL_PASS, manifest_sha256
5c8b814c80cc0d59bb649f810ba2357ba328fe68859a03c96fba9d3ceb18eb60,
zgodny z kotwicą z zadania.

- Klient tractatus: exit 0, wywołania 26/26, start, 23 add,
  analyze, export. Sesja
  471723c0-3dcf-4a72-be12-02d53acc2f97. Wyjście 37393 B,
  stderr 0 B. Hash wywołań a517de7e, hash wyjścia e543c16d,
  pełne hashe w części angielskiej wyżej.
  Metryki analyze: 23 propozycje, głębokość 2, korzenie 5,
  rozgałęzienie 3,60, atomowe 0/23, kompletność 100,0% w
  bloku analyze, bundling 12/23, 17 okazji dekompozycji,
  naruszenia niezależności w 5 gałęziach. Export osobno
  podał 21,7% kompletności i płytką strukturę. Obie liczby
  raportowane jak zwrócone, żadna nie mierzy prawdy.
  Błędy: żadne wywołanie nie padło. W środku udanych add
  serwer wydrukował 44 flagi [ERROR] niezależności i 30 flag
  [WARNING]. To skargi na strukturę, nie awarie wykonania,
  i zostają w zapisie: dekompozycja jest zbundlowana 12/23,
  nie atomowa.
- Klient sequential: exit 0, wywołania 12/12,
  thoughtHistoryLength 1 do 12, finał nextThoughtNeeded
  false, rewizja myśli 1 w myśli 10, gałąź defeat-branches
  z myśli 9. Wyjście 4989 B, stderr 0 B. Hash wywołań
  4131aa4b, hash wyjścia 913e8091, pełne hashe wyżej.
  Błędy: brak.

Sygnał wprost: sukces wykonania 2/2 łańcuchów, porażka
dowodu: 0/1 eksperymentów, 0 przebiegów modelu, 0 etykiet
gold w tej transzy.

## Wniosek PL

Sufit nie był pechem, był projektem: zadania, które najlepszy
baseline już rozwiązuje, nie pokażą, czy research pomaga, a
przy 150/150 koszt dodatkowej poprawnej odpowiedzi w ogóle
nie istnieje. Naprawa to bramka, nie większy wolumen tych
samych zadań. Trudność kalibrowana na rozłącznej puli. Zakaz
startu, dopóki najsilniejszy baseline jest powyżej 0,85 w
całości albo w którejkolwiek warstwie, pas docelowy około
0,60-0,85. Gold niezależne, dwóch ślepych labellerów i
trzeci rozjemca, zamrożone hashami przed przebiegami, nigdy
w prompcie. Koszt jako współgłówny punkt końcowy: tokeny
wejścia i wyjścia, wywołania narzędzi, retrieval, sekundy,
minuty człowieka, koszt na poprawną i przyrostowy koszt na
dodatkową poprawną, z limitem zarejestrowanym przed danymi,
na przykład co najwyżej 1,5 raza koszt najlepszego baseline
na poprawną, dokładny limit do zamrożenia decyzją, nie fakt.
Rozmiar: 0,75 do 0,85 wymaga około 248 zadań na ramię, 0,80
do 0,85 około 903, więc albo próg praktyczny około 10 punktów
i około 300 zadań parowanych, albo około 900 zadań za 5
punktów. Falsyfikator przeciw najlepszemu baseline, nie
przeciw słabym ramionom: przedział zysku wykluczający próg,
równoważność w marginesie, złamany limit kosztu albo wygrana
tylko wstrzymywaniem się obalają twierdzenie dla trudnych
zadań przy tym budżecie. Ponowny sufit powyżej 0,95 w głównym
przebiegu znaczy test nierozstrzygający i powrót do
kalibracji, nie punkt dla żadnej strony. Dopóki ta siatka nie
pójdzie, uczciwe zdanie zostaje: czy research-first poprawia
wyniki poza sufitem, tego nie przetestowałyśmy, a koszt w
skali jest niezmierzony.
