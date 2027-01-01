# Night4 redteam runda 6 po naprawie merge

Data: 2026-12-31 CET. Zakres, dokładne bajty: EN
github-package/paper/manuscript.md
5177f88c8616671ece3420adcaa9fc3dc14875dc4b3a5a4aa95ed057ab26f76d,
PL github-package/paper/manuscript-pl.md
078c356930a9ae0e4652a48de32785135dfeb8eb1453f2ee69fdbf8f42eedd2b,
github-package/MANIFEST.sha256
fbc0b68af484b98c21cb5a0434683f5c927275cbc1539c060861cd85fb7a5b3a,
night4-merge.py
048772e18d391b251ed8e9ab1ac636e0c66bf211e3dcc4ef5cf9f1c1640e7043,
night4-results.md
ee1d2e1a90bce8cf877e4f27ccc8e2626307b8f617855066ea54ff226501df87.
Atak na całość: naprawa merge z rundy 5, lista depozytu, manifest,
liczby EN i PL w abstrakcie, korpusie i results, audyt semantyczny,
granice twierdzenia i integralność danych. Merge i scorer uruchomione
niezależnie z kopii samych 23 plików depozytu w /tmp/night4-r6-copy,
przy czym w kopii, nie w depozycie, usunięto przed merge cztery pliki
ans-all, żeby odtworzenie było dowodem, a nie nadpisaniem identycznych
bajtów. Niczego poza tym raportem nie edytowano. PASS znaczy atak nie
obala tekstu, FAIL znaczy tekst albo artefakt w tym miejscu nie
przechodzi. Zero FAIL znaczy PASS całości.

## Werdykt całości: PASS

FAIL: brak, zero. PASS: 1, 2, 3, 4, 5, 6, 7, 8. Oba FAIL z rundy 5
domknięte: merge nie ma osieroconego try, gałąź prose jawnie pomija
plik fix przy rerun 0, merge z kopii depozytu odtwarza cztery pliki
ans-all co do hasha z listy, scorer z tej samej kopii odtwarza liczby
manuskryptów i results. Jedna uwaga nieblokująca, ta sama co w
rundzie 5 i tam nazwana nieblokującą: PL w night4-results.md nadal ma
zdublowane "128 świeżych zadań 2026 świeżych z 2026 roku", podczas gdy
EN ma już czyste "128 fresh 2026 tasks". To ślad edycji w pliku
results, nie zmienia żadnego twierdzenia ani liczby, manuskrypty EN i
PL tego zdublowania nie mają, więc klasyfikacji z rundy 5 nie zmieniam
bez nowego dowodu. Przy następnej edycji results warto usunąć, ale
nowy hash i nowa runda tylko za to nie są warunkiem bramki.

## Ataki

### 1. Merge, składnia i gałąź prose 0 - PASS

Cytat z night4-merge.py: "if arm!='prose': files.append(
f'night4-ans-{arm}-fix.jsonl')" oraz "base=os.path.dirname(
os.path.abspath(__file__))+'/'".
Cytat EN: "contaminated ranges rerun research 48, persona 48, generic
16 and prose 0".
Dowód: osieroconego "try:" z rundy 5 nie ma, plik fix jest żądany
tylko dla research, persona i generic, czyli dokładnie ramion z
rerunem większym od 0, a prose z rerun 0 jawnie bez pliku fix, tak
jak wymagała naprawa minimalna z rundy 5. Ścieżka względna wobec
pliku, bez twardej ścieżki domowej i bez połykania braku pliku:
brakujący plik wejściowy wywali merge błędem, zamiast po cichu
produkować niepełne ans-all.

### 2. Merge z kopii depozytu odtwarza ans-all co do hasha - PASS

Cytat EN: "Main-set sources, published beside this package under
q0-experiment/night4/, with SHA-256: night4-protocol.md 647f9fed...,
night4-results.md ee1d2e1a..., night4-merge.py 048772e1...".
Dowód: kopia samych 23 plików z listy depozytu w /tmp/night4-r6-copy,
w kopii usunięte cztery pliki ans-all, potem python3 night4-merge.py
z tej kopii, kod wyjścia 0, wyjście research 128 i 275 tool calls,
persona 128 i 0, prose 128 i 0, generic 128 i 0. Po merge wszystkie
23 hashe w kopii zgodne z listą depozytu, zero rozjazdów, w tym
odtworzone ans-research-all 3cf5f123, ans-persona-all bd6eef41,
ans-prose-all 625da332 i ans-generic-all 4a7af816. Proweniencja
plików all jest więc odtwarzalna skryptem z depozytu, czego brakowało
w rundach 4 i 5. Twierdzenie rodzica o teście kopii potwierdzone
niezależnym uruchomieniem, nie przyjęte na słowo.

### 3. Scorer z kopii depozytu odtwarza liczby - PASS

Cytat EN: "By the common regex scorer, strict target was research 111
of 128, persona 40 of 128, prose 37 of 128 and generic 42 of 128."
Cytat PL: "Wspólny scorer regex dał ścisły fakt docelowy: research 111
na 128, persona 40 na 128, proza 37 na 128 i generyczna specyficzność
42 na 128."
Dowód: python3 night4-score.py z kopii depozytu po merge, kod wyjścia
0: gold 128, research 111/128 i 0,8672, persona 40/128 i 0,3125,
prose 37/128 i 0,2891, generic 42/128 i 0,3281, Wilson research
0,7976 do 0,9154, persona 0,2387 do 0,3973, prose 0,2176 do 0,3728,
generic 0,2528 do 0,4134, najlepszy baseline generic, różnica
sparowana 53,91 punktu procentowego, research tylko 76, generic tylko
7, warstwy research 47/48, 41/48, 11/16 i 12/16, tool calls 275 i
2,48 na odpowiedź strict, średnie długości 215,6, 94,9, 156,9 i 100,8
znaku. Wszystko zgodne co do znaku z korpusem EN, korpusem PL i
night4-results.md w obu językach.

### 4. Lista depozytu 23 pliki, parytet EN i PL, hashe - PASS

Cytat PL: "Źródła zestawu głównego, opublikowane obok pakietu w
q0-experiment/night4/, SHA-256: night4-protocol.md 647f9fed...,
night4-results.md ee1d2e1a..., night4-merge.py 048772e1...".
Dowód: lista ma 23 pliki w EN i 23 w PL, te same nazwy i te same
hashe, wszystkie 23 zgodne z plikami na dysku, zero rozjazdów. W
liście są protokół, results, audyt semantyczny, q-all, gold-all,
cztery ans-all, scorer, prompty ramion, merge, trzy pliki fix o 48,
48 i 16 rekordach oraz osiem plików a/b po 64 rekordy. Pliku
night4-ans-prose-fix.jsonl nie ma na liście i nie ma go w kopii, co
po naprawie gałęzi prose jest spójne z rerun prose 0, a nie brakiem.

### 5. Manifest i hashe briefu - PASS

Cytat z MANIFEST.sha256: "5177f88c... paper/manuscript.md" oraz
"078c3569... paper/manuscript-pl.md".
Dowód: sha256sum -c MANIFEST.sha256 w github-package daje 58 na 58
OK, zero FAILED. Hash EN 5177f88c, PL 078c3569, manifestu fbc0b68a,
merge 048772e1 i results ee1d2e1a zgodne z briefem rundy co do znaku.
Emdash 0 w EN, PL i results.

### 6. Liczby pochodne i parytet abstrakty, korpus, results - PASS

Cytat EN: "Outside the rerun ranges the regex counts were research 64
of 80 against generic 32 of 80, a 40.0 percentage point gap."
Cytat PL: "Poza zakresami rerunu rachunek regex to research 64 na 80
wobec generycznego 32 na 80, różnica 40,0 punktu procentowego."
Dowód: przeliczone z danych poza 48 identyfikatorami fix: research
64/80, generic 32/80. Przedział różnicy sparowanej około 43,5 do 64,3
punktu procentowego odtwarza się z różnic sparowanych, 43,50 do 64,31
przy przybliżeniu normalnym, słowo około w tekście jest uczciwe.
Rozkład wzorca: tier primary 110, secondary 10, official_data 6 oraz
2 inne, czyli tekstowe "18 of 128 reference records not primary, 10
secondary, 6 official data and 2 other" i polski odpowiednik trzymają.
Abstrakty EN i PL niosą te same liczby night4 co korpusy: 111 na 128,
42 na 128, 275 wywołań, 18 na 128, rerun 48, 48, 16 i 0, model Muse
Spark, bez poprawionego 128 na 128.

### 7. Audyt semantyczny bez nadużycia - PASS

Cytat EN: "We report the regex count as primary and the audit beside
it, not a corrected 128 of 128, because the 111 research passes were
not audited."
Cytat PL: "Raportujemy rachunek regex jako główny i audyt obok niego,
nie poprawione 128 na 128, bo 111 sukcesów research nie audytowano."
Dowód: night4-semantic-audit.md w depozycie mówi 17/17 porażek
research semantycznie poprawnych i 19/20 prawdziwych PASS w losowej
próbce baseline ze 119, z 1 granicznym fałszywym PASS, seed 20261231.
Manuskrypty raportują dokładnie ten zakres, z próbką 20 ze 119,
nieaudytowanymi porażkami baseline i wnioskiem, że audyt nie koryguje
różnicy. Żadnego twierdzenia 128/128 jako wyniku zmierzonego nie ma
w EN, PL ani results.

### 8. Granice twierdzenia i integralność danych - PASS

Cytat EN: "This carries the retrieval-plus-instruction bundle on
fresh facts. It does not isolate word order and does not prove general
efficacy."
Cytat PL: "To unosi pakiet retrieval plus instrukcja na świeżych
faktach. Nie izoluje kolejności słów i nie dowodzi skuteczności
ogólnej."
Dowód: falsyfikator praktyczny 10 punktów procentowych bez progu
kosztu jest w protokole i w tekście, różnica 53,91 go przechodzi dla
pakietu, nie dla samej kolejności słów. Koszt kwalifikowany: 275
samo-raportowanych wywołań bez logów, 0 zapisanych wywołań retrieval
baseline z definicji ramienia, rachunek wyłącza wyszukiwanie wzorca,
rerun, audyt, autorstwo, sesje null i ocenianie, czas i tokeny
niezmierzone. Granice nazwane: wzorzec zastępczy, 0 ludzkich osób
etykietujących, jedna rodzina modelu, liczba fragmentów wzorca
niezapisana, sesje zapisane jako świeże bez identyfikatorów w danych,
rodzina 3 porównań bez korekty. Integralność: gold 128 unikalnych
identyfikatorów, q 128 unikalnych, zbiory równe, każde ans-all 128
unikalnych, pliki a i b rozłączne w każdym ramieniu, fix 48, 48 i 16,
tool calls baseline 0 w danych, research 275 przy 128 odpowiedziach z
niezerową liczbą wywołań. Żaden atak na całość nie znalazł liczby,
hasha ani kwalifikacji, która by się rozjeżdżała między EN, PL,
results i danymi depozytu.
