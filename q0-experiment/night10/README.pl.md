# Źródła night10

Audyt spisowy night10 pozostałych sukcesów.

Ten folder trzyma kopie 6 plików źródłowych night10 z workspace
artykułu, skopiowane tutaj 2026-12-31, żeby wskazanie manuskryptu
na `q0-experiment/night10/` nazywało pliki, które faktycznie tu
leżą. Z 6 plików 5 jest bajt w bajt identycznych, a 1 niesie jedną redakcję,
ścieżkę katalogu domowego zastąpioną przez `<home>` 2026-12-31,
więc ścisły skan ścieżek domowych tego folderu jest czysty.
Oryginały zostają tam, gdzie były, i zostają bez redakcji; nic nie
usunięto. ../check_copy_drift.py porównuje każdą kopię z jej
oryginałem i kończy się błędem przy każdej innej różnicy. Ten folder nie dodaje etykiet
ludzkich i nie podnosi żadnego twierdzenia manuskryptu: granice
zapisane w plikach protokołu, wyników i redteamu poniżej zostają
granicami rozstrzygającymi.

Zawartość, 6 plików źródłowych oraz ten README, README.md
i SHA256SUMS:

- `night10-audit-sample.jsonl`
- `night10-heartbeat-0928.md`
- `night10-protocol.md`
- `night10-push-receipt.md`
- `night10-redteam.md`
- `night10-semantic-audit.md`

MANIFEST.sha256 w korzeniu repozytorium obejmuje 58 plików pakietu,
a nie ten folder. Pliki pakietu i q0-experiment/ leżą obok siebie w
korzeniu repozytorium, więc skrypt weryfikacji pakietu z głównego
README musi działać na drzewie samego pakietu, a nie na całym
korzeniu repozytorium; SHA256SUMS tutaj obejmuje ten folder, a
../SHA256SUMS obejmuje całe q0-experiment/. Weryfikacja:
sha256sum -c SHA256SUMS wewnątrz tego folderu.
