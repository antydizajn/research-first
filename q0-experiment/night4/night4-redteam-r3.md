# Night4 redteam runda 3 po naprawach r2

Data: 2026-12-31 CET. Zakres, dokładne bajty: EN
github-package/paper/manuscript.md
adbcc502bafeb8714a04ab5541a6bea101e329f1692de41479528856c03a12ad,
PL github-package/paper/manuscript-pl.md
6b009cde69c10b6c762109c255d354d51174517efc821d66e9a8e5b9dc609d95,
github-package/MANIFEST.sha256
cc61d5c11bb13f328c70f5ba181bc1bf31f0cfa3ad61d8854de0d2120b7d50db,
night4-results.md
dfdaf9fbb5206740933883eaabe684aef7d3a1b5cf9d9a931c5a37d3b81a9101.
Sprawdzone naprawy z night4-redteam-r2.md punkt po punkcie, liczby
przeliczone niezależnie z plików night4-*-all.jsonl, night4-gold-all.jsonl
i plików fix. Manuskryptów nie edytowano. PASS znaczy atak nie obala
tekstu, FAIL znaczy tekst w tym miejscu nie przechodzi. Zero FAIL
znaczy PASS całości.

## Werdykt całości: FAIL

Domknięte: Wilson wszystkich ramion i przedział sparowany, wrażliwość
64/80 wobec 32/80, znaki wszystkich ramion, tiery gold 10/6/2, nazwa
modelu Muse Spark, sesje zapisane jako osobne i zapieczętowane,
results bez 429 i bez słowa PASS, hashe i parytet EN PL.
Niedomknięte: abstrakt bez liczb asymetrii rerunu, rodzina porównań
przy wyborze najlepszego baseline, wykluczenia kosztu niepełne i
pierwsze zdanie kosztu bez kwalifikacji, liczba rekordów gold ze
fragmentów źródeł nadal jako "part", świeże sesje rerunu nadal jako
fakt, results nadal mocniejsze niż manuskrypt w "mostly outside
parametric knowledge", a lista 10 plików depozytu
q0-experiment/night4/ nie wystarcza do odtworzenia twierdzeń o
rerunie, wrażliwości i dokładnym brzmieniu instrukcji ramion.
FAIL: 1b, 2, 4b, 5b, 7b, 8b, 9. PASS: 1a, 3, 4a, 5a, 6, 7a, 8a, 10.
Push na tych bajtach z depozytem 10 plików nie przechodzi bramki
zero FAIL.

## Ataki

### 1a. Wilson wszystkie ramiona i sparowany - PASS

Cytat EN: "Wilson 95 percent intervals, task as inference unit, were
0.7976 to 0.9154 for research, 0.2387 to 0.3973 for persona, 0.2176
to 0.3728 for prose and 0.2528 to 0.4134 for generic, paired
difference interval about 43.5 to 64.3 percentage points".
Dowód: przeliczone niezależnie, Wilson 111/128, 40/128, 37/128 i
42/128 zgadza się co do czwartego miejsca. Różnica sparowana 53,91 pp
z dyskordantnych 76 wobec 7, przedział Walda dla różnicy sparowanej
43,54 do 64,27 pp, zgodny z "about 43.5 to 64.3". Jednostka
wnioskowania nazwana. Metoda przedziału sparowanego nienazwana w
tekście, liczba jest jednak odtwarzalna i oznaczona jako przybliżona.

### 1b. Rodzina porównań - FAIL

Cytat EN: "The paired gap against the best baseline, generic, was
53.91 percentage points by regex."
Dowód: najlepszy baseline wybrany spośród 3 po scorowaniu, akapit
night4 nie nazywa rodziny porównań ani korekty, ani braku korekty.
Runda 2 wymagała rodziny albo nazwania jej braku jako bariery odczytu
konfirmacyjnego, a własna norma manuskryptu, krok 4, brzmi: "Report
the inference unit, intervals and comparison family". Przedział jest
szeroki i korekta wniosku praktycznie by nie zmieniła, ale norma
tekstu nadal niespełniona w tym akapicie.

### 2. Abstrakt i granice - FAIL, naprawa częściowa

Cytat EN: "The 128-task main set then gave regex-strict 111 of 128
for research against 42 of 128 for the best baseline, with a semantic
audit finding all 17 research regex failures correct, at 275
self-reported tool calls, surrogate gold, 0 human labellers, audit of
research failures and a baseline sample only, one model family, 18 of
128 reference records not primary, contaminated ranges rerun, no
corrected 128 of 128 claimed."
Dowód: dodano jedną rodzinę modelu, 18/128 i brak poprawionego
128/128, samo-raport, wzorzec zastępczy, 0 ludzkich osób
etykietujących i zakres audytu były już w rundzie 2. Brakuje liczb
asymetrii rerunu 48/48/16/0, których runda 2 wymagała w abstrakcie:
"contaminated ranges rerun" nie mówi, że research i persona dostały
drugą próbę na 48 zadaniach, generic na 16, a prose na 0. Nazwy
modelu Muse Spark w abstrakcie też nie ma, jest tylko jedna rodzina
modelu. Czytelnik samego abstraktu nadal nie widzi skali naprawy.

### 3. Wrażliwość poza zakresami rerunu - PASS

Cytat EN: "Outside the rerun ranges the regex counts were research
64 of 80 against generic 32 of 80, a 40.0 percentage point gap."
Dowód: przeliczone z plików all po wyłączeniu 48 identyfikatorów z
night4-ans-research-fix.jsonl: research 64/80, generic 32/80,
persona 28/80, prose 26/80. W zakresach rerunu research ma 47/48.
Liczby 64/80 i 32/80 prawdziwe, różnica 40,0 pp prawdziwa. To
domyka atak 4b z rundy 2 co do treści, choć depozyt z ataku 9 tej
liczby nie pozwala odtworzyć.

### 4a. Koszt, znaki wszystkich ramion - PASS

Cytat EN: "Mean answer length was 215.6 characters for research,
94.9 for persona, 156.9 for prose and 100.8 for generic."
Dowód: policzone z plików all, wszystkie cztery średnie zgodne co
do dziesiątej znaku, 275 wywołań i 2,48 na odpowiedź strict zgodne
arytmetycznie. Protokół kosztu "answer chars all arms" spełniony.

### 4b. Koszt, wykluczenia i pierwsze zdanie - FAIL, naprawa częściowa

Cytat EN: "Research cost 275 tool calls, 2.48 per regex-strict
answer, against 0 in baselines." oraz "The call bill excludes
reference retrieval, the rerun, the audit and gold authoring, time
and tokens were not measured, and the 275 calls are runner
self-reports without logs."
Dowód: lista wykluczeń dodana, czas i tokeny niezmierzone i
samo-raport bez logów nazwane. Zostają luki z rundy 2: pierwsze
zdanie kosztu nadal stoi bez kwalifikacji i z "against 0 in
baselines", co czyta się jako koszt baseline zero, podczas gdy zero
dotyczy tylko wywołań narzędzi z definicji instrukcji. Wykluczenia
nie nazywają sesji odpowiedzi null przed naprawą, scorera ani
autorstwa wzorców accept i reject osobno od autorstwa gold.

### 5a. Gold, tiery - PASS

Cytat EN: "18 of 128 reference records not primary, 10 secondary, 6
official data and 2 other".
Dowód: rozkład tierów w night4-gold-all.jsonl: primary 110,
secondary 10, official_data 6, secondary_copy_of_primary 1,
primary_plus_secondary_corroborated 1. Rozbicie 10/6/2 prawdziwe,
"2 other" kryje dwa różne tiery po 1 rekordzie, ale suma i rząd
wielkości słabych źródeł są teraz czytelne.

### 5b. Gold, część ze fragmentów źródeł - FAIL

Cytat EN: "part of the reference from primary source excerpts after
rate-limit responses".
Dowód: "part" nadal bez liczby, a w night4-gold-all.jsonl nie ma pola
oznaczającego rekord ze fragmentu po limicie zapytań, więc liczby nie
da się odtworzyć z depozytu. Runda 2 wymagała liczby rekordów ze
snippetów. Jeśli liczby nie zapisano, tekst ma to powiedzieć wprost
zamiast "part", które może znaczyć 3 albo 40.

### 6. Model Muse Spark - PASS

Cytat EN: "0 human labellers, one model family, Muse Spark".
Dowód: nazwa modelu obecna w obu wersjach, PL identycznie "jedna
rodzina modelu, Muse Spark". Zastrzeżenie depozytowe: rekordy
night4-ans-*-all.jsonl mają tylko pola id, answer i tool_calls, więc
nazwa modelu stoi na zapisie koordynatorki w manuskrypcie, nie na
polu w danych.

### 7a. Sesje zapisane jako - PASS

Cytat EN: "task authors, answer sessions and scoring recorded as
separate sessions, reference answers recorded as sealed before answer
sessions" oraz "Session separation and sealed gold are coordinator
records without session identifiers in the data."
Dowód: PL symetrycznie "zapisane jako osobne sesje" i "odpowiedzi
wzorowe zapisane jako zapieczętowane". Siła sformułowania w miejscu
twierdzenia osłabiona do zapisu, brak identyfikatorów nazwany. To
domyka atak 9b z rundy 2 dla separacji i zapieczętowania.

### 7b. Świeże sesje rerunu jako fakt - FAIL

Cytat EN: "a question-assembly error repaired by rerunning research
48, persona 48, generic 16 and prose 0 tasks in fresh sessions."
Dowód: świeżość sesji rerunu nadal twierdzona jako fakt w tym samym
akapicie, który przyznaje brak identyfikatorów sesji w danych. PL
"w świeżych sesjach" tak samo. Naprawa z ataku 7a nie objęła tego
zdania.

### 8a. Results dfdaf9fb bez 429 i bez mocnego PASS - PASS

Cytat z night4-results.md: "Practical falsifier 10 pp with no cost
threshold: cleared for the retrieval-plus-instruction bundle on fresh
facts."
Dowód: grep 429 daje 0 trafień w night4-results.md i w obu
manuskryptach, słowo PASS w results 0 trafień, dawne "PASS for the
retrieval-plus-instruction bundle" zastąpione "cleared" z progiem
bez kosztu nazwanym w tym samym zdaniu. Hash pliku zgodny z listą
źródeł manuskryptu, dfdaf9fb.

### 8b. Results nadal mocniejsze niż manuskrypt - FAIL

Cytat z night4-results.md: "Main set of 128 fresh 2026 tasks fresh,
mostly outside parametric knowledge".
Dowód: manuskrypt pisze tylko "128 fresh 2026 tasks", bez twierdzenia
o wiedzy parametrycznej. Depozytowany plik wyników nadal twierdzi
"mostly outside parametric knowledge", a baseline bez retrieval
trafił strict 42/128, więc co najmniej trzecia część zestawu była
odpowiadalna bez wyszukiwania. "Mostly" nie jest zmierzone żadną
liczbą w pakiecie. Runda 2 wymagała usunięcia tego sformułowania z
wyników, zostało złagodzone, nie usunięte. Results nie niesie też
Wilsona pozostałych ramion, wrażliwości 64/80, znaków, tierów ani
nazwy modelu, więc czytelnik depozytu dostaje mocniejszy i cieńszy
obraz niż czytelnik manuskryptu.

### 9. Depozyt q0-experiment/night4/, lista 10 plików - FAIL, lista nie wystarcza

Cytat EN: "Main-set sources, published beside this package under
q0-experiment/night4/, with SHA-256: night4-protocol.md 647f9fed...,
night4-results.md dfdaf9fb..., night4-semantic-audit.md 0a2d9545...,
night4-q-all.jsonl 408e8db1..., night4-gold-all.jsonl 53700e09...,
night4-ans-research-all.jsonl 3cf5f123..., night4-ans-persona-all.jsonl
bd6eef41..., night4-ans-prose-all.jsonl 625da332...,
night4-ans-generic-all.jsonl 4a7af816..., night4-score.py 7aa73ba8..."
Dowód: hashe wszystkich 10 plików zgadzają się co do znaku z listą
w obu manuskryptach, a katalog q0-experiment/night4/ ma wejść w
push, więc sam brak katalogu na dysku nie jest tu FAIL. Lista nie
wystarcza do odtworzenia twierdzeń tekstu. Po pierwsze brakuje
night4-arm-prompts.md, więc dokładne brzmienie instrukcji ramion,
czyli połowa pakietu retrieval plus instrukcja, zostaje tylko w
parafrazie protokołu. Po drugie brakuje plików fix i listy
identyfikatorów zakresów rerunu, a pliki all nie mają pola fix, więc
wrażliwości 64/80 wobec 32/80 i mianowników 48/48/16/0 z depozytu
odtworzyć się nie da. Po trzecie brakuje night4-merge.py i plików
a/b, więc pochodzenie plików all i nadpisanie odpowiedzi null przez
fix nie jest odtwarzalne. Po czwarte depozytowany night4-score.py
ma twardą ścieżkę base='<home>/workspace/artykuly-pauliny/
research-first-article/', więc po sklonowaniu repozytorium w układzie
q0-experiment/night4/ scorer nie znajdzie plików bez edycji, a
ścieżka domowa wchodzi do depozytu. Po piąte w depozycie nie ma
README ani manifestu night4, hashe stoją tylko w manuskrypcie, a
rekordy odpowiedzi nie niosą identyfikatorów sesji ani modelu.
Lista wystarcza do przeliczenia scorów all, Wilsona, znaków i
tierów po poprawce ścieżki scorera. Nie wystarcza do rerunu,
wrażliwości, instrukcji ramion i proweniencji sesji, które tekst
twierdzi.

### 10. Parytet EN PL, manifest, hashe - PASS

Cytat PL: "Przedziały Wilsona 95 procent, zadanie jako jednostka
wnioskowania, to 0,7976 do 0,9154 dla research, 0,2387 do 0,3973 dla
persony, 0,2176 do 0,3728 dla prozy i 0,2528 do 0,4134 dla
generycznego".
Dowód: multizbiór tokenów liczbowych akapitu night4 po normalizacji
przecinka dziesiętnego, zero rozjazdów EN wobec PL. sha256sum -c
MANIFEST.sha256 w github-package: 58 na 58 OK, hashe manuskryptów i
manifestu zgodne z briefem rundy. Emdash 0 w obu manuskryptach i w
results, 429 zero we wszystkich trzech. Wady ataków 1b, 2, 4b, 5b,
7b występują symetrycznie w obu wersjach.

## Naprawa minimalna przed nowym hashem

Dopisać do abstraktu liczby rerunu 48/48/16/0 i nazwę modelu. Nazwać
rodzinę porównań albo jej brak przy wyborze najlepszego baseline.
Kwalifikacja przy pierwszym zdaniu kosztu i pełne wykluczenia, w tym
sesje null i scorer. Liczba rekordów gold ze fragmentów źródeł albo
jawne "liczby nie zapisano". Świeże sesje osłabić do zapisu
koordynatorki. Z results usunąć "mostly outside parametric
knowledge" albo podeprzeć liczbą. Depozyt q0-experiment/night4/
rozszerzyć o night4-arm-prompts.md, pliki fix albo listę
identyfikatorów rerunu, night4-merge.py i README z układem, a
scorerowi dać ścieżkę względną, potem nowy hash scorera, nowy hash
results, nowy manifest i świeży redteam na nowych bajtach.
