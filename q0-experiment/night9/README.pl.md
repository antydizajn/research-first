# Źródła night9

Sprawdzenie czynnikowe night9, retrieval wobec kolejności: 32 świeże zadania na ramię, 128 wierszy ramię-zadanie.

Ten folder trzyma kopie 15 plików źródłowych night9 z workspace
artykułu, skopiowane tutaj 2026-12-31, żeby wskazanie manuskryptu
na `q0-experiment/night9/` nazywało pliki, które faktycznie tu
leżą. Z 15 plików 14 jest bajt w bajt identycznych, a 1 niesie jedną redakcję,
ścieżkę katalogu domowego zastąpioną przez `<home>` 2026-12-31,
więc ścisły skan ścieżek domowych tego folderu jest czysty.
Oryginały zostają tam, gdzie były, i zostają bez redakcji; nic nie
usunięto. ../check_copy_drift.py porównuje każdą kopię z jej
oryginałem i kończy się błędem przy każdej innej różnicy. Ten folder nie dodaje etykiet
ludzkich i nie podnosi żadnego twierdzenia manuskryptu: granice
zapisane w plikach protokołu, wyników i redteamu poniżej zostają
granicami rozstrzygającymi.

Zawartość, 15 plików źródłowych oraz ten README, README.md
i SHA256SUMS:

- `night9-ans-p0.jsonl`
- `night9-ans-pr.jsonl`
- `night9-ans-r0.jsonl`
- `night9-ans-rr.jsonl`
- `night9-gold.jsonl`
- `night9-protocol.md`
- `night9-push-receipt.md`
- `night9-q.jsonl`
- `night9-redteam-r2.md`
- `night9-redteam.md`
- `night9-results-pl.md`
- `night9-results-raw.txt`
- `night9-results.md`
- `night9-runner-briefs.md`
- `night9-score.py`

MANIFEST.sha256 w korzeniu repozytorium obejmuje 58 plików pakietu,
a nie ten folder. Pliki pakietu i q0-experiment/ leżą obok siebie w
korzeniu repozytorium, więc skrypt weryfikacji pakietu z głównego
README musi działać na drzewie samego pakietu, a nie na całym
korzeniu repozytorium; SHA256SUMS tutaj obejmuje ten folder, a
../SHA256SUMS obejmuje całe q0-experiment/. Weryfikacja:
sha256sum -c SHA256SUMS wewnątrz tego folderu.
