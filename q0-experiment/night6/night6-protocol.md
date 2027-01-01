# Night6, audyt night5 dopisany do artykułu, protokół

Data: 2026-12-31 CET, heartbeat 06:28, okno misji do 11:00 CET.
Czas sprawdzony komendą date: 06:29 CET na starcie. Boot kernel
uruchomiony z kotwicą z AGENTS, affect odczytany.
Myślenie: tractatus chain exit 0, 10 wywołań, calls sha256
59249a6d, output sha256 080bc0d2; sequential chain exit 0,
7 wywołań, calls sha256 e34376ef, output sha256 91110eb7.
Chain tylko, bez call-tool.

Stan wejściowy: zestaw główny night4 domknięty, 128 zadań spoza
wiedzy modelu, 4 ramiona po 128, razem 512 wymian. Research
111/128, persona 40/128, prose 37/128, generic 42/128, różnica
research minus generic 53,91 punktu procentowego, koszt research
275 wywołań narzędzi, 2,48 na odpowiedź strict, baseline 0
zapisanych wywołań retrieval z definicji ramienia. Audyt night5
gotowy, ale nie było go w artykule. W night4-results.md PL było
zdublowane sformułowanie o świeżych zadaniach.

Zmiany tej tranży, dokładnie:
- night4-results.md: zdublowanie naprawione, nowy sha256
  f96532da1a8fbc85e31fa7f3f9722243e536325466d6fecdb50976a8c16083d3,
  hash zaktualizowany w obu manuskryptach.
- Manuskrypt EN i PL: audyt night5 dopisany w streszczeniu i w
  sekcji zestawu głównego. Próbka 80 rekordów, seed 2026123105:
  research_pass 32 ze 111, wszystkie 32 poprawne, 0 fałszywych
  PASS w próbce; porażki baseline 48, po 16 z persony, prozy i
  generycznego, 3 fałszywe FAIL, 5 granicznych, 40 błędnych.
  Żaden skorygowany wynik pełnego zestawu nie jest policzony z
  próbki. Stare zdanie, że 111 sukcesów research nie audytowano,
  zastąpione zdaniem o próbce 32 ze 111.
- Lista źródeł w obu manuskryptach: dopisane pliki night5 z
  hashami, katalog q0-experiment/night5/ obok pakietu.
- MANIFEST.sha256: hashe obu manuskryptów zaktualizowane,
  weryfikacja 58/58 OK, exit 0. Scorer odtworzył liczby, exit 0.
  Emdash 0 w EN, PL i night4-results.md. Parytet liczb EN i PL
  sprawdzony grepem.

Granice wprost: gold zastępczy, labellerzy ludzcy 0, jeden
audytor modelowy, jedna rodzina modelu, koszt samo-raportowany,
czas i tokeny niezmierzone, próbka 80 z 512 wymian nie dowodzi
pełnego zestawu. Push tylko po redteam PASS zero FAIL na
dokładnych bajtach, z receiptem live. Zero destrukcji, zero
wysyłki i publikacji poza pushem po PASS.
