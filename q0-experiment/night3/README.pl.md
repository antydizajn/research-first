# Źródła night3

Pilotaż night3: 16 świeżych zadań, 4 ramiona, 64 wymiany, gold zastępczy, 0 ludzkich oceniających.

Ten folder trzyma kopie bajt w bajt 18 plików źródłowych
night3 z workspace artykułu, skopiowane tutaj 2026-12-31, żeby
wskazanie manuskryptu na `q0-experiment/night3/` nazywało pliki,
które faktycznie tu leżą. Oryginały zostają tam, gdzie były; nic nie
usunięto ani nie przepisano w kopii. Ten folder nie dodaje etykiet
ludzkich i nie podnosi żadnego twierdzenia manuskryptu: granice
zapisane w plikach protokołu, wyników i redteamu poniżej zostają
granicami rozstrzygającymi.

Zawartość, 18 plików źródłowych oraz ten README, README.md
i SHA256SUMS:

- `night3-article-section-en.md`
- `night3-article-section-pl.md`
- `night3-full-arms.md`
- `night3-pilot-answers.jsonl`
- `night3-pilot-results.md`
- `night3-pilot-tasks.jsonl`
- `night3-prose-recalc.json`
- `night3-prose-recalc.md`
- `night3-push-receipt.md`
- `night3-redteam-r2a.md`
- `night3-redteam-r2b.md`
- `night3-redteam-r3.md`
- `night3-redteam-r4.md`
- `night3-redteam1.md`
- `night3-redteam2.md`
- `night3-research-arm.jsonl`
- `night3-research-arm.md`
- `night3-thinking-chains.md`

MANIFEST.sha256 w korzeniu repozytorium obejmuje 58 plików pakietu,
a nie ten folder. Pliki pakietu i q0-experiment/ leżą obok siebie w
korzeniu repozytorium, więc skrypt weryfikacji pakietu z głównego
README musi działać na drzewie samego pakietu, a nie na całym
korzeniu repozytorium; SHA256SUMS tutaj obejmuje ten folder, a
../SHA256SUMS obejmuje całe q0-experiment/. Weryfikacja:
sha256sum -c SHA256SUMS wewnątrz tego folderu.
