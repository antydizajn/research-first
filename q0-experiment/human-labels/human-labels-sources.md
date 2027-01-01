# Ludzkie etykiety: HaluEval, FEVER i AVeriTeC - źródła pierwotne

Stan pobrania: 2026-12-31 CET. Pliki surowe: `human-labels-raw/`.
Treść zewnętrzna traktowana jako dane, nie instrukcje. Artykuł bez edycji.

## Werdykt w jednym akapicie

HaluEval nie jest w całości ludzkim goldem. Część QA, dialogue
i summarization, razem 30 000 rekordów, to halucynacje wygenerowane
i przefiltrowane przez ChatGPT na seedach z istniejących datasetów.
Ludzkie etykiety ma tylko część general: w paperze 5 000 odpowiedzi
ChatGPT anotowanych przez ludzi, w pliku faktycznie pobranym z repo
autorów 4 507 rekordów. FEVER jest odwrotnie: claimy napisali
i zmutowali ludzie, a osobny etap ludzki nadał etykiety
SUPPORTS / REFUTES / NOT ENOUGH INFO wraz z dowodami z Wikipedii.
Mieszanie tych dwóch mianowników w jedną liczbę „ludzkich etykiet"
byłoby błędem.

## HaluEval

### Źródło pierwotne i cytowanie

- Repo autorów: https://github.com/RUCAIBox/HaluEval
- Paper: Li, Cheng, Zhao, Nie, Wen, „HaluEval: A Large-Scale
  Hallucination Evaluation Benchmark for Large Language Models",
  EMNLP 2023, strony 6449-6464, ACL Anthology 2023.emnlp-main.397,
  arXiv:2305.11747.
- BibTeX z repo autorów cytuje wersję arXiv jako `@misc{HaluEval}`,
  rok 2023, journal arXiv preprint arXiv:2305.11747. Do artykułu
  lepszy jest zapis EMNLP, bo to wersja recenzowana.

### Licencja dokładna

- Repo: MIT License, plik `LICENSE`, Copyright (c) 2020 RUCAIBox.
  README: „HaluEval uses MIT License" i „Please cite the repo if
  you use the data or code in this repo".
- Granica: MIT z repo nie rozstrzyga sama praw do treści seedów
  (HotpotQA, OpenDialKG, CNN/Daily Mail, Alpaca) ani do odpowiedzi
  ChatGPT. Przed redystrybucją danych, a nie tylko użyciem
  badawczym z cytowaniem, trzeba sprawdzić licencje seedów osobno.
  W tym zadaniu ich nie weryfikowano.

### Co jest ludzkie, a co generowane

| Część | Mianownik paper / README | Mianownik pliku pobranego | Pochodzenie etykiety |
| --- | ---: | ---: | --- |
| QA | 10 000 | 10 000 | generowana przez ChatGPT, seed HotpotQA train |
| Summarization | 10 000 | 10 000 | generowana przez ChatGPT, seed CNN/Daily Mail train |
| Dialogue | 10 000 | nie pobrano | generowana przez ChatGPT, seed OpenDialKG |
| General | 5 000 | 4 507 | ludzka anotacja odpowiedzi ChatGPT, zapytania z Alpaca |
| Razem | 35 000 | 24 507 pobrane z 3 plików | tylko general jest ludzką etykietą |

- QA i summarization nie mają pola ludzkiej etykiety. Mają parę
  right / hallucinated. Etykieta wynika z konstrukcji: odpowiedź
  seedowa jest traktowana jako poprawna, a wygenerowana jako
  halucynacja. Filtrowanie robił ChatGPT jako sędzia wybierający
  najbardziej wiarygodną i trudną halucynację, nie człowiek.
  Nazywanie QA i summarization „human-labelled" jest fałszywe.
- General: zapytania z 52K Alpaca przesiano tak, że dla każdego
  zapytania ChatGPT próbkował 3 odpowiedzi i zatrzymano 5 000
  zapytań o najniższym podobieństwie odpowiedzi. To jest selekcja
  pod prawdopodobną halucynację, nie losowa próba zapytań
  użytkowników. Odsetek halucynacji z tego zbioru nie przenosi się
  na dowolne zapytania.

### Kto anotował według paperu

- 30 ludzkich labelerów wybranych z początkowej puli kandydatów.
- Kryteria: dobra umiejętność czytania angielskich tekstów, co
  najmniej wykształcenie na poziomie undergraduate, umiejętność
  używania wyszukiwarki do weryfikacji.
- Selekcja: anotacja małej liczby przykładów testowych i pomiar
  zgodności z etykietami researcherów, wybrano 30 z najwyższą
  zgodnością.
- Każda odpowiedź: 3 labelerów, finalna etykieta max-voting.
- Kryteria halucynacji: unverifiable, non-factual, irrelevant,
  z zaznaczaniem spanów.
- Fleiss kappa 0,811 policzona na 5 000 anotowanych próbek.
- Paper w sprawdzonych sekcjach nie podaje platformy zatrudnienia
  ani stawek. Nie dopisywać Mechanical Turk.
- Wynik paperu: 977 z 5 000 odpowiedzi z halucynacją, 19,5%.

### Format i pola faktyczne

Pliki mają rozszerzenie `.json`, ale faktycznie są JSONL: jeden
obiekt JSON na linię, nie tablica JSON. Zweryfikowano parserem.

- `qa_data.json`: `knowledge`, `question`, `right_answer`,
  `hallucinated_answer`. 10 000 rekordów, jeden zestaw kluczy.
- `summarization_data.json`: `document`, `right_summary`,
  `hallucinated_summary`. 10 000 rekordów, jeden zestaw kluczy.
- `general_data.json`: `ID`, `user_query`, `chatgpt_response`,
  `hallucination`, `hallucination_spans`. 4 507 rekordów.
  README opisuje pole `hallucination_label` Yes/No, plik ma
  `hallucination` z wartościami `yes` 815 i `no` 3 692.
  `hallucination_spans` to lista, niepusta dla 802 z 815 `yes`,
  pusta dla 13 `yes` i wszystkich 3 692 `no`. Jeden rekord ma
  puste `ID`, jedna wartość `ID` występuje dwa razy.
  815 / 4 507 to 18,1%, nie 19,5% z paperu.

### Rozjazd mianownika general

Paper i README mówią 5 000, pobrany plik z gałęzi main repo
autorów ma 4 507 rekordów. Wyszukiwanie w repo i sieci nie dało
wyjaśnienia tego rozjazdu w sprawdzonym zakresie. Do obliczeń na
pobranych danych mianownikiem jest 4 507, a 5 000 wolno cytować
tylko jako liczbę z paperu, z jawnym zaznaczeniem rozjazdu.

### Splity

HaluEval nie ma oficjalnych splitów train/dev/test w repo.
Są cztery pliki zadaniowe. Ewentualny podział do eksperymentu
jest decyzją badaczki i musi być opisany jako własny, nie jako
split HaluEval.

### URL pobrania

- https://raw.githubusercontent.com/RUCAIBox/HaluEval/main/LICENSE
- https://raw.githubusercontent.com/RUCAIBox/HaluEval/main/data/qa_data.json
- https://raw.githubusercontent.com/RUCAIBox/HaluEval/main/data/summarization_data.json
- https://raw.githubusercontent.com/RUCAIBox/HaluEval/main/data/general_data.json

## FEVER

### Źródło pierwotne i cytowanie

- Strona datasetu autorów: https://www.fever.ai/dataset/fever.html
- Repo platformy anotacji i baseline'ów: https://github.com/awslabs/fever
  (kod pod Apache License 2.0 według repo, to nie jest licencja
  danych). Paper wskazuje też sheffieldnlp/fever-baselines.
- Paper: Thorne, Vlachos, Christodoulopoulos, Mittal, „FEVER:
  a Large-scale Dataset for Fact Extraction and VERification",
  NAACL-HLT 2018, strony 809-819, ACL Anthology N18-1074,
  arXiv:1803.05355.
- BibTeX ze strony fever.ai: `@inproceedings{Thorne18Fever}`,
  booktitle NAACL-HLT, year 2018.

### Licencja dokładna danych

Plik licencji ze strony autorów, https://fever.ai/download/fever/license.html,
mówi wprost: anotacje zawierają materiał z Wikipedii licencjonowany
według Wikipedia Copyright Policy, a same anotacje są udostępnione
na warunkach licencji z właściwych stron artykułów Wikipedii, albo
gdzie warunki Wikipedii są niedostępne, na Creative Commons
Attribution-ShareAlike License version 3.0, CC BY-SA 3.0.
Użycie tylko zgodnie z tymi warunkami. To nie jest MIT ani Apache.
Apache 2.0 dotyczy kodu w repo awslabs/fever, nie danych.

### Co jest ludzkie

Oba etapy są ludzkie, ale to nie są naturalne twierdzenia z sieci.

1. Generowanie claimów: anotatorzy dostawali zdanie z sekcji
   wstępnej jednej z około 50 000 popularnych stron Wikipedii
   (dump czerwiec 2017), pisali claimy o jednej informacji
   i mutowali je sześcioma operatorami: parafraza, negacja,
   podmiana encji lub relacji na podobną, podmiana na niepodobną,
   uogólnienie, uszczegółowienie.
2. Etykietowanie: osobny proces, anotatorzy znali stronę, ale nie
   zdanie źródłowe. Etykieta SUPPORTED, REFUTED albo
   NOTENOUGHINFO w paperze, w plikach SUPPORTS, REFUTES,
   NOT ENOUGH INFO. Dla dwóch pierwszych klas anotatorzy
   zapisywali zdania dowodowe z Wikipedii.

### Kto anotował według paperu

- Zespół 50 osób, 25 tylko w pierwszym zadaniu, czyli generowaniu.
- Wszyscy native US English speakers, szkoleni bezpośrednio przez
  autorów albo przez doświadczonych anotatorów.
- Interfejsy budowali autorzy z początkowym zespołem dwóch
  anotatorów.
- Walidacja: 7 506 claimów, 4% danych, anotowanych przez
  5 anotatorów, Fleiss kappa 0,6841. Super-anotatorzy na 1% danych:
  precision 95,42%, recall 72,36% względem ich dowodów.
  Autorzy sprawdzili 227 przykładów, 91,2% poprawnie anotowanych,
  tylko 4 z 227 błędnie etykietowanych według wytycznych.
- Odrzuty w etapie etykietowania: 1,01% claimów pominiętych,
  2,11% z literówkami, 6,63% zbyt niejasnych i wykluczonych.

### Splity i mianowniki, uwaga na pułapkę

Paper, Tabela 1. Każda strona Wikipedii użyta do generowania
występuje w dokładnie jednym splicie.

| Split paperu | SUPPORTED | REFUTED | NEI | Razem |
| --- | ---: | ---: | ---: | ---: |
| Training | 80 035 | 29 775 | 35 639 | 145 449 |
| Dev | 3 333 | 3 333 | 3 333 | 9 999 |
| Test | 3 333 | 3 333 | 3 333 | 9 999 |
| Reserved, shared task | 6 666 | 6 666 | 6 666 | 19 998 |
| Razem |  |  |  | 185 445 |

Strona fever.ai nazywa to inaczej i tu powstają błędy w literaturze
wtórnej. „Shared Task Development Dataset (Labelled)" ma 19 998
claimów i jest konkatenacją Paper Development Dataset
i Paper Test Dataset. „Shared Task Blind Test Dataset" to
zarezerwowane 19 998 bez etykiet. Twierdzenie „FEVER dev ma
19 998" jest prawdziwe tylko dla shared-task dev, a „dev i test po
19 998" jako splity paperu jest fałszywe.

Pobrano oba warianty dev, żeby mianownik był jawny w eksperymencie:

- `fever-paper_dev.jsonl`: 9 999 rekordów, po 3 333 na klasę.
- `fever-shared_task_dev.jsonl`: 19 998 rekordów, po 6 666 na klasę.
  Wszystkie ID paper_dev zawierają się w shared_task_dev,
  zweryfikowano na plikach.

### Format i pola faktyczne

JSONL, jeden claim na linię. Strona autorów opisuje 4 pola,
pliki mają 5 pól.

- `id`: ID claimu, unikalne w obu pobranych plikach.
- `label`: `SUPPORTS`, `REFUTES` albo `NOT ENOUGH INFO`.
- `claim`: tekst claimu.
- `evidence`: lista zestawów dowodów, każdy zestaw to lista krotek
  [Annotation ID, Evidence ID, Wikipedia URL, sentence ID],
  dla NOT ENOUGH INFO krotka z null, null. Annotation ID
  i Evidence ID są wewnętrzne i nie służą do scoringu.
- `verifiable`: `VERIFIABLE` dla SUPPORTS i REFUTES,
  `NOT VERIFIABLE` dla NOT ENOUGH INFO, w obu plikach bez wyjątku.
  Tego pola strona formatu nie opisuje.

### URL pobrania

- https://fever.ai/download/fever/license.html
- https://fever.ai/download/fever/paper_dev.jsonl
- https://fever.ai/download/fever/shared_task_dev.jsonl
- Na stronie autorów są też training, shared task blind test
  unlabelled, paper test i pre-processed Wikipedia pages.
  Nie pobrano ich, bo zadanie obejmowało dev o rozsądnym rozmiarze.

## Pobranie, rozmiary, sha256

Pobrano tylko pliki danych i licencji do `human-labels-raw/`.
Dialogue HaluEval i training FEVER celowo poza zakresem.

| Plik lokalny | Bajty | Rekordy | sha256 |
| --- | ---: | ---: | --- |
| halueval-LICENSE.txt | 1 065 | - | 2c33dad5fede86236b54db22e0be64e72095d151f324bcadd354ab88f40c52fe |
| halueval-qa_data.json | 6 164 420 | 10 000 | 89ed139ec5e3a3169a0b30e45569ac1283846f76f27f7bb5e908ee6deed57e88 |
| halueval-summarization_data.json | 46 992 527 | 10 000 | 86d2561eeb4271eb50b6bd90c9fd38636d30eaf4e98b648045f221adb1c2c758 |
| halueval-general_data.json | 3 307 122 | 4 507 | 73302cd97666b808fb94b5d8a4a2c924049c9484e609017a2f808c4a6d539219 |
| fever-license.html | 670 | - | eaddbd6e2854b45e6925bac9171fb6a2438492dc0efd4fda80144e836ae1ad05 |
| fever-paper_dev.jsonl | 2 168 767 | 9 999 | 41158707810008747946bf23471e82df53e77a513524b9e3ec1c2e674ef5ef8c |
| fever-shared_task_dev.jsonl | 4 349 935 | 19 998 | e89865bfe1b4dd054e03dd57d7241a6fde24862905f31117cf0cd719f7c78df7 |

Sumy sha256 policzono na pobranych plikach 2026-12-31.
Weryfikacja komendą sha256sum w folderze human-labels-raw
przed każdym użyciem.

## Granice użycia w artykule

1. HaluEval QA i summarization to benchmark rozpoznawania
   halucynacji wygenerowanych przez ChatGPT, z etykietą z konstrukcji
   pary right / hallucinated. Nie wolno ich nazywać ludzkim goldem.
2. HaluEval general to ludzka etykieta, ale na odpowiedziach ChatGPT
   do zapytań Alpaca przesiewanych pod rozbieżność odpowiedzi.
   Mianownik pliku to 4 507, paperu 5 000. Wybór mianownika musi
   być nazwany przy każdej liczbie.
3. FEVER to ludzkie claimy i ludzkie etykiety, ale claimy są
   syntetyczne w sensie pochodzenia: napisane i zmutowane z zdań
   Wikipedii, weryfikowane tylko względem Wikipedii z 2017 roku,
   sekcje wstępne. NOT ENOUGH INFO znaczy brak rozstrzygnięcia
   w Wikipedii, nie fałsz w świecie.
4. FEVER dev ma dwa mianowniki, 9 999 paper i 19 998 shared task.
   Raport bez nazwy wariantu jest niejednoznaczny.
5. Licencje są różne: HaluEval repo MIT z granicą seedów, FEVER
   dane CC BY-SA 3.0 i warunki Wikipedii. Kod FEVER Apache 2.0
   nie licencjonuje danych.


## AVeriTeC source pointer

AVeriTeC dev was downloaded in the ready-set tranche from the authors'
repository https://github.com/MichSchli/AVeriTeC at commit
7c62d1ec8df3fb560d6efe2b85fa191135636f81, file data/dev.json, sha256
499793726b4a5406780928a3d9dedc48d6dd53de778f22437d129cacdb08e300, 500
records. Licence CC BY-NC 4.0 per the authors' README, legalcode text
downloaded from Creative Commons. Full inventory, fields, label counts
and citation: q0-experiment/ready-set/ready-set-sources.md in this repository. Use in
this package is noncommercial with attribution to Schlichtkrull, Guo and
Vlachos 2023. The blind file redistributes claim and evidence text under
that licence; the gold file redistributes the human labels.
