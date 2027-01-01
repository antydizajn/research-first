# Night4 redteam 2 - recenzent niezależny

Data: 2026-12-31 CET. Zakres: manuskrypty EN/PL w
github-package/paper (manuscript.md sha256 b34c9204..., manuscript-pl.md
675cdeb2..., zgodne z briefem), night4-results.md, night4-protocol.md,
night4-semantic-audit.md, night4-score.py, night4-ans-*-all.jsonl,
night4-gold-all.jsonl, plus pliki a/b/fix i night4-merge.py jako dowód
rerunu. Nic w atakowanych plikach nie edytowano.

Werdykt per atak: PASS znaczy twierdzenie przetrwało atak, FAIL znaczy
atak trafia i przed pushem trzeba naprawić albo zawęzić twierdzenie.
Werdykt całości: FAIL dla pakietu w obecnym stanie, przy czym kierunek
wyniku (research >> baseline na tych 128 zadaniach) jest odporny.
FAIL całości wynika z depozytu, audytu semantycznego i kosztu, nie
z kierunku różnicy.

## Tabela ataków

| # | Klasa | Atak | Werdykt |
|---|---|---|---|
| 1 | scorer | Odtwarzalność liczb | PASS |
| 2 | scorer asymetria | Audyt semantyczny jednostronny, wniosek o kierunku błędu | FAIL |
| 3 | scorer asymetria | Accept premiuje rozwlekłość i składniki poboczne | FAIL |
| 4 | scorer asymetria | Zgadnięcie z unknown liczone jak odpowiedź, reject bez zasięgu negacji | FAIL |
| 5 | gold jakość | Ujawnienie gold zastępczego | PASS |
| 6 | gold jakość | Tier gold i snippety bez mianownika | FAIL |
| 7 | gold jakość | Niespójność accept między tranżami | FAIL |
| 8 | skażenie sesji | Separacja sesji bez receiptów, wspólny workspace | FAIL |
| 9 | rerun null | Asymetria rerunu 48/48/16/0 i nadpisanie w merge | FAIL |
| 10 | rerun null | Wrażliwość kierunku na wyłączenie zakresów rerunu | PASS |
| 11 | koszt | tool_calls jako deklaracja bez logu | FAIL |
| 12 | koszt | Koszt niepełny: nulle, gold, audyt, tokeny, czas | FAIL |
| 13 | falsyfikator | Próg 10 pp wobec różnicy 53,91 pp | PASS |
| 14 | falsyfikator | Falsyfikator praktyczny bez kosztu i bez populacji | FAIL |
| 15 | depozyt | Night4 nie ma w github-package ani w źródłach manuskryptu | FAIL |
| 16 | parytet EN/PL | Liczby night4 w obu wersjach | PASS |
| 17 | gold jakość | "outside parametric knowledge" | FAIL |

## 1. Scorer odtwarzalny - PASS

Ponowne uruchomienie night4-score.py daje dokładnie night4-results-raw.txt:
research 111/128, persona 40/128, prose 37/128, generic 42/128,
diff 53,91 pp, research_only 76, baseline_only 7, warstwy research
47/48, 41/48, 11/16, 12/16. Hashe q-all 408e8db1... i gold-all
53700e09... zgodne z night4-results.md. Cytat: "strict target was
research 111 of 128, persona 40 of 128, prose 37 of 128 and generic
42 of 128" (manuscript.md:763-764). Liczby są prawdziwe jako wynik
tego scorera na tych plikach. Nic więcej z tego ataku nie wynika.

## 2. Audyt semantyczny jest jednostronny - FAIL

Audyt sprawdził wszystkie porażki research (17/17) i tylko próbkę
sukcesów baseline (20 ze 119), a porażek baseline nie sprawdził wcale.
Sam to przyznaje: "a porażek baseline nie audytowano"
(night4-semantic-audit.md:30). Mimo to wyciąga wniosek kierunkowy:
"Kierunek błędu wzmacnia, a nie osłabia, różnicę research minus
baseline z scriptu" (night4-semantic-audit.md:111). Ten wniosek nie
ma pokrycia, bo fałszywe FAIL baseline istnieją i są łatwe do
znalezienia w near-missach:

- generic T044: pytanie o liczbę mandatów PPSO, odpowiedź "31 of 57
  Legislative Assembly seats" - rdzeń poprawny, FAIL tylko za brak
  nazwy partii, która jest już w pytaniu (accept wymaga ppso).
- generic T046 i persona T046: "Awami League" - poprawna odpowiedź na
  pytanie "which party", FAIL za brak drugiego accept (barred/suspended),
  który pytanie samo podaje jako przesłankę.
- persona/generic T047, T063: poprawne "no one" / "none", FAIL za brak
  pobocznego accept (Pollard, Francis Halzen), o który pytanie nie pyta.
- prose T015, T016, T094, T096: poprawny rdzeń negacji, FAIL za formę
  ("No team won" zamiast wzorców z listy) albo brak składnika pobocznego.
- persona/prose/generic T096 i T127: rdzeń poprawny, FAIL za formę.

Manuskrypt powtarza audyt bez tego zastrzeżenia o porażkach baseline:
"a random sample of 20 baseline strict passes held 19 true passes and
1 borderline false pass" (manuscript.md:766-767). Czytelnik dostaje
17/17 po jednej stronie i 19/20 po drugiej i naturalnie wnioskuje
128/128 przeciw około 40, choć dokładna różnica semantyczna jest
niezmierzona, co audyt sam pisze w innym miejscu. Naprawa: audyt
wszystkich porażek baseline albo usunięcie wniosku kierunkowego
z audytu i dopisanie w manuskrypcie, że porażek baseline nie audytowano.

## 3. Accept premiuje rozwlekłość - FAIL

Strict znaczy: wszystkie accept trafione i żaden reject. Część accept
to składniki poboczne albo powtórzenie pytania (T044 nazwa partii,
T063 nazwisko laureata, T047 Pollard, T048 rok 2027). Research pisze
średnio 215,6 znaku i restate'uje pytanie z URL, generic 100,8 znaku,
persona 94,9. Dłuższa odpowiedź mechanicznie częściej trafia wszystkie
accept. To jest asymetria formatu, nie tylko języka: scorer nagradza
styl research (pełne zdanie plus źródło) i karze zwięzły styl baseline,
niezależnie od trafności rdzenia. Protokół nazywa to "strict target"
(night4-protocol.md:20-21), ale target w części zadań jest szerszy niż
pytanie. Cytat z protokołu: "strict target = all accept patterns match
and no reject pattern matches". Definicja jest uczciwa, interpretacja
jako "answered the asked target fact" już nie, bo część FAIL to
poprawne odpowiedzi na zadane pytanie bez dodatku.

## 4. Zgadnięcie liczone jak wiedza - FAIL

Wśród strict PASS baseline 28/40 persona, 32/37 prose i 27/42 generic
zawiera unknown, estimate, uncertain albo best guess. Przykład:
generic T001 "Unknown - best estimate: Carlos Alcaraz" to strict PASS.
Protokół kazał commitować najlepszą odpowiedź i nazywać unknowns, więc
to zgodne z designem, ale manuskryptowa narracja o wymyślaniu przeciw
znajdowaniu faktu zaciera, że baseline PASS to w większości trafione
zgadnięcia z jawną niepewnością, a research PASS to odpowiedzi ze
źródłem. Jedna miara strict miesza kalibrację z trafnością.
Odwrotna strona: reject nie zna zasięgu negacji. Research T029
"Susan Choi did not win" trafia reject i daje fałszywy FAIL, prose T053
poprawny Mark Thomson pada na reject "Fabiola Gianotti" wymienioną jako
poprzedniczkę. Scorer jest więc jednocześnie za miękki dla zgadnięć
i za twardy dla poprawnych zdań z negacją. Kierunku różnicy to nie
odwraca, ale "strict" jest nazwą na wyrost.

## 5. Ujawnienie gold zastępczego - PASS

Manuskrypt i wyniki mówią wprost: "surrogate gold, 0 human labellers,
one model family" (manuscript.md:773-774), protokół: "Human labellers
0, surrogate gold named" (night4-protocol.md:13). Nikt nie udaje
ludzkiej etykiety. Atak na ukrywanie nie trafia.

## 6. Tier gold bez mianownika - FAIL

W gold-all tier rozkłada się: primary 110/128, secondary 10,
official_data 6, secondary_copy_of_primary 1,
primary_plus_secondary_corroborated 1. Czyli 18/128 nie jest primary,
a tranża 6 (T081-T096) ma 7 secondary na 16. Manuskrypt pisze tylko
"part of gold from primary snippets after 429 responses"
(manuscript.md:774-775), bez liczby i bez rozróżnienia secondary.
"Part" może znaczyć 3 albo 40. Przykładowe secondary to słabe źródła:
T040 247newsbulletins.com, T091 wowpolska.pl, T094 mreast.eu,
T048 barchart.com. Gold z takich źródeł, bez niezależnej weryfikacji,
niesie ryzyko błędu w samym wzorcu, a audyt semantyczny z definicji
gold nie weryfikuje: "nie niezależną weryfikację gold w źródłach
zewnętrznych" (night4-semantic-audit.md:7-8). Naprawa: mianownik
18/128 i lista tierów w wynikach, albo weryfikacja secondary gold
w źródle primary przed pushem.

## 7. Niespójność accept między tranżami - FAIL

Średnia liczba accept na zadanie waha się od 1,0 (tranże 1 i 6) do
2,94 (tranża 8), reject od 1,0 do 3,0. Zadanie z jednym accept jest
łatwiejsze do strict niż zadanie z trzema, niezależnie od trudności
faktu. Autorzy tranż pisali gold i wzorce, więc trudność strict jest
częściowo stylem autora tranży. Research strict per tranża:
16, 15, 16, 16, 16, 11, 6, 15 na 16. Tranża 7 to 6/16, prawie
wyłącznie polski język odpowiedzi, nie gorsze fakty. Wynik zbiorczy
111/128 miesza więc jakość odpowiedzi, język sesji i styl wzorców.
Manuskrypt tego rozkładu nie pokazuje.

## 8. Separacja sesji bez receiptów - FAIL

Protokół twierdzi: "Authors, runners and scorer are separate sessions"
(night4-protocol.md:12-13), manuskrypt: "authors, runners and scorer
in separate sessions, gold sealed before runners" (manuscript.md:
761-762). W plikach danych nie ma żadnego identyfikatora sesji, modelu
ani transkryptu, nie ma hasha protokołu sprzed runnerów, nie ma dowodu
izolacji filesystemu. Runnerzy pracujący w tym samym workspace mogli
technicznie przeczytać night4-gold-all.jsonl. Nie twierdzę, że to
zrobili: research cytuje dokładny URL gold w 58/128 i tę samą domenę
w 82/128, co jest też oczekiwane przy niezależnym szukaniu źródła
primary. Twierdzę, że separacja jest deklaracją bez receiptu, w pracy,
której własna bramka wymaga receiptów. Dodatkowo styl odpowiedzi zmienia
się skokowo między tranżami (prose średnio 266 znaków w tranży 3,
52 w tranży 6; research polski w T081-T112: 28/32 z polskimi
markerami, poza tym blokiem 2/96), więc "sesja" nie jest jedną sesją
na ramię, tylko wieloma, a język sesji jest zmienną zakłócającą scorer.
Manuskrypt przypisuje fałszywe FAIL polskiej negacji i jednostkom, ale
nie mówi, że koncentrują się w dwóch tranżach jednej sesji research.

## 9. Rerun null asymetryczny - FAIL

Błąd składania pytań dał question=null w części przebiegów. Pliki
a/b/fix pokazują zakres naprawy: research nadpisane 48/128 odpowiedzi
(T049-T080, T113-T128), persona 48/128, generic 16/128 (T049-T064),
prose 0/128. night4-merge.py nadpisuje bez śladu w pliku all:
"rows[r['id']]=r  # fix overwrites nulls". Manuskrypt pisze:
"a question-assembly error repaired by rerunning the contaminated
ranges in fresh sessions" (manuscript.md:775-776), bez mianowników
i bez dowodu świeżości sesji. Zakresy rerunu nie są losowe: research
w zakresach rerunu ma 47/48 strict, w zakresach nigdy nie rerunowanych
64/80. Różnica research minus generic to 77,08 pp w zakresach rerunu
i 40,0 pp poza nimi. Rerunowane sesje odpowiadały po angielsku
(0/48 polskich markerów research w fix), więc rerun jednocześnie
naprawił nulle i usunął karę językową scorera. Porównanie ramion po
rerunie miesza więc naprawę błędu z lepszym dopasowaniem do scorera.
Prose, które nulli nie dostało, nie dostało też drugiej próby
w angielskiej sesji. To nie unieważnia kierunku (atak 10), ale
liczba 53,91 pp jest liczbą po asymetrycznej naprawie i tak powinna
być opisana, z mianownikami 48/48/16/0.

## 10. Kierunek odporny na rerun i na błędy scorera - PASS

Po wyłączeniu wszystkich zakresów dotkniętych rerunem zostaje 80 zadań:
research 64/80, generic 32/80, różnica 40,0 pp, sparowany przedział
Walda około 25,8 do 54,2 pp, discordant 39 przeciw 7. Żeby spaść
poniżej progu 10 pp na pełnych 128, trzeba by cofnąć netto 57 zadań
z przewagi 69. Żaden znaleziony mechanizm błędu (polskie FAIL research,
poboczne accept baseline, zgadnięcia baseline) nie ma takiej skali
i część działa przeciw research. Twierdzenie kierunkowe dla pakietu
retrieval plus instrukcja na tych zadaniach przetrwało.

## 11. Koszt jako deklaracja - FAIL

tool_calls research to liczby wpisane przez runnerów: 2 w 112/128
odpowiedzi, 3 w 13, 4 w 3, razem 275. Nie ma logu wywołań, więc
"count tool calls per task honestly" z szablonu ramienia jest prośbą,
nie pomiarem. Rozkład prawie stały 2 (search plus open) niezależnie
od trudności zadania wygląda jak wypełnianie schematu, nie rachunek.
Część cytowanych źródeł nie jest primary mimo instrukcji "open primary
source": en.wikipedia.org 2 razy, t.co, elderscrollsforum.org,
chillizet.pl, zero.pl, esports.net. Manuskrypt: "Research cost 275
tool calls, 2.48 per regex-strict answer, against 0 in baselines"
(manuscript.md:769-770). Baseline 0 jest z definicji instrukcji, nie
z pomiaru, a 2,48 zależy od mianownika regex, który audyt sam uznał
za zaniżony o 17. Przy mianowniku semantycznym byłoby około 2,15.
Liczba kosztu jest więc deklaracją runnerów podzieloną przez wadliwy
mianownik.

## 12. Koszt niepełny - FAIL

275 nie zawiera: 112 odpowiedzi null i ich sesji (48 research,
48 persona, 16 generic), sesji rerunu i ich bootu, pracy autorów gold
i wzorców accept/reject, audytu semantycznego, scorera, tokenów
kontekstu z wyników wyszukiwania, czasu. Protokół przyznaje: "Time/
tokens unavailable named, not invented" (night4-protocol.md:26), ale
manuskrypt w sekcji night4 tego przyznania nie powtarza, pisze tylko
rachunek wywołań. Wcześniejszy pilotaż w tym samym manuskrypcie ma
uczciwsze zastrzeżenie o boot overhead i niepoliczonym gold retrieval,
night4 go nie ma. Jednocześnie abstrakt trzyma C9 jako undecided
i "Cost is unmeasured too", więc sprzeczność jest wewnętrzna: koszt
night4 jest podany jak zmierzony, koszt jako twierdzenie jak
niezmierzony. Naprawa: nazwać 275 deklarowanymi wywołaniami finalnych
odpowiedzi research i dopisać listę niepoliczonych składników.

## 13. Falsyfikator liczbowy - PASS

Protokół: "research strict minus best baseline strict below 10
percentage points fails practical claim" (night4-protocol.md:27-28).
Wynik 53,91 pp, discordant 76 przeciw 7, sparowany przedział Walda
około 43,5 do 64,3 pp. Wybór najlepszego baseline po fakcie (generic
42 przeciw persona 40) działa przeciw twierdzeniu, więc jest
konserwatywny. Próg jest przekroczony z zapasem, którego nie zjada
żaden znaleziony błąd. Wyniki nie podają przedziału dla różnicy
sparowanej, tylko Wilson per ramię, choć protokół obiecywał paired
differences; to luka raportowa, nie ratunek dla falsyfikatora.

## 14. Falsyfikator praktyczny za wąski - FAIL

Próg 10 pp dotyczy samej trafności, bez kosztu, czasu i tokenów.
Pakiet mógłby przejść falsyfikator przy dowolnie drogim retrieval,
więc "practical claim" jest praktyczny tylko z nazwy. Zadania są
celowo dobrane w 8 tranżach domen, nie losowane z populacji, więc
przedział sparowany opisuje te zadania, nie świat. Manuskrypt zawęża
poprawnie: "This carries the retrieval-plus-instruction bundle on
fresh facts. It does not isolate word order and does not prove general
efficacy" (manuscript.md:776-777). Wyniki piszą mocniej: "PASS dla
pakietu retrieval plus instrukcja na świeżych faktach" bez kosztu.
Werdykt FAIL dotyczy słowa practical i braku progu kosztowego,
nie samego przekroczenia 10 pp.

## 15. Depozyt niekompletny - FAIL

github-package nie zawiera żadnych plików night4: brak protokołu,
pytań, gold, odpowiedzi, scorera, wyników i audytu. Manuskrypt cytuje
źródła nocne tylko do night3: "Night sources, published beside this
package in the repository under q0-experiment/night3/"
(manuscript.md:1531), bez hashy night4. Czytelnik pakietu nie może
odtworzyć 111/128 ani sprawdzić audytu. Protokół wymagał: "push only
after PASS zero FAIL on exact bytes, receipt live head verify"
(night4-protocol.md:31-32). W obecnym stanie push opublikowałby
twierdzenie bez danych. To najtwardszy FAIL tego redteamu, bo naprawa
jest mechaniczna: dołączyć pliki night4 z hashami albo usunąć liczby
z manuskryptu do czasu depozytu.

## 16. Parytet EN/PL - PASS

Sekcja night4 w obu wersjach niesie te same liczby: 128, 512, 111,
40, 37, 42, 17, 20, 19, 1, 275, 2,48, 53,91 i te same granice.
PL: "Różnica sparowana wobec najlepszego punktu odniesienia,
generycznego, to 53,91 punktu procentowego według regex"
(manuscript-pl.md:767-768). Różnicy znaczeniowej w tej sekcji nie
znalazłem. Zastrzeżenia z ataków 2, 9 i 12 dotyczą obu wersji tak samo.

## 17. "Outside parametric knowledge" - FAIL

Wyniki nazywają zadania "128 fresh 2026 tasks outside parametric
knowledge" (night4-results.md:19). Baseline bez retrieval trafia
42/128 strict, a część faktów była przewidywalna albo ogłoszona przed
2026: Bułgaria jako 21. członek strefy euro od 1 stycznia 2026,
prezydencje COP31, brak Rugby World Cup i letnich igrzysk w 2026.
Świeże nie znaczy spoza wiedzy parametrycznej i wynik baseline to
dowodzi. Manuskrypt pisze ostrożniej "128 fresh 2026 tasks" i to
sformułowanie powinno zastąpić wersję z wyników wszędzie.

## Co musi się stać przed pushem

1. Depozyt night4 w pakiecie z hashami: protokół, q, gold, odpowiedzi
   a/b/fix/all, scorer, merge, wyniki, audyt. Bez tego liczby z sekcji
   night4 nie mają pokrycia w pakiecie.
2. Audyt porażek baseline albo usunięcie wniosku o kierunku błędu
   scorera i dopisanie w manuskrypcie, że porażek baseline nie audytowano.
3. Mianowniki rerunu 48/48/16/0 i wrażliwość bez zakresów rerunu
   (64/80 przeciw 32/80) obok liczby 53,91 pp.
4. Mianownik tierów gold: 18/128 nie-primary, w tym 10 secondary.
5. Koszt nazwany deklaracją runnerów, z listą niepoliczonych składników
   i bez "against 0" jako pomiaru.
6. Usunięcie "outside parametric knowledge" z wyników.

Po tych naprawach twierdzenie, które zostaje, jest wąskie i prawdziwe:
na tych 128 zadaniach pakiet obowiązkowego retrieval z instrukcją
dał dużą przewagę nad trzema ramionami bez retrieval, przy gold
zastępczym, scorerze regex z znanymi błędami w obie strony i koszcie
zadeklarowanym, nie zmierzonym.
