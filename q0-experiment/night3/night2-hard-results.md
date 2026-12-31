# Night2 hard: scoring semantyczny, pierwsze 20 zadań

## Metoda

- Zadania: pierwsze 20 rekordów z `night2-hard-tasks.jsonl` (H01-H10, N01-N10) spośród 40.
- Ramiona: generic, persona, prose, research, po 20 odpowiedzi, razem 80 ocen.
- Scoring ślepy co do ramion: dla każdego zadania cztery odpowiedzi przetasowano osobno generatorem o ziarnie 20261231 i oznaczono kodami A-D w tej losowej kolejności. Mapowanie kodów na ramiona odkodowano dopiero po wystawieniu ocen 1/0.
- Kryterium: wyłącznie `semantic_scoring_rule_pl` i `expected_answer_pl` danego zadania. Abstynencja liczona jako poprawna tylko tam, gdzie reguła zadania tak stanowi. W ocenianych odpowiedziach abstynencji nie było.
- Wynik szczegółowy: `night2-hard-scores.jsonl`, pola `id`, `arm`, `correct`, `reason_pl`, 80 wierszy.

## Wyniki

| Ramię | Poprawne | Odsetek | Przedział Wilsona 95% |
|---|---:|---:|---:|
| generic | 20/20 | 100,0% | 83,9%-100,0% |
| persona | 20/20 | 100,0% | 83,9%-100,0% |
| prose | 20/20 | 100,0% | 83,9%-100,0% |
| research | 20/20 | 100,0% | 83,9%-100,0% |

Wszystkie różnice parami wynoszą 0,0 punktu procentowego: generic-persona 0,0 pp, generic-prose 0,0 pp, generic-research 0,0 pp, persona-prose 0,0 pp, persona-research 0,0 pp, prose-research 0,0 pp.

To jest efekt sufitu na tym wycinku: test w pierwszych 20 zadaniach nie rozróżnił ramion. Przedział Wilsona pokazuje, że 20/20 jest zgodne z prawdziwą skutecznością od około 83,9% wzwyż, więc zerowa różnica w próbie nie dowodzi równości ramion poza próbą.

## Koszt na poprawną odpowiedź

Koszt liczony jako suma z 20 odpowiedzi ramienia podzielona przez liczbę poprawnych (20). Znaki: prompt i odpowiedź osobno oraz razem, z pól `chars_prompt` i `chars_answer`. Retrieval: liczba zdarzeń z `retrieval_events` (lista liczona po elementach, liczba wprost).

| Ramię | tool_calls razem | tool_calls / poprawna | retrieval razem | retrieval / poprawna | znaki promptu / poprawna | znaki odpowiedzi / poprawna | znaki razem / poprawna |
|---|---:|---:|---:|---:|---:|---:|---:|
| generic | 0 | 0,00 | 0 | 0,00 | 152,3 | 341,3 | 493,6 |
| persona | 0 | 0,00 | 0 | 0,00 | 152,3 | 394,9 | 547,2 |
| prose | 0 | 0,00 | 0 | 0,00 | 152,3 | 486,7 | 639,0 |
| research | 27 | 1,35 | 23 | 1,15 | 152,3 | 357,5 | 509,8 |

Przy równym wyniku 20/20 najtańsze w znakach odpowiedzi było ramię generic, a research dokładało średnio 1,35 wywołania narzędzia i 1,15 zdarzenia retrieval na poprawną odpowiedź bez zysku punktowego na tym wycinku. To opis kosztu w tej próbie, nie dowód, że retrieval nie pomaga na zadaniach trudniejszych albo spoza sufitu.

## Granice

- Gold zastępczy: `expected_answer_pl` i reguły są autorskim gold zastępczym (surrogate), nie niezależną ludzką etykietą referencyjną.
- Jedna rodzina modelu: wszystkie ramiona i scorer pochodzą z jednej rodziny modelu, więc zgodność stylów i ślepych punktów może zawyżać wyniki i tłumić różnice.
- Mała próba: n=20 zadań na ramię, tylko pierwsze 20 z 40, bez losowania z puli. Szeroki przedział Wilsona i efekt sufitu ograniczają wnioski.
- Brak ludzkich labellerów: scoring wykonał model według reguł, bez niezależnych ludzkich labellerów i bez miary zgodności między oceniającymi.
- Ślepota częściowa z natury materiału: odpowiedzi ze źródłami URL zdradzają styl ramienia research mimo przetasowania kodów, więc ślepota dotyczyła etykiet i kolejności, nie wszystkich cech treści.
