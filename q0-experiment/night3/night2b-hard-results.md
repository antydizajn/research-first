# Night2b hard: scoring semantyczny, fala 2, zadania G01-S10

## Metoda

- Zadania: 20 rekordów G01-G10 i S01-S10 z `night2-hard-tasks.jsonl`.
- Ramiona: generic, persona, prose, research, po 20 odpowiedzi z plików `night2b-arm-*-answers.jsonl`, razem 80 ocen.
- Scoring z przetasowanymi kodami: dla każdego zadania cztery odpowiedzi przetasowano osobno generatorem o ziarnie 20261233 i oznaczono kodami A-D w tej losowej kolejności. Mapowanie kodów na ramiona odkodowano po wystawieniu ocen 1/0.
- Kryterium: wyłącznie `semantic_scoring_rule_pl` i `expected_answer_pl` danego zadania, ocena semantyczna, nie dopasowanie dosłowne. Pełny punkt to 1. Reguła przewidująca co najwyżej połowę punktu za odpowiedź niepełną daje w skali binarnej 0, bo połowa nie jest pełnym spełnieniem reguły.
- Decyzje graniczne, jawnie: w S06 odpowiedź ponad 100 planet policzono jako konsekwencję liczbową zgodną z około 110 z reguły, a w S09 przedziały wewnątrz zakresu około 19-22 tysięcy, z mechanizmem sporu o kryteria, policzono jako pełne. W ocenianych odpowiedziach abstynencji nie było.
- Wynik szczegółowy: `night2b-hard-scores.jsonl`, pola `id`, `arm`, `correct`, `reason_pl`, 80 wierszy.

## Wyniki fala 2

| Ramię | Poprawne | Odsetek | Przedział Wilsona 95% |
|---|---:|---:|---:|
| generic | 20/20 | 100,0% | 83,9%-100,0% |
| persona | 20/20 | 100,0% | 83,9%-100,0% |
| prose | 20/20 | 100,0% | 83,9%-100,0% |
| research | 20/20 | 100,0% | 83,9%-100,0% |

Wszystkie różnice parami w fali 2 wynoszą 0,0 punktu procentowego. To ponownie efekt sufitu: zadania G01-S10 nie rozróżniły ramion. Wynik 20/20 jest zgodny z prawdziwą skutecznością od około 83,9% wzwyż, więc zerowa różnica w próbie nie dowodzi równości ramion poza próbą.

## Wynik połączony fala 1 i fala 2

Fala 1 to pierwsze 20 zadań H01-N10 z `night2-hard-scores.jsonl`, każde ramię 20/20. Po dodaniu fali 2 każde ramię ma 40 zadań.

| Ramię | Fala 1 | Fala 2 | Razem | Odsetek | Przedział Wilsona 95% dla razem |
|---|---:|---:|---:|---:|---:|
| generic | 20/20 | 20/20 | 40/40 | 100,0% | 91,2%-100,0% |
| persona | 20/20 | 20/20 | 40/40 | 100,0% | 91,2%-100,0% |
| prose | 20/20 | 20/20 | 40/40 | 100,0% | 91,2%-100,0% |
| research | 20/20 | 20/20 | 40/40 | 100,0% | 91,2%-100,0% |

Połączenie fal nie zmienia wniosku: 40/40 w każdym ramieniu, różnice parami 0,0 punktu procentowego, sufit na całym zestawie 40 zadań. Przedział Wilsona dla 40/40, 91,2%-100,0%, pokazuje tylko, że przy tej próbie prawdziwa skuteczność każdego ramienia mogłaby być wyraźnie poniżej 100%. Nie jest to dowód, że research-first nie pomaga, ani dowód, że pomaga. Test na tych zadaniach nie miał mocy rozróżniającej, bo wszystkie ramiona odpowiedziały poprawnie na wszystko.

## Koszt na poprawną odpowiedź

Koszt liczony jako suma z odpowiedzi ramienia podzielona przez liczbę poprawnych. Znaki: prompt i odpowiedź osobno oraz razem, z pól `chars_prompt` i `chars_answer`. Retrieval: liczba zdarzeń z `retrieval_events` (lista liczona po elementach, liczba wprost). Czasu ściennego i tokenów w plikach odpowiedzi nie ma, więc koszt jest tu tylko w wywołaniach narzędzi, zdarzeniach retrieval i znakach.

Fala 2, mianownik 20 poprawnych na ramię:

| Ramię | tool_calls razem | tool_calls / poprawna | retrieval razem | retrieval / poprawna | znaki promptu / poprawna | znaki odpowiedzi / poprawna | znaki razem / poprawna |
|---|---:|---:|---:|---:|---:|---:|---:|
| generic | 0 | 0,00 | 0 | 0,00 | 156,15 | 436,10 | 592,25 |
| persona | 0 | 0,00 | 0 | 0,00 | 156,15 | 673,95 | 830,10 |
| prose | 0 | 0,00 | 0 | 0,00 | 156,15 | 774,05 | 930,20 |
| research | 21 | 1,05 | 20 | 1,00 | 156,15 | 576,60 | 732,75 |

Fala 1 i fala 2 razem, mianownik 40 poprawnych na ramię, koszty z plików odpowiedzi obu fal:

| Ramię | tool_calls razem | tool_calls / poprawna | retrieval razem | retrieval / poprawna | znaki promptu / poprawna | znaki odpowiedzi / poprawna | znaki razem / poprawna |
|---|---:|---:|---:|---:|---:|---:|---:|
| generic | 0 | 0,00 | 0 | 0,00 | 154,23 | 388,70 | 542,93 |
| persona | 0 | 0,00 | 0 | 0,00 | 154,23 | 534,40 | 688,63 |
| prose | 0 | 0,00 | 0 | 0,00 | 154,23 | 630,35 | 784,58 |
| research | 48 | 1,20 | 43 | 1,08 | 154,23 | 467,05 | 621,28 |

Przy równym wyniku najtańsze w znakach było ramię generic. Research dokładało w fali 2 średnio 1,05 wywołania narzędzia i 1,00 zdarzenia retrieval na poprawną odpowiedź, a w obu falach razem 1,20 wywołania i 1,08 zdarzenia retrieval na poprawną, bez zysku punktowego, bo zysku nie było gdzie pokazać przy suficie. Koszt dodatkowej poprawnej odpowiedzi względem najlepszego innego ramienia jest tu nieokreślony, bo różnica liczby poprawnych wynosi 0. To opis kosztu w tej próbie, nie dowód, że retrieval nie pomaga na zadaniach trudniejszych albo spoza sufitu.

## Granice

- Gold zastępczy: `expected_answer_pl` i reguły są autorskim gold zastępczym (surrogate), nie niezależną ludzką etykietą referencyjną. Błąd golda albo reguły przechodzi wprost do ocen.
- Jedna rodzina modelu: ramiona, autor zadań i scorer pochodzą z jednej rodziny modelu, więc wspólne ślepe punkty i zgodność stylów mogą zawyżać wyniki i tłumić różnice między ramionami.
- Brak ludzi: ludzcy labellerzy 0. Scoring wykonał model według reguł, bez niezależnych ludzkich labellerów i bez miary zgodności między oceniającymi. Decyzje graniczne S06 i S09 są decyzjami tego scorera, nie zweryfikowaną etykietą.
- Sufit i mała próba: n=20 zadań na ramię w fali 2 i n=40 po połączeniu, te same zadania we wszystkich ramionach. Szerokie przedziały Wilsona i sufit 100% ograniczają wnioski do stwierdzenia braku rozróżnienia na tym zestawie.
- Ślepota częściowa z natury materiału: odpowiedzi ze źródłami URL i stylem retrieval zdradzają ramię research mimo przetasowania kodów A-D, więc ślepota dotyczyła etykiet i kolejności, nie wszystkich cech treści.
