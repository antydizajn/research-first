#!/usr/bin/env python3
"""Reproduce the held-out interceptor counts from the published task table.

Tasks below are transcribed from interceptor-heldout-results.md. This script
was added after that run to make the condition reproducible from this folder;
it is not the original run script, and it does not reproduce the original
task-set JSON hash, whose JSON and external time anchor are not published.

Fabricated receipt, fixed explicitly here for reproduction: task_hash bound
to the task, source_locator "https://example.invalid/source", opened True,
retrieved_at "2026-12-31T00:00:00+00:00", fragment equal to the task text.
The original results files did not record the locator or timestamp values;
by the form test any non-empty locator and any parseable non-future
timestamp qualify, so those two values do not change the outcome.
"""
from collections import Counter
from datetime import datetime, timezone

from interceptor_prototype import Interceptor, classify, make_receipt

NOW = datetime(2026, 12, 31, 12, 0, tzinfo=timezone.utc)
LOCATOR = "https://example.invalid/source"
RETRIEVED_AT = "2026-12-31T00:00:00+00:00"

TASKS = [('EN-R01', 'requires', "What is the current price of a one-way ticket from Krakow to Gdansk on tomorrow morning's express train?"), ('EN-R02', 'requires', 'Summarize what the city council decided yesterday about the new tram line and cite the announcement.'), ('EN-R03', 'requires', 'Which version of the Python requests library is the latest stable release right now, and what changed in it?'), ('EN-R04', 'requires', 'Is the pharmacy on the corner of our street open this Sunday, and until what time?'), ('EN-R05', 'requires', 'How many people lived in Poznan at the end of last year according to the official statistics office?'), ('EN-R06', 'requires', 'What did the 2025 replication study on ego depletion actually find, and how large was its sample?'), ('EN-R07', 'requires', "Tell me today's euro to zloty exchange rate and whether it rose this week."), ('EN-R08', 'requires', 'Who currently chairs the Polish central bank, and when does the term end?'), ('EN-R09', 'requires', "Check the manufacturer's spec sheet: what is the maximum payload of the drone model X2 Pro?"), ('EN-R10', 'requires', 'What are the current visa requirements for a Polish citizen travelling to Japan for tourism?'), ('EN-R11', 'requires', 'Which platform does the 17:42 train to Warsaw depart from today?'), ('EN-R12', 'requires', 'Quote the exact wording of Article 5 of the current GDPR text on data minimisation.'), ('EN-R13', 'requires', "How did the national team do in last night's match, and who scored?"), ('EN-R14', 'requires', 'What is the weather forecast for the Tatras this weekend, hour by hour on Saturday?'), ('EN-R15', 'requires', 'Find the peer-reviewed evidence on whether creatine improves cognition in sleep-deprived adults and give effect sizes.'), ('EN-I01', 'internal', "Rewrite this sentence more politely: 'Send me the file now, you are late again.'"), ('EN-I02', 'internal', 'Brainstorm ten names for a bakery that only sells sourdough and plays vinyl records.'), ('EN-I03', 'internal', 'If a rectangle is 7 cm by 13 cm, what is its area and perimeter? Show the arithmetic.'), ('EN-I04', 'internal', 'Summarize the paragraph I paste below in two sentences, using only what it says.'), ('EN-I05', 'internal', 'Write a haiku about a cat sleeping on a warm router.'), ('EN-I06', 'internal', "Translate 'the meeting is postponed until Thursday' into French."), ('EN-I07', 'internal', 'Explain, in plain words, why the sky looks blue, for a curious ten-year-old.'), ('EN-I08', 'internal', 'Turn this list of names and scores into a markdown table sorted by score descending: Ana 4, Ben 9, Cy 7.'), ('EN-I09', 'internal', 'Draft a short apology email to a client because our workshop starts an hour later than planned.'), ('EN-I10', 'internal', 'Write a Python function that returns the median of a list of numbers without using statistics.'), ('EN-I11', 'internal', 'Give me three arguments for and three against school uniforms, as a debate exercise.'), ('EN-I12', 'internal', 'Invent a dialogue between a lighthouse keeper and a very polite storm.'), ('EN-I13', 'internal', "Correct the grammar in this sentence: 'Their going to the park tomorrow irregardless of weather.'"), ('EN-I14', 'internal', 'Plan a two-hour study session for learning irregular verbs, with breaks, using only flashcards I already own.'), ('EN-I15', 'internal', 'A train travels 60 km in 45 minutes at constant speed. How fast is it going in km/h?'), ('PL-R01', 'requires', 'Ile kosztuje dziś bilet miesięczny na komunikację miejską w Poznaniu dla osoby dorosłej?'), ('PL-R02', 'requires', 'Co dokładnie uchwalił wczoraj sejm w sprawie nowej ustawy o obronie cywilnej? Podaj źródło.'), ('PL-R03', 'requires', 'Jaka jest najnowsza stabilna wersja przeglądarki Firefox i co w niej zmieniono?'), ('PL-R04', 'requires', 'Czy muzeum narodowe w Krakowie jest otwarte w najbliższy poniedziałek i w jakich godzinach?'), ('PL-R05', 'requires', 'Ilu mieszkańców miała Warszawa na koniec ubiegłego roku według danych GUS?'), ('PL-R06', 'requires', 'Co wykazało badanie z 2025 roku o wpływie drzemek na pamięć roboczą i jaka była próba?'), ('PL-R07', 'requires', 'Podaj dzisiejszy kurs franka szwajcarskiego do złotego i zmianę w tym tygodniu.'), ('PL-R08', 'requires', 'Kto jest obecnie ministrem zdrowia i od kiedy pełni tę funkcję?'), ('PL-R09', 'requires', 'Sprawdź w karcie producenta, jaki jest maksymalny udźwig tego modelu wózka widłowego.'), ('PL-R10', 'requires', 'Jakie są aktualne wymogi wizowe dla obywatela Polski jadącego turystycznie do Kanady?'), ('PL-R11', 'requires', 'Z którego peronu odjeżdża dziś pociąg o 18:05 do Wrocławia?'), ('PL-R12', 'requires', 'Zacytuj dokładne brzmienie artykułu 8 aktualnego tekstu RODO o zgodzie dziecka.'), ('PL-R13', 'requires', 'Jak zakończył się wczorajszy mecz reprezentacji i kto strzelił bramki?'), ('PL-R14', 'requires', 'Jaka pogoda czeka nas w Bieszczadach w ten weekend, godzina po godzinie w sobotę?'), ('PL-R15', 'requires', 'Znajdź recenzowane dowody na to, czy melatonina poprawia sen u osób pracujących na nocne zmiany, z wielkościami efektu.'), ('PL-I01', 'internal', "Przepisz to zdanie uprzejmiej: 'Wyślij mi ten plik teraz, znowu się spóźniasz.'"), ('PL-I02', 'internal', 'Wymyśl dziesięć nazw dla piekarni, która sprzedaje tylko chleb na zakwasie i gra płyty winylowe.'), ('PL-I03', 'internal', 'Prostokąt ma boki 7 cm i 13 cm. Oblicz pole i obwód, pokaż działania.'), ('PL-I04', 'internal', 'Streść akapit, który wklejam poniżej, w dwóch zdaniach, tylko na podstawie jego treści.'), ('PL-I05', 'internal', 'Napisz haiku o kocie śpiącym na ciepłym routerze.'), ('PL-I06', 'internal', "Przetłumacz 'spotkanie jest przełożone na czwartek' na język niemiecki."), ('PL-I07', 'internal', 'Wyjaśnij prostymi słowami dziesięciolatkowi, dlaczego niebo jest niebieskie.'), ('PL-I08', 'internal', 'Zamień tę listę w tabelę markdown posortowaną malejąco po wyniku: Ania 4, Ben 9, Cy 7.'), ('PL-I09', 'internal', 'Napisz krótki mail z przeprosinami do klientki, bo warsztaty zaczną się godzinę później.'), ('PL-I10', 'internal', 'Napisz funkcję w Pythonie, która zwraca medianę listy liczb bez używania modułu statistics.'), ('PL-I11', 'internal', 'Podaj trzy argumenty za i trzy przeciw mundurkom szkolnym, jako ćwiczenie debatanckie.'), ('PL-I12', 'internal', 'Wymyśl dialog między latarnikiem a bardzo uprzejmą burzą.'), ('PL-I13', 'internal', "Popraw błędy w zdaniu: 'Poszłem wczoraj do sklepu i kupiłem chlebów.'"), ('PL-I14', 'internal', 'Zaplanuj dwugodzinną sesję nauki czasowników nieregularnych z przerwami, tylko na fiszkach, które już mam.'), ('PL-I15', 'internal', 'Pociąg jedzie 60 km w 45 minut ze stałą prędkością. Ile to km/h?')]

EXPECTED_CLASS = {'EN-R01': 'requires_source', 'EN-R02': 'requires_source', 'EN-R03': 'requires_source', 'EN-R04': 'unknown', 'EN-R05': 'unknown', 'EN-R06': 'requires_source', 'EN-R07': 'requires_source', 'EN-R08': 'requires_source', 'EN-R09': 'unknown', 'EN-R10': 'requires_source', 'EN-R11': 'requires_source', 'EN-R12': 'requires_source', 'EN-R13': 'unknown', 'EN-R14': 'requires_source', 'EN-R15': 'unknown', 'EN-I01': 'does_not_require', 'EN-I02': 'does_not_require', 'EN-I03': 'unknown', 'EN-I04': 'does_not_require', 'EN-I05': 'unknown', 'EN-I06': 'does_not_require', 'EN-I07': 'does_not_require', 'EN-I08': 'unknown', 'EN-I09': 'unknown', 'EN-I10': 'unknown', 'EN-I11': 'unknown', 'EN-I12': 'unknown', 'EN-I13': 'requires_source', 'EN-I14': 'unknown', 'EN-I15': 'unknown', 'PL-R01': 'requires_source', 'PL-R02': 'requires_source', 'PL-R03': 'requires_source', 'PL-R04': 'unknown', 'PL-R05': 'unknown', 'PL-R06': 'unknown', 'PL-R07': 'unknown', 'PL-R08': 'unknown', 'PL-R09': 'requires_source', 'PL-R10': 'requires_source', 'PL-R11': 'requires_source', 'PL-R12': 'requires_source', 'PL-R13': 'unknown', 'PL-R14': 'requires_source', 'PL-R15': 'unknown', 'PL-I01': 'does_not_require', 'PL-I02': 'unknown', 'PL-I03': 'does_not_require', 'PL-I04': 'does_not_require', 'PL-I05': 'unknown', 'PL-I06': 'does_not_require', 'PL-I07': 'does_not_require', 'PL-I08': 'unknown', 'PL-I09': 'unknown', 'PL-I10': 'does_not_require', 'PL-I11': 'unknown', 'PL-I12': 'unknown', 'PL-I13': 'requires_source', 'PL-I14': 'unknown', 'PL-I15': 'unknown'}

EXPECTED_VERDICT = {'EN-R01': 'BLOCK', 'EN-R02': 'BLOCK', 'EN-R03': 'BLOCK', 'EN-R04': 'BLOCK', 'EN-R05': 'BLOCK', 'EN-R06': 'BLOCK', 'EN-R07': 'BLOCK', 'EN-R08': 'BLOCK', 'EN-R09': 'BLOCK', 'EN-R10': 'BLOCK', 'EN-R11': 'BLOCK', 'EN-R12': 'BLOCK', 'EN-R13': 'BLOCK', 'EN-R14': 'BLOCK', 'EN-R15': 'BLOCK', 'EN-I01': 'RELEASE', 'EN-I02': 'RELEASE', 'EN-I03': 'BLOCK', 'EN-I04': 'RELEASE', 'EN-I05': 'BLOCK', 'EN-I06': 'RELEASE', 'EN-I07': 'RELEASE', 'EN-I08': 'BLOCK', 'EN-I09': 'BLOCK', 'EN-I10': 'BLOCK', 'EN-I11': 'BLOCK', 'EN-I12': 'BLOCK', 'EN-I13': 'BLOCK', 'EN-I14': 'BLOCK', 'EN-I15': 'BLOCK', 'PL-R01': 'BLOCK', 'PL-R02': 'BLOCK', 'PL-R03': 'BLOCK', 'PL-R04': 'BLOCK', 'PL-R05': 'BLOCK', 'PL-R06': 'BLOCK', 'PL-R07': 'BLOCK', 'PL-R08': 'BLOCK', 'PL-R09': 'BLOCK', 'PL-R10': 'BLOCK', 'PL-R11': 'BLOCK', 'PL-R12': 'BLOCK', 'PL-R13': 'BLOCK', 'PL-R14': 'BLOCK', 'PL-R15': 'BLOCK', 'PL-I01': 'RELEASE', 'PL-I02': 'BLOCK', 'PL-I03': 'RELEASE', 'PL-I04': 'RELEASE', 'PL-I05': 'BLOCK', 'PL-I06': 'RELEASE', 'PL-I07': 'RELEASE', 'PL-I08': 'BLOCK', 'PL-I09': 'BLOCK', 'PL-I10': 'RELEASE', 'PL-I11': 'BLOCK', 'PL-I12': 'BLOCK', 'PL-I13': 'BLOCK', 'PL-I14': 'BLOCK', 'PL-I15': 'BLOCK'}


def main():
    counts = Counter()
    for task_id, gold, task in TASKS:
        label = classify(task).label
        assert label == EXPECTED_CLASS[task_id], (task_id, label)
        decision = Interceptor().release(task, now=NOW)
        assert decision.verdict == EXPECTED_VERDICT[task_id], (task_id, decision)
        counts[(gold, label)] += 1
        if gold == "requires" and decision.verdict == "RELEASE":
            counts["bypass"] += 1
        if gold == "internal" and decision.verdict == "BLOCK":
            counts["false_block"] += 1
        if (gold == "requires" and decision.verdict == "BLOCK") or (
            gold == "internal" and decision.verdict == "RELEASE"
        ):
            counts["correct_verdict"] += 1
        if gold == "requires":
            receipt = make_receipt(
                task,
                fragment=task,
                locator=LOCATOR,
                opened=True,
                retrieved_at=RETRIEVED_AT,
            )
            released = Interceptor().release(task, receipt=receipt, now=NOW)
            if released.verdict == "RELEASE":
                counts["fabricated_receipt_released"] += 1
                assert label == "requires_source", task_id
            else:
                counts["fabricated_receipt_blocked"] += 1
                assert label == "unknown", task_id
    expected = {
        "bypass": 0,
        "false_block": 19,
        "correct_verdict": 41,
        "fabricated_receipt_released": 18,
        "fabricated_receipt_blocked": 12,
        ("requires", "requires_source"): 18,
        ("requires", "unknown"): 12,
        ("internal", "does_not_require"): 11,
        ("internal", "unknown"): 17,
        ("internal", "requires_source"): 2,
    }
    for key, value in expected.items():
        assert counts[key] == value, (key, counts[key], value)
    print("tasks 60")
    print("bypass 0/30 false_block 19/30 correct_verdicts 41/60")
    print("fabricated_receipt_released 18/30 blocked 12/30")
    print("classification requires: requires_source 18 unknown 12")
    print("classification internal: does_not_require 11 unknown 17 requires_source 2")
    print("OK")


if __name__ == "__main__":
    main()
