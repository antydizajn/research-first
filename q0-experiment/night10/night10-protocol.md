# Night10, audyt spisowy pozostałych sukcesów, protokół

Data: 2026-12-31 CET, heartbeat 09:28, okno misji do 11:00 CET.
Czas sprawdzony komendą date: 09:28 CET na starcie.
Myślenie: tractatus chain exit 0, 7 wywołań, calls sha256
3b95112f, output sha256 1de05834; sequential chain exit 0,
5 wywołań, calls sha256 33a41f14, output sha256 68ac8d05.
Chain tylko, bez call-tool. Łańcuchy porządkują strukturę
i kroki, nie dowodzą prawdy.

Stan wejściowy, zweryfikowany w tym przebiegu:
- Zestaw główny night4: 128 zadań, 4 ramiona po 128, 512 wymian.
  Research 111/128, persona 40/128, prose 37/128, generic 42/128.
- Night9 domknięty i wypchnięty, head live 3e5e60e, receipt
  night9-push-receipt.md. Eksperymentu nie powtarzam.
- Pokrycie audytu przed night10: 293 z 512 wymian. Sukcesy
  research audytowane 64/111, sukcesy baseline 68/119, porażki
  baseline 144/265, porażki research 17/17.

Luka: nieaudytowane sukcesy to jedyne miejsce, gdzie fałszywy
PASS regex mógł jeszcze zawyżyć którekolwiek ramię. Zostało ich
98: research_pass 47, persona_pass 16, prose_pass 16,
generic_pass 19. Ta tranża audytuje wszystkie 98, spis, nie
próbkę. Wykluczenia przed spisem: próbki night5 i night7 oraz
tabela 2 audytu night4, żeby żaden rekord nie liczył się dwa
razy. Plik night10-audit-sample.jsonl, 98 rekordów, sha256
e9084a50fa560f188dbcec2d1babf6cc8ce0e0809e4d85008ddde7da19b53e7f.

Audytor osobna sesja, werdykt semantyczny wobec pytania i gold,
bez weryfikacji gold w źródłach zewnętrznych. POPRAWNA znaczy
prawdziwy PASS. GRANICZNA osobno. BŁĘDNA znaczy fałszywy PASS.
Gold zastępczy, labellerzy ludzcy 0, jedna rodzina modelu,
koszt samo-raportowany, czas i tokeny niezmierzone.
Po night10 pokrycie wyniesie 391 z 512, nieaudytowane zostaną
tylko porażki baseline 121 z 265, więc żaden skorygowany wynik
pełnego zestawu nadal nie wynika. Push tylko po redteam PASS
zero FAIL na dokładnych bajtach, z receiptem live, mimicry-lab
na końcu pracy nad tekstem. Zero destrukcji, zero wysyłki
i publikacji poza pushem po PASS.
