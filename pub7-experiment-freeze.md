# Q0 v13 experiment freeze, prepared 2027-01-02 / Zamrożenie eksperymentu Q0 v13, przygotowane 2027-01-02

Status, stated before any detail: this file is the freeze text prepared
for sign-off. It is not yet a completed freeze, it recruits nobody, it
sends nothing, and it starts no confirmatory run. It becomes the freeze
only when the sign-off slots in section 8 are filled, the filled text is
hashed, and the hash receipt is anchored outside the agent's write
access, all before the first confirmatory arm run. Until then the
experiment is a protocol, and tomorrow's publication may describe it
only as a protocol. Current denominators, unchanged by this file:
task pool 0 of 344, gold packets 0 of 344, raters recruited 0 of 16,
adjudicators recruited 0 of 4, human labels of the study's own answers
0, external anchor 0.

Sources used, read for this file and not edited: `pub4-freeze-candidate.md`,
`pub4-etap-b.md`, `pub4-power-results.json`, `pub-etap-b.md`,
`pub-etap-b-rekrutacja-projekt.md`, `pub-etap-b-decyzje-model-kotwica.md`,
`q0-experiment/v13/PROTOCOL-v13-EN.md`,
`q0-experiment/v13/PROTOCOL-v13-PL.md`,
`q0-experiment/v13/v13-cost-schedule-results.md`, and the deposit
checklists in the goal files `pub-04-checklist-jutro-2027-01-03.md` and
`pub-07-zenodo-pakiet-2027-01-03.md`. The manuscript package was not
edited for this file and nothing was pushed.

## EN

### 1. Design being frozen

- Design: Q0 v13, section 13 ordering design. Two arms,
  research-first against prose-first, equal retrieval access, equal
  tool-call and time budgets, same model, model version and
  temperature in both arms. The POWER-REPAIR design is deferred and
  its numbers are not interchangeable with these.
- Estimand: paired difference in the proportion of correct answers,
  research-first minus prose-first, on tasks drawn from a frozen pool
  of factual questions requiring an external source.
- Size: n = 312 complete pairs, pool 344 tasks including a pre-drawn
  reserve of 32 in fixed order. Planning assumptions, not measurements:
  prose-first correct rate p2 in {0.50, 0.65}, discordant share psi in
  {0.20, 0.30, 0.40}. Psi at most 0.40 is load-bearing and unmeasured.
- Outcome: binary correctness against a gold source packet sealed
  before either arm runs; borderline counts as incorrect in the
  primary analysis. Interval: Newcombe hybrid score interval for a
  paired difference, two-sided alpha 0.05, 95 percent interval.
  Primary analysis by randomised arm regardless of compliance;
  per-protocol secondary.
- Measurement gates: Cohen kappa at least 0.60, at most 2 retraining
  and relabelling cycles, then the run is a failed measurement.
  Stripping-leak gate: 20 arm guesses per rater after rating; pooled
  accuracy above 0.60 with a 95 percent Wilson lower bound above 0.50
  demotes the primary claim to exploratory.
- Missingness: replacement from the reserve only before an answer
  exists, in pre-drawn order, blind to outcome. Loss after an answer
  exists is counted per arm, never replaced; arm-differential loss
  above 2 percentage points adds best-case and worst-case bounds.
- No optional stopping, no interim unblinding, no re-sizing after the
  arms start. Any change after the first confirmatory run without a
  dated deviation entry makes the run exploratory, whatever the
  interval says.

### 2. Decision rule, repaired wording

The rule itself is Option A from `pub4-freeze-candidate.md` section 3,
kept unchanged. What is repaired is what the rule may be said to be
powered for. Exactly one label per run:

| Label | Rule |
|---|---|
| PASS | Point estimate at least 0.10 AND interval lower bound above 0 |
| FAIL | Interval upper bound below 0.10 |
| INCONCLUSIVE | Neither of the above |

Power statements frozen with the rule, exact enumeration of all
5,159,805 paired tables at n = 312, grid p2 in {0.50, 0.65} and
psi in {0.20, 0.30, 0.40}, from `pub4-power.py` and
`pub4-power-results.json`:

- Detection, lower bound above 0, at a true difference of exactly
  0.10: probability 0.8059 to 0.9844. This is the quantity n = 312 is
  sized for; the analytic formula gives 311.59 at psi = 0.40, ceiling
  312.
- PASS at a true difference of exactly 0.10: probability 0.4825 to
  0.4894, about 0.48. This is boundary behaviour of a point-estimate
  threshold sitting on the true value, not power. Quoting 0.80 power
  next to PASS at exactly 10 percentage points is an error, and this
  freeze forbids that sentence in any report, abstract or announcement
  derived from the run.
- Larger n does not repair PASS at 0.10: Monte Carlo, 400,000 draws
  per scenario, seed 20270102, PASS 0.4963 to 0.5064 at n = 624, 1248
  and 2496. The ceiling is near 0.50 at any n.
- PASS with probability at least 0.80 needs a design alternative above
  the threshold: at least 0.1304 at psi = 0.40, 0.1264 at psi = 0.30,
  0.1215 at psi = 0.20; across the whole grid at least 0.131,
  practically 0.135 or 0.15. At a true 0.15, PASS probability is
  0.9206 to 0.9815. At a true 0.13 the worst grid scenario gives PASS
  0.7965, below 0.80.
- At a true difference of 0, false detection is about 0.025 and FAIL
  probability is 0.8017 to 0.9770. The design can say no. FAIL is
  evidence against a 10 percentage point effect at this interval
  level, not evidence of zero effect. PASS is not evidence that the
  lower bound reaches 0.10. No equivalence claim is licensed.
- Outside the grid the promise ends: at psi = 0.50, 0.60 and 0.80,
  detection at a true 0.10 falls to 0.7111, 0.6293 and 0.5068, and
  the analytic n for detection power 0.80 rises to 391, 469 and 626.
  Attrition below 312 complete pairs eats detection power with no
  slack at psi = 0.40: Monte Carlo detection 0.8055 at 312 complete
  pairs, 0.7850 at 296, 0.7620 at 280, 0.7311 at 260, while PASS
  stays near 0.49 throughout, which is the same boundary fact again.

Option B, the four-zone rule with the main claim reduced to an effect
above 0, is not adopted in this freeze. Switching to it after sign-off
requires reissuing this file before the anchor, never a silent edit.

### 3. Rater balance, 16 raters

- Records: 312 pairs times 2 arms = 624 stripped records. Exactly
  2 independent raters per record, 1,248 ratings before adjudication.
- Load per rater: exactly 78 records, exactly 39 of arm A and 39 of
  arm B. Exact arm balance replaces the earlier 35 to 43 tolerance;
  the synthetic run in `pub4-etap-b.md` section 4 shows 39/39 is
  attainable, so the tolerance is not needed.
- Hard constraints: no rater sees both arms of the same task, so each
  task occupies 4 distinct raters; any rater pair co-rates at most
  8 records, against a mean of 5.2 co-ratings per pair over 120 pairs;
  presentation order shuffled per rater under a recorded seed.
- Reading load: task plus stripped answer characters, balanced by
  minimising the largest deviation from mean load. Acceptance rule for
  the real assignment: every hard constraint satisfied in independent
  verification inside the code, and maximum character-load deviation
  at most 2 percent of the mean. Synthetic receipt for scale only:
  deviation 241 characters on a mean of 18,340.25, 1.31 percent,
  loads 18,104 to 18,581, 0 violations, pair co-ratings 1 to 8. That
  receipt proves the model and verifier, not the real assignment.
- Solver procedure, mandatory as written: OR-Tools CP-SAT 9.15.6755,
  interpreter `./ortools-venv/bin/python` in the research-first-article
  folder, code `pub4-assignment.py`, two phases, feasibility first,
  then load optimisation with a hint from phase 1. Single-phase
  optimisation returned UNKNOWN at 90 seconds on the synthetic input;
  two-phase returned feasibility OPTIMAL in 18.71 seconds and FEASIBLE
  within a 120 second total limit, optimum not proven. First seed
  20270102; if the acceptance rule is not met, seeds 20270103 and
  20270104 in order, each with its own receipt, until met or until a
  threshold change is entered in the deviation log before rating
  starts.
- Blinding boundary for exact balance: arm codes A and B exist only in
  the coordinator-held solver input and key. Raters receive blind
  identifiers, task, stripped answer, rubric and gold packet only.
  The coordinator key and blind-id seed are generated at freeze,
  stored outside the repository, and never written into this package.
  Arm counts per rater are reported after unblinding beside kappa,
  as a check that the frozen 39/39 held, not as a substitute for it.
- Adjudicators: a separate pool of 4, none of whom rated the record
  they adjudicate. Split-rate arithmetic scenarios, not predictions:
  at 10, 20 and 30 percent of records split, adjudication load is
  62, 125 and 187 records.
- Dropout: a rater who withdraws before rating anything is replaced
  from the reserve list and the assignment is recomputed in full with
  a new receipt, before rating starts. Withdrawal after rating has
  started is a deviation entered before unblinding; unfinished records
  go to a replacement rater under the same hard constraints where
  attainable, the resulting imbalance is reported per rater, and no
  rating is imputed, deleted for disagreement, or silently reassigned
  to an adjudicator.

### 4. Recruitment, 16 raters plus 4 adjudicators

- Target: 16 raters and 4 adjudicators, 20 people, all distinct.
  Recruited today: 0 of 20. Sixteen solver slots are not sixteen
  people; independence is recorded by name to the coordinator, and
  the registry stays outside the public package.
- Eligibility, frozen in form: reads Polish and English at task level;
  available for the full load, 78 records inside a 48 hour rating
  window, planned as 3 sessions of 104 minutes at the 4 minutes per
  label assumption, plus one 60 minute coordinator-led onboarding;
  consents to binary judgements against a gold packet, one written
  reason sentence for borderline calls, and the 20-guess leak check
  at the end.
- Exclusions: author of pool tasks or gold packets for tasks she would
  rate; executor of either arm; anyone who has seen arm answers or
  their sources before rating; co-author of the article or anyone with
  a named conflict of interest in the result. Exclusions are checked
  before assignment, not after.
- Yield arithmetic, expectation only, not a promise: to confirm
  16 raters at acceptance yields 0.5, 0.7 and 0.9 the coordinator
  contacts about 32.0, 22.9 and 17.8 people in expectation; for all
  20 people at the same yields, about 40.0, 28.6 and 22.2 contacts.
  A named reserve list is recruited at the same time; a reserve rater
  costs one onboarding hour plus any load actually shifted, and using
  one triggers the full reassignment rule in section 3.
- Not frozen here and not to be improvised at invitation time:
  recruitment channel, pay rate, contract form, personal-data handling,
  and the exact invitation text. No invitation is sent without the
  exact text, the named channel, and Paulina's word on that text.
  The information paragraph for raters already drafted in
  `pub-etap-b-rekrutacja-projekt.md` promises no pay, deadline or
  record count, and stays that way until the slots in section 8 are
  signed.

### 5. Budget, three separate envelopes

The three envelopes are different quantities. Adding them into one
number, or charging rater pay to the incremental envelope, is a
category error this freeze names in advance.

Envelope 1, incremental arm cost, the cost claim: at most 50 PLN per
additional correct answer, research-first minus prose-first, numerator
and denominator reported separately; if the effect is 0 or negative
the ratio is undefined and is not reported as a saving. At n = 312 and
a true 0.10 effect the expected additional correct answers number
31.2, so the limit corresponds to about 1,560 PLN of incremental
spend in expectation; the rejected options were 10 and 200 PLN per
additional correct answer, about 312 and 6,240 PLN on the same
arithmetic. This limit is a product decision with no evidence base in
the package and is named as one. Companion caps: median wall-clock per
task and mean tool calls per task in research-first each at most
1.25 times prose-first, distributions reported. Token cost counts only
from provider receipts in the `pub-token-receipt-schema.json` format;
no receipts means the cost claim is BLOCKED, not zero. Model, price
list date and price source are sign-off slots; a model chosen without
token receipts closes this envelope as BLOCKED by choice.

Envelope 2, human labelling, reported in total outside the increment
because it is near-equal between arms by construction: rating time
1,248 ratings at 4 minutes = 83.2 hours, plus onboarding 16 hours,
equals 99.2 paid hours for the 16 raters, however sessions are
arranged. Adjudicators: 4 onboarding hours plus 4.13, 8.33 or
12.47 rating hours at split rates 10, 20 and 30 percent. Total human
time 107.33, 111.53 or 115.67 hours in those scenarios. The pay rate
is a sign-off slot, not a market claim; arithmetic scenarios for the
total human envelope:

| Rate scenario | Split 10 percent | Split 20 percent | Split 30 percent |
|---|---:|---:|---:|
| 25 PLN per hour | 2,683 PLN | 2,788 PLN | 2,892 PLN |
| 50 PLN per hour | 5,367 PLN | 5,577 PLN | 5,783 PLN |
| 75 PLN per hour | 8,050 PLN | 8,365 PLN | 8,675 PLN |
| 100 PLN per hour | 10,733 PLN | 11,153 PLN | 11,567 PLN |

For scale, the 16 raters alone at 50 PLN per hour cost 4,960 PLN.
Retraining after a failed kappa gate, coordinator time beyond
onboarding, platform fees, taxes and contract costs are not in this
table and must be priced in the sign-off slot before invitations;
an unpriced line is named unpriced, never treated as zero.

Envelope 3, model and tool spend in total: not freezable as a number
until the model and price list are signed. What is frozen is the
accounting: per-arm token receipts, tool calls and wall-clock for all
624 answers, reported beside the incremental ratio. Total model spend
is not the 1,560 PLN figure; that figure caps the difference between
arms in expectation, not the bill.

### 6. Schedule to tomorrow's publication, protocol only

Today is Saturday 2027-01-02. Tomorrow, Sunday 2027-01-03, is the
planned deposit of the article package. The experiment enters that
publication as a frozen-ready protocol with open people slots, nothing
more. Order is part of the protocol; a step without a receipt is not
done, however done it looks.

2027-01-02, today, before any deposit step:

1. Sign-off decision on this file: Option A as written, budget rate
   slot, model slot, or an explicit decision to deposit with those
   slots still open and named open in the record. Silence is not
   sign-off.
2. Verify the deposit bytes on the day from the current manifest and
   hash, not from numbers copied into older checklists; this file
   deliberately carries no zip hash, so it cannot go stale against
   the package.
3. Confirm the experiment wording allowed tomorrow: protocol prepared,
   decision rule and power as in section 2, pool 0 of 344, gold 0 of
   344, recruited 0 of 20, token cost unmeasured, no confirmatory run,
   no efficacy claim. Any sentence claiming PASS power 0.80 at exactly
   10 percentage points stops the deposit text until removed.

2027-01-03, deposit day, gates in order:

1. Paulina's word on the exact deposit scope, recorded verbatim with
   date and time CET.
2. Gate v2 state checked as the checklists require; if it is BLOCKED
   in the defined sense, deposit proceeds only under Paulina's
   explicit waiver for the exact scope, recorded as a waiver, never
   as a PASS.
3. Form filled from the prepared metadata, licence field screenshotted
   before publishing because that field is irreversible, preview read
   in full, including author disclosure.
4. Publish, then receipt: DOI, record address, date and time CET,
   file name and hash, licence as shown. Readback as an outsider:
   download, compare hash, unpack, verify the deposit manifest.
   Without readback the status is deposit unconfirmed.
5. Announcement is a separate gate: exact text shown to Paulina,
   channel named, her word on that text, platform AI label where the
   channel provides one, the word deposited, not published in a
   journal. Readback link recorded.

After publication, the experiment clock starts only at T0, defined as
sign-off complete plus hash anchored outside agent write access. The
99 hour elapsed model from the protocol, durations as planning
assumptions, then reads: protocol freeze hours 0 to 4, task pool build
4 to 16 with rater recruitment running in parallel from hour 4,
gold seal 16 to 19, arm runs 19 to 25, rating window 48 hours at
28 to 76, kappa analysis 76 to 80, redteam 80 to 88, manuscript update
88 to 96, package 96 to 99. Two named mismatches: coordinator
onboarding of 16 raters at 60 minutes each competes with pool building
and gold sealing for the same coordinator, so a second coordinator or
a rescheduled onboarding block is a sign-off slot; and the rating
window start is committed only when pool and gold are sealed, 20
people are recruited under the exclusion rules, and the solver
assignment exists on real stripped records. Recruitment slipping past
hour 28 moves the finish hour for hour. No calendar date for the
rating window is promised in tomorrow's publication.

Mandatory sequence inside the run, no reordering: pool built, pool
validator run with executor names, origin attestation signed by pool
authors, pool hash recorded, draw seed generated, gold sealed, arms
run, records stripped, solver assignment on real records, rating,
leak guesses, kappa gate, adjudication, unblinding, analysis by the
frozen code.

### 7. What this freeze does not show

One model, one version, one pool, one corpus snapshot: the estimand is
local, and generalisation is a new run, not a sentence. Psi and p2 are
assumptions. Correctness against a gold packet measures agreement with
that packet; packet errors are shared measurement error and the packet
audit trail is part of the freeze. The interceptor is not part of this
contrast and was not deployed; the gate claim stays dropped to a
limitation unless its own pilot limits are frozen separately. Nothing
here shows that research-first works.

### 8. Sign-off slots, all required before T0

- [ ] Decision rule Option A accepted as written, or this file reissued
- [ ] Pool authors and gold authors named, executors of the arms named,
      origin attestation form agreed
- [ ] Model, exact version, temperature, tool-call and time budgets,
      retrieval corpus snapshot date and hash
- [ ] Price list date and source; token receipt format confirmed with
      the provider, or cost claim accepted as BLOCKED by choice
- [ ] Rater pay rate, contract form, personal-data handling,
      coordinator, platform, tax and retraining lines priced
- [ ] Recruitment channel and exact invitation text approved by Paulina
- [ ] Second coordinator or rescheduled onboarding block decided
- [ ] External anchor system named, outside agent write access,
      hash receipt stored there before the first arm run
- [ ] Deviation log opened empty, dated, beside this file

Signatures and date: ______________________

## PL

### 1. Projekt do zamrożenia

- Projekt: Q0 v13, projekt porządku z sekcji 13. Dwa ramiona,
  research-first przeciw prose-first, równy dostęp do pobierania,
  równe budżety wywołań narzędzi i czasu, ten sam model, wersja modelu
  i temperatura w obu ramionach. Projekt POWER-REPAIR jest odroczony,
  a jego liczby nie są wymienne z tymi.
- Estymand: różnica sparowana odsetka poprawnych odpowiedzi,
  research-first minus prose-first, na zadaniach losowanych
  z zamrożonej puli pytań faktycznych wymagających źródła zewnętrznego.
- Rozmiar: n = 312 kompletnych par, pula 344 zadania, w tym wcześniej
  wylosowana rezerwa 32 w ustalonej kolejności. Założenia
  planistyczne, nie pomiary: odsetek poprawnych prose-first p2
  w {0,50, 0,65}, udział niezgodności psi w {0,20, 0,30, 0,40}.
  Psi co najwyżej 0,40 jest nośne i niezmierzone.
- Wynik: poprawność binarna wobec pakietu źródeł gold
  zapieczętowanego przed startem obu ramion; graniczna liczy się jako
  niepoprawna w analizie głównej. Przedział: hybrydowy przedział
  wynikowy Newcombe'a dla różnicy sparowanej, alfa dwustronne 0,05,
  przedział 95 procent. Analiza główna według wylosowanego ramienia
  niezależnie od zgodności z procedurą; per-protocol drugorzędna.
- Bramki pomiaru: kappa Cohena co najmniej 0,60, co najwyżej 2 cykle
  przeszkolenia i ponownego etykietowania, potem przebieg jest
  nieudanym pomiarem. Bramka wycieku ogołocenia: 20 zgadywań ramienia
  na oceniającą po ocenianiu; trafność łączna powyżej 0,60 przy dolnej
  granicy Wilsona 95 procent powyżej 0,50 degraduje twierdzenie główne
  do eksploracyjnego.
- Braki: zastąpienie z rezerwy tylko przed powstaniem odpowiedzi,
  w kolejności wylosowanej wcześniej, bez wiedzy o wyniku. Utrata po
  powstaniu odpowiedzi jest liczona na ramię i nigdy nie zastąpiona;
  różnicowa utrata powyżej 2 punktów procentowych dokłada granice
  najlepszego i najgorszego przypadku.
- Zero opcjonalnego zatrzymywania, zero odślepiania w trakcie, zero
  zmiany n po starcie ramion. Każda zmiana po pierwszym przebiegu
  potwierdzającym bez datowanego wpisu w dzienniku odstępstw czyni
  przebieg eksploracyjnym, cokolwiek mówi przedział.

### 2. Reguła decyzyjna, naprawione brzmienie

Sama reguła to opcja A z `pub4-freeze-candidate.md` sekcja 3, bez
zmian. Naprawione jest to, co wolno powiedzieć o jej mocy. Dokładnie
jedna etykieta na przebieg:

| Etykieta | Reguła |
|---|---|
| PASS | Oszacowanie co najmniej 0,10 ORAZ dolna granica przedziału powyżej 0 |
| FAIL | Górna granica przedziału poniżej 0,10 |
| NIEROZSTRZYGNIETE | Żadna z powyższych |

Twierdzenia o mocy zamrożone z regułą, dokładna enumeracja wszystkich
5 159 805 tabel sparowanych przy n = 312, siatka p2 w {0,50, 0,65}
i psi w {0,20, 0,30, 0,40}, z `pub4-power.py` i
`pub4-power-results.json`:

- Wykrycie, dolna granica powyżej 0, przy prawdziwej różnicy dokładnie
  0,10: prawdopodobieństwo 0,8059 do 0,9844. To jest wielkość, na
  którą policzone jest n = 312; wzór analityczny daje 311,59 przy
  psi = 0,40, sufit 312.
- PASS przy prawdziwej różnicy dokładnie 0,10: prawdopodobieństwo
  0,4825 do 0,4894, około 0,48. To zachowanie na granicy progu
  punktowego leżącego na prawdziwej wartości, nie moc. Cytowanie mocy
  0,80 obok PASS przy dokładnie 10 punktach procentowych jest błędem
  i to zamrożenie zakazuje tego zdania w każdym raporcie, abstrakcie
  i ogłoszeniu pochodzącym z przebiegu.
- Większe n nie naprawia PASS przy 0,10: Monte Carlo, 400 000 prób na
  scenariusz, ziarno 20270102, PASS 0,4963 do 0,5064 przy n = 624,
  1248 i 2496. Sufit jest blisko 0,50 przy każdym n.
- PASS z prawdopodobieństwem co najmniej 0,80 wymaga alternatywy
  projektowej powyżej progu: co najmniej 0,1304 przy psi = 0,40,
  0,1264 przy psi = 0,30, 0,1215 przy psi = 0,20; w całej siatce co
  najmniej 0,131, praktycznie 0,135 albo 0,15. Przy prawdziwym 0,15
  prawdopodobieństwo PASS to 0,9206 do 0,9815. Przy prawdziwym 0,13
  najgorszy scenariusz siatki daje PASS 0,7965, pod 0,80.
- Przy prawdziwej różnicy 0 fałszywe wykrycie to około 0,025,
  a prawdopodobieństwo FAIL to 0,8017 do 0,9770. Projekt umie
  powiedzieć nie. FAIL jest dowodem przeciw efektowi 10 punktów
  procentowych na tym poziomie przedziału, nie dowodem zerowego
  efektu. PASS nie jest dowodem, że dolna granica sięga 0,10. Żadna
  równoważność nie jest licencjonowana.
- Poza siatką obietnica się kończy: przy psi = 0,50, 0,60 i 0,80
  wykrycie przy prawdziwym 0,10 spada do 0,7111, 0,6293 i 0,5068,
  a analityczne n dla mocy wykrycia 0,80 rośnie do 391, 469 i 626.
  Atrycja poniżej 312 kompletnych par zjada moc wykrycia bez zapasu
  przy psi = 0,40: wykrycie Monte Carlo 0,8055 przy 312 kompletnych
  parach, 0,7850 przy 296, 0,7620 przy 280, 0,7311 przy 260, a PASS
  zostaje blisko 0,49 przez cały zakres, co jest tym samym faktem
  granicznym jeszcze raz.

Opcja B, reguła czterostrefowa z twierdzeniem głównym obniżonym do
efektu powyżej 0, nie jest przyjęta w tym zamrożeniu. Przejście na nią
po podpisie wymaga ponownego wydania tego pliku przed kotwicą, nigdy
cichej edycji.

### 3. Balans oceniających, 16 oceniających

- Rekordy: 312 par razy 2 ramiona = 624 ogołocone rekordy. Dokładnie
  2 niezależne oceniające na rekord, 1248 sądów przed adjudykacją.
- Obciążenie na oceniającą: dokładnie 78 rekordów, dokładnie 39
  ramienia A i 39 ramienia B. Dokładny balans ramion zastępuje
  wcześniejszą tolerancję 35 do 43; przebieg syntetyczny
  z `pub4-etap-b.md` sekcja 4 pokazuje, że 39/39 jest osiągalne, więc
  tolerancja nie jest potrzebna.
- Ograniczenia twarde: żadna oceniająca nie widzi obu ramion tego
  samego zadania, więc każde zadanie zajmuje 4 różne oceniające; każda
  para oceniających współocenia co najwyżej 8 rekordów, przy średniej
  5,2 współoceny na parę przy 120 parach; kolejność prezentacji
  tasowana na oceniającą pod zapisanym ziarnem.
- Obciążenie czytaniem: znaki zadania i ogołoconej odpowiedzi,
  balansowane minimalizacją największego odchylenia od średniej.
  Reguła akceptacji prawdziwego przydziału: wszystkie ograniczenia
  twarde spełnione w niezależnej weryfikacji w kodzie oraz maksymalne
  odchylenie obciążenia znakowego co najwyżej 2 procent średniej.
  Receipt syntetyczny tylko dla skali: odchylenie 241 znaków przy
  średniej 18 340,25, czyli 1,31 procent, obciążenia 18 104 do
  18 581, naruszeń 0, współoceny par od 1 do 8. Ten receipt dowodzi
  modelu i weryfikatora, nie prawdziwego przydziału.
- Procedura solvera, obowiązkowa tak jak napisana: OR-Tools CP-SAT
  9.15.6755, interpreter `./ortools-venv/bin/python` w folderze
  research-first-article, kod `pub4-assignment.py`, dwie fazy,
  najpierw wykonalność, potem optymalizacja obciążenia z hintem
  z fazy 1. Optymalizacja jednofazowa dała UNKNOWN po 90 sekundach na
  wejściu syntetycznym; dwufazowa dała wykonalność OPTIMAL w 18,71
  sekundy i FEASIBLE w łącznym limicie 120 sekund, optimum
  nieudowodnione. Pierwsze ziarno 20270102; jeśli reguła akceptacji
  nie jest spełniona, ziarna 20270103 i 20270104 w tej kolejności,
  każde z własnym receiptem, aż do spełnienia albo do zmiany progu
  wpisanej do dziennika odstępstw przed startem oceniania.
- Granica zaślepienia przy dokładnym balansie: kody ramion A i B
  istnieją tylko w wejściu solvera i kluczu koordynatorki. Oceniające
  dostają tylko ślepe identyfikatory, zadanie, ogołoconą odpowiedź,
  rubrykę i pakiet gold. Klucz koordynatorki i ziarno ślepych
  identyfikatorów powstają przy zamrożeniu, są przechowywane poza
  repozytorium i nigdy nie wpisywane do tego pakietu. Liczby ramion
  na oceniającą są raportowane po odślepieniu obok kappa, jako
  sprawdzenie, że zamrożone 39/39 wytrzymało, nie jako jego
  zastępstwo.
- Adjudykatorki: osobna pula 4, żadna nie oceniała rekordu, który
  adjudikuje. Scenariusze arytmetyczne udziału podziałów, nie
  przewidywania: przy 10, 20 i 30 procentach rekordów z podziałem
  obciążenie adjudykacji to 62, 125 i 187 rekordów.
- Rezygnacja: oceniająca, która wycofuje się przed ocenieniem
  czegokolwiek, jest zastępowana z listy rezerwowej, a przydział jest
  przeliczany w całości z nowym receiptem, przed startem oceniania.
  Wycofanie po starcie oceniania jest odstępstwem wpisanym przed
  odślepieniem; niedokończone rekordy idą do oceniającej zastępczej
  pod tymi samymi ograniczeniami twardymi, o ile osiągalne, wynikająca
  nierównowaga jest raportowana na oceniającą, a żaden sąd nie jest
  imputowany, usuwany za niezgodę ani po cichu przekazywany
  adjudykatce.

### 4. Rekrutacja, 16 oceniających i 4 adjudykatorki

- Cel: 16 oceniających i 4 adjudykatorki, 20 osób, wszystkie różne.
  Zrekrutowanych dziś: 0 z 20. Szesnaście slotów solvera to nie
  szesnaście osób; niezależność jest zapisywana z nazwiska
  u koordynatorki, a rejestr zostaje poza pakietem publicznym.
- Kryteria, zamrożone co do formy: czyta po polsku i po angielsku na
  poziomie zadań; dostępna na pełne obciążenie, 78 rekordów w oknie
  oceniania 48 godzin, planowane jako 3 sesje po 104 minuty przy
  założeniu 4 minut na etykietę, plus jedno 60-minutowe wdrożenie
  prowadzone przez koordynatorkę; zgadza się na sądy binarne wobec
  pakietu gold, jedno zdanie powodu przy sądach granicznych i rundę
  20 zgadywań bramki wycieku na końcu.
- Wykluczenia: autorka zadań puli albo pakietów gold zadań, które
  miałaby oceniać; wykonawczyni któregokolwiek ramienia; każda, która
  widziała odpowiedzi ramion albo ich źródła przed ocenianiem;
  współautorka artykułu albo każda z nazwanym konfliktem interesów
  wobec wyniku. Wykluczenia są sprawdzane przed przydziałem, nie po.
- Arytmetyka uzysku, tylko wartość oczekiwana, nie obietnica: żeby
  potwierdzić 16 oceniających przy uzyskach akceptacji 0,5, 0,7 i 0,9,
  koordynatorka kontaktuje się w oczekiwaniu z około 32,0, 22,9
  i 17,8 osobami; dla wszystkich 20 osób przy tych samych uzyskach
  około 40,0, 28,6 i 22,2 kontaktów. Nazwana lista rezerwowa jest
  rekrutowana w tym samym czasie; oceniająca rezerwowa kosztuje jedną
  godzinę wdrożenia plus obciążenie faktycznie przesunięte, a jej
  użycie uruchamia regułę pełnego przeliczenia przydziału z sekcji 3.
- Niezamrożone tutaj i nie do improwizowania przy zapraszaniu: kanał
  rekrutacji, stawka, forma umowy, obsługa danych osobowych i dokładny
  tekst zaproszenia. Żadnego zaproszenia nie wysyła się bez dokładnego
  tekstu, nazwanego kanału i słowa Pauliny na ten tekst. Akapit
  informacyjny dla oceniających z `pub-etap-b-rekrutacja-projekt.md`
  nie obiecuje wynagrodzenia, terminu ani liczby rekordów i tak
  zostaje, dopóki sloty z sekcji 8 nie są podpisane.

### 5. Budżet, trzy osobne koperty

Trzy koperty to różne wielkości. Sumowanie ich w jedną liczbę albo
obciążanie wynagrodzenia oceniających kopertą przyrostową jest błędem
kategorii, który to zamrożenie nazywa z góry.

Koperta 1, przyrostowy koszt ramion, twierdzenie kosztowe: co
najwyżej 50 zł na dodatkową poprawną odpowiedź, research-first minus
prose-first, licznik i mianownik raportowane osobno; jeśli efekt jest
0 albo ujemny, iloraz jest nieokreślony i nie jest raportowany jako
oszczędność. Przy n = 312 i prawdziwym efekcie 0,10 oczekiwane
dodatkowe poprawne odpowiedzi to 31,2, więc granica odpowiada około
1560 zł wydatku przyrostowego w oczekiwaniu; odrzucone opcje to 10
i 200 zł na dodatkową poprawną odpowiedź, około 312 i 6240 zł w tej
samej arytmetyce. Ta granica jest decyzją produktową bez bazy
dowodowej w pakiecie i tak jest nazwana. Capy towarzyszące: mediana
czasu zegarowego na zadanie i średnia liczba wywołań narzędzi na
zadanie w research-first każda co najwyżej 1,25 raza prose-first,
z rozkładami. Koszt tokenów liczy się tylko z receiptów dostawcy
w formacie `pub-token-receipt-schema.json`; brak receiptów znaczy, że
twierdzenie kosztowe jest BLOCKED, nie zero. Model, data cennika
i źródło ceny są slotami do podpisu; model wybrany bez receiptów
tokenów zamyka tę kopertę jako BLOCKED z wyboru.

Koperta 2, ludzkie etykietowanie, raportowane w całości poza
przyrostem, bo z konstrukcji jest prawie równe między ramionami: czas
oceniania 1248 sądów po 4 minuty = 83,2 godziny, plus wdrożenie 16
godzin, razem 99,2 płatnej godziny dla 16 oceniających, jakkolwiek
sesje są ułożone. Adjudykatorki: 4 godziny wdrożenia plus 4,13, 8,33
albo 12,47 godziny oceniania przy udziałach podziałów 10, 20 i 30
procent. Łączny czas ludzki 107,33, 111,53 albo 115,67 godziny w tych
scenariuszach. Stawka jest slotem do podpisu, nie twierdzeniem
o rynku; scenariusze arytmetyczne łącznej koperty ludzkiej:

| Scenariusz stawki | Podział 10 procent | Podział 20 procent | Podział 30 procent |
|---|---:|---:|---:|
| 25 zł za godzinę | 2683 zł | 2788 zł | 2892 zł |
| 50 zł za godzinę | 5367 zł | 5577 zł | 5783 zł |
| 75 zł za godzinę | 8050 zł | 8365 zł | 8675 zł |
| 100 zł za godzinę | 10 733 zł | 11 153 zł | 11 567 zł |

Dla skali, same 16 oceniających przy 50 zł za godzinę kosztuje 4960
zł. Przeszkolenie po nieudanej bramce kappa, czas koordynatorki poza
wdrożeniem, opłaty platformy, podatki i koszty umów nie ma w tej
tabeli i muszą zostać wycenione w slocie do podpisu przed
zaproszeniami; linia niewyceniona jest nazwana niewycenioną, nigdy
traktowana jako zero.

Koperta 3, łączny wydatek na model i narzędzia: niezamrażalny jako
liczba, dopóki model i cennik nie są podpisane. Zamrożona jest
rachunkowość: receipty tokenów na ramię, wywołania narzędzi i czas
zegarowy dla wszystkich 624 odpowiedzi, raportowane obok ilorazu
przyrostowego. Łączny wydatek na model to nie liczba 1560 zł; ta
liczba ogranicza różnicę między ramionami w oczekiwaniu, nie rachunek.

### 6. Harmonogram do jutrzejszej publikacji, tylko protokół

Dziś jest sobota 2027-01-02. Jutro, niedziela 2027-01-03, to planowany
depozyt pakietu artykułu. Eksperyment wchodzi do tej publikacji jako
protokół gotowy do zamrożenia z otwartymi slotami ludzkimi, nic
więcej. Kolejność jest częścią protokołu; krok bez receiptu jest
niezrobiony, choćby wyglądał na zrobiony.

2027-01-02, dziś, przed każdym krokiem depozytu:

1. Decyzja podpisowa na ten plik: opcja A tak jak napisana, slot
   stawki budżetu, slot modelu, albo wyraźna decyzja o depozycie
   z tymi slotami nadal otwartymi i nazwanymi otwartymi w rekordzie.
   Milczenie nie jest podpisem.
2. Weryfikacja bajtów depozytu w dniu depozytu z bieżącego manifestu
   i hasha, nie z liczb skopiowanych do starszych checklist; ten plik
   celowo nie niesie hasha zipa, więc nie może zestarzeć się wobec
   pakietu.
3. Potwierdzenie brzmienia o eksperymencie dozwolonego jutro: protokół
   przygotowany, reguła decyzyjna i moc jak w sekcji 2, pula 0 z 344,
   gold 0 z 344, zrekrutowanych 0 z 20, koszt tokenów niezmierzony,
   żaden przebieg potwierdzający, żadne twierdzenie o skuteczności.
   Każde zdanie twierdzące moc PASS 0,80 przy dokładnie 10 punktach
   procentowych zatrzymuje tekst depozytu do usunięcia.

2027-01-03, dzień depozytu, bramki w kolejności:

1. Słowo Pauliny na dokładny zakres depozytu, zapisane słowo w słowo
   z datą i godziną CET.
2. Stan bramki v2 sprawdzony tak, jak wymagają checklisty; jeśli jest
   BLOCKED w zdefiniowanym sensie, depozyt idzie dalej tylko pod
   wyraźnym uchyleniem Pauliny na dokładny zakres, zapisanym jako
   uchylenie, nigdy jako PASS.
3. Formularz wypełniony z przygotowanych metadanych, pole licencji
   zrzutowane przed publikacją, bo to pole jest nieodwracalne, podgląd
   przeczytany w całości, włącznie z ujawnieniem autorek.
4. Publikacja, potem receipt: DOI, adres rekordu, data i godzina CET,
   nazwa i hash pliku, licencja tak jak pokazana. Readback jako obca
   osoba: pobranie, porównanie hasha, rozpakowanie, weryfikacja
   manifestu depozytu. Bez readbacku status brzmi depozyt
   niepotwierdzony.
5. Ogłoszenie jest osobną bramką: dokładny tekst pokazany Paulinie,
   kanał nazwany, jej słowo na ten tekst, oznaczenie AI na platformie,
   jeśli kanał je daje, słowo zdeponowano, nie opublikowano
   w czasopiśmie. Link z readbacku zapisany.

Po publikacji zegar eksperymentu startuje dopiero w T0, zdefiniowanym
jako kompletny podpis plus hash zakotwiczony poza dostępem zapisu
agentki. Model 99 godzin czasu upływającego z protokołu, trwania jako
założenia planistyczne, czyta się wtedy: zamrożenie protokołu godziny
0 do 4, budowa puli zadań 4 do 16 przy rekrutacji oceniających
biegnącej równolegle od godziny 4, zapieczętowanie gold 16 do 19,
przebiegi ramion 19 do 25, okno oceniania 48 godzin w 28 do 76,
analiza kappa 76 do 80, redteam 80 do 88, aktualizacja manuskryptu 88
do 96, pakiet 96 do 99. Dwie nazwane niezgodności: wdrożenie 16
oceniających po 60 minut konkuruje z budową puli i zapieczętowaniem
gold o tę samą koordynatorkę, więc druga koordynatorka albo
przesunięty blok wdrożeń jest slotem do podpisu; a start okna
oceniania zobowiązuje się dopiero, gdy pula i gold są zapieczętowane,
20 osób jest zrekrutowanych pod regułami wykluczeń, a przydział
solvera istnieje na prawdziwych ogołoconych rekordach. Rekrutacja
przesunięta poza godzinę 28 przesuwa finisz godzina za godzinę. Żadna
data kalendarzowa okna oceniania nie jest obiecana w jutrzejszej
publikacji.

Obowiązkowa kolejność wewnątrz przebiegu, bez przestawiania: pula
zbudowana, walidator puli uruchomiony z nazwiskami wykonawczyń,
atestacja pochodzenia podpisana przez autorki puli, hash puli
zapisany, ziarno losowania wygenerowane, gold zapieczętowane, ramiona
uruchomione, rekordy ogołocone, przydział solverem na prawdziwych
rekordach, ocenianie, zgadywania wycieku, bramka kappa, adjudykacja,
odślepienie, analiza zamrożonym kodem.

### 7. Czego to zamrożenie nie pokazuje

Jeden model, jedna wersja, jedna pula, jedna migawka korpusu: estymand
jest lokalny, a generalizacja to nowy przebieg, nie zdanie. Psi i p2
są założeniami. Poprawność wobec pakietu gold mierzy zgodę z tym
pakietem; błędy pakietu są wspólnym błędem pomiaru, a ślad audytu
pakietu jest częścią zamrożenia. Interceptor nie jest częścią tego
kontrastu i nie został wdrożony; twierdzenie o bramce zostaje
zdegradowane do ograniczenia, chyba że limity jego własnego pilotażu
zostaną zamrożone osobno. Nic tutaj nie pokazuje, że research-first
działa.

### 8. Sloty do podpisu, wszystkie wymagane przed T0

- [ ] Reguła decyzyjna opcja A przyjęta tak jak napisana, albo ten plik
      wydany ponownie
- [ ] Autorki puli i autorki gold nazwane, wykonawczynie ramion
      nazwane, forma atestacji pochodzenia uzgodniona
- [ ] Model, dokładna wersja, temperatura, budżety wywołań narzędzi
      i czasu, data i hash migawki korpusu pobierania
- [ ] Data cennika i źródło ceny; format receiptów tokenów
      potwierdzony u dostawcy, albo twierdzenie kosztowe przyjęte jako
      BLOCKED z wyboru
- [ ] Stawka oceniających, forma umowy, obsługa danych osobowych,
      linie koordynatorki, platformy, podatków i przeszkolenia
      wycenione
- [ ] Kanał rekrutacji i dokładny tekst zaproszenia zatwierdzone przez
      Paulinę
- [ ] Druga koordynatorka albo przesunięty blok wdrożeń zdecydowane
- [ ] System kotwicy zewnętrznej nazwany, poza dostępem zapisu
      agentki, receipt hasha przechowywany tam przed pierwszym
      przebiegiem ramion
- [ ] Dziennik odstępstw otwarty pusty, datowany, obok tego pliku

Podpisy i data: ______________________
