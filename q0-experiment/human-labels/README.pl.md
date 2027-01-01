# Kalibracja na gotowych ludzkich etykietach

Protokół, źródła, licencje, wyniki EN i PL, skrypty, ślepa próbka
AVeriTeC, zapieczętowane gold, predykcje audytorów i receipt. Ślepe
odpowiedzi HaluEval nie są redystrybuowane, licencje seedów
niezweryfikowane, zobacz human-labels-licenses.md. MANIFEST.sha256
w korzeniu repozytorium pokrywa 58 plików pakietu, nie ten folder. Pliki pakietu i q0-experiment/ leżą obok siebie w korzeniu repozytorium, więc skrypt weryfikacji pakietu z głównego README musi działać na drzewie samego pakietu, nie na całym korzeniu repozytorium;
SHA256SUMS tutaj pokrywa ten folder. Materiał osób trzecich tutaj zostaje
poza zastrzeżeniem pakietu w LICENSE.md. human-labels-score.py działa
w układzie workspace artykułu i potrzebuje scorer-v2/,
ready-set-raw/averitec/dev.json, ready-set-gold.jsonl,
human-labels-raw/halueval-general_data.json i obu ślepych plików.
human-labels-make-sample.py potrzebuje ready-set-raw/averitec/dev.json,
ready-set-gold.jsonl i human-labels-raw/halueval-general_data.json.
human-labels-scorer-pred.jsonl nie jest tu publikowany, bo powtarza
teksty wszystkich 468 twierdzeń puli.
