# Night3 redteam runda 3

Data: 2026-12-31. Zakres tylko: lista minimalna z
`night3-redteam-r2a.md`, punkty 1-8, oraz pytanie, czy sekcja nocna
z abstraktem ma FAIL liczbowy. Bez edycji pakietu.
Boot anchor podany w zadaniu:
5c8b814c80cc0d59bb649f810ba2357ba328fe68859a03c96fba9d3ceb18eb60.
Boot: BOOT_KERNEL_PASS, manifest zgodny z kotwicą.

Bajty zweryfikowane narzędziem przed atakiem:

- `github-package/paper/manuscript.md` sha256
  63e869cab4e08a19791165d0b67c90e384c32c18d31421e1873a2136056ff1c5,
  zgodny z zadaniem i manifestem.
- `github-package/paper/manuscript-pl.md` sha256
  78e4c3a62dd69f64470a8726ee0661f2194705e68f1ee6b52567c0be1e202de8,
  zgodny z zadaniem i manifestem.
- `github-package/MANIFEST.sha256` sha256
  627d51dc61d0a312a479090c194a5da9894fd80603f9d1c896bdf2538dd15e1f,
  zgodny z zadaniem; `sha256sum -c` w pakiecie: wszystkie wpisy OK,
  exit 0.

Konwencja: PASS znaczy, że punkt listy minimalnej trzyma na tych
bajtach. FAIL znaczy, że naprawa nie domyka punktu. Numery linii EN,
chyba że zaznaczono PL.

## Werdykt ogólny: FAIL

Sześć punktów trzyma, w tym punkt 5 warunkowo na push źródeł do
`q0-experiment/night3/`. Dwa punkty padają: oceny 7,2 i 4,7 oraz
1000 stron zostały w tekście bez proweniencji, skali i mianownika
(punkt 6), a polska wersja nadal pisze o trzecim sprawdzeniu
"każde w tych samych 4 ramionach" (punkt 8, PL 726-728), choć EN
naprawiono. Arytmetyka sekcji nocnej i abstraktu poza tymi liczbami
bez mianownika nie ma fałszywej liczby: rachunki i liczby źródłowe
zgadzają się co do znaku, a jedyny rozjazd parytetu EN/PL to
skutek punktu 8 i zapisu "dziewięć" słowem.

## Punkty listy minimalnej

### 1. Połowa i połowa na 9 z 14 i 5 z 14: PASS

EN 656-657: "Of that earlier gap of 14, 9 were a scorer artefact
and 5 were a number without coverage in the data." PL 648-649:
"Z tamtej luki 14 dziewięć było artefaktem programu oceniającego,
a 5 liczbą bez pokrycia w danych." 9 + 5 = 14, zgodne ze źródłem
`night3-prose-recalc.md` (błąd 14 to 9 fałszywych negatywów fali 1
plus 5 nieistniejących porażek fali 2). Grep na "Half of" i
"Połowa" w obu manuskryptach: 0 trafień w tym miejscu.

### 2. Abstrakt, brak wspólnej miary przy 0,5781 wobec 16/16: PASS

EN 71 i PL 63 zestawiają 0,5781 z 16/16 w jednym zdaniu, ale to
samo zdanie niesie teraz zastrzeżenie: "with surrogate gold,
0 human labellers, and no common measure between the baseline mean
and the research count", PL "przy wzorcu zastępczym, 0 ludzkich
osób etykietujących i bez wspólnej miary między średnią punktu
odniesienia a rachunkiem research". Porównanie, którego sekcja
odmawia, nie stoi już w abstrakcie bez granicy.

### 3. Otwarcie sekcji, trzecie sprawdzenie nie rozdzieliło ramion: PASS

EN 631-634: "The first two separated nothing. The third changed
the task pool to fresh facts, where the baseline fell below the
ceiling gate and the research arm answered its target facts, on
measures that are not one common measure." PL 620-624 niesie to
samo. Zdanie nazywa to, co faktycznie pokazano: punkt odniesienia
pod bramką sufitu i odpowiedzi research na fakty docelowe, na
miarach bez wspólnej miary. Twierdzenia o rozdzieleniu ramion
wspólną miarą w otwarciu nie ma.

### 4. Sędzia punktowania target i hash pliku zadań: PASS

EN 745-748: research odpowiedziało na pytany fakt docelowy
w 16 z 16 zadań, "when scored after the run against the gold
answers by the coordinating session, 1 model from the same family,
with the target definitions in the task file cited at the end of
this article". PL 739-742 niesie to samo. Plik zadań jest cytowany
na końcu z hashem: `night3-pilot-tasks.jsonl`
8fd188c86d5f2643d262822f9a655f2d3d1edf843096a72b65b0f1dfd1066286
(EN 1519, PL 1523), zgodnym co do znaku z plikiem roboczym.
Definicje `target_description` w tym JSONL pokrywają to, co
16/16 liczy, w tym I3 bez 516 punktów i G2 bez finalisty, a
odpowiedzi research w cytowanym `night3-research-arm.jsonl`
zgadzają się z tymi definicjami we wszystkich 16 zadaniach.
Czytelnik może punktowanie odtworzyć z zahashowanych zadań,
odpowiedzi i gold.

### 5. Źródła nocne, miejsce pobrania i hashe: PASS warunkowy na push

EN 1519 i PL 1523 podają miejsce: źródła nocne publikowane obok
pakietu w repozytorium pod `q0-experiment/night3/`, z SHA-256
dziesięciu plików. Wszystkie dziesięć hashy zgadza się co do
znaku z plikami roboczymi w folderze artykułu:

- `night3-prose-recalc.md` 0f39ec59, `night3-pilot-results.md`
  eda182ec, `night3-research-arm.md` 0e174ee4;
- JSONL: `night3-pilot-tasks.jsonl` 8fd188c8,
  `night3-pilot-answers.jsonl` a26ec6bd,
  `night3-research-arm.jsonl` 885c9000;
- protokół bramki 0,85: `night2-hard-protocol.md` 0b3a1ca9,
  bramka 0,85 w linii 183 źródła;
- drugi test z kosztami: `night2-hard-results.md` 3487ba7d,
  `night2b-hard-results.md` c35d136f (40/40 w każdym ramieniu,
  48 wywołań, 43 zdarzenia retrieval, znaki 542,93, 621,28,
  688,63, 784,58 w linii 53-56 źródła),
  `night2-cost-retrieval-audit.md` 8b7563ee.

Warunek jest twardy: w samym `github-package/` tych plików nie ma
i manifest ich nie obejmuje. PASS trzyma tylko, jeśli push faktycznie
wniesie do `q0-experiment/night3/` dokładnie te dziesięć plików
o tych hashach. Push bez nich albo z innymi bajtami cofa punkt 5
do FAIL bez nowej rundy.

### 6. Oceny 7,2 i 4,7 oraz 1000 stron: FAIL

Liczby zostały w tekście. EN 709-714 i PL 703-707 drukują 7,2
i 4,7, a EN 717 i PL 710 drukują 1000 stron. Naprawa miała dwie
drogi: wyciąć albo dać proweniencję, skalę i mianownik. Tekst
robi trzecią rzecz, tę samą co przed rundą 2: nazywa brak.
"Nie wiemy, kto oceniał, na jakiej skali i według jakiej rubryki"
to jawny brak proweniencji i skali, nie proweniencja i skala.
"Bez mianownika luka między ocenami nic nie znaczy" to jawny brak
mianownika, nie mianownik. Przy 1000 stronach pochodzenia liczby
nadal nie ma, a policzalnej sumy linii obejrzanych wobec
wyciągniętych tekst nie podaje, tylko mówi, że liczono je
w zapisach tranż. Deklaracja, że z ocen nie argumentuje, stała
już w bajtach rundy 2 i nie zamknęła punktu wtedy, więc nie
zamyka go teraz. Liczby bez skali i mianownika dalej kotwiczą
czytelnika w artykule, którego norma tego zabrania. Wyciąć obie
oceny i 1000, albo dać proweniencję, skalę i mianownik.

### 7. Zero dowodów kosztu C9 zawężone do rejestrów bramki: PASS

Abstrakt EN 71: "Cost claim C9 stays undecided, with 0 cost
receipts in the gate registers to sum from", PL 63: "przy
0 dowodach kosztu w rejestrach bramki do sumowania". Zakres jest
w samym zdaniu abstraktu, obok rachunku 83 wywołań. Sekcja 6
EN 1076-1082 i PL 1061-1068 podaje zakres wprost przed zerem:
trzy rejestry bramki JSONL w pakiecie, 45, 13 i 10 wpisów, razem
68, żaden z dowodem kosztu pieniężnego, tokenowego ani wywołań
narzędzi, mianownik okazji niezdefiniowany, dopiero potem zero
dowodów do sumowania. 45 + 13 + 10 = 68.

### 8. Wymyślanie zawężone i fraza o tych samych 4 ramionach: FAIL

Pierwsza połowa punktu trzyma w obu wersjach. EN 763-765:
"guessing without retrieval in the identity and number layers
invented winners, titles, scores and exchange rates", PL 757-758
to samo zawężenie do warstw tożsamości i liczby. Zgadza się ze
źródłem pilotażu, gdzie warstwy identity i number miały zero
strict success, a warstwa missing w większości trafiała.

Druga połowa trzyma tylko w EN. EN 733-736 pisze teraz faktyczny
przebieg: 16 zadań "run in 3 baseline arms in 1 session and then
in a research arm in a separate session, for 64 exchanges in
total". PL 726-728 pisze nadal starą frazę: "Trzymało 16 świeżych
zadań o faktach z 2026 roku spoza pamięci modelu, każde w tych
samych 4 ramionach, razem 64 wymiany." To jest dokładnie fraza,
którą punkt 8 kazał zawęzić do faktycznego przebiegu: baseline
pisała 1 sesja przed gold, research poszedł później w osobnej
sesji z obowiązkowym wyszukiwaniem i bez pola niepewności.
Późniejsze zdania PL 737 i PL 752 te ograniczenia nazywają, ale
fraza o tych samych ramionach w zdaniu otwierającym akapit
została i sugeruje jeden symetryczny przebieg, którego nie było.
Naprawa: PL ma nieść ten sam przebieg co EN 733-736.

## FAIL liczbowy sekcji nocnej i abstraktu

Poza punktem 6 fałszywej liczby nie znalazłam. Sprawdzone
narzędziem i wobec zahashowanych źródeł:

- Pierwszy test: 75 zadań w 4 ramionach to 300 wymian na falę,
  150 na ramię przez 2 fale, 600 razem; 150/150 w każdym ramieniu
  po przeliczeniu semantycznym; luka 14 to 9 plus 5, deficyt
  70/75 to 5 nieistniejących porażek. Zgodne z
  `night3-prose-recalc.md`.
- Drugi test: 40 zadań w 4 ramionach to 160 wymian, 40/40
  w każdym ramieniu, różnice parami 0,0 punktu procentowego;
  48 wywołań i 43 zdarzenia retrieval na 40 wymian to 1,20
  i 1,08 na poprawną odpowiedź (43/40 = 1,075, zaokrąglenie
  poprawne); znaki na poprawną odpowiedź 542,93, 621,28, 688,63,
  784,58 zgodne co do znaku z `night2b-hard-results.md`.
- Pilotaż: średnie 0,5469, 0,5781, 0,4219, strict 5/16, 6/16,
  2/16, podłoga zakresu 0,25, błędy fatalne 11/16, 10/16, 14/16
  zgodne co do znaku z `night3-pilot-results.md`; najlepszy
  baseline 0,5781 jest poniżej bramki 0,85 z protokołu.
- Research: 83 wywołania to 50 wyszukań plus 33 otwarte źródła,
  83/16 = 5,1875, drukowane 5,19 poprawnie; wyłączenie 1 wywołania
  rozruchu zgodne ze źródłem; 16 zadań w 4 ramionach to 64 wymiany.
- Abstrakt: sekwencja liczb EN i PL identyczna, 60 liczb w każdej
  wersji, w tej samej kolejności po zamianie przecinka
  dziesiętnego; liczby nocne abstraktu zgadzają się z sekcją,
  w tym kalibracyjne 40/40 czterech ramion w pierwszej puli
  i jednego ramienia w drugiej puli z EN 625.
- Parytet sekcji nocnej: EN niesie 124 liczby zapisane cyframi,
  PL 122. Różnica to dokładnie dwie pozycje: PL zapisuje
  "dziewięć" słowem zamiast 9 w punkcie 1 oraz PL nie niesie
  "1 sesji" z EN 734, bo zdanie PL 726-728 to niepoprawiona fraza
  z punktu 8. Poza tym sekwencje liczb sekcji są zgodne.

FAIL liczbowy więc stoi, ale wąski: oceny 7,2 i 4,7 bez skali,
rubryki, proweniencji i mianownika oraz 1000 stron bez
pochodzenia i policzalnego mianownika (punkt 6). Żadna inna
liczba sekcji nocnej ani abstraktu nie jest fałszywa na tych
bajtach i w tych źródłach.

## Co przetrwało

Punkty 1, 2, 3, 4 i 7 trzymają w obu wersjach językowych. Punkt 5
trzyma warunkowo na push dziesięciu zahashowanych plików do
`q0-experiment/night3/`. Arytmetyka i liczby źródłowe sekcji
nocnej oraz abstraktu trzymają poza liczbami z punktu 6.

## Minimalna naprawa przed PASS

1. Wyciąć oceny 7,2 i 4,7 oraz 1000 stron z EN i PL, albo dać im
   proweniencję, skalę i mianownik, a przy lekturze policzalną
   sumę linii obejrzanych wobec wyciągniętych.
2. Przepisać PL 726-728 na faktyczny przebieg z EN 733-736:
   3 ramiona bez retrieval w 1 sesji, potem ramię research
   w osobnej sesji, razem 64 wymiany; usunąć "każde w tych
   samych 4 ramionach" z opisu trzeciego sprawdzenia.
3. W pushu wnieść do `q0-experiment/night3/` dokładnie dziesięć
   plików cytowanych w EN 1519 i PL 1523, o hashach zgodnych
   z cytowaniem; inaczej punkt 5 wraca do FAIL.

Bez napraw 1 i 2 werdykt na hashach 63e869ca i 78e4c3a6 to FAIL.
Pakietu nie edytowano.
