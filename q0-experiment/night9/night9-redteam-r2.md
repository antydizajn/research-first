# Night9 redteam runda 2, niezalezny

Data: 2026-12-31 CET. Zakres dokladnych bajtow zweryfikowany sha256:
github-package/paper/manuscript.md ede9bbdc, manuscript-pl.md
7c98610c, github-package/MANIFEST.sha256 a2dbab63. Do tego
night9-protocol.md d198aec3, night9-results.md 18628c01,
night9-results-pl.md 00f505be, night9-results-raw.txt fe649188,
night9-runner-briefs.md d960d862, night9-score.py 2300deaa,
night9-q.jsonl ecbb72bc, night9-gold.jsonl 61ca5655,
night9-ans-rr.jsonl 560f19df, night9-ans-pr.jsonl b3731807,
night9-ans-r0.jsonl i night9-ans-p0.jsonl b71646f7, oraz
q0-experiment/README.md c0810e34 i README.pl.md c9d18530.
Poprzedni raport night9-redteam.md: FAIL 6/16, PASS 10/16.
Ta runda atakuje te same 16 punktow na nowych bajtach, ze
szczegolna weryfikacja napraw 5, 6, 12, 13, 14 i 15.

Werdykt calosci: PASS. Ataki wykonane 16/16, PASS 16/16,
FAIL 0/16. PASS calosci wymagal zera FAIL, warunek spelniony
w tym zakresie. To PASS o uczciwosci twierdzen na tych bajtach,
nie dowod efektu kolejnosci: sam wynik kolejnosci to 0,00 pp
przy suficie i podlodze, a granice dowodowosci nizej zostaja
granicami, tyle ze teraz nazwanymi wprost na kazdej powierzchni.

## 1. Liczby artykul kontra raw: PASS

Cytat: "RR scored 32 of 32 and PR scored 32 of 32, while R0 scored
0 of 32 and P0 scored 0 of 32" (manuscript.md:794).
Dowod: rerun `python3 night9-score.py` w tej rundzie daje rr
32/32 calls=32 chars=310, pr 32/32 calls=33 chars=303, r0 0/32,
p0 0/32, primary 0.00 pp, retrieval main 100.00 pp, order main
0.00 pp, interaction 0.00 pp, RR only 0, PR only 0, exit 0.
Identyczne z night9-results-raw.txt. Q, gold i kazde ramie po
32 wiersze N901 do N932, bez brakow i duplikatow.

## 2. Parytet EN i PL: PASS

Cytat: "each version carries equal weight" (manuscript.md, wstep).
Dowod: sekwencje liczbowe night9-results.md i night9-results-pl.md
identyczne, 247 liczb w kazdej po normalizacji przecinka.
Q0 README EN i PL po 100 liczb, sekwencje identyczne. Akapit
piatego sprawdzenia EN:794 i PL:791 ma identyczna sekwencje
26 liczb. Abstrakt EN:71 i PL:63 identyczna sekwencja 79 liczb.
Lista zrodel night9 EN:1549 i PL:1557 te same 12 plikow i hashe.

## 3. Falsyfikator, interpretacja: PASS

Cytat: "That is below the 10 pp falsifier declared in the protocol,
so the falsifier did not pass and the order claim stays unsupported
in this scope" (manuscript.md:794). PL:791 to samo.
Dowod: 0,00 pp ponizej 10 pp, wniosek ograniczony do zakresu,
zdanie "This check does not show that order never matters. It also
does not show that it does" blokuje nadinterpretacje w obie strony.
Timing deklaracji osobno w punkcie 15, juz bez slowa predeclared
w sensie zakotwiczonym.

## 4. Q0, 4 ramiona i status: PASS w parze EN i PL

Cytat EN: "Status: NOT frozen. Candidate only" oraz "4 arms, A to
D, candidate, not frozen" (q0-experiment/README.md:4, 28-29).
Cytat PL: "Status: NIE zamrozony. Tylko kandydat" oraz "4 ramiona,
A do D, kandydat, nie zamrozony" (README.pl.md:4, 28-29).
Dowod: obie wersje ramiona A, B, C, D, siatka 120 zadan, 4 ramiona,
3 przebiegi, razem 1440, arytmetyka zgodna. Dlugosci instrukcji
A 40, B 38, C 38, D 40, max/min 1,053 zgodne z 40/38. Nota korekty
jawnie wycofuje dawny opis 3 ramion i zamrozenia. Granica jak
w rundzie 1: zgodnosc wszystkich pieciu plikow Q0 wykracza poza
dokladne bajty tego zakresu, ten atak potwierdza pare README.

## 5. Gold, przeciek do runnerow, naprawa: PASS

Bylo FAIL: "Gold sealed in night9-gold.jsonl, runners see
night9-q.jsonl only" bez hasha, logu i identyfikatorow sesji.
Teraz cytat: "surrogate gold with sealing unprovable from the
files, because there is no seal hash, no access log and no runner
session identifier, so runners seeing questions only is a
coordinator record and a leak is neither proven nor excluded"
(manuscript.md:794). PL:791 to samo. Abstrakt EN:71: "gold sealing
and execution of the order rest on coordinator records without an
access log or session identifiers". Protokol: "There is no seal
hash, no access log and no runner session identifier in the data,
so that separation is unprovable from these files".
Dowod: grep nie znajduje juz twierdzenia o zapieczetowaniu jako
faktu w zakresie night9, tylko jego zaprzeczenie dowodowosci.
Plik pytan czysty: 32 wiersze tylko id i question. FAIL rundy 1
byl za niedowodliwosc twierdzenia, twierdzenie wycofane do zapisu
koordynatorki, naprawa kompletna na powierzchni artykulu,
protokolu i abstraktu, EN i PL.

## 6. Koszt, czas i tokeny, naprawa: PASS

Bylo FAIL: artykul podawal tylko wywolania, bez niezmierzonego
czasu i czesciowych tokenow, mimo kosztu wspolglownego.
Teraz cytat: "Time is unmeasured: elapsed seconds stand at 0 in
all 128 answer rows and no runner clock record survives in the
files. Tokens are an estimate over the answer field only,
characters divided by 4, so neither figure is total cost"
(manuscript.md:794). PL:791 to samo. Abstrakt EN:71 i PL:63:
czas niezmierzony, tokeny estymata pola odpowiedzi.
Dowod: 128/128 wierszy elapsed_seconds rowne 0, rerun scorera
secs=0 w kazdym ramieniu, chars RR 310 i PR 303, estymata 78
i 76 tokenow tylko pola answer. Wyniki EN i PL nazywaja czas
niezmierzonym i artefakty secs_per_correct wprost. Powierzchnia
artykulu nie jest juz wezsza niz protokol i wyniki.

## 7. Sufit i podloga: PASS

Cytat: "a ceiling in both retrieval arms against a floor in both
no-retrieval arms, which leaves no variance in which an order
effect could show" (manuscript.md:794).
Dowod: liczby z punktu 1, wariancja zerowa w obu parach ramion,
ograniczenie nazwane wprost, bez twierdzenia o braku efektu
kolejnosci w ogole.

## 8. Abstynencja jako konfund: PASS

Cytat: "it bundles retrieval access with an abstention instruction
against fresh facts, so it shows that search plus answering beat
abstaining here and does not estimate a general retrieval benefit
or a memory score under forced guessing" (manuscript.md:794).
Dowod: R0 i P0 wstrzymaly sie w 32/32 kazde, 64/64 porazek to
doslowne ABSTAIN. Konfund nazwany w artykule, abstrakcie
i wynikach, nie ukryty.

## 9. Jezyk wewnetrzny na powierzchni: PASS

Dowod grep na dokladnych bajtach: UNVERIFIED 0 i TODO 0
w manuskryptach EN i PL, protokole, wynikach EN i PL, scorerze
i README Q0 EN i PL. Slowo BLOCKED w manuskrypcie to zdefiniowany
termin mechanizmu bramki, nie metakomentarz o zrodlach.

## 10. Emdash: PASS

Dowod: znaki U+2014 i U+2013 po 0 w manuskryptach EN i PL,
protokole, wynikach EN i PL, scorerze i README Q0 EN i PL.
Myslniki to zwykly hyphen-minus.

## 11. Manifest, integralnosc: PASS

Dowod: `sha256sum -c MANIFEST.sha256` w github-package daje OK
dla 58/58 wpisow, exit 0, w tej rundzie. Wpisy paper/manuscript.md
ede9bbdc i paper/manuscript-pl.md 7c98610c zgodne z bajtami na
dysku i z sha podanymi w zadaniu. Sam manifest a2dbab63 zgodny
z zadaniem. Proweniencja night9 osobno w punkcie 12.

## 12. Proweniencja night9, naprawa: PASS

Bylo FAIL: ciag night9 wystepowal 0 razy w obu manuskryptach
i manifescie, liczb nie dalo sie przesledzic do surowych danych.
Teraz cytat: "Fifth-check sources, for publication beside this
package under q0-experiment/night9/, with SHA-256:" i lista
12 plikow z pelnymi hashami (manuscript.md:1549). PL:1557:
"Zrodla piatego sprawdzenia, do publikacji obok pakietu
w q0-experiment/night9/, SHA-256:" ta sama lista.
Dowod: wszystkie 12 cytowanych hashy przeliczone w tej rundzie
i zgodne z plikami na dysku, 12/12: protokol, wyniki EN i PL,
raw, briefy, q, gold, cztery pliki odpowiedzi i scorer.
Uczciwosc sformulowania: "for publication" i "do publikacji",
nie "published", bo plikow night9 w github-package i manifescie
nadal nie ma, grep night9 w MANIFEST.sha256 daje 0 i tak ma byc
przy manifescie 58/58. Czytelnik dostaje sciezke docelowa
i hashe do weryfikacji po publikacji, bez falszywego twierdzenia,
ze pliki juz sa w pakiecie. To naprawia proweniencje jako cytat,
publikacja plikow zostaje osobnym krokiem z receiptem.

## 13. Scorer, strict alias match, naprawa: PASS

Bylo FAIL: nazwa strict przy zawieraniu podlancucha, alias 4
przechodzil w odpowiedzi 40.
Teraz cytat kodu: `f" {norm(a)} " in f" {ans} "` (night9-score.py),
czyli dopasowanie na granicach tokenow. Cytat wynikow:
"Token-boundary alias-match results" oraz "The original scorer
matched an alias by substring containment and was misnamed strict"
(night9-results.md:7-9). PL to samo. Artykul EN:794 i PL:791
mowia to samo.
Dowod: sondy wykonane w tej rundzie logika scorera: 4 w 40 FAIL
dopasowania, 18 w 180 nie, 40 w 400 nie, India w Indian nie,
Carson w Carsonville nie, 260 w 2600 nie, a 4 w 4 tak i Wu
w Wu Yize tak. Rerun na tych samych danych daje te same liczby
32/32, 32/32, 0/32, 0/32. Nazwa, implementacja i historia bledu
zgodne na kazdej powierzchni.

## 14. Manipulacja kolejnoscia i tozsamosc ramion, naprawa: PASS

Bylo FAIL: brak artefaktow manipulacji i identyczne pliki R0 i P0
nieujawnione w artykule.
Teraz cytat: "order execution likewise unverifiable, because the
answer rows carry no criteria, ledger, draft, arm field or session
identifier and the R0 and P0 answer files are byte-identical, so
the two no-retrieval arms are indistinguishable in the data and a
copy of one file would give the same result" (manuscript.md:794).
PL:791 to samo. Protokol i abstrakt EN:71 i PL:63 mowia to samo
o zapisach koordynatorki bez identyfikatorow sesji.
Dowod: kazdy z 128 wierszy ma tylko id, answer, tool_calls,
elapsed_seconds i source_url, pliki R0 i P0 ten sam sha b71646f7.
Brak weryfikowalnosci ujawniony wprost zamiast twierdzenia, ze
kolejnosc wykonano. Naprawa kompletna jako wycofanie twierdzenia,
nie jako nowy dowod wykonania, i tak jest sformulowana.

## 15. Zamrozenie protokolu i predeklaracja, naprawa: PASS

Bylo FAIL: protokol deklarowal frozen i predeclared bez kotwicy,
wbrew normie artykulu.
Teraz cytat protokolu: "this protocol has no external anchor, no
recorded hash of its own bytes, and no recorded hash of the gold
or question files from before the data" oraz "Nothing below is
claimed as frozen or predeclared in the anchored sense".
Cytat artykulu: "The protocol has no external anchor and no
pre-data hash of its own bytes, the gold or the questions, so by
our own norm the timing of that declaration is an author
declaration, unprovable from the files, and we do not call it
predeclared in the anchored sense" (manuscript.md:794).
PL:791 to samo. Wyniki EN i PL: zadeklarowane nie znaczy
zakotwiczone. Abstrakt EN:71 i PL:63: protokol bez kotwicy
zewnetrznej.
Dowod: grep predeclared, frozen i sealed w zakresie night9 daje
tylko zaprzeczenia i korekte dawnej nazwy strict, zero twierdzen
o zamrozeniu. Falsyfikator 10 pp zostaje jako deklaracja
w protokole o niedowodliwym czasie i tak jest nazywany. Zgodne
z norma artykulu, ze data autorki nie jest kotwica.

## 16. Audyt semantyczny i kompletnosc danych: PASS

Cytat wynikow: audyt kazdej porazki i probki 16 sukcesow na ramie
z retrieval, zadania nieparzyste N901 do N931, bez poprawionego
wyniku dla calego zestawu z probki. Granice gold zastepczego,
0 ludzkich labellerek i jednej rodziny modelu podane w wynikach
i artykule EN:794 i PL:791.
Dowod: rerun scorera potwierdza mianowniki 32 na ramie i listy
porazek R0 i P0 N901 do N932, zgodne z abstynencja 64/64.

## Werdykt

PASS, 16/16 PASS i 0/16 FAIL na bajtach manuscript ede9bbdc,
manuscript-pl 7c98610c, MANIFEST a2dbab63, manifest 58/58 OK,
rerun night9-score.py zgodny z raw, parytet EN i PL zachowany,
Q0 4 ramiona A do D kandydat nie zamrozony w parze README.
Naprawy 5, 6, 12, 13, 14 i 15 zweryfikowane z cytatami powyzej:
kazda dawna luka jest teraz albo naprawiona w kodzie i nazwie
(punkt 13), albo wycofana do uczciwego zapisu koordynatorki
z nazwana niedowodliwoscia (punkty 5, 14, 15), albo dopisana
na powierzchnie artykulu i abstraktu (punkty 6 i 12).
Granica werdyktu: PASS nie dowodzi efektu kolejnosci, nie dowodzi
zapieczetowania gold, wykonania kolejnosci ani czasu deklaracji.
Dowodzi, ze tekst na tych bajtach juz tego nie twierdzi ponad
dowod. Publikacja plikow night9 pod q0-experiment/night9/ zostaje
krokiem osobnym, sformulowanie "for publication" jest uczciwe
tylko do czasu tej publikacji z receiptem.
