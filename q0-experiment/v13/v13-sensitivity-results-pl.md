# Wrażliwość interakcji harmonogramu v13: onboarding x koordynatorki x minuty na ocenę, 2026-12-31

Transza 13, końcowa wrażliwość harmonogramu oceniających v13. Sekcja 18
testowała pojedyncze zmiany i nazwała lukę: interakcje nie były
testowane. Ta transza zamyka tę lukę na tym samym modelu, bez
wymyślania nowego poziomu. Pełny układ czynnikowy na poziomach już
używanych pojedynczo: onboarding 30, 60 i 120 minut na osobę, 1 albo 2
koordynatorki onboardingu oraz 2, 4 i 6 minut na ocenę. To 18 komórek,
każda rozwiązana ponownie CP-SAT (OR-Tools 9.15.6755,
8 workerów, ziarno 20261231) przez dokładnie model transzy 11
z `v13-cost-schedule.py`: 16 slotów oceniających, 78 rekordów na slot,
1248 ocen, rekrutacja h 4-28 czasu upływającego, ocenianie h 28-76,
3 sesje oceniania na osobę, najwyżej 8 osób oceniających równocześnie,
syntetyczne okna dostępności z ziarnem 20261231, cel leksykograficzny
z makespanem oceniania najpierw i sumą czasów zakończenia onboardingów
potem. Okna są wymyślone, czasy są założeniami planistycznymi,
a OPTIMAL albo INFEASIBLE to twierdzenie o tym modelu, nie o prawdziwych
ludziach. Komórka bazowa, 60 minut, 1 koordynatorka, 4 minuty na
ocenę, odtwarza transzę 11 dokładnie: OPTIMAL, makespan 46,20 h,
ostatni onboarding kończy się o h 21,00. Sprawdzenie bazy przeszło:
True.

## Siatka

| onboarding min | koordynatorki | min na ocenę | status | makespan h | ostatni onboarding h | płatne godziny oceniających | godziny onboardingu koordynatorek |
|---:|---:|---:|---|---:|---:|---:|---:|
| 30 | 1 | 2 | OPTIMAL | 43,60 | 20,50 | 49,60 | 8,00 |
| 30 | 1 | 4 | OPTIMAL | 46,20 | 20,50 | 91,20 | 8,00 |
| 30 | 1 | 6 | OPTIMAL | 48,80 | 20,50 | 132,80 | 8,00 |
| 30 | 2 | 2 | OPTIMAL | 43,60 | 20,50 | 49,60 | 8,00 |
| 30 | 2 | 4 | OPTIMAL | 46,20 | 20,50 | 91,20 | 8,00 |
| 30 | 2 | 6 | OPTIMAL | 48,80 | 20,50 | 132,80 | 8,00 |
| 60 | 1 | 2 | OPTIMAL | 43,60 | 21,00 | 57,60 | 16,00 |
| 60 | 1 | 4 | OPTIMAL | 46,20 | 21,00 | 99,20 | 16,00 |
| 60 | 1 | 6 | OPTIMAL | 48,80 | 21,00 | 140,80 | 16,00 |
| 60 | 2 | 2 | OPTIMAL | 43,60 | 21,00 | 57,60 | 16,00 |
| 60 | 2 | 4 | OPTIMAL | 46,20 | 21,00 | 99,20 | 16,00 |
| 60 | 2 | 6 | OPTIMAL | 48,80 | 21,00 | 140,80 | 16,00 |
| 120 | 1 | 2 | INFEASIBLE | - | - | 73,60 | 32,00 |
| 120 | 1 | 4 | INFEASIBLE | - | - | 115,20 | 32,00 |
| 120 | 1 | 6 | INFEASIBLE | - | - | 156,80 | 32,00 |
| 120 | 2 | 2 | OPTIMAL | 43,60 | 22,00 | 73,60 | 32,00 |
| 120 | 2 | 4 | OPTIMAL | 46,20 | 22,00 | 115,20 | 32,00 |
| 120 | 2 | 6 | OPTIMAL | 48,80 | 22,00 | 156,80 | 32,00 |

Liczba statusów w 18 komórkach: 15 OPTIMAL, 3 INFEASIBLE.
Każda wykonalna komórka jest udowodniona jako OPTIMAL, żadna nie
zostaje na FEASIBLE, a każda niewykonalna jest udowodniona jako
INFEASIBLE, więc żaden wynik komórki nie jest porażką przeszukiwania
ani artefaktem limitu czasu. Cel równa się najlepszej granicy w każdej
komórce OPTIMAL; surowy JSON trzyma cel, granicę, czas, gałęzie
i konflikty per komórka.

## Czytanie interakcji

Jedyny niewykonalny róg to onboarding 120 minut przy 1 koordynatorce,
na wszystkich trzech poziomach minut na ocenę:
INFEASIBLE, INFEASIBLE, INFEASIBLE. To arytmetyka, zanim jest harmonogramem:
16 osób razy 2 godziny koordynatorki to 32 godziny koordynatorki wobec
24-godzinnego okna rekrutacji, więc minuty na ocenę nie mogą tego
uratować ani pogorszyć. Druga koordynatorka ratuje dokładnie ten róg
i nic więcej: przy 120 minutach i 2 koordynatorkach wszystkie trzy
komórki są OPTIMAL, makespan 43,60 h
przy 2 minutach na ocenę, 46,20 h
przy 4 i 48,80 h przy 6,
z ostatnim onboardingiem o h
22,00 w komórce
4-minutowej. Tam, gdzie komórka z jedną koordynatorką jest już
wykonalna, druga koordynatorka zmienia makespan o
0,00 h przy onboardingu 30 minut
i 0,00 h przy 60 minutach, w obu przypadkach
przy 4 minutach na ocenę, i o tyle samo przy 2 i 6 minutach. Interakcja
koordynatorek jest więc przełącznikiem wykonalności w rogu 120 minut,
nie dźwignią szybkości nigdzie w tej siatce.

Minuty na ocenę poruszają makespan w każdym wykonalnym wierszu i o tę
samą wielkość niezależnie od onboardingu i liczby koordynatorek:
przejście z 2 do 6 minut na ocenę dodaje dokładnie
5,20 h w każdej wykonalnej kombinacji
onboardingu i koordynatorek, bo minimum i maksimum tego efektu
w siatce wynoszą po 5,20 h. Nie ma tu interakcji do wykorzystania;
obciążenie ocenianiem i obciążenie onboardingiem siedzą w osobnych
fazach tego modelu, rekrutacja h 4-28 i ocenianie h 28-76, więc nie
mogą się wymieniać. Sama długość onboardingu, tam gdzie wykonalna, nie
porusza makespanu: 30 do 60 minut zmienia go o
0,00 h przy 1 koordynatorce
i 4 minutach na ocenę, a 60 do 120 minut przy 2 koordynatorkach zmienia
go o 0,00 h. Onboarding wiąże
przez wykonalność i przez płatny czas, nie przez makespan, bo start
fazy oceniania o h 28 i syntetyczne okna oceniania pochłaniają różnicę.

Płatny czas oceniających jest niezmienny względem harmonogramu wewnątrz
każdej komórki i porusza się tylko z poziomami: od
49,60 h przy
onboardingu 30 minut i 2 minutach na ocenę do
156,80 h przy
120 minutach i 6 minutach na ocenę, z komórką bazową na
99,20 h. Czas
onboardingu koordynatorek to łącznie 8, 16 albo 32 godziny przy
onboardingu 30, 60 i 120 minut, dzielone na 1 albo 2 koordynatorki;
druga koordynatorka dzieli na pół obciążenie na osobę, nie
zmniejsza łącznych godzin koordynatorek i w tej siatce nie porusza
nawet końca ostatniego onboardingu tam, gdzie jedna koordynatorka
jest już wykonalna,
a żadna koordynatorka nie jest tu wyceniona. Kolizja z protokołem
z sekcji 18 stoi też w każdej komórce: ten model oddaje koordynatorkę
albo koordynatorki samemu onboardingowi, a tabela protokołu przypisuje
koordynatorkę do budowy puli zadań od h 4 do 16 i pieczętowania gold
od h 16 do 19, więc nawet wykonalne komórki potrzebują osobnej albo
przeharmonogramowanej koordynatorki onboardingu wewnątrz tego protokołu.

## Co to rozstrzyga, a czego nie

Rozstrzygnięte, wewnątrz tego modelu: interakcja, o którą martwił się
tekst sekcji 18, nie ukrywa drugiego wiążącego rogu. Wiążącą wielkością
jest przepustowość onboardingu koordynatorek wobec 24-godzinnego okna
rekrutacji i wiąże ona tylko przy onboardingu 120 minut z 1
koordynatorką. Minuty na ocenę ustawiają makespan addytywnie. Druga
koordynatorka to ubezpieczenie na długi onboarding, nie poprawa
makespanu. Nierozstrzygnięte: cokolwiek o prawdziwych ludziach.
Dostępność jest syntetyczna i ziarnowana, długość onboardingu i minuty
na ocenę są założeniami, wypadnięcia, wydajność rekrutacji,
harmonogram adjudykacji, ponowne szkolenie po bramce kappa i płaca
koordynatorek nie są w tej siatce, a żadna opcja budżetu nie jest przez
nią zamrożona. Etykiety ludzkie nadal wynoszą 0, a dowody kosztu nadal
wynoszą 0.

## Pliki

`v13-sensitivity.py` to kod, uruchamiany jako
`../../ortools-venv/bin/python v13-sensitivity.py` z tego folderu;
importuje model transzy 11 zamiast go kopiować, więc model nie może
rozjechać się między wierszami pojedynczych zmian a tą siatką.
`v13-sensitivity-raw.json` trzyma wszystkie 18 komórek z polami dowodu
i policzonymi efektami interakcji. Żaden plik protokołu, manuskryptu
ani wcześniejszych wyników nie został edytowany przez tę transzę.
