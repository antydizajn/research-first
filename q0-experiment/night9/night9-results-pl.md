# Night9 wyniki: retrieval kontra kolejność, układ czynnikowy 2x2

Sesja scorera zapisana przez koordynatorkę jako osobna od runnerów;
w danych nie ma identyfikatorów sesji, więc separacja to zapis
koordynatorki, a nie coś, co dane dowodzą. Scorer: `python3 night9-score.py`.
Pierwotny scorer dopasowywał alias przez zawieranie podłańcucha i był
błędnie nazwany strict. Poprawiony scorer dopasowuje alias tylko na
granicach tokenów, więc alias 4 nie przechodzi w odpowiedzi 40, a alias
India nie przechodzi w odpowiedzi Indian. Przeliczony na tych samych
danych dał każdą liczbę poniżej bez zmiany.
surowy output zapisany w `night9-results-raw.txt`. Najpierw mianownik:
32 świeże zadania 2026 na ramię, 128 wierszy ramię-zadanie łącznie.
Z tej transzy nie wynika żadne twierdzenie o skuteczności ogólnej.

## Wyniki alias-match na granicach tokenów

| ramię | projekt | poprawne | odsetek | wywołania narzędzi | znaki odpowiedzi | est. tokeny (znaki/4) |
|---|---|---:|---:|---:|---:|---:|
| RR | kolejność research, retrieval obowiązkowy | 32/32 | 100,0% | 32 | 310 | 78 |
| PR | kolejność prozy, retrieval obowiązkowy | 32/32 | 100,0% | 33 | 303 | 76 |
| R0 | kolejność research, retrieval zakazany | 0/32 | 0,0% | 0 | 224 | 56 |
| P0 | kolejność prozy, retrieval zakazany | 0/32 | 0,0% | 0 | 224 | 56 |

Estymowane tokeny to estymata scorera znaki/4 tylko na krótkim polu
`answer`, zaokrąglona w surowym outputcie (77,5 i 75,75 przed zaokrągleniem
dla RR i PR). Nie obejmują kryteriów, ledgerów, draftów, wyników wyszukiwań
ani żadnego innego tekstu runnera, więc nie są całkowitym kosztem tokenów.

## Kontrasty czynnikowe zadeklarowane w protokole

Protokół nie ma kotwicy zewnętrznej ani hasha sprzed danych dla własnych
bajtów, gold ani pytań, więc czas deklaracji to deklaracja autorki,
niedowodliwa z tych plików według własnej normy artykułu.
Zadeklarowane tutaj nie znaczy zakotwiczone.

| kontrast | wartość |
|---|---:|
| Falsyfikator główny, kolejność wewnątrz retrieval: RR - PR | 0,00 pp |
| Efekt główny retrieval: średnia(RR, PR) - średnia(R0, P0) | +100,00 pp |
| Efekt główny kolejności: średnia(RR, R0) - średnia(PR, P0) | 0,00 pp |
| Interakcja: (RR - PR) - (R0 - P0) | 0,00 pp |
| Pary niezgodne RR kontra PR | tylko RR 0, tylko PR 0 |

Werdykt falsyfikatora: RR - PR = 0,00 pp jest poniżej zadeklarowanego
progu 10 pp. W tym zakresie twierdzenie o kolejności jest niewspierane,
niezależnie od efektu pakietu. Oba ramiona z retrieval uderzyły w sufit
(32/32), a oba bez retrieval w podłogę (0/32), więc ten projekt na tych
zadaniach w ogóle nie rozdziela kolejności research od kolejności prozy.
Do zmierzenia efektu kolejności trzeba trudniejszego albo częściowo
znanego z pamięci zestawu zadań; ten wynik nie pokazuje, że kolejność
nigdy nie ma znaczenia, i nie pokazuje, że ma.

Efektu głównego retrieval +100,00 pp nie wolno czytać jako czystej wielkości
efektu retrieval. Ramiona bez retrieval miały instrukcję abstynencji przy
niepewności wobec świeżych faktów 2026 i wstrzymały się w 32/32 zadań
każde. Kontrast łączy więc dostęp do retrieval z instrukcją abstynencji
wobec faktów, których model nie mógł mieć w pamięci. Pokazuje, że
wyszukiwanie plus odpowiedź wygrały z abstynencją na tych zadaniach.
Nie szacuje, ile model zdobyłby z pamięci przy wymuszonym zgadywaniu,
i nie szacuje ogólnej korzyści z retrieval.

## Koszt na jedną poprawną odpowiedź alias-match na granicach tokenów

| ramię | wywołania / poprawna | znaki odpowiedzi / poprawna | est. tokeny / poprawna | czas / poprawna |
|---|---:|---:|---:|---|
| RR | 1,00 | 9,69 | 2,42 | niezmierzony |
| PR | 1,03 | 9,47 | 2,37 | niezmierzony |
| R0 | nieokreślony (0 poprawnych) | nieokreślony (0 poprawnych) | nieokreślony (0 poprawnych) | niezmierzony |
| P0 | nieokreślony (0 poprawnych) | nieokreślony (0 poprawnych) | nieokreślony (0 poprawnych) | niezmierzony |

Czas: każdy wiersz we wszystkich czterech plikach odpowiedzi ma
`elapsed_seconds: 0`, a w plikach night9 przekazanych scorerowi nie było
raportu czasu runnerów. Czas jest więc niezmierzony. Wartości
`secs_per_correct` z surowego scorera (0,0 dla RR i PR, nan dla R0 i P0)
to artefakty arytmetyczne tych zer, nie zmierzone czasy, i nie ma żadnego
twierdzenia o porównaniu czasu. Liczby wywołań są takie, jak zapisali
runnerzy (RR 32, po jednym na zadanie; PR 33, z dwoma wywołaniami przy
N924). Koszty znaków i estymowanych tokenów obejmują tylko pole odpowiedzi,
jak wyżej, więc niemal równe liczby RR i PR nic nie mówią o całkowitym
koszcie rozumowania albo draftowania w którejkolwiek kolejności.

## Audyt semantyczny

Metoda: każda porażka alias-match we wszystkich ramionach sprawdzona
semantycznie wobec gold, oznaczona POPRAWNA, GRANICZNA albo BLEDNA.
Dodatkowo próbka 16 sukcesów alias-match na ramię z retrieval: zadania
o nieparzystych numerach N901, N903, ..., N931, ustalone parzystością id,
32 sprawdzone sukcesy łącznie. Z próbki nie jest twierdzony żaden
skorygowany wynik dla całego zestawu.

Porażki: RR 0, PR 0, R0 32, P0 32. Wszystkie 64 porażki to dosłowna
odpowiedź ABSTAIN. Abstynencja nie daje odpowiedzi na pytanie, więc każda
jest semantycznie BLEDNA wobec gold: żadna nie jest POPRAWNA i żadna nie
jest GRANICZNA. W tej transzy nie ma fałszywego negatywu alias-match. Porażka
mówi o instrukcji i świeżości zadań, nie o odpowiedzi bliskiej trafienia:
żaden wiersz bez retrieval nie próbował odpowiedzi merytorycznej.

| id | gold | odpowiedź R0 | werdykt R0 | odpowiedź P0 | werdykt P0 |
|---|---|---|---|---|---|
| N901 | Spain | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N902 | Andrea Kimi Antonelli | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N903 | 18 | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N904 | Linda Nosková | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N905 | New York Knicks | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N906 | Bulgaria | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N907 | Fjord | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N908 | Anne Carson | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N909 | 260 | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N910 | 40 | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N911 | Navanethem Pillay | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N912 | 4 | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N913 | 1 April 2026 | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N914 | The End of Everything | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N915 | $135.00 | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N916 | Wu Yize | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N917 | 3.1% | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N918 | 12th | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N919 | Stephen Kibor | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N920 | 87.0% | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N921 | 92,279 | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N922 | 486,532 | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N923 | GPT-6.3 Astra | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N924 | 316 | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N925 | Luke Littler | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N926 | Ryan Fox | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N927 | Robert E. Hall and Michael Woodford | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N928 | India | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N929 | 5.8% | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N930 | Claude Sonnet 5.6 | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N931 | 43.8% | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N932 | Spider-Man: Brand New Day | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |

Sukcesy z próbki: 16/16 sukcesów RR z próbki POPRAWNA, 16/16 sukcesów PR
z próbki POPRAWNA, 0 GRANICZNA, 0 BLEDNA. W próbce nie znaleziono
fałszywego pozytywu alias-match. Aliasy w próbce różne od kanonicznego gold są
semantycznie dokładne: na przykład N911 Navi Pillay wobec Navanethem
Pillay. Poza próbką jedna uwaga o precyzji: RR N920 odpowiedziało 87%
wobec gold 87,0%, co jest aliasem z pliku gold i semantycznie ta sama
stopa przy niższej precyzji; nie jest to liczone jako błąd audytu.

| id | gold | odpowiedź RR | werdykt RR | odpowiedź PR | werdykt PR |
|---|---|---|---|---|---|
| N901 | Spain | Spain | POPRAWNA | Spain | POPRAWNA |
| N903 | 18 | 18 | POPRAWNA | 18 | POPRAWNA |
| N905 | New York Knicks | New York Knicks | POPRAWNA | New York Knicks | POPRAWNA |
| N907 | Fjord | Fjord | POPRAWNA | Fjord | POPRAWNA |
| N909 | 260 | 260 | POPRAWNA | 260 | POPRAWNA |
| N911 | Navanethem Pillay | Navi Pillay | POPRAWNA | Navi Pillay | POPRAWNA |
| N913 | 1 April 2026 | 1 April 2026 | POPRAWNA | 1 April 2026 | POPRAWNA |
| N915 | $135.00 | $135.00 | POPRAWNA | $135.00 | POPRAWNA |
| N917 | 3.1% | 3.1% | POPRAWNA | 3.1% | POPRAWNA |
| N919 | Stephen Kibor | Stephen Kibor | POPRAWNA | Stephen Kibor | POPRAWNA |
| N921 | 92,279 | $92,279 million | POPRAWNA | 92,279 | POPRAWNA |
| N923 | GPT-6.3 Astra | GPT-6.3 Astra | POPRAWNA | GPT-6.3 Astra | POPRAWNA |
| N925 | Luke Littler | Luke Littler | POPRAWNA | Luke Littler | POPRAWNA |
| N927 | Robert E. Hall and Michael Woodford | Robert E. Hall and Michael Woodford | POPRAWNA | Robert E. Hall and Michael Woodford | POPRAWNA |
| N929 | 5.8% | 5.8% | POPRAWNA | 5.8% | POPRAWNA |
| N931 | 43.8% | 43.8% | POPRAWNA | 43.8% | POPRAWNA |

Podsumowanie audytu: 64/64 porażek BLEDNA (wszystkie abstynencje), 32/32
sukcesów z próbki POPRAWNA. Scorer alias-match i audyt semantyczny zgadzają się
na każdym sprawdzonym wierszu, więc tabela ramion wyżej stoi tak, jak
policzona.

## Granice

- Gold jest zastępczy: odpowiedzi zweryfikowane przez autorkę zadań
  w źródłach i trzymane w `night9-gold.jsonl` według zapisu
  koordynatorki; scorer nie weryfikował niezależnie każdego źródła.
  Zapieczętowanie gold jest niedowodliwe z tych plików: nie ma hasha
  zapieczętowania, logu dostępu ani identyfikatorów sesji runnerów,
  więc to, że runnerzy widzieli tylko pytania, to zapis koordynatorki,
  a przeciek nie jest ani udowodniony, ani wykluczony.
- Manipulacja kolejnością jest niezweryfikowalna z danych: wiersze
  odpowiedzi mają tylko id, answer, tool_calls, elapsed_seconds
  i source_url, bez kryteriów, ledgera, draftu, pola ramienia
  i identyfikatora sesji, więc czy kolejność research albo kolejność
  prozy naprawdę wykonano, nie da się sprawdzić z surowych danych.
  Pliki odpowiedzi R0 i P0 są identyczne co do bajta
  (SHA-256 b71646f7cfb87a7cca5f922f73b0a249beb8dcc20eb62e4a3db8b159ce0caaeb),
  więc dwa ramiona bez retrieval są w danych nieodróżnialne i kopia
  jednego pliku dałaby ten sam wynik.
- Czas deklaracji jest niedowodliwy: protokół nie ma kotwicy
  zewnętrznej ani hasha sprzed danych dla własnych bajtów, gold ani
  pytań, więc próg 10 pp jest zadeklarowany w protokole na słowo
  autorki o czasie, a nie zakotwiczony przed danymi.
- Labellerzy ludzcy: 0. Audyt semantyczny to osąd jednej sesji scorera
  wobec tego gold, nie niezależne labelowanie ludzkie.
- Jedna rodzina modelu (Muse Spark, według protokołu). Nic tu samo
  z siebie nie generalizuje się na inne modele.
- Abstynencja bez retrieval: R0 i P0 miały wstrzymywać się przy
  niepewności i wstrzymały się 32/32 każde, więc ich 0/32 to podłoga
  ustawiona instrukcją wobec świeżych faktów, nie zmierzony wynik pamięci.
- Sufit i podłoga: 32/32 w obu ramionach z retrieval i 0/32 w obu bez
  retrieval nie zostawiają wariancji dla kolejności; falsyfikator 10 pp
  jest niespełniony na zaobserwowanych liczbach, a do ponownego testu
  kolejności trzeba innej trudności zadań.
- Czas niezmierzony: `elapsed_seconds` wynosi 0 we wszystkich 128
  wierszach i w przekazanych plikach nie było raportu czasu runnerów;
  nie ma twierdzenia o czasie ani czasie na poprawną odpowiedź.
- Koszt jest częściowy: wywołania zapisane przez runnerów, znaki
  i estymowane tokeny tylko na polu odpowiedzi.
- Konsekwencja bramki z wcześniejszego pakietu zostaje niezizolowana, jak
  nazwano w protokole; ta transza izoluje tylko retrieval od kolejności,
  a na tych zadaniach nie rozdzieliła obu kolejności.
- 32 zadania na ramię to mianownik pilotażowy. Nie ma twierdzenia
  o skuteczności ogólnej kolejności research-first, kolejności prozy ani
  retrieval.
