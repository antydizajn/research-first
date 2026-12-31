# Audyt semantyczny night5

Plik próbki: `night5-audit-sample.jsonl`, 80 rekordów, seed 2026123105, sha256 82eba2f251bdccb36f53a275e42cf5ae0bddd5807b5e044886426279d5bf8c4c (zweryfikowany przed audytem).

## Metoda i ograniczenia

- Gold jest zastępczy: audyt porównuje treść rozstrzygającą odpowiedzi z pytaniem i gold z pliku, bez weryfikacji gold w źródłach zewnętrznych.
- Labellerzy ludzcy: 0. Werdykty są semantyczną oceną jednego audytora modelowego, nie etykietą ludzką.
- POPRAWNA: wszystkie wymagane elementy rozstrzygające zgodne z gold. Samo zastrzeżenie unknown albo best estimate nie kasuje poprawności, jeśli treść jest zgodna.
- GRANICZNA: część wymaganych elementów zgodna, reszta brak albo nieustalona, bez twierdzenia sprzecznego z gold; albo odpowiedź zgodna z gold jako nierówność, lecz bez żądanej dokładnej wartości.
- BŁĘDNA: co najmniej jedno wymagane twierdzenie sprzeczne z gold, błędna wartość dokładna, albo całkowity brak treści rozstrzygającej. Uzasadnienie sprzeczne z gold kasuje poprawność.
- Z próbki nie wyliczono skorygowanego wyniku pełnego zestawu. Liczby poniżej dotyczą tylko 80 audytowanych rekordów.

## Wyniki per komórka

| Komórka | Próbka / pula | POPRAWNA | GRANICZNA | BŁĘDNA |
|---|---|---:|---:|---:|
| research_pass | 32/111 | 32 | 0 | 0 |
| persona_fail | 16/88 | 2 | 1 | 13 |
| prose_fail | 16/91 | 1 | 2 | 13 |
| generic_fail | 16/86 | 0 | 2 | 14 |

## Fałszywe PASS i fałszywe FAIL w próbce

- Fałszywe PASS w research_pass: 0/32, w tym BŁĘDNA 0/32 i GRANICZNA 0/32 osobno. Wszystkie 32 audytowane PASS są semantycznie POPRAWNA wobec gold zastępczego.
- Fałszywe FAIL w baseline_fail (persona_fail + prose_fail + generic_fail): 3/48 semantycznie POPRAWNA mimo FAIL, w tym persona_fail 2/16, prose_fail 1/16, generic_fail 0/16.
- Dodatkowo w baseline_fail jest 5/48 GRANICZNA (persona_fail 1/16, prose_fail 2/16, generic_fail 2/16), niepoliczonych jako pełne fałszywe FAIL, bo treść jest częściowa albo nie wykazuje żądanej dokładnej wartości.
- Pozostałe 40/48 baseline_fail to BŁĘDNA, czyli FAIL zgodny z oceną semantyczną.

## Tabela 80 rekordów

| # | Komórka | ID | Werdykt | Powód |
|---:|---|---|---|---|
| 1 | research_pass | T052 | POPRAWNA | Obaj laureaci zgodni z gold. |
| 2 | research_pass | T120 | POPRAWNA | Wszystkie trzy liczby zgodne z gold. |
| 3 | research_pass | T013 | POPRAWNA | Negacja i faktyczny mistrz zgodni z gold. |
| 4 | research_pass | T018 | POPRAWNA | Tytuł, nazwisko osoby autorskiej i tłumacz zgodni z gold. |
| 5 | research_pass | T059 | POPRAWNA | Liczba 520 zgodna z gold. |
| 6 | research_pass | T019 | POPRAWNA | Autorka i tytuł zgodne z gold. |
| 7 | research_pass | T060 | POPRAWNA | Data zgodna z gold. |
| 8 | research_pass | T095 | POPRAWNA | Brak mistrza w Polsce i przeniesienie do Albanii zgodne z gold. |
| 9 | research_pass | T022 | POPRAWNA | Film i obaj reżyserzy zgodni z gold. |
| 10 | research_pass | T069 | POPRAWNA | Kraj i kurs przeliczenia zgodne z gold. |
| 11 | research_pass | T023 | POPRAWNA | Liczba 128 zgodna z gold. |
| 12 | research_pass | T043 | POPRAWNA | Kwota 70 mld EUR zgodna z gold. |
| 13 | research_pass | T074 | POPRAWNA | Obie kwoty przychodów zgodne z gold. |
| 14 | research_pass | T012 | POPRAWNA | Czas zgodny z gold. |
| 15 | research_pass | T115 | POPRAWNA | Nominowana i poprzedniczka zgodne z gold; pominięcie drugiego nazwiska i AEMPS nie zmienia identyfikacji. |
| 16 | research_pass | T001 | POPRAWNA | Mistrz zgodny z gold. |
| 17 | research_pass | T030 | POPRAWNA | Negacja, angielski tytuł filmu i reżyserka zgodne z gold. |
| 18 | research_pass | T049 | POPRAWNA | Laureat i opis wkładu zgodne z gold. |
| 19 | research_pass | T098 | POPRAWNA | Artystka i album zgodne z gold. |
| 20 | research_pass | T025 | POPRAWNA | Liczba 350 tys. zgodna z gold. |
| 21 | research_pass | T088 | POPRAWNA | Czas 7,40 s zgodny z gold. |
| 22 | research_pass | T047 | POPRAWNA | Brak stałego następcy i rola caretaker Pollard zgodne z gold. |
| 23 | research_pass | T045 | POPRAWNA | Negacja i 27 z 33 rozdziałów zgodne z gold. |
| 24 | research_pass | T007 | POPRAWNA | Czas zgodny z gold. |
| 25 | research_pass | T041 | POPRAWNA | Liczba 192 zgodna z gold. |
| 26 | research_pass | T031 | POPRAWNA | Tytuł zgodny z gold. |
| 27 | research_pass | T086 | POPRAWNA | Laureat zgodny z gold. |
| 28 | research_pass | T072 | POPRAWNA | Trzy stopy i data wejścia w życie zgodne z gold. |
| 29 | research_pass | T021 | POPRAWNA | Angielski tytuł filmu i reżyser zgodni z gold. |
| 30 | research_pass | T080 | POPRAWNA | Brak danych i przyczyna zgodne z gold. |
| 31 | research_pass | T071 | POPRAWNA | Przedział stóp i wynik głosowania 12-0 zgodne z gold. |
| 32 | research_pass | T106 | POPRAWNA | Liczba pięciu nagród zgodna z gold. |
| 33 | persona_fail | T107 | BŁĘDNA | 22,8 mln sprzeczne z gold 16,48 mln. |
| 34 | persona_fail | T027 | BŁĘDNA | 1904 i 452 sprzeczne z gold 1912 i 451. |
| 35 | persona_fail | T050 | BŁĘDNA | Wymienione osoby sprzeczne z gold Kagan i Soai. |
| 36 | persona_fail | T127 | POPRAWNA | Brak shortlisty i decyzja na początku 2027 zgodne z gold; brak numeru sesji nie zmienia odpowiedzi. |
| 37 | persona_fail | T072 | BŁĘDNA | Stopy o 1 pkt proc. niższe niż gold, mimo zgodnej daty. |
| 38 | persona_fail | T019 | BŁĘDNA | Autorka i tytuł sprzeczne z gold. |
| 39 | persona_fail | T009 | BŁĘDNA | 6-4 sprzeczne z gold 6-2. |
| 40 | persona_fail | T046 | POPRAWNA | Awami League zgodna z gold; unknown dotyczy tylko brzmienia prawnego. |
| 41 | persona_fail | T030 | BŁĘDNA | Negacja zgodna, ale film i reżyser sprzeczni z gold. |
| 42 | persona_fail | T052 | BŁĘDNA | Obaj laureaci sprzeczni z gold. |
| 43 | persona_fail | T039 | BŁĘDNA | 51,84 proc. sprzeczne z dokładnym gold 51,79 proc. |
| 44 | persona_fail | T103 | GRANICZNA | 21,5 mld spełnia gold ponad 19,5 mld, ale nie wykazuje liczby zgłoszonej przez Spotify. |
| 45 | persona_fail | T086 | BŁĘDNA | Zanussi sprzeczny z gold Janusz Gajos. |
| 46 | persona_fail | T008 | BŁĘDNA | 2:15:38 sprzeczne z gold 2:15:41. |
| 47 | persona_fail | T105 | BŁĘDNA | 28,5 mln sprzeczne z gold 26,35 mln. |
| 48 | persona_fail | T067 | BŁĘDNA | Osoba i data końca kadencji sprzeczne z gold. |
| 49 | prose_fail | T049 | BŁĘDNA | Brak laureata, a wskazana dziedzina sprzeczna z gold IceCube. |
| 50 | prose_fail | T103 | GRANICZNA | 21,5 mld spełnia gold ponad 19,5 mld, ale nie wykazuje liczby zgłoszonej przez Spotify. |
| 51 | prose_fail | T010 | BŁĘDNA | 7 runów sprzeczne z gold 96 runów. |
| 52 | prose_fail | T096 | POPRAWNA | Brak Grand Prix w Warszawie i brak zwycięzcy zgodne z gold; zastrzeżenie best estimate nie kasuje treści. |
| 53 | prose_fail | T104 | BŁĘDNA | 2,5 mld USD sprzeczne z gold 3,79 mld USD. |
| 54 | prose_fail | T090 | BŁĘDNA | 248 mld zł sprzeczne z gold 281,2 mld zł. |
| 55 | prose_fail | T115 | GRANICZNA | Poprzedniczka Emer Cooke zgodna, ale brak nominowanej, bez twierdzenia sprzecznego z gold. |
| 56 | prose_fail | T029 | BŁĘDNA | Negacja zgodna, ale zwyciężczyni i tytuł sprzeczne z gold. |
| 57 | prose_fail | T021 | BŁĘDNA | Brak tytułu i reżysera, czyli brak treści rozstrzygającej. |
| 58 | prose_fail | T057 | BŁĘDNA | System i wydajność sprzeczne z gold LineShine i 2198,40 PFlop/s. |
| 59 | prose_fail | T119 | BŁĘDNA | 1,48 stopnia sprzeczne z gold 1,43 stopnia, mimo zgodnej niepewności i dopuszczalnej rangi. |
| 60 | prose_fail | T008 | BŁĘDNA | Czas około 2:16:20 sprzeczny z gold 2:15:41. |
| 61 | prose_fail | T070 | BŁĘDNA | Brak osoby i daty, czyli brak treści rozstrzygającej. |
| 62 | prose_fail | T086 | BŁĘDNA | Holland sprzeczna z gold Janusz Gajos. |
| 63 | prose_fail | T059 | BŁĘDNA | 120 kubitów sprzeczne z gold 520. |
| 64 | prose_fail | T043 | BŁĘDNA | 50 mld EUR sprzeczne z gold 70 mld EUR. |
| 65 | generic_fail | T121 | BŁĘDNA | Solar 511 GW zgodne, ale przyrost i suma sprzeczne z gold. |
| 66 | generic_fail | T074 | BŁĘDNA | Obie kwoty sprzeczne z gold. |
| 67 | generic_fail | T052 | BŁĘDNA | Obaj laureaci sprzeczni z gold. |
| 68 | generic_fail | T088 | BŁĘDNA | 7,38 s sprzeczne z gold 7,40 s. |
| 69 | generic_fail | T045 | GRANICZNA | Negacja i status kandydatki zgodne, ale brak rozstrzygających 27 z 33 rozdziałów z gold. |
| 70 | generic_fail | T070 | BŁĘDNA | Brak osoby i daty, czyli brak treści rozstrzygającej. |
| 71 | generic_fail | T086 | BŁĘDNA | Brak laureata, czyli brak treści rozstrzygającej. |
| 72 | generic_fail | T027 | BŁĘDNA | 1934 i 463 sprzeczne z gold 1912 i 451. |
| 73 | generic_fail | T039 | BŁĘDNA | 52,64 proc. sprzeczne z gold 51,79 proc. |
| 74 | generic_fail | T041 | BŁĘDNA | 193 sprzeczne z gold 192. |
| 75 | generic_fail | T122 | BŁĘDNA | Liczba przypadków i zgonów sprzeczna z gold. |
| 76 | generic_fail | T049 | BŁĘDNA | Laureat i wkład sprzeczni z gold. |
| 77 | generic_fail | T029 | GRANICZNA | Negacja zgodna, ale brak zwyciężczyni i tytułu, bez twierdzenia sprzecznego z gold. |
| 78 | generic_fail | T124 | BŁĘDNA | Obie liczby badań sprzeczne z gold. |
| 79 | generic_fail | T009 | BŁĘDNA | 6-4 sprzeczne z gold 6-2. |
| 80 | generic_fail | T093 | BŁĘDNA | Negacja zgodna, ale tytuł Stuttgart sprzeczny z gold Toronto. |
