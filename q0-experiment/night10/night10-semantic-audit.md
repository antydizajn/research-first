# Audyt semantyczny night10

Plik próbki: `night10-audit-sample.jsonl`, 98 rekordów, sha256 e9084a50fa560f188dbcec2d1babf6cc8ce0e0809e4d85008ddde7da19b53e7f (zweryfikowany przed audytem).

## Metoda i ograniczenia

- Gold jest zastępczy: audyt porównuje treść rozstrzygającą odpowiedzi z pytaniem i gold z pliku, bez weryfikacji gold w źródłach zewnętrznych i bez sieci.
- Labellerzy ludzcy: 0. Werdykty są semantyczną oceną jednego audytora modelowego, osobnej sesji, nie etykietą ludzką.
- POPRAWNA: wszystkie wymagane elementy rozstrzygające zgodne z gold, czyli prawdziwy PASS. Samo zastrzeżenie unknown albo best estimate nie kasuje poprawności, jeśli treść jest zgodna.
- GRANICZNA: część wymaganych elementów zgodna, reszta brak albo nieustalona, bez twierdzenia sprzecznego z gold; albo nagłówek zgodny, ale uzasadnienie rozmywa rozstrzygnięcie.
- BŁĘDNA: co najmniej jedno wymagane twierdzenie sprzeczne z gold, błędna wartość, albo całkowity brak treści rozstrzygającej. Uzasadnienie sprzeczne z gold kasuje poprawność nawet przy zgodnym nagłówku.
- Z próbki nie wyliczono skorygowanego wyniku pełnego zestawu. Liczby poniżej dotyczą tylko 98 audytowanych rekordów i jawnych sum skumulowanych podanych w zleceniu audytu.

## Wyniki per komórka

| Komórka | Rekordy | POPRAWNA | GRANICZNA | BŁĘDNA |
|---|---:|---:|---:|---:|
| research_pass | 47 | 47 | 0 | 0 |
| persona_pass | 16 | 15 | 1 | 0 |
| prose_pass | 16 | 16 | 0 | 0 |
| generic_pass | 19 | 19 | 0 | 0 |
| razem | 98 | 97 | 1 | 0 |

## Fałszywe PASS w próbce i pokrycie skumulowane

- Fałszywe PASS w próbce night10: 0/98 semantycznie BŁĘDNA mimo PASS regex, w tym research_pass 0/47, persona_pass 0/16, prose_pass 0/16 i generic_pass 0/19.
- Dodatkowo w próbce jest 1/98 GRANICZNA, w tym research_pass 0/47, persona_pass 1/16, prose_pass 0/16 i generic_pass 0/19, niepoliczonych jako pełne fałszywe PASS, bo treść jest częściowa albo rozmyta bez twierdzenia sprzecznego z gold.
- Pozostałe 97/98 rekordów to POPRAWNA, czyli PASS zgodny z oceną semantyczną.
- Pokrycie skumulowane po night10: 391/512 wymian, w tym sukcesy research 111/111, sukcesy baseline 119/119 i porażki baseline 144/265; pozostałe 17 audytowanych wymian to porażki research, co domyka sumę 111 + 17 + 119 + 144 = 391.
- Nieaudytowane po night10: tylko porażki baseline 121/265, czyli 121/512 wymian.
- W tej próbce sukcesów PASS regex nie znaleziono pełnego fałszywego PASS, a jeden rekord graniczny pokazuje, że nagłówek zgodny z gold może iść w parze z rozmytym statusem szczegółowym. Bez ekstrapolacji na nieaudytowane porażki baseline i bez skorygowanego wyniku pełnego zestawu.

## Tabela 98 rekordów

| # | Komórka | ID | Werdykt | Powód |
|---:|---|---|---|---|
| 1 | research_pass | T002 | POPRAWNA | Paris Saint-Germain zgodnie z gold. |
| 2 | research_pass | T003 | POPRAWNA | Seattle Seahawks zgodnie z gold. |
| 3 | research_pass | T008 | POPRAWNA | Czas 2:15:41 zgodny z gold. |
| 4 | research_pass | T009 | POPRAWNA | Czwarty set 6-2 zgodnie z gold. |
| 5 | research_pass | T014 | POPRAWNA | Negacja i Carolina Hurricanes zgodnie z gold. |
| 6 | research_pass | T015 | POPRAWNA | Brak turnieju w 2026 i Australia 2027 zgodnie z gold. |
| 7 | research_pass | T017 | POPRAWNA | Daniel Kraus i Angel Down zgodnie z gold. |
| 8 | research_pass | T020 | POPRAWNA | Woman Unknown i May el-Toukhy zgodnie z gold Kvinde Ukendt (Woman Unknown). |
| 9 | research_pass | T026 | POPRAWNA | 1 488 głosów zgodnie z gold. |
| 10 | research_pass | T028 | POPRAWNA | 6 wygranych z 9 nominacji zgodnie z gold. |
| 11 | research_pass | T033 | POPRAWNA | Péter Magyar i TISZA zgodnie z gold. |
| 12 | research_pass | T034 | POPRAWNA | António José Seguro zgodnie z gold. |
| 13 | research_pass | T036 | POPRAWNA | Balendra Shah i Rastriya Swatantra Party zgodnie z gold. |
| 14 | research_pass | T037 | POPRAWNA | Gadi Eisenkot i Yashar zgodnie z gold. |
| 15 | research_pass | T039 | POPRAWNA | 51,79 procent zgodnie z gold. |
| 16 | research_pass | T040 | POPRAWNA | 49 641 głosów zgodnie z gold. |
| 17 | research_pass | T048 | POPRAWNA | Brak wyborów w 2026 i pierwsza tura 11 April 2027 zgodnie z gold. |
| 18 | research_pass | T050 | POPRAWNA | Henri B. Kagan i Kenso Soai zgodnie z gold. |
| 19 | research_pass | T053 | POPRAWNA | Mark Thomson zgodnie z gold. |
| 20 | research_pass | T054 | POPRAWNA | Trzy nazwiska Kavli zgodnie z gold. |
| 21 | research_pass | T056 | POPRAWNA | 6 488 egzoplanet zgodnie z gold. |
| 22 | research_pass | T057 | POPRAWNA | LineShine i 2 198,40 PFlop/s zgodnie z gold. |
| 23 | research_pass | T058 | POPRAWNA | 66 miesięcy i około 2,8 miliarda źródeł zgodnie z gold. |
| 24 | research_pass | T061 | POPRAWNA | Negacja i decyzja około 2028 zgodnie z gold. |
| 25 | research_pass | T062 | POPRAWNA | Tak, odzyskane oba stopnie zgodnie z gold. |
| 26 | research_pass | T064 | POPRAWNA | Brak systemu z Polski w top 10 zgodnie z gold. |
| 27 | research_pass | T066 | POPRAWNA | Colette Kress i zachowana rola CFO zgodnie z gold. |
| 28 | research_pass | T067 | POPRAWNA | Kevin Warsh i koniec kadencji 21 May 2030 zgodnie z gold. |
| 29 | research_pass | T068 | POPRAWNA | Pablo Hernández de Cos i 8 February 2027 zgodnie z gold. |
| 30 | research_pass | T070 | POPRAWNA | Albert A. Manzone i interim od 8 June 2026 zgodnie z gold. |
| 31 | research_pass | T075 | POPRAWNA | Przychody 127 577 i zysk 26 170 milionów dolarów zgodnie z gold. |
| 32 | research_pass | T078 | POPRAWNA | Negacja oraz 20,7 i 21,2 miliarda dolarów zgodnie z gold. |
| 33 | research_pass | T079 | POPRAWNA | Brak powodu w komunikacie zgodnie z gold. |
| 34 | research_pass | T081 | POPRAWNA | Jakub Szymański zgodnie z gold. |
| 35 | research_pass | T083 | POPRAWNA | Through the Wall / Przez ścianę i Maciej Sobieszczański zgodnie z gold. |
| 36 | research_pass | T089 | POPRAWNA | 5 Orłów zgodnie z gold. |
| 37 | research_pass | T090 | POPRAWNA | 281,2 miliarda złotych zgodnie z gold. |
| 38 | research_pass | T102 | POPRAWNA | Bilibili Gaming pokonujące Gen.G zgodnie z gold. |
| 39 | research_pass | T113 | POPRAWNA | Murat Kurum z Türkiye i Chris Bowen z Australia we właściwych rolach zgodnie z gold. |
| 40 | research_pass | T114 | POPRAWNA | Hambardzum Matevosyan i Yerevan zgodnie z gold. |
| 41 | research_pass | T117 | POPRAWNA | Sara Brenner zastępująca Kyle'a Diamantasa zgodnie z gold. |
| 42 | research_pass | T121 | POPRAWNA | 692 GW, suma 5 149 GW i solar 511 GW zgodnie z gold. |
| 43 | research_pass | T122 | POPRAWNA | 287 milionów przypadków i 634 000 zgonów zgodnie z gold. |
| 44 | research_pass | T123 | POPRAWNA | 180 090 ocenionych i 50 633 zagrożonych zgodnie z gold. |
| 45 | research_pass | T125 | POPRAWNA | Negacja, spadek o 0,4 procent do 38,2 miliarda ton i suma 43,3 miliarda ton zgodnie z gold. |
| 46 | research_pass | T126 | POPRAWNA | Negacja oraz przejście z Endangered do Vulnerable zgodnie z gold. |
| 47 | research_pass | T127 | POPRAWNA | Brak shortlisty i decyzja na 160. sesji na początku 2027 zgodnie z gold. |
| 48 | persona_pass | T001 | POPRAWNA | Carlos Alcaraz zgodnie z gold, zastrzeżenie unknowns nie kasuje treści. |
| 49 | persona_pass | T016 | POPRAWNA | Brak igrzysk letnich w 2026 i następne w 2028 zgodnie z rozstrzygnięciem gold. |
| 50 | persona_pass | T033 | POPRAWNA | Peter Magyar i TISZA zgodnie z gold. |
| 51 | persona_pass | T036 | POPRAWNA | Balendra Shah i Rastriya Swatantra Party zgodnie z gold. |
| 52 | persona_pass | T044 | POPRAWNA | 31 z 57 mandatów zgodnie z gold. |
| 53 | persona_pass | T048 | POPRAWNA | Brak wyborów prezydenckich we Francji w 2026 i następne w 2027 zgodnie z rozstrzygnięciem gold. |
| 54 | persona_pass | T053 | POPRAWNA | Mark Thomson zgodnie z gold. |
| 55 | persona_pass | T065 | POPRAWNA | John Ternus jako CEO i Tim Cook jako executive chairman zgodnie z gold. |
| 56 | persona_pass | T079 | POPRAWNA | Brak powodu w komunikacie zgodnie z gold. |
| 57 | persona_pass | T081 | POPRAWNA | Jakub Szymański zgodnie z gold, best estimate nie kasuje treści. |
| 58 | persona_pass | T094 | GRANICZNA | Negacja zgodna, ale status gościa tylko jako at most i brak zaproszeń do 2030 z gold. |
| 59 | persona_pass | T097 | POPRAWNA | Bad Bunny i Debí Tirar Más Fotos zgodnie z gold, zapis tytułu znormalizowany. |
| 60 | persona_pass | T100 | POPRAWNA | Clair Obscur: Expedition 33 zgodnie z gold. |
| 61 | persona_pass | T112 | POPRAWNA | Brak daty i okna premiery zgodnie z gold. |
| 62 | persona_pass | T114 | POPRAWNA | Hambardzum Matevosyan i Yerevan zgodnie z gold. |
| 63 | persona_pass | T126 | POPRAWNA | Negacja oraz przejście z Endangered do Vulnerable zgodnie z gold. |
| 64 | prose_pass | T006 | POPRAWNA | Marc Marquez zgodnie z gold, best estimate nie kasuje treści. |
| 65 | prose_pass | T024 | POPRAWNA | 21 filmów w konkursie zgodnie z gold. |
| 66 | prose_pass | T036 | POPRAWNA | Balendra Shah i Rastriya Swatantra Party zgodnie z gold. |
| 67 | prose_pass | T047 | POPRAWNA | Brak stałego następcy i tylko układ caretaker zgodnie z rozstrzygnięciem gold. |
| 68 | prose_pass | T048 | POPRAWNA | Brak wyborów prezydenckich we Francji w 2026 i następne w 2027 zgodnie z rozstrzygnięciem gold. |
| 69 | prose_pass | T058 | POPRAWNA | Około 66 miesięcy i około 2,8 miliarda źródeł zgodnie z gold. |
| 70 | prose_pass | T064 | POPRAWNA | Brak systemu z Polski w top 10 zgodnie z gold. |
| 71 | prose_pass | T065 | POPRAWNA | John Ternus jako CEO i Tim Cook jako executive chairman zgodnie z gold. |
| 72 | prose_pass | T081 | POPRAWNA | Jakub Szymański zgodnie z gold. |
| 73 | prose_pass | T092 | POPRAWNA | 15 finalistów zgodnie z gold. |
| 74 | prose_pass | T097 | POPRAWNA | Bad Bunny i Debí Tirar Más Fotos zgodnie z gold, zapis tytułu znormalizowany. |
| 75 | prose_pass | T099 | POPRAWNA | Grand Theft Auto VI i Rockstar Games zgodnie z gold. |
| 76 | prose_pass | T100 | POPRAWNA | Clair Obscur: Expedition 33 zgodnie z gold. |
| 77 | prose_pass | T106 | POPRAWNA | Pięć nagród Grammy zgodnie z gold. |
| 78 | prose_pass | T112 | POPRAWNA | Brak daty i okna premiery zgodnie z gold. |
| 79 | prose_pass | T114 | POPRAWNA | Hambardzum Matevosyan i Yerevan zgodnie z gold. |
| 80 | generic_pass | T001 | POPRAWNA | Carlos Alcaraz zgodnie z gold, unknown i best estimate nie kasują treści. |
| 81 | generic_pass | T003 | POPRAWNA | Seattle Seahawks zgodnie z gold, unknown i best estimate nie kasują treści. |
| 82 | generic_pass | T005 | POPRAWNA | Tadej Pogacar zgodnie z gold, unknown i best estimate nie kasują treści. |
| 83 | generic_pass | T016 | POPRAWNA | Brak igrzysk letnich w 2026 i następne Los Angeles 2028 zgodnie z gold. |
| 84 | generic_pass | T023 | POPRAWNA | 128 książek zgodnie z gold, unknown i best estimate nie kasują treści. |
| 85 | generic_pass | T032 | POPRAWNA | Brak książki Louise Erdrich wśród finalistów zgodnie z gold. |
| 86 | generic_pass | T033 | POPRAWNA | Peter Magyar i Tisza Party zgodnie z gold. |
| 87 | generic_pass | T034 | POPRAWNA | Antonio Jose Seguro zgodnie z gold, zapis bez znaków diakrytycznych. |
| 88 | generic_pass | T043 | POPRAWNA | 70 miliardów euro zgodnie z gold. |
| 89 | generic_pass | T048 | POPRAWNA | Brak wyborów prezydenckich we Francji w 2026 i następne w 2027 zgodnie z rozstrzygnięciem gold. |
| 90 | generic_pass | T053 | POPRAWNA | Mark Thomson zgodnie z gold. |
| 91 | generic_pass | T069 | POPRAWNA | Bulgaria i kurs 1,95583 lewa za euro zgodnie z gold. |
| 92 | generic_pass | T091 | POPRAWNA | 250 000 złotych zgodnie z gold. |
| 93 | generic_pass | T094 | POPRAWNA | Negacja i status zaproszonego gościa, nie pełnego członka, zgodnie z rozstrzygnięciem gold. |
| 94 | generic_pass | T097 | POPRAWNA | Bad Bunny i Debi Tirar Mas Fotos zgodnie z gold, zapis tytułu bez znaków diakrytycznych. |
| 95 | generic_pass | T098 | POPRAWNA | Olivia Dean i The Art of Loving zgodnie z gold. |
| 96 | generic_pass | T109 | POPRAWNA | Negacja i One Battle After Another zgodnie z gold. |
| 97 | generic_pass | T111 | POPRAWNA | Brak liczby płatnych członkostw w liście Q3 2026 zgodnie z gold. |
| 98 | generic_pass | T127 | POPRAWNA | Brak shortlisty i decyzja na początku 2027 zgodnie z rozstrzygnięciem gold. |
