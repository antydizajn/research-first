# Harmonogram rekrutacji oceniających CP-SAT i opcje budżetowe, protokół v13, 2026-12-31

Transza 11. Symulacja i wycena do sekcji 5-7 `PROTOCOL-v13-PL.md`, nie
prawdziwa rekrutacja, nie dane konfirmacyjne, żaden plik protokołu ani
manuskryptu nie został edytowany. Wejścia z protokołu, wszystkie jako
propozycje niezamrożone: 16 osób oceniających, 78 rekordów na osobę, 1248
ocen, 4 minuty na ocenę, okno rekrutacji h 4-28 czasu upływającego, okno
oceniania h 28-76. Założenia dodane tutaj i oznaczone: jeden płatny
60-minutowy onboarding prowadzony przez koordynatorkę na osobę, ocenianie
podzielone na 3 sesje po 104 minuty, najwyżej 8 osób oceniających
równocześnie, koordynatorka onboarduje jedną osobę naraz oraz syntetyczne
okna dostępności z ziarnem 20261231 (3 okna po 4 h w fazie rekrutacji, 4
okna po 8 h w fazie oceniania na osobę). Okna to nie prawdziwi ludzie;
16 slotów nie dowodzi 16 różnych osób, a wydajność rekrutacji jest
wyceniona osobno poniżej, nie modelowana jako rozwiązana.

## Wynik harmonogramu

CP-SAT (OR-Tools 9.15.6755, 8 workerów, ziarno 20261231),
status **OPTIMAL**, cel 277212060 równy najlepszej
granicy 277212060, czas 0.149 s, 18
gałęzi, 0 konfliktów. Cel jest leksykograficzny: najpierw
makespan oceniania, potem suma czasów zakończenia onboardingów.
Optymalny makespan to 46.20 h czasu upływającego,
wewnątrz deadline h 76, a ostatni onboarding kończy się o
21.00 h, wewnątrz deadline rekrutacji h 28.
OPTIMAL to twierdzenie o tym modelu na syntetycznych oknach, nie o tym,
że prawdziwi ludzie się stawią.

Greedy earliest-fit na siatce 15 minut, osoby w kolejności slotów, te
same okna i limity: wykonalny, makespan 46.23 h, ostatni onboarding kończy się 22.00 h. Greedy praktycznie remisuje tu z
CP-SAT, więc jak w sekcji 6 wartością jest dowód, że żaden harmonogram
nie pobije makespanu przy tych oknach, oraz dowody niewykonalności w
wierszach wrażliwości, a nie lepszy harmonogram. Cel makespanu
front-loaduje sesje w najwcześniejsze okna; zapas wobec deadline h 76
wynika w tej symulacji z dostępności, a rozłożenie pracy ze względu na
zmęczenie albo zabezpieczenie wypadnięć nie jest modelowane.

| slot | onboarding, h | sesje oceniania, h |
|---|---|---|
| R01 | 14.00-15.00 | 32.73-34.47, 34.47-36.20, 31.00-32.73 |
| R02 | 10.00-11.00 | 28.00-29.73, 29.73-31.47, 34.20-35.93 |
| R03 | 20.00-21.00 | 35.00-36.73, 36.73-38.47, 38.47-40.20 |
| R04 | 9.00-10.00 | 36.00-37.73, 37.73-39.47, 39.47-41.20 |
| R05 | 17.00-18.00 | 41.00-42.73, 42.73-44.47, 44.47-46.20 |
| R06 | 16.00-17.00 | 31.00-32.73, 32.73-34.47, 34.47-36.20 |
| R07 | 13.00-14.00 | 40.00-41.73, 43.47-45.20, 41.73-43.47 |
| R08 | 5.00-6.00 | 29.00-30.73, 30.73-32.47, 32.47-34.20 |
| R09 | 11.00-12.00 | 29.00-30.73, 30.73-32.47, 32.47-34.20 |
| R10 | 8.00-9.00 | 34.20-35.93, 30.73-32.47, 29.00-30.73 |
| R11 | 15.00-16.00 | 39.73-41.47, 41.47-43.20, 38.00-39.73 |
| R12 | 12.00-13.00 | 33.00-34.73, 34.73-36.47, 36.47-38.20 |
| R13 | 4.00-5.00 | 29.00-30.73, 30.73-32.47, 32.47-34.20 |
| R14 | 18.00-19.00 | 42.73-44.47, 44.47-46.20, 41.00-42.73 |
| R15 | 6.00-7.00 | 29.00-30.73, 33.20-34.93, 31.47-33.20 |
| R16 | 7.00-8.00 | 29.00-30.73, 30.73-32.47, 32.47-34.20 |

Wrażliwość, każdy scenariusz rozwiązany ponownie CP-SAT:

| scenariusz | status | makespan h | ostatni onboarding h |
|---|---|---:|---:|
| rating_window_24h | OPTIMAL | 46.20 | 21.00 |
| rating_window_72h | OPTIMAL | 46.20 | 21.00 |
| onboarding_30min | OPTIMAL | 46.20 | 20.50 |
| onboarding_120min | INFEASIBLE | - | - |
| coordinator_cap_2 | OPTIMAL | 46.20 | 21.00 |
| min_per_label_2 | OPTIMAL | 43.60 | 21.00 |
| min_per_label_6 | OPTIMAL | 48.80 | 21.00 |
| recruitment_slip_to_h36 | OPTIMAL | 46.20 | 21.00 |

Wśród tych pojedynczych zmian wiąże tylko wiersz onboardingu 120 minut:
16 osób razy 2 godziny koordynatorki to 32 h wobec 24-godzinnego okna
rekrutacji, udowodnione INFEASIBLE przy 1 koordynatorce, a druga
koordynatorka, 24-godzinne okno oceniania i deadline rekrutacji
rozluźniony do h 36 zachowują ten sam optymalny makespan, natomiast
2 albo 6 minut na ocenę poruszają go do 43,60 h i 48,80 h. Wiersz
przesunięcia zachowuje okna dostępności losowane wewnątrz h 4-28
i ocenianie zaczynające się o h 28, a wiersz 72-godzinnego oceniania
zachowuje okna losowane wewnątrz h 28-76, więc żaden nie modeluje
zmiany, którą sugeruje jego nazwa. Harmonogram ma zapas; wiążą
przepustowość onboardingu koordynatorki i stawka płacy. Model oddaje
też koordynatorkę samemu onboardingowi, a tabela harmonogramu protokołu
przypisuje koordynatorkę do budowy puli zadań od h 4 do 16
i pieczętowania gold od h 16 do 19, więc ten harmonogram potrzebuje
osobnej albo przeharmonogramowanej koordynatorki wewnątrz tego
protokołu.

## Koszt: co opcje 10/50/200 zł ograniczają, a czego nie

Płatny czas 16 osób jest niezmienny względem harmonogramu przy stałej
liczbie osób i obciążeniu: ocenianie 83.2 h plus
onboarding 16.0 h to 99.2 h
niezależnie od ułożenia sesji, więc żaden harmonogram nie czyni
etykietowania tańszym; poruszają go tylko stawka, liczba osób, minuty na
ocenę albo niepłatny onboarding. Adjudykacja to osobna pula 4 osób w
protokole i jest tu wyceniona, nie harmonogramowana: przy odsetkach
rozjazdów 10/20/30 procent to
62/125/187
rekordów,
4.13/8.33/12.47
godzin oceniania plus 4.0 h
onboardingu puli przy tym samym założeniu 60 minut.

Sekcja 7 ogranicza opcje 10/50/200 zł do kosztu przyrostowego na
dodatkową poprawną odpowiedź między ramionami, około 312/1560/6240 zł
łącznego wydatku przyrostowego przy 31,2 oczekiwanych dodatkowych
poprawnych odpowiedziach, a koszt etykietowania raportuje łącznie poza
przyrostem, bo z konstrukcji jest niemal równy między ramionami. Przy
tym odczytaniu harmonogram powyżej jest wykonalny przy każdej opcji, a
opcje ograniczają wydatki ramion na tokeny i narzędzia, nie płace
oceniających. Wrzucenie płac oceniających do przyrostu byłoby błędem
kategorii wobec protokołu w obecnym brzmieniu.

Jeśli zamrożenie przedefiniuje opcję jako łączną kopertę na ludzkie
etykietowanie, stawka graniczna dla 16 osób to
3.15/15.73/62.9
zł/h dla kopert 312/1560/6240 zł, albo
3.75/18.75/75.0
zł/h licząc tylko czas oceniania przy niepłatnym onboardingu. Ponowne
rozwiązanie harmonogramu z każdą kopertą jako twardym ograniczeniem
budżetu, przy arytmetycznych scenariuszach stawek, które nie są
twierdzeniami o rynku:

| zł na dodatkową poprawną | koperta zł | 10 zł/h | 25 zł/h | 50 zł/h | 75 zł/h | 100 zł/h |
|---:|---:|---|---|---|---|---|
| 10 | 312 | INFEASIBLE | INFEASIBLE | INFEASIBLE | INFEASIBLE | INFEASIBLE |
| 50 | 1560 | OPTIMAL | INFEASIBLE | INFEASIBLE | INFEASIBLE | INFEASIBLE |
| 200 | 6240 | OPTIMAL | OPTIMAL | OPTIMAL | INFEASIBLE | INFEASIBLE |

INFEASIBLE jest tam dowodem, nie porażką przeszukiwania: stałe płatne
godziny razy stawka już przekraczają kopertę, więc żadne ułożenie okien
się w niej nie zmieści. Przy 50 zł/h 16 osób kosztuje
4960.0 zł, czyli
158.97 zł na
oczekiwaną dodatkową poprawną odpowiedź, gdyby błędnie wrzucić to do
przyrostu, między opcjami 50 a 200; pełna tabela stawek jest w
`v13-cost-schedule-raw.json`.

Wydajność rekrutacji to niemodelowane ryzyko: żeby potwierdzić 16 osób
przy wydajnościach akceptacji 0,5/0,7/0,9, koordynatorka musi
skontaktować się w oczekiwaniu z około
32.0/22.9/17.8
osobami, przed wypadnięciami w 48-godzinnym oknie oceniania, których ten
model nie wycenia ani nie harmonogramuje. Osoba rezerwowa kosztuje
godzinę onboardingu plus obciążenie ocenianiem faktycznie na nią
przesunięte i łamie równe obciążenie 78 rekordów oraz limit par z
symulacji przydziału, chyba że przydział zostanie przeliczony.

## Pliki i ograniczenia

`v13-cost-schedule.py` to kod, uruchamiany jako
`../../ortools-venv/bin/python v13-cost-schedule.py` z tego folderu;
`v13-cost-schedule-raw.json` trzyma każdą liczbę powyżej, syntetyczne
okna i pełny harmonogram. Ograniczenia: dostępność jest wymyślona i
ziarnowana; minuty na ocenę, długość onboardingu, limit platformy i
wszystkie stawki to założenia albo scenariusze arytmetyczne, nie pomiary
ani dowody rynkowe; harmonogram adjudykacji, wypadnięcia, ponowne
szkolenie po oblanej bramce zgodności i uwaga koordynatorki poza
onboardingiem nie są modelowane; i nic tutaj nie zamraża opcji budżetu,
która pozostaje decyzją zamrożenia z walutą i datą cennika.
