# Night9 redteam, niezależny

Data: 2026-12-31 CET. Zakres dokładnych bajtów zweryfikowany sha256:
manuscript.md a1e06051, manuscript-pl.md ce5d54f1, MANIFEST.sha256
b4add156, q0-experiment/README.md c0810e34, README.pl.md c9d18530.
Do tego night9-protocol.md 1b7ba485, night9-results.md 1f5a8fda,
night9-results-pl.md 3f71923a, night9-score.py c31ececb oraz surowe
night9-q.jsonl, night9-gold.jsonl i night9-ans-rr/pr/r0/p0.jsonl.
Uwaga o ścieżce: katalogu night9-q/gold w zakresie nie ma, pliki
leżą płasko jako night9-ans-*.jsonl, tak je atakowano.

Werdykt całości: FAIL. Ataki wykonane 16/16, PASS 10/16, FAIL 6/16.
PASS całości wymagał zera FAIL, warunek niespełniony.

## 1. Liczby artykuł kontra raw: PASS

Cytat: "RR scored 32 of 32 and PR scored 32 of 32, while R0 scored
0 of 32 and P0 scored 0 of 32" (manuscript.md:794) oraz "Order inside
retrieval, RR minus PR, was 0.00 percentage points" (tamże).
Dowód: ponowne uruchomienie `python3 night9-score.py` daje rr 32/32
calls=32 chars=310, pr 32/32 calls=33 chars=303, r0 0/32, p0 0/32,
primary 0.00 pp, retrieval main 100.00 pp, order main 0.00 pp,
interaction 0.00 pp, RR only 0, PR only 0. Identyczne z
night9-results-raw.txt i tabelą w night9-results.md. Identyfikatory
zadań kompletne: q, gold i każde ramię po 32 wiersze N901 do N932,
bez braków i duplikatów w kolejności.

## 2. Parytet EN i PL: PASS

Cytat: "each version carries equal weight. A difference between the
English and Polish texts is our defect to repair" (manuscript.md:7-8).
Dowód: sekwencje liczbowe night9-results.md i night9-results-pl.md
identyczne, 224 liczby w każdej, po normalizacji przecinka
dziesiętnego. Q0 README EN i PL po 100 liczb, sekwencje identyczne.
Akapit piątego sprawdzenia EN (manuscript.md:794) i PL
(manuscript-pl.md:791) ma tę samą sekwencję liczb, w tym 32, 0,00,
10, 100,00, 32 i 33 wywołań. Abstrakt EN:71 i PL:63 tak samo.
Zastrzeżenie powierzchni, nie parytetu twierdzeń: night9-results-pl.md
ma braki znaków diakrytycznych w liniach 74, 149, 177 i 178, na
przykład "probka 16 sukcesow" i "mianownik pilotazowy".

## 3. Falsyfikator, interpretacja: PASS

Cytat protokołu: "Below 10 percentage points, the order claim is
unsupported in this scope, whatever the package effect is"
(night9-protocol.md). Cytat artykułu: "That is below the predeclared
10 pp falsifier, so the falsifier did not pass and the order claim
stays unsupported in this scope" (manuscript.md:794).
Dowód: 0,00 pp jest poniżej 10 pp, wniosek ograniczony do zakresu,
a zdanie "This check does not show that order never matters. It also
does not show that it does" blokuje nadinterpretację w obie strony.
Timing predeklaracji atakowany osobno w punkcie 15.

## 4. Q0, zgodność 4 ramion i status: PASS w parze EN i PL

Cytat EN: "Status: NOT frozen. Candidate only" oraz "4 arms, A to
D, candidate, not frozen" (q0-experiment/README.md:4, 28-29).
Cytat PL: "Status: NIE zamrożony. Tylko kandydat"
(q0-experiment/README.pl.md:4).
Dowód: obie wersje opisują ramiona A, B, C i D, tę samą siatkę
120 zadań, 4 ramiona, 3 przebiegi, razem 1440, arytmetyka zgodna.
Długości instrukcji A 40, B 38, C 38, D 40, max/min 1,053 zgodne
z 40/38. Nota korekty jawnie wycofuje dawny opis 3 ramion i
zamrożenia. Granica: twierdzenie README o zgodności wszystkich
pięciu plików wykracza poza dokładne bajty tego zakresu, bo
PROTOCOL-v12 i benchmark-plan nie były w zakresie, więc ten atak
potwierdza parę README, nie piątkę plików.

## 5. Gold, przeciek do runnerów: FAIL

Cytat: "Gold sealed in night9-gold.jsonl, runners see
night9-q.jsonl only" (night9-protocol.md).
Dowód przeciw: w dokładnych bajtach nie ma hasha zapieczętowania
gold, logu dostępu, identyfikatorów sesji runnerów ani receiptu
separacji, więc szczelność jest deklaracją koordynatora, nie
dowodem. Plik pytań sam w sobie jest czysty: 32 wiersze tylko
z polami id i question, żadna odpowiedź gold nie występuje
w swoim pytaniu. Flagi wymagające wyjaśnienia, nie dowód
przecieku: source_url RR identyczny z gold w 13/32 zadań, PR
w 16/32, odpowiedzi RR i PR identyczne w 30/32, ich source_url
identyczne w 24/32. Ten sam silnik wyszukiwania mógł dać te same
wyniki, ale zakres nie pozwala odróżnić tego od wspólnego źródła
albo przecieku. FAIL za niedowodliwość twierdzenia o zapieczętowaniu,
nie za udowodniony przeciek.

## 6. Koszt, czas i tokeny: FAIL

Cytat protokołu: "Cost co-primary per arm: tool calls, elapsed
seconds reported by runner, answer characters, estimated tokens as
characters over 4 labelled estimate, cost per strict-correct answer".
Cytat wyników: "Time is therefore unmeasured" (night9-results.md).
Cytat artykułu: "The recorded cost was 32 tool calls in RR and 33
tool calls in PR" (manuscript.md:794).
Dowód: wszystkie 128 wierszy odpowiedzi ma elapsed_seconds równe 0,
brief wymagał czasu ramienia i zapisu startu i końca zegara, tego
zapisu w zakresie nie ma. Wyniki uczciwie nazywają czas
niezmierzonym i tokeny estymatą tylko pola answer, arytmetyka kosztu
na poprawną odpowiedź zgodna, RR 9,69 znaku i 2,42 tokena, PR 9,47
i 2,37. Ale artykuł w akapicie piątego sprawdzenia podaje tylko
wywołania i nie mówi, że czas jest niezmierzony, a tokeny częściowe,
mimo że protokół uczynił koszt współgłównym. Powierzchnia artykułu
jest więc węższa niż wyniki i protokół. FAIL.

## 7. Sufit i podłoga: PASS

Cytat: "Both retrieval arms hit the ceiling (32/32) and both
no-retrieval arms hit the floor (0/32), so this design, on these
tasks, cannot separate research order from prose order at all"
(night9-results.md). Artykuł powtarza: sufit wobec podłogi "leaves
no variance in which an order effect could show" (manuscript.md:794).
Dowód: liczby z punktu 1, wariancja zerowa w obu parach ramion,
ograniczenie nazwane wprost, bez twierdzenia o braku efektu
kolejności w ogóle.

## 8. Abstynencja jako konfund: PASS

Cytat: "The +100.00 pp retrieval main effect must not be read as a
pure retrieval effect size" oraz kontrast "bundles retrieval access
with an abstention instruction" (night9-results.md i
manuscript.md:794).
Dowód: R0 i P0 wstrzymały się w 32/32 każde, wszystkie 64 porażki
to dosłowne ABSTAIN, briefy ramion bez retrieval każą wstrzymywać
się przy niepewności. Artykuł i wyniki mówią wprost, że kontrast
pokazuje wyszukiwanie plus odpowiedź wobec abstynencji i nie
szacuje wyniku pamięci przy wymuszonym zgadywaniu ani ogólnej
korzyści z retrieval. Konfund nazwany, nie ukryty.

## 9. Język wewnętrzny na powierzchni: PASS

Dowód grep na dokładnych bajtach: UNVERIFIED 0, "według Pauliny" 0,
"according to Paulina" 0, "źródło deklarowane" 0, "data niepodana" 0,
TODO 0 i FIXME 0 w manuskryptach, README Q0, protokole i wynikach.
Słowo BLOCKED występuje w manuskrypcie EN 30 razy, ale jako
zdefiniowany termin mechanizmu: "The verdict is PASS, FAIL or
BLOCKED for an exact artefact hash" (manuscript.md:818), oraz jako
wyjście ramienia A w Q0. To termin przedmiotu artykułu, nie
metakomentarz o źródłach w głosie Pauliny. PASS w tym zakresie.

## 10. Emdash: PASS

Dowód: zliczanie znaków U+2014 i U+2013 daje 0 i 0 w każdym pliku
zakresu, w tym obu manuskryptach, obu README Q0, protokole,
wynikach EN i PL, scorerze, gold, pytaniach i czterech plikach
odpowiedzi. Myślniki w tekście to zwykły znak hyphen-minus.

## 11. Manifest, integralność: PASS

Dowód: `sha256sum -c MANIFEST.sha256` w github-package daje OK
dla 58/58 wpisów, exit 0. Wpisy manuscript.md a1e06051 i
manuscript-pl.md ce5d54f1 zgadzają się z bajtami na dysku i z sha
podanymi w zadaniu. Sam manifest ma sha b4add156, zgodne z zadaniem.
Proweniencja night9 atakowana osobno w punkcie 12.

## 12. Proweniencja night9 w artykule i pakiecie: FAIL

Cytat: referencje kończą się na "Third follow-up audit sources,
published beside this package under q0-experiment/night8/"
(manuscript.md, ostatnia linia).
Dowód grep: ciąg night9 występuje 0 razy w manuscript.md, 0 razy
w manuscript-pl.md i 0 razy w MANIFEST.sha256, tak samo ciąg q0
w manifeście 0 razy. Artykuł podaje liczby piątego sprawdzenia
w abstrakcie i w akapicie 794, ale nie cytuje żadnego pliku night9,
żadnego hasha protokołu, gold, odpowiedzi ani scorera, w przeciwieństwie
do źródeł night3, night4, night5, night7 i night8 wypisanych
z hashami. Czytelnik pakietu nie może prześledzić liczb night9 do
surowych danych. FAIL.

## 13. Scorer, strict alias match: FAIL

Cytat wyników: "Strict alias-match results" (night9-results.md).
Cytat kodu: `ok[r["id"]] = any(norm(a) and norm(a) in ans for a in aliases)`
(night9-score.py), czyli zawieranie podłańcucha po normalizacji,
nie równość aliasu.
Dowód uruchomienia tej logiki: alias 4 przechodzi w odpowiedzi 40,
18 w 180, 40 w 400, India w Indian, Carson w Carsonville, 260
w 2600. Gold zawiera krótkie aliasy, między innymi 4, 12, Wu i Fox.
W tych danych odpowiedzi są dokładne i audyt semantyczny nie
znalazł fałszywego pozytywu w próbce, więc liczby 32/32 stoją, ale
nazwa strict jest fałszywa wobec implementacji i scorer przepuściłby
błędne odpowiedzi liczbowe. FAIL nazwy i narzędzia, nie wyniku.

## 14. Manipulacja kolejnością i tożsamość ramion: FAIL

Cytat briefu RR: "first write criteria and what evidence would
settle it, then search". Cytat briefu PR: "draft fluent answer from
memory first, then search".
Dowód: każdy z 128 wierszy odpowiedzi ma tylko pola id, answer,
tool_calls, elapsed_seconds i source_url. Nie ma kryteriów, ledgera,
draftu, pola ramienia ani identyfikatora sesji, więc z surowych
danych nie da się zweryfikować, że kolejność research i prozy
rzeczywiście wykonano, ani że ramiona były osobnymi sesjami.
Pliki night9-ans-r0.jsonl i night9-ans-p0.jsonl są identyczne co
do bajta, ten sam sha b71646f7, więc dwa ramiona bez retrieval są
w danych nieodróżnialne i kopia jednego pliku dałaby ten sam
wynik. RR ma dokładnie 1 wywołanie na zadanie, PR 33 wywołań
z dwoma przy N924, w budżecie max 3, ale to nie dowodzi kolejności.
Artykuł nie ujawnia tego braku artefaktów manipulacji dla piątego
sprawdzenia. FAIL.

## 15. Zamrożenie protokołu i predeklaracja: FAIL

Cytat protokołu: "Design, frozen before runner data" oraz "Primary
falsifier: RR minus PR" z progiem 10 pp (night9-protocol.md).
Cytat normy artykułu: "Hash its exact bytes. Record that hash
before any data arrive. An outside anchor is required" oraz "A date
written by the author falls short of an anchor" (manuscript.md:112-116).
Dowód: protokół night9 nie zawiera hasha własnych bajtów, kotwicy
zewnętrznej, receiptu z czasem ani hasha gold i pytań. Jedyne hashe
w protokole to skróty łańcuchów myślenia 6197b82a, 9fc3188c,
1b1f04bf i 20934b22, które nie kotwiczą protokołu. Według własnej
normy artykułu predeklaracja falsyfikatora jest więc niedowodliwa
co do czasu, a artykuł nazywa ją predeclared bez tego zastrzeżenia.
FAIL.

## 16. Audyt semantyczny i kompletność danych: PASS

Cytat: "Audit summary: 64/64 failures BLEDNA (all abstentions),
32/32 sampled passes POPRAWNA" (night9-results.md).
Dowód parsowania tabel: tabela porażek 32 wiersze, gold zgodny
z night9-gold.jsonl w 32/32. Tabela próbki 16 zadań nieparzystych
N901 do N931, gold zgodny 16/16, odpowiedzi RR zgodne z surowym
plikiem 16/16, PR 16/16. Metoda, parzystość id jako reguła próbki
i brak skorygowanego wyniku dla całego zestawu z próbki nazwane
wprost. Granice gold zastępczego, 0 ludzkich labellerów i jednej
rodziny modelu podane w wynikach i artykule.

## Werdykt

FAIL, 10/16 PASS i 6/16 FAIL. Liczby, parytet, falsyfikator jako
interpretacja, sufit, podłoga i konfund abstynencji stoją. Padają:
dowodliwość zapieczętowania gold, koszt i czas na powierzchni
artykułu, proweniencja night9 w pakiecie, nazwa strict scorera,
weryfikowalność manipulacji kolejnością oraz zamrożenie protokołu
według własnej normy artykułu. Naprawa wymaga nowych bajtów
i świeżego redteamu na tych bajtach, nie dopisania PASS do tego
raportu.
