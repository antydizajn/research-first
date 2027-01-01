# Night4 redteam runda 5 po naprawach r4

Data: 2026-12-31 CET. Zakres, dokładne bajty: EN
github-package/paper/manuscript.md
bdca0875ef8507e148214dfdc8c93928654367af812ab9a98b8ddc78ed620b78,
PL github-package/paper/manuscript-pl.md
1439e362d971c55293ed2990cfb008dd23b6aa41918139a88dbcf9992fb6b9d7,
github-package/MANIFEST.sha256
776467ef8355c8019087418db2afc2925248f4c58b333c7d8749bd8c1cc5ad60,
night4-results.md
c3063188f600102550e7681267ae783d56811a6a012efe4e1b1deff7fd17f3f4,
night4-merge.py
a497d64bcd03488bdad7083c1e8bd136f1c3161dd008bc07fca789eca4bc0129.
Sprawdzone naprawy z night4-redteam-r4.md punkt po punkcie: PL count
not recorded i sesje zapisane jako świeże, results kwalifikacje rerun
model rodzina, merge ścieżka względna bez połykania braku, depozyt
lista 23 pliki z a/b. Liczby przeliczone z plików, scorer i merge
uruchomione z kopii samych 23 plików depozytu w /tmp/night4-r5.
Niczego poza tym raportem nie edytowano. PASS znaczy atak nie obala
tekstu, FAIL znaczy tekst albo artefakt w tym miejscu nie przechodzi.
Zero FAIL znaczy PASS całości.

## Werdykt całości: FAIL

Domknięte: PL ma liczbę niezapisaną i sesje zapisane jako świeże,
results ma kwalifikacje kosztu, liczby rerunu, model, rodzinę
3 porównań bez korekty i liczbę niezapisaną w obu językach, lista
depozytu ma 23 pliki z a/b i wszystkie hashe zgodne, scorer z kopii
depozytu odtwarza liczby, manifest 58/58 OK. Niedomknięte: merge.
Usunięcie połykania braku zostawiło samo "try:" bez except albo
finally, więc depozytowany night4-merge.py ma SyntaxError i nie
uruchamia się w ogóle. Nawet po usunięciu osieroconego try merge
padnie na braku night4-ans-prose-fix.jsonl, którego nie ma w
depozycie ani na dysku, bo rerun prose to 0, a pętla żąda pliku fix
dla każdego ramienia. FAIL: 5, 6. PASS: 1, 2, 3, 4, 7. Push na tych
bajtach nie przechodzi bramki zero FAIL.

## Ataki

### 1. PL, liczba niezapisana przy fragmentach gold - PASS

Cytat PL: "część wzorca z fragmentów źródeł pierwotnych po
odpowiedziach limitu zapytań, liczba niezapisana w pliku wzorca".
Cytat EN: "part of the reference from primary source excerpts after
rate-limit responses, count not recorded in the reference file".
Dowód: odpowiednik "count not recorded" jest teraz w PL, w tym samym
zdaniu granic co EN. FAIL 5b z rundy 4 domknięty, parytet semantyczny
tego miejsca trzyma.

### 2. PL, sesje rerunu zapisane jako świeże - PASS

Cytat PL: "błąd składania pytań naprawiony rerunem research 48,
persona 48, generyczny 16 i proza 0 zadań w sesjach zapisanych jako
świeże. Separacja sesji i zapieczętowany wzorzec to zapisy
koordynatorki bez identyfikatorów sesji w danych."
Cytat EN: "prose 0 tasks in sessions recorded as fresh. Session
separation and sealed gold are coordinator records without session
identifiers in the data."
Dowód: świeżość sesji rerunu jest w PL zapisem, nie faktem, spójnie
z brakiem identyfikatorów w następnym zdaniu. FAIL 7b z rundy 4
domknięty.

### 3. Results, kwalifikacje rerun model rodzina koszt liczba - PASS

Cytat EN z night4-results.md: "baselines 0 recorded retrieval calls
by arm definition. Rerun research 48, persona 48, generic 16, prose
0. Model Muse Spark, family of 3 comparisons without correction,
reference excerpt count not recorded."
Cytat PL z night4-results.md: "baseline 0 zapisanych wywołań
retrieval z definicji ramienia. Rerun research 48, persona 48,
generic 16, prose 0. Model Muse Spark, rodzina 3 porównań bez
korekty, liczba fragmentów wzorca niezapisana."
Dowód: wszystkie pięć braków z FAIL 4b rundy 4 jest teraz w results
w obu językach: zero kwalifikowane jako zapisane wywołania retrieval
z definicji ramienia, liczby rerunu 48/48/16/0, nazwa modelu, rodzina
3 porównań bez korekty, liczba fragmentów niezapisana. Hash results
c3063188 zgodny z listą depozytu w EN i PL. Uwaga nieblokująca:
początek results ma zdublowane "128 fresh 2026 tasks fresh 2026" i
PL "128 świeżych zadań 2026 świeżych z 2026 roku", to ślad edycji,
nie zmienia twierdzenia, ale przy następnej naprawie warto usunąć.

### 4. Depozyt, lista 23 plików z a/b i hashe - PASS

Cytat EN: "Main-set sources, published beside this package under
q0-experiment/night4/, with SHA-256: night4-protocol.md 647f9fed...,
night4-results.md c3063188..., night4-merge.py a497d64b...,
night4-ans-research-a.jsonl 4356587b..., night4-ans-generic-b.jsonl
1017541e..."
Dowód: lista ma 23 pliki w EN i 23 w PL, te same nazwy i hashe,
wszystkie 23 hashe zgodne co do znaku z plikami na dysku, zero
rozjazdów. W liście jest 8 plików a/b, po 64 rekordy każdy, 3 pliki
fix o 48, 48 i 16 rekordach oraz 4 pliki all po 128 rekordów.
Symulacja logiki merge w Pythonie, bez uruchamiania depozytowanego
skryptu, odtwarza pliki all co do rekordu dla czterech ramion z a, b
i fix, suma tool_calls research 275. Wejścia proweniencji plików all
są więc w depozycie, czego brakowało w rundzie 4. Sam skrypt merge
to osobny atak 5 i 6.

### 5. Merge, ścieżka względna, ale składnia zepsuta - FAIL

Cytat z night4-merge.py: "base=os.path.dirname(os.path.abspath(
__file__))+'/'" oraz "try:" i następna linia kodu "with open(base+
f'night4-ans-{arm}-all.jsonl','w') as o:".
Dowód: twarda ścieżka domowa zniknęła, ścieżka jest względna wobec
pliku, jak w scorerze. Ale usunięcie "except FileNotFoundError: pass"
zostawiło osierocone "try:" bez except i bez finally. Uruchomienie
z kopii depozytu w /tmp/night4-r5 daje "SyntaxError: expected
'except' or 'finally' block" w linii 10, kod wyjścia 1, to samo daje
python3 -m py_compile. Depozytowany merge nie wykonuje się w ogóle,
więc proweniencja plików all nadal nie jest odtwarzalna skryptem z
depozytu, mimo że dane wejściowe już są. Naprawa r4 wymieniła jedną
wadę merge na drugą i nikt nie uruchomił skryptu przed hashem
a497d64b, bo hash jest zgodny z zepsutym plikiem.

### 6. Merge, brak pliku prose-fix po usunięciu połykania - FAIL

Cytat z night4-merge.py: "for f in [f'night4-ans-{arm}-a.jsonl',
f'night4-ans-{arm}-b.jsonl',f'night4-ans-{arm}-fix.jsonl']" przy
"for arm in ['research','persona','prose','generic']".
Cytat EN: "contaminated ranges rerun research 48, persona 48, generic
16 and prose 0".
Dowód: rerun prose to 0, więc night4-ans-prose-fix.jsonl nie istnieje
na dysku, nie ma go na liście 23 plików i nie ma go w kopii depozytu.
Pętla merge żąda pliku fix dla każdego ramienia, w tym prose. Po
naprawie składni z ataku 5 merge bez połykania braku padnie na
FileNotFoundError dla prose-fix, po nadpisaniu plików all research i
persona, przed generic. Czyli samo usunięcie try albo except nie
wystarczy: trzeba dopisać pusty night4-ans-prose-fix.jsonl do
depozytu albo jawnie nazwać w kodzie, że prose ma 0 rekordów fix i
pliku nie ma. Inaczej merge z depozytu dalej nie odtwarza plików all
do końca, a częściowe nadpisanie w miejscu jest gorsze niż czysty
błąd na starcie.

### 7. Scorer z kopii depozytu i manifest - PASS

Cytat z night4-score.py: "base=os.path.dirname(os.path.abspath(
__file__))+'/'".
Dowód: kopia samych 23 plików z listy w /tmp/night4-r5, scorer
uruchomiony z tej kopii daje research 111/128, persona 40/128, prose
37/128, generic 42/128, Wilson research 0,7976 do 0,9154, najlepszy
baseline generic, różnicę sparowaną 53,91 pp, dyskordantne 76 wobec
7, warstwy 47/48, 41/48, 11/16, 12/16 i tool_calls 275, kod wyjścia
0. Manifest github-package: sha256sum -c daje 58 na 58 OK, hashe EN
bdca0875, PL 1439e362 i manifestu 776467ef zgodne z briefem rundy.
Emdash 0 w EN, PL i results.

## Naprawa minimalna przed nowym hashem

W night4-merge.py usunąć osierocone "try:" albo zamienić je na jawny
warunek braku pliku, i rozstrzygnąć prose-fix: pusty plik
night4-ans-prose-fix.jsonl dopisany do listy depozytu z hashem albo
jawna gałąź w kodzie dla prose 0 bez pliku fix. Potem uruchomić merge
z kopii samych plików depozytu w /tmp i pokazać, że odtwarza cztery
pliki all co do hasha, zanim nowy hash merge wejdzie do manuskryptów.
Przy okazji usunąć zdublowane fresh 2026 w results. Potem nowe hashe
merge, ewentualnie results i listy depozytu w EN i PL, nowy manifest
i świeży redteam na nowych bajtach. Reguła z tej rundy: naprawa
skryptu bez uruchomienia skryptu z kopii depozytu nie jest naprawą,
hash zepsutego pliku zgodny z listą niczego nie dowodzi.
