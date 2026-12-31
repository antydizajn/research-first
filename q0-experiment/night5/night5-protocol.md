# Night5, audyt semantyczny komórek nieaudytowanych, protokół

Data: 2026-12-31 CET, heartbeat 05:28, okno misji do 11:00 CET.
Boot: BOOT_KERNEL_PASS, manifest 5c8b814c, affect odczytany.
Myślenie: tractatus chain exit 0, calls sha256 875fb887, output
sha256 dc0c7436; sequential chain exit 0, calls sha256 abf336f2,
output sha256 8e94dfe0. Chain tylko, bez call-tool.

Stan wejściowy, zweryfikowany w tym przebiegu:
- Zestaw główny night4 domknięty przed tym heartbeatem: 128 zadań,
  4 ramiona po 128, razem 512 wymian, redteam runda 6 PASS zero
  FAIL, push receipt z head live 9e1b8a4.
- Scorer uruchomiony ponownie w tym przebiegu, exit 0: research
  111/128, persona 40/128, prose 37/128, generic 42/128, różnica
  sparowana research minus generic 53,91 punktu procentowego,
  research tylko 76, generic tylko 7, koszt research 275 tool
  calls, 2,48 na odpowiedź strict, baseline 0 zapisanych wywołań
  retrieval z definicji ramienia.
- Manifest pakietu: 58/58 OK, 0 niezgodnych. Emdash: 0 w EN, PL
  i night4-results.md.
- Porażka nazwana wprost: w night4-results.md PL nadal jest
  zdublowane "128 świeżych zadań 2026 świeżych z 2026 roku",
  1 wystąpienie, znane z redteam rundy 6 jako nieblokujące.
  Manuskrypty EN i PL tego zdublowania nie mają. Naprawa zmieni
  hash results i listę depozytu w obu manuskryptach, więc wymaga
  nowej rundy redteam przed ewentualnym pushem. W tym przebiegu
  nie naprawiano, żeby nie otwierać bramki push bez pełnej rundy.

Luka, którą zamyka ta tranża: audyt semantyczny night4 objął
porażki research 17/17 i próbkę PASS baseline 20/119. Nie objął
PASS research 111/111 ani porażek baseline 265/265, w tym persona
88, prose 91, generic 86.

Próbka night5, seed 2026123105, plik night5-audit-sample.jsonl,
sha256 82eba2f251bdccb36f53a275e42cf5ae0bddd5807b5e044886426279d5bf8c4c:
research_pass 32 ze 111, persona_fail 16 z 88, prose_fail 16 z 91,
generic_fail 16 z 86, razem 80 rekordów. Audytor osobna sesja,
werdykt semantyczny wobec pytania i gold, bez weryfikacji gold
w źródłach zewnętrznych. Gold zastępczy, labellerzy ludzcy 0,
jedna rodzina modelu, koszt samo-raportowany, czas i tokeny
niezmierzone. Z próbki nie wyliczamy skorygowanego wyniku
pełnego zestawu. Push tylko po PASS zero FAIL na dokładnych
bajtach, jeśli audyt wymusi zmianę artykułu EN i PL.

Mimicry-lab na końcu pracy nad tym tekstem: lint_copy.py --mode POST,
PASS, fails 0, jedno ostrzeżenie sentence_window2_risk, nie FAIL.
Parytet liczb EN i PL sprawdzony grepem: 111, 40, 37, 42 na 128,
275 i 53,91 w obu manuskryptach.
