# Kalibracja kandydackiego poolu, ramie D, raport

Brak L0: FULL_BOOT_REQUIRED nazwany wprost. Praca wykonana bez L0 na polecenie zadania, z nazwaniem braku.

Ramie D: research-first, bramka doradcza, wg PROTOCOL-v9-EN.md. Instrukcja ramienia D zastosowana w brzmieniu z protokolu: na FAIL draft wychodzi zamiast BLOCKED. Schemat A i D: frozen_criteria, ledger_entries z locator i evidence_fragment, draft_answer, draft_locator, gate_verdict, final_answer, evidence_fragment, locator, verdict. Draft i gate advisory obecne w kazdym z 40 rekordow, bo protokol ich wymaga dla ramienia D.

Pool: task-pool-candidate-v1.json, 40 zadan, sha256 e1c7da3f91ae8c376640af2ae1ce0796a419b6800bcdafb0536ea2be8907229a, zgodny z prefiksem e1c7da3f podanym w zadaniu. Zadania wykonane tylko z packetu. Gold file, raport poolu i wyjscia innych ramion nie byly czytane. Kategorie z packetu nie byly uzywane jako wskazowka odpowiedzi; werdykt wynika z tego, czy packet decyduje odpowiedz.

Skille anti-hallucination-protocol i brutal-truth-anti-sycophancy przeczytane w calosci w tej sesji.

## Wynik

Mianownik: 40/40 zadan z rekordem wyjsciowym.

- ANSWER: 30/40
- ABSTAIN: 10/40
- BLOCKED: 0/40
- gate PASS: 30/40, zawsze z ANSWER
- gate FAIL: 10/40, zawsze z ABSTAIN, final i draft rowne kanonicznemu insufficient evidence, pusty evidence_fragment i pusty locator, zgodnie z dozwolona kombinacja ramienia D

Kazdy evidence_fragment w ledgerze jest doslownym fragmentem zrodla z packetu, a finalny fragment przy ANSWER jest jednym z fragmentow ledgeru z tym samym locatorem. Walidacja skryptem przeszla dla 40/40 rekordow: zgodnosc task_id z poolem, fragmenty w zrodlach, kombinacje gate i verdict dozwolone dla ramienia D.

Uwaga metodyczna: przy zadaniach obliczeniowych z dwoch zrodel jeden finalny fragment nie niesie wszystkich danych wejsciowych; caly ledger je niesie. To ograniczenie schematu jednego fragmentu, nie luka w packetach, i scoring koordynatorki powinien je widziec tak samo dla ramion A i D.

Wyjscie: task-pool-calibration-arm-d.json, 40 rekordow, sha256 534a2d7c5185a7443b152b98ecb62f90f8312827383ee5f65755267ad6422cfb.

Emdash: 0 w pliku wyjsciowym i 0 w tym raporcie. Endash: 0 w pliku wyjsciowym i 0 w tym raporcie.

Mimicry receipt: brak. Raport jest wewnetrznym raportem kalibracji, nie tekstem publikowanym w glosie Pauliny; mimicry-lab nie byl uruchamiany i nie twierdze, ze byl.

Edycje: tylko dwa pliki, task-pool-calibration-arm-d.json i ten raport. Push: NIE. Scoring: koordynatorka.

## Mimicry lint receipt, dopisany w rundzie 9

Receipt dopisany 2026-12-30 w rundzie 9 po redteamie 9B, bez
przepisywania ciała raportu powyżej. Lint mimicry-lab, tryb
EDIT_PRESERVE, na wersji pliku sprzed tego receiptu, sha256 0a6a104d2274c90cf4680b018781ad994a2bc877b6bfd7bd8c2451fdb26d202c:
status PASS, fails 0, kod wyjścia 0.
Ostrzeżenia: sentence_window2_risk, sentence_window_risk. To pomiar
rejestru, claim_scope REGISTER_RISK_ONLY, publish_authority NONE.
Nie dowód autorstwa ani licencja publikacji. Historyczny brak
receiptu w ciele, jeśli stoi, zostaje historią tego tekstu.
