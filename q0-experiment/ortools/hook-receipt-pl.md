# Receipt hooka: research_first_interceptor.py

Odczyt read-only 2026-12-31. Nic u źródła nie zmieniono, testów tam
nie uruchamiano, manuskryptów nie ruszano. Testów świadomie nie odpalano:
mogłyby zapisać cache albo stan u źródła, a to łamałoby zakres read-only.
Ścieżki wewnętrzne są w tym receipcie wstrzymane, tak jak nazwa
jednego wewnętrznego narzędzia przywoływania pamięci oraz nazwy
wewnętrznego pliku planu i wewnętrznej notatki researchowej. Pozostałe
nazwy narzędzi i metod testowych poniżej są opublikowane świadomie,
bo definiują, co hook liczy jako krok diagnostyczny albo źródłowy.
Sekcja o testach opisuje więc, co plik testowy definiuje, a nie wynik
przejścia testów.

## Pliki źródłowe

Hook:

- Ścieżka: wstrzymana (wewnętrzna)
- Rozmiar: 6469 bajtów, 195 linii
- SHA-256: `181377697edc006bbf10f2e5335fa59d62c2fffe1a07701510a8e0a69c901462`
- Powstanie pliku: 2026-09-30 12:10:08 CEST
- Ostatnia modyfikacja: 2026-10-27 13:34:10 CET

Testy:

- Ścieżka: wstrzymana (wewnętrzna)
- Rozmiar: 3324 bajty, 93 linie
- SHA-256: `a358173afbe4b7193bbd3c3f56335980762e5b9806f7345ed2610ee1ab3eff93`
- Powstanie i ostatnia modyfikacja: 2026-10-27 13:34:10 CET

Skan obu plików pod kątem wzorców `api key`, `token`, `secret`,
`password`, `passwd`, `credential`, `bearer` i `authorization` nie dał
żadnych trafień. Żadne wartości sekretów nie są tu przytoczone.

## Receipt pomiaru 2/12

Pomiar jest zapisany w docstringu hooka, linie 6-14, dosłownie
(oryginalna pisownia bez polskich znaków, zachowana jak w pliku):

```text
Zmierzone 2026-09-30 na E01 (najnowsza wersja Pythona), n=12 na wariant,
ten sam model, ten sam dysk:

    A-baseline    zrodlo jako PIERWSZE narzedzie  2/12 = 0.167
    B-expertise   to samo                             2/12 = 0.167

Siedmiu z dwunastu nie dotarlo do zrodla w ogole, dwiom nie uzylo zadnego
narzedzia. Roznicy miedzy wariantem bez skilla a wariantem ze skillem: zero.
Regula w prompcie i skill nie ruszaja zachowania. To zmierzone.
```

Czyli: zmierzono 2026-09-30 na E01 (najnowsza wersja Pythona), n=12 na
wariant, ten sam model, ten sam dysk. W obu wariantach, A-baseline
i B-expertise, źródło było PIERWSZYM narzędziem w 2 z 12 przebiegów
(0,167). Siedmiu z dwunastu nie dotarło do źródła w ogóle, dwoje nie
użyło żadnego narzędzia (zdanie w oryginale jest gramatycznie połamane,
„dwiom" jak w pliku). Różnica między wariantem bez skilla a wariantem ze
skillem: zero. Wniosek w docstringu: reguła w prompcie i skill nie
ruszają zachowania.

Ten sam receipt siedzi we wstrzykiwanym szablonie, linie 71-73:

```text
Pomiar z 2026-09-30, 12 powtorzen tego samego pytania, ten sam model:
zrodlo jako PIERWSZE narzedzie 2/12. Roznica miedzy wariantem bez
skilla a wariantem ze skillem: zero.
```

### Definicja metryki

- Jednostka: jeden przebieg tego samego pytania, 12 powtórzeń na wariant.
- Warianty: A-baseline (bez skilla) i B-expertise (ze skillem), ten sam
  model, ten sam dysk, zadanie E01 o najnowszej wersji Pythona.
- Metryka: czy narzędzie źródła było pierwszym użytym narzędziem
  w przebiegu.
- Wynik: 2/12 = 0,167 w każdym wariancie; różnica między wariantami zero.

### Czego receipt nie zawiera

To jest receipt z docstringu, nie surowe dane. Plik nie podaje nazwy
modelu, dokładnej treści pytania, tabeli przebiegów ani rubryki oceny
poza „źródło jako pierwsze narzędzie". Nie mówi też, czy „siedmiu
z dwunastu nie dotarło do źródła" liczone jest na wariant, czy łącznie,
ani czy dwoje bez żadnego narzędzia mieści się w tej siódemce.
Twierdzenie w artykule powinno więc brzmieć „docstring hooka zapisuje
2/12 w obu wariantach z 2026-09-30", a nie jak niezależnie zweryfikowany
wynik benchmarku.

## Definicja hooka

Z docstringu (linie 2, 16-39) i z kodu:

- To hook `pre_llm_call`. Nie wstrzykuje instrukcji i nie klasyfikuje
  zadania regexem. Liczy z logu sesji:
  1. czy agent w tej sesji użył już narzędzia diagnostycznego,
  2. czy jeszcze nie użył żadnego źródła,
  3. jeśli jedno i drugie, i jeszcze tego nie zgłosił, wstrzykuje fakt.
- Fail-open: błąd tego skryptu nie może zablokować Hermesa. Jeden NOTICE
  na sesję, żeby nie spamować kontekstu.
- Narzędzia diagnostyczne (probe), linia 57: `terminal`, `execute_code`,
  `read_file`, `write_file`, `patch`.
- Narzędzia źródła, linie 50-56: `web_search`, `web_extract`,
  `hyperspace_search`, `skill_view`, `skills_list`,
  wewnętrzne narzędzie przywoływania pamięci (nazwa wstrzymana),
  `session_search`, `tool_search`, `tool_describe`, `browser_exec`.
  Szablon wstrzykiwanego komunikatu wymienia pierwsze sześć z nich.
- Narzędzia sesji czyta z wewnętrznego magazynu sesji (ścieżka wstrzymana)
  w trybie tylko do odczytu, ostatnie 40 wywołań narzędzi sesji (linie 125-139).
- Stan powiadomień trzyma w wewnętrznym pliku stanu (ścieżka wstrzymana),
  TTL 1800 sekund, maksymalnie 2000 sesji (linie 46-48).
- Jeśli narzędzie źródła już wystąpiło, albo nie wystąpiło żadne
  narzędzie diagnostyczne, albo sesja była już powiadomiona, albo nie ma
  session id, hook zwraca `{}` i nic nie wstrzykuje (linie 152-177).

Dopisek arXiv z 2026-10-27 w docstringu (linie 33-39): szablon dostał
2 linie z rozwiązanymi faktami o instrumentach arXiv (ścieżka skilla, URL
API, kontrakt id_list roundtrip, RSS fallback), źródło kontraktu to
wewnętrzna notatka researchowa (nazwa wstrzymana) (16/16 zweryfikowanych ID;
2 złapania na cytat z pamięci bez roundtrip). Trigger, kadencja
i fail-open bez zmian, według docstringu. Sam tekst szablonu jest
w liniach 59-74 i zawiera przytoczony wyżej receipt 2/12.

## Testy

`test_research_first_interceptor.py` definiuje 5 metod testowych w klasie
`TestResearchFirstInterceptor`. Docstring pliku (linie 1-8) opisuje
4 asercje z wewnętrznego pliku planu (nazwa wstrzymana); w pliku
jest faktycznie o jedną metodę więcej niż te cztery.

- `test_a_no_session_id_returns_empty` (linia 43): payload bez
  `session_id` zwraca kod 0 i `{}`.
- `test_d_garbage_stdin_fail_open` (linia 48): zepsuty stdin zwraca kod 0
  i `{}` (fail-open).
- `test_b_injects_arxiv_facts_once_per_session` (linia 53): sesja
  z narzędziami `["terminal"]` (diagnostyka, bez źródła) dostaje
  `context` zawierający `ARXIV`, `id_list` i `research/arxiv`; drugie
  wywołanie tej samej sesji zwraca `{}` (raz na sesję, asercja c).
- `test_b2_src_tool_first_no_injection` (linia 72): sesja
  z `["web_search", "terminal"]` nie dostaje wstrzyknięcia, `{}`.
- `test_session_tools_error_fail_open` (linia 83): gdy odczyt narzędzi
  sesji rzuca wyjątkiem, hook i tak zwraca kod 0 i `{}`.

Testy mockują ścieżkę stanu katalogiem tymczasowym i mockują
`_session_tools`, więc ćwiczą logikę decyzji, nie żywą bazę. Wynik
uruchomienia testów nie jest zapisany w żadnym z plików i nie powstał
podczas tego odczytu. Istnienie testów jest tu udokumentowane; przejście
testów nie jest twierdzone.

## Daty w jednym miejscu

- 2026-09-29: błąd klasyfikacji regexem przywołany w docstringu (słowo
  KONTYN), linie 22-24.
- 2026-09-30: pomiar 2/12; także data powstania pliku hooka
  (12:10:08 CEST).
- 2026-10-27: dopisek arXiv do szablonu; hook ostatnio modyfikowany
  13:34:10 CET; plik testowy powstał i był modyfikowany o tej samej
  godzinie.
- 2026-12-31: ten odczyt read-only.
