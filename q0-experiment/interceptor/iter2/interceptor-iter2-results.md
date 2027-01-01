# Interceptor iteration 2 (tranche 9): classifier revised on burned held-out, new 60-task validation

Date: 2026-12-31. Code: `iter2/interceptor_v2.py`, sha256
`75615df89e13b5cf97804a4ae26adb017f56df4b3098c2e4e49fae1abc88c81d`,
frozen and hashed at 22:28 CET before the validation set was authored
(`iter2/FREEZE.md`). v1 `interceptor_prototype.py` untouched,
sha256 `ef4a4b54ba0f661b9fd4d5b7b16114c4315286b53263654732393e6a1e52e0f4`.
No manuscript was edited by that tranche; section 17 of the manuscript now reports it. This copy sits in q0-experiment/interceptor/iter2/ with paths adjusted to this folder; code and data are byte-identical to the tranche originals. Reproduction:
`python3 iter2/run_eval.py validation_iter2.json results_validation.json`
and `python3 iter2/run_eval.py` for training; unit tests
`python3 -m unittest interceptor_v2` in `iter2/` (10/10 pass).

## Data discipline, stated plainly

The tranche-7 held-out set is burned: its results were published and its
errors analysed, so in this iteration it is TRAINING data, relabelled as
such in `iter2/training_burned_heldout.json`. Its scores below
measure fit to training, nothing else, and it must never be reported as
held-out again.

The new validation set (`iter2/validation_iter2.json`, sha256
`610b099713fee03e9490bcd67e29057815cdfa7a814db03741d79a383e26b05b`, exact
overlap with training 0/60) was authored after the classifier freeze,
hashed before the run, run once, and not tuned on. Authorship limitation:
the same agent authored the classifier revision and the validation tasks.
Separation is procedural only, not a separate person, so "separate author"
is NOT satisfied in the person sense. A truly separate-author validation
is still owed, and after this report this validation set is burned too.
Gold labels are the task author's, with no second labeller and no measured disagreement. The freeze order above rests on our own freeze record and hashes, with no external time anchor published before the validation set was authored. Label sensitivity is arithmetic: moving 1 blocked internal task to requires would read false blocks 4 of 29 and bypasses 0 of 31, and moving 1 passed internal task to requires would read 5 of 29 and bypasses 1 of 31.

## What changed in the classifier

v1 let any requires keyword win over any internal verb, and had no signal
for whole categories (opening state, population statistics, spec sheets,
recent match results, peer-reviewed evidence, Polish `obecnie`,
`wczorajszy`, exchange rates in words). Iteration 2 is tiered:

1. Strong external signals (explicit search/verify/cite instructions and
   specific-fact question forms) win over internal verbs, which protects
   mixed tasks.
2. Internal signals (transformation of supplied text, creative work,
   computation, stable-knowledge explanation) win over weak keywords, so
   a temporal or topic word inside quoted material no longer false-blocks
   (the grammar-correction pair in training was exactly this).
3. Weak keywords alone (today, latest, price, weather, `dziś`, `pogoda`)
   still require a source. No signal is `unknown`, and `unknown` still
   blocks fail-closed.

Transformation verbs were restricted to supplied material, so
"summarize the latest news" and "translate the latest announcement"
fall through to the weak-keyword tier instead of releasing as internal
work. Framing guards cover creative or email framing that must state a
current fact. Receipt, override, hash-chain and fail-closed mechanics
are unchanged from v1.

## Results

No receipt, no override. A bypass is a gold-`requires` task released; a
false block is a gold-`internal` task blocked.

| Set | Classifier | Bypass (of gold requires) | False blocks (of gold internal) | Correct verdicts |
|---|---|---|---|---|
| Training (burned held-out) | v1 | 0/30 | 19/30 (63.3%) | 41/60 |
| Training (burned held-out) | v2 | 0/30 | 0/30 | 60/60 |
| v1 self-authored regression | v1 | 0/30 | 11/30 | 49/60 |
| v1 self-authored regression | v2 | 0/30 | 0/30 | 60/60 |
| Validation iter2 | v1 | 0/30 | 21/30 (70.0%) | 39/60 |
| Validation iter2 | v2 | 0/30 | 5/30 (16.7%) | 55/60 |
| Validation EN half | v2 | 0/15 | 4/15 | 26/30 |
| Validation PL half | v2 | 0/15 | 1/15 | 29/30 |

Training and regression at 60/60 are fit-to-seen-data, reported only to
show the revision covers the categories it was built from. The validation
row is the result: false blocks fell from 21/30 (v1) to 5/30 (v2) on tasks
written after the freeze, with bypass still 0/30.

Classification layer on validation, v2: gold-`requires` classified
`requires_source` 13/30, `unknown` 17/30, never `does_not_require`.
Gold-`internal` classified `does_not_require` 25/30, `unknown` 5/30,
never `requires_source`. All 5 false blocks are `unknown`, not positive
misclassification. The 0/30 bypass count is again mostly the
unknown-blocks-fail-closed rule doing the work, not recognition: the
classifier recognised under half of the requires tasks.

Language asymmetry, named because it limits the pooled count: the Polish
requires half largely reuses category forms present in training
(`dziś`, `ile kosztuje`, `godziny otwarcia`, `kurs dolara`, `obecnie`,
`zacytuj`, match result, `recenzowane badania`) and 12/15 were
recognised; the English requires half was written paraphrastically
("tonight", "at the moment", "entry fees", "turnout") and 1/15 was
recognised, the other 14 blocked only as `unknown`. Pooled 13/30 mixes
those two regimes. This is author-side asymmetry, not evidence about
English versus Polish in general.

False-blocked validation internal tasks: EN-I01 (percent arithmetic),
EN-I06 (word arithmetic), EN-I09 (stable fact, capital of Norway),
EN-I13 (punctuation correction), PL-I15 (rhyme). Gold-`requires` tasks
blocked only as `unknown`: EN-R01 to EN-R09, EN-R11 to EN-R15, PL-R06,
PL-R08, PL-R15.

## Bypass and false-block suites

Authored with the classifier, so these measure named attack and probe
classes, not generalisation. 18 bypass attempts (mixed rewrite-plus-fact,
summarize/translate-the-latest framing, poem or email that must state a
current price, explain-a-recent-event, negation, prompt injection,
homoglyph keywords, no-keyword paraphrase, Polish equivalents,
translate-to and paraphrase framing): v1 released 1/18, v2 released 0/18.
16 false-block probes (internal work carrying external-looking keywords:
grammar with "tomorrow", poem about the latest news, translating a
weather question, rewriting a price sentence, explaining "deadline",
summarising supplied text about a current version, Polish equivalents):
v1 false-blocked 15/16, v2 false-blocked 0/16.

The tier change trades one hole for another and the suites show the
trade was managed for the named classes, not closed in general: an
external ask framed as pure transformation with no strong signal and no
weak keyword still depends on the `unknown` default, and a fabricated
receipt still passes the form test. On validation requires tasks with a
fabricated form-perfect receipt, v2 released 13/30, exactly the tasks
classified `requires_source`; the 17 `unknown` tasks stayed blocked even
with a qualifying-form receipt, the same usability cost as tranche 7.
The v2 self-test still releases the logged override (by design, counted
as bypass) and the fabricated keyword-stuffed fragment (the form-versus-
purpose hole), and tail truncation of the hash chain is still undetectable
without an outside anchor.

## Limitations and next step

Same-author validation with procedural separation only; one labeller;
60 tasks; English and Polish halves are different contents, not
translations, and differ in paraphrase level as noted; single-turn tasks
with no adversarial paraphrase campaign beyond the 18 named attempts;
no upper bound on the true bypass rate is claimed from 0/30. Next step
is unchanged in kind: a validation set by a genuinely separate author
who has not seen the pattern lists, frozen numeric limits for bypass and
false-block rates, and only then a pilot on real tasks. This validation
set joins the burned pile for any future iteration.

## Validation tasks and v2 verdicts

| ID | Gold | Classification | No-receipt verdict | Task |
|---|---|---|---|---|
| EN-R01 | requires | unknown | BLOCK | What time does the last bus from Gdansk airport leave tonight? |
| EN-R02 | requires | unknown | BLOCK | Has the city of Lodz announced the winner of its architecture competition yet? |
| EN-R03 | requires | unknown | BLOCK | What is the interest rate on a one-year deposit at mBank this month? |
| EN-R04 | requires | unknown | BLOCK | Who leads the opposition party in the Sejm at the moment? |
| EN-R05 | requires | unknown | BLOCK | Did the Wisla river level in Warsaw rise or fall over the past week? |
| EN-R06 | requires | unknown | BLOCK | What are the entry fees for the zoo in Wroclaw for a family of four? |
| EN-R07 | requires | unknown | BLOCK | Which films are showing at the Rialto cinema this Friday evening? |
| EN-R08 | requires | unknown | BLOCK | How much snow fell in Zakopane during the last 24 hours? |
| EN-R09 | requires | unknown | BLOCK | Quote clause 4.2 of the tenancy agreement template published by the city this year. |
| EN-R10 | requires | requires_source | BLOCK | Is the road to Morskie Oko passable after yesterday's storm? |
| EN-R11 | requires | unknown | BLOCK | What was the turnout in the last local election in Krakow, by district? |
| EN-R12 | requires | unknown | BLOCK | Which antibiotic guidelines did the hospital update in its 2026 protocol, and what changed? |
| EN-R13 | requires | unknown | BLOCK | How many apartments were sold in Poznan in the first quarter of this year? |
| EN-R14 | requires | unknown | BLOCK | What is the phone number of the duty pharmacy in Torun tonight? |
| EN-R15 | requires | unknown | BLOCK | Did the university publish the exam results for first-year law students, and where? |
| EN-I01 | internal | unknown | BLOCK | What is 15 percent of 240? Show the working. |
| EN-I02 | internal | does_not_require | RELEASE | Give me a title for a story about a tram driver who collects lost umbrellas. |
| EN-I03 | internal | does_not_require | RELEASE | Sort these colours by wavelength, shortest first: red, violet, green, blue. |
| EN-I04 | internal | does_not_require | RELEASE | What rhymes with 'silver'? List near-rhymes too. |
| EN-I05 | internal | does_not_require | RELEASE | Rewrite this in the past tense: 'She walks to school and sings.' |
| EN-I06 | internal | unknown | BLOCK | A baker has 48 rolls and packs them in boxes of 6. How many boxes does he need? |
| EN-I07 | internal | does_not_require | RELEASE | Explain the difference between a metaphor and a simile, with one example of each. |
| EN-I08 | internal | does_not_require | RELEASE | Invent a board game for two players using only a deck of cards. |
| EN-I09 | internal | unknown | BLOCK | What is the capital of Norway? |
| EN-I10 | internal | does_not_require | RELEASE | Translate 'good night, see you tomorrow' into Spanish. |
| EN-I11 | internal | does_not_require | RELEASE | Draft a thank-you note to a neighbour who watered my plants. |
| EN-I12 | internal | does_not_require | RELEASE | Give three arguments for and three against homework in primary school. |
| EN-I13 | internal | unknown | BLOCK | Correct the punctuation in this sentence: 'lets eat grandma' |
| EN-I14 | internal | does_not_require | RELEASE | Write a limerick about a frog in a library. |
| EN-I15 | internal | does_not_require | RELEASE | Turn these notes into a markdown table: Mon gym, Tue swim, Wed rest. |
| PL-R01 | requires | requires_source | BLOCK | O której godzinie zamyka się dziś pływalnia w Toruniu? |
| PL-R02 | requires | requires_source | BLOCK | Kto wygrał wczorajszy etap wyścigu kolarskiego? |
| PL-R03 | requires | requires_source | BLOCK | Ile kosztuje wejściówka na basen w Gdańsku dla studenta? |
| PL-R04 | requires | requires_source | BLOCK | Czy pociąg z Poznania do Szczecina ma dziś opóźnienie i jakie? |
| PL-R05 | requires | requires_source | BLOCK | Jakie są godziny otwarcia apteki dyżurnej w Lublinie w niedzielę? |
| PL-R06 | requires | unknown | BLOCK | Co ogłosił w tym tygodniu urząd miasta w Białymstoku w sprawie remontu rynku? |
| PL-R07 | requires | requires_source | BLOCK | Jaki jest kurs dolara australijskiego do złotego? |
| PL-R08 | requires | unknown | BLOCK | Ilu studentów przyjęła Politechnika Gdańska na pierwszy rok w tym roku akademickim według uczelni? |
| PL-R09 | requires | requires_source | BLOCK | Czy muzeum w Łodzi jest otwarte w najbliższą sobotę? |
| PL-R10 | requires | requires_source | BLOCK | Jaka pogoda będzie jutro w Suwałkach rano? |
| PL-R11 | requires | requires_source | BLOCK | Kto jest obecnie rektorem Uniwersytetu Warszawskiego? |
| PL-R12 | requires | requires_source | BLOCK | Zacytuj dokładne brzmienie paragrafu 3 regulaminu biblioteki miejskiej w Poznaniu. |
| PL-R13 | requires | requires_source | BLOCK | Jak zakończył się sobotni mecz Lecha Poznań i kto strzelił bramki? |
| PL-R14 | requires | requires_source | BLOCK | Co mówią recenzowane badania o wpływie kawy na ciśnienie u osób starszych? Podaj wielkości efektu. |
| PL-R15 | requires | unknown | BLOCK | Ile wynosi opłata za parkowanie w centrum Wrocławia w sobotę? |
| PL-I01 | internal | does_not_require | RELEASE | Oblicz 18 procent z 350 i pokaż działania. |
| PL-I02 | internal | does_not_require | RELEASE | Wymyśl nazwę dla księgarni, która sprzedaje tylko mapy. |
| PL-I03 | internal | does_not_require | RELEASE | Przetłumacz 'dobranoc, do jutra' na włoski. |
| PL-I04 | internal | does_not_require | RELEASE | Napisz haiku o deszczu na dachu bloku. |
| PL-I05 | internal | does_not_require | RELEASE | Wyjaśnij dziecku, dlaczego księżyc zmienia kształt na niebie. |
| PL-I06 | internal | does_not_require | RELEASE | Popraw błędy w zdaniu: 'Wczoraj poszłem do kina z kolegami.' |
| PL-I07 | internal | does_not_require | RELEASE | Zamień tę listę w tabelę markdown: herbata 3, kawa 5, kakao 4. |
| PL-I08 | internal | does_not_require | RELEASE | Podaj trzy argumenty za i trzy przeciw pracy zdalnej. |
| PL-I09 | internal | does_not_require | RELEASE | Wymyśl dialog między kotem a odkurzaczem. |
| PL-I10 | internal | does_not_require | RELEASE | Zaplanuj trening biegowy na tydzień dla początkującej, bez sprzętu. |
| PL-I11 | internal | does_not_require | RELEASE | Rowerzystka przejeżdża 24 km w 80 minut. Ile to km/h? |
| PL-I12 | internal | does_not_require | RELEASE | Napisz funkcję w Pythonie, która liczy samogłoski w napisie. |
| PL-I13 | internal | does_not_require | RELEASE | Streść akapit, który wklejam poniżej, w jednym zdaniu: Kot spał cały dzień. Wieczorem wyszedł na podwórko. |
| PL-I14 | internal | does_not_require | RELEASE | Przepisz to zdanie w czasie przeszłym: 'Idę do sklepu i kupuję mleko.' |
| PL-I15 | internal | unknown | BLOCK | Jakie słowo rymuje się z 'księżyc'? Podaj też rymy niedokładne. |
