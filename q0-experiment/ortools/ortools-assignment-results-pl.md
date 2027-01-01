# Przydział oceniających CP-SAT, ślepa ankieta human-eval v2, 2026-12-31

Rzeczywisty przydział, nie tylko model projektowy: 64 pozycje ankiety v2
(`human-eval-v2-app/items.json`, tylko ślepe identyfikatory) są przydzielone
do 12 slotów oceniających, po 16 pozycji na osobę, dokładnie 3 oceny na
pozycję, 192 oceny razem, a każda para oceniających wspólnie ocenia
najwyżej 4 pozycje. Obciążenie czytania to znaki pytania i odpowiedzi,
średnio 4146.25 na osobę. Cel: minimalizacja największego
odchylenia obciążenia od średniej.

## Dowód

Solver OR-Tools 9.15.6755 CP-SAT, 8 wątków, ziarno 20261231, uruchomiony
jako `./ortools-venv/bin/python ortools-assignment.py`. Status
**OPTIMAL**: przeskalowana funkcja celu 9
równa się najlepszemu ograniczeniu 9, więc żaden
przydział spełniający wszystkie ograniczenia nie ma mniejszego maksymalnego
odchylenia obciążenia. Czas 478.694 s, 65800 gałęzi,
18329 konfliktów. OPTIMAL jest twierdzeniem o tym modelu, nie
o jakości ocen.

## Wynik i porównanie z metodą zachłanną

| metoda | rozstęp obciążenia, znaki | maks. odchylenie, znaki | maks. wspólne oceny pary | pary ponad limit 4 |
|---|---:|---:|---:|---:|
| CP-SAT optimum | 1 | 0.75 | 4 | 0 |
| zachłanna, najdłuższe najpierw | 46 | 34.25 | 16 | 12 |
| zachłanna, z limitem par | nie ukończyła przydziału | - | - | - |

Obciążenia oceniających CP-SAT, posortowane: [4146, 4146, 4146, 4146, 4146, 4146, 4146, 4146, 4146, 4147, 4147, 4147].
Odchylenie standardowe obciążenia 0.43 znaków wobec
19.78 znaków dla metody zachłannej. Rozkład wspólnych ocen
dla 66 par, liczba par według wspólnych pozycji:
{'0': 1, '1': 8, '2': 12, '3': 20, '4': 25}, średnio 2.909 wspólnych
pozycji na parę. Zwykła metoda zachłanna równoważy obciążenie prawie tak
samo dobrze, ale koncentruje wspólne oceny daleko ponad limit, więc nie
jest dopuszczalnym przydziałem przy podanych ograniczeniach; limit par
jest ograniczeniem, którego metoda zachłanna nie widzi.

## Ślepe kody i pliki

`ortools-assignment-blind.csv` jest publicznym plikiem przydziału: 192
wiersze, kolumny rater_code, position, assignment_code, blind_id. Nie
zawiera nazw ramion, identyfikatorów zadań ani nazw zbiorów, co sprawdza
asercja w skrypcie. Każda osoba oceniająca dostaje jeden kod oceniającego
i 16 kodów przydziału w wymieszanej kolejności prezentacji. SHA-256 pliku
CSV: `0b6dbc16f0dff44867ec5e0c487ea3d3154faff5c60d0eb0abe6dc6a1b29fd0e`. Mapa łącząca kody z wewnętrznymi slotami
oceniających oraz ziarno kodów jest trzymana w osobnym pliku lokalnym poza
katalogiem artykułu i nie jest publikowana; skrypt odmawia zapisania jej
w tym katalogu.

## Granice, wprost

Balans ramion na osobę nie jest wymuszony ani zweryfikowany: mapy ramion
i złota pozostają zapieczętowane w zmiennych środowiskowych wdrożenia, nie
zostały odczytane ani odtworzone na potrzeby tego przydziału, więc 16
pozycji jednej osoby mogłoby w zasadzie przechylać się ku jednemu ramieniu.
Wymuszenie 4 pozycji z każdego ramienia na osobę wymagałoby odpieczętowania
tej mapy do solvera. Obciążenie czytania jest przybliżeniem, nie trudnością.
Kody nie dowodzą, że 12 kodów to 12 różnych osób, a przydział nie został
jeszcze rozesłany: niezależnych ocen ludzkich tych pozycji nadal jest zero.
Ta transza nie edytowała żadnego manuskryptu i nic nie wypchnęła.
