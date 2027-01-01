# Night4 redteam runda 2 po naprawach

Data: 2026-12-31 CET. Zakres, dokładne bajty: EN manuscript.md
c9ab23b2655c3b01f7d1cecaed5a47e5f8d7e1c71b72f266be58da64cfe71981,
PL manuscript-pl.md
3f790cace769d17da5e9fa6cac8955aa8e9b0ebdd2a33ad54ef45279136171f0,
MANIFEST.sha256
d31b9a72c6bf89199b2b15f611b1e34819a364a6d829c8e2b8a45cab2bb795be,
w github-package/paper i github-package. Poprzednie FAIL z
night4-redteam1.md i night4-redteam2.md sprawdzone punkt po punkcie
wobec nowych bajtów, night4-protocol.md, night4-results.md,
night4-semantic-audit.md, night4-score.py i plików night4-*-all.jsonl.
Manuskryptów nie edytowano. PASS znaczy atak nie obala tekstu, FAIL
znaczy tekst w tym miejscu nie przechodzi. Zero FAIL znaczy PASS
całości.

## Werdykt całości: FAIL

Naprawione wprost: mianowniki rerunu, pula audytu 20 ze 119, warstwy,
gold 18/128 jako liczba, samo-raport kosztu, czas i tokeny
niezmierzone, sesje bez identyfikatorów nazwane, hashe night4 w
manuskrypcie zgodne z plikami, 429 usunięte z manuskryptów.
Niedomknięte: Wilson tylko dla 2 z 4 ramion i bez przedziału
sparowanego, abstrakt nadal bez części granic, depozyt
q0-experiment/night4/ nie istnieje w pakiecie ani obok niego,
koszt bez pełnych znaków i wykluczeń, język warsztatu w PL,
twierdzenia o separacji sesji nadal jako fakt, a depozytowany
night4-results.md nadal niesie mocniejsze twierdzenia niż manuskrypt.
FAIL: ataki 1, 2, 3b, 4b, 6, 7, 8b, 9b, 10. PASS: 3a, 4a, 5, 8a, 9a,
11, 12. Push na tych bajtach nie przechodzi bramki zero FAIL.

## Ataki

### 1. Wilson i falsyfikator - FAIL, naprawa częściowa

Cytat EN: "Wilson 95 percent intervals were 0.7976 to 0.9154 for
research and 0.2528 to 0.4134 for generic, and the gap cleared the 10
percentage point practical threshold fixed in the protocol, which
carried no cost threshold."
Dowód: liczby Wilsona poprawne, przeliczone niezależnie: 111/128 daje
0,7976 do 0,9154, 42/128 daje 0,2528 do 0,4134. Próg 10 pp nazwany i
brak progu kosztu nazwany, to naprawia połowę poprzedniego FAIL.
Protokół wymaga jednak: "Paired task differences with Wilson
intervals per arm reported regardless". Manuskrypt daje Wilson tylko
dla research i generic, bez persona (0,2387 do 0,3973) i prose
(0,2176 do 0,3728), bez przedziału dla różnicy sparowanej, bez
jednostki wnioskowania i bez rodziny porównań przy wyborze
najlepszego baseline po fakcie. Zdanie "The paired gap ... was 53.91
percentage points" nadal stoi jako liczba punktowa bez przedziału
sparowanego. Własna norma manuskryptu, krok 4: "Report the inference
unit, intervals and comparison family", nadal niespełniona dla
night4.

### 2. Abstrakt i granice - FAIL, naprawa częściowa

Cytat EN: "The 128-task main set then gave regex-strict 111 of 128 for
research against 42 of 128 for the best baseline, with a semantic
audit finding all 17 research regex failures correct, at 275
self-reported tool calls, surrogate gold, 0 human labellers, audit of
research failures and a baseline sample only."
Dowód: dodano samo-raport, wzorzec zastępczy, 0 ludzkich osób
etykietujących i zakres audytu. Abstrakt stoi jednak sam i nadal nie
niesie: jednej rodziny modelu, 18/128 rekordów wzorca niepierwotnych,
części wzorca ze snippetów po limitach zapytań, asymetrii rerunu
48/48/16/0, braku poprawionego 128/128 ani tego, że "all 17 correct"
jest wobec wzorca zastępczego, nie niezależnej weryfikacji źródeł.
Czytelnik abstraktu nadal dostaje mocniejszy obraz niż akapit główny.

### 3a. Hashe proweniencji night4 - PASS

Cytat EN: "Main-set sources, published beside this package under
q0-experiment/night4/, with SHA-256: night4-protocol.md 647f9fed...,
night4-results.md 9866a274..., night4-semantic-audit.md 0a2d9545...,
night4-q-all.jsonl 408e8db1..., night4-gold-all.jsonl 53700e09...,
night4-ans-research-all.jsonl 3cf5f123..., night4-ans-persona-all.jsonl
bd6eef41..., night4-ans-prose-all.jsonl 625da332...,
night4-ans-generic-all.jsonl 4a7af816..., night4-score.py 7aa73ba8..."
Dowód: sha256sum wszystkich 10 plików zgadza się co do znaku z listą
w obu manuskryptach. To naprawia brak hashy z rundy 1.

### 3b. Depozyt pod wskazaną ścieżką - FAIL

Cytat EN: "published beside this package under q0-experiment/night4/".
Dowód: katalog q0-experiment/night4/ nie istnieje ani w
github-package, ani obok pakietu w research-first-article;
q0-experiment/ nie zawiera żadnego katalogu night*. Pliki night4 leżą
luzem w research-first-article, a MANIFEST.sha256 ich nie obejmuje,
bo manifest kończy się na research/. Czytelnik pakietu pod wskazaną
ścieżką nic nie znajdzie. Dodatkowo lista hashy pomija
night4-arm-prompts.md, pliki a/b/fix i night4-merge.py, więc brzmienia
instrukcji ramion i samego rerunu z depozytu nie da się odtworzyć,
mimo że mianowniki rerunu są teraz twierdzone w tekście. Hashe są
prawdziwe, twierdzenie o publikacji pod tą ścieżką na tych bajtach
nie jest.

### 4a. Mianowniki rerunu - PASS

Cytat EN: "a question-assembly error repaired by rerunning research
48, persona 48, generic 16 and prose 0 tasks in fresh sessions."
Dowód: mianowniki 48/48/16/0 zgodne z plikami fix i z rundą 1
redteamu. Asymetria nie jest już ukryta pod ogólnym "ranges".

### 4b. Wrażliwość na rerun - FAIL

Cytat EN: "The paired gap against the best baseline, generic, was
53.91 percentage points by regex."
Dowód: liczba 53,91 pp jest liczbą po asymetrycznej naprawie, a
manuskrypt nie podaje wrażliwości z rundy 1: po wyłączeniu zakresów
rerunu zostaje 80 zadań, research 64/80 przeciw generic 32/80, różnica
40,0 pp, a w zakresach rerunu research ma 47/48. Bez tego czytelnik
nie widzi, ile z 53,91 pp niesie naprawa błędu składania pytań, która
jednocześnie usunęła karę językową scorera, bo sesje fix odpowiadały
po angielsku. Prose z 0 rerunu nie dostało drugiej próby i tego
skutku tekst nie nazywa.

### 5. Pula audytu i warstwy - PASS

Cytat EN: "The audit sample was 20 of 119 baseline strict passes,
baseline failures were not audited, and false regex failures in
baselines exist, so the audit does not correct the gap. Layers for
research were identity 47 of 48, number 41 of 48, negation 11 of 16
and missing 12 of 16."
Dowód: pula 119, brak audytu porażek baseline, istnienie fałszywych
porażek regex i warstwy są teraz w tekście, zgodnie z
night4-semantic-audit.md (próbka 20 ze 119, seed 20261231, skład
persona 8, generic 7, prose 5). Wniosek kierunkowy audytu nie jest już
powtarzany w manuskrypcie. Ten FAIL z rundy 1 jest domknięty.

### 6. Koszt: znaki, czas, samo-raport - FAIL, naprawa częściowa

Cytat EN: "Research cost 275 tool calls, 2.48 per regex-strict answer,
against 0 in baselines." oraz dalej: "Mean answer length was 215.6
characters for research against 100.8 for generic, time and tokens
were not measured, and the 275 calls are runner self-reports without
logs."
Dowód: samo-raport bez logów, czas i tokeny niezmierzone nazwane, to
naprawa. Zostają trzy luki. Po pierwsze znaki podano tylko dla 2 z 4
ramion: persona 94,9 i prose 156,9 znaku, policzone z plików all, nie
wchodzą do tekstu, choć protokół kosztu wymaga "answer chars all
arms". Po drugie pierwsze zdanie kosztu nadal stoi bez kwalifikacji i
z "against 0 in baselines", co czyta się jako koszt baseline zero,
podczas gdy zero dotyczy tylko wywołań narzędzi z definicji
instrukcji. Po trzecie wykluczenia rachunku nadal nienazwane:
autorstwo wzorca i wzorców accept/reject, 112 odpowiedzi null i ich
sesje, sesje rerunu, scorer i audyt semantyczny. Liczba 275 to suma
pola tool_calls z plików all, rozkład 2 w 112/128, 3 w 13, 4 w 3,
zgodna arytmetycznie, ale nadal deklaracja, nie pomiar.

### 7. Język wewnętrzny - FAIL, naprawa częściowa

Cytat PL: "część wzorca ze snippetów źródeł pierwotnych po
odpowiedziach limitu zapytań i błąd składania pytań naprawiony
rerunem research 48, persona 48, generyczny 16 i proza 0 zadań".
Dowód: 429 usunięte z obu manuskryptów, grep daje 0 trafień, a
"primary" zastąpione "źródłami pierwotnymi". Zostaje język warsztatu
w dokumencie dla czytelnika: "snippetów", "rerunem", "scorer regex",
"retrieval" bez polskiego odpowiednika w tym akapicie, EN "runner
self-reports" i "surrogate gold" bez definicji gold w manuskrypcie,
PL "generyczna specyficzność" jako nazwa ramienia. Depozytowany
night4-results.md nadal zawiera "po 429" i "primary snippets", więc
język wewnętrzny wraca przez listę źródeł.

### 8a. Gold 18/128 jako liczba - PASS

Cytat EN: "Limits stand: surrogate gold, 18 of 128 gold records not
primary, 0 human labellers, one model family".
Dowód: rozkład tierów w night4-gold-all.jsonl: primary 110, secondary
10, official_data 6, secondary_copy_of_primary 1,
primary_plus_secondary_corroborated 1. Nie-primary w sensie tieru
innego niż primary to dokładnie 18/128. Liczba jest prawdziwa i
naprawia brak mianownika z rundy 1.

### 8b. Skład 18 i część ze snippetów - FAIL

Cytat EN: "part of gold from primary source snippets after rate-limit
responses".
Dowód: tekst nie rozbija 18 na 10 secondary, 6 official_data i 2
pozostałe, a "part" nadal może znaczyć 3 albo 40, bo liczby rekordów
ze snippetów po limitach zapytań nie ma ani w manuskrypcie, ani w
wynikach. Rekord primary_plus_secondary_corroborated liczony jest w
18 jako niepierwotny, choć nazwa tieru mówi co innego, i tekst tego
nie wyjaśnia. Czytelnik nie oceni, ile wzorca stoi na słabych
źródłach secondary, a audyt semantyczny z definicji wzorca w
źródłach zewnętrznych nie weryfikuje.

### 9a. Sesje bez identyfikatorów nazwane - PASS

Cytat EN: "Session separation and sealed gold are coordinator records
without session identifiers in the data."
Dowód: brak identyfikatorów sesji w danych nazwany wprost w obu
wersjach. To naprawia ukrywanie deklaracji jako receiptu.

### 9b. Separacja nadal twierdzona jako fakt - FAIL

Cytat EN: "task authors, answer sessions and scoring in separate
sessions, reference answers sealed before answer sessions" oraz
"rerunning ... in fresh sessions".
Dowód: te same zdania, które zastrzeżenie z ataku 9a miało osłabić,
nadal stoją wcześniej w akapicie jako fakt, bez "według zapisów
koordynatorki" przy samym twierdzeniu. Świeżość sesji rerunu też jest
twierdzona bez identyfikatorów. Model nadal nazwany tylko "one model
family", bez nazwy modelu, a hasha protokołu sprzed runnerów i
kotwicy zewnętrznej zamrożenia w manuskrypcie nie ma, choć hash
protokołu jest teraz na liście źródeł. Siła sformułowania w miejscu
twierdzenia przekracza dowód, który tekst sam przyznaje dziesięć
linijek dalej.

### 10. Depozytowany wynik mocniejszy niż manuskrypt - FAIL, nowe bajty

Cytat z night4-results.md, hash 9866a274 na liście źródeł manuskryptu:
"Main set of 128 fresh 2026 tasks outside parametric knowledge" oraz
"Practical falsifier 10 pp: PASS for the retrieval-plus-instruction
bundle on fresh facts."
Dowód: manuskrypt ostrożnie pisze "128 fresh 2026 tasks" i "cleared
the 10 percentage point practical threshold ... which carried no cost
threshold", ale plik wyników, do którego manuskrypt odsyła hashem,
nadal twierdzi "outside parametric knowledge", co wynik baseline
42/128 bez retrieval obala, i ogłasza PASS falsyfikatora praktycznego
bez kosztu. Runda 1 wymagała usunięcia tego sformułowania z wyników.
Na nowych bajtach depozyt niesie mocniejsze twierdzenie niż tekst,
który go cytuje.

### 11. Parytet EN PL, manifest, OPSEC - PASS

Cytat PL: "Przedziały Wilsona 95 procent to 0,7976 do 0,9154 dla
research i 0,2528 do 0,4134 dla generycznego".
Dowód: multizbiór tokenów liczbowych całych manuskryptów po
normalizacji przecinka dziesiętnego: zero rozjazdów EN wobec PL.
sha256sum -c MANIFEST.sha256: wszystkie pliki OK, hashe manuskryptów
w manifeście zgodne z briefem. Emdash 0 w obu wersjach, ścieżek
/home/ 0, 429 w manuskryptach 0. Wady ataków 1, 2, 4b, 6, 7, 8b, 9b
występują symetrycznie w obu wersjach.

### 12. Liczby i scorer - PASS

Cytat EN: "strict target was research 111 of 128, persona 40 of 128,
prose 37 of 128 and generic 42 of 128".
Dowód: ponowne uruchomienie night4-score.py daje te same liczby,
warstwy 47/48, 41/48, 11/16, 12/16, średnie znaki 215,6 i 100,8 oraz
275 wywołań. Kierunek wyniku na tych 128 zadaniach jest odporny.
Żaden atak tej rundy nie obala kierunku, FAIL dotyczą raportowania,
depozytu i siły sformułowań.

## Naprawa minimalna przed nowym hashem

Dodać Wilson dla persona i prose, przedział różnicy sparowanej,
jednostkę wnioskowania i rodzinę porównań albo nazwać ich brak jako
barierę odczytu konfirmacyjnego. Dopisać granice do abstraktu: jedna
rodzina modelu, 18/128, rerun 48/48/16/0, brak poprawionego 128/128.
Utworzyć q0-experiment/night4/ z plikami z listy hashy plus prompty
ramion, pliki fix i merge, albo zmienić zdanie o publikacji na jawne
"poza pakietem i manifestem". Dopisać wrażliwość bez zakresów rerunu
64/80 przeciw 32/80. Koszt: znaki wszystkich ramion, kwalifikacja przy
pierwszym zdaniu kosztu, lista wykluczeń. Rozbić 18/128 na tiery i
podać liczbę rekordów ze snippetów. Osłabić twierdzenia o separacji,
zapieczętowaniu i świeżych sesjach do zapisów koordynatorki w miejscu
twierdzenia. Usunąć "outside parametric knowledge", PASS praktyczny i
429 z night4-results.md, potem nowy hash wyników, nowy manifest i
świeży redteam na nowych bajtach.
