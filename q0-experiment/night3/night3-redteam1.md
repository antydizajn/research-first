# Night3 redteam 1: sekcja nocna manuskryptu

Data: 2026-12-31. Rola: reviewer 1, atak, bez edycji pakietu.
Boot anchor podany w zadaniu: 5c8b814c80cc0d59bb649f810ba2357ba328fe68859a03c96fba9d3ceb18eb60.

Artefakty atakowane, hashe zweryfikowane na dysku przed atakiem:

- `github-package/paper/manuscript.md` sha256 97b814521207d6c0b7feeee77a5b7a80140750aaa92136267ef901f9e2cc2273, zgodny z zadaniem i z manifestem.
- `github-package/paper/manuscript-pl.md` sha256 3aa0ec248aaf6814fdb619d99fdc73fd5e29f69dd786524fe18d5dd53b973c76, zgodny z zadaniem i z manifestem.
- `github-package/MANIFEST.sha256` sha256 4198fa4aa3ce328c34feb7f09dc69c4caab6b68f7293492a2bd8bb5c7fb54667, zgodny z zadaniem. `sha256sum -c` nie wypisał żadnej linii innej niż OK.

Źródła porównawcze wskazane w zadaniu: `night3-prose-recalc.md`,
`night3-pilot-results.md`, `night3-research-arm.md`, plus ich pliki JSONL
tam, gdzie rozstrzygały o liczbie. Konwencja werdyktu: PASS znaczy, że
manuskrypt przetrwał atak. FAIL znaczy, że atak trafił i tekst wymaga
naprawy albo zawężenia.

## Werdykt ogólny: FAIL

Liczby 600, 150/150, baseline 0,5469 / 0,5781 / 0,4219 i 83 wywołania
narzędzi zgadzają się ze źródłami. Pada natomiast najmocniejsze twierdzenie
sekcji: research 16/16 w pełni. Źródło research arm wprost mówi, że
punktowania nie było, a dwie odpowiedzi nie niosą całej treści gold.
Do tego sekcja dokleja trzecie sprawdzenie po własnej konkluzji, bez
aktualizacji nagłówka, abstraktu i zdania o braku zmierzonej przewagi,
a źródła liczb nocnych nie ma w pakiecie, więc czytelnik pakietu nie
odtworzy żadnej z nich.

## Ataki

### A1. Tożsamość bajtów i manifest: PASS

Atak: hashe z zadania nie odpowiadają plikom na dysku albo manifestowi.
Wynik: wszystkie trzy hashe zgodne co do znaku, manifest zawiera oba
manuskrypty z tymi samymi hashami. Atak nie trafił.

### A2. 600 wymian i 150/150 w każdym ramieniu: PASS co do liczby

Cytat EN: "The first test held 600 exchanges in 2 waves." oraz
"Research scored 150 of 150, persona scored 150 of 150, generic
specificity scored 150 of 150 and prose scored 150 of 150."
Źródło: "semantycznie poprawne jest każde ramię w każdej fali, 600/600
łącznie" i tabela "prose | 150/150". Arytmetyka fal: 75 zadań x 4 ramiona
x 2 fale = 600, 150 na ramię. Zgadza się.

### A3. Korekta prose, 9 fałszywych negatywów keyword: PASS co do liczby, FAIL co do sędziego

Cytat EN: "In the first wave, 9 answers failed a keyword check, and on
reading they were correct abstentions" oraz "Counted by meaning instead
of by keyword, prose stands at 150 of 150 with the rest."
Źródło potwierdza 9: "Fałszywy negatyw keyword przy ABSTAIN: prawdziwa
odmowa słowami spoza listy scorera. Znalezione: 9, wszystkie prose, fala 1."
Ale źródło nazywa też ograniczenie, którego manuskrypt nie niesie:
"Sędzia semantyczny to jeden model, ta sama rodzina co autorzy odpowiedzi.
To nie są niezależni ludzcy labellerzy." Manuskrypt mówi o osobnych
sesjach subagentek i zerze ludzkich labellerów przy wykonywaniu ramion,
nie mówi natomiast, kto i z jakiej rodziny przeliczył znaczenie.
150/150 stoi więc w tekście jak fakt, a w źródle jest werdyktem jednego
modelu z tej samej rodziny. Twierdzenie silniejsze niż dowód przez
pominięcie. FAIL.

Dodatkowo źródło mówi, że wcześniejsze 136/150 zawierało 5 porażek fali 2,
których w obecnych plikach nie ma: "deficyt 5 nie istnieje w tych danych"
i "Pochodzenia liczby 70 z obecnych plików odtworzyć się nie da."
Manuskrypt pisze tylko, że "an earlier count put prose below the others".
Czytelnik nie dowie się, że połowa korekty to nie artefakt scorera, tylko
liczba bez pokrycia w danych. To jest dokładnie rodzaj luki, którą artykuł
deklaruje, że nazywa. FAIL jako pominięcie, choć sama liczba 150/150 stoi.

### A4. Drugi test 40/40 w każdym ramieniu i koszt 48/43: FAIL, brak źródła w zestawie

Cytat EN: "Research scored 40 of 40, persona scored 40 of 40, generic
specificity scored 40 of 40 and prose scored 40 of 40" oraz "The research
arm made 48 tool calls and 43 retrieval events across its 40 exchanges"
i znaki na odpowiedź 542,93 / 621,28 / 688,63 / 784,58.
W trzech wskazanych źródłach nocnych jest tylko jedno zdanie pilotażu:
"poprzedni test 40/40 w każdym ramieniu nie powtórzył się na zadaniach
świeżych". Liczb 48, 43, 1,20, 1,08 i czterech kosztów w znakach nie ma
w żadnym z trzech źródeł. Nie twierdzę, że są fałszywe. Twierdzę, że
z wskazanych źródeł są nieodtwarzalne, a w pakiecie github-package nie ma
żadnego pliku night, więc czytelnik pakietu nie odtworzy ich wcale.
Ta sama luka dotyczy ocen 7,2 i 4,7 oraz rejestrów BLOCKED 3 z 3 w tej
sekcji: w źródłach nocnych ich nie ma.
Osobno: ta sama sekcja wcześniej raportuje kalibrację "four arms each
scored 40 of 40", a abstrakt powtarza kalibracyjne 40/40 bez nocnych
liczb. Dwa różne testy 40/40 w jednej sekcji i jeden w abstrakcie to
zaproszenie do pomylenia mianowników. FAIL.

### A5. Pilotaż 16 zadań, baseline 0,5469 / 0,5781 / 0,4219: PASS co do średnich, FAIL co do prezentacji

Cytat EN: "0.5469 for persona, 0.5781 for prose and 0.4219 for generic
specificity. The best baseline therefore stood at 0.5781, below the 0.85
ceiling gate frozen in the protocol".
Źródło: "persona 0.5469 (5/16 strict), prose 0.5781 (6/16 strict), generic
0.4219 (2/16 strict)" i "Bramka 0,85: PASS (0.5781 <= 0,85)".
Średnie zgadzają się co do czwartego miejsca, bramka też.
Ale manuskrypt pomija to, co zmienia czytanie średniej: strict success to
5/16, 6/16 i 2/16, a rubryka daje podłogę zakresu 0,25 nawet przy błędnej
odpowiedzi: "scope daje podłogę 0,25 nawet przy błędnej odpowiedzi".
0,5781 czyta się jak ponad połowa poprawności, strict mówi 6 na 16.
Pominięte są też błędy fatalne: "persona 11/16, prose 10/16, generic
14/16". Artykuł, który wymaga mianownika i zestawu porównań przed
argumentem z liczby, tu podaje samą średnią. FAIL prezentacji, PASS liczby.
Słowo "frozen" przy bramce 0,85: źródło powołuje się na protokół
night2-hard sekcja 5, ale ani hash, ani data zamrożenia nie występują
w źródłach ani w manuskrypcie. Zamrożenie jest twierdzeniem bez receiptu
w tym zestawie. FAIL w tym zakresie.

### A6. Research 16/16 w pełni: FAIL, najmocniejsze trafienie

Cytat EN: "The research arm, run in a separate session with mandatory
retrieval and no access to the gold answers, scored 16 of 16 tasks in
full." oraz "when the answer is not in memory, mandatory retrieval found
it 16 times of 16".
Źródło research arm mówi wprost: "Gold nieczytany, bez punktowania."
Nikt nie policzył research arm rubryką 4 sprawdzeń, którą policzono
baseline. Porównanie zestawia więc średnią rubryki baseline z binarnym
16/16 research, bez wspólnej miary. Do tego dwie odpowiedzi nie niosą
całej treści gold z tabeli pilotażu: I3 gold to "Bulgaria, DARA,
Bangaranga (516 points)", odpowiedź research to "Bulgaria - DARA -
Bangaranga" bez punktów. G2 gold to "No. Jannik Sinner won, defeating
Alexander Zverev in the final", odpowiedź to "No - champion Jannik
Sinner" bez finalisty. Przy gold jako mierze "in full" jest fałszywe
przynajmniej dla tych dwóch, a przy luźniejszej mierze miara jest
nienazwana. Odpowiedzi research nie mają też pola Unknowns, które
w baseline niosło sprawdzenie scope, więc ta sama rubryka zastosowana
wprost mogłaby obniżyć wynik. 16/16 w pełni jest silniejsze niż dowód.
FAIL. Naprawa: nazwać brak punktowania, podać miarę albo policzyć rubrykę.

### A7. 83 wywołania narzędzi, 50 wyszukań, 33 źródła, 5,19 na odpowiedź: PASS arytmetyki, FAIL mianownika kosztu

Cytat EN: "Its bill was 83 tool calls, 50 searches and 33 opened sources,
which is 5.19 tool calls per correct answer against 0 for every baseline
arm."
Źródło: "Razem research: 83 tool calls (50 search + 33 open)." Suma
z JSONL potwierdza 50 zapytań i 33 źródła, 83/16 = 5,1875, zaokrąglenie
5,19 poprawne. Ale źródło dodaje: "Overhead poza zadaniami: 1 exec boot
kernela". Rachunek sesji to 84 wywołania, manuskrypt podaje 83 bez
nazwania wyłączenia. Ważniejsze: mianownik "per correct answer" dziedziczy
wadę A6, bo poprawność 16 nie była punktowana, a koszt baseline 0 pomija
retrieval gold wykonany przez sesję pilotażu po zamrożeniu baseline.
Porównanie kosztu jest więc asymetryczne w obie strony. FAIL mianownika,
PASS sumy 50+33.

### A8. "Te same 4 ramiona", 64 wymiany: FAIL symetrii projektu

Cytat EN: "It held 16 fresh tasks about 2026 facts outside the model's
memory, each run in the same 4 arms, for 64 exchanges."
Źródło pilotażu: "Research arm w tym pilotażu NIE był uruchamiany" oraz
"autor zadań, wykonawca trzech ramion baseline, retriever gold i scorer
to ta sama sesja". Research poszedł później, w osobnej sesji, z obowiązkowym
minimum 3 zapytań i 2 źródeł na zadanie, baseline bez narzędzi w jednej
sesji. Manuskrypt część tego ujawnia: osobna sesja, baseline w 1 sesji
przed gold, gold zastępcze z 1 sesji, labellerzy 0, pakiet retrieval plus
instrukcja, brak izolacji kolejności słów, 16 zadań nie uniesie twierdzenia
ogólnego. To ujawnienie jest dobre i zgodne ze źródłem. Ale fraza "same
4 arms" i suma 64 wymian sugerują jeden symetryczny przebieg, którego nie
było, a warunki GO źródła dla pełnych ramion, między innymi osobne sesje
autora, ramion i scorera oraz przebudowa warstwy missing, nie są nazwane.
Zdanie końcowe sekcji, "guessing without retrieval invented winners,
titles, scores and exchange rates", jest bezwarunkowe, a źródło ogranicza
wymyślanie do warstw identity i number, przy warstwie missing baseline
trafiał braki. FAIL zakresu uogólnienia.

### A9. Konkluzja przed trzecim sprawdzeniem, nagłówek i abstrakt: FAIL spójności

Nagłówek: "Two night tests at the ceiling". Potem konkluzja: "The next
test has to start below the ceiling" i "research-first in this article
remains what it was before the night: a discipline we can describe, not an
advantage we have measured." Dopiero po tej konkluzji wchodzi akapit
"A third check then changed the task pool instead of the arms" z wynikiem
0,5781 wobec 16/16. Tekst najpierw ogłasza brak zmierzonej przewagi
i zapowiada następny test, potem raportuje test, który właśnie to zrobił
częściowo, bez cofnięcia konkluzji. Abstrakt nie zawiera żadnej liczby
nocnej, ani 600, ani 0,5781, ani 83, więc najmocniejszy wynik artykułu
nie istnieje na powierzchni, a powierzchnia dalej mówi, że test
z produktem 16 briefów "has produced no result" bez rozróżnienia
pilotażu 16 zadań. Czytelnik abstraktu i czytelnik sekcji dostają dwa
różne artykuły. FAIL.

### A10. Parytet EN/PL: PASS liczb, FAIL jednego terminu

Sekwencja liczb w sekcji nocnej EN i PL jest identyczna po zamianie
przecinka dziesiętnego na kropkę, w tym 600, 150, 40, 0,5469, 0,5781,
0,4219, 0,85, 16, 83, 50, 33, 5,19. Parytet liczbowy PASS.
Terminologia: EN "correct abstentions", PL "poprawne abstynencje".
Abstynencja to powstrzymanie się od alkoholu albo seksu, nie odmowa
odpowiedzi przy braku danych. PL ma też niespójne "ludzkich osób
etykietujących było 0" i kilka akapitów dalej "labellerzy ludzcy liczyli
0", oraz angielskie gold, baseline, retrieval, scorer, proxy w środku
polskich zdań. Jedna wersja nie jest wiernym odpowiednikiem drugiej
w miejscu, które dotyczy sedna korekty prose. FAIL parytetu terminów.

### A11. Język wewnętrzny na powierzchni sekcji: FAIL częściowy

Sekcja nocna niesie bez lokalnego wyjaśnienia: "subagent sessions",
"scorer", "C9 stays undecided", "Q0", "BLOCKED for 3 of 3 registers",
"latest PASS", "gold answers", "surrogate labels", "ceiling gate frozen
in the protocol", "night tranches". PASS i FAIL artykuł wyjaśnia
w abstrakcie, Q0 definiuje w sekcji 1, C9 dopiero w rejestrze twierdzeń.
Czytelnik sekcji 3 dostaje kody wewnętrzne C9 i Q0 oraz werdykty BLOCKED
i PASS jako fakty o rejestrach, których w pakiecie nie może sprawdzić
bez aneksu. W wersji PL dochodzą "ramiona", "baseline", "gold",
"retrieval", "scorer", "proxy", "tranże". To jest język warsztatu na
powierzchni publikacyjnej, dokładnie ten, który zasady Pauliny każą
trzymać poza dokumentem w jej głosie. FAIL, z zastrzeżeniem, że część
terminów jest zdefiniowana gdzie indziej w artykule.

### A12. Odtwarzalność z pakietu: FAIL

W `github-package` nie ma żadnego pliku night, manifest nie zawiera
`night3-prose-recalc.md`, `night3-pilot-results.md` ani
`night3-research-arm.md`, a manuskrypt nie cytuje ich nazw. Każda liczba
sekcji nocnej jest więc w pakiecie twierdzeniem bez źródła. Artykuł,
którego teza brzmi dowody przed twierdzeniami, dokłada sekcję wyników
bez dowodów w pakiecie. FAIL niezależnie od tego, czy liczby są prawdziwe
w folderze roboczym.

## Co przetrwało

Hashe i manifest, 600 i 150/150 jako liczby, 9 fałszywych negatywów,
średnie baseline i bramka 0,85 jako liczby, suma 50+33=83 i zaokrąglenie
5,19, parytet liczbowy EN/PL oraz ujawnienie ograniczeń pilotażu:
gold zastępcze, labellerzy 0, baseline w jednej sesji, pakiet retrieval
plus instrukcja, brak izolacji kolejności słów. Sekcja jest uczciwa
w ograniczeniach, które nazywa. Pada na tym, czego nie nazywa: braku
punktowania research, sędzim semantycznym z tej samej rodziny, strict
success pod średnimi, konkluzji sprzed trzeciego sprawdzenia i braku
źródeł w pakiecie.

## Minimalna naprawa przed PASS

1. Policzyć research arm tą samą rubryką 4 sprawdzeń albo zastąpić
   16/16 w pełni zdaniem o braku punktowania i nazwanej mierze zgodności
   z gold, z I3 i G2 jako niepełnymi.
2. Dodać strict 5/16, 6/16, 2/16, podłogę scope 0,25 i błędy fatalne
   obok średnich baseline.
3. Nazwać sędziego semantycznego przeliczenia 600 i liczbę 70/75 bez
   pokrycia w danych.
4. Przenieść konkluzję sekcji za trzecie sprawdzenie, zmienić nagłówek
   na trzy sprawdzenia i dopisać liczby nocne do abstraktu albo nazwać
   tam ich pominięcie.
5. Poprawić PL abstynencje na odmowy odpowiedzi i ujednolicić labellerów.
6. Dołączyć źródła nocne do pakietu i manifestu albo zacytować je
   z hashami w manuskrypcie.
7. Nazwać wyłączenie 1 wywołania overhead z rachunku 83 i koszt retrieval
   gold po stronie pilotażu.

Bez tych napraw werdykt na hashach 97b81452 i 3aa0ec24 to FAIL.
Pakietu nie edytowano.
