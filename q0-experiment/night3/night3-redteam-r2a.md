# Night3 redteam runda 2, reviewer A

Data: 2026-12-31. Zakres: czy naprawy po poprzednim FAIL trzymają i czy
sekcja nocna ma jeszcze FAIL. Bez edycji pakietu.
Boot anchor podany w zadaniu:
5c8b814c80cc0d59bb649f810ba2357ba328fe68859a03c96fba9d3ceb18eb60.

Bajty zweryfikowane narzędziem przed atakiem:

- `github-package/paper/manuscript.md` sha256
  fc08839494bbae2155baed2efae20f17b473c178f70269a2131b9eba019dd156,
  zgodny z zadaniem i manifestem.
- `github-package/paper/manuscript-pl.md` sha256
  15feab36a6ef29beb08887ca56be81b8fc7309112e70a649869daebe2e2cbc82,
  zgodny z zadaniem i manifestem.
- `github-package/MANIFEST.sha256` sha256
  b1d85d42a51ff92a245715c5ad9747c675161653419cd5fc3603a5caeb461f7f,
  zgodny z zadaniem; `sha256sum -c` bez żadnej linii innej niż OK.

Konwencja: PASS znaczy, że naprawa trzyma na tych bajtach. FAIL znaczy,
że atak ląduje i tekst wymaga naprawy albo zawężenia. Numery linii EN,
chyba że zaznaczono PL.

## Werdykt ogólny: FAIL

Większość napraw trzyma w sekcji: sędzia semantyczny, 70/75, strict,
brak wspólnej miary, overhead, nagłówek i odmowy PL są teraz w tekście
i zgadzają się ze źródłami. Sekcja nadal pada na powierzchni i na
odtwarzalności: abstrakt zestawia 0,5781 z 16/16 bez zastrzeżenia
o braku wspólnej miary, otwarcie sekcji mówi, że trzecie sprawdzenie
rozdzieliło ramiona, źródła nocne są poza pakietem bez miejsca pobrania,
drugi test 40/40 z kosztami nie ma żadnego zahashowanego źródła,
a oceny 7,2 i 4,7 oraz 1000 stron zostały bez naprawy. Do tego jedna
nowa liczba jest fałszywa: połowa i połowa przy luce 9 + 5.

## Ataki na naprawy

### R1. Tożsamość bajtów i manifest: PASS

Wszystkie trzy hashe z zadania zgodne co do znaku z plikami na dysku,
manifest zawiera oba manuskrypty z tymi samymi hashami i przechodzi
`sha256sum -c` w całości.

### R2. Sędzia semantyczny przeliczenia 600: PASS

EN 650-652: "That recount was judged by 1 model from the same family
as the arms, with 0 human labellers, so it is a reading, not an
independent verdict." To jest dokładnie ograniczenie ze źródła
`night3-prose-recalc.md`. PL niesie to samo. 150/150 nie stoi już jako
niezależny fakt.

### R3. Liczba 70/75 bez pokrycia: PASS ujawnienia, FAIL arytmetyki połowy

EN 652-656 nazywa 70 of 75, brak deficytu w plikach wymian i 75/75
słowem kluczowym i znaczeniem. Zgadza się ze źródłem: błąd 14 to
9 fałszywych negatywów fali 1 plus 5 nieistniejących porażek fali 2.
Ale zdanie naprawcze samo wprowadza fałszywą liczbę: "Half of that
earlier gap was a scorer artefact and half was a number without
coverage in the data" (EN 654-656), PL "Połowa tamtej luki...
a połowa liczbą bez pokrycia" (PL 646-647). Luka to 14, składowe to
9 i 5. Żadna nie jest połową. W artykule o mianownikach to nie jest
ozdobnik, tylko błędny udział. Naprawa: "9 of the 14... and 5 of
the 14..." w obu wersjach.

### R4. Strict, podłoga zakresu, błędy fatalne: PASS

EN 737-739: strict 5/16, 6/16, 2/16 w kolejności persona, prose,
generic, podłoga zakresu 0,25 i błędy fatalne 11/16, 10/16, 14/16,
obok średnich 0,5469, 0,5781, 0,4219. Wszystko zgodne co do znaku
z `night3-pilot-results.md`. Średnia nie stoi już sama.

### R5. Research target 16/16 bez wspólnej miary: FAIL resztkowy

Naprawa w sekcji trzyma częściowo. EN 742-747: "answered the asked
target fact correctly in 16 of 16 tasks", brak pola Unknowns,
"the baseline means and the research count are not one common
measure". Słowo "in full" zniknęło i to jest zgodne z definicjami
target w `night3-pilot-tasks.jsonl`: I3 pyta o kraj, artystkę i tytuł,
nie o 516 punktów, G2 pyta tak/nie i czempiona, nie o finalistę.
Trzy resztki:

1. Kto policzył target po przebiegu, tekst nie mówi. Źródło
   `night3-research-arm.md` mówi wprost "Gold nieczytany, bez
   punktowania", a manuskrypt pisze "when scored after the run
   against the gold answers" (EN 743-744) bez nazwania sędziego,
   sesji ani pliku tego punktowania. Definicje target, które ratują
   I3 i G2, są tylko w JSONL, którego hasha manuskrypt nie cytuje.
   Czytelnik zahashowanych źródeł widzi gold z punktami i finalistą
   oraz odpowiedzi bez nich i nie odtworzy miary target.
2. Otwarcie sekcji cofa zastrzeżenie: "The third changed the task
   pool and separated the arms on fresh facts" (EN 631-632),
   PL "rozdzieliło ramiona na świeżych faktach" (PL 621).
   Rozdzielenie ramion to twierdzenie porównawcze, a porównania bez
   wspólnej miary, w różnych sesjach i z obowiązkowym retrieval
   tylko po jednej stronie nie było. Zastrzeżenie 130 linii dalej
   nie naprawia zdania otwierającego.
3. Zdanie końcowe dalej bezwarunkowe: "guessing without retrieval
   invented winners, titles, scores and exchange rates" (EN 758-760).
   Źródło ogranicza wymyślanie do warstw identity i number; warstwa
   missing baseline w większości trafiała, a strict success istnieje.
   Bez zakresu warstw zdanie jest szersze niż dowód.

### R6. Overhead i asymetria kosztu: PASS w sekcji

EN 747-752: 83 wywołania, 50 wyszukań, 33 źródła, 5,19 na odpowiedź
poprawną co do faktu docelowego, wyłączenie 1 wywołania rozruchu
i niepoliczone wyszukiwanie gold po stronie baseline, asymetria
w obie strony nazwana. Zgodne ze źródłem research arm. Mianownik
5,19 dziedziczy resztkę R5, bo poprawność target nie ma nazwanego
sędziego, ale sam rachunek kosztu jest teraz uczciwy.

### R7. Nagłówek i kolejność konkluzji: PASS

Nagłówek brzmi teraz "Three night checks, two ceilings and a pilot
below it" (EN 629), PL "Trzy sprawdzenia nocne, dwa sufity i pilotaż
pod nimi" (PL 618). Konkluzja o braku zmierzonej przewagi przed
trzecim sprawdzeniem zniknęła z sekcji; akapit o bramce przed
trzecim sprawdzeniem działa teraz jako przejście, nie jako werdykt
cofany akapit dalej.

### R8. Abstrakt: FAIL resztkowy

Liczby nocne weszły do abstraktu: pilotaż 16 zadań, 0,5781 poniżej
0,85, target 16/16, rachunek 83, wzorzec zastępczy, 0 ludzkich osób
etykietujących (EN 71, PL 63). Ale abstrakt zestawia je w jednym
zdaniu przez "while", bez zastrzeżenia, które sekcja uznaje za
konieczne: brak wspólnej miary. Czytelnik abstraktu dostaje
porównanie 0,5781 wobec 16/16, którego sekcja wprost odmawia.
Brakuje też strict 6/16 pod średnią i sędziego semantycznego przy
sufitach, a kalibracyjne 40/40 z abstraktu dalej sąsiaduje
z nocnym 40/40 drugiego testu, którego abstrakt nie nazywa, więc
mianowniki dalej da się pomylić. Naprawa abstraktu jest połowiczna:
liczby są, granice liczb nie.

### R9. Odmowy PL i parytet liczb: PASS

"Poprawne abstynencje" zniknęły; PL 638 mówi "poprawne odmowy
odpowiedzi", grep na "abstynenc" w PL daje 0 trafień. Sekwencja liczb
sekcji nocnej EN i PL jest identyczna, 119 liczb w każdej wersji,
w tej samej kolejności po zamianie przecinka dziesiętnego. Parytet
liczbowy i termin odmowy trzymają. Poza zakresem tej naprawy zostają
kalkowe "scorer", "retrieval", "tranże" i "uderzyły w sufit" w PL;
to FAIL rejestru z rundy 1, nie tej naprawy, i nadal stoi.

### R10. Hashe źródeł: PASS hashy, FAIL odtwarzalności

EN 1514 i PL 1519 cytują trzy źródła nocne z SHA-256 i wszystkie
trzy hashe zgadzają się z plikami w folderze roboczym co do znaku:
prose-recalc 0f39ec59, pilot-results eda182ec, research-arm
0e174ee4. Ale zdanie samo przyznaje "outside this package" i nie
podaje żadnego miejsca pobrania, ścieżki ani adresu. Hash bez
dostępu identyfikuje plik, którego czytelnik pakietu nie ma.
Cytowane są tylko trzy raporty MD: nie ma hashy JSONL z zadaniami,
odpowiedziami i definicjami target, nie ma protokołu bramki 0,85
i nie ma żadnego źródła drugiego testu. Linia stoi po bibliografii
i po linku powrotnym do README, czyli poza strukturą cytowania
artykułu. Identyfikacja naprawiona, odtwarzalność nie.

## Resztkowe FAIL sekcji nocnej spoza listy napraw

### R11. Drugi test 40/40 i koszty 48/43: FAIL, bez źródła

EN 669-688: 160 wymian, 40/40 w każdym ramieniu, 48 wywołań
narzędzi, 43 zdarzenia retrieval, 1,20 i 1,08 na poprawną odpowiedź
oraz znaki 542,93, 621,28, 688,63, 784,58. W trzech zahashowanych
źródłach nocnych tych liczb nie ma, poza jednym zdaniem pilotażu
o poprzednim 40/40. Nie twierdzę, że są fałszywe. Twierdzę, że
z cytowanych źródeł są nieodtwarzalne, a w pakiecie nie ma pliku
night. To samo dotyczy ocen z R13. Sekcja wyników bez źródła
w pakiecie to dokładnie luka, którą artykuł nazywa u innych.

### R12. "Te same 4 ramiona" i 64 wymiany: FAIL symetrii

EN 733-734: "each run in the same 4 arms, for 64 exchanges".
Źródło pilotażu mówi, że research w pilotażu nie był uruchamiany,
baseline pisała 1 sesja przed gold, a research poszedł później
w osobnej sesji z obowiązkowym minimum zapytań i źródeł oraz bez
pola Unknowns. Ograniczenia są nazwane dalej w akapicie i to jest
dobre, ale fraza o tych samych ramionach i suma 64 sugerują jeden
symetryczny przebieg, którego nie było. Warunki GO źródła dla
pełnych ramion, osobne sesje autora, ramion i sędziego oraz
przebudowa warstwy missing, nadal nie są nazwane.

### R13. Oceny 7,2 i 4,7 oraz 1000 stron: FAIL, bez naprawy

EN 700-714 bez zmian względem rundy 1. Oceny bez skali, rubryki,
mianownika i proweniencji kotwiczą czytelnika, choć tekst deklaruje,
że z nich nie argumentuje. "We did not read 1000 pages cover to
cover" zaprzecza liczbie, której pochodzenia artykuł nie nazywa,
i nie podaje żadnej policzalnej sumy linii obejrzanych wobec
wyciągniętych. Obie liczby łamią normę artykułu o liczbie bez
zestawu porównań. Wyciąć albo dać proweniencję i mianownik.

### R14. Zamrożenie bramki 0,85: FAIL receiptu

EN 740: "the 0.85 ceiling gate frozen in the protocol". Źródło
powołuje się na `night2-hard-protocol.md` sekcja 5, ale ani hash,
ani data zamrożenia, ani nazwa protokołu nie występują
w manuskrypcie, a protokół nie jest wśród zahashowanych źródeł.
Zamrożenie jest twierdzeniem bez receiptu w tym zestawie. Albo
zacytować protokół z hashem, albo pisać "gate stated in the
protocol" bez zamrożenia.

### R15. Koszt C9 wobec rachunku 83 w abstrakcie: FAIL zakresu

Abstrakt podaje rachunek 83 wywołań, a kilka zdań dalej "Cost claim
C9 stays undecided, with 0 cost receipts to sum from" (EN 71).
Zero dotyczy rejestrów bramki, zdanie tego zakresu nie niesie,
a wywołania narzędzi są dowodem kosztu w zwykłym języku. Czytelnik
abstraktu dostaje koszt zmierzony i zero dowodów kosztu w jednym
akapicie bez rozróżnienia zakresów.

## Co przetrwało

Bajty i manifest, sędzia semantyczny z tej samej rodziny, ujawnienie
70/75, strict z podłogą zakresu i błędami fatalnymi, brak wspólnej
miary nazwany w sekcji, overhead i asymetria kosztu, nagłówek trzech
sprawdzeń, odmowy PL, parytet 119 liczb EN/PL oraz hashe trzech
źródeł nocnych zgodne z plikami roboczymi. Naprawy są prawdziwe,
nie kosmetyczne. Padają powierzchnia abstraktu i otwarcia sekcji,
odtwarzalność z pakietu oraz liczby, których naprawa nie objęła.

## Minimalna naprawa przed PASS

1. Poprawić połowę i połowę na 9 z 14 i 5 z 14 w EN i PL.
2. Dodać do abstraktu brak wspólnej miary przy 0,5781 wobec 16/16,
   albo rozdzielić zdanie tak, żeby porównania nie sugerowało.
3. Zmienić otwarcie sekcji: trzecie sprawdzenie nie rozdzieliło
   ramion wspólną miarą; nazwać to, co faktycznie pokazało.
4. Nazwać sędziego punktowania target po przebiegu i zacytować
   z hashem plik zadań z definicjami target, albo zawęzić 16/16
   do zgodności odpowiedzi z gold przy nienazwanej mierze.
5. Dołączyć źródła nocne do pakietu i manifestu albo podać miejsce
   pobrania; objąć hashami JSONL, protokół 0,85 i źródło drugiego
   testu z kosztami 48/43 i znakami.
6. Wyciąć oceny 7,2 i 4,7 oraz 1000 albo dać im proweniencję,
   skalę i mianownik.
7. Zawęzić zero dowodów kosztu C9 do rejestrów bramki w samym
   zdaniu abstraktu i sekcji 6.
8. Zawęzić zdanie o wymyślaniu do warstw identity i number oraz
   frazę o tych samych 4 ramionach do faktycznego przebiegu.

Bez tych napraw werdykt na hashach fc088394 i 15feab36 to FAIL.
Pakietu nie edytowano.
