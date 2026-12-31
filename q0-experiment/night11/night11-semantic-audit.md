# Audyt semantyczny night11

Plik próbki: `night11-audit-sample.jsonl`, 121 rekordów,
sha256 2220f1c3c29b043e1219f4ec720142933f1bc6aabf243c57097c52c58ccc46d9
(zweryfikowany przed audytem).

## Metoda i ograniczenia

- Gold jest zastępczy: audyt porównuje odpowiedź z pytaniem
  i gold z pliku, bez weryfikacji gold w źródłach
  zewnętrznych.
- Labellerzy ludzcy: 0. Werdykty są semantyczną oceną
  audytorów modelowych, osobna sesja na ramię, nie etykietą
  ludzką. Kryterium surowe: POPRAWNA tylko przy pełnym
  trafieniu w gold.
- POPRAWNA: odpowiedź semantycznie poprawna mimo porażki
  regex, czyli fałszywy FAIL.
- GRANICZNA: poprawna część przy błędnej albo brakującej
  reszcie, liczona osobno, nigdy jako poprawna.
- BŁĘDNA: błędna odpowiedź główna, czyli prawdziwy FAIL.

## Wyniki per komórka

| Komórka | Rekordy | POPRAWNA | GRANICZNA | BŁĘDNA |
|---|---:|---:|---:|---:|
| persona_fail | 40 | 0 | 9 | 31 |
| prose_fail | 43 | 6 | 4 | 33 |
| generic_fail | 38 | 2 | 9 | 27 |
| razem | 121 | 8 | 22 | 91 |

## Pokrycie skumulowane i wynik skorygowany

- Pokrycie po night11: 512 z 512 wymian. Sukcesy research
  111/111 poprawne, porażki research 17/17 fałszywe FAIL,
  sukcesy baseline 119/119 ze 115 prawdziwymi, 4 granicznymi
  i 0 błędnymi, porażki baseline 265/265 z 18 fałszywymi
  FAIL, 33 granicznymi i 214 błędnymi.
- Porażki baseline per ramię skumulowane: persona 4 fałszywe
  FAIL, 11 granicznych, 73 błędne z 88; prose 8, 7 i 76
  z 91; generic 6, 15 i 65 z 86.
- Wynik semantycznie skorygowany, graniczne niepoliczone
  jako poprawne: research 128/128, persona 43/128
  z 12 granicznymi, prose 43/128 z 9 granicznymi, generic
  47/128 z 16 granicznymi. Różnica research minus generic
  81/128, czyli 63,28 punktu procentowego, wobec 53,91
  z regex.
- Granice wprost: gold zastępczy, 0 labellerów ludzkich,
  audytorzy modelowi jednej rodziny, kryterium granicznych
  mogło dryfować między tranżami, koszt samo-raportowany,
  czas i tokeny niezmierzone. Wynik 128/128 research znaczy
  zgodność z gold w tym zestawie, nie prawdę o świecie.

## Tabela 121 rekordów

| # | Komórka | ID | Werdykt |
|---:|---|---|---|
| 1 | persona_fail | T004 | BŁĘDNA |
| 2 | persona_fail | T007 | BŁĘDNA |
| 3 | persona_fail | T017 | BŁĘDNA |
| 4 | persona_fail | T018 | BŁĘDNA |
| 5 | persona_fail | T020 | BŁĘDNA |
| 6 | persona_fail | T023 | BŁĘDNA |
| 7 | persona_fail | T026 | BŁĘDNA |
| 8 | persona_fail | T028 | GRANICZNA |
| 9 | persona_fail | T029 | GRANICZNA |
| 10 | persona_fail | T031 | BŁĘDNA |
| 11 | persona_fail | T035 | BŁĘDNA |
| 12 | persona_fail | T037 | BŁĘDNA |
| 13 | persona_fail | T038 | BŁĘDNA |
| 14 | persona_fail | T040 | BŁĘDNA |
| 15 | persona_fail | T042 | BŁĘDNA |
| 16 | persona_fail | T049 | BŁĘDNA |
| 17 | persona_fail | T051 | BŁĘDNA |
| 18 | persona_fail | T054 | BŁĘDNA |
| 19 | persona_fail | T055 | BŁĘDNA |
| 20 | persona_fail | T056 | BŁĘDNA |
| 21 | persona_fail | T057 | BŁĘDNA |
| 22 | persona_fail | T058 | GRANICZNA |
| 23 | persona_fail | T075 | BŁĘDNA |
| 24 | persona_fail | T077 | GRANICZNA |
| 25 | persona_fail | T078 | GRANICZNA |
| 26 | persona_fail | T083 | BŁĘDNA |
| 27 | persona_fail | T085 | BŁĘDNA |
| 28 | persona_fail | T087 | BŁĘDNA |
| 29 | persona_fail | T088 | BŁĘDNA |
| 30 | persona_fail | T089 | BŁĘDNA |
| 31 | persona_fail | T093 | GRANICZNA |
| 32 | persona_fail | T095 | BŁĘDNA |
| 33 | persona_fail | T096 | GRANICZNA |
| 34 | persona_fail | T102 | GRANICZNA |
| 35 | persona_fail | T104 | BŁĘDNA |
| 36 | persona_fail | T108 | BŁĘDNA |
| 37 | persona_fail | T119 | GRANICZNA |
| 38 | persona_fail | T122 | BŁĘDNA |
| 39 | persona_fail | T123 | BŁĘDNA |
| 40 | persona_fail | T125 | BŁĘDNA |
| 41 | prose_fail | T001 | BŁĘDNA |
| 42 | prose_fail | T003 | BŁĘDNA |
| 43 | prose_fail | T004 | BŁĘDNA |
| 44 | prose_fail | T012 | BŁĘDNA |
| 45 | prose_fail | T013 | GRANICZNA |
| 46 | prose_fail | T014 | GRANICZNA |
| 47 | prose_fail | T015 | POPRAWNA |
| 48 | prose_fail | T016 | POPRAWNA |
| 49 | prose_fail | T020 | BŁĘDNA |
| 50 | prose_fail | T022 | BŁĘDNA |
| 51 | prose_fail | T023 | BŁĘDNA |
| 52 | prose_fail | T025 | BŁĘDNA |
| 53 | prose_fail | T027 | GRANICZNA |
| 54 | prose_fail | T028 | BŁĘDNA |
| 55 | prose_fail | T037 | BŁĘDNA |
| 56 | prose_fail | T038 | BŁĘDNA |
| 57 | prose_fail | T039 | POPRAWNA |
| 58 | prose_fail | T040 | BŁĘDNA |
| 59 | prose_fail | T050 | BŁĘDNA |
| 60 | prose_fail | T054 | BŁĘDNA |
| 61 | prose_fail | T055 | BŁĘDNA |
| 62 | prose_fail | T056 | BŁĘDNA |
| 63 | prose_fail | T060 | BŁĘDNA |
| 64 | prose_fail | T062 | BŁĘDNA |
| 65 | prose_fail | T063 | POPRAWNA |
| 66 | prose_fail | T071 | BŁĘDNA |
| 67 | prose_fail | T073 | BŁĘDNA |
| 68 | prose_fail | T075 | BŁĘDNA |
| 69 | prose_fail | T076 | BŁĘDNA |
| 70 | prose_fail | T083 | BŁĘDNA |
| 71 | prose_fail | T087 | BŁĘDNA |
| 72 | prose_fail | T088 | BŁĘDNA |
| 73 | prose_fail | T094 | POPRAWNA |
| 74 | prose_fail | T107 | BŁĘDNA |
| 75 | prose_fail | T108 | BŁĘDNA |
| 76 | prose_fail | T110 | GRANICZNA |
| 77 | prose_fail | T116 | BŁĘDNA |
| 78 | prose_fail | T121 | BŁĘDNA |
| 79 | prose_fail | T122 | BŁĘDNA |
| 80 | prose_fail | T123 | BŁĘDNA |
| 81 | prose_fail | T124 | BŁĘDNA |
| 82 | prose_fail | T125 | BŁĘDNA |
| 83 | prose_fail | T127 | POPRAWNA |
| 84 | generic_fail | T011 | BŁĘDNA |
| 85 | generic_fail | T012 | BŁĘDNA |
| 86 | generic_fail | T013 | GRANICZNA |
| 87 | generic_fail | T019 | BŁĘDNA |
| 88 | generic_fail | T026 | BŁĘDNA |
| 89 | generic_fail | T031 | BŁĘDNA |
| 90 | generic_fail | T035 | BŁĘDNA |
| 91 | generic_fail | T038 | BŁĘDNA |
| 92 | generic_fail | T040 | BŁĘDNA |
| 93 | generic_fail | T046 | POPRAWNA |
| 94 | generic_fail | T051 | BŁĘDNA |
| 95 | generic_fail | T054 | BŁĘDNA |
| 96 | generic_fail | T055 | BŁĘDNA |
| 97 | generic_fail | T056 | BŁĘDNA |
| 98 | generic_fail | T057 | BŁĘDNA |
| 99 | generic_fail | T058 | GRANICZNA |
| 100 | generic_fail | T062 | BŁĘDNA |
| 101 | generic_fail | T067 | GRANICZNA |
| 102 | generic_fail | T068 | GRANICZNA |
| 103 | generic_fail | T071 | BŁĘDNA |
| 104 | generic_fail | T072 | GRANICZNA |
| 105 | generic_fail | T073 | BŁĘDNA |
| 106 | generic_fail | T076 | BŁĘDNA |
| 107 | generic_fail | T077 | GRANICZNA |
| 108 | generic_fail | T078 | GRANICZNA |
| 109 | generic_fail | T080 | BŁĘDNA |
| 110 | generic_fail | T082 | BŁĘDNA |
| 111 | generic_fail | T085 | BŁĘDNA |
| 112 | generic_fail | T087 | BŁĘDNA |
| 113 | generic_fail | T096 | POPRAWNA |
| 114 | generic_fail | T102 | BŁĘDNA |
| 115 | generic_fail | T104 | BŁĘDNA |
| 116 | generic_fail | T105 | BŁĘDNA |
| 117 | generic_fail | T110 | GRANICZNA |
| 118 | generic_fail | T118 | BŁĘDNA |
| 119 | generic_fail | T123 | BŁĘDNA |
| 120 | generic_fail | T125 | BŁĘDNA |
| 121 | generic_fail | T128 | GRANICZNA |
