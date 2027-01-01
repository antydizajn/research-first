# fix48, tranża H: OR-Tools, harmonogram misji i przydział oceniających

Data: 2027-01-01, solver uruchomiony 03:36 CET. OR-Tools 9.15.6755
z `ortools-venv/`, CP-SAT, 8 wątków, ziarno 20270101. Skrypt
`fix48-ortools.py`, sha256
`8bd75257519016640cb082cd569b259ec418e43786c0b94f021a094cbd3c0898`.
Wyniki surowe `fix48-ortools-results.json`, sha256
`d4e1bab88f9d301e261ae84cd09b824aa9d51bac9fcd78fc4441ea6160c5eb9d`.
Komenda: `./ortools-venv/bin/python fix48-ortools.py`, exit 0. Środowiska `ortools-venv/` nie ma w tym repozytorium; ponowny przebieg wymaga instalacji OR-Tools 9.15.6755 przez czytelniczkę.
Niezależna walidacja ograniczeń obu modeli osobnym sprawdzeniem:
PASS.

## Założenia, nazwane wprost

Czasy zadań są założeniami planistycznymi w minutach, nie pomiarami.
Kotwica startu 03:35 CET, termin 11:00 CET, horyzont 445 minut,
4 pasy równoległych tranż, zadania integracyjne tylko jedną ręką
bez nakładania. Parametry przydziału są szablonem planistycznym,
bo liczby projektu potwierdzającego należą do tranży protokołu:
40 zadań razy 2 ramiona to 80 zamaskowanych pozycji, 4 kategorie,
10 slotów oceniających, 2 oceniających na pozycję, 16 pozycji na
osobę, bilans ramion 8/8, bilans kategorii po 4, zakaz obu ramion
tego samego zadania u jednej osoby. Koszty przydziału są
deterministyczne i syntetyczne, ziarno 20270101, nie dotyczą
prawdziwych ludzi. OPTIMAL dowodzi optymalności względem tych
modeli i założeń, niczego więcej.

## Harmonogram do 11:00, OPTIMAL

Status **OPTIMAL**: makespan 440 minut równy najlepszemu
ograniczeniu 440, więc żaden harmonogram spełniający ograniczenia
nie kończy wcześniej. Koniec 10:55 CET, zapas do 11:00 tylko
5 minut. To jest główny wynik: przy tych założeniach plan mieści
się w terminie bez rezerwy na drugą iterację redteamu ponad
budżetowane 45 minut napraw.

| Start | Koniec | Min | Zadanie |
|---|---|---:|---|
| 03:35 | 04:20 | 45 | myślenie MCP i OR-Tools |
| 03:35 | 04:35 | 60 | koszt zmierzony i sygnały popytu |
| 03:35 | 04:50 | 75 | gotowe zestawy etykiet, kalibracja |
| 03:35 | 04:50 | 75 | interceptor, dane niezależne |
| 04:20 | 05:50 | 90 | protokół potwierdzający, zamrożenie |
| 04:35 | 05:35 | 60 | scorer zawężony, testy |
| 04:50 | 05:50 | 60 | bramka i rejestry, cited evidence |
| 05:50 | 06:20 | 30 | kotwica poza repo, receipt live |
| 05:50 | 06:35 | 45 | README EN/PL, ręka integracji |
| 06:35 | 08:05 | 90 | sekcja naprawcza EN/PL, parytet |
| 08:05 | 08:35 | 30 | mimicry-lab na końcu tekstu |
| 08:35 | 09:35 | 60 | redteam niezależne soczewki |
| 09:35 | 10:20 | 45 | naprawy po redteamie, nowy hash |
| 10:20 | 10:40 | 20 | bramka hasha i push po PASS |
| 10:40 | 10:55 | 15 | bridge PR, ponowna ocena GPT |

Ścieżka krytyczna idzie przez protokół, integrację, mimicry-lab,
redteam i naprawy. Opóźnienie protokołu albo integracji przesuwa
koniec minuta za minutę. Rekomendacja dla rodzica: albo skrócić
integrację, albo wyjąć ponowną ocenę GPT poza termin 11:00, bo jej
trigger i tak zależy od konfiguracji po stronie Pauliny, albo
nazwać raport częściowy z góry jako dopuszczalny wynik.

## Harmonogram, porównanie zachłanne

Zachłanne szeregowanie seryjne w kolejności listy, najwcześniejszy
dopuszczalny start przy tych samych ograniczeniach: makespan
440 minut, koniec 10:55 CET, delta wobec optimum 0 minut. Uczciwie:
przy tej kolejności zadań zachłanny układ jest równie dobry, bo
kolejność listy już stawia zadania krytyczne wcześnie. Wartość
solvera tutaj to dowód, że 440 jest podłogą i zapas 5 minut nie
rośnie od lepszego układania, tylko od skrócenia zadań albo
poluzowania ograniczeń.

## Przydział oceniających, OPTIMAL

Status **OPTIMAL**: koszt 3216 równy najlepszemu ograniczeniu 3216,
czas solvera 1,067 s. Przydział 80 pozycji do 10 slotów w pliku
wyników, po 2 sloty na pozycję, każdy slot 16 pozycji, bilans
ramion i kategorii dokładny, żadna osoba nie widzi obu ramion tego
samego zadania, co potwierdziła niezależna walidacja.

Porównanie zachłanne: pozycje w kolejności, najtańsi dopuszczalni
oceniający najpierw. Zachłanny przydział **nie ukończył się**:
zatrzymał się na 67 z 80 pozycji, koszt częściowy 2871, bo wczesne
wybory wyczerpały bilanse ramion i kategorii dla późnych pozycji.
To jest ograniczenie, którego metoda zachłanna nie widzi; CP-SAT
widzi wszystkie ograniczenia naraz i dowodzi optimum szablonu.

## Granice

Szablon przydziału nie jest przydziałem ludzi: sloty to miejsca w
modelu, koszty syntetyczne, a liczby 40 zadań, 10 slotów i 2
oceniających na pozycję musi potwierdzić albo podmienić zamrożony
protokół. Harmonogram nie dowodzi, że tranże zmieszczą się w
założonych czasach. Dowodzi, że przy tych czasach i ograniczeniach
koniec przed 10:55 CET jest niemożliwy, a zapas do 11:00 wynosi
5 minut.
