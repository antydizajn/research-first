# Symulacja przydziału oceniających CP-SAT, protokół v13, 2026-12-31

Symulacja dla sekcji 5 pliku `PROTOCOL-v13-PL.md`, nie rzeczywisty
przydział i nie dane konfirmacyjne. Model to 312 zadań w 2 ramionach,
624 rekordy, 16 oceniających, dokładnie 2 oceniające na rekord, 78
rekordów na osobę, 1248 ocen, żadna oceniająca nie widzi obu ramion
tego samego zadania, więc każde zadanie zajmuje 4 różne osoby, a
każda para oceniających wspólnie ocenia najwyżej 8 rekordów przy
średniej 5,2 wspólnych ocen na parę dla 120 par. Cel: minimalizacja
największego odchylenia obciążenia czytania od średniego obciążenia,
przeskalowana przez 16 dla całkowitoliczbowości. Długości rekordów są
symulowane bootstrapem z ziarnem 20261231 z 64 zaobserwowanych
długości pytania i odpowiedzi ślepej ankiety human-eval v2 (średnio
259.14 znaków); długości symulowane mają średnią
254.59 znaków, odchylenie 167.6,
zakres 42 do 582, średnie
obciążenie 19858.375 znaków na osobę. Ta populacja długości
jest założeniem: rekordy v13 mogą być dłuższe, a od długości zależy
tylko cel balansu, nie ograniczenia kombinatoryczne.

## Dowód

Solver OR-Tools 9.15.6755 CP-SAT, 8 wątków, ziarno 20261231,
limit czasu 300 s, uruchomiony jako
`../../ortools-venv/bin/python v13-assignment-simulation.py` z tego
katalogu. Status **OPTIMAL**: przeskalowana funkcja celu
10 równa się najlepszemu ograniczeniu
10, maksymalne odchylenie obciążenia
0.625 znaku i rozstęp obciążenia
1 znak. Czas 19.078 s,
244223 gałęzi, 0 konfliktów. Konstrukcja i dowód
są rozdzielone: podpowiedź pochodzi z losowanej zachłannej konstrukcji
świadomej ograniczeń i lokalnego przeszukiwania zamianami, a model
niesie poprawne redundantne ograniczenie dev co najmniej
10, bo największe obciążenie jest co
najmniej sufitem średniego obciążenia. Zrównanie funkcji celu z tym
ograniczeniem jest dowodem optymalności: żaden przydział spełniający
wszystkie ograniczenia nie równoważy obciążenia lepiej, dla tych
symulowanych długości. OPTIMAL jest twierdzeniem o tym modelu, nie o
jakości ocen, a argument z ograniczeniem nie pokazuje, że samo
przeszukiwanie CP-SAT znalazłoby ten przydział bez podpowiedzi.

## Wynik i porównanie z metodą zachłanną

| metoda | dopuszczalna | rozstęp obciążenia, znaki | maks. odchylenie, znaki | maks. wspólne oceny pary | pary ponad limit 8 | naruszenia zakazu obu ramion |
|---|---|---:|---:|---:|---:|---:|
| CP-SAT z podpowiedzią | tak | 1 | 0.625 | 8 | 0 | 0 |
| zachłanna, najdłuższe najpierw, tylko kwoty | nie | 22 | 13.375 | 78 | 8 | 68 |
| zachłanna świadoma ograniczeń, deterministyczna | nie, ślepy zaułek po 623 z 624 rekordów | - | - | - | - | - |
| zachłanna świadoma ograniczeń, najlepsza z 200 losowanych restartów (120 ukończonych) | tak | 80 | 41.375 | 8 | 0 | 0 |

Obciążenia oceniających CP-SAT, posortowane: [19858, 19858, 19858, 19858, 19858, 19858, 19858, 19858, 19858, 19858, 19859, 19859, 19859, 19859, 19859, 19859].
Odchylenie standardowe obciążenia 0.484 znaków wobec
22.795 znaków dla najlepszej losowanej metody zachłannej.
Rozkład wspólnych ocen dla 120 par, liczba par według wspólnych
rekordów: {'1': 1, '2': 6, '3': 15, '4': 20, '5': 26, '6': 18, '7': 24, '8': 10}, średnio
5.2 wspólnych rekordów na parę. Liczby rekordów
jednego ramienia na osobę w symulacji, posortowane, nie wymuszane w
solverze: [31, 36, 36, 37, 38, 38, 39, 39, 39, 39, 40, 41, 41, 42, 43, 45] z 78, wobec zrównoważonych 39, więc surowość oceniającej jest częściowo zmieszana z ramieniem dla estimandu sparowanej różnicy, dopóki zamrożony projekt nie ograniczy niezbalansowania na osobę albo z góry nie określi korekty efektu oceniającej albo analizy wrażliwości; samo raportowanie liczb po odpieczętowaniu tego zmieszania nie usuwa. Zwykła metoda
zachłanna równoważy obciążenie dobrze tylko przez zapadnięcie się na
stałe pary oceniających i łamanie zakazu obu ramion; deterministyczna
wersja świadoma ograniczeń wpada w ślepy zaułek; losowane restarty
znajdują przydziały dopuszczalne, ale równoważą obciążenie około
66 razy gorzej niż wynik CP-SAT z podpowiedzią. Limit par i zakaz
są ograniczeniami, których metoda zachłanna nie widzi z wyprzedzeniem.

Wrażliwość, tylko metoda zachłanna i lokalne przeszukiwanie, bez
CP-SAT: bootstrap z drugim ziarnem ukończył
128 z 200 restartów i osiągnął rozstęp
obciążenia 3 znaków,
maks. parę 8,
naruszenia zakazu 0;
długości jednostajne 200 do 2000 znaków ukończyły
139 z 200 restartów i osiągnęły rozstęp
3 znaków, maks. parę
8, naruszenia zakazu
0. Dopuszczalność w
tej skali nie jest artefaktem jednego losowania długości.

## Pliki i granice, wprost

`v13-assignment-simulated.csv` zawiera symulowany przydział: 1248
wierszy, slot oceniającej, wymieszana pozycja, symulowany ślepy
identyfikator rekordu, symulowany ślepy identyfikator pary zadania i
długość. Identyfikator pary zadania jest tym, czego zakaz obu ramion
potrzebuje na wejściu solvera; nie ujawnia, który rekord jest którym
ramieniem. SHA-256: `8584511888c504a23f98e4b3fb5bced570820da7ee1c468300e6136f723b7bf3`.
`v13-assignment-raw.json` zawiera każdą liczbę powyżej. Granice:
długości są bootstrapowane z innej, mniejszej ankiety; balans ramion
na osobę jest raportowany, nie wymuszany, zgodnie z decyzją protokołu,
żeby nie odpieczętowywać mapy ramion do kroku przydziału; obciążenie
czytania jest przybliżeniem, nie trudnością; 16 slotów nie dowodzi 16
różnych osób; przydział adjudykacji nie jest tu symulowany; a ta
symulacja nie licencjonuje żadnego twierdzenia o zamrożonym przebiegu,
którego przydział trzeba przeliczyć na prawdziwych ogołoconych
rekordach z receiptem wersji solvera, ziarna i ograniczenia funkcji
celu. Ta transza nie edytowała żadnego manuskryptu ani protokołu i nic
nie wypchnęła.
