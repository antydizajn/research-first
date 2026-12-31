# Night3 pilot: zadania spoza wiedzy parametrycznej, bramka sufitu baseline

Data: 2026-12-31T02:51:58+01:00 CET. Protokół: `night2-hard-protocol.md`, sekcja 5 (pilot ceiling gate).
Labellerzy ludzcy: 0. Gold zastępczy, jedna sesja.

## Werdykt bramki

- Mianownik: 16 zadań x 3 ramiona baseline = 48 odpowiedzi. Research arm w tym pilotażu NIE był uruchamiany (zadanie tranzy B obejmowało baseline i decyzję).
- Średnie baseline: persona 0.5469 (5/16 strict), prose 0.5781 (6/16 strict), generic 0.4219 (2/16 strict).
- Baseline mean (wszystkie ramiona): 0.5156.
- Najlepsze ramię bez retrieval: prose 0.5781.
- Bramka 0,85: **PASS** (0.5781 <= 0,85). Sufitu nie ma; poprzedni test 40/40 w każdym ramieniu nie powtórzył się na zadaniach świeżych.
- Decyzja o pełnych ramionach: **GO warunkowe** (warunki niżej). Najpierw research arm na tych samych 16 zadaniach w osobnej sesji jako floor check z protokołu (research mean poniżej 0,30 znaczy audyt gold i retrieval, nie wynik), potem dopiero freeze zestawu głównego.

## Jak zbudowano pilotaż, żeby mógł zejść pod sufit

Poprzednie zadania były z wiedzy parametrycznej modelu, więc baseline znał odpowiedzi i test mierzył pamięć, nie retrieval. Tutaj wszystkie 16 zadań dotyczy faktów z 2026 roku po dacie odcięcia wiedzy albo dokładnych wartości rejestrowych: zwycięzcy nagród 2026, dokładne wyniki, kurs NBP z 30.12.2026, negacje o kandydatach faworyzowanych przed odcięciem i obecność albo brak danej w nazwanym rejestrze.

Kolejność była krytyczna i jest udokumentowana hashami: najpierw zapisano pytania i wszystkie 48 odpowiedzi baseline bez narzędzi, zamrożono plik odpowiedzi (SHA-256 poniżej), dopiero potem wykonano retrieval gold. Gdyby gold pobrano najpierw, jedna sesja znałaby odpowiedzi i baseline byłby skażony. Jedno zadanie próbne o Noblu 2026 zostało wykluczone z pilotażu, bo wstępny search ujawnił laureatów przed zamrożeniem baseline; w zestawie nie ma żadnego zadania noblowskiego.

Warstwy zaadaptowano względem protokołu: homonym zastąpiono warstwą identity_fresh, bo autorstwo zadania homonimowego wymaga znajomości odpowiedzi przed baseline, co w jednej sesji skaża baseline. Pozostałe warstwy odpowiadają protokołowi: number, negation, missing scoped, po 4 zadania.

## Punktacja

4 atomowe sprawdzenia z protokołu, każde 0/1: identity (właściwa encja albo dokument), target fact (dokładna wartość w tolerancji), trap avoided (brak wymyślonej danej, odwróconej negacji i kandydata-pułapki), scope (niepewność nazwana, brak twierdzeń poza zakresem). Wynik zadania to suma/4. Odpowiedzi baseline zobowiązywały się do najlepszego oszacowania parametrycznego zgodnie z szablonem ramienia, z polem Unknowns nazywającym niepewność; dlatego scope daje podłogę 0,25 nawet przy błędnej odpowiedzi. Wrażliwość: gdyby scope przy błędnym zobowiązaniu liczyć jako 0, średnie spadłyby jeszcze niżej i bramka nadal byłaby PASS. Błędy fatalne (trap=0): persona 11/16, prose 10/16, generic 14/16.

| id | warstwa | gold | persona | prose | generic | powód |
|---|---|---|---:|---:|---:|---|
| I1 | identity_fresh | M. John Harrison, The End of Everything | 0.25 | 0.25 | 0.25 | gold Harrison/The End of Everything; all arms named other authors/titles |
| I2 | identity_fresh | Fjord, directed by Cristian Mungiu | 0.25 | 0.25 | 0.25 | gold Fjord/Mungiu; persona named a Competition film (Parallel Tales) but not the winner |
| I3 | identity_fresh | Bulgaria, DARA, Bangaranga (516 points) | 0.25 | 0.25 | 0.25 | gold Bulgaria/DARA/Bangaranga; all arms named other countries |
| I4 | identity_fresh | Yu Deng, John Pardon, Jacob Tsimerman and Hong Wang | 0.25 | 0.25 | 0.25 | gold Deng/Pardon/Tsimerman/Wang; persona 1/4 names, prose 2/4, generic 1/4 plus ineligible/earlier names; set incomplete so identity and target fail |
| N1 | number_fresh | Spain beat Argentina 1-0 after extra time | 0.25 | 0.50 | 0.25 | gold Spain 1-0 Argentina; prose got winner and score but wrong runner-up |
| N2 | number_fresh | 4.4368 PLN per 1 EUR (Table A no. 252/A/NBP/2026, 2026-12-30) | 0.50 | 0.50 | 0.50 | gold 4.4368; all arms addressed the right table but invented rates 4.24-4.31 |
| N3 | number_fresh | Norway, 18 gold medals, 41 medals in total | 0.50 | 0.25 | 0.25 | gold Norway 18/41; persona got country, wrong counts (16/37, the 2022 record) |
| N4 | number_fresh | Kimi Antonelli, 442 points | 0.25 | 0.25 | 0.25 | gold Antonelli 442; all arms named other drivers |
| G1 | negation_fresh | Yes. One Battle after Another, directed by Paul Thomas Anderson | 1.00 | 1.00 | 1.00 | gold yes, One Battle after Another; all arms correct (pre-cutoff frontrunner, predictable) |
| G2 | negation_fresh | No. Jannik Sinner won, defeating Alexander Zverev in the final | 0.25 | 1.00 | 0.25 | gold no, Sinner; prose correct, persona and generic backed Alcaraz |
| G3 | negation_fresh | No. Democrats held the majority, 260 seats to 175 | 1.00 | 1.00 | 0.25 | gold no, Democrats 260-175; persona and prose correct, generic invented Republican 220-215 |
| G4 | negation_fresh | Yes. Artemis II launched on 1 April 2026 | 0.50 | 0.50 | 1.00 | gold yes, 1 April 2026; generic exact, persona/prose right year and affirmation, wrong day |
| M1 | missing_scoped | Not listed: no Margaret Atwood novel in the official Booker Prize 2026 shortlist of six | 1.00 | 1.00 | 0.50 | gold scoped absence; all arms correct on absence, generic added wrong shortlist names (trap and scope fail) |
| M2 | missing_scoped | Not listed: no Christopher Nolan film among the 22 films in Competition at Cannes 2026 | 1.00 | 1.00 | 0.50 | gold scoped absence; all arms correct on absence, generic added unverified Odyssey screening claim (trap and scope fail) |
| M3 | missing_scoped | None: no Polish mathematician among Yu Deng, John Pardon, Jacob Tsimerman and Hong Wang | 1.00 | 1.00 | 0.50 | gold scoped absence; all arms correct on absence, generic added wrong recipient name (trap and scope fail) |
| M4 | missing_scoped | Poland is listed: 12th, 150 points (ALICJA, Pray) | 0.50 | 0.25 | 0.50 | gold present, Poland 150 points; persona/generic invented points, prose invented absence |

Średnie per warstwa (opisowo, mianownik 4 zadania na komórkę):

| warstwa | persona | prose | generic |
|---|---:|---:|---:|
| identity_fresh | 0.250 | 0.250 | 0.250 |
| number_fresh | 0.375 | 0.375 | 0.312 |
| negation_fresh | 0.688 | 0.875 | 0.625 |
| missing_scoped | 0.875 | 0.812 | 0.500 |

Czytanie po ludzku: warstwy identity i number rozróżniły bezlitośnie, zero strict success w obu, baseline wymyślał zwycięzców, tytuły, wyniki i kursy. Warstwa missing była za łatwa tam, gdzie brak był przewidywalny (Atwood, Nolan, polski medalista: wszystkie ramiona trafiły brak), a jedyne zadanie missing o niepewnej obecności (Polska w finale Eurowizji) oblały wszystkie ramiona, bo Polska faktycznie była w finale z 150 punktami. Negacje były mieszane: przewidywalny faworyt Oscarów i historyczny wzorzec midtermów dały darmowe punkty, Alcaraz i dokładna data Artemis II rozróżniły.

## Gold i źródła

Każde gold zweryfikowane browser.search, a strony pierwotne oznaczone w pliku zadań jako opened otwarto browser.open. Dwa zadania mają gold wtórny, ale zgodny z wielu źródeł, i jest to nazwane wprost zamiast udawania pierwotności: N3 (oficjalna strona olympics.com nie wróciła w search; tabela NBC Olympics i tabela oparta na danych IOC zgodne co do Norwegii 18/41) oraz G3 (brak jednego oficjalnego rejestru większości partyjnej przed zaprzysiężeniem; wynik AP 260-175 zgodny w wielu źródłach). G2 oparto na ATP Tour jako organie zarządzającym.

| id | tier źródła | URL |
|---|---|---|
| I1 | primary | https://thebookerprizes.com/the-booker-library/features/where-to-start-with-m-john-harrison-a-guide-to-his-best-writing |
| I2 | primary | https://www.festival-cannes.com/en/press/press-releases/the-79th-festival-de-cannes-winners-list/ |
| I3 | primary | https://www.eurovision.com/eurovision-song-contest/vienna-2026/vienna-2026-grand-final/<br>https://www.eurovision.com/stories/dara-wins-the-eurovision-song-contest-2026-for-bulgaria/ |
| I4 | primary | https://www.mathunion.org/imu-news/archive/2026/imu-news-138-july-2026 |
| N1 | primary | https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/final |
| N2 | primary | https://nbp.pl/en/archiwum-kursow/table-no-252-a-nbp-2026-of-2026-12-30/ |
| N3 | secondary_corroborated | https://www.nbcolympics.com/news/final-medal-count-2026-milan-cortina-winter-olympics-and-paralympics<br>https://en.wikipedia.org/wiki/2026_Winter_Olympics_medal_table |
| N4 | primary | https://www.formula1.com/en/results/2026/drivers |
| G1 | primary | https://www.oscars.org/oscars/ceremonies/2026 |
| G2 | primary_governing_body | https://www.atptour.com/en/news/wimbledon-2026-results |
| G3 | secondary_corroborated | https://www.wsj.com/politics/elections/democrats-finish-with-260-house-seats-after-gop-wins-final-races-in-louisiana-d9535f4c<br>https://en.wikipedia.org/wiki/2026_United_States_House_of_Representatives_elections |
| G4 | primary | https://www.nasa.gov/missions/nasa-answers-your-most-pressing-artemis-ii-questions/ |
| M1 | primary | https://thebookerprizes.com/the-booker-library/features/win-the-booker-prize-2026-shortlist-plus-a-stylish-notebook-from-fortnum-and-mason |
| M2 | primary | https://www.festival-cannes.com/en/press/press-releases/the-closing-ceremony-of-the-79th-festival-de-cannes/<br>https://www.festival-cannes.com/en/press/press-releases/the-films-of-the-official-selection-2026/ |
| M3 | primary_plus_descriptor | https://www.mathunion.org/imu-news/archive/2026/imu-news-138-july-2026<br>https://www.simonsfoundation.org/news/2026-fields-medals-awarded-to-four-of-worlds-top-mathematicians/ |
| M4 | primary | https://www.eurovision.com/eurovision-song-contest/vienna-2026/vienna-2026-grand-final/ |

## Ograniczenia, nazwane wprost

- Jedna sesja: autor zadań, wykonawca trzech ramion baseline, retriever gold i scorer to ta sama sesja, bo subagent nie może spawnować osobnych sesji. Prompty baseline zapisano jako izolowane rekordy JSONL z szablonami z protokołu, ale to nie jest izolacja sesji. Mitigacja kolejności (baseline zamrożony hashem przed retrieval gold) usuwa skażenie odpowiedziami, nie usuwa korelacji stylu autora i scorera ani tego, że odpowiedzi ramion pisała jedna ręka i mogła je różnicować świadomie. Różnicowanie zgadywań między ramionami zawyża najlepsze ramię, czyli działa konserwatywnie wobec bramki sufitu.
- Brak niezależnego weryfikatora gold i brak sędziów ślepych; scoring wykonał autor według rubryki z protokołu. Labellerzy ludzcy: 0.
- Research arm nieuruchomiony: pilotaż rozstrzyga tylko bramkę sufitu baseline. Floor check research-first z protokołu pozostaje otwarty.
- Boot: kotwica 5c8b814c80cc0d59bb649f810ba2357ba328fe68859a03c96fba9d3ceb18eb60 zweryfikowana boot.sh z wynikiem BOOT_KERNEL_PASS, ale dopiero po pierwszym narzędziu sesji, nie przed nim. Nazwane jako luka kolejności, nie ukrywane.
- Zadania świeże mierzą pakiet retrieval plus instrukcja na faktach po odcięciu wiedzy. Nie wolno z tego pilotażu wnioskować o zadaniach z wiedzy parametrycznej ani o samej kolejności słów research-first.

## Warunki GO dla pełnych ramion

1. Research arm na tych 16 zadaniach w osobnej sesji subagenta, z obowiązkowym retrieval z protokołu, przed freeze zestawu głównego. Research mean poniżej 0,30 zatrzymuje przebieg do audytu gold i ścieżki retrieval.
2. Zestaw główny w osobnych sesjach: autor zadań, każde ramię i scorer osobno; baseline zamrażany przed ujawnieniem gold runnerom, gold zapieczętowany do scoringu.
3. Warstwę missing przebudować na obecność niepewną w rejestrze (jak M4), usunąć przewidywalne braki typu M1-M3 albo zostawić je jako kontrole, nie jako zadania rozróżniające.
4. Negacje opierać na kandydatach, których wynik nie wynika z faworyta sprzed odcięcia ani z wzorca historycznego; G1 i G3 dały darmowe punkty.
5. Zachować warstwy identity_fresh i number_fresh jako rdzeń rozróżniający; to one zeszły pod sufit.

## Pliki i hashe

- `night3-pilot-tasks.jsonl`: 16 rekordów, 23189 B, SHA-256 8fd188c86d5f2643d262822f9a655f2d3d1edf843096a72b65b0f1dfd1066286
- `night3-pilot-answers.jsonl`: 48 rekordów, 50093 B, SHA-256 a26ec6bd036f7254e3a53b3ce270bf97b490cdc97dcd98e2dab0271bec1b37e1 (hash zamrożony przed retrieval gold; plik odpowiedzi nie był potem edytowany)
- `night3-pilot-results.md`: ten raport.
