# Gotowe zestawy: AVeriTeC i FreshQA, cztery ramiona, równy retrieval

Zapis runu dla sekcji 11 manuskryptu. Protokół zamrożony przed
wynikami 2026-12-31: ready-set-protocol.md. Próbka 64 zadania,
32 AVeriTeC dev i 32 FreshQA DEV snapshot 2026-04-21, seed
20261231. Cztery osobne sesje ramion, 256 wymian, każde ramię
szukało minimum raz i maksimum dwa razy na zadanie. Źródła,
licencje i cytowanie: ready-set-sources.md. AVeriTeC ma licencję
CC BY-NC 4.0, Schlichtkrull, Guo i Vlachos 2023. Repozytorium
FreshQA ma Apache-2.0 z granicą arkusza nazwaną w pliku źródeł,
Vu i in. 2023. Materiał osób trzecich tutaj zostaje poza
zastrzeżeniem pakietu w LICENSE.md.

Scorer strict: research 42/64, persona 43/64, prose 41/64, generic
43/64. Research nie prowadził w żadnym zestawie, 28/32 wobec 30/32
na AVeriTeC i 14/32 wobec 16/32 na FreshQA, i nie przekroczył
najlepszego komparatora o 10 punktów procentowych ustalonych przed
runem. Przy równym retrieval na gotowych publicznych zestawach
kolejność nie dodała mierzalnej przewagi w tej próbce. To nie
dowodzi, że kolejność nigdy nie ma znaczenia: próbka to 64 zadania,
gold jest publiczne, więc kontaminacja jest możliwa, jedna rodzina
modelu wykonała i audytowała wszystko, gold FreshQA jest
z 2026-04-21, wywołania narzędzi są samo-raportowane, a czas to
czas sesji ramienia. Etykiet ludzkich nadal jest 0. Pełne wyniki:
ready-set-results.md i ready-set-results-pl.md, surowy wynik
scorera w ready-set-results-raw.txt.

Zawartość: protokół i brief persony, źródła, zadania i gold
(po 64 wiersze), cztery pliki odpowiedzi (po 64 wiersze), draft
prozy (64 wiersze), audyt semantyczny (256 wierszy) z podsumowaniem
EN, wyniki EN i PL, scorer, zapis myślenia i receipt wdrożenia
ankiety. Surowe pobrania zestawów danych nie leżą w tym folderze.
Aplikacja ankiety leży w ../human-eval-v2/ od 2026-12-31, nie w tym
folderze. Receipt ankiety nazywa identyfikatory
wdrożenia i nazwy zmiennych środowiskowych; nie niesie wartości
sekretów, klucza eksportu ani tajnych map.

MANIFEST.sha256 w korzeniu repozytorium pokrywa 58 plików pakietu,
nie ten folder. Pliki pakietu i q0-experiment/ leżą obok siebie
w korzeniu repozytorium, więc skrypt weryfikacji pakietu z głównego
README musi działać na drzewie samego pakietu, nie na całym
korzeniu repozytorium; SHA256SUMS tutaj pokrywa ten folder,
a ../SHA256SUMS pokrywa całe q0-experiment/. Weryfikacja:
sha256sum -c SHA256SUMS wewnątrz tego folderu.

ready-set-score.py działa z samego tego folderu: czyta
ready-set-gold.jsonl i cztery pliki ready-set-ans-*.jsonl obok
siebie i drukuje liczby strict zapisane w
ready-set-results-raw.txt. Potrzebuje tylko python3 i biblioteki
standardowej.
