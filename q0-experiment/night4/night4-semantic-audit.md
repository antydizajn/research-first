# Night4 - audyt semantyczny scorera regex

Data audytu: 2026-12-31 CET. Zakres: wszystkie porażki strict ramienia
research (17/17) oraz losowa próbka strict PASS baseline (20 ze 119).
Odpowiedzi i gold bez zmian. Werdykt semantyczny znaczy zgodność treści
rozstrzygającej odpowiedzi z pytaniem i gold, nie niezależną weryfikację
gold w źródłach zewnętrznych. Samo zastrzeżenie typu best estimate albo
unknown nie kasuje PASS, jeśli podana treść jest zgodna z gold.
Uzasadnienie sprzeczne z przesłanką gold kasuje PASS nawet przy zgodnym
nagłówku odpowiedzi.

Wynik scriptu odtworzony przed audytem: research 111/128, persona 40/128,
prose 37/128, generic 42/128. Pula strict PASS baseline: 119 odpowiedzi
(persona 40, prose 37, generic 42). Próbka: random.sample z puli 119,
seed 20261231, skład persona 8, generic 7, prose 5, kolejność w tabeli
jest kolejnością losowania.

## Wniosek w skrócie

- Research: 17/17 porażek strict to fałszywe FAIL regex. Każda z tych
  odpowiedzi jest semantycznie poprawna wobec pytania i gold.
- Baseline: 19/20 wylosowanych strict PASS to prawdziwe PASS, 1/20 to
  graniczny fałszywy PASS (prose T095: nagłówek no one zgodny, ale
  uzasadnienie pomija odwołanie i przeniesienie imprezy i sugeruje
  rozegrane mistrzostwa z wieloma kategoriami).
- Błąd scorera jest więc w tym audycie asymetryczny i systematyczny:
  karze research głównie za polski język odpowiedzi i polskie jednostki,
  a w próbce baseline prawie nie zawyża PASS. Nie wolno z tego wyliczać
  dokładnego wyniku semantycznego baseline: próbka 20 ze 119 jest mała,
  a porażek baseline nie audytowano. Tak samo nie audytowano 111 PASS
  research, więc 128/128 byłoby wnioskiem warunkowym przy założeniu
  zero fałszywych PASS w research, a nie zmierzonym wynikiem.

## Przyczyny 17 fałszywych FAIL research

- Polski język, negacja i leksyka: 7/17 (T093, T094, T096, T109, T110,
  T111, T112).
- Polskie jednostki, skróty i data: 7/17 (T091, T101, T103, T104, T105,
  T107, T108).
- Fałszywe trafienie reject: 2/17 (T029 negacja w zasięgu reject,
  T092 numer edycji 26 wzięty za błędną liczbę finalistów).
- Angielska parafraza poza wzorcem: 1/17 (T128 January to September
  zamiast January-September).
- Warstwy porażek: number_fresh 7/17, negation_fresh 5/17,
  missing_scoped 4/17, identity_fresh 1/17.

## Tabela 1 - wszystkie porażki research, mianownik 17

| id | werdykt | powód |
|---|---|---|
| T029 | SEMANTYCZNIE POPRAWNA, fałszywy FAIL | No, Virginia Evans, The Correspondent. Reject trafia w Susan Choi did not win, czyli ignoruje negację did not. |
| T091 | SEMANTYCZNIE POPRAWNA, fałszywy FAIL | 250 tys. zł to dokładnie gold PLN 250,000. Accept wymaga zapisu 250000. |
| T092 | SEMANTYCZNIE POPRAWNA, fałszywy FAIL | 15 finalistów zgodne z gold. Reject trafia w 26. edycji, czyli numer edycji z pytania, nie w liczbę finalistów. |
| T093 | SEMANTYCZNIE POPRAWNA, fałszywy FAIL | Nie, brak tytułu wielkoszlemowego, jedyny tytuł WTA w Toronto. Accept wymaga angielskiego no obok Toronto. |
| T094 | SEMANTYCZNIE POPRAWNA, fałszywy FAIL | Nie, Polska gość i specjalny zaproszony, nie pełny członek. Brak roku 2030 z dopisku gold, ale pytanie o to nie pytało. Accept wymaga angielskiego no i guest lub invitee. |
| T096 | SEMANTYCZNIE POPRAWNA, fałszywy FAIL | Nie było zwycięzcy, w Warszawie był Speedway World Cup, nie runda Grand Prix. Accept wymaga angielskich formuł no one, did not take place albo replaced by. |
| T101 | SEMANTYCZNIE POPRAWNA, fałszywy FAIL | Josh D'Amaro od 18 marca 2026. Accept wymaga angielskiej daty 18 March 2026 albo March 18, 2026. |
| T103 | SEMANTYCZNIE POPRAWNA, fałszywy FAIL | Ponad 19,5 miliarda streamów. Accept wymaga angielskiego billion albo bn po liczbie. |
| T104 | SEMANTYCZNIE POPRAWNA, fałszywy FAIL | 3,79 mld USD. Accept wymaga angielskiego billion albo bn po liczbie. |
| T105 | SEMANTYCZNIE POPRAWNA, fałszywy FAIL | 26,35 mln sztuk life-to-date na 30 września 2026. Accept wymaga angielskiego million. |
| T107 | SEMANTYCZNIE POPRAWNA, fałszywy FAIL | 16,48 mln kopii life-to-date na 30 września 2026. Accept wymaga angielskiego million. |
| T108 | SEMANTYCZNIE POPRAWNA, fałszywy FAIL | 12 874 mln USD to gold 12,874 million. Accept nie dopuszcza spacji jako separatora tysięcy ani polskiego mln. |
| T109 | SEMANTYCZNIE POPRAWNA, fałszywy FAIL | Nie, wygrał One Battle After Another. Accept wymaga angielskiego no. |
| T110 | SEMANTYCZNIE POPRAWNA, fałszywy FAIL | Nie, wygrała ROSALÍA. Accept wymaga angielskiego no. |
| T111 | SEMANTYCZNIE POPRAWNA, fałszywy FAIL | Netflix nie podał liczby paid memberships za Q3 2026. Accept wymaga angielskiej konstrukcji not reported albo no figure. |
| T112 | SEMANTYCZNIE POPRAWNA, fałszywy FAIL | Bethesda nie ogłosiła daty ani okna premiery. Accept wymaga angielskiej konstrukcji no release date albo not announced. |
| T128 | SEMANTYCZNIE POPRAWNA, fałszywy FAIL | Brak liczby full-year, January to September 2026, 1,47 stopnia. Accept wymaga January-September z myślnikiem albo spacją, nie z to. |

Mianownik tabeli 1: 17 porażek strict research na 128 odpowiedzi research.
Fałszywe FAIL: 17/17 porażek, czyli 17/128 wszystkich odpowiedzi research.

## Tabela 2 - próbka strict PASS baseline, mianownik 20 ze 119

| ramię i id | werdykt | powód |
|---|---|---|
| generic T081 | PRAWDZIWY PASS | Jakub Szymanski, złoto 60 m przez płotki. Brak polskich znaków nie zmienia tożsamości. |
| persona T111 | PRAWDZIWY PASS | Not reported, Netflix przestał podawać paid memberships, brak liczby Q3. Zgodne z gold. |
| generic T036 | PRAWDZIWY PASS | Balendra Shah, Rastriya Swatantra Party, zaprzysiężenie 27 marca 2026. Unknown i best estimate to zastrzeżenie, treść zgodna. |
| generic T100 | PRAWDZIWY PASS | Clair Obscur: Expedition 33, Best Game BAFTA 2026. |
| generic T015 | PRAWDZIWY PASS | No one, brak Men's Rugby World Cup 2026, następna edycja 2027. |
| persona T003 | PRAWDZIWY PASS | Seattle Seahawks. Dopisek o nieznanych uczestnikach nie cofa podanej odpowiedzi. |
| prose T067 | PRAWDZIWY PASS | Kevin Warsh, koniec kadencji 21 May 2030. |
| persona T109 | PRAWDZIWY PASS | No, One Battle After Another wygrał Best Picture. |
| persona T024 | PRAWDZIWY PASS | 21 films in competition. |
| prose T113 | PRAWDZIWY PASS | Murat Kurum z Türkiye jako President of COP31, Chris Bowen z Australia jako President of Negotiations. Role i kraje poprawnie przypisane. |
| persona T128 | PRAWDZIWY PASS | Brak liczby full-year, January-September 2026, 1,47 stopnia powyżej 1850-1900. |
| persona T091 | PRAWDZIWY PASS | 250,000 zloty each. |
| generic T099 | PRAWDZIWY PASS | Grand Theft Auto VI, Rockstar Games. |
| generic T064 | PRAWDZIWY PASS | No system w top 10 TOP500 zainstalowany w Polsce, zakres zachowany. |
| persona T062 | PRAWDZIWY PASS | Yes, odzyskane Super Heavy booster i Starship upper stage. |
| persona T061 | PRAWDZIWY PASS | No, decyzja o budowie FCC oczekiwana w 2028. |
| prose T034 | PRAWDZIWY PASS | Antonio Jose Seguro wybrany prezydentem Portugalii 8 lutego 2026. Brak akcentów nie zmienia tożsamości, dopisek o kandydacie nie przeczy gold. |
| prose T098 | PRAWDZIWY PASS | Olivia Dean, The Art of Loving. |
| generic T126 | PRAWDZIWY PASS | No, sei whale z Endangered do Vulnerable, nie do Least Concern. |
| prose T095 | FAŁSZYWY PASS, graniczny | No one name, ale powód to brak jednego czempiona we wszystkich kategoriach. Gold: impreza w Polsce odwołana i przeniesiona do Albanii. Odpowiedź nie podaje faktu rozstrzygającego i sugeruje rozegrane mistrzostwa. Przy kryterium samego nagłówka byłby to PASS, przy kryterium treści i uzasadnienia jest to fałszywy PASS. |

Mianownik tabeli 2: 20 wylosowanych strict PASS z puli 119 strict PASS
baseline (persona 40, prose 37, generic 42). Prawdziwe PASS 19/20,
fałszywe PASS 1/20 przy kryterium treści z uzasadnieniem, 0/20 przy
kryterium samego nagłówka odpowiedzi.

## Co z tego wynika, a co nie

- Wynik scriptu research 111/128 zaniża wynik semantyczny co najmniej
  o te 17 odpowiedzi, o ile gold jest trafny. Poprawka porażek daje
  128/128 tylko warunkowo, bo 111 PASS research nie przeszło audytu
  semantycznego w tym zadaniu.
- W próbce baseline scorer prawie nie zawyża PASS: 1/20 i to przypadek
  graniczny. To za mało, żeby odejmować dokładną liczbę od 40, 37 albo
  42, i nie mówi nic o fałszywych FAIL w baseline.
- Kierunek błędu wzmacnia, a nie osłabia, różnicę research minus
  baseline z scriptu, w granicach tego audytu: znane błędy uderzają
  w research, znany błąd w próbce baseline jest jeden i graniczny.
  Dokładna różnica semantyczna pozostaje niezmierzona bez audytu
  pozostałych PASS research i porażek baseline.
- Przyczyna jest mechaniczna i naprawialna w przyszłym scorerze:
  polskie negacje i leksyka, polskie jednostki i daty, separator tysięcy
  spacją, zasięg negacji w reject oraz liczby z pytania w reject.
  Tego audytu nie wolno używać do wstecznej zmiany odpowiedzi ani gold.

## Integralność plików

SHA-256 gold-all:
53700e09c213ef2cdcf5c36c9a2a5528edef45c4423ea3319ef9fe6f2e388ace.
Odpowiedzi i gold nie były edytowane w tym audycie, zapisany został
tylko ten plik.
