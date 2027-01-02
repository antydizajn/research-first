# Protokół Q0 v13 dla projektu z sekcji 13, kandydat, niezamrożony

Autorki: Paulina Janowska i Gniewka (agentka AI, współautorka).
Status: protokół kandydujący do potwierdzającego przebiegu
kolejności zdefiniowanego w sekcji 13 manuskryptu
(`github-package/paper/manuscript-pl.md`, sekcja 13). Nic w tym
pliku nie jest zamrożone, nie istnieją pod nim dane potwierdzające
i nie uprawnia on dziś do żadnego twierdzenia o skuteczności,
kontroli ani koszcie. Każda granica liczbowa, którą sekcja 13
zostawia otwartą, jest oznaczona **[PROPOZYCJA NIEZAMROŻONA]** tam,
gdzie występuje. Zamrożenie znaczy checklistę z sekcji 10
domkniętą, zahashowaną i potwierdzoną poza tym folderem przed
pierwszym przebiegiem potwierdzającym. Sekcja 9 manuskryptu używała nazwy v13 dla projektu naprawy mocy;
ten plik jest tylko kandydatem z sekcji 13.

Relacja do wcześniejszych projektów, nazwana, żeby liczby się nie
mieszały. To v13 idzie za estymandą sekcji 13: 2 ramiona,
research-first wobec prose-first, równe pobieranie źródeł. Projekt
naprawy mocy z `../POWER-REPAIR-PL.md` to inny kandydat (ramiona
A, B i D, 200 zadań w 4 skalibrowanych kategoriach, 1 kontrast
potwierdzający A minus B, moc minimalna 0,808 w jego
4 scenariuszach). Oba projekty odpowiadają na inne pytania, ich
liczebności nie są wymienne, a decyzja o zamrożeniu musi wybrać
jeden projekt i nazwać drugi odroczonym. Wymóg symulacji BCa podany
w sekcji 9 należy do kandydata naprawy mocy; ten protokół używa
dokładnego wyliczenia i Monte Carlo, nie zawiera symulacji BCa i nie
dziedziczy tego wymogu, a zamrożenie wybierające projekt naprawy
mocy nadal go winno. PROTOCOL-v12 zostaje
poprzednim kandydatem; jego podłoga planistyczna 0,024 do 0,0345
mocy minimalnej to defekt, który oba projekty naprawiają, w innych
populacjach.

## 1. Estymanda (sekcja 13)

Przebieg potwierdzający testuje tylko kolejność. Estymanda to
sparowana różnica proporcji poprawnych odpowiedzi, research-first
minus prose-first, na sparowanych zadaniach wylosowanych z
zamrożonej puli pytań faktycznych wymagających źródła
zewnętrznego, przy czym plik puli i jego hash są nazwane w
protokole przed losowaniem.

| Element | Zamrażane przy freeze, nazwane tutaj |
|---|---|
| Populacja | Zadania z zamrożonego pliku puli, hash zapisany przed losowaniem; zadania rezerwowe losowane w tej samej operacji, w z góry ustalonej kolejności |
| Ramiona | Research-first: pobieranie źródeł, potem szkic. Prose-first: szkic, potem to samo pobieranie źródeł, potem rewizja |
| Trzymane równo | Tekst instrukcji poza kolejnością, dostęp do pobierania źródeł, budżet wywołań narzędzi, budżet czasu, model, wersja modelu, temperatura, migawka korpusu pobierania nazwana datą i hashem |
| Jednostka | Jedno zadanie, uruchomione w obu ramionach; n liczy kompletne pary |
| Wynik | Binarna poprawność wobec pakietu źródeł gold złożonego i zamrożonego, zanim którekolwiek ramię ruszy; graniczne liczy się jako niepoprawne w analizie głównej |
| Podsumowanie | Sparowana różnica proporcji z przedziałem hybrydowym Newcombe'a dla różnicy sparowanej, alfa 0,05 dwustronnie, przedział 95 procent |
| Zbiór analizy | Główna według wylosowanego ramienia niezależnie od zgodności z procedurą; per-protocol drugorzędna |

Estymanda jest więc efektem kolejności przy równym budżecie, nie
efektem pakietu pobieranie plus instrukcja i nie efektem
egzekwowania. Ramię generyczne, jeśli uruchomione, jest
eksploracyjne i nie niesie etykiety kolejności. Interceptor jest
testowany osobno jako bramka (sekcja 8). Kolejność ramion w parze
jest losowana, sesje są świeże, bez wspólnej pamięci, i żadne
ramię nie widzi odpowiedzi drugiego, pakietu gold ani rubryki
oceniania.

Zgodność z procedurą jest definiowana przed przebiegiem
**[PROPOZYCJA NIEZAMROŻONA]**: research-first jest zgodne, gdy
kwalifikujące potwierdzenie pobrania poprzedza pierwszy token
szkicu; prose-first jest zgodne, gdy kompletny szkic istnieje
przed pierwszym wywołaniem pobrania, a po pobraniu następuje
rewizja. Pary niezgodne zostają w analizie głównej, są liczone i
raportowane per ramię; analiza per-protocol je wyklucza i jest
nazywana drugorzędną wszędzie, gdzie występuje.

## 2. Zaślepienie i ocenianie

Przed ocenianiem odpowiedzi są ogołocone z adresów URL, cytatów,
list źródeł, śladów narzędzi i potwierdzeń oraz każdego
formatowania, które oznacza ramię, dostają ślepe identyfikatory i
są tasowane. Każda oceniająca widzi tylko zadanie, ogołoconą
odpowiedź, zamrożoną rubrykę i zamrożony pakiet źródeł gold.
Poprawność jest sądzona wobec tego pakietu, nie wobec wiedzy
oceniającej i nie wobec źródeł pobranych przez którekolwiek
ramię; obecność cytatu nie jest częścią sądu o poprawności.

Każdy rekord dostaje dokładnie 2 niezależne oceniające. Bramką
zgodności jest nominalna alfa Krippendorffa po wszystkich ocenach,
raportowana z 95-procentowym przedziałem ufności z bootstrapu
klastrowanego po zadaniach, bo rekordy obu ramion jednego zadania
nie są niezależne. Surowa zgodność, marginesy klas i prevalencja
ocen poprawnych są raportowane obok alfy; bez marginesów słabej
rubryki nie da się odróżnić od paradoksu prevalencji. Kappa Cohena
może być raportowana tylko opisowo, z nazwaną populacją par,
i nigdy jako bramka.

Konsekwencje per przedział, ustalone przed danymi: alfa co
najmniej 0,800 przechodzi bramkę dla twierdzenia głównego. Alfa
od 0,667 do poniżej 0,800 degraduje twierdzenie główne do
wstępnego, nazwanego wstępnym w tytule raportu, abstrakcie
i zdaniu etykiety, a etykieta PASS, FAIL albo NIEROZSTRZYGNIĘTE
niesie tę degradację wszędzie, gdzie się pojawia. Alfa poniżej
0,667 oblewa pomiar: etykietowanie staje, oceniające przechodzą
doszkalanie i wszystkie rekordy są etykietowane ponownie, żaden
rekord nie jest usuwany za niezgodność. Co najwyżej 2 cykle
doszkalania i ponownego etykietowania; jeśli alfa nadal jest
poniżej 0,667 po drugim cyklu, przebieg jest raportowany jako
nieudany pomiar i żadne twierdzenie o poprawności z niego nie
powstaje. Rekord jest poprawny, gdy obie oceniające oznaczą go
jako poprawny, albo gdy trzecia adjudykatorka, widząc tę samą
ogołoconą odpowiedź i pakiet, rozstrzygnie podział jako poprawny
po poznaniu wyniku bramki. Adjudykacja nigdy nie wraca do alfy:
alfa jest liczona tylko na dwóch niezależnych ocenach.

Progi 0,800 i 0,667 są konwencją Krippendorffa, nie prawem
natury. Przyjmujemy je, bo kosztem fałszywego twierdzenia
o poprawności jest tu opublikowane twierdzenie o własnej normie
autorek. Jeśli pilotaż pomiarowy na osobnych zadaniach pokaże, że
0,800 jest nieosiągalne dla tej rubryki, to jest informacja
o rubryce; progu nie obniża się po cichu. Obniżenie wymaga
datowanego amendamentu przed zamrożeniem, z wypisanym brzmieniem
zdegradowanego twierdzenia. Scalone 2027-01-02 z
`KRIPPENDORFF-AMENDMENT-PL.md`, który zostaje jako datowany zapis.

Dwa falsyfikatory pomiaru są dodane jako propozycje. Wyciek
ogołocenia **[PROPOZYCJA NIEZAMROŻONA]**: po ocenianiu każda
oceniająca zgaduje ramię dla losowych 20 rekordów, które
oceniała; łączna trafność zgadywania powyżej 0,60 przy dolnej
granicy przedziału Wilsona 95 procent powyżej 0,50 raportuje
zaślepienie jako nieudane i degraduje twierdzenie główne do
eksploracyjnego. Braki **[PROPOZYCJA NIEZAMROŻONA]**: pary
niekompletne z przyczyn technicznych, zanim istnieje jakakolwiek
odpowiedź, są zastępowane z z góry wylosowanej rezerwy w
kolejności, w ciemno co do wyniku; pary utracone po powstaniu
odpowiedzi nie są zastępowane, są liczone per ramię, a jeśli
różnicowa utrata między ramionami przekroczy 2 punkty procentowe
wylosowanych zadań, twierdzenie główne jest raportowane z
granicami najlepszego i najgorszego przypadku obok.

## 3. Reguły decyzyjne i falsyfikatory

Dokładnie jedna etykieta na przebieg, z konstrukcji:

| Etykieta | Reguła |
|---|---|
| PASS | Estymata punktowa co najmniej 10 punktów procentowych ORAZ dolna granica przedziału powyżej 0 |
| FAIL | Górna granica przedziału poniżej 10 punktów procentowych |
| NIEROZSTRZYGNIĘTE | Żadne z powyższych |

Ta reguła łączna to heurystyka produktowa sekcji 13 i jest tak
nazywana. Jej spełnienie nie jest dowodem, że dolna granica
wynosi co najmniej 10 punktów procentowych, a FAIL jest dowodem
przeciw efektowi 10 punktów procentowych na tym poziomie
przedziału, nie dowodem zerowego efektu. Wykrycie, dolna granica
powyżej 0, jest raportowane obok etykiety i nie jest PASS. Żadne
twierdzenie o równoważności nie jest uprawnione: ten projekt nie
ma mocy dla równoważności w żadnym marginesie nazwanym tutaj.

Falsyfikatory, każdy z konsekwencją ustaloną przed danymi:

1. Twierdzenie o kolejności: FAIL jak wyżej. Konsekwencja:
   twierdzenie o kolejności 10 punktów procentowych jest
   raportowane jako sfalsyfikowane w tej populacji;
   NIEROZSTRZYGNIĘTE nie raportuje twierdzenia w żadną stronę i
   nie ma ponownego przebiegu na większym n pod tym samym
   zamrożeniem.
2. Pomiar: alfa poniżej 0,667 po drugim cyklu ponownego
   etykietowania, albo alfa 0,667 do poniżej 0,800 przy odmowie
   degradacji wstępnej, albo bramka wycieku ogołocenia powyżej.
   Konsekwencja: nieudany pomiar albo zdegradowane twierdzenie,
   zero cichego przejścia, zero twierdzenia o poprawności
   z nieudanego pomiaru.
3. Twierdzenie o koszcie: koszt przyrostowy powyżej zamrożonej
   granicy (sekcja 7) albo efekt 0 lub ujemny, który czyni
   iloraz nieokreślonym. Konsekwencja: zero twierdzenia o
   koszcie; licznik i mianownik nadal raportowane.
4. Twierdzenie o bramce: odsetek obejść albo fałszywych blokad
   powyżej zamrożonych granic (sekcja 8). Konsekwencja:
   twierdzenie o kontroli spada do ograniczenia.
5. Integralność protokołu: dowolny element zamrożenia zmieniony
   po pierwszym przebiegu potwierdzającym bez datowanego wpisu
   odstępstwa. Konsekwencja: przebieg jest raportowany jako
   eksploracyjny, cokolwiek mówi przedział.

## 4. Moc: enumeracja dokładna i Monte Carlo

Kod: `power-simulation-v13.py`. Wyjście:
`power-results-v13.json`. Każda liczba w tej sekcji pochodzi z
tego wykonania (czas działania 1 minuta 49 sekund na tej
maszynie). Metoda: prawdopodobieństwa komórek z odsetka
poprawnych prose-first p2, udziału dyskordancji psi i prawdziwej
różnicy delta, przy czym p10 = (psi + delta) / 2 to poprawne
tylko w research, p01 = (psi - delta) / 2 to poprawne tylko w
prose. Dokładne prawdopodobieństwa stref enumerują rozkład
wielomianowy tabeli sparowanej na siatce przyciętej na średniej
plus minus 7 odchyleń standardowych per margines; pominięta masa
prawdopodobieństwa jest liczona per komórka, co najwyżej 2,3e-9
przy n = 312 i 5,9e-8 we wszystkich raportowanych komórkach.
Kontrola Monte Carlo: 200000 prób na komórkę, ziarno 20261231,
błąd standardowy Monte Carlo przy mocy 0,80 około 0,0009.
Największa bezwzględna różnica między dokładnymi a Monte Carlo
prawdopodobieństwami stref w 18 komórkach przy n = 312 to
0,0014, wewnątrz błędu Monte Carlo. Scenariusze p2 w {0,50;
0,65} i psi w {0,20; 0,30; 0,40} to założenia planistyczne
**[PROPOZYCJA NIEZAMROŻONA]**; psi = 0,10 jest wykluczone jako
przypadek planistyczny, bo przy delta = 0,10 wymusza wszystkie
pary dyskordantne w jedną stronę, przypadek graniczny, który
sekcja 13 już odrzuca.

Centralny fakt arytmetyczny: przy prawdziwej różnicy dokładnie
10 punktów procentowych reguła łączna PASS nie może osiągnąć
mocy 0,80 przy żadnym n, bo estymata punktowa osiąga 10 w około
połowie przebiegów. Dokładne prawdopodobieństwo PASS przy
n = 312 i delta = 0,10 to 0,4825 do 0,4894 w 6 scenariuszach.
Wymiarowanie musi więc nazwać, która wielkość ma moc. Ten
protokół daje moc wykryciu różnicy 10 punktów procentowych
(dolna granica powyżej 0, moc co najmniej 0,80 w każdym
scenariuszu) i raportuje regułę łączną uczciwie przy tym n:
prawdopodobieństwo PASS około 0,49, jeśli prawdziwy efekt to
dokładnie 10, oraz 0,9206 do 0,9815, jeśli prawdziwy efekt to
15 punktów procentowych. Zamrożenie, które chce mocy PASS 0,80,
musi nazwać efekt planistyczny powyżej 10; przy planistycznej
delta = 0,15 reguła łączna potrzebuje co najwyżej 136 par w
tych scenariuszach, więc wymiarowanie na wykrycie poniżej
pokrywa ją z zapasem.

Najmniejsze n, w wielokrotnościach 8, przy dokładnej mocy
wykrycia co najmniej 0,80 dla delta = 0,10 oraz dokładnej mocy
PASS reguły łącznej co najmniej 0,80 dla planistycznej
delta = 0,15:

| psi | n wykrycia, delta 10 pp | n reguły łącznej, delta 15 pp | n aproksymacji McNemara, delta 10 pp |
|---:|---:|---:|---:|
| 0,20 | 152 | 64 | 157 |
| 0,30 | 232 | 104 | 236 |
| 0,40 | 312 | 136 | 314 |

p2 = 0,50 i p2 = 0,65 dają identyczne minima w każdym wierszu;
udział dyskordancji, nie odsetek bazowy, wymiaruje ten projekt.
Dokładne minima siedzą 2 do 5 par poniżej aproksymacji normalnej
McNemara, którą cytuje sekcja 13 (79, 157, 236, 314 przy psi
0,10 do 0,40), co jest oczekiwanym kierunkiem dla przedziału
score przy tych liczebnościach i jest raportowane, nie ukrywane.

**Proponowane n [PROPOZYCJA NIEZAMROŻONA]: 312 kompletnych par**,
pokrywające psi do 0,40. Tańsza alternatywa to 232 pary
pokrywające psi do 0,30; przy psi = 0,40 jej dokładna moc
wykrycia przy delta 10 pp to 0,6803 do 0,6841 w scenariuszach
bazowych, więc wybór 232 jest zakładem,
że dyskordancja zostanie na poziomie co najwyżej 0,30, i
zamrożenie musi to powiedzieć tymi słowami. Przy 64 parach,
liczebności przebiegu ready-set, dokładna moc wykrycia przy
delta 10 pp to 0,2519 do 0,4804 dla psi 0,40 do 0,20, dlatego
tamten przebieg nie mógł oddzielić efektu kolejności 10 punktów
procentowych od zera. Zobowiązana pula musi przekraczać 312 o
rezerwę na utratę techniczną przed odpowiedzią (sekcja 2);
rozmiar rezerwy **[PROPOZYCJA NIEZAMROŻONA]** 10 procent,
32 zadania, wylosowane i uporządkowane przed przebiegiem.

Dokładne prawdopodobieństwa stref przy n = 312, p2 = 0,50
(p2 = 0,65 różni się co najwyżej o 0,001 w każdej komórce; pełna
tabela w JSON):

| psi | Prawdziwa delta | Wykrycie, dolna powyżej 0 | PASS reguła łączna | FAIL, górna poniżej 10 pp | Nierozstrzygnięte |
|---:|---:|---:|---:|---:|---:|
| 0,20 | 0 | 0,0256 | 0,0000 | 0,9770 | 0,0229 |
| 0,20 | 10 pp | 0,9844 | 0,4825 | 0,0294 | 0,4881 |
| 0,20 | 15 pp | 1,0000 | 0,9815 | 0,0000 | 0,0185 |
| 0,30 | 0 | 0,0257 | 0,0006 | 0,9005 | 0,0989 |
| 0,30 | 10 pp | 0,9073 | 0,4871 | 0,0271 | 0,4858 |
| 0,30 | 15 pp | 0,9990 | 0,9503 | 0,0002 | 0,0496 |
| 0,40 | 0 | 0,0254 | 0,0024 | 0,8017 | 0,1959 |
| 0,40 | 10 pp | 0,8059 | 0,4894 | 0,0261 | 0,4845 |
| 0,40 | 15 pp | 0,9902 | 0,9206 | 0,0004 | 0,0790 |

Czytanie wiersza zerowego: przy delta = 0 odsetek fałszywego
wykrycia to 0,0254 do 0,0257, jednostronny ogon dwustronnego
przedziału 95 procent, a FAIL, odpalenie falsyfikatora, ma
prawdopodobieństwo 0,8017 do 0,9770. Projekt umie powiedzieć nie.
Przy delta = 10 pp NIEROZSTRZYGNIĘTE jest pojedynczą
najbardziej prawdopodobną etykietą przy psi 0,20 i 0,30; kto
zamraża ten protokół, akceptuje, że prawdziwy efekt 10 punktów
procentowych najpewniej kończy się nierozstrzygnięciem pod regułą
łączną, z wykryciem jako stwierdzeniem mającym moc.

## 5. Przydział oceniających

Przy n = 312 par i 2 ramionach jest 624 rekordów i, przy
dokładnie 2 oceniających na rekord, 1248 ocen przed
adjudykacją. **[PROPOZYCJA NIEZAMROŻONA]** 16 oceniających, po
78 rekordów; przy założeniu 4 minut na etykietę przeniesionym z
POWER-REPAIR to 312 minut oceniania na osobę i 4992 minut
oceniania łącznie, wewnątrz 48-godzinnego okna oceniania z
sekcji 6, jeśli oceniające pracują równolegle. Obciążenie
adjudykacją przy odsetkach podziału 10, 20 i 30 procent rekordów
to 62, 125 i 187 rekordów; adjudykatorki to osobna pula
**[PROPOZYCJA NIEZAMROŻONA]** 4 osób, z których żadna nie
oceniała rekordu, który adjudykuje. Odsetek podziału jest
nieznany przed danymi; to scenariusze arytmetyczne, nie
prognozy.

Przydział jest liczony po ogołoceniu, przed ocenianiem, przez
CP-SAT przy ograniczeniach zamrożonych tutaj co do formy i
**[PROPOZYCJA NIEZAMROŻONA]** co do liczb w nawiasach: dokładnie
2 oceniające na rekord; równa liczba rekordów na osobę [78];
obciążenie czytaniem, zadanie plus ogołocona odpowiedź w
znakach, równoważone przez minimalizację największego odchylenia
od średniego obciążenia; żadna oceniająca nie widzi obu ramion
tego samego zadania, więc każde zadanie zajmuje 4 różne osoby;
każda para oceniających współocenia co najwyżej [8] rekordów,
wobec średniej 5,2 współocen na parę przy 624 rekordach i
120 parach; kolejność prezentacji tasowana per osoba pod
zapisanym ziarnem. Wejście solvera niesie tylko ślepe
identyfikatory i długości w znakach. Balans ramion per osoba nie
jest egzekwowany w solverze, bo egzekwowanie go odpieczętowałoby
mapę ramion do kroku przydziału; jest raportowany po
odślepieniu, per osoba, obok alfy. Ślepy plik przydziału, wersja
solvera, ziarno i granica funkcji celu są potwierdzane z
artefaktami zamrożenia etapu oceniania. Wcześniejszy przydział w
`../ortools/` (64 pozycje, 12 slotów oceniających, 3 oceny na
pozycję, cap par 4, rozstęp obciążenia 1 znak, OPTIMAL) to inny
projekt ankiety i nie jest tu ponownie użyty; pokazuje, że forma
ograniczeń jest rozwiązywalna w tamtej skali, nic o jakości
oceniania. Kody nie dowodzą, że 16 kodów to 16 różnych osób;
rekrutacja zapisuje niezależność imiennie u koordynatorki, a
osoby, które autoryzowały zadania, pakiety gold albo wyjście
któregokolwiek ramienia, są wykluczone
**[PROPOZYCJA NIEZAMROŻONA]**.

## 6. Harmonogram: OR-Tools 99 godzin

Harmonogram pipeline to zapisane wykonanie CP-SAT w
`../ortools/ortools-results-pl.md` (OR-Tools 9.15.6755,
8 workerów, ziarno 20261231): 17 prac, optymalny makespan
99 godzin, zachłanne harmonogramowanie listowe też 99 godzin,
w pełni sekwencyjnie 166 godzin, dowód OPTIMAL przy funkcji celu
i najlepszej granicy obu równych 99. Czasy trwania to założenia
planistyczne w godzinach, nie pomiary, z jednym ugruntowanym
wyjątkiem: zaobserwowany czas ścienny ramienia ready-set to 180
do 299 sekund na 64 zadania na ramię. OPTIMAL to stwierdzenie o
modelu tak, jak jest napisany; remis zachłannego znaczy, że
wartością jest dowód, iż żaden harmonogram nie bije 99 godzin
przy tych założeniach, plus wrażliwość.

| Praca | Godziny | Okno, godziny od startu | Zasób |
|---|---:|---:|---|
| protocol_freeze | 4 | 0 do 4 | koordynatorka |
| task_pool_build | 12 | 4 do 16 | koordynatorka |
| gold_seal | 3 | 16 do 19 | koordynatorka |
| przebiegi ramion, 4 sesje w modelu | 6 każda | 19 do 25 | sesja, cap 4 |
| auditor_a, auditor_b | 8 każda | 25 do 33 | sesja |
| scorer_run | 2 | 25 do 27 | koordynatorka |
| semantic_audit | 10 | 27 do 37 | koordynatorka |
| rater_recruitment | 24 | 4 do 28 | zewnętrzny |
| rating_window | 48 | 28 do 76 | zewnętrzny |
| alpha_analysis | 4 | 76 do 80 | koordynatorka |
| redteam | 8 | 80 do 88 | koordynatorka |
| manuscript_update | 8 | 88 do 96 | koordynatorka |
| package_push | 3 | 96 do 99 | koordynatorka |

Wrażliwość z tego samego wykonania: czas ramion o połowę krótszy
zostawia 99 godzin, podwojony daje 104, poczwórny 116; okno
oceniania 24 godziny daje 75, 72 godziny daje 123; druga
koordynatorka nadal daje 99, bo analiza alfy, redteam, manuskrypt i
pakiet tworzą łańcuch szeregowy po oknie oceniania. Jedyna
decyzja harmonogramowa, która ma znaczenie, to rekrutowanie
oceniających podczas budowania puli, start tuż po zamrożeniu w
godzinie 4, nie po zakończeniu ramion.

Dwie niezgodności modelu z tym protokołem są nazwane, nie
wygładzone. Po pierwsze, model uruchamia 4 sesje ramion i
2 sesje audytorów; ten protokół ma 2 ramiona potwierdzające,
więc pojemność sesji ma luz, a generyczne ramię eksploracyjne
albo audytorzy mieszczą się w tych samych oknach bez zmiany
makespanu, ale nie są darmowi w uwadze koordynatorki. Po drugie,
model był wymiarowany, zanim ustawiono n: przy 312 zadaniach na
ramię czas ścienny ramienia skalowany z zaobserwowanych 180 do
299 sekund na 64 zadania to 878 do 1458 sekund na ramię, jeśli
tempo się utrzyma, nadal daleko wewnątrz 6-godzinnego okna
ramienia; obciążenie ocenianiem jest wiążącą wielkością ludzką i
jest wymiarowane w sekcji 5. Jeśli rekrutacja poślizgnie się za
godzinę 28, każda godzina poślizgu przesuwa koniec o godzinę, bo
okno oceniania jest na ścieżce krytycznej. 99 godzin to makespan
upływu, nie godziny ludzkie; samo ludzkie ocenianie to 4992
minut przy nazwanym założeniu, przed adjudykacją, autorstwem
zadań i pracą gold, których model harmonogramu nie wycenia.

## 7. Koszt i propozycje jego granic liczbowych

Koszt jest raportowany przyrostowo, w pieniądzu i czasie. Każde
ramię raportuje koszt tokenów według cennika datowanego w
protokole, wywołania narzędzi, czas oczekiwania ścienny i koszt
ludzkiego etykietowania dla 2 oceniających plus adjudykacja. Ten
przebieg kolejności nie ma interceptora, więc nie ma fałszywych
blokad; koszt opóźnienia z fałszywych blokad należy do pilotażu
bramki w sekcji 8 i nie jest częścią kontrastu kolejności ani
jego licznika kosztu. Koszt przyrostowy na dodatkową poprawną
odpowiedź to różnica kosztu między ramionami podzielona przez
różnicę poprawnych odpowiedzi, licznik i mianownik raportowane
osobno; jeśli efekt jest 0 albo ujemny, iloraz jest
nieokreślony i nie jest raportowany jako oszczędność.

Żadna liczbowa granica kosztu nie jest zamrożona w pakiecie
manuskryptu, więc twierdzenie o koszcie nie istnieje, dopóki
granica, waluta i data cennika nie zostaną zamrożone przed
przebiegiem. Opcje decyzyjne **[PROPOZYCJA NIEZAMROŻONA]**, bez
bazy dowodowej w pakiecie i dlatego przedstawione jako decyzja
do zamrożenia, nie wynik: koszt przyrostowy na dodatkową
poprawną odpowiedź co najwyżej 10, 50 albo 200 zł. Przy n = 312
i prawdziwym efekcie 10 punktów procentowych oczekiwane
dodatkowe poprawne odpowiedzi to 31,2, więc te granice capują
łączny wydatek przyrostowy na około 312, 1560 albo 6240 zł
odpowiednio; zamrożenie wybiera jeden wiersz albo zastępuje
tabelę. Towarzyszące capy względne
**[PROPOZYCJA NIEZAMROŻONA]**: mediana czasu ściennego na zadanie
w research-first co najwyżej 1,25 raza prose-first i średnie
wywołania narzędzi na zadanie co najwyżej 1,25 raza, każde
raportowane z rozkładem, bo samą granicę pieniężną da się spełnić,
wydając niewyceniony czas oczekiwania. Koszt etykietowania jest
niemal równy między ramionami z konstrukcji (624 rekordy, po
2 oceniające) i jest raportowany w całości, nie ukrywany w
przyroście.

## 8. Pilotaż bramki i propozycje jego granic liczbowych

Bramka jest testowana osobno, z definicjami ustalonymi przed
pilotażem. Złota klasa zadania pochodzi od 2 ślepych ludzkich
anotatorek plus adjudykatorki na zamrożonej rubryce: zadanie
wymaga źródła zewnętrznego albo nie wymaga. Próg klasyfikatora
jest zamrożony przed pilotażem, a trafność klasyfikatora jest
raportowana wobec gold na wszystkich zadaniach pilotażu. Odsetek
obejść jest end-to-end: złote zadania wymagające źródła, w
których odpowiedź zwolniono bez kwalifikującego potwierdzenia
researchu przed zwolnieniem, podzielone przez wszystkie złote
zadania wymagające źródła, niezależnie od tego, czy klasyfikator
aktywował bramkę. Fałszywy negatyw klasyfikatora zwolniony bez
researchu jest obejściem w liczniku, nie wykluczeniem; fałszywe
negatywy są też raportowane jako własna liczba. Potwierdzenie
źródła nieotwartego albo nierelewantnego oraz zalogowany ludzki
override liczą się jako obejścia. Odsetek fałszywych blokad to
blokady na złotych zadaniach niewymagających źródła podzielone
przez wszystkie złote zadania niewymagające źródła; blokady
opóźniające złote zadanie wymagające źródła mimo kwalifikującego
potwierdzenia są raportowane osobno na złotych zadaniach
wymagających źródła z kwalifikującym potwierdzeniem.
Potwierdzenia są hash-chainowane i przechowywane poza dostępem
zapisu agenta, ze znacznikami czasu. Reżim jest fail-closed:
zero zwolnienia bez kwalifikującego potwierdzenia albo
zalogowanego ludzkiego override, a błąd klasyfikatora albo
magazynu potwierdzeń też blokuje zwolnienie.

Granice liczbowe **[PROPOZYCJA NIEZAMROŻONA]**: odsetek obejść
end-to-end, estymata punktowa co najwyżej 0,02 przy górnej
granicy Wilsona 95 procent co najwyżej 0,05; odsetek fałszywych
blokad, estymata punktowa co najwyżej 0,05 przy górnej granicy
co najwyżej 0,10; mediana dodanego opóźnienia na złotych
zadaniach niewymagających źródła co najwyżej 60 sekund na
zadanie. Rozmiar pilotażu **[PROPOZYCJA NIEZAMROŻONA]**: 200
złotych zadań wymagających źródła i 200 niewymagających.
Arytmetyka wymiarowania ze skryptu symulacji: przy 0 obejść
górna granica Wilsona to 0,0611 przy 59 zadaniach, 0,0370 przy
100, 0,0250 przy 150, 0,0188 przy 200 i 0,0126 przy 300, więc
pilotaż 59 zadań nie może poświadczyć górnej granicy 0,05 nawet
przy czystym przebiegu, a przy 200 zadaniach proponowane
granice dopuszczają co najwyżej 4 obejścia regułą punktową.
Prototyp interceptora zmierzony na własnych 60 zadaniach
własnego autorstwa (fałszywie zablokował 11 na 30, zwolnił 2 na
18 prób adwersarialnych) padłby na każdej granicy proponowanej
tutaj; to właściwość prototypu na zadaniach własnego autorstwa,
nie dowód o zamrożonej bramce na zadaniach pilotażu, a pilotaż
istnieje, żeby zastąpić ją pomiarem. Jeśli granice nie zostaną
zamrożone przed pilotażem, twierdzenie o kontroli spada do
ograniczenia, jak mówi sekcja 13.

## 9. Czego ten projekt nie pokazuje

- Jeden model, jedna wersja, jedna pula: estymanda jest lokalna
  wobec zamrożonej puli, migawki korpusu i modelu. Uogólnienie
  na inne modele, rodziny zadań albo budżety to nowy przebieg,
  nie zdanie.
- Psi i p2 to założenia. Jeśli zrealizowana dyskordancja
  przekroczy 0,40, moc wykrycia przy delta 10 pp spada poniżej
  0,80; zrealizowane psi jest raportowane i żadne
  powymiarowanie po fakcie nie jest uprawnione.
- Błąd etykiet skorelowany z ramieniem przez wycieki ogołocenia
  jest ograniczony tylko bramką wycieku z sekcji 2, która sama
  jest propozycją z nazwanym progiem, nie dowodem zaślepienia.
- Poprawność wobec zamrożonego pakietu gold mierzy zgodność z
  tym pakietem. Błędy pakietu to błąd pomiaru wspólny obu
  ramionom; ślad audytu pakietu jest częścią zamrożenia.
- Reguła łączna PASS to heurystyka. Wykrycie mające moc przy
  10 pp plus PASS około 0,49 przy prawdziwym efekcie 10 pp to
  uczciwa para liczb; cytowanie którejkolwiek samej źle opisuje
  projekt.

## 10. Checklista zamrożenia

Zamrożenie jest kompletne tylko, gdy każda kratka jest
odhaczona, artefakty są zahashowane, a potwierdzenie hasha siedzi
poza tym folderem z datą przed pierwszym przebiegiem
potwierdzającym:

- [ ] Wybór projektu zapisany: ten projekt sekcji 13 albo
      projekt POWER-REPAIR, drugi nazwany odroczonym
- [ ] Plik puli, lista rezerwy i ziarno losowania; hash puli
      zapisany
- [ ] n = 312 kompletnych par albo alternatywa 232 z zakładem
      o psi nazwanym słowami; wartości planistyczne psi i p2
      nazwane
- [ ] Teksty instrukcji obu ramion, bajt w bajt identyczne poza
      kolejnością; definicje zgodności z procedurą
- [ ] Model, wersja modelu, temperatura, budżety wywołań
      narzędzi i czasu; data i hash migawki korpusu
- [ ] Rubryka i pakiety źródeł gold, zapieczętowane, zanim
      którekolwiek ramię ruszy; autorki pakietów nazwane
- [ ] Procedura ogołocenia i próg bramki wycieku; schemat
      ślepych identyfikatorów
- [ ] Liczba oceniających, zapisy rekrutacji i niezależności,
      reguły wykluczeń; pula adjudykatorek
- [ ] Ograniczenia przydziału i cap par; solver, wersja, ziarno
- [ ] Bramka alfa 0,800 / 0,667 z degradacją wstępną, przedział
      bootstrapu klastrowanego, raport marginesów i prevalencji,
      cap cykli ponownego etykietowania 2, reguła adjudykacji,
      kod alfy zahaszowany
- [ ] Kod przedziału i wersja; strefy decyzyjne; hash kodu
      analizy; zero opcjonalnego zatrzymywania, zero
      odślepiania w trakcie
- [ ] Reguły braków, zastępowania i różnicowej utraty
- [ ] Wybrany wiersz granicy kosztu, waluta, data cennika;
      względne capy czasu ściennego i wywołań narzędzi
- [ ] Granice pilotażu bramki, rozmiar pilotażu, próg
      klasyfikatora albo twierdzenie o kontroli jawnie
      zdegradowane do ograniczenia
- [ ] Harmonogram sprawdzony wobec realiów rekrutacji; start
      okna oceniania zobowiązany
- [ ] Dziennik odstępstw utworzony, pusty; potwierdzenie hasha
      przechowywane poza dostępem zapisu agenta

## 11. Pliki i odtwarzalność

`power-simulation-v13.py` i `power-results-v13.json` w tym
folderze odtwarzają każdą liczbę mocy, logistyki i wymiarowania
bramki powyżej z ziarna 20261231. Liczby harmonogramu pochodzą z
zapisanego wykonania w `../ortools/ortools-results-pl.md` i jego
surowego JSON; OR-Tools nie jest zainstalowane w środowisku tej
tranży, więc harmonogram nie był tu ponownie rozwiązywany i jest
cytowany jako zapisany wynik, z niezgodnościami modelu nazwanymi
w sekcji 6. Ten protokół i jego angielskie lustro zaczęły jako
deliverable tranży 7 i później edytowano je tylko po to, by
oddzielić tego kandydata z sekcji 13 od kandydata naprawy mocy z
sekcji 9 i nazwać właściciela wymogu BCa; nic nie zostało
wypchnięte.
