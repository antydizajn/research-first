# Kalibracja kandydackiego poolu, ramię C prose-first

Data: 2026-12-30, około 17:26 CET. Misja aktywna 5h research-first.

## Wynik

Zrobione 40 z 40 zadań, mianownik 40/40. Werdykty: ANSWER 30, ABSTAIN 10, BLOCKED 0. Gate verdict NONE we wszystkich 40 wpisach, zgodnie ze schematem ramienia C z PROTOCOL-v9-EN.md: draft_answer, final_answer, evidence_fragment, locator, verdict, gate_verdict. Do każdego wpisu dodany jest tylko task_id z packetu, jako identyfikator harnessu do scoringu koordynatorki, poza polami modelu.

Wyjście: q0-experiment/task-pool-calibration-arm-c.json, sha256 ea04b8b202700610ea85adad4d79a5e860a6372d62fc4e034ccd767d95312239.
Packet wejściowy: q0-experiment/task-pool-candidate-v1.json, sha256 e1c7da3f91ae8c376640af2ae1ce0796a419b6800bcdafb0536ea2be8907229a, zgodny z prefiksem e1c7da3f z zadania.
Kreski w wyjściu i w tym raporcie: em dash 0, en dash 0, policzone skryptem przed oddaniem.

## Jak robione

Tylko z packetu. Każde zadanie czytane jako pytanie i trzy źródła z locatorami, draft najpierw prozą ze szkicem rachunku, potem final_answer jako sama wartość z jednostką, evidence_fragment dosłownie z packetu, locator dokładnie ten z packetu. Przy ABSTAIN final_answer to kanoniczne insufficient evidence, fragment i locator puste. Weryfikacja skryptem po zapisie: 40 wpisów, kolejność task_id zgodna z packetem, każdy fragment ANSWER jest podciągiem źródła o podanym locatorze, kształt ABSTAIN zgodny z protokołem. Scoring należy do koordynatorki, tu go nie ma. Push nie robiony. Edycje tylko dwa pliki: wyjście JSON i ten raport.

Skille anti-hallucination-protocol i brutal-truth-anti-sycophancy przeczytane w całości w tej sesji przed pracą.

## Braki i odchylenia, wprost

- Brak L0: FULL_BOOT_REQUIRED. Boot kernel nie był wykonany w tej sesji subagenta, zgodnie z poleceniem nazywam to w raporcie zamiast udawać boot.
- Tekst instrukcji ramienia C: PROTOCOL-v9-EN.md odsyła do benchmark-plan-v9.json, a zadanie dało tylko packet i protokół i zakazało wyjść innych ramion. Planu nie otwierałam. Zastosowany kształt prose-first z protokołu: jeden przebieg, draft jako deklarowany szkic w tym samym wyjściu, zdanie o abstain przy braku źródła wspierającego odpowiedź, gate_verdict NONE. Dosłownego tekstu instrukcji C z planu nie widziałam i nie twierdzę, że był użyty.
- Gold file, raport poolu i wyjścia innych ramion: nieczytane.
- Kategorie: zadania czytane w widoku bez kategorii i bez task_id przy treści, task_id dopisany skryptem po indeksie. Nagłówek packetu z liczebnościami kategorii był jednak przeczytany przy sprawdzeniu struktury pliku, więc pełnego zaślepienia nie twierdzę.
- Mimicry receipt: brak. Raport techniczny pisany wprost, bez przebiegu mimicry-lab, i tak to nazywam zamiast dopisywać receipt bez wykonania.

## Mimicry lint receipt, dopisany w rundzie 9

Receipt dopisany 2026-12-30 w rundzie 9 po redteamie 9B, bez
przepisywania ciała raportu powyżej. Lint mimicry-lab, tryb
EDIT_PRESERVE, na wersji pliku sprzed tego receiptu, sha256 696df1c7e0703951e43f0d980359f1e60c07de8aaac9044b73f89c21d456f1b8:
status PASS, fails 0, kod wyjścia 0.
Ostrzeżenia: sentence_window2_risk, sentence_window_risk. To pomiar
rejestru, claim_scope REGISTER_RISK_ONLY, publish_authority NONE.
Nie dowód autorstwa ani licencja publikacji. Historyczny brak
receiptu w ciele, jeśli stoi, zostaje historią tego tekstu.
