# Źródła night4

Zestaw główny night4: 128 świeżych zadań, 4 ramiona, 512 wymian, gold zastępczy, 0 ludzkich oceniających.

Ten folder trzyma kopie 48 plików źródłowych night4 z workspace
artykułu, skopiowane tutaj 2026-12-31, żeby wskazanie manuskryptu
na `q0-experiment/night4/` nazywało pliki, które faktycznie tu
leżą. Z 48 plików 45 jest bajt w bajt identycznych, a 3 niosą po jednej redakcji,
ścieżkę katalogu domowego zastąpioną przez `<home>` 2026-12-31,
więc ścisły skan ścieżek domowych tego folderu jest czysty.
Oryginały zostają tam, gdzie były, i zostają bez redakcji; nic nie
usunięto. ../check_copy_drift.py porównuje każdą kopię z jej
oryginałem i kończy się błędem przy każdej innej różnicy. Ten folder nie dodaje etykiet
ludzkich i nie podnosi żadnego twierdzenia manuskryptu: granice
zapisane w plikach protokołu, wyników i redteamu poniżej zostają
granicami rozstrzygającymi.

Zawartość, 48 plików źródłowych oraz ten README, README.md
i SHA256SUMS:

- `night4-ans-generic-a.jsonl`
- `night4-ans-generic-all.jsonl`
- `night4-ans-generic-b.jsonl`
- `night4-ans-generic-fix.jsonl`
- `night4-ans-persona-a.jsonl`
- `night4-ans-persona-all.jsonl`
- `night4-ans-persona-b.jsonl`
- `night4-ans-persona-fix.jsonl`
- `night4-ans-prose-a.jsonl`
- `night4-ans-prose-all.jsonl`
- `night4-ans-prose-b.jsonl`
- `night4-ans-research-a.jsonl`
- `night4-ans-research-all.jsonl`
- `night4-ans-research-b.jsonl`
- `night4-ans-research-fix.jsonl`
- `night4-arm-prompts.md`
- `night4-gold-1.jsonl`
- `night4-gold-2.jsonl`
- `night4-gold-3.jsonl`
- `night4-gold-4.jsonl`
- `night4-gold-5.jsonl`
- `night4-gold-6.jsonl`
- `night4-gold-7.jsonl`
- `night4-gold-8.jsonl`
- `night4-gold-all.jsonl`
- `night4-merge.py`
- `night4-protocol.md`
- `night4-push-receipt.md`
- `night4-q-1.jsonl`
- `night4-q-2.jsonl`
- `night4-q-3.jsonl`
- `night4-q-4.jsonl`
- `night4-q-5.jsonl`
- `night4-q-6.jsonl`
- `night4-q-7.jsonl`
- `night4-q-8.jsonl`
- `night4-q-all.jsonl`
- `night4-redteam-r2.md`
- `night4-redteam-r3.md`
- `night4-redteam-r4.md`
- `night4-redteam-r5.md`
- `night4-redteam-r6.md`
- `night4-redteam1.md`
- `night4-redteam2.md`
- `night4-results-raw.txt`
- `night4-results.md`
- `night4-score.py`
- `night4-semantic-audit.md`

MANIFEST.sha256 w korzeniu repozytorium obejmuje 58 plików pakietu,
a nie ten folder. Pliki pakietu i q0-experiment/ leżą obok siebie w
korzeniu repozytorium, więc skrypt weryfikacji pakietu z głównego
README musi działać na drzewie samego pakietu, a nie na całym
korzeniu repozytorium; SHA256SUMS tutaj obejmuje ten folder, a
../SHA256SUMS obejmuje całe q0-experiment/. Weryfikacja:
sha256sum -c SHA256SUMS wewnątrz tego folderu.
