# Źródła night5

Audyt semantyczny night5 komórek, których wcześniejszy audyt nie objął.

Ten folder trzyma kopie bajt w bajt 4 plików źródłowych
night5 z workspace artykułu, skopiowane tutaj 2026-12-31, żeby
wskazanie manuskryptu na `q0-experiment/night5/` nazywało pliki,
które faktycznie tu leżą. Oryginały zostają tam, gdzie były; nic nie
usunięto ani nie przepisano w kopii. Ten folder nie dodaje etykiet
ludzkich i nie podnosi żadnego twierdzenia manuskryptu: granice
zapisane w plikach protokołu, wyników i redteamu poniżej zostają
granicami rozstrzygającymi.

Zawartość, 4 plików źródłowych oraz ten README, README.md
i SHA256SUMS:

- `night5-audit-sample.jsonl`
- `night5-heartbeat-0528.md`
- `night5-protocol.md`
- `night5-semantic-audit.md`

MANIFEST.sha256 w korzeniu repozytorium obejmuje 58 plików pakietu,
a nie ten folder. Pliki pakietu i q0-experiment/ leżą obok siebie w
korzeniu repozytorium, więc skrypt weryfikacji pakietu z głównego
README musi działać na drzewie samego pakietu, a nie na całym
korzeniu repozytorium; SHA256SUMS tutaj obejmuje ten folder, a
../SHA256SUMS obejmuje całe q0-experiment/. Weryfikacja:
sha256sum -c SHA256SUMS wewnątrz tego folderu.
