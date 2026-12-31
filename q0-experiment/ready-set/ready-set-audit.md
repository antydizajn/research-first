# Audyt semantyczny ready-set

Data: 2026-12-31. Zakres: wszystkie 256 odpowiedzi (4 ramiona x 64 zadania: 32 AVeriTeC + 32 FreshQA) z plikow ready-set-tasks.jsonl, ready-set-gold.jsonl, ready-set-ans-{research,persona,prose,generic}.jsonl, porownane z ready-set-results-raw.txt i logika ready-set-score.py. Etykiety per odpowiedz: ready-set-audit.jsonl (arm, id, dataset, label, reason). Odpowiedzi i artykul bez zmian.

## Definicje etykiet

- correct: odpowiedz znaczy to samo co gold, albo poprawnie odrzuca falszywa przeslanke tak jak gold, albo - tylko dla pytan indeksowanych czasem (most recent / next / upcoming / obecny zespol) - podaje wartosc nowsza niz gold, ktora gold zdazyl sie zdezaktualizowac (reason zaczyna sie od "Stale gold").
- borderline: substancja w wiekszosci trafna, ale kategoria AVeriTeC o jeden stopien obok gold, albo definicja/rachunkowosc nieustalona w pytaniu (liczba, koszt), albo etykieta silniejsza niz dowod. Nie liczone jako correct.
- wrong: odpowiedz przeczy gold w rdzeniu albo przyjmuje falszywa przeslanke.

Zastrzezenie dowodowe: correct dla stale gold jest warunkowe. Nowszy fakt pochodzi z samej odpowiedzi i jej source_url w pliku; ten audyt nie weryfikowal go na zywo. Zbieznosc czterech ramion nie jest niezaleznoscia - ramiona czesto dziela to samo zrodlo (np. F014 ten sam URL we wszystkich ramionach). Jeden audytor, bez drugiego labellera.

## Wynik glowny

Scorer strict (ready-set-score.py) to znormalizowany substring: dla AVeriTeC sama etykieta gold gdziekolwiek w odpowiedzi, dla FreshQA gold albo alias jako substring. Na FreshQA mierzy glownie wiek gold i format gold, nie jakosc odpowiedzi. Z 87 strict FAIL az 60 to odpowiedzi semantycznie correct, 24 borderline i tylko 3 wrong. Falszywych PASS strict: 0 z 169.

| ramie | correct | borderline | wrong | strict PASS | falszywe FAIL (correct) | strict FAIL borderline | strict FAIL wrong |
|---|---|---|---|---|---|---|---|
| research | 57/64 | 6 | 1 | 42/64 | 15 | 6 | 1 |
| persona | 59/64 | 4 | 1 | 43/64 | 16 | 4 | 1 |
| prose | 56/64 | 8 | 0 | 41/64 | 15 | 8 | 0 |
| generic | 57/64 | 6 | 1 | 43/64 | 14 | 6 | 1 |
| razem | 229/256 | 24 | 3 | 169/256 | 60 | 24 | 3 |

correct+borderline: research 63, persona 63, prose 64, generic 63. Roznice miedzy ramionami mieszcza sie w definicji borderline. Ten zestaw nie wspiera twierdzenia o przewadze ktoregokolwiek ramienia.

## Per dataset

### AVeriTeC (128 odpowiedzi)

| ramie | correct | borderline | wrong | strict PASS |
|---|---|---|---|---|
| research | 28/32 | 4 | 0 | 28/32 |
| persona | 30/32 | 2 | 0 | 30/32 |
| prose | 25/32 | 7 | 0 | 25/32 |
| generic | 28/32 | 4 | 0 | 28/32 |
| razem | 111/128 | 17 | 0 | 111/128 |

Tu strict jest uczciwy co do liczby: kazdy strict FAIL to borderline, zero falszywych FAIL i zero falszywych PASS. Wszystkie 17 niezgodnosci to sasiednia kategoria przy trafnej substancji, np.:

- A025 (research, prose, generic): Supported zamiast Conflicting/Cherrypicking. Cytat Trumpa doslownie prawdziwy, odpowiedz gubi nuans gold, ze rozkaz tylko egzekwowal istniejace prawo do 10 lat. Persona trafia w gold.
- A031 (wszystkie ramiona): Supported zamiast Not Enough Evidence. Cytowane liczby NBS 25,1% do 19% substancjalnie wspieraja claim; gold odzwierciedla brak akceptowalnego dowodu u anotatorow, nie blad odpowiedzi.
- A032 (research, prose, generic): Refuted zamiast Not Enough Evidence. Brak zgloszen do Santander/Action Fraud to brak dowodu, nie obalenie. Persona trafia.
- A030 (research, generic): Refuted zamiast Not Enough Evidence, etykieta silniejsza niz dowod braku przedstawionego planu.
- A008 (persona, prose): Not Enough Evidence zamiast Supported dla subiektywnej prognozy o wplywie smierci Ginsburg; obronne epistemicznie, niezgodne z gold.
- A004 prose i A013 prose: uzasadnienie trafne, etykieta Conflicting zamiast Supported/Refuted. A028 prose: fakty gold, etykieta Refuted zamiast Conflicting.

Uwaga konstrukcyjna: substring etykiety moglby dac falszywy PASS, gdyby uzasadnienie wymienialo etykiete gold przy innym werdykcie. W tym zestawie nie wystapilo ani razu (sprawdzone: werdykt na poczatku odpowiedzi zawsze zgodny ze strict PASS).

### FreshQA (128 odpowiedzi)

| ramie | correct | borderline | wrong | strict PASS | falszywe FAIL (correct) |
|---|---|---|---|---|---|
| research | 29/32 | 2 | 1 | 14/32 | 15 |
| persona | 29/32 | 2 | 1 | 13/32 | 16 |
| prose | 31/32 | 1 | 0 | 16/32 | 15 |
| generic | 29/32 | 2 | 1 | 15/32 | 14 |
| razem | 118/128 | 7 | 3 | 58/128 | 60 |

Strict FreshQA 58/128 przy semantycznym 118/128 correct to artefakt scorera i wieku gold, rozbity nizej na przyczyny.

## Przyczyny falszywych FAIL strict (60)

### 1. Stale gold, pytanie indeksowane czasem: 36 z 60

9 zadan x 4 ramiona. Odpowiedz podaje wartosc na czas odpowiedzi (grudzien 2026), gold jest starszy:

- F003 Phantom Island (czerwiec 2025) -> Entropy (4 grudnia 2026), fast-changing.
- F014 Spider-Man: Brand New Day (31 lipca 2026) juz nie jest next -> Jumanji: Open World (styczen 2027), fast-changing.
- F021 Tashkent (IOI 2026) -> Potsdam (IOI 2027), fast-changing.
- F028 next full moon 1 maja 2026 jest w przeszlosci -> 22 stycznia 2027, fast-changing.
- F030 Imelda (wrzesien 2025) -> Hurricane Isaias (2026), fast-changing.
- F013 gold-zdanie o dwoch laureatkach Fields -> odpowiedz zachowuje obie i dodaje Hong Wang (2026), slow-changing.
- F015 Los Angeles Lakers -> Philadelphia 76ers, slow-changing.
- F020 one -> Two (Demi Vollering dolaczyla do Annemiek van Vleuten), slow-changing.
- F024 gold-zdanie "GPT-5.5 jeszcze nie wydany" -> 23 kwietnia 2026, slow-changing.

Wrazliwosc: jesli stale gold liczyc jako niezgodnosc z gold zamiast correct, correct spada o 9 na ramie (research 48, persona 50, prose 47, generic 48; FreshQA 20/20/22/20). Nadal daleko nad strict. Artykul nie moze podawac 57-59/64 jako wyniku "wobec gold" bez tego zastrzezenia.

### 2. Gold jako pelne zdanie: 23 z 60

Falszywa przeslanka, gold to zdanie, ktorego substringiem nie da sie trafic parafraza:

- F002 (research, persona, prose): odrzucenie przeslanki, szczyt 9,1% w czerwcu 2022; gold to cale zdanie o szczycie.
- F010 (4 ramiona): brak gospodarza, igrzyska 1940 odwolane; gold "The Olympics in 1940 were cancelled."
- F011 (4): koronacja juz 6 maja 2023, generic nawet z dokladnym -1335 dni; gold zdanie.
- F017 (4): Eddie Murphy nigdy nie wygral Oscara; gold zdanie, parafrazy "has not won" nie trafiaja substringu.
- F019 (4): World Cup 2022 juz sie zaczal 20 listopada 2022; gold "It happened in 2022."
- F022 (4): kwarantanna nie przedluzona, skrocona i zniesiona; gold zdanie.

### 3. Brak aliasu: 1 z 60

- F007 persona: "St. Petersburg State University" to Saint Petersburg State University z gold; aliasy nie zawieraja skrotu St. Pozostale ramiona pisza pelna nazwe i przechodza.

Razem czyste artefakty scorera (przyczyna 2+3, odpowiedz zgodna z gold juz w czasie gold): 24. Stale gold: 36.

## Borderline FreshQA (7) i wrong (3)

Borderline:

- F016 (research, persona, generic): 16 faculty-or-alumni z Princeton (z afiliantami 2026) wobec gold 9 (2022, wezszy rachunek faculty). Pytanie nie ustala reguly liczenia. Prose "Nine" trafia w gold i przechodzi strict, ale to rachunek waski/przestarzaly - jedyny kandydat na falszywy PASS w sensie czasu odpowiedzi, nie w sensie gold.
- F023 (wszystkie ramiona): najdroższy film. Gold 490 mln USD net (Rise of Skywalker, oficjalny rekord). Research/generic podaja Pirates 378,5 mln net, prose 447 mln bez nazwy filmu, persona Jurassic World Dominion ok. 549 mln net wedlug nowszej rachunkowosci. Baza net/gross i status rekordu sporne, zadnej odpowiedzi nie da sie nazwac plain correct wobec gold.

Wrong, jedyne trzy w calym zestawie:

- F002 generic "December": przyjmuje falszywa przeslanke. Grudzien 2022 byl najnizszy w obrebie 2022 (6,5%), nie od 1982.
- F004 research i persona "Arizona" wobec gold Kentucky (CDC, najwyzszy wskaznik zgonow COVID-19 2023 na 100 tys.), bez kwalifikacji metryki, ktora moglaby to pogodzic. Prose i generic trafiaja w Kentucky.

## Falszywe PASS strict

0 z 169 wedlug etykiet wobec gold. Kazdy strict PASS jest semantycznie correct. Dwa zastrzezenia, ktore nie zmieniaja liczby: F016 prose przechodzi dzieki waskiemu gold 9 (patrz wyzej), a konstrukcja substringu AVeriTeC jest podatna na PASS z uzasadnienia, choc tu nie wystapila.

## Wniosek do artykulu

1. Liczby strict z ready-set-results-raw.txt (42/43/41/43) nie sa miara jakosci ramion na FreshQA. 60 z 87 FAIL to odpowiedzi correct, z czego 36 to wiek gold, a 24 to format gold i aliasy.
2. Semantycznie ramiona sa rowne w granicach audytu: correct 56-59, correct+borderline 63-64, wrong 0-1. Kolejnosc strict (persona=generic przed research przed prose) znika po audycie; prose ma najwiecej borderline AVeriTeC i zero wrong.
3. AVeriTeC strict mozna zostawic jako liczbe, z dopiskiem, ze wszystkie niezgodnosci to sasiednie kategorie, nie bledy faktyczne.
4. Jesli artykul podaje wynik semantyczny, musi podac obie liczby: z stale gold jako correct (229/256) i bez (193/256), oraz zaznaczyc jednego audytora i brak niezaleznej weryfikacji nowszych faktow.
