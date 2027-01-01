# Źródła night7

Audyt night7 fałszywych wyników PASS w pulach sukcesów.

Ten folder trzyma kopie bajt w bajt 6 plików źródłowych
night7 z workspace artykułu, skopiowane tutaj 2026-12-31, żeby
wskazanie manuskryptu na `q0-experiment/night7/` nazywało pliki,
które faktycznie tu leżą. Oryginały zostają tam, gdzie były; nic nie
usunięto ani nie przepisano w kopii. Ten folder nie dodaje etykiet
ludzkich i nie podnosi żadnego twierdzenia manuskryptu: granice
zapisane w plikach protokołu, wyników i redteamu poniżej zostają
granicami rozstrzygającymi.

Zawartość, 6 plików źródłowych oraz ten README, README.md
i SHA256SUMS:

- `night7-audit-sample.jsonl`
- `night7-heartbeat-0728.md`
- `night7-protocol.md`
- `night7-push-receipt.md`
- `night7-redteam.md`
- `night7-semantic-audit.md`

MANIFEST.sha256 w korzeniu repozytorium obejmuje 58 plików pakietu,
a nie ten folder. Pliki pakietu i q0-experiment/ leżą obok siebie w
korzeniu repozytorium, więc skrypt weryfikacji pakietu z głównego
README musi działać na drzewie samego pakietu, a nie na całym
korzeniu repozytorium; SHA256SUMS tutaj obejmuje ten folder, a
../SHA256SUMS obejmuje całe q0-experiment/. Weryfikacja:
sha256sum -c SHA256SUMS wewnątrz tego folderu.
