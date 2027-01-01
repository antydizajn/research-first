# Logistyka projektu w OR-Tools i potwierdzenie hooka

Optymalizacja CP-SAT logistyki projektu dla sekcji 13 manuskryptu
oraz potwierdzenie tylko do odczytu hooka Hermesa
research_first_interceptor.py. Wyniki EN i PL, surowy JSON, skrypt
optymalizacji i potwierdzenie hooka EN i PL. Samo źródło hooka nie
jest tu redystrybuowane; potwierdzenie zapisuje jego rozmiar, liczbę
linii, hash, daty, zachowanie i pomiar 2 na 12 z docstringa wraz z
jego brakami.

Przydział oceniających do ślepej ankiety human-eval v2, zmierzony
w sekcji 14, też leży tutaj: ortools-assignment.py, wyniki EN i PL,
ortools-assignment-raw.json oraz ślepy plik publiczny
ortools-assignment-blind.csv ze 192 wierszami, bez nazw ramion,
identyfikatorów zadań i nazw zbiorów. Prywatnej mapy łączącej kody
z wewnętrznymi slotami oceniających oraz ziarna kodów nie ma w tym
folderze i nie jest publikowana. Balans ramion na osobę nie jest
wymuszony ani zweryfikowany, przydział nie został rozesłany,
a niezależnych ocen ludzkich nadal jest 0.

MANIFEST.sha256 w korzeniu repozytorium obejmuje 58 plików pakietu, a
nie ten folder. Pliki pakietu i q0-experiment/ leżą obok siebie w
korzeniu repozytorium, więc skrypt weryfikacji pakietu z głównego
README musi działać na drzewie samego pakietu, a nie na całym
korzeniu repozytorium; SHA256SUMS tutaj obejmuje ten folder.

ortools-optimize.py wymaga zainstalowanego OR-Tools i działa w
układzie workspace artykułu. Czyta ready-set-tasks.jsonl,
../human-eval-v2/items.json, human-labels-scorer-pred.jsonl oraz
ready-set-ans-research.jsonl, ready-set-ans-persona.jsonl,
ready-set-ans-prose.jsonl i ready-set-ans-generic.jsonl obok siebie i
zapisuje ortools-results-raw.json, ortools-results.md i
ortools-results-pl.md obok siebie. Tych plików wejściowych nie ma w
tym folderze, items.json leży w ../human-eval-v2/ od 2026-12-31,
więc skrypt nie uruchomi się ponownie z samego tego folderu bez
skopiowania wejść do środka. Opublikowane wyniki pochodzą z zapisanego wykonania w
ortools-results-pl.md; pełny rerun trwa około 3 do 7 minut.
