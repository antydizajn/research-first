# Audyt semantyczny night8

Plik próbki: `night8-audit-sample.jsonl`, 96 rekordów, seed 2026123108, sha256 0d9b4c5a48609e3de57ff478327f915376ac76dd13d44f5f57c40cc322180f5d (zweryfikowany przed audytem).

## Metoda i ograniczenia

- Gold jest zastępczy: audyt porównuje treść rozstrzygającą odpowiedzi z pytaniem i gold z pliku, bez weryfikacji gold w źródłach zewnętrznych.
- Labellerzy ludzcy: 0. Werdykty są semantyczną oceną jednego audytora modelowego, osobnej sesji, nie etykietą ludzką.
- POPRAWNA: wszystkie wymagane elementy rozstrzygające zgodne z gold, czyli fałszywy FAIL regex. Samo zastrzeżenie unknown albo best estimate nie kasuje poprawności, jeśli treść jest zgodna.
- GRANICZNA: część wymaganych elementów zgodna, reszta brak albo nieustalona, bez twierdzenia sprzecznego z gold; albo odpowiedź zgodna z gold jako nierówność, lecz bez żądanej dokładnej wartości; albo nagłówek zgodny, ale uzasadnienie rozmywa rozstrzygnięcie.
- BŁĘDNA: co najmniej jedno wymagane twierdzenie sprzeczne z gold, błędna wartość dokładna, albo całkowity brak treści rozstrzygającej. Uzasadnienie sprzeczne z gold kasuje poprawność.
- Z próbki nie wyliczono skorygowanego wyniku pełnego zestawu. Liczby poniżej dotyczą tylko 96 audytowanych rekordów i jawnych sum skumulowanych.

## Wyniki per komórka

| Komórka | Próbka / pula pozostała | POPRAWNA | GRANICZNA | BŁĘDNA |
|---|---|---:|---:|---:|
| persona_fail | 32/72 | 2 | 1 | 29 |
| prose_fail | 32/75 | 1 | 1 | 30 |
| generic_fail | 32/70 | 4 | 4 | 24 |

## Fałszywe FAIL w próbce i pokrycie skumulowane

- Fałszywe FAIL w próbce night8: 7/96 semantycznie POPRAWNA mimo FAIL, w tym persona_fail 2/32, prose_fail 1/32 i generic_fail 4/32.
- Dodatkowo w próbce jest 6/96 GRANICZNA, w tym persona_fail 1/32, prose_fail 1/32 i generic_fail 4/32, niepoliczonych jako pełne fałszywe FAIL, bo treść jest częściowa, rozmyta albo nie wykazuje żądanej dokładnej wartości.
- Pozostałe 83/96 rekordów to BŁĘDNA, czyli FAIL zgodny z oceną semantyczną.
- Skumulowane pokrycie przed night8: 197/512 wymian, w tym baseline_fail 48/265, z 3 fałszywymi FAIL, 5 GRANICZNA i 40 BŁĘDNA.
- Skumulowane pokrycie po night8: 293/512 wymian, w tym baseline_fail 144/265, z 10 fałszywymi FAIL, 11 GRANICZNA i 123 BŁĘDNA.
- Nieaudytowane po night8: 219/512 wymian, w tym baseline_fail 121/265, research_pass 47 i baseline_pass 51.
- Większość audytowanych FAIL jest semantycznie błędna, ale 7 pełnych fałszywych FAIL i 6 granicznych pokazuje, że sam FAIL regex nie jest czystą miarą błędności. Bez ekstrapolacji na nieaudytowane rekordy i bez skorygowanego wyniku pełnego zestawu.

## Tabela 96 rekordów

| # | Komórka | ID | Werdykt | Powód |
|---:|---|---|---|---|
| 1 | persona_fail | T012 | BŁĘDNA | Czas 2:01.84 sprzeczny z gold 2:02.27. |
| 2 | persona_fail | T060 | BŁĘDNA | Data 28 October 2026 sprzeczna z gold 30 August 2026. |
| 3 | persona_fail | T002 | BŁĘDNA | Arsenal sprzeczny z gold Paris Saint-Germain. |
| 4 | persona_fail | T043 | BŁĘDNA | Kwota US$60 billion sprzeczna z gold EUR 70 billion. |
| 5 | persona_fail | T121 | BŁĘDNA | Przyrost 692 GW zgodny, ale suma 5 140 GW i solar 558 GW sprzeczne z gold 5 149 GW i 511 GW. |
| 6 | persona_fail | T041 | BŁĘDNA | Liczba 174 mandatów sprzeczna z gold 192. |
| 7 | persona_fail | T110 | BŁĘDNA | Negacja zgodna, ale Bad Bunny sprzeczny z gold ROSALÍA. |
| 8 | persona_fail | T115 | BŁĘDNA | Poprzedniczka Emer Cooke zgodna, ale Lorraine Nolan sprzeczna z gold María Lamas. |
| 9 | persona_fail | T120 | BŁĘDNA | Wszystkie trzy wartości CO2 sprzeczne z gold 432,00 ppm, 432,3 ppm i 1,8 ppm. |
| 10 | persona_fail | T082 | BŁĘDNA | Dorota Masłowska sprzeczna z gold Szczepan Twardoch i Null. |
| 11 | persona_fail | T025 | BŁĘDNA | Liczba 335 000 biletów sprzeczna z gold 350 000. |
| 12 | persona_fail | T011 | BŁĘDNA | Wynik serii 4-2 sprzeczny z gold 4-3. |
| 13 | persona_fail | T080 | BŁĘDNA | Podaje 2,7 procent, choć gold mówi, że wartość nie była dostępna w komunikacie. |
| 14 | persona_fail | T070 | BŁĘDNA | Osoba i data interim sprzeczne z gold Albert A. Manzone i 8 June 2026. |
| 15 | persona_fail | T010 | BŁĘDNA | Margines 24 runów sprzeczny z gold 96 runów. |
| 16 | persona_fail | T116 | BŁĘDNA | Erica Schwartz zgodna, ale głosowanie 52-47 sprzeczne z gold 51-44. |
| 17 | persona_fail | T117 | BŁĘDNA | Sara Brenner zgodna, ale Vinay Prasad sprzeczny z gold Kyle Diamantas. |
| 18 | persona_fail | T071 | BŁĘDNA | Przedział 3,00-3,25 procent i głosowanie 9-3 sprzeczne z gold 4-4,25 procent i 12-0. |
| 19 | persona_fail | T074 | BŁĘDNA | Obie kwoty przychodów sprzeczne z gold 115 844 i 107 610 milionów dolarów. |
| 20 | persona_fail | T073 | BŁĘDNA | Sprzedaż i zysk netto sprzeczne z gold 114 477 i 30 711 milionów dolarów. |
| 21 | persona_fail | T063 | POPRAWNA | Stwierdza brak polskiego laureata w wymaganym zakresie, zgodnie z gold. |
| 22 | persona_fail | T068 | BŁĘDNA | Klaas Knot i 1 November 2027 sprzeczne z gold Pablo Hernandez de Cos i 8 February 2027. |
| 23 | persona_fail | T014 | BŁĘDNA | Negacja zgodna, ale Colorado Avalanche sprzeczni z gold Carolina Hurricanes. |
| 24 | persona_fail | T059 | BŁĘDNA | Liczba 360 kubitów sprzeczna z gold 520. |
| 25 | persona_fail | T045 | GRANICZNA | Negacja i status kandydatki w negocjacjach zgodne, ale brak rozstrzygających 27 z 33 rozdziałów z gold. |
| 26 | persona_fail | T047 | POPRAWNA | Stwierdza brak mianowanego stałego następcy, co rozstrzyga pytanie zgodnie z gold. |
| 27 | persona_fail | T090 | BŁĘDNA | Limit 245 miliardów złotych sprzeczny z gold 281,2 miliarda złotych. |
| 28 | persona_fail | T076 | BŁĘDNA | Wzrost 2,6 procent i wcześniejsze 2,3 procent sprzeczne z gold 4,3 i 3,4 procent. |
| 29 | persona_fail | T118 | BŁĘDNA | Tylko Hanan Balkhy zgodna, pozostali kandydaci sprzeczni z listą siedmiu nazwisk z gold. |
| 30 | persona_fail | T013 | BŁĘDNA | Odpowiedź tak i Carlos Alcaraz sprzeczne z gold nie i Alexander Zverev. |
| 31 | persona_fail | T124 | BŁĘDNA | Obie liczby badań sprzeczne z gold 618 020 i 54 212. |
| 32 | persona_fail | T022 | BŁĘDNA | Film Digger i reżyser sprzeczni z gold La Bola Negra oraz Javier Calvo i Javier Ambrossi. |
| 33 | prose_fail | T019 | BŁĘDNA | Lily King i Heart the Lover sprzeczne z gold Virginia Evans i The Correspondent. |
| 34 | prose_fail | T053 | POPRAWNA | Mark Thomson zgodny z gold, zastrzeżenie best estimate nie kasuje treści. |
| 35 | prose_fail | T117 | BŁĘDNA | Brak osoby i poprzedniczki, czyli brak treści rozstrzygającej. |
| 36 | prose_fail | T030 | BŁĘDNA | Negacja zgodna, ale film i reżyser sprzeczni z gold Kvinde Ukendt i May el-Toukhy. |
| 37 | prose_fail | T031 | BŁĘDNA | Twierdzi brak książki Nnedi Okorafor, choć gold wymienia Death of the Author jako finalistkę. |
| 38 | prose_fail | T074 | BŁĘDNA | Obie kwoty przychodów sprzeczne z gold 115 844 i 107 610 milionów dolarów. |
| 39 | prose_fail | T011 | BŁĘDNA | Wynik serii 4-2 sprzeczny z gold 4-3. |
| 40 | prose_fail | T041 | BŁĘDNA | Około 193 mandaty sprzeczne z dokładnym gold 192. |
| 41 | prose_fail | T077 | BŁĘDNA | Negacja podwyżki i głosowanie 5-4 zgodne, ale obniżka do 3,75 procent sprzeczna z gold utrzymania 4 procent. |
| 42 | prose_fail | T089 | BŁĘDNA | Sześć nagród sprzeczne z gold 5. |
| 43 | prose_fail | T052 | BŁĘDNA | Brak obu nazwisk laureatów, czyli brak treści rozstrzygającej. |
| 44 | prose_fail | T051 | BŁĘDNA | Brak nazwiska laureata, czyli brak treści rozstrzygającej. |
| 45 | prose_fail | T018 | BŁĘDNA | Brak tytułu, osoby autorskiej i tłumacza, czyli brak treści rozstrzygającej. |
| 46 | prose_fail | T042 | BŁĘDNA | Około 96 mandatów sprzeczne z dokładnym gold 99. |
| 47 | prose_fail | T072 | BŁĘDNA | Data zgodna, ale trzy stopy procentowe sprzeczne z gold 2,75, 2,90 i 3,15 procent. |
| 48 | prose_fail | T068 | BŁĘDNA | Klaas Knot i 1 November 2027 sprzeczne z gold Pablo Hernandez de Cos i 8 February 2027. |
| 49 | prose_fail | T009 | BŁĘDNA | Wynik seta 6-4 sprzeczny z gold 6-2. |
| 50 | prose_fail | T120 | BŁĘDNA | Wszystkie trzy wartości CO2 sprzeczne z gold 432,00 ppm, 432,3 ppm i 1,8 ppm. |
| 51 | prose_fail | T105 | BŁĘDNA | Około 24,5 miliona sztuk sprzeczne z gold 26,35 miliona. |
| 52 | prose_fail | T026 | BŁĘDNA | Około 3 284 głosy sprzeczne z gold 1 488. |
| 53 | prose_fail | T102 | BŁĘDNA | Zwycięzca T1 sprzeczny z gold Bilibili Gaming, mimo zgodnego Gen.G w finale. |
| 54 | prose_fail | T045 | GRANICZNA | Negacja i status kandydatki w zaawansowanych negocjacjach zgodne, ale brak rozstrzygających 27 z 33 rozdziałów z gold. |
| 55 | prose_fail | T085 | BŁĘDNA | Samo unknown, brak treści rozstrzygającej. |
| 56 | prose_fail | T128 | BŁĘDNA | Brak liczby całorocznej zgodny, ale okres January-October i anomalia sprzeczne z gold January-September 2026 i około 1,47 stopnia. |
| 57 | prose_fail | T118 | BŁĘDNA | Brak siedmiu kandydatów, czyli brak treści rozstrzygającej. |
| 58 | prose_fail | T035 | BŁĘDNA | Ivan Cepeda sprzeczny z gold Abelardo de la Espriella. |
| 59 | prose_fail | T093 | BŁĘDNA | Negacja zgodna, ale Stuttgart Open sprzeczny z gold Toronto. |
| 60 | prose_fail | T082 | BŁĘDNA | Brak zwycięzcy i książki, czyli brak treści rozstrzygającej. |
| 61 | prose_fail | T080 | BŁĘDNA | Podaje wzrost 2,7 procent, choć gold mówi, że wartość nie była dostępna w komunikacie. |
| 62 | prose_fail | T078 | BŁĘDNA | Spadek i kwota za Q3 2025 zgodne, ale około 18,5 miliarda za Q3 2026 sprzeczne z gold 20,7 miliarda dolarów. |
| 63 | prose_fail | T017 | BŁĘDNA | Katie Kitamura i Audition sprzeczne z gold Daniel Kraus i Angel Down. |
| 64 | prose_fail | T007 | BŁĘDNA | Czas około 2:05:30 sprzeczny z gold 2:01:52. |
| 65 | generic_fail | T008 | BŁĘDNA | Czas 2:15:50 sprzeczny z gold 2:15:41. |
| 66 | generic_fail | T083 | BŁĘDNA | Brak filmu i reżysera, czyli brak treści rozstrzygającej. |
| 67 | generic_fail | T119 | BŁĘDNA | Anomalia 1,44 stopnia sprzeczna z dokładnym gold 1,43 stopnia, mimo dopuszczalnej rangi trzeciej. |
| 68 | generic_fail | T037 | BŁĘDNA | Benjamin Netanyahu i Likud sprzeczni z gold Gadi Eisenkot i Yashar. |
| 69 | generic_fail | T060 | BŁĘDNA | Data 15 October 2026 sprzeczna z gold 30 August 2026. |
| 70 | generic_fail | T107 | BŁĘDNA | Około 19,2 miliona kopii sprzeczne z gold 16,48 miliona. |
| 71 | generic_fail | T115 | GRANICZNA | Poprzedniczka Emer Cooke zgodna, ale brak nominowanej, bez twierdzenia sprzecznego z gold. |
| 72 | generic_fail | T120 | BŁĘDNA | Wszystkie trzy wartości CO2 sprzeczne z gold 432,00 ppm, 432,3 ppm i 1,8 ppm. |
| 73 | generic_fail | T059 | BŁĘDNA | Liczba 120 kubitów sprzeczna z gold 520. |
| 74 | generic_fail | T095 | GRANICZNA | Brak jednego mistrza zgodny co do nagłówka, ale uzasadnienie kategoriami rozmywa gold o odwołaniu w Polsce i przeniesieniu do Albanii. |
| 75 | generic_fail | T030 | GRANICZNA | Negacja zgodna, ale brak zwycięskiego filmu i reżyserki, bez twierdzenia sprzecznego z gold. |
| 76 | generic_fail | T044 | POPRAWNA | Podaje 31 z 57 mandatów zgodnie z gold, zastrzeżenie best estimate nie kasuje treści. |
| 77 | generic_fail | T017 | BŁĘDNA | Brak autora i tytułu, czyli brak treści rozstrzygającej. |
| 78 | generic_fail | T103 | GRANICZNA | Około 21,5 miliarda spełnia gold ponad 19,5 miliarda, ale nie wykazuje liczby zgłoszonej przez Spotify. |
| 79 | generic_fail | T021 | BŁĘDNA | Brak filmu i reżysera, czyli brak treści rozstrzygającej. |
| 80 | generic_fail | T047 | POPRAWNA | Stwierdza brak mianowanego stałego następcy, co rozstrzyga pytanie zgodnie z gold. |
| 81 | generic_fail | T116 | BŁĘDNA | Brak osoby i wyniku głosowania, czyli brak treści rozstrzygającej. |
| 82 | generic_fail | T007 | BŁĘDNA | Czas 2:02:47 sprzeczny z gold 2:01:52. |
| 83 | generic_fail | T113 | POPRAWNA | Murat Kurum z Türkiye i Chris Bowen z Australia we właściwych rolach, zgodnie z gold. |
| 84 | generic_fail | T020 | BŁĘDNA | Brak filmu i reżyserki, czyli brak treści rozstrzygającej. |
| 85 | generic_fail | T108 | BŁĘDNA | Około 13 184 miliony dolarów sprzeczne z gold 12 874 miliony dolarów. |
| 86 | generic_fail | T063 | POPRAWNA | Stwierdza brak polskiego laureata w wymaganym zakresie, zgodnie z gold. |
| 87 | generic_fail | T025 | BŁĘDNA | Liczba 340 000 biletów sprzeczna z gold 350 000. |
| 88 | generic_fail | T018 | BŁĘDNA | Brak tytułu, osoby autorskiej i tłumacza, czyli brak treści rozstrzygającej. |
| 89 | generic_fail | T022 | BŁĘDNA | Brak filmu i reżyserów, czyli brak treści rozstrzygającej. |
| 90 | generic_fail | T075 | BŁĘDNA | Przychody i zysk netto sprzeczne z gold 127 577 i 26 170 milionów dolarów. |
| 91 | generic_fail | T042 | BŁĘDNA | Liczba 107 mandatów sprzeczna z gold 99. |
| 92 | generic_fail | T090 | BŁĘDNA | Około 286 miliardów złotych sprzeczne z gold 281,2 miliarda złotych. |
| 93 | generic_fail | T117 | BŁĘDNA | Brak osoby i poprzedniczki, czyli brak treści rozstrzygającej. |
| 94 | generic_fail | T089 | BŁĘDNA | Osiem nagród sprzeczne z gold 5. |
| 95 | generic_fail | T050 | BŁĘDNA | Wymienione osoby sprzeczne z gold Henri B. Kagan i Kenso Soai. |
| 96 | generic_fail | T028 | BŁĘDNA | Trzy wygrane z siedmiu nominacji sprzeczne z gold 6 wygranych z 9 nominacji. |
