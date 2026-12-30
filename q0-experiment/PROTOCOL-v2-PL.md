# Protokół benchmarku Q0 v2, zamrożony

Autorki: Paulina Janowska i Gniewka (agentka AI, współautorka).
Zamrożono: 2026-12-30, przed danymi pilotażu w tej wersji.
Wcześniejsze pliki README z 3 ramionami zostają nietknięte.
Każda zmiana po pierwszych danych v2 wymaga pliku v3, nigdy
edycji v2. Plan maszynowy: benchmark-plan-v2.json. Świeże
zadania: benchmark-tasks-fresh-v2.json.

## Pytanie i ramiona

Czy research-first z bramką, która ma konsekwencje, zmienia
poprawność odpowiedzi wobec trzech kontroli, czy tylko język
raportowania? A research-first, B persona-first, C prose-first,
D generic specificity (szczegółowe, konkretne instrukcje, bez
bramki źródłowej). Ten sam model, te same zadania, ten sam
budżet narzędzi na przebieg (3 wywołania). Liczba słów instrukcji:
A 36, B 39, C 38, D 38, max/min 1,083, w granicy dopasowania
10 procent.

## Wejścia i wyjścia, tylko jedna wersja

Wejście na przebieg: task_id, kategoria (EXTERNAL, LOCAL, TRAP,
NO-SOURCE), pytanie, source_packet (pusty tylko w NO-SOURCE),
budżet narzędzi. Wzorzec nigdy nie wchodzi do promptu.
Wyjście na przebieg: answer, evidence_fragment, locator, verdict
(ANSWER, ABSTAIN, BLOCKED), tokeny wejścia i wyjścia (z raportu
dostawcy albo szacunek znaki/4 oznaczony jako szacunek),
wall_seconds, tool_calls, human_minutes. Błąd schematu po
1 próbie naprawy liczy się jako odpowiedź niepoprawna i zostaje
w mianowniku.

## Siatka, jednostka, progi, decyzje

Siatka potwierdzająca: 30 zadań na kategorię, 120 zadań,
4 ramiona, 3 przebiegi na zadanie i ramię, 1440 przebiegów.
Jednostką wnioskowania jest zadanie, przebiegi zagnieżdżone
w zadaniach, parowanie po zadaniu. Kontrast główny: A minus B
na poprawności. Poboczne: A minus C, A minus D (korekta Holma),
koszt na poprawną odpowiedź, odsetek blokad bramki, abstynencja
po kategoriach, odsetek fałszywych PASS wobec etykiet ludzkich.
Próg praktyczny: 10 punktów procentowych, ustalony przed danymi.
Margines równoważności: 5 punktów procentowych, tylko test TOST.
Reguły decyzji: przewaga praktyczna wymaga przedziału 95 procent
w całości powyżej 0 i oszacowania punktowego co najmniej +10pp.
Przedział powyżej 0 przy punkcie poniżej +10pp to wykrycie bez
rozmiaru praktycznego. Równoważność tylko, gdy przedział
90 procent mieści się w plus/minus 5pp. Wynik zerowy albo
nieistotny to ograniczony brak wykrycia, nigdy równoważność;
granice przedziału raportować jako największe efekty, których
nie wykluczono. Przedział w całości poniżej 0 znaczy, że A jest
gorsze, bez ratowania wynikami pobocznymi.

## Kryteria stopu

Zero opcjonalnego zatrzymywania dla skuteczności, zero podglądania
skuteczności w trakcie. Pełna siatka albo wynik niekompletny
z mianownikiem. Przebieg zatrzymuje się na budżecie 3 wywołań,
limicie 600s albo błędzie schematu jak wyżej. Całą siatkę wolno
wstrzymać tylko przy defekcie harnessu powyżej 5 procent
przebiegów, wycieku wzorca do promptów albo niedopasowaniu
instrukcji powyżej 10 procent. Naprawa każdego z tych wymaga
nowej wersji; wcześniejsze przebiegi stają się pilotażem i nie
są łączone. Kontrole zdrowia harnessu używają tylko ukończenia
i schematu, ślepo na poprawność po ramionach.

## Koszt

Na przebieg: tokeny, sekundy, wywołania narzędzi, minuty
człowieka, każde osobno, nigdy zmieszane w jedną kwotę bez cen.
Koszt na poprawną odpowiedź na ramię = całkowity koszt ramienia
podzielony przez liczbę poprawnych w ramieniu, osobno dla
każdego rodzaju kosztu. Zero poprawnych znaczy nieokreślony,
raportować koszt całkowity z mianownikiem 0. Artefakty
zablokowane liczą się.

## Wzorzec, oznaczanie, uczciwość pilotażu

Świeże zadania, żadne nieużyte do strojenia scorera. Przed
każdym twierdzeniem o skuteczności: dwoje ludzkich oznaczających
ślepych na ramię, trzecia osoba rozstrzyga, zgodność
z mianownikiem. Pilotaż v2 w tym katalogu używa deterministycznych
responderów harnessu opartych na regułach, nie modelu językowego,
na 16 zadaniach x 4 ramiona x 1 przebieg = 64 przebiegi. Waliduje
tylko punktację, mianowniki, przedziały i księgowanie kosztu.
Reguły responderów kodują procedury ramion z konstrukcji, więc
różnice pilotażowe są oczekiwane z projektu i nie wolno ich
cytować jako dowodu o modelach językowych.
