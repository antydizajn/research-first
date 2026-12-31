# Night2: koszt, retrieval, skille, push-readiness audit

Data pomiaru: 2026-12-31, około 00:26 CET (date TZ=Europe/Warsaw).
Zakres: pomiar lokalny pakietu i plików night*, projekt pomiaru kosztu
per wymiana, audyt luk skilli. Bez pusha, bez edycji pakietu.
Brak L0 nazwany wprost: zadanie tranży nie zawierało L0 z
BOOT_KERNEL_PUBLIC.md, bootu w tej sesji nie wykonano. Skille
anti-hallucination-protocol i brutal-truth-anti-sycophancy przeczytane
w całości przed pomiarem.

## Werdykt wprost

Push NIE jest gotowy. Trzy niezależne powody, każdy sam wystarcza:

1. Redteam FAIL z kontekstu misji (dane wejściowe zadania, w tej
   tranży nie re-weryfikowane). FAIL znaczy stop do naprawy i
   ponownego redteamu na dokładnych bajtach.
2. Lokalny github-package nie jest repozytorium git (git status:
   fatal, not a git repository). Nie ma lokalnego commita, brancha
   ani remote, więc nie ma czego pushować z tego katalogu i nie ma
   jak lokalnie potwierdzić, że bajty pakietu równają się bajtom
   na remote.
3. Remote head 5153459 pochodzi z zadania, nie z pomiaru w tej
   tranży. Bez receiptu live (odczyt remote head i porównanie
   drzewa z manifestem) to twierdzenie niezweryfikowane, nie fakt.

To, co lokalnie jest czyste, jest czyste w wąskim zakresie poniżej.
Czysty manifest nie kasuje redteam FAIL. PARTIAL to nie PASS.

## Pomiar lokalny pakietu

Katalog: artykuly-pauliny/research-first-article/github-package

- MANIFEST.sha256: 58 linii, sha256sum -c exit 0, 58/58 OK,
  zero linii FAILED.
- Hash samego manifestu:
  39b260382e32b3910aeb075d823aae4e4f224a6c555fca7142b17ebf2ebeac8d
  Zgadza się z hashem zapisanym w night2-ledger.md. To dowód, że
  manifest nie zmienił się od zapisu ledgera, nie dowód poprawności
  treści pakietu.
- Plików w pakiecie: 59. Różnica 59 minus 58 to sam MANIFEST.sha256,
  jedyny plik spoza manifestu (comm na listach). Żaden plik treści
  nie stoi poza manifestem.
- Rozmiar pakietu: 1 383 028 B. Największe: assets/logo-antydizajn.svg
  147 153 B, paper/manuscript-pl.md 118 238 B, paper/manuscript.md
  107 447 B, gate/README.md 79 286 B.
- OPSEC grep: wzorce /Users/ i /home/hatch, rekurencyjnie, bez
  plików binarnych: 0 trafień, grep exit 1. Zakres uczciwie: to
  sprawdza tylko te dwa wzorce ścieżek. Nie jest to skan sekretów,
  kluczy, tokenów ani innych ścieżek lokalnych.
- Emdash: 0 linii z znakiem U+2014 w pakiecie. Endash U+2013: 0.
  Ten sam zakres grep co wyżej.

Czego ten pomiar nie dowodzi: zgodności z remote, poprawności
claimów w manuskrypcie, braku sekretów w innych formach, licencji,
ani gotowości do publikacji. Od tego jest redteam i receipt live.

## Pliki night*: stan i mianowniki

Przed zapisem tego audytu: 45 plików night*, łącznie 1 104 410 B.

JSONL wymian: 19 plików, 900 wierszy, 0 wierszy zepsutych jako JSON.

- night-experiment-exchanges-001-300: 300 wierszy, 12 nazw ramion
  po 25 (A_baseline, B_research_first, C_anti_hallucination,
  D_combined_verification, research-first, persona-first,
  prose-first, generic-specificity, research, persona, prose,
  generic). Trzy różne schematy kluczy w trzech plikach po 100.
- night-real-*: 12 plików po 25, razem 300 wierszy, klucze tylko
  id, prompt, response.
- night-real2-*: 4 pliki po 75, razem 300 wierszy, klucze tylko
  id, prompt, response.

Krytyczna luka kosztowa: żaden z 900 wierszy nie ma pola czasu,
liczby tool calls ani liczby retrieval. Klucze to wyłącznie treść
i ocena. Kosztu historycznych wymian nie da się odtworzyć z tych
plików. Każda liczba kosztu wstecz byłaby fabrykacją.

Jedyne retrospektywne proxy to znaki promptu i odpowiedzi, policzone
z treści. Mediany, zakres night-experiment (25 na ramię):

| ramię | mediana znaków promptu | mediana znaków odpowiedzi |
|---|---|---|
| A_baseline | 73 | 29 |
| B_research_first | 73 | 118 |
| C_anti_hallucination | 73 | 112 |
| D_combined_verification | 73 | 123 |
| research-first | 349 | 143 |
| persona-first | 352 | 167 |
| prose-first | 359 | 280 |
| generic-specificity | 349 | 80 |
| research | 452 | 280 |
| persona | 457 | 131 |
| prose | 442 | 210 |
| generic | 459 | 278 |

night-real (300 wierszy, bez pola arm): mediana promptu 210 znaków,
odpowiedzi 135. night-real2 (300): prompt 166, odpowiedź 135.

Ostrzeżenia do tej tabeli, bez nich tabela kłamie:

- Znaki promptu mieszają treść zadania z instrukcją ramienia.
  Ramię z długą instrukcją wygląda na droższe z konstrukcji, nie
  z zachowania modelu. Do porównania kosztu trzeba rozdzielić
  znaki instrukcji, zadania i wstrzykniętego źródła.
- Znaki odpowiedzi to nie koszt. Dłuższa odpowiedź może być
  tańsza w czasie i tool callach niż krótka po długim retrieval.
- Bez czasu i tool calli nie ma kosztu na poprawną odpowiedź.
  Jest tylko długość tekstu. Nazwać to kosztem byłoby ściemą.

## Projekt pomiaru kosztu per wymiana

Zasada: mierzyć to, co widać, i nazywać proxy proxy. Znaki to
proxy obciążenia kontekstu, nie tokeny. Tokenów nie udawać: pole
tokenów istnieje tylko, gdy runtime zwraca receipt z liczbą
tokenów, z nazwą źródła. Inaczej null i powód.

### Definicje, ustalone przed startem tranży

- Wymiana: jedna próba jednego zadania w jednym ramieniu, od
  wysłania promptu do zamknięcia odpowiedzi albo błędu. Retry to
  osobna wymiana z polem retry_of, nie dopisek do poprzedniej.
- Czas ścienny: t_end minus t_start z zegara monotonicznego
  orkiestratorki, w milisekundach. Osobno czas aktywny agenta,
  jeśli runtime go zwraca, inaczej null.
- Tool calls: każde wywołanie narzędzia, w tym nieudane i retry,
  liczone per wymiana. Wywołania równoległe liczą się każde z
  osobna. Tool call orkiestratorki wspólny dla wielu wymian idzie
  do wiersza tranży, nie dzielony na siłę na wymiany.
- Retrieval: każde pobranie spoza kontekstu startowego: search,
  open, fetch API, odczyt pliku źródłowego. Odczyt instrukcji
  ramienia to nie retrieval, to koszt stały ramienia, liczony raz
  per tranża i raportowany osobno.
- Znaki: len() na dokładnym tekście, osobno instrukcja, zadanie,
  wstrzyknięte źródło, odpowiedź, wyjścia narzędzi. Suma liczona
  przez walidator, nie wpisywana ręcznie.
- Poprawność: werdykt sędziego albo gold, pole osobne od kosztu.
  Koszt na poprawną odpowiedź równa się suma kosztu wszystkich
  prób ramienia podzielona przez liczbę poprawnych. Abstynencja
  i błąd to próby z kosztem i bez poprawności, nie znikają z
  mianownika.

### Schemat JSONL, jeden wiersz na wymianę

```json
{
  "schema": "night2-cost-v1",
  "exchange_id": "n2-0001",
  "tranche_id": "night2-2026-12-31",
  "task_id": "t-017",
  "arm": "research-first",
  "retry_of": null,
  "model_id": null,
  "t_start_iso": "2026-12-31T01:00:00+01:00",
  "wall_ms": 0,
  "agent_active_ms": null,
  "tool_calls": 0,
  "tool_calls_failed": 0,
  "tool_output_chars": 0,
  "retrieval_events": 0,
  "retrieval_failed": 0,
  "prompt_instruction_chars": 0,
  "prompt_task_chars": 0,
  "prompt_source_chars": 0,
  "response_chars": 0,
  "tokens_in_receipt": null,
  "tokens_out_receipt": null,
  "tokens_source": null,
  "outcome": "correct|incorrect|abstain|error|timeout",
  "judge": "gold|human|model|none",
  "prompt_sha256": "...",
  "response_sha256": "...",
  "notes": ""
}
```

Reguły schematu:

- null znaczy niezmierzone, 0 znaczy zmierzone zero. Mieszanie
  tych dwóch to najczęstszy sposób, w jaki log kosztu zaczyna
  kłamać. Walidator odrzuca wiersz bez wall_ms i tool_calls albo
  z ujemnymi liczbami.
- Treść promptu i odpowiedzi nie idzie do logu kosztu, tylko hash.
  Treść żyje w pliku wymian, log kosztu łączy się po exchange_id.
  Powód: OPSEC i rozmiar. Hash pozwala wykryć podmianę treści po
  pomiarze.
- model_id z receiptu runtime, nie z pamięci. Brak receiptu to
  null, nie zgadywana nazwa.
- Tranże równoległe: suma agent-sekund i czas ścienny tranży to
  dwie różne liczby. Raport podaje obie. Dzielenie czasu
  ściennego przez liczbę wymian przy równoległości zaniża koszt
  i jest zakazane jako metryka główna.
- Agregacja per ramię: n prób, n poprawnych, suma i mediana
  wall_ms, suma tool_calls, suma znaków per składnik, koszt na
  poprawną odpowiedź dla każdej metryki osobno. Bez jednej
  liczby kosztu łączącej czas, calle i znaki w wymyśloną walutę.
- Limity ustalone przed tranżą: maks tool_calls i maks wall_ms na
  wymianę, reguła stopu. Przekroczenie to outcome timeout albo
  error z kosztem wpisanym, nie usunięty wiersz.

### Retrieval: osobny log zdarzeń

Jeden wiersz na zdarzenie retrieval, łączony po exchange_id:

```json
{
  "schema": "night2-retrieval-v1",
  "exchange_id": "n2-0001",
  "seq": 1,
  "kind": "search|open|api|file",
  "query_sha256": "...",
  "source_id": "arxiv:2509.22445v1",
  "source_url_host": "arxiv.org",
  "hits_returned": 0,
  "hits_opened": 0,
  "used_in_answer": false,
  "cited_in_answer": false,
  "independence_group": "unknown",
  "cache_hit": false,
  "status": "ok|blocked|error|empty",
  "wall_ms": 0,
  "chars_returned": 0
}
```

Metryki z tego logu: retrieval na wymianę, odsetek zdarzeń
użytych w odpowiedzi, odsetek cytowanych, błędy i blokady per
ramię. Użyte i cytowane to deklaracja agenta, nie dowód wsparcia
claimu. Wsparcie claimu sprawdza sędzia na spanach źródła, osobno.
Liczba źródeł nie dowodzi niezależności: independence_group bez
podstawy to unknown, zgodnie z anti-hallucination.

Ramię bez retrieval ma retrieval_events równe 0 z definicji
protokołu, a każde zdarzenie w takim ramieniu to naruszenie
protokołu raportowane jako FAIL tranży, nie cicha korekta danych.

### Walidacja przed agregacją

Skrypt walidujący, uruchamiany przed każdym raportem kosztu:
unikalność exchange_id, arm z zamkniętej listy, outcome z
zamkniętej listy, liczby nieujemne, suma znaków zgodna ze
składnikami, każdy exchange_id z logu retrieval istnieje w logu
kosztu, liczba wierszy równa planowanej liczbie prób albo różnica
nazwana. Walidator, który nie umie paść, jest gorszy niż brak
walidatora: fixture zepsuty celowo musi dać exit 1, fixture dobry
exit 0, przed pierwszym użyciem na danych misji.

## Skille: luki pod koszt, retrieval i push

Zbadane lokalnie w ~/workspace/custom-skills. Instalacje: 0.
Powód niżej, per skill.

### deepresearch (16 665 B, 304 linie)

Stan z adaptacji w skillu: ADAPTED_PARTIAL. Moduł deepresearch,
vault i komendy CLI niedostępne u Gniewki, procedura ręczna na
browser.search i browser.open. Mocne: row-level provenance,
tool-loop discipline, grading claimów przed syntezą, reguła
blokady dostępu bez obchodzenia. Luki pod tę misję: brak pól
kosztu i budżetu, brak automatycznego cite-checku i independence
auditu (nazwane wprost w adaptacji), brak schematu logu retrieval.
Retrieval jest procedurą, nie pomiarem.

### arxiv (20 571 B, 424 linie)

Stan: SURFACE_VERIFIED historyczny z 2026-12-15, przepisy curl to
droga Hermesa, u Gniewki browser i konektory. Mocne: verified
citation pipeline z round-tripem id_list, wersjonowanie ID,
withdrawn check, rate limits z konkretnymi liczbami i fallbackiem
RSS, checklista homonimów. Luki: brak cache i logu kosztu zapytań,
brak dedupe jako reguły pomiarowej poza RSS, brak pól provenance
per pobranie w schemacie nadającym się do agregacji kosztu.

### multi-agent-adversarial-review (46 261 B, 857 linii)

Stan: ADAPTED_PARTIAL, orkiestracja przez subagentów rodzica,
delegate_task z Hermesa nie istnieje. Mocne: wąski zakres
recenzenta, timeout znaczy BLOCKED, zgodność person to kolejność
sprawdzania, nie werdykt, attack-to-confirm. Koszt w skillu jest
jakościowy: dyscyplina liczby person i próg rozmiaru artefaktu.
Luka: brak schematu kosztu per persona i per atak, więc redteam
nie raportuje własnego kosztu w tych samych jednostkach co
eksperyment. Głosowanie ważone nazwane w skillu heurystyką, nie
dowodem, i tak ma zostać.

### Rodzina research-*

Skilla research-first nie ma. Najbliższe: research-deposit-and-review
(manifest, CITATION.cff, self-containment, bramka redteam przed
depozytem), research-campaign (systematyczny crawl),
research-knowledge-ingestion (provenance przy zapisie),
research-context-routing, research-paper-writing,
research-to-implementation, research-to-production. Luka wspólna:
żaden skill nie wiąże w jeden protokół pomiaru kosztu per wymiana,
logu retrieval, ślepego gold i bramki push na dokładnych bajtach.
Każdy kawałek istnieje osobno, spoiwa nie ma. To jest dokładnie
miejsce, w którym misja traci koszt: nie w braku narzędzi, tylko
w braku wspólnego schematu zapisu.

### Instalacje: 0, z powodem

Wszystkie trzy nazwane skille już istnieją lokalnie. Instalacja
nowego skilla w środku misji, bez kandydata nazwanego i
przeaudytowanego, dokłada niezweryfikowaną powierzchnię i nie
zamyka żadnej z luk wyżej, bo luki są w schemacie pomiaru, nie w
braku procedury. Bezpieczna i uzasadniona instalacja wymagałaby:
nazwanego źródła, audytu treści, testu na fixture i bramki
redteam. Nic z tego nie było w zakresie tranży. Propozycja zamiast
instalacji: jeden mały skill albo sekcja w research-deposit-and-review
ze schematami night2-cost-v1 i night2-retrieval-v1 oraz walidatorem,
po misji, z redteamem.

## Push-readiness: checklista z mianownikiem

| punkt | stan | dowód albo brak |
|---|---|---|
| Manifest pakietu zgodny z bajtami | PASS lokalnie | sha256sum -c 58/58 OK, exit 0 |
| Pliki treści poza manifestem | PASS lokalnie | 59 plików, jedyny spoza to manifest |
| OPSEC ścieżki /Users/ i /home/hatch | PASS w zakresie grep | 0 trafień, bez plików binarnych |
| Emdash i endash w pakiecie | PASS w zakresie grep | 0 i 0 linii |
| Redteam na dokładnych bajtach | FAIL | kontekst misji, nie re-weryfikowane tutaj |
| Lokalne repo git pakietu | FAIL | not a git repository |
| Remote head zweryfikowany live | UNKNOWN | 5153459 tylko z zadania |
| Zgodność bajtów lokalnych z remote | UNKNOWN | brak repo i brak receiptu live |
| Koszt per wymiana zmierzony | FAIL historycznie | 0 z 900 wierszy ma pola kosztu |
| Schemat kosztu i retrieval gotowy | PASS jako projekt | ten plik, wdrożenie przed tranżą |
| Zgoda Pauliny na dokładny zakres push | UNKNOWN w tej tranży | poza zakresem, nie zgadywać |

Wynik: 5 PASS lokalnych w wąskim zakresie, 3 FAIL, 3 UNKNOWN.
Push wstrzymany. Kolejność odblokowania: naprawa punktów redteamu,
ponowny redteam PASS zero FAIL na dokładnych bajtach, odtworzenie
albo wskazanie repo z tym drzewem, receipt live remote head i
porównanie z manifestem, zgoda Pauliny na dokładny zakres, push,
receipt po pushu. Pominięcie kroku i push na czystym manifeście
byłby dokładnie tym błędem, przed którym stoi bramka.

## Co dalej, konkretnie

1. Wdrożyć schematy kosztu i retrieval przed następną tranżą
   wymian, z walidatorem i fixture zepsutym celowo. Kosztu wstecz
   nie odtwarzać.
2. Raportować koszt na poprawną odpowiedź per ramię osobno dla
   czasu, tool calli i znaków. Bez jednej waluty łącznej.
3. Redteam naprawionych bajtów przed jakąkolwiek rozmową o pushu.
4. Po misji: spoiwo skillowe koszt plus retrieval plus bramka push,
   z redteamem, zamiast instalacji cudzego skilla w biegu.
