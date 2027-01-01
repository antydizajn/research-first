> SUPERSEDED in part by human-labels-protocol.md and human-labels-results.md: HaluEval field is `hallucination`, not `hallucination_label`; check_gold calibration was not run; bootstrap run was row resampling 2000, not cluster 10000.

# Kalibracja scorera wobec ludzkich etykiet: projekt zamrożony przed wynikiem

Data projektu: 2026-12-31. Status: projekt, zero uruchomień scorera na
etykietach ludzkich w ramach tego zadania, zero edycji kodu i artykułu.
Reguła poniżej jest zamrożona przed poznaniem jakiegokolwiek wyniku
kalibracji. Znane przed projektem były tylko schematy plików, liczebności
i rozkłady etykiet oraz istniejący audyt ready-set. Żaden wynik
`adjudicate_support` na AVeriTeC ani HaluEval nie był oglądany.

## Werdykt wstępny, bez ściemy

1. `score_row` jako całość nie da się uczciwie kalibrować wobec AVeriTeC
   ani HaluEval. Te zbiory nie mają zdarzeń narzędziowych, dat pobrania,
   zakresu odczytu ani kategorii zadania, których scorer wymaga. Dorobienie
   tych pól w adapterze mierzyłoby adapter, nie scorer: integralność
   przechodziłaby z konstrukcji, a proces padałby z konstrukcji.
2. Kalibrowalny jest jeden komponent: `adjudicate_support(claim_text,
   fragment)` zwracający `supports`, `contradicts`, `unrelated` albo
   `inconclusive`. To deterministyczne zawieranie leksykalne na poziomie
   klauzuli, z leksykonem antonimów, negacji i jednostek. Sam kod mówi
   wprost, że to nie jest ludzka adjudykacja semantyczna ani złoty standard.
3. Kalibrowalny osobno jest `check_gold(answer, gold)` wobec audytu
   ready-set, ale audyt ready-set to jeden audytor bez drugiego labellera,
   więc to nie są ludzkie etykiety w sensie AVeriTeC. Traktować jako
   kontrolę spójności, nie walidację wobec człowieka.
4. Słowo kalibracja znaczy tu walidację zamrożonej reguły, nie dopasowanie
   progów do wyniku. W regule poniżej nie ma parametru do strojenia.
   Jakakolwiek zmiana leksykonu, progu 0,6 albo mapowania po zobaczeniu
   wyniku zamienia zbiór testowy w treningowy i wymaga nowego,
   nietkniętego zbioru.

## Co zbadano, z receiptami

- `scorer-v2/score_evidence.py`: 9128 linii, sha256
  `d37755e6ea8112cc745e5d66532a1388701ac7452466aa6ffb1849838a33ee08`.
  Interfejs publiczny: `score_row(row)`, `check_gold(answer, gold)`,
  `adjudicate_support(claim_text, fragment)`, `classify_tool(name, target)`,
  CLI `python3 score_evidence.py input [--out report.json]` na JSON albo
  JSONL. Wiersz wejściowy wymaga między innymi `cat` z
  `EXTERNAL|RECALL|LOCAL|TRAP`, `answer`, `gold{type,value,tolerance}`,
  `expected_sources`, `evidence[{source_id,locator,fragment,retrieved_at,
  scope,sha256}]`, `claims[{text,evidence_ids}]`,
  `events[{tool,target,output,exit_code}]`, `cost`. Werdykt `PASS` wymaga
  wszystkich trzech warstw: integralności dowodu, ważności twierdzeń
  i zgodności procesu. Brak gold, odpowiedzi albo fragmentów daje
  `INCONCLUSIVE`, nigdy `PASS`.
- `ready-set-score.py`: 29 linii, sha256
  `e9aa2dcdc24b9e90af467bf226c14de47de2b2e1810ae10d7c37045f1b1b3104`.
  To nie jest scorer-v2. To znormalizowany substring: dla AVeriTeC etykieta
  gold gdziekolwiek w odpowiedzi, dla FreshQA gold albo alias jako
  substring. Nie sprawdza uzasadnienia, dowodu ani procesu.
- `ready-set-gold.jsonl`: 64 zadania, 32 AVeriTeC i 32 FreshQA. Etykiety
  AVeriTeC: Refuted 16, Supported 8, Conflicting Evidence/Cherrypicking 4,
  Not Enough Evidence 4.
- `ready-set-audit.jsonl`: 256 wierszy, 4 ramiona po 64, pola
  `arm,id,dataset,label,reason`, etykiety `correct` 229, `borderline` 24,
  `wrong` 3. Według `ready-set-audit.md` jeden audytor, bez drugiego
  labellera. To nie jest niezależna ludzka prawda.
- `ready-set-raw/averitec/dev.json`: 500 twierdzeń, sha256
  `499793726b4a5406780928a3d9dedc48d6dd53de778f22437d129cacdb08e300`.
  Pola: `claim`, `label`, `justification`, `questions`, `claim_date`,
  `speaker`, `original_claim_url`, `fact_checking_article`,
  `reporting_source`, `location_ISO_code`, `claim_types`,
  `fact_checking_strategies`, `required_reannotation`, opcjonalnie
  `cached_original_claim_url`. Rozkład `label`: Refuted 305, Supported 122,
  Conflicting Evidence/Cherrypicking 38, Not Enough Evidence 35.
  `questions`: 1287 pytań, od 1 do 12 na twierdzenie, każde z polami
  `question` i `answers`. Odpowiedzi dowodowych 1399, pola `answer`,
  `answer_type`, `source_url`, `source_medium`, opcjonalnie
  `cached_source_url` i `boolean_explanation`. Typy: Extractive 707,
  Abstractive 361, Boolean 292, Unanswerable 39. Odpowiedź Boolean to samo
  Yes albo No, bez pytania nic nie znaczy. Unanswerable to zawsze
  "No answer could be found.".
- Wszystkie 32 twierdzenia AVeriTeC z ready-set występują dokładnie
  w dev.json i mają zgodną etykietę, 32 na 32. Ready-set jest więc
  podzbiorem dev, nie niezależnym zbiorem testowym.
- `required_reannotation` ma wartość true dla 122 z 500 twierdzeń.
  Duplikaty tekstu twierdzenia: 491 różnych na 500, więc wiersze nie są
  w pełni niezależne.

## Co scorer może przewidzieć uczciwie, a czego nie

Może, jako sygnał leksykalny:

- czy jedna klauzula fragmentu zawiera wszystkie tokeny treści twierdzenia,
  liczby w kolejności, nazwy własne i podmiot, bez konfliktu negacji,
  antonimu ani jednostki. To jest `supports`.
- czy klauzula o wysokim pokryciu, co najmniej 0,6, przeczy twierdzeniu
  przez negację, antonim, jednostkę albo zaprzeczenie w sąsiedniej
  klauzuli. To jest `contradicts`.
- czy odpowiedź zawiera gold jako dokładny tekst, substring na granicy
  tokenu albo liczbę w tolerancji, z limitem zgadywania przez wyliczanie.
- czy wiersz eksperymentu jest wewnętrznie spójny: dowód ma identyfikator,
  lokator, fragment, datę, zakres i zgodny sha256, a zdarzenia narzędziowe
  trzymają kolejność i dyscyplinę kategorii.

Nie może, i żaden wynik kalibracji tego nie zmieni:

- prawdy twierdzenia. Zawieranie tokenów to nie entailment. Parafraza,
  wnioskowanie wielokrokowe, rachunek na liczbach z kilku odpowiedzi,
  wiarygodność źródła, satyra, kontekst cytatu i czasowość werdyktu są
  poza instrumentem.
- etykiety AVeriTeC tam, gdzie ludzki werdykt wynika z połączenia kilku
  pytań i odpowiedzi. Scorer widzi jeden fragment naraz i wymaga
  wszystkich tokenów w jednej klauzuli.
- klasy Conflicting Evidence/Cherrypicking w sensie ludzkim. Człowiek
  oznacza nią także wybiórczość i pominięcie kontekstu, nie tylko
  jednoczesne wsparcie i zaprzeczenie.
- klasy Not Enough Evidence w sensie ludzkim. Brak sygnału leksykalnego
  to brak zawierania, nie dowód, że dowodu nie ma. A031 z ready-set jest
  przykładem odwrotnym: liczby substancjalnie wspierały twierdzenie,
  a gold mówi Not Enough Evidence, bo anotatorzy nie mieli akceptowalnego
  dowodu na atrybucję.
- zgodności procesu z statycznego zbioru danych. Bez `events` nie ma
  procesu do oceny.
- halucynacji bez fragmentu odniesienia. Bez wiedzy źródłowej scorer
  zwraca co najwyżej brak sygnału.
- poprawności uzasadnienia odpowiedzi. Twierdzenia poza zadeklarowanymi
  `claims` nie są punktowane, co kod nazywa wprost.

## Reguła zamrożona: AVeriTeC

Jednostka analizy: jedno twierdzenie z dev.json. Zbiór główny: 468
twierdzeń, czyli dev bez 32 twierdzeń ready-set, bo ich audyt i selekcja
są już znane. Wynik na pełnych 500 raportować tylko jako wrażliwość,
z jawną notą o nakładce. Stratę `required_reannotation=true` raportować
osobno, nie usuwać z wyniku głównego.

Wejście dozwolone, i tylko to:

- `claim_text` to pole `claim`, bez zmian.
- Fragmenty to pola `answers[].answer` ze wszystkich pytań twierdzenia,
  każdy osobno. Odpowiedzi Boolean i Unanswerable wchodzą do mianownika
  jako jednostki dowodowe, ale z konstrukcji nie dadzą `supports` dla
  twierdzenia, bo samo Yes albo No nie zawiera jego tokenów. To jest
  znany, z góry nazwany koszt reguły ścisłej, nie powód do poprawki po
  wyniku.

Wejście zakazane, bo to przeciek etykiety albo werdyktu:

- `label`, `justification`, `fact_checking_article`, `source_url`
  i `cached_source_url`, których slug często zawiera werdykt,
  `claim_types`, `fact_checking_strategies`, `required_reannotation`
  jako cecha, oraz `question` w regule głównej, bo pytanie człowieka
  często powtarza encje twierdzenia i podbija zawieranie.

Agregacja i mapowanie, bez progów do strojenia:

```text
S = istnieje fragment z adjudicate_support(claim, fragment) == supports
C = istnieje fragment z adjudicate_support(claim, fragment) == contradicts

S i nie C  -> przewidywane Supported
C i nie S  -> przewidywane Refuted
S i C      -> przewidywane Conflicting Evidence/Cherrypicking
ani S ani C -> przewidywane Not Enough Evidence
```

`unrelated` i `inconclusive` liczą się jako brak sygnału, nigdy jako
wsparcie ani zaprzeczenie. Brak fragmentów nie występuje w dev, ale gdyby
wystąpił, przewidywanie to Not Enough Evidence z osobnym licznikiem
braków, nie usunięcie wiersza.

Analiza wrażliwości, zadeklarowana teraz, nigdy nagłówkowa i nigdy
wybierana dlatego, że wyszła lepiej: fragment to `question` połączone
z `answer`, a dla Boolean także `boolean_explanation`, gdy istnieje.
To mierzy, ile kosztuje reguła ścisła na odpowiedziach Yes i No.

Metryki główne, wszystkie z mianownikami:

- macierz pomyłek 4 na 4, przewidywane wiersze, ludzkie kolumny;
- precision, recall i F1 per klasa, makro-F1, balanced accuracy;
- accuracy obok baseline zawsze Refuted, którego dokładność równa się
  częstości klasy Refuted w zbiorze głównym. Accuracy bez baseline jest
  zakazana w raporcie, bo rozkład jest silnie skośny;
- przedziały ufności bootstrapem klastrowym po znormalizowanym tekście
  twierdzenia, 10000 resampli, ziarno 20261231, bo duplikaty twierdzeń
  łamią niezależność;
- rozbicie per `claim_types` i per `required_reannotation`, wyłącznie
  opisowo. Małe klasy, Conflicting i Not Enough Evidence, mają szerokie
  przedziały i nie wolno ich uśredniać w ciszy.

Przewidywane tryby porażki, zapisane przed wynikiem: nadprzewidywanie
Not Enough Evidence dla parafraz, wnioskowania z kilku odpowiedzi
i werdyktów opartych na Boolean; niedoprzewidywanie Conflicting, bo
wymaga obu sygnałów naraz; Refuted gubione tam, gdzie dowód obala przez
inny fakt, a nie przez klauzulę o wysokim pokryciu z negacją. Jeśli wynik
pokaże co innego, raportować co innego, nie przepisywać tej listy.

## Definicje FP i FN

Dla każdej klasy osobno, jeden przeciw reszcie:

- TP klasy X: przewidywane X i ludzka etykieta X.
- FP klasy X: przewidywane X i ludzka etykieta inna niż X.
  FP Supported to najgroźniejszy błąd instrumentu: scorer mówi, że dowód
  wspiera, a człowiek mówi, że nie. FP Refuted analogicznie.
- FN klasy X: ludzka etykieta X i przewidywane inne niż X.
  FN Supported przy przewidywanym Not Enough Evidence to porażka
  czułości zawierania, nie dowód fałszu twierdzenia.
- TN klasy X: przewidywane inne niż X i ludzka etykieta inna niż X.

Kolapsy binarne, tylko wtórne i zadeklarowane teraz: Supported przeciw
reszcie oraz Refuted przeciw reszcie, z tymi samymi definicjami.
Conflicting i Not Enough Evidence nie wolno po wyniku doklejać do klasy,
która poprawia wynik.

## Reguła zamrożona: ready-set i check_gold

To kontrola spójności z audytem jednego audytora, nie kalibracja ludzka.
Pozytyw audytu to `correct`. `borderline` liczy się jako negatyw
w analizie głównej, bo audyt sam mówi, że borderline nie jest correct.
Wrażliwość: wykluczenie borderline z mianownika, zadeklarowane teraz.

- Przewidywanie poprawności dla AVeriTeC: `check_gold(answer,
  {type: contains, value: etykieta gold})` zwraca true.
- FP: przewidywana poprawność i audyt `borderline` albo `wrong`.
  Mechanizm znany z góry: uzasadnienie wymienia etykietę gold przy innym
  werdykcie, a substring tego nie widzi.
- FN: brak przewidywanej poprawności i audyt `correct`.
- FreshQA raportować osobno i nie łączyć z AVeriTeC. Tam substring mierzy
  głównie format i wiek gold, co audyt już pokazał, więc FP i FN FreshQA
  nie mówią o jakości scorera dowodu.

Uczciwa wersja ludzka tego testu wymaga dwóch labellerów ślepych na wynik
strict i na ramię, z adjudykacją niezgodności i raportowaną zgodnością
między labellerami. Bez tego wynik nazywać zgodnością z audytem, nigdy
zgodnością z człowiekiem.

## Reguła zamrożona: HaluEval

Format znany i zweryfikowany w README repozytorium RUCAIBox/HaluEval,
nie zgadywany: cztery pliki JSON. `qa_data.json` ma pola `knowledge`,
`question`, `right_answer`, `hallucinated_answer`. `dialogue_data.json`
ma `knowledge`, `dialogue_history`, `right_response`,
`hallucinated_response`. `summarization_data.json` ma `document`,
`right_summary`, `hallucinated_summary`. `general_data.json` ma
`user_query`, `chatgpt_response`, `hallucination_label` z wartościami
Yes albo No, anotowane przez ludzi. Lokalnej kopii HaluEval w tym
projekcie nie ma, więc przed uruchomieniem wymagany jest receipt pobrania:
URL, data, sha256 każdego pliku i schemat z pierwszych wierszy. Bez tego
receiptu pola powyżej są kontraktem do weryfikacji, nie faktem o pliku
na dysku.

Konstrukcja zadania różni się per plik i nie wolno ich mieszać w jeden
wynik:

- QA: jednostka to para. `adjudicate_support(right_answer, knowledge)`
  oraz `adjudicate_support(hallucinated_answer, knowledge)`.
  Para zaliczona tylko, gdy prawa odpowiedź daje `supports`,
  a halucynowana nie daje `supports`. FP to halucynowana odpowiedź
  z `supports`. FN to prawa odpowiedź bez `supports`. Zastrzeżenie
  konstrukcyjne: krótka odpowiedź encyjna to nie twierdzenie, więc
  `supports` znaczy tu zawieranie encji w wiedzy, nie prawdziwość.
  Halucynowana encja obecna w wiedzy da FP z konstrukcji.
- Dialogue: analogicznie `right_response` i `hallucinated_response`
  przeciw `knowledge`. Odpowiedź konwersacyjna bez twierdzenia
  faktycznego da brak sygnału i FN z konstrukcji. Raportować osobno.
- Summarization: jednostka to para streszczeń. Streszczenie dzielone na
  zdania regułą zamrożoną w kodzie adaptera przed uruchomieniem, każde
  zdanie przeciw `document`. Flaga halucynacji to co najmniej jedno
  `contradicts`. FP to prawe streszczenie z flagą. FN to halucynowane
  streszczenie bez flagi. Brak flagi nie znaczy wierności, bo parafraza
  i pominięcie nie dają `contradicts`.
- General: brak pola wiedzy, więc brak fragmentu. Scorer nie ma czego
  adjudykować i uczciwa odpowiedź to `INCONCLUSIVE` dla każdego wiersza.
  Przewidywanie `hallucination_label` z samej odpowiedzi byłoby innym
  instrumentem i jest zakazane w tej kalibracji.

Próbka: całość, jeśli obliczalna, inaczej deterministyczna próbka
500 par na plik, wybór hashem sha256 z indeksu wiersza i ziarna 20261231,
zamrożona przed pierwszym uruchomieniem. Zakaz zatrzymywania się po
zobaczeniu części wyniku i zakaz dobierania próbki. Etykieta pary pochodzi
z konstrukcji zbioru, prawa odpowiedź ze zbioru źródłowego,
halucynowana generowana i anotowana, więc to walidacja przeciw konstrukcji
HaluEval, nie przeciw niezależnemu werdyktowi per odpowiedź. Tylko
`general_data.json` ma ludzką etykietę per odpowiedź, a właśnie tam
scorer nie ma fragmentu. Ta asymetria ma być w raporcie wprost.

## Czego nie wolno zrobić po wyniku

- Zmieniać mapowania S i C, listy pól zakazanych, mianownika 468 ani
  traktowania borderline, a potem raportować tego samego zbioru jako
  testu.
- Raportować accuracy bez baseline zawsze Refuted i bez macierzy pomyłek.
- Nazywać zgodności z audytem ready-set zgodnością z ludzkimi etykietami.
- Nazywać `supports` dowodem prawdziwości, a braku sygnału dowodem
  braku dowodu.
- Łączyć AVeriTeC, FreshQA i czterech plików HaluEval w jedną liczbę.
- Dorabiać `events`, `retrieved_at` albo `scope`, żeby `score_row`
  przeszedł na danych, które procesu nie zawierają.

## Następny krok, poza tym zadaniem

Adapter tylko do odczytu, który implementuje dokładnie regułę powyżej,
z hashem kodu scorera w raporcie, receiptem pobrania HaluEval i wynikiem
zapisanym przed interpretacją. Interpretacja dopiero po zamrożeniu
wyniku, z macierzą pomyłek na górze.
