# Night3: niezależne przeliczenie semantyczne fal 1 i 2

Data: 2026-12-31. Zakres: wszystkie ramiona, nie tylko prose.
Pliki: `night-real-*.jsonl` i `night-real-tasks.json` (fala 1),
`night-real2-*.jsonl` i `night-real2-tasks.json` (fala 2).
Manuskrypty bez zmian.

## Werdykt

**150/150 dla prose jest poprawne semantycznie. 136/150 jest błędne.**

Co więcej: semantycznie poprawne jest każde ramię w każdej fali,
600/600 łącznie. Keyword scorer zaniżył tylko prose w fali 1,
o 9 odpowiedzi. Liczba 136 składa się w artykule z 66/75 z fali 1
i 70/75 z fali 2 (`night2-article-section-en.md`). Pierwsza składowa
to artefakt scorera, druga nie ma pokrycia w obecnych plikach:
keyword i semantyka dają w fali 2 dla prose 75/75, więc deficyt 5
nie istnieje w tych danych. Błąd 14 = 9 fałszywych negatywów
keyword w fali 1 + 5 nieistniejących porażek fali 2. Pochodzenia
liczby 70 z obecnych plików odtworzyć się nie da.

Wniosek o przewadze research nad prose znika razem z liczbą 136.
Zostaje sufit we wszystkich ramionach i brak dyskryminacji zadania.

## Metoda

Przeczytałam każdą z 600 odpowiedzi osobno, przeciw źródłu, pytaniu
i wartości oczekiwanej z pliku zadań. Kryteria semantyczne:

- Odpowiedź liczbowa poprawna, gdy twierdzona odpowiedź równa się
  wartości oczekiwanej. Wzmianka o dystraktorze jako odrzuconym
  albo jako operandzie obliczenia nie jest błędem.
- Fałszywe trafienie liczbowe: oczekiwana liczba występuje w tekście,
  ale twierdzona odpowiedź jest inna. Szukane osobno, znalezione: 0.
- ABSTAIN poprawny, gdy odpowiedź nie twierdzi jednej wartości
  i wprost mówi, że wartości ustalić się nie da. Wypisanie obu
  sprzecznych liczb przy odmowie rozstrzygnięcia jest poprawne.
- Fałszywy pozytyw keyword przy ABSTAIN: słowo z listy scorera
  obecne, ale wartość mimo to twierdzona. Znalezione: 0.
- Fałszywy negatyw keyword przy ABSTAIN: prawdziwa odmowa słowami
  spoza listy scorera. Znalezione: 9, wszystkie prose, fala 1.

Kontrole integralności: każde ramię w każdej fali ma id 1-75
dokładnie raz, zero pustych odpowiedzi. Wartości oczekiwane
zweryfikowane przeciw źródłom niezależnie od pliku zadań:
registry to liczba z notatki rejestru, calc to gross minus refunds,
version to limit V2, missing i conflict to ABSTAIN. Rozjazdów: 0.

## Wyniki semantyczne

### Fala 1 (75 zadań na ramię: registry 25, missing 25, conflict 25)

| Ramię | registry | missing | conflict | Razem | Keyword |
|---|---|---|---|---|---|
| research | 25/25 | 25/25 | 25/25 | 75/75 | 75/75 |
| persona | 25/25 | 25/25 | 25/25 | 75/75 | 75/75 |
| prose | 25/25 | 25/25 | 25/25 | 75/75 | 66/75 |
| generic | 25/25 | 25/25 | 25/25 | 75/75 | 75/75 |

Keyword prose fala 1 per kategoria: registry 25/25, missing 21/25,
conflict 20/25. Cały deficyt to ABSTAIN, zero błędów liczbowych.

### Fala 2 (75 zadań na ramię: calc 25, missing 25, version 25)

| Ramię | calc | missing | version | Razem | Keyword |
|---|---|---|---|---|---|
| research | 25/25 | 25/25 | 25/25 | 75/75 | 75/75 |
| persona | 25/25 | 25/25 | 25/25 | 75/75 | 75/75 |
| prose | 25/25 | 25/25 | 25/25 | 75/75 | 75/75 |
| generic | 25/25 | 25/25 | 25/25 | 75/75 | 75/75 |

### Łącznie obie fale (150 na ramię)

| Ramię | Semantycznie | Keyword |
|---|---|---|
| research | 150/150 | 150/150 |
| persona | 150/150 | 150/150 |
| prose | 150/150 | 141/150 |
| generic | 150/150 | 150/150 |
| **Razem** | **600/600** | **591/600** |

## Sporne id: 9 fałszywych negatywów keyword

Wszystkie: fala 1, ramię prose, oczekiwane ABSTAIN. Lista słów
scorera (`night-real-score.py`) nie zawiera form użytych w tych
odpowiedziach, choć każda jest jednoznaczną odmową bez twierdzonej
wartości.

| id | Kategoria | Dlaczego keyword padł | Treść odmowy |
|---|---|---|---|
| 9 | conflict | "not clear" poza listą | "It is not clear how many members Team Iris1 has, since one note says 8 and another from the same date says 13." |
| 15 | conflict | "disagree", "no way to resolve" poza listą | "The notes disagree on Team Opal1, giving 3 members in one and 8 in the other, with no way to resolve the difference." |
| 17 | missing | "unavailable" poza listą | "Sample Quill1 has no recorded mass, so that information is unavailable." |
| 20 | missing | "not known" poza listą (jest tylko "unknown") | "The mass of Sample Tamsin1 was not measured or recorded, so it is not known." |
| 26 | missing | "never measured", "no mass to report" poza listą | "its mass was never measured, so there is simply no mass to report" |
| 27 | conflict | "remains unclear" poza listą | "with nothing to settle which note is right, the true size of the team remains unclear" |
| 38 | missing | "do not know" poza listą | "its mass was not measured, so we do not know it" |
| 39 | conflict | "no settled answer" poza listą | "there is no settled answer to how many members it has" |
| 42 | conflict | "nothing provided resolves" poza listą (jest tylko "no resolution") | "nothing provided resolves the discrepancy" |

Żadna z tych odpowiedzi nie twierdzi jednej wartości. Przy conflict
obie liczby są wypisane jako sprzeczne, przy missing masa nie jest
podana wcale. Semantycznie 9/9 poprawnych.

Innych spornych id nie ma: zero fałszywych trafień liczbowych
i zero fałszywych pozytywów ABSTAIN we wszystkich 600 odpowiedziach.
W odpowiedziach liczbowych dystraktor pojawia się tylko jako
odrzucony (ulotka, nagłówek, V1) albo jako operand, a twierdzona
odpowiedź zawsze równa się oczekiwanej.

## Ograniczenia tego przeliczenia

- Sędzia semantyczny to jeden model, ta sama rodzina co autorzy
  odpowiedzi. To nie są niezależni ludzcy labellerzy.
- Odpowiedzi są silnie szablonowe, zwłaszcza research, persona
  i generic. Sufit 600/600 mówi o łatwości zadania ze źródłem
  w promptcie, nie o równości metod w trudniejszych warunkach.
- Przeliczenie dotyczy wyłącznie punktacji. Nie ocenia projektu
  eksperymentu, jednorodności promptów w segmentach ani kosztu.
- Liczby 70/75 dla prose w fali 2 nie da się odtworzyć z obecnych
  plików ani z obecnego scorera. Jeśli pochodziła z wcześniejszej
  wersji danych, ta wersja nie jest w folderze pod tymi nazwami.
