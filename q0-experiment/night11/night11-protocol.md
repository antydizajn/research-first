# Night11, audyt spisowy pozostałych porażek baseline, protokół

Data: 2026-12-31 CET, heartbeat 10:28, okno misji do 11:00 CET.
Czas sprawdzony komendą date: 10:28 CET na starcie.
Myślenie: tractatus chain exit 0, 6 wywołań, calls sha256
f06e2be1, output sha256 4fd73a05; sequential chain exit 0,
5 wywołań, calls sha256 88a78645, output sha256 68ac8d05.
Chain tylko, bez call-tool. Łańcuchy porządkują strukturę
i kroki, nie dowodzą prawdy.

Stan wejściowy, zweryfikowany w tym przebiegu:
- Zestaw główny night4: 128 zadań, 4 ramiona po 128, 512 wymian.
  Scorer uruchomiony ponownie, exit 0: research 111/128,
  persona 40/128, prose 37/128, generic 42/128, różnica
  research minus generic 53,91 punktu procentowego, koszt
  research 275 wywołań, 2,48 na odpowiedź strict, baseline
  0 zapisanych wywołań retrieval z definicji ramienia.
- Night10 domknięty i wypchnięty, head live 42ca4a0, receipt
  night10-push-receipt.md. Eksperymentu nie powtarzam.
- Pokrycie audytu przed night11: 391 z 512 wymian. Sukcesy
  research 111/111, sukcesy baseline 119/119, porażki
  research 17/17, porażki baseline 144/265.

Luka: nieaudytowane zostało dokładnie 121 porażek baseline:
persona_fail 40 z 88, prose_fail 43 z 91, generic_fail 38
z 86. Ta tranża audytuje wszystkie 121, spis, nie próbkę.
Wykluczenia przed spisem: rekordy audytowane w night5
i night8, żeby żaden rekord nie liczył się dwa razy. Plik
night11-audit-sample.jsonl, 121 rekordów, sha256
2220f1c3c29b043e1219f4ec720142933f1bc6aabf243c57097c52c58ccc46d9.

Audytorzy osobne sesje, po jednej na ramię, werdykt
semantyczny wobec pytania i gold, bez weryfikacji gold
w źródłach zewnętrznych. POPRAWNA znaczy fałszywy FAIL
regex. GRANICZNA osobno. BŁĘDNA znaczy prawdziwy FAIL.
Gold zastępczy, labellerzy ludzcy 0, jedna rodzina modelu,
koszt samo-raportowany, czas i tokeny niezmierzone.
Po night11 pokrycie wyniesie 512 z 512, więc skorygowany
wynik pełnego zestawu wynika arytmetycznie z audytów,
z granicznymi liczonymi osobno, nigdy jako poprawne.
Push tylko po redteam PASS zero FAIL na dokładnych
bajtach, z receiptem live, mimicry-lab na końcu pracy
nad tekstem. Zero destrukcji, zero wysyłki i publikacji
poza pushem po PASS.
