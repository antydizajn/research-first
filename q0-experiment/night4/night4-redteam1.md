# Night4 redteam recenzent 1

Data: 2026-12-31 CET. Zakres: dokładne bajty EN
b34c92044c10d1c15c66473837d8d0d79d9a2a5063c241d42a9eca8d031832cd,
PL 675cdeb2cb103127fcd446282d92863b231602195a78f9ffcfa6fcf70fed0020,
MANIFEST.sha256
7cdc8d6d1381228c43a23c54a4e7bad14de4e5c9525ab57976ff09ced7b72b58,
wobec night4-protocol.md, night4-results.md, night4-results-raw.txt,
night4-semantic-audit.md i plików odpowiedzi night4. Manuskryptów nie
edytowano. Werdykt ataku: PASS znaczy atak nie obala tekstu, FAIL znaczy
tekst w tym miejscu nie przechodzi. Zero FAIL znaczy PASS całości.

## Werdykt całości: FAIL

FAIL: ataki 3, 4, 5, 6, 7, 8, 10. PASS: ataki 1, 2, 9, 11, 12.
Push na tych bajtach nie przechodzi bramki zero FAIL z protokołu:
"push only after PASS zero FAIL on exact bytes".

## Ataki

### 1. Liczby i mianowniki ramion - PASS

Cytat EN: "strict target was research 111 of 128, persona 40 of 128,
prose 37 of 128 and generic 42 of 128".
Dowód: ponowne uruchomienie night4-score.py daje te same liczby,
128 unikalnych id w każdym ramieniu, 512 wymian, warstwy gold
48/48/16/16. Różnica 111-42=69, 69/128=53,91 punktu procentowego.
Hashe q-all 408e8db1 i gold-all 53700e09 zgodne z night4-results.md.

### 2. Twierdzenie pakietu w sekcji głównej - PASS

Cytat EN: "This carries the retrieval-plus-instruction bundle on fresh
facts. It does not isolate word order and does not prove general
efficacy."
Dowód: siła twierdzenia w tym akapicie nie przekracza projektu z
protokołu. Tak samo zdanie o audycie: "not a corrected 128 of 128,
because the 111 research passes were not audited" poprawnie blokuje
poprawkę semantyczną jako wynik zmierzony.

### 3. Przedziały, falsyfikator i rodzina porównań - FAIL

Cytat EN: "The paired gap against the best baseline, generic, was
53.91 percentage points by regex."
Dowód: protokół wymaga "Paired task differences with Wilson intervals
per arm reported regardless" oraz falsyfikatora 10 pp. Manuskrypt nie
podaje żadnego przedziału Wilsona dla night4, nie nazywa falsyfikatora
10 pp, jednostki wnioskowania ani rodziny porównań, mimo własnej normy
kroku 4: "Report the inference unit, intervals and comparison family."
Liczba punktowa bez przedziału niesie wniosek praktyczny mocniejszy
niż zapis w manuskrypcie. Wyniki surowe mają przedziały, tekst ich nie
przenosi.

### 4. Abstrakt mocniejszy niż dowód - FAIL

Cytat EN: "The 128-task main set then gave regex-strict 111 of 128 for
research against 42 of 128 for the best baseline, with a semantic audit
finding all 17 research regex failures correct, at 275 tool calls."
Dowód: abstrakt stoi sam. Nie niesie granic z akapitu głównego:
wzorzec zastępczy, 0 ludzkich osób etykietujących, jedna rodzina
modelu, snippet primary po 429, błąd składania pytań, audyt tylko
porażek research i próbki baseline, brak poprawionego 128/128.
Czytelnik abstraktu dostaje "all 17 correct" bez tego, że poprawność
audytu jest wobec gold zastępczego, nie niezależnej weryfikacji
źródeł, co audyt nazywa wprost.

### 5. Proweniencja night4 poza pakietem - FAIL

Cytat EN: "Night sources, published beside this package in the
repository under q0-experiment/night3/, with SHA-256: night3-..."
Dowód: lista źródeł nocnych kończy się na night2/night3. W całym
github-package nie ma plików night4, promptów ramion, protokołu,
wyników, audytu, pytań, gold, odpowiedzi ani ich hashy, a manifest
ich nie obejmuje. Twierdzenie "gold sealed before runners" i zamrożenie
protokołu przed runnerami są więc z pakietu niesprawdzalne: brak
hasha protokołu, kotwicy zewnętrznej i czasu zamrożenia w manuskrypcie.
Model też nie jest nazwany, tylko "one model family". Czytelnik nie
odtworzy zestawu ani brzmienia instrukcji ramion z dokładnych bajtów
objętych manifestem.

### 6. Asymetria rerunu bez mianowników - FAIL

Cytat EN: "a question-assembly error repaired by rerunning the
contaminated ranges in fresh sessions."
Dowód: pliki fix pokazują rerun research 48, persona 48, generic 16,
prose 0. Manuskrypt i wyniki nie podają tych mianowników per ramię.
Różne zakresy skażenia i świeże sesje tylko dla części ramion to
różnica proceduralna między ramionami, ukryta pod ogólnym "ranges".
Bez mianowników nie da się ocenić, czy rerun był symetryczny wobec
porównania sparowanego.

### 7. Mianownik audytu i warstwy ukryte w agregacie - FAIL

Cytat EN: "a random sample of 20 baseline strict passes held 19 true
passes and 1 borderline false pass."
Dowód: audyt podaje pulę 119 strict PASS baseline, próbkę 20 ze 119,
brak audytu porażek baseline i brak audytu 111 PASS research.
Manuskrypt podaje 20 bez puli 119 i bez braku audytu porażek baseline.
Warstwy z protokołu i wyników, identity 47/48, number 41/48,
negation 11/16, missing 12/16 dla research, też nie wchodzą do
manuskryptu. Agregat 111/128 ukrywa słabsze warstwy negacji i braku
danych oraz asymetrię audytu.

### 8. Koszt: zero baseline i braki rachunku - FAIL

Cytat EN: "Research cost 275 tool calls, 2.48 per regex-strict answer,
against 0 in baselines."
Dowód: 275/111=2,48 arytmetycznie trzyma, ale "against 0" czyta się
jako koszt baseline zero. Zero dotyczy tylko wywołań narzędzi w
plikach odpowiedzi. Poza rachunkiem zostają: znaki odpowiedzi z
protokołu kosztu (research średnio 215,6 znaku, generic 100,8, prose
156,9, persona 94,9), czas i tokeny nazwane w protokole jako
niezmierzone, autorstwo gold, sesje z null pytaniami przed rerunem,
scorer i audyt semantyczny. Liczba 275 jest samo-raportem runnerów w
polu tool_calls, bez receiptów wywołań w pakiecie. Manuskrypt w
akapicie night4 tych wykluczeń nie nazywa, inaczej niż przy pilotażu
16 zadań, gdzie asymetrię kosztu nazywa wprost.

### 9. Parytet EN PL - PASS

Cytat PL: "Research kosztował 275 wywołań narzędzi, 2,48 na odpowiedź
ścisłą według regex, wobec 0 w punktach odniesienia."
Dowód: akapit night4 i zdanie abstraktu niosą te same liczby, statusy
i negacje w obu wersjach. Multizbiór tokenów liczbowych całych
manuskryptów po normalizacji przecinka dziesiętnego: zero rozjazdów
EN wobec PL. Wady z ataków 3-8 i 10 występują symetrycznie w obu
wersjach, więc nie są wadą parytetu.

### 10. Język wewnętrzny - FAIL

Cytat PL: "część wzorca ze snippetów primary po odpowiedziach 429".
Dowód: 429 bez wyjaśnienia, angielskie "primary" w polskim zdaniu,
"runnerzy", "scorer" i EN "gold sealed" / "surrogate gold" bez
definicji gold w manuskrypcie to język warsztatu, nie dokumentu dla
czytelnika. Sam termin BLOCKED nie jest tu zarzutem, bo sekcja bramki
go definiuje jako werdykt projektu. Zarzut dotyczy akapitu night4.

### 11. OPSEC - PASS

Cytat EN: "AI disclosure: Gniewka is an AI agent and a co-author of
this work."
Dowód: w paper/, README, README.pl i CITATION.cff brak ścieżek
<home>, sekretów, haseł, kluczy, adresów mailowych, hostów SSH
i nazw pamięci wewnętrznej. Emdash: 0 w obu manuskryptach.
sha256sum -c MANIFEST.sha256: wszystkie pliki OK. Brak plików night4
w pakiecie jest wadą proweniencji z ataku 5, nie wyciekiem OPSEC.

### 12. Koszt C9 wobec liczby 275 - PASS

Cytat EN: "Cost claim C9 stays undecided, with 0 cost receipts in the
gate registers to sum from."
Dowód: manuskrypt nie zamienia 275 wywołań w rozstrzygnięcie C9 ani w
twierdzenie, że kolejność jest warta kosztu. Wada ataku 8 dotyczy
kompletności rachunku night4, nie promocji C9.

## Naprawa minimalna przed nowym hashem

Dodać do obu wersji: przedziały Wilsona per ramię i dla różnicy
sparowanej albo nazwać ich brak jako barierę odczytu konfirmacyjnego,
falsyfikator 10 pp, granice w abstrakcie, mianowniki rerunu per ramię,
pulę audytu 20 ze 119 i brak audytu porażek baseline, warstwy,
wykluczenia kosztu ze znakami, czasem i tokenami, wyjaśnienie 429 i
gold, oraz źródła night4 z hashami w pakiecie albo jawne zdanie, że
night4 stoi poza pakietem i manifestem. Potem nowy hash, nowy manifest
i świeży redteam na nowych bajtach.
