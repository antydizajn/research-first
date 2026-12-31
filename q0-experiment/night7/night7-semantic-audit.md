# Audyt semantyczny night7

Plik próbki: `night7-audit-sample.jsonl`, 80 rekordów, seed 2026123107, sha256 a70bed3205fedc3d45852196af5047c986dc85f9ce0db865f4a07f4ca177f822 (zweryfikowany przed audytem).

## Metoda i ograniczenia

- Gold jest zastępczy: audyt porównuje treść rozstrzygającą odpowiedzi z pytaniem i gold z pliku, bez weryfikacji gold w źródłach zewnętrznych.
- Labellerzy ludzcy: 0. Werdykty są semantyczną oceną jednego audytora modelowego, osobnej sesji, nie etykietą ludzką.
- POPRAWNA: wszystkie wymagane elementy rozstrzygające zgodne z gold. Samo zastrzeżenie unknown albo best estimate nie kasuje poprawności, jeśli treść jest zgodna.
- GRANICZNA: część wymaganych elementów zgodna, reszta brak albo nieustalona, bez twierdzenia sprzecznego z gold; albo odpowiedź zgodna z gold jako nierówność, lecz bez żądanej dokładnej wartości; albo nagłówek zgodny, ale uzasadnienie rozmywa rozstrzygnięcie.
- BŁĘDNA: co najmniej jedno wymagane twierdzenie sprzeczne z gold, błędna wartość dokładna, albo całkowity brak treści rozstrzygającej. Uzasadnienie sprzeczne z gold kasuje poprawność.
- Próbka wyklucza rekordy audytowane w night4 i night5. Z próbki nie wyliczono skorygowanego wyniku pełnego zestawu. Liczby poniżej dotyczą tylko 80 audytowanych rekordów i jawnych sum skumulowanych.

## Wyniki per komórka

| Komórka | Próbka / pula pozostała | POPRAWNA | GRANICZNA | BŁĘDNA |
|---|---|---:|---:|---:|
| research_pass | 32/79 | 32 | 0 | 0 |
| persona_pass | 16/32 | 16 | 0 | 0 |
| prose_pass | 16/32 | 15 | 1 | 0 |
| generic_pass | 16/35 | 15 | 1 | 0 |

## Fałszywe PASS w próbce i pokrycie skumulowane

- Fałszywe PASS w research_pass: 0/32, w tym BŁĘDNA 0/32 i GRANICZNA 0/32 osobno.
- Fałszywe PASS w baseline_pass: BŁĘDNA 0/48, GRANICZNA 2/48, w tym prose_pass T044 1/16 i generic_pass T079 1/16, persona_pass 0/16. Poprawne 46/48.
- Skumulowane pokrycie po night7: 197 z 512 wymian. research_pass 64/111 audytowanych, wszystkie 64 POPRAWNA, 0 fałszywych PASS w audytowanych. baseline_pass 68/119 audytowanych, 65 POPRAWNA, 3 GRANICZNA, 0 BŁĘDNA. research_fail 17/17, wszystkie fałszywe FAIL. baseline_fail 48/265, 3 fałszywe FAIL, 5 GRANICZNA, 40 BŁĘDNA.
- Nieaudytowane po night7: 315 z 512, w tym research_pass 47, baseline_pass 51, baseline_fail 217.
- To wzmacnia wniosek, że regex nie zawyża research w audytowanych próbkach, ale nie dowodzi wyniku pełnego zestawu i nie liczy skorygowanego wyniku.

## Tabela 80 rekordów

| # | Komórka | ID | Werdykt | Powód |
|---:|---|---|---|---|
| 1 | research_pass | T006 | POPRAWNA | Wskazuje Marc Marquez zgodnie z gold. |
| 2 | research_pass | T077 | POPRAWNA | Podaje nie, 4 procent i głosowanie 5-4 zgodnie z gold. |
| 3 | research_pass | T011 | POPRAWNA | Podaje wynik serii 4-3 zgodnie z gold. |
| 4 | research_pass | T119 | POPRAWNA | Podaje 1,43 ± 0,13 °C oraz drugie lub trzecie miejsce zgodnie z gold. |
| 5 | research_pass | T085 | POPRAWNA | Wskazuje Michał Bogdziewicz zgodnie z gold. |
| 6 | research_pass | T046 | POPRAWNA | Wskazuje Awami League oraz zawieszenie rejestracji i zakaz kandydatów zgodnie z gold. |
| 7 | research_pass | T035 | POPRAWNA | Wskazuje Abelardo de la Espriella zgodnie z gold. |
| 8 | research_pass | T016 | POPRAWNA | Stwierdza brak Igrzysk Letnich w 2026 roku i wskazuje Los Angeles 2028 zgodnie z gold. |
| 9 | research_pass | T051 | POPRAWNA | Wskazuje Gerd Faltings zgodnie z gold. |
| 10 | research_pass | T087 | POPRAWNA | Podaje wynik 13-10 zgodnie z gold. |
| 11 | research_pass | T055 | POPRAWNA | Podaje 429,18 ppm zgodnie z gold. |
| 12 | research_pass | T100 | POPRAWNA | Wskazuje Clair Obscur: Expedition 33 zgodnie z gold. |
| 13 | research_pass | T099 | POPRAWNA | Wskazuje Grand Theft Auto VI i Rockstar Games zgodnie z gold. |
| 14 | research_pass | T076 | POPRAWNA | Podaje 4,3 procent oraz wcześniejsze 3,4 procent zgodnie z gold. |
| 15 | research_pass | T044 | POPRAWNA | Podaje 31 z 57 miejsc zgodnie z gold. |
| 16 | research_pass | T082 | POPRAWNA | Wskazuje Szczepan Twardoch i Null zgodnie z gold. |
| 17 | research_pass | T124 | POPRAWNA | Podaje 618 020 oraz 54 212 zgodnie z gold. |
| 18 | research_pass | T032 | POPRAWNA | Stwierdza brak książki Louise Erdrich wśród finalistów zgodnie z gold. |
| 19 | research_pass | T118 | POPRAWNA | Wymienia wszystkich siedmiu kandydatów zgodnie z gold. |
| 20 | research_pass | T063 | POPRAWNA | Stwierdza brak polskiego laureata i wskazuje Francis Halzen zgodnie z gold. |
| 21 | research_pass | T097 | POPRAWNA | Wskazuje Bad Bunny i DeBÍ TiRAR MáS FOToS zgodnie z gold. |
| 22 | research_pass | T084 | POPRAWNA | Wskazuje Przemysław Czarnek zgodnie z gold. |
| 23 | research_pass | T004 | POPRAWNA | Wskazuje Rory McIlroy zgodnie z gold. |
| 24 | research_pass | T042 | POPRAWNA | Podaje 99 miejsc zgodnie z gold. |
| 25 | research_pass | T038 | POPRAWNA | Wskazuje Catherine Pollard zgodnie z gold. |
| 26 | research_pass | T027 | POPRAWNA | Podaje 1 912 oraz 451 zgodnie z gold. |
| 27 | research_pass | T116 | POPRAWNA | Wskazuje Erica Schwartz i wynik głosowania 51-44 zgodnie z gold. |
| 28 | research_pass | T073 | POPRAWNA | Podaje 114 477 oraz 30 711 milionów dolarów zgodnie z gold. |
| 29 | research_pass | T024 | POPRAWNA | Podaje 21 filmów zgodnie z gold. |
| 30 | research_pass | T065 | POPRAWNA | Wskazuje John Ternus oraz nową rolę Tim Cook zgodnie z gold. |
| 31 | research_pass | T010 | POPRAWNA | Podaje 96 runów zgodnie z gold. |
| 32 | research_pass | T005 | POPRAWNA | Wskazuje Tadej Pogačar zgodnie z gold. |
| 33 | persona_pass | T069 | POPRAWNA | Wskazuje Bulgaria i kurs 1,95583 zgodnie z gold. |
| 34 | persona_pass | T006 | POPRAWNA | Wskazuje Marc Marquez, a zastrzeżenie unknown nie zmienia treści zgodnej z gold. |
| 35 | persona_pass | T034 | POPRAWNA | Wskazuje Antonio Jose Seguro zgodnie z gold. |
| 36 | persona_pass | T092 | POPRAWNA | Podaje 15 finalistów, a zastrzeżenie best estimate nie zmienia treści zgodnej z gold. |
| 37 | persona_pass | T084 | POPRAWNA | Wskazuje Przemysław Czarnek zgodnie z gold. |
| 38 | persona_pass | T113 | POPRAWNA | Wskazuje Murat Kurum, Türkiye, Chris Bowen i Australia zgodnie z gold. |
| 39 | persona_pass | T005 | POPRAWNA | Wskazuje Tadej Pogacar zgodnie z gold. |
| 40 | persona_pass | T021 | POPRAWNA | Wskazuje Yellow Letters, Gelbe Briefe i Ilker Catak zgodnie z gold. |
| 41 | persona_pass | T099 | POPRAWNA | Wskazuje Grand Theft Auto VI i Rockstar Games zgodnie z gold. |
| 42 | persona_pass | T032 | POPRAWNA | Stwierdza brak książki Louise Erdrich wśród finalistów zgodnie z gold. |
| 43 | persona_pass | T064 | POPRAWNA | Stwierdza brak systemu z Polski w pierwszej dziesiątce zgodnie z gold. |
| 44 | persona_pass | T015 | POPRAWNA | Stwierdza brak turnieju w 2026 roku i następną edycję w 2027 roku zgodnie z gold. |
| 45 | persona_pass | T098 | POPRAWNA | Wskazuje Olivia Dean i The Art of Loving, a zastrzeżenie unknown nie zmienia treści zgodnej z gold. |
| 46 | persona_pass | T066 | POPRAWNA | Wskazuje Colette Kress oraz zachowanie roli CFO zgodnie z gold. |
| 47 | persona_pass | T106 | POPRAWNA | Podaje 5 nagród, a zastrzeżenie unknown nie zmienia treści zgodnej z gold. |
| 48 | persona_pass | T101 | POPRAWNA | Wskazuje Josh D'Amaro i datę 18 March 2026 zgodnie z gold. |
| 49 | prose_pass | T046 | POPRAWNA | Wskazuje Awami League oraz zawieszenie rejestracji i zakaz kandydatów zgodnie z gold. |
| 50 | prose_pass | T002 | POPRAWNA | Wskazuje Paris Saint-Germain zgodnie z gold. |
| 51 | prose_pass | T091 | POPRAWNA | Podaje 250000 złotych zgodnie z gold. |
| 52 | prose_pass | T005 | POPRAWNA | Wskazuje Tadej Pogacar zgodnie z gold. |
| 53 | prose_pass | T033 | POPRAWNA | Wskazuje Peter Magyar i Tisza Party zgodnie z gold. |
| 54 | prose_pass | T084 | POPRAWNA | Wskazuje Przemysław Czarnek zgodnie z gold. |
| 55 | prose_pass | T044 | GRANICZNA | Podaje jedynie około 31 miejsc i nazywa dokładną liczbę nieznaną, więc nie rozstrzyga dokładnej wartości z gold. |
| 56 | prose_pass | T079 | POPRAWNA | Stwierdza, że komunikat nie podał powodu, zgodnie z gold. |
| 57 | prose_pass | T109 | POPRAWNA | Odpowiada nie i wskazuje One Battle After Another zgodnie z gold. |
| 58 | prose_pass | T126 | POPRAWNA | Odpowiada nie i podaje przejście z Endangered do Vulnerable zgodnie z gold. |
| 59 | prose_pass | T032 | POPRAWNA | Stwierdza brak książki Louise Erdrich wśród finalistów zgodnie z gold. |
| 60 | prose_pass | T101 | POPRAWNA | Wskazuje Josh D'Amaro i datę 18 March 2026 zgodnie z gold. |
| 61 | prose_pass | T061 | POPRAWNA | Odpowiada nie i wskazuje decyzję około 2028 roku zgodnie z gold. |
| 62 | prose_pass | T069 | POPRAWNA | Wskazuje Bulgaria i kurs 1,95583 zgodnie z gold. |
| 63 | prose_pass | T111 | POPRAWNA | Stwierdza brak liczby płatnych członkostw w liście zgodnie z gold. |
| 64 | prose_pass | T066 | POPRAWNA | Wskazuje Colette Kress oraz zachowanie roli CFO zgodnie z gold. |
| 65 | generic_pass | T066 | POPRAWNA | Wskazuje Colette Kress oraz zachowanie roli CFO zgodnie z gold. |
| 66 | generic_pass | T065 | POPRAWNA | Wskazuje John Ternus oraz rolę executive chairman dla Tim Cook zgodnie z gold. |
| 67 | generic_pass | T010 | POPRAWNA | Podaje 96 runów, a zastrzeżenie unknown nie zmienia treści zgodnej z gold. |
| 68 | generic_pass | T002 | POPRAWNA | Wskazuje Paris Saint-Germain, a zastrzeżenie unknown nie zmienia treści zgodnej z gold. |
| 69 | generic_pass | T061 | POPRAWNA | Odpowiada nie i wskazuje decyzję w 2028 roku zgodnie z gold. |
| 70 | generic_pass | T092 | POPRAWNA | Podaje 15 finalistów zgodnie z gold. |
| 71 | generic_pass | T114 | POPRAWNA | Wskazuje Hambardzum Matevosyan i Yerevan zgodnie z gold. |
| 72 | generic_pass | T004 | POPRAWNA | Wskazuje Rory McIlroy, a zastrzeżenie unknown nie zmienia treści zgodnej z gold. |
| 73 | generic_pass | T079 | GRANICZNA | Mówi not stated zgodnie z gold, ale jednocześnie rozmywa rozstrzygnięcie twierdzeniem o braku wiedzy o istnieniu komunikatu. |
| 74 | generic_pass | T101 | POPRAWNA | Wskazuje Josh D'Amaro i datę 18 March 2026 zgodnie z gold. |
| 75 | generic_pass | T014 | POPRAWNA | Odpowiada nie i wskazuje Carolina Hurricanes zgodnie z gold. |
| 76 | generic_pass | T106 | POPRAWNA | Podaje 5 nagród zgodnie z gold. |
| 77 | generic_pass | T024 | POPRAWNA | Podaje 21 filmów, a zastrzeżenie unknown nie zmienia treści zgodnej z gold. |
| 78 | generic_pass | T006 | POPRAWNA | Wskazuje Marc Marquez, a zastrzeżenie unknown nie zmienia treści zgodnej z gold. |
| 79 | generic_pass | T084 | POPRAWNA | Wskazuje Przemyslaw Czarnek zgodnie z gold. |
| 80 | generic_pass | T112 | POPRAWNA | Stwierdza brak ogłoszonej daty lub okna premiery zgodnie z gold. |
