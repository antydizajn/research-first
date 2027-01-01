# Protokół kandydujący Q0 v13 dla projektu z sekcji 13

PL: `PROTOCOL-v13-PL.md`. EN: `PROTOCOL-v13-EN.md`, z plikiem
`README.md` obok tego pliku. Kandydat, niezamrożony; żadne dane
potwierdzające pod nim nie istnieją; każda otwarta granica liczbowa
jest oznaczona jako propozycja niezamrożona w obu plikach protokołu,
a sekcja 15 manuskryptu raportuje go w tych terminach. To nie jest
projekt naprawy mocy z sekcji 9, który też nosił nazwę v13; wymóg
symulacji BCa należy do tamtego kandydata, a ten protokół używa
dokładnego wyliczenia i Monte Carlo i nie zawiera symulacji BCa. Proponowana wielkość to
312 kompletnych par, sama będąca propozycją niezamrożoną.

Kod mocy: `power-simulation-v13.py` (dokładne wyliczenie plus Monte
Carlo, ziarno 20261231). Wyjście: `power-results-v13.json`. Liczba
przewodnia z tego wykonania: 312 kompletnych par daje dokładną moc
wykrycia 0,8059 do 0,9844 przy sparowanej różnicy 10 punktów
procentowych dla udziałów dyskordancji 0,40 do 0,20, a reguła łączna
PASS z sekcji 13 ma prawdopodobieństwo 0,4825 do 0,4894 przy
dokładnie 10 punktach i 0,9206 do 0,9815 przy 15 punktach. Moc ma
wykrywanie. Reguła łączna nie osiągnie mocy 0,80 przy dokładnie
10 punktach przy żadnym n, bo estymata punktowa osiąga 10 w około
połowie przebiegów, więc cytowanie którejkolwiek liczby osobno źle
opisuje projekt. Harmonogram: zapisany makespan OR-Tools CP-SAT
99 godzin w `../ortools/`, cytowany z niezgodnościami modelu, 4
sesjami ramion i 2 sesjami audytorów tam, gdzie ten protokół ma 2
ramiona, oraz 17 zadaniami liczącymi sesje, a nie wiersze tabeli,
nie rozwiązywany tu ponownie. Te 99 godzin to upływający makespan przy
założeniach planistycznych, nie godziny ludzkie i nie zmierzony czas
trwania.

Symulacja przydziału, raportowana w sekcji 17 manuskryptu:
v13-assignment-simulation.py, v13-assignment-results.md,
v13-assignment-results-pl.md, v13-assignment-raw.json oraz
v13-assignment-simulated.csv leżą w tym folderze. Symuluje przydział
oceniających, nie jest rzeczywistym przydziałem ani danymi
konfirmacyjnymi: 312 zadań, 624 rekordy, 16 slotów oceniających, 2
oceniające na rekord, 78 rekordów na osobę, 1248 ocen, limit par 8,
żadna oceniająca nie widzi obu ramion jednego zadania, długości
bootstrapowane z 64 zaobserwowanych długości. Status solvera
OPTIMAL, rozstęp obciążenia 1 znak, największe odchylenie 0,625
znaku tam, gdzie najlepsza dopuszczalna losowana zachłanna sama daje
rozstęp 80 znaków, a zachłanna z lokalnym przeszukiwaniem osiągnęła
rozstęp 3 znaki w obu scenariuszach wrażliwości; podpowiedź pochodzi
z zachłannej konstrukcji i lokalnego przeszukiwania zamianami, więc
OPTIMAL dotyczy tego modelu na długościach symulowanych, nie
jakości ocen. Liczby ramion na osobę biegną od 31 do 45 na 78 wobec
zrównoważonych 39, raportowane, nie wymuszane, więc surowość
oceniającej jest częściowo zmieszana z ramieniem dla estimandu
sparowanej różnicy, dopóki zamrożony projekt nie ograniczy
niezbalansowania albo z góry nie określi korekty efektu oceniającej
albo analizy wrażliwości; 16 slotów nie dowodzi 16
osób; przydział adjudykacji nie jest symulowany; etykiet ludzkich
nadal jest 0; zamrożony przebieg musi przeliczyć przydział na
prawdziwych ogolaconych rekordach.

Symulacja kosztu i harmonogramu, raportowana w sekcji 18
manuskryptu: v13-cost-schedule.py, v13-cost-schedule-results.md,
v13-cost-schedule-results-pl.md, v13-cost-schedule-raw.json,
v13-sensitivity.py, v13-sensitivity-results.md,
v13-sensitivity-results-pl.md oraz v13-sensitivity-raw.json
leżą w tym folderze. Symuluje okno oceniających na syntetycznych
oknach dostępności przy dedykowanej koordynatorce onboardingu,
która koliduje z tabelą harmonogramu protokołu, chyba że onboarding
dostanie osobną albo przeharmonogramowaną koordynatorkę. Status
solvera OPTIMAL, makespan 46,20 godziny wobec zachłannego 46,23
godziny, onboarding 120 minut INFEASIBLE przy 1 koordynatorce,
płatny czas oceniających 99,2 godziny niezależnie od ułożenia
sesji. Siatka interakcji 18 komórek na onboardingu 30, 60 i 120
minut, 1 albo 2 koordynatorkach oraz 2, 4 i 6 minutach na ocenę
daje 15 OPTIMAL i 3 INFEASIBLE, przy jedynym niewykonalnym rogu
120 minut z 1 koordynatorką, a druga koordynatorka zmienia
makespan o 0,00 godziny tam, gdzie 1 koordynatorka jest już
wykonalna. Opcje 10, 50 i 200 zł ograniczają koszt przyrostowy na
dodatkową poprawną odpowiedź, nie łączne płace etykietowania;
scenariusze stawek są arytmetyką, nie twierdzeniami o rynku;
wydajność rekrutacji, wypadnięcia i ponowne szkolenie po bramce
kappa nie są modelowane jako rozwiązane; etykiet ludzkich nadal
jest 0 i żadna opcja budżetu nie jest zamrożona.

MANIFEST.sha256 w korzeniu repozytorium obejmuje 58 plików pakietu, a
nie ten folder. Pliki pakietu i q0-experiment/ leżą obok siebie w
korzeniu repozytorium, więc skrypt weryfikacji pakietu z głównego
README musi działać na drzewie samego pakietu, a nie na całym
korzeniu repozytorium; SHA256SUMS tutaj obejmuje ten folder.
