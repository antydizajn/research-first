# Night7, audyt fałszywych PASS w pulach sukcesów, protokół

Data: 2026-12-31 CET, heartbeat 07:28, okno misji do 11:00 CET.
Czas sprawdzony komendą date: 07:28 CET na starcie. Boot kernel
uruchomiony z kotwicą z AGENTS, BOOT_KERNEL_PASS, affect odczytany.
Myślenie: tractatus chain exit 0, 5 wywołań, calls sha256
b395d4da, output sha256 c516fd11; sequential chain exit 0,
7 wywołań, calls sha256 df8ff6af, output sha256 91110eb7.
Chain tylko, bez call-tool.

Stan wejściowy, zweryfikowany w tym przebiegu:
- Zestaw główny night4 domknięty i wypchnięty w night6, head live
  1d59acd. Eksperymentu nie powtarzam.
- Scorer uruchomiony ponownie, exit 0: research 111/128,
  persona 40/128, prose 37/128, generic 42/128, różnica sparowana
  research minus generic 53,91 punktu procentowego, research tylko
  76, generic tylko 7, koszt research 275 wywołań narzędzi, 2,48
  na odpowiedź strict, baseline 0 zapisanych wywołań retrieval
  z definicji ramienia. Warstwy research: identity 47/48,
  number 41/48, negation 11/16, missing 12/16.
- Manifest pakietu github-package: 58/58 OK, exit 0. Emdash 0
  w manuskrypcie EN i PL.

Pokrycie audytu przed night7: 117 z 512 wymian.
- research_fail 17/17, wszystkie fałszywe FAIL regex.
- baseline_pass 20/119, 19 prawdziwych PASS i 1 graniczny.
- night5: research_pass 32/111, 0 fałszywych PASS w próbce;
  baseline_fail 48/265, 3 fałszywe FAIL, 5 granicznych, 40 błędnych.
Nieaudytowane przed night7: 395 z 512, w tym research_pass 79,
baseline_pass 99, baseline_fail 217.

Luka, którą zamyka ta tranża: fałszywy PASS zawyża ramię, więc
pule sukcesów są jedynym miejscem, które może zawyżyć wynik
główny. Porażki baseline audytowano już w night5 i ich fałszywe
FAIL zawyżają różnicę na korzyść research tylko przez zaniżenie
baseline, co night5 zmierzył na próbce 48 z 265.

Próbka night7, seed 2026123107, plik night7-audit-sample.jsonl,
sha256 a70bed3205fedc3d45852196af5047c986dc85f9ce0db865f4a07f4ca177f822:
research_pass 32 z pozostałych 79, persona_pass 16 z pozostałych
32, prose_pass 16 z pozostałych 32, generic_pass 16 z pozostałych
35, razem 80 rekordów. Rekordy audytowane w night4 i night5
wykluczone przed losowaniem, żeby mianownik pokrycia nie liczył
tych samych wymian dwa razy. Po night7 pokrycie wyniesie
197 z 512, research_pass 64/111, baseline_pass 68/119.

Audytor osobna sesja, werdykt semantyczny wobec pytania i gold,
bez weryfikacji gold w źródłach zewnętrznych. Gold zastępczy,
labellerzy ludzcy 0, jedna rodzina modelu, koszt samo-raportowany,
czas i tokeny niezmierzone. Z próbki nie wyliczamy skorygowanego
wyniku pełnego zestawu. Push tylko po redteam PASS zero FAIL na
dokładnych bajtach, z receiptem live. Zero destrukcji, zero
wysyłki i publikacji poza pushem po PASS.
