# Optymalizacja CP-SAT w OR-Tools dla projektu research-first, 2026-12-31

Solver: OR-Tools 9.15.6755, CP-SAT, 8 workerów, seed 20261231,
uruchomienie `python3 ortools-optimize.py` z zainstalowanym OR-Tools. Surowy wynik:
ortools-results-raw.json. Każda liczba niżej pochodzi z tego wykonania; pełny rerun trwa około 3 do 7 minut, głównie dowody optymalności P3.
OPTIMAL znaczy, że solver udowodnił brak lepszego rozwiązania w zapisanym
modelu; najlepszy bound równa się celowi w każdym takim przypadku. Ta
transza optymalizuje logistykę projektu. Nie mierzy efektu kolejności i nie
ratuje żadnego wyniku zerowego: ready sets zostają research 42/64, persona
43/64, generic 43/64, kontrast kolejności night9 zostaje 32/32 przeciw
32/32, kappa scorera wobec etykiet ludzkich zostaje około 0,03, kappa
audytorów zostaje 0,63-0,70 na AVeriTeC i 0,31-0,33 na HaluEval.

## P1. Alokacja 64 zadań ready-set do 4 ramion, wariant niesparowany

Mianownik: 64 zadania, 32 AVeriTeC i 32 FreshQA, długość promptu w znakach
jako jedyny wskaźnik trudności znany przed przebiegiem
(11339 znaków łącznie, średnie obciążenie
2835 na ramię). Każde ramię dostaje dokładnie 16 zadań,
8 z każdego zbioru. Cel: minimalizacja największego odchylenia obciążenia
ramienia od średniej. Etykiety gold celowo nieużyte; przed przebiegiem ich
nie znamy.

| metoda | obciążenia ramion, posortowane | rozstęp max-min | max odchylenie od średniej |
|---|---|---:|---:|
| CP-SAT optimum | [2834, 2835, 2835, 2835] | 1 | 0.75 znaków |
| zachłanne LPT | [2826, 2829, 2830, 2854] | 28 | 19.25 znaków |
| naiwne round-robin | [2683, 2780, 2900, 2976] | 293 | 151.75 znaków |

Dowód: OPTIMAL, objective 3, best bound 3, 0.512 s, 579 branches, 1 conflicts. Wrażliwość: 2 ramiona po 32 zadania dają
rozstęp 1 znaków
(OPTIMAL, objective 1, best bound 1, 0.085 s, 367 branches, 30 conflicts); zdjęcie warstw zbiorów przy
4 ramionach daje rozstęp 1
znaków (OPTIMAL, objective 3, best bound 3, 1.587 s, 88 branches, 0 conflicts), więc warstwy prawie
nic nie kosztują w balansie obciążenia. Uczciwa granica: długość promptu to
słaby wskaźnik trudności, a projekt sparowany faktycznie użyty (256 wymian,
każde ramię na każdym zadaniu) usuwa confounding składu zadań z konstrukcji,
czego żadna alokacja niesparowana nie dorówna. Wariant niesparowany ciąłby
wymiany z 256 do 64, a oczekiwane wywołania narzędzi z 290 zaobserwowanych
(69+76+73+72) do około ćwierci, kosztem confoundingu i utraty mocy
policzonej niżej. CP-SAT robi wariant niesparowany tak uczciwym, jak pozwala
długość promptu; nie robi go równoważnym.

## P2. Harmonogram pipeline v13

Mianownik: 17 zadań. Czasy trwania to założenia planistyczne w
godzinach, nie pomiary, z jednym uziemionym wyjątkiem: zaobserwowany czas
ramienia ready-set to 180-299 s na 64 zadania, więc czas maszynowy nie jest
wąskim gardłem; są nim praca koordynatorki i okno oceniania. Jedna
koordynatorka, 4 równoległe sesje ramion albo audytorów, rekrutacja i
ocenianie zewnętrzne. Kolejność: freeze, pula, pieczęć gold, ramiona i
audytorzy, scorer, audyt, ocenianie po rekrutacji i scorerze, kappa,
redteam, manuskrypt, pakiet.

Optymalny makespan 99 h, zachłanne list
scheduling 99 h, w pełni sekwencyjnie
166 h. Dowód: OPTIMAL, objective 99, best bound 99, 0.076 s, 15 branches, 0 conflicts.
Zachłanne już osiąga optimum; wartość to dowód, że żaden harmonogram nie
schodzi poniżej 99 h przy tych założeniach,
oraz wrażliwość: czas ramion x0,5 daje
99 h, x2 daje
104 h, x4 daje
116 h; okno oceniania 24 h
daje 75 h, 72 h daje
123 h; druga koordynatorka
daje 99 h. Statusy rozwiązań wrażliwości po kolei: ['OPTIMAL', 'OPTIMAL', 'OPTIMAL', 'OPTIMAL', 'OPTIMAL', 'OPTIMAL'] (surowy JSON ma boundy).
Czytanie: okno oceniania i szeregowy łańcuch koordynatorki po nim stawiają
podłogę. Skracanie ramion nic nie kupuje, dopóki nie przekroczą okna
oceniania; druga koordynatorka nie kupuje tu nic, bo kappa, redteam, manuskrypt i
pakiet tworzą łańcuch. Rekrutacja oceniających w trakcie budowy puli, nie po
ramionach, to jedna decyzja harmonogramu, która ma znaczenie, i model stawia
ją zaraz po freeze.

## P3. Przydział oceniających do ślepej ankiety human eval

Mianownik: 64 pozycji ankiety, 3 oceny na
pozycję, 192 ocen, 12 oceniających,
16 pozycji na osobę, obciążenie czytania w znakach pytania
i odpowiedzi, średnio 4146.25 na osobę.

| metoda | rozstęp obciążenia max-min | max odchylenie | max wspólnych ocen pary |
|---|---:|---:|---:|
| CP-SAT optimum | 1 znaków | 0.75 znaków | 7 |
| zachłanne | 46 znaków | 34.25 znaków | 16 |
| naiwne round-robin | 1701 znaków | 975.75 znaków | 12 |

Dowód: OPTIMAL, objective 9, best bound 9, 34.412 s, 10755 branches, 1239 conflicts. Dodanie limitu 4 wspólnych ocen dla każdej
pary oceniających: OPTIMAL, objective 9, best bound 9, 53.489 s, 52884 branches, 4688 conflicts z rozstępem
1 znaków, więc różnorodność
i max wspólnych ocen pary 4.
Ten wariant jest OPTIMAL w tym przebiegu, więc różnorodność par nie kosztuje tu nic w balansie obciążenia. Wrażliwość, status per scenariusz, bo solver równoległy nie
jest deterministyczny między przebiegami: 8 oceniających x 3 oceny rozstęp
1 znaków (OPTIMAL);
16 x 3 rozstęp 1 znaków
(OPTIMAL); 8 x 2 rozstęp
1 znaków (OPTIMAL);
10 x 5 rozstęp 1 znaków
(OPTIMAL). FEASIBLE znaczy najlepszy znaleziony w limicie 180 s, nie
udowodnione optimum. Granica: to
balansuje tylko obciążenie czytania i nakładanie par. Nie tworzy
oceniających, niezależności ani zgodności; etykiety ludzkie naszych
odpowiedzi nadal wynoszą zero, dopóki niezależni ludzie faktycznie nie ocenią.

## P4. Próba warstwowa z puli 468 twierdzeń AVeriTeC

Mianownik: pula 468 twierdzeń, liczebności klas {'Conflicting Evidence/Cherrypicking': 34, 'Not Enough Evidence': 31, 'Refuted': 289, 'Supported': 114},
wybór 124 po 31 z klasy, dopasowanie
średniej długości twierdzenia puli 105.16 znaków i
udziału required_reannotation (115 z 468 w puli, cel
30 z 124).

| metoda | średnia długość twierdzenia | odchylenie od średniej puli | liczba reannotation |
|---|---:|---:|---:|
| CP-SAT optimum | 105.16 | 0.0 | 30 |
| naiwne pierwsze z pliku | 105.61 | 0.45 | 32 |
| losowe warstwowe z seedem | 101.96 | 3.2 | 40 |

Dowód: OPTIMAL, objective 0, best bound 0, 0.103 s, 480 branches, 0 conflicts. Wrażliwość na wagę reannotation: waga 0
daje odchylenie średniej 0.0
znaków i reannotation 43; waga 200
daje 0.0 znaków i
30. Twardy wynik to wykonalność:
kwota 40 z klasy, 160 łącznie, jest
INFEASIBLE, bo Not Enough
Evidence ma w puli tylko 31 twierdzeń, a Conflicting tylko 34; żaden schemat
losowania tego nie naprawi, naprawi większa pula. Granica: ta pula jest
spalona do ślepego ponownego użycia po publikacji gold, więc P4 to szablon
projektu dla świeżej puli, a dopasowanie długości twierdzeń jest kosmetyczne
wobec samych kwot klas.

## Liczebność próby, której wyniki zerowe faktycznie potrzebują, analitycznie, nie CP-SAT

n=(1.96+0.84)^2 * p_discordant / delta^2, McNemar normal approx, alpha .05, power .80. Pary potrzebne dla sparowanej różnicy 10 pp: udział
niezgodności 0,10 wymaga 79 par, 0,20 wymaga
157, 0,30 wymaga 236,
0,40 wymaga 314. Przy obecnych 64 parach
wykrywalna różnica to około 15.7 pp przy
udziale niezgodności 0,20 i 19.2 pp przy
0,30. Więc wynik zerowy ready-set na 64 zadaniach i sufit night9 na 32
zadaniach nie oddzielą efektu kolejności 10 pp od zera; v13, które chce
takiego twierdzenia, potrzebuje rzędu 160-240 zadań sparowanych przy
wiarygodnej niezgodności albo trudniejszego zestawu zadań podnoszącego
niezgodność, zanim jakakolwiek optymalizacja harmonogramu zacznie mieć
znaczenie. To przybliżenie normalne, nie dokładne obliczenie mocy, a
niezgodność jest założona, nie zmierzona, bo ramiona ledwo się różniły:
sparowane niezgodności research przeciw persona były zgodne z różnicą netto
1 z 64.

## Granice

Cztery modele, cztery mianowniki: 64 zadania, 17 prac, 64 pozycje
i 192 ocen, 468 twierdzeń puli. OPTIMAL to twierdzenie o
każdym modelu tak, jak zapisany, nie o eksperymencie. Długość promptu i
obciążenie czytania to wskaźniki zastępcze. Czasy harmonogramu to założenia
z wrażliwością, nie pomiary. Ten plik wyników raportuje tylko transzę
optymalizacji; czy sekcja manuskryptu używa tych liczb, mówi
manuskrypt, nie ten plik.
