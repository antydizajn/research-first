# Night4 redteam runda 4 po naprawach r3

Data: 2026-12-31 CET. Zakres, dokładne bajty: EN
github-package/paper/manuscript.md
0984b1e3bedb7c7f877853497eadf9e51fcfedeceb02baa894a3e7785a8c626d,
PL github-package/paper/manuscript-pl.md
13b4a546921a47aa17f9fd0c1eec103d77d95f1955f08de77ebe774c281ba786,
github-package/MANIFEST.sha256
7a1eb5a7e34661b710d1845eddda3eb2ced678a96c595e1546afaebfe2f74276,
night4-results.md
7eb98c63547f60bf96b85e716a1e9b926f986366fefadb42cb88fd467dbb0ce2,
night4-score.py
c4240e22d44a81f95397406e9bb225e887d7c255f04555264547fc8cadb15f2d.
Sprawdzone naprawy z night4-redteam-r3.md punkt po punkcie, liczby
przeliczone z plików night4, scorer uruchomiony z kopii samych 15
plików depozytu w /tmp. Manuskryptów nie edytowano. PASS znaczy atak
nie obala tekstu, FAIL znaczy tekst w tym miejscu nie przechodzi.
Zero FAIL znaczy PASS całości.

## Werdykt całości: FAIL

Domknięte w EN i PL: abstrakt z liczbami rerunu i modelem, rodzina
3 porównań bez korekty, kwalifikacja kosztu i pełne wykluczenia w
manuskrypcie, results bez "mostly outside parametric knowledge",
lista depozytu 15 plików z hashami zgodnymi co do znaku, scorer na
ścieżce względnej działający z kopii depozytu, wrażliwość 64/80
wobec 32/80 odtwarzalna z plików fix, manifest 58/58 OK.
Niedomknięte: naprawy gold i sesji weszły tylko do EN, PL nadal ma
"część wzorca" bez liczby niezapisanej i "w świeżych sesjach" jako
fakt. Results nadal niesie niekwalifikowane "baselines 0", "part of
gold" bez liczby niezapisanej i rerun bez liczb, czyli te same wady,
które naprawiono w manuskrypcie, zostały w depozytowanym podsumowaniu.
Depozytowany night4-merge.py nadal ma twardą ścieżkę domową autorki
i czyta pliki a/b, których w depozycie nie ma, więc merge z depozytu
nie odtwarza plików all. FAIL: 4b, 5b, 7b, 9b. PASS: 1, 2, 3, 4a, 5a,
6, 7a, 8, 9a, 10. Push na tych bajtach nie przechodzi bramki zero FAIL.

## Ataki

### 1. Abstrakt, liczby rerunu i model - PASS

Cytat EN: "contaminated ranges rerun research 48, persona 48,
generic 16 and prose 0, model Muse Spark, no corrected 128 of 128
claimed".
Cytat PL: "skażone zakresy rerunowane research 48, persona 48,
generyczny 16 i proza 0, model Muse Spark, bez twierdzenia
poprawionego 128 na 128".
Dowód: asymetria 48/48/16/0 i nazwa modelu obecne w abstrakcie obu
wersji, obok 275 samo-raportowanych wywołań, wzorca zastępczego, 0
ludzkich osób etykietujących i 18/128 rekordów niepierwotnych.
Czytelnik samego abstraktu widzi skalę naprawy. Atak 2 z rundy 3
domknięty.

### 2. Rodzina 3 porównań bez korekty - PASS

Cytat EN: "paired difference interval about 43.5 to 64.3 percentage
points, best baseline chosen from a family of 3 comparisons without
correction".
Cytat PL: "najlepszy punkt odniesienia wybrany z rodziny 3 porównań
bez korekty".
Dowód: rodzina i brak korekty nazwane przy samym przedziale
sparowanym w obu wersjach, zgodnie z normą kroku 4 manuskryptu
"Report the inference unit, intervals and comparison family".
Przedział odtwarzalny z dyskordantnych 76 wobec 7, różnica 53,91 pp
przeliczona scorerem z kopii depozytu. Atak 1b z rundy 3 domknięty.

### 3. Koszt w manuskrypcie, kwalifikacja i wykluczenia - PASS

Cytat EN: "Research cost 275 tool calls, 2.48 per regex-strict
answer, against 0 recorded retrieval calls in baselines, by arm
definition" oraz "The call bill excludes reference retrieval, the
rerun, the audit, reference and pattern authoring, the null sessions
and scoring, time and tokens were not measured, and the 275 calls
are runner self-reports without logs".
Cytat PL: "wobec 0 zapisanych wywołań retrieval w punktach
odniesienia, z definicji ramienia" oraz "Rachunek wywołań wyłącza
wyszukiwanie wzorca, rerun, audyt, autorstwo wzorca i wzorców regex,
sesje null i ocenianie".
Dowód: pierwsze zdanie kosztu kwalifikowane w obu wersjach, zero
nazwane zerem zapisanych wywołań retrieval z definicji ramienia, nie
kosztem baseline. Wykluczenia obejmują sesje null, scorer i autorstwo
wzorców accept i reject jako pattern authoring. Atak 4b z rundy 3
domknięty w manuskrypcie, ale nie w results, patrz atak 4b niżej.

### 4a. Results bez mostly outside - PASS

Cytat z night4-results.md: "Main set of 128 fresh 2026 tasks fresh
2026, 4 arms of 128, 512 exchanges in total."
Dowód: grep "mostly outside" daje 0 trafień w results i w obu
manuskryptach, hash results 7eb98c63 zgodny z listą depozytu w obu
wersjach. Sformułowanie o wiedzy parametrycznej usunięte, nie tylko
złagodzone. Ta część ataku 8b z rundy 3 domknięta.

### 4b. Results nadal słabsze niż manuskrypt w tych samych miejscach - FAIL

Cytat z night4-results.md: "Research cost 275 tool calls, 2.48 per
strict answer, baselines 0" oraz "part of gold from primary snippets
after rate-limit responses, a question-assembly error repaired by
rerunning contaminated ranges" oraz "one model family".
Cytat PL z tego samego pliku: "Koszt research 275 tool calls, 2,48 na
odpowiedź strict, baseline 0" oraz "część gold ze snippetów primary
po odpowiedziach limitu zapytań, błąd składania pytań naprawiony
rerunem skażonych zakresów".
Dowód: depozytowane podsumowanie stoi samo w repozytorium i czyta
się bez manuskryptu. "baselines 0" bez kwalifikacji czyta się jako
koszt baseline zero, dokładnie wada naprawiona w manuskrypcie w
ataku 3. "part of gold" bez "count not recorded" ukrywa, czy chodzi
o 3 czy 40 rekordów, dokładnie wada z ataku 5b rundy 3. Rerun bez
liczb 48/48/16/0 ukrywa asymetrię, którą abstrakt już nazywa. Modelu
Muse Spark i rodziny 3 porównań w results też nie ma. Naprawy r3
objęły manuskrypt, nie objęły pliku wyników, który jest częścią
depozytu i pierwszym tekstem, jaki zobaczy czytelnik q0-experiment.

### 5a. Gold, liczba niezapisana w EN - PASS

Cytat EN: "part of the reference from primary source excerpts after
rate-limit responses, count not recorded in the reference file".
Dowód: night4-gold-all.jsonl ma 128 rekordów o polach accept, gold,
id, layer, reject, source_url i tier, bez pola fragmentu po limicie
zapyń, więc liczby faktycznie nie da się odtworzyć i tekst mówi to
wprost zamiast samego "part". Tiery przeliczone: primary 110,
secondary 10, official_data 6, secondary_copy_of_primary 1,
primary_plus_secondary_corroborated 1, zgodne z "18 of 128 reference
records not primary, 10 secondary, 6 official data and 2 other".

### 5b. Gold, PL bez liczby niezapisanej - FAIL

Cytat PL: "część wzorca z fragmentów źródeł pierwotnych po
odpowiedziach limitu zapytań i błąd składania pytań naprawiony
rerunem research 48, persona 48, generyczny 16 i proza 0 zadań w
świeżych sesjach".
Dowód: w zdaniu PL nie ma odpowiednika "count not recorded in the
reference file". Polski czytelnik dostaje samo "część", czyli stan
sprzed naprawy i dokładnie FAIL 5b z rundy 3. Parytet EN PL w tym
miejscu złamany, naprawa weszła tylko do jednej wersji.

### 6. Sesje zapisane jako osobne i zapieczętowane - PASS

Cytat EN: "task authors, answer sessions and scoring recorded as
separate sessions, reference answers recorded as sealed before answer
sessions" oraz "Session separation and sealed gold are coordinator
records without session identifiers in the data."
Cytat PL: "autorki zadań, sesje odpowiedzi i ocenianie zapisane jako
osobne sesje, odpowiedzi wzorcowe zapisane jako zapieczętowane przed
sesjami odpowiedzi".
Dowód: siła sformułowania osłabiona do zapisu koordynatorki w obu
wersjach, brak identyfikatorów sesji nazwany. Rekordy odpowiedzi
mają tylko pola id, answer i tool_calls, więc mocniejsze twierdzenie
nie miałoby oparcia w danych.

### 7a. Świeże sesje rerunu jako zapis w EN - PASS

Cytat EN: "a question-assembly error repaired by rerunning research
48, persona 48, generic 16 and prose 0 tasks in sessions recorded as
fresh".
Dowód: "recorded as fresh" osłabia świeżość do zapisu, spójnie z
brakiem identyfikatorów sesji w tym samym akapicie. Atak 7b z rundy 3
domknięty w EN.

### 7b. Świeże sesje rerunu jako fakt w PL - FAIL

Cytat PL: "błąd składania pytań naprawiony rerunem research 48,
persona 48, generyczny 16 i proza 0 zadań w świeżych sesjach.
Separacja sesji i zapieczętowany wzorzec to zapisy koordynatorki bez
identyfikatorów sesji w danych."
Dowód: PL nadal twierdzi świeżość sesji rerunu jako fakt, bez
"zapisanych jako świeże", w zdaniu tuż przed przyznaniem braku
identyfikatorów. To dokładnie FAIL 7b z rundy 3, naprawiony tylko w
EN. Razem z atakiem 5b pokazuje to, że naprawy r3 wchodziły do PL
niekompletnie, więc parytet semantyczny akapitu night4 nie trzyma,
mimo zgodności liczb.

### 8. Depozyt, lista 15 plików i hashe - PASS

Cytat EN: "Main-set sources, published beside this package under
q0-experiment/night4/, with SHA-256: night4-protocol.md 647f9fed...,
night4-results.md 7eb98c63..., night4-score.py c4240e22... .
night4-arm-prompts.md a9d479fb..., night4-merge.py cca8bc02...,
night4-ans-persona-fix.jsonl 7a1ad8c9..., night4-ans-generic-fix.jsonl
73d96c7f..., night4-ans-research-fix.jsonl e56b29ec..."
Dowód: lista ma 15 plików w obu wersjach, wszystkie 15 hashów
zgodnych co do znaku z plikami na dysku, w tym arm-prompts, merge i
trzy pliki fix. Pliki fix mają 48, 48 i 16 rekordów, identyfikatory
persona-fix równe research-fix, generic-fix podzbiorem research-fix,
wszystkie rekordy fix identyczne z odpowiednikami w plikach all.
Wrażliwość poza zakresami rerunu przeliczona z depozytu: research
64/80, generic 32/80, persona 28/80, prose 26/80, zgodne z tekstem.
Instrukcje ramion, zakresy rerunu i wrażliwość są teraz odtwarzalne,
czego brakowało w rundzie 3.

### 9a. Scorer na ścieżce względnej - PASS

Cytat z night4-score.py: "base=os.path.dirname(os.path.abspath(
__file__))+'/'".
Dowód: kopia samych 15 plików depozytu w /tmp/night4-deposit-test,
scorer uruchomiony z tej kopii odtwarza research 111/128, persona
40/128, prose 37/128, generic 42/128, Wilson research 0,7976 do
0,9154, najlepszy baseline generic, różnicę sparowaną 53,91 pp,
dyskordantne 76 wobec 7 i warstwy 47/48, 41/48, 11/16, 12/16.
Twarda ścieżka domowa ze scorera zniknęła, hash c4240e22 zgodny z
listą w obu manuskryptach.

### 9b. Merge z depozytu nie odtwarza plików all - FAIL

Cytat z night4-merge.py: "base='<home>/workspace/artykuly-
pauliny/research-first-article/'" oraz "for f in [f'night4-ans-
{arm}-a.jsonl',f'night4-ans-{arm}-b.jsonl',f'night4-ans-{arm}-
fix.jsonl']".
Dowód: depozytowany merge ma tę samą twardą ścieżkę domową, którą
naprawiono w scorerze, więc po sklonowaniu repozytorium w układzie
q0-experiment/night4/ merge czyta i pisze pod ścieżką autorki, nie w
depozycie. Uruchomiony z kopii w /tmp zignorował kopię i wykonał się
na oryginalnym katalogu, hashe plików all po przebiegu bez zmian.
Druga wada: wejścia a i b, z których merge buduje pliki all, nie ma
na liście 15 plików, są tylko pliki fix. Nawet po naprawie ścieżki
merge z samego depozytu dałby pliki all o 48, 48, 0 i 16 rekordach i
nadpisałby nimi pełne pliki, bo brak pliku jest połykany przez
"except FileNotFoundError: pass". Proweniencja plików all, w tym
nadpisanie odpowiedzi null przez fix, nadal nie jest odtwarzalna z
depozytu, mimo dopisania merge do listy. W depozycie nie ma też
README ani manifestu night4, hashe stoją tylko w manuskrypcie.

### 10. Manifest, hashe, emdash - PASS

Dowód: sha256sum -c MANIFEST.sha256 w github-package daje 58 na 58
OK, hashe EN 0984b1e3, PL 13b4a546 i manifestu 7a1eb5a7 zgodne z
briefem rundy. Emdash 0 w obu manuskryptach i w results, "mostly
outside" 0 we wszystkich trzech, liczby akapitu night4 i abstraktu
zgodne między EN i PL. Wady ataków 5b i 7b są semantyczne, nie
liczbowe, więc sam parytet liczb ich nie wykrywa.

## Naprawa minimalna przed nowym hashem

Dopisać do PL odpowiednik "count not recorded in the reference file"
przy fragmentach gold i osłabić "w świeżych sesjach" do "w sesjach
zapisanych jako świeże". Przenieść naprawy do night4-results.md w
obu językach: kwalifikacja "0 recorded retrieval calls, by arm
definition", "count not recorded" przy snippetach, liczby rerunu
48/48/16/0, nazwa modelu Muse Spark i rodzina 3 porównań bez
korekty. Merge dać ścieżkę względną jak scorer i albo dopisać pliki
a/b do depozytu, albo nazwać w tekście, że merge jest zapisem
proweniencji, a nie odtwarzalnym krokiem z depozytu, i usunąć
połykanie braku pliku. Potem nowe hashe PL, results i merge, nowy
manifest i świeży redteam na nowych bajtach, z parytetem semantycznym
EN PL sprawdzonym zdanie po zdaniu, nie tylko liczbami.
