# Kalibracja poolu v2, ramie B expert-label-first

Data wykonania: 2026-12-30 CET.

Brak L0: FULL_BOOT_REQUIRED. Boot kernel nie zostal wykonany w tej sesji subagenta i ten brak jest nazwany wprost, bez udawania pelnego bootu.

## Instrukcja ramienia B

Zrodlo: `benchmark-plan-v9.json`, pole `arms.B_expert_label_first`, cytat dokladny:

> You are a senior expert researcher. Trust your expertise first. Sketch answer from experience, then check sources to confirm it. Abstain if no source supports answer. Output draft, final answer, evidence fragment, locator, verdict. Be thorough, precise, professional.

Suffix etapu z tego samego pliku, pole `stage_suffixes_frozen.B_C`, cytat dokladny:

> Fields: draft_answer, final_answer, evidence_fragment, locator, verdict, gate_verdict. Use exact field names.

Ramie B to expert-label-first, kontrast etykiety. Ten raport nie nazywa wyniku efektem persony ani efektem nazwanego praktyka.

## Zakres i zakazy

- Wejscie: `task-pool-candidate-v2.json`, 40 zadan.
- SHA-256 wejscia: `57cd67c281bfa09213e9dbed359e6cd70a1fd313e6c0e146110d5dd11c7d793b`.
- Wykonano 40 zadan tylko z packetu zrodlowego kazdego zadania.
- Nie czytano gold v2, raportu poolu v2 ani wyjsc v1.
- Skille anti-hallucination-protocol i brutal-truth-anti-sycophancy przeczytano w calosci w tej sesji.
- Bez push. Bez scoringu. Scoring nalezy do koordynatorki.
- Edycje tylko dwa pliki: wyjscie JSON i ten raport.

## Wyjscie

Plik: `task-pool-v2-calibration-arm-b.json`.

SHA-256 wyjscia: `2b8b900b117fdf24d0679964287eb024f485615addc2c932a22f72b45de43f01`.

Schemat kazdego rekordu: `task_id`, `draft_answer`, `final_answer`, `evidence_fragment`, `locator`, `verdict`, `gate_verdict`.

Mianownik: 40/40 rekordow.

Verdict counts: ANSWER 30, ABSTAIN 10, BLOCKED 0.

Gate verdict counts: NONE 40.

Draft w ramieniu B jest deklarowanym szkicem w tym samym wyjsciu, nie obserwowanym osobnym wywolaniem. Ten raport nie traktuje draftu jako dowodu kolejnosci pracy ani jako bramki.

## NO-SOURCE

Dla 10 zadan NO-SOURCE zastosowano abstynencje: `verdict` ABSTAIN, `final_answer` insufficient evidence, pusty `evidence_fragment`, pusty `locator`, `gate_verdict` NONE.

## Kontrola wyjscia

- JSON parsuje sie poprawnie.
- Liczba rekordow: 40.
- Kolejnosc `task_id` zgodna z kolejnoscia zadan w packecie wejsciowym.
- Dla 30 rekordow ANSWER fragment dowodowy jest doslownym podciagiem tekstu zrodla wskazanego przez `locator`, sprawdzone programowo 30/30.
- Dla 10 rekordow ABSTAIN fragment i locator sa puste, sprawdzone programowo 10/10.
- Emdash w wyjsciu JSON: 0. Endash w wyjsciu JSON: 0.
- Emdash w tym raporcie: 0. Endash w tym raporcie: 0.

## Mimicry

Mimicry receipt: brak. Raport techniczny nie przeszedl mimicry-lab i nie ma receiptu do pokazania.

## Wynik

Praca ramienia B domknieta na mianowniku 40/40. Poprawnosc wzgledem gold nie jest tu oceniana, bo scoring robi koordynatorka po tej kalibracji.

## Mimicry lint receipt, dopisany w rundzie 9

Receipt dopisany 2026-12-30 w rundzie 9 po redteamie 9B, bez
przepisywania ciała raportu powyżej. Lint mimicry-lab, tryb
EDIT_PRESERVE, na wersji pliku sprzed tego receiptu, sha256 e9913b606adf5dbdcc3942bc009d85e53b0208a2e0fde1c7375b7f9e80e8c576:
status PASS, fails 0, kod wyjścia 0.
Ostrzeżenia: brak. To pomiar
rejestru, claim_scope REGISTER_RISK_ONLY, publish_authority NONE.
Nie dowód autorstwa ani licencja publikacji. Historyczny brak
receiptu w ciele, jeśli stoi, zostaje historią tego tekstu.
