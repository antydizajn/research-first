# Night8, audyt porażek baseline, protokół

Data: 2026-12-31 CET, heartbeat 08:28, okno misji do 11:00 CET.
Czas sprawdzony komendą date: 08:29 CET na starcie.
Myślenie: tractatus chain exit 0, 5 wywołań, calls sha256
7c346178, output sha256 62ecfd80; sequential chain exit 0,
6 wywołań, calls sha256 a6fb627a, output sha256 8e94dfe0.
Chain tylko, bez call-tool.

Stan wejściowy, zweryfikowany w tym przebiegu:
- Zestaw główny night4 domknięty i wypchnięty w night7, head live
  75e0047. Eksperymentu nie powtarzam.
- Scorer uruchomiony ponownie, exit 0: research 111/128,
  persona 40/128, prose 37/128, generic 42/128, różnica sparowana
  research minus generic 53,91 punktu procentowego, koszt research
  275 wywołań narzędzi, 2,48 na odpowiedź strict, baseline 0
  zapisanych wywołań retrieval z definicji ramienia.
- Manifest pakietu github-package: 58/58 OK, exit 0.

Pokrycie audytu przed night8: 197 z 512 wymian.
research_pass 64/111, wszystkie poprawne. baseline_pass 68/119,
65 prawdziwych i 3 graniczne. research_fail 17/17, wszystkie
fałszywe FAIL. baseline_fail 48/265, 3 fałszywe FAIL, 5 granicznych,
40 błędnych. Nieaudytowane: 315 z 512, w tym baseline_fail 217.

Luka, którą zamyka ta tranża: fałszywy FAIL porażki baseline
zaniża baseline i zawyża różnicę na korzyść research. Night5
zmierzył to na próbce 48 z 265. Night7 wskazał jako następną
tranżę kolejny audyt porażek baseline, których zostało 217
nieaudytowanych: persona_fail 72 z 88, prose_fail 75 z 91,
generic_fail 70 z 86.

Próbka night8, seed 2026123108, plik night8-audit-sample.jsonl,
sha256 0d9b4c5a48609e3de57ff478327f915376ac76dd13d44f5f57c40cc322180f5d:
persona_fail 32 z pozostałych 72, prose_fail 32 z pozostałych 75,
generic_fail 32 z pozostałych 70, razem 96 rekordów. Rekordy
audytowane w night5 i night7 wykluczone przed losowaniem.
Po night8 pokrycie wyniesie 293 z 512, baseline_fail 144/265.

Audytor osobna sesja, werdykt semantyczny wobec pytania i gold,
bez weryfikacji gold w źródłach zewnętrznych. POPRAWNA znaczy
fałszywy FAIL regex. GRANICZNA osobno. BŁĘDNA znaczy prawdziwy
FAIL. Gold zastępczy, labellerzy ludzcy 0, jedna rodzina modelu,
koszt samo-raportowany, czas i tokeny niezmierzone. Z próbki nie
wyliczamy skorygowanego wyniku pełnego zestawu. Push tylko po
redteam PASS zero FAIL na dokładnych bajtach, z receiptem live.
Zero destrukcji, zero wysyłki i publikacji poza pushem po PASS.
