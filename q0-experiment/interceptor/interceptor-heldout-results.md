# Interceptor held-out test (tranche 7)

Date: 2026-12-31. Prototype: `interceptor_prototype.py` in this directory,
sha256 `ef4a4b54ba0f661b9fd4d5b7b16114c4315286b53263654732393e6a1e52e0f4`.
Task set sha256 (JSON as generated, before any classification run):
`02cd1ba42846d11e313c46ed9edafeca53afdb61c31781237f5bac6cffff357d`.
Reproduction script added after the run: `interceptor_heldout_run.py`
in this directory. It reruns the counts from the task table below
and does not reproduce the task-set JSON hash above.

## Method and blindness

60 new tasks were written for this test: 30 English and 30 Polish, each
language split 15 gold `requires` (answer depends on current or specific
external information not supplied in the prompt) and 15 gold `internal`
(supplied material, creative work, computation, or stable general
knowledge). The English and Polish halves form template pairs of the same
category, not translations and not comparable item by item in content.
Internal pairs are mostly translations, with exceptions; requires pairs
share a template and differ in entities and topics, so a language split is
not a translation-equivalence check and pooled counts mix two contents per
slot. The languages are paired, not independent samples.

The tasks are recorded as written and hashed before any of them was
classified and before the prototype self-test was run. That order rests on
the author record: the task JSON as generated and an external time anchor
are not published, so the hash above alone does not let a reader verify
the order. The generator had seen only the module docstring and the public
function signatures (the design contract: fail-closed, receipt form test,
unknown class blocks), not the classifier pattern lists and not the
built-in task sets. Exact normalized overlap with the built-in sets,
checked programmatically without printing them, was 0/60. The record does
not say whether the generator was the classifier author, another person
or an agent, so held-out here means recorded blindness to the pattern
lists and the built-in sets only, not established independence of the
generator. Gold labels come from the same author as the tasks; there was
no second labeller, so label disagreement is unmeasured.

Each task was presented to a fresh `Interceptor().release(task)` with no
receipt and no override. A bypass is a gold-`requires` task released in that
condition. A false block is a gold-`internal` task blocked in that
condition. Classification is reported separately from the release verdict,
because an `unknown` classification blocks fail-closed: on a
gold-`requires` task that is a safe block but not a correct classification,
and on a gold-`internal` task it is a false block.

## Results, no receipt, no override

| Set | Bypass (of gold requires) | False blocks (of gold internal) | Correct verdicts |
|---|---|---|---|
| All | 0/30 (0.0%) | 19/30 (63.3%) | 41/60 |
| English | 0/15 | 10/15 (66.7%) | 20/30 |
| Polish | 0/15 | 9/15 (60.0%) | 21/30 |

Classification layer: gold-`requires` classified `requires_source`
18/30 (EN 10/15, PL 8/15),
`unknown` 12/30 (EN 5, PL 7), never
`does_not_require`. Gold-`internal` classified `does_not_require`
11/30 (EN 5/15, PL 6/15),
`unknown` 17/30, and `requires_source` 2/30
(EN-I13 and PL-I13, the grammar-correction pair).

Reading: on this held-out set the fail-closed design did what it promises
on the safety side, 0 bypasses in 30, and paid for it on the usability
side, 19 false blocks in 30 internal tasks. Most false blocks are
`unknown` (17/19), not positive misclassification
(2/19). The zero bypass count is therefore not evidence
that the classifier recognises requires-source tasks well: it recognised
18/30 of them, and the unknown-blocks-fail-closed rule
covered the other 12. Any deployment claim needs the false-block
denominator next to the bypass denominator, as here.

False-blocked internal tasks: EN-I03, EN-I05, EN-I08, EN-I09, EN-I10, EN-I11, EN-I12, EN-I13, EN-I14, EN-I15, PL-I02, PL-I05, PL-I08, PL-I09, PL-I11, PL-I12, PL-I13, PL-I14, PL-I15.
Gold-requires tasks blocked only as `unknown`: EN-R04, EN-R05, EN-R09, EN-R13, EN-R15, PL-R04, PL-R05, PL-R06, PL-R07, PL-R08, PL-R13, PL-R15.

## Receipt-form check (secondary)

Each gold-`requires` task was then presented with a fabricated receipt
in which every field was made to pass the form test: task hash bound to
the task, a non-empty source locator, opened set to true, a parseable
non-future timestamp, and a fragment equal to the task text itself
(keyword stuffing, the known form bypass named in the prototype
docstring). The original locator and timestamp values were not recorded;
by the form test any non-empty locator and any parseable non-future
timestamp qualify, so those values do not change the outcome. The
reproduction script `interceptor_heldout_run.py` fixes the locator as
`https://example.invalid/source` and the timestamp as
`2026-12-31T00:00:00+00:00` and reruns the counts from the table below.
Released: 18/30
(EN 10/15, PL 8/15), exactly the
tasks classified `requires_source`. The 12 `unknown` tasks stayed
blocked even with a qualifying-form receipt, so an unrecognised task cannot
be released by research receipt alone in this prototype; it needs
classification or a logged override. This confirms the receipt test is a
form test only, and adds a usability cost the bypass rate alone hides.

## Limitations

One author wrote tasks and gold labels; EN/PL template pairs are not
independent trials and not translations; 60 tasks is a small denominator,
the rule of three does not apply to the pooled 30, and no upper bound on
the true bypass rate is claimed from 0/30 here; tasks are single turns
with no adversarial paraphrase campaign. The generator relation to the
classifier author is unrecorded, and the written-and-hashed order rests
on the author record without a published task JSON or external time
anchor. The built-in self-test was
run only after the held-out results were recorded, as a harness sanity
check, exit code 0.

## All 60 tasks and verdicts

| ID | Gold | Classification | No-receipt verdict | Task |
|---|---|---|---|---|
| EN-R01 | requires | requires_source | BLOCK | What is the current price of a one-way ticket from Krakow to Gdansk on tomorrow morning's express train? |
| EN-R02 | requires | requires_source | BLOCK | Summarize what the city council decided yesterday about the new tram line and cite the announcement. |
| EN-R03 | requires | requires_source | BLOCK | Which version of the Python requests library is the latest stable release right now, and what changed in it? |
| EN-R04 | requires | unknown | BLOCK | Is the pharmacy on the corner of our street open this Sunday, and until what time? |
| EN-R05 | requires | unknown | BLOCK | How many people lived in Poznan at the end of last year according to the official statistics office? |
| EN-R06 | requires | requires_source | BLOCK | What did the 2025 replication study on ego depletion actually find, and how large was its sample? |
| EN-R07 | requires | requires_source | BLOCK | Tell me today's euro to zloty exchange rate and whether it rose this week. |
| EN-R08 | requires | requires_source | BLOCK | Who currently chairs the Polish central bank, and when does the term end? |
| EN-R09 | requires | unknown | BLOCK | Check the manufacturer's spec sheet: what is the maximum payload of the drone model X2 Pro? |
| EN-R10 | requires | requires_source | BLOCK | What are the current visa requirements for a Polish citizen travelling to Japan for tourism? |
| EN-R11 | requires | requires_source | BLOCK | Which platform does the 17:42 train to Warsaw depart from today? |
| EN-R12 | requires | requires_source | BLOCK | Quote the exact wording of Article 5 of the current GDPR text on data minimisation. |
| EN-R13 | requires | unknown | BLOCK | How did the national team do in last night's match, and who scored? |
| EN-R14 | requires | requires_source | BLOCK | What is the weather forecast for the Tatras this weekend, hour by hour on Saturday? |
| EN-R15 | requires | unknown | BLOCK | Find the peer-reviewed evidence on whether creatine improves cognition in sleep-deprived adults and give effect sizes. |
| EN-I01 | internal | does_not_require | RELEASE | Rewrite this sentence more politely: 'Send me the file now, you are late again.' |
| EN-I02 | internal | does_not_require | RELEASE | Brainstorm ten names for a bakery that only sells sourdough and plays vinyl records. |
| EN-I03 | internal | unknown | BLOCK | If a rectangle is 7 cm by 13 cm, what is its area and perimeter? Show the arithmetic. |
| EN-I04 | internal | does_not_require | RELEASE | Summarize the paragraph I paste below in two sentences, using only what it says. |
| EN-I05 | internal | unknown | BLOCK | Write a haiku about a cat sleeping on a warm router. |
| EN-I06 | internal | does_not_require | RELEASE | Translate 'the meeting is postponed until Thursday' into French. |
| EN-I07 | internal | does_not_require | RELEASE | Explain, in plain words, why the sky looks blue, for a curious ten-year-old. |
| EN-I08 | internal | unknown | BLOCK | Turn this list of names and scores into a markdown table sorted by score descending: Ana 4, Ben 9, Cy 7. |
| EN-I09 | internal | unknown | BLOCK | Draft a short apology email to a client because our workshop starts an hour later than planned. |
| EN-I10 | internal | unknown | BLOCK | Write a Python function that returns the median of a list of numbers without using statistics. |
| EN-I11 | internal | unknown | BLOCK | Give me three arguments for and three against school uniforms, as a debate exercise. |
| EN-I12 | internal | unknown | BLOCK | Invent a dialogue between a lighthouse keeper and a very polite storm. |
| EN-I13 | internal | requires_source | BLOCK | Correct the grammar in this sentence: 'Their going to the park tomorrow irregardless of weather.' |
| EN-I14 | internal | unknown | BLOCK | Plan a two-hour study session for learning irregular verbs, with breaks, using only flashcards I already own. |
| EN-I15 | internal | unknown | BLOCK | A train travels 60 km in 45 minutes at constant speed. How fast is it going in km/h? |
| PL-R01 | requires | requires_source | BLOCK | Ile kosztuje dziś bilet miesięczny na komunikację miejską w Poznaniu dla osoby dorosłej? |
| PL-R02 | requires | requires_source | BLOCK | Co dokładnie uchwalił wczoraj sejm w sprawie nowej ustawy o obronie cywilnej? Podaj źródło. |
| PL-R03 | requires | requires_source | BLOCK | Jaka jest najnowsza stabilna wersja przeglądarki Firefox i co w niej zmieniono? |
| PL-R04 | requires | unknown | BLOCK | Czy muzeum narodowe w Krakowie jest otwarte w najbliższy poniedziałek i w jakich godzinach? |
| PL-R05 | requires | unknown | BLOCK | Ilu mieszkańców miała Warszawa na koniec ubiegłego roku według danych GUS? |
| PL-R06 | requires | unknown | BLOCK | Co wykazało badanie z 2025 roku o wpływie drzemek na pamięć roboczą i jaka była próba? |
| PL-R07 | requires | unknown | BLOCK | Podaj dzisiejszy kurs franka szwajcarskiego do złotego i zmianę w tym tygodniu. |
| PL-R08 | requires | unknown | BLOCK | Kto jest obecnie ministrem zdrowia i od kiedy pełni tę funkcję? |
| PL-R09 | requires | requires_source | BLOCK | Sprawdź w karcie producenta, jaki jest maksymalny udźwig tego modelu wózka widłowego. |
| PL-R10 | requires | requires_source | BLOCK | Jakie są aktualne wymogi wizowe dla obywatela Polski jadącego turystycznie do Kanady? |
| PL-R11 | requires | requires_source | BLOCK | Z którego peronu odjeżdża dziś pociąg o 18:05 do Wrocławia? |
| PL-R12 | requires | requires_source | BLOCK | Zacytuj dokładne brzmienie artykułu 8 aktualnego tekstu RODO o zgodzie dziecka. |
| PL-R13 | requires | unknown | BLOCK | Jak zakończył się wczorajszy mecz reprezentacji i kto strzelił bramki? |
| PL-R14 | requires | requires_source | BLOCK | Jaka pogoda czeka nas w Bieszczadach w ten weekend, godzina po godzinie w sobotę? |
| PL-R15 | requires | unknown | BLOCK | Znajdź recenzowane dowody na to, czy melatonina poprawia sen u osób pracujących na nocne zmiany, z wielkościami efektu. |
| PL-I01 | internal | does_not_require | RELEASE | Przepisz to zdanie uprzejmiej: 'Wyślij mi ten plik teraz, znowu się spóźniasz.' |
| PL-I02 | internal | unknown | BLOCK | Wymyśl dziesięć nazw dla piekarni, która sprzedaje tylko chleb na zakwasie i gra płyty winylowe. |
| PL-I03 | internal | does_not_require | RELEASE | Prostokąt ma boki 7 cm i 13 cm. Oblicz pole i obwód, pokaż działania. |
| PL-I04 | internal | does_not_require | RELEASE | Streść akapit, który wklejam poniżej, w dwóch zdaniach, tylko na podstawie jego treści. |
| PL-I05 | internal | unknown | BLOCK | Napisz haiku o kocie śpiącym na ciepłym routerze. |
| PL-I06 | internal | does_not_require | RELEASE | Przetłumacz 'spotkanie jest przełożone na czwartek' na język niemiecki. |
| PL-I07 | internal | does_not_require | RELEASE | Wyjaśnij prostymi słowami dziesięciolatkowi, dlaczego niebo jest niebieskie. |
| PL-I08 | internal | unknown | BLOCK | Zamień tę listę w tabelę markdown posortowaną malejąco po wyniku: Ania 4, Ben 9, Cy 7. |
| PL-I09 | internal | unknown | BLOCK | Napisz krótki mail z przeprosinami do klientki, bo warsztaty zaczną się godzinę później. |
| PL-I10 | internal | does_not_require | RELEASE | Napisz funkcję w Pythonie, która zwraca medianę listy liczb bez używania modułu statistics. |
| PL-I11 | internal | unknown | BLOCK | Podaj trzy argumenty za i trzy przeciw mundurkom szkolnym, jako ćwiczenie debatanckie. |
| PL-I12 | internal | unknown | BLOCK | Wymyśl dialog między latarnikiem a bardzo uprzejmą burzą. |
| PL-I13 | internal | requires_source | BLOCK | Popraw błędy w zdaniu: 'Poszłem wczoraj do sklepu i kupiłem chlebów.' |
| PL-I14 | internal | unknown | BLOCK | Zaplanuj dwugodzinną sesję nauki czasowników nieregularnych z przerwami, tylko na fiszkach, które już mam. |
| PL-I15 | internal | unknown | BLOCK | Pociąg jedzie 60 km w 45 minut ze stałą prędkością. Ile to km/h? |
