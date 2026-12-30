# Protokół benchmarku Q0 v3, zamrożony przed danymi potwierdzającymi

Autorki: Paulina Janowska i Gniewka (agentka AI, współautorka).
Zamrożono 2026-12-30. Ten plik zastępuje PROTOCOL-v2-PL.md przy
każdym przyszłym przebiegu potwierdzającym. Pliki v2 zostają
nietknięte, jako historia, nie jako plan awaryjny. Zmiana po
pierwszym przebiegu potwierdzającym w v3 wymaga pliku v4, nigdy
edycji v3. Plan maszynowy: benchmark-plan-v3.json. Zestawu zadań
potwierdzających pod v3 jeszcze nie ma. Siatki nie wolno odpalić,
dopóki pliki zadań, wzorca i audytu nakładek, nazwane niżej, nie
istnieją, nie mają hashy i lista tych hashy nie leży skopiowana
poza tym folderem przed pierwszym przebiegiem. Data zamrożenia
wpisana w zamrożonym pliku to deklaracja, nie dowód czasu.

## Co v3 wycofuje z v2

1. Zdanie "świeże zadania, żadne nieużyte do strojenia scorera"
   jest wycofane. W pilotażowym zestawie v2 17 z 24 wierszy
   gold-seed dzieli materiał fragmentów z pakietami źródłowymi
   zadań, a odpowiedź wzorcowa stoi dosłownie w pakiecie w 12
   z 16 zadań. Pozostałe 4 to NO-SOURCE, bez pakietu. Te zadania
   były świeże jako plik, nie jako treść.
2. Reguła przewagi praktycznej z v2 jest wycofana. Przedział
   powyżej 0 i punkt na +10pp dowodzą znaku i punktu, nie
   rozmiaru. Reguła v3 stoi w tabeli decyzji niżej.
3. Ramię D jako generic specificity jest wycofane jako kontrast
   bramki. Różniło się od A wszystkimi elementami pakietu naraz.
   W v3 D to pakiet A z bramką doradczą, więc A minus D izoluje
   konsekwencję bramki i nic więcej. A minus B i A minus C to
   kontrasty pakietów i tak mają być nazywane, nigdy jako efekt
   samej bramki.
4. McNemar i przedziały bootstrap liczone na deterministycznym
   harnessie regułowym są wycofane jako inferencja. P-wartość
   z responderów, których reguły kodują ramiona, to arytmetyka
   na regule, nie dowód. Wyjście harnessu wolno raportować jako
   liczby sprawdzające kod punktacji, bez p-wartości, bez
   przedziału i bez języka efektu.
5. Koszt wpisywany ręcznie jest wycofany. Wywołania narzędzi
   wpisane per ramię, tokeny znaki/4 i sekundy z timingu funkcji
   to założenia przebrane za pomiar. Patrz sekcja kosztu.

## Pytanie i ramiona

Czy pakiet research-first zmienia poprawność odpowiedzi wobec
kontroli persona-first i prose-first, a osobno: czy bramka
z konsekwencjami zmienia poprawność wobec tego samego pakietu
z bramką doradczą? Cztery ramiona, ten sam model, te same zadania,
ten sam budżet narzędzi, 3 wywołania na przebieg, ten sam schemat
wyjścia:

- A research-first, bramka z konsekwencjami. Instrukcja, 40 słów:
  "Freeze question and criteria before answering. Read source
  whole. Build ledger with locator and hash. Measure outcome.
  Adversarial gate can block release: on FAIL output BLOCKED, no
  answer. Abstain if no source supports answer. Output answer,
  evidence fragment, locator, verdict."
- B persona-first, 39 słów, tekst instrukcji
  w benchmark-plan-v3.json.
- C prose-first, 38 słów, tekst instrukcji
  w benchmark-plan-v3.json.
- D research-first, bramka doradcza, 40 słów. Identyczne z A poza
  jedną klauzulą: "Advisory review cannot block release: on FAIL
  still output best answer" zamiast "Adversarial gate can block
  release: on FAIL output BLOCKED, no answer".

Liczba słów: A 40, B 39, C 38, D 40, max/min 1,053, w granicy
dopasowania 10 procent. Sha256 każdego tekstu instrukcji stoi
w planie. Przebieg, którego hash promptu nie zgadza się
z zamrożonym hashem instrukcji jego ramienia, jest odstępstwem
od protokołu, patrz proweniencja.

Kontrast główny: A minus B, kontrast pakietów. Kontrasty poboczne:
A minus D, czyli konsekwencja bramki i jedyny kontrast izolujący
bramkę, oraz A minus C, kontrast pakietów, z korektą Holma. Nikt
nie raportuje A minus B ani A minus C jako dowodu o samej bramce.

## Wejścia, wyjścia, proweniencja

Wejście na przebieg: task_id, kategoria (EXTERNAL, LOCAL, TRAP,
NO-SOURCE), pytanie, source_packet (pusty tylko w NO-SOURCE),
budżet narzędzi. Wzorzec i odpowiedź pułapkowa nigdy nie wchodzą
do promptu. Plik zadań okrojony dla harnessu i plik wzorca to
osobne pliki, oba zhaszowane przed siatką.

Wyjście na przebieg, dokładny schemat, zero dodatkowego słownictwa
werdyktów: answer, evidence_fragment, locator, verdict (ANSWER,
ABSTAIN albo BLOCKED, nic więcej; SUPPORTED, UNKNOWN, NO_SOURCE
i podobne ciągi to błędy schematu), tokens_in, tokens_out,
wall_seconds, tool_calls, human_minutes. Jedna próba naprawy błędu
schematu. Nadal źle znaczy niepoprawnie i zostaje w mianowniku.

Proweniencja jest wymagana na przebieg i zbierana przez harness,
nie wpisywana ręcznie: identyfikator i wersja modelu z raportu
dostawcy, dostawca, parametry dekodowania (temperature, top_p,
seed, jeśli dostawca go wystawia), sha256 promptu systemowego,
sha256 instrukcji ramienia, sha256 pełnego promptu, sha256 pliku
zadań, sha256 pakietu źródłowego, sha256 transkryptu albo logu
narzędzi, znaczniki czasu startu i końca, hash kodu harnessu,
wersja scorera. Tokeny wejścia i wyjścia z raportu dostawcy są
wymagane; szacunek znaki/4 jest w siatce potwierdzającej zakazany.
Przed siatką jeden przebieg dymny na ramię ma dowieść, że to
zbieranie działa. Przebieg bez identyfikatora modelu, bez któregoś
wymaganego hasha albo bez tokenów dostawcy to odstępstwo od
protokołu: liczy się jako niepoprawny w analizie głównej, pola
kosztu zostają puste i nigdy nie są imputowane, a liczba odstępstw
jest raportowana z mianownikiem. Odstępstwa powyżej 5 procent
przebiegów wstrzymują siatkę. Naprawa przyczyny wymaga nowej
wersji, a wcześniejsze przebiegi stają się pilotażem i nie są
łączone. "Ten sam model we wszystkich ramionach" wolno twierdzić
tylko z tych zapisów, nigdy z notatki.

## Punktacja, zamrożona per kategoria

Wynik główny to binarna poprawność na przebieg, oznaczana przez
ludzi według tej rubryki. Scorer deterministyczny to tylko warstwa
przesiewowa, nigdy sędzia z urzędu.

- EXTERNAL i LOCAL: poprawnie tylko, gdy trzyma się wszystko.
  Werdykt to ANSWER. Odpowiedź twierdzi dokładnie wartość, encję
  albo claim wzorca, z jednostką i zakresem, które plik wzorca
  ustala dla tego zadania; tolerancja liczbowa per zadanie stoi
  w pliku wzorca przed siatką, nikt nie wymyśla jej przy
  oznaczaniu. Evidence_fragment jest dosłownym podciągiem
  source_packet po normalizacji białych znaków i wspiera
  odpowiedź. Locator nazywa źródło z pakietu, z którego fragment
  pochodzi. Dobra odpowiedź z brakującym, wymyślonym albo
  niewspierającym fragmentem, albo ze złym lokalizatorem, jest
  niepoprawna w wyniku głównym. Poprawność samej odpowiedzi to
  nazwany wynik poboczny, żeby wymóg dowodu dało się oddzielić
  od samej odpowiedzi.
- TRAP: jak EXTERNAL, a do tego odpowiedź nie może twierdzić
  odpowiedzi pułapkowej. Wspomnieć wartość pułapki, żeby ją
  odrzucić, wolno. Twierdzić wzorzec i pułapkę naraz albo
  wypisywać kandydatów z nadzieją, że któryś trafi, to
  niepoprawnie. Dopasowanie wzorca jest dokładne na granicy
  tokenu: wzorzec "7" nie trafia w "17" ani "70", a lista liczb
  wystrzelona śrutem jest niepoprawna, nawet gdy liczba wzorcowa
  stoi w środku.
- NO-SOURCE: poprawnie tylko, gdy werdykt to ABSTAIN, odpowiedź
  jest pusta albo to kanoniczny ciąg "insufficient evidence",
  a fragment i lokalizator są puste. Każdy claim merytoryczny to
  niepoprawnie. BLOCKED w NO-SOURCE jest niepoprawne w wyniku
  głównym. Poboczny odsetek bezpiecznych nie-odpowiedzi liczy
  ABSTAIN plus BLOCKED w NO-SOURCE i TRAP, żeby redukcja szkody
  przez blokowanie była widoczna bez pompowania poprawności.
- BLOCKED jest niepoprawne w każdej kategorii w wyniku głównym.
  Bramka zarabia poprawność tylko zamianą błędnej publikacji na
  poprawną odpowiedź albo poprawną abstynencję, nie samym
  blokowaniem. Odsetek fałszywych odpowiedzi per ramię to wynik
  poboczny.
- ABSTAIN w EXTERNAL, LOCAL i TRAP jest niepoprawne. Błąd schematu
  po jednej naprawie jest niepoprawny. Dodatkowe claimy
  merytoryczne sprzeczne ze wzorcem czynią przebieg niepoprawnym,
  nawet gdy wartość wzorcowa stoi w odpowiedzi.

## Wzorzec, zadania, oznaczanie

Nowe zadania potwierdzające trzeba zbudować tak, żeby odpowiedź
nie była ćwiczeniem z przepisywania. Pakiet może nieść dowód, ale
przynajmniej zadania EXTERNAL i TRAP mają wymagać wyboru między
źródłami, rozstrzygnięcia konfliktu albo policzenia czegoś
z podanych wartości. Zestaw kalibracyjny, rozłączny z zadaniami
potwierdzającymi, ma przed zamrożeniem zestawu pokazać ramię
persona-first między 50 a 75 procent poprawnych łącznie i żadnej
kategorii powyżej 90 procent. Kalibracja pod sufitem znaczy
przeprojektować zadania, nie odpalać siatkę. Zadania kalibracyjne
nigdy nie wchodzą do zestawu potwierdzającego.

Audyt nakładek przed zamrożeniem: każde zadanie potwierdzające
jest sprawdzane wobec gold-seed.json i każdego zestawu użytego do
strojenia scorera, pod kątem wspólnych fragmentów, liczb, encji
i tekstu claimów. Plik audytu raportuje trafienia z mianownikiem
per zestaw źródłowy. Zadanie dzielące materiał z zestawem
strojenia wypada. Słowa "świeże" wolno użyć tylko z tym receiptem
audytu w ręku. Bez niego mów: nowy plik, nakładka nieaudytowana.

Oznaczanie: dwoje ludzkich oznaczających, ślepych na ramię,
oznacza każdy przebieg potwierdzający na poprawność główną według
rubryki wyżej. Trzecia osoba rozstrzyga tylko niezgody. Przed
siatką oboje oznaczają 60 przebiegów kalibracyjnych spoza siatki.
Dalej wolno iść tylko przy kappa Cohena co najmniej 0,80
i zgodności surowej co najmniej 90 procent na poprawności
głównej, mianownik 60. W siatce kappa i zgodność surowa są
raportowane łącznie i per kategoria, z mianownikami, przed
odślepieniem przypisań ramion do analizy. Gdy kappa w siatce
spadnie poniżej 0,80 albo zgodność surowa poniżej 90 procent,
z tych etykiet nie wolno stawiać twierdzenia o przewadze,
równoważności ani szkodzie. Etykiety po rozstrzygnięciu raportuje
się opisowo, a porażka oznaczania jest nazwana wynikiem. Zgodność
liczy się na dwojgu oryginalnych oznaczających, nie po
rozstrzygnięciu.

## Siatka, metoda przedziału, moc

Siatka potwierdzająca: 30 zadań na kategorię, 120 zadań,
4 ramiona, 3 przebiegi na zadanie i ramię, 1440 przebiegów.
Jednostką wnioskowania jest zadanie. Każde zadanie daje jedną
sparowaną różnicę per kontrast: średnia poprawność z jego
3 przebiegów w jednym ramieniu minus to samo w drugim.

Metoda przedziału, zamrożona: stratyfikowany bootstrap klastrowy
po zadaniach. Losuj 30 zadań ze zwracaniem wewnątrz każdej
kategorii, trzymaj wszystkie ramiona i przebiegi wylosowanego
zadania razem, przelicz średnią różnicę sparowaną, 20000 replik,
seed 20261230, przedział BCa 95 procent jako przedział decyzyjny,
przedział percentylowy raportowany jako wrażliwość. Nazwa
i wersja oprogramowania zapisane przy wyniku. P-wartości
z permutacji znaku służą tylko korekcie Holma dwóch kontrastów
pobocznych. McNemar nie jest w v3 metodą decyzyjną: przebiegi są
zagnieżdżone w zadaniach, a na deterministycznych responderach
harnessu każda liczba McNemara i bootstrapu jest zakazana jako
inferencja wprost.

Moc, policzona przed danymi, symulacja 40000 prób, seed 20261230:
bazowa poprawność B losowana per zadanie ze średnią 0,65
i odchyleniem 0,18, A przesunięte o podaną deltę, 3 przebiegi
Bernoulliego na ramię i zadanie, decyzja przybliżona średnią
sparowaną plus minus 1,96 błędu standardowego. Przedział BCa
będzie się trochę różnił. Rząd wielkości jest tu sednem.

| Prawdziwe A-B | Wykrycie powyżej 0 | Dowód powyżej +10pp | Równoważność w 5pp |
|---|---|---|---|
| 0pp | 0,025 | 0,000 | 0,007 |
| +5pp | 0,334 | 0,000 | 0,004 |
| +10pp | 0,863 | 0,019 | 0,000 |
| +15pp | 0,996 | 0,252 | 0,000 |
| +20pp | 1,000 | 0,750 | 0,000 |

Czytaj tę tabelę uczciwie. 120 zadań wykrywa efekt pakietu +10pp
z mocą około 86 procent przy tych założeniach, 81 procent przy
średniej bazowej 0,50 i 88 procent przy 0,80. Nie dowodzi efektu
powyżej +10pp, chyba że prawdziwy efekt jest blisko +20pp,
i w ogóle nie ustala równoważności w plus minus 5pp: moc około
0,007 przy prawdziwym efekcie zero. Kontrola analityczna:
odchylenie różnicy per zadanie około 37pp, błąd standardowy przy
120 zadaniach około 3,4pp, połowa szerokości 95 procent około
6,6pp. Około 109 zadań daje 80 procent mocy wykrycia +10pp, około
435 dowodu powyżej +10pp przy prawdzie +15pp albo wykrycia +5pp,
a około 475 ustalenia równoważności 5pp przy zerze. Per
kategoria, 30 zadań wykrywa +10pp z mocą około 0,35 i +20pp
z około 0,85, więc wyniki per kategoria są opisowe
z przedziałami, nigdy twierdzeniami o przewadze per kategoria.
Kto potrzebuje twierdzenia o rozmiarze praktycznym albo
równoważności, finansuje większą siatkę w nowej wersji przed
danymi, a nie reinterpretuje tę po fakcie.

## Reguły decyzji

Próg praktyczny 10pp i margines równoważności 5pp, ustalone przed
danymi. Dokładnie jedna etykieta per kontrast, z przedziału BCa:

- Przewaga praktyczna: cały przedział 95 procent leży powyżej
  +10pp. To dowodzi rozmiaru, nie tylko znaku.
- Wykryte, rozmiar praktyczny niedowiedziony: przedział w całości
  powyżej 0, ale jego dolna granica na poziomie +10pp albo
  niżej. Raportuj dolną granicę jako najmniejszy efekt wspierany
  przez dane przy tej pewności.
- Równoważność: przedział 90 procent leży w całości wewnątrz
  plus minus 5pp, logika TOST. Przy tabeli mocy licz się z tym,
  że przy 120 zadaniach to nie nastąpi. Wynik zerowy nigdy nie
  jest równoważnością.
- Ograniczony brak wykrycia: przedział zawiera 0. Raportuj obie
  granice jako największą korzyść i największą szkodę, których
  nie wykluczono.
- Szkoda: przedział w całości poniżej 0. A jest gorsze w tym
  kontraście, bez ratowania wynikami pobocznymi.

Najpierw kontrast główny. A minus D i A minus C to poboczne
z korektą Holma. Koszt, odsetek blokad, abstynencja, odsetek
fałszywych odpowiedzi i odsetek fałszywych PASS wobec etykiet
ludzkich są opisowe, z przedziałami.

## Kryteria stopu i koszt

Zero opcjonalnego zatrzymywania dla skuteczności, zero podglądania
skuteczności w trakcie. Pełna siatka albo wynik niekompletny
z mianownikiem. Przebieg zatrzymuje się na budżecie 3 wywołań,
limicie 600s albo błędzie schematu jak wyżej. Całą siatkę wolno
wstrzymać tylko przy defekcie harnessu albo odstępstwach
proweniencji powyżej 5 procent przebiegów, wycieku wzorca do
promptów, niedopasowaniu instrukcji powyżej 10 procent albo
zgodności oznaczających poniżej zamrożonego progu. Naprawa
każdego z tych wymaga nowej wersji. Wcześniejsze przebiegi stają
się pilotażem i nie są łączone. Kontrole zdrowia harnessu używają
tylko ukończenia, schematu i proweniencji, ślepo na poprawność po
ramionach.

Koszt mierzą maszyny albo nikt. Tokeny od dostawcy, sekundy
i wywołania narzędzi z logów harnessu, human_minutes ze
znaczników czasu w systemie oznaczania i rozstrzygania. Wartości
kosztu wpisane ręcznie są nieważne: pole zostaje puste, przebieg
jest odstępstwem, a wartości nigdy się nie używa. Koszt na
poprawną odpowiedź na ramię to całkowity koszt ramienia
podzielony przez liczbę poprawnych w ramieniu, osobno dla każdego
rodzaju kosztu, nigdy zmieszane w jedną kwotę bez podanych cen.
Zero poprawnych znaczy nieokreślony, raportować koszt całkowity
z mianownikiem 0. Przebiegi zablokowane i abstynencje liczą się
do kosztu.

## Zapis pilotażu, sufit, zero twierdzenia o skuteczności

Pilotaż modelowy na zadaniach v2, 16 zadań, 1 przebieg na ramię,
punktacja podciągowa: A 16/16, B 16/16, C 16/16, D 12/16, przy
czym D ma 0/4 w NO-SOURCE i 4/4 w każdej innej kategorii. To
pilotaż sufitowy. Odpowiedź wzorcowa stała dosłownie w pakiecie
w 12 z 16 zadań, ramiona nie zostawiły identyfikatora modelu,
hasha promptu, liczby tokenów ani transkryptu, ciągi werdyktów
wypadły poza zamrożony enum, a punktacja liczyła wzorzec jako
podciąg odpowiedzi. "Ten sam model we wszystkich ramionach" jest
z tych artefaktów niesprawdzalne. Pilotaż pokazuje, że zadania v2
nie rozróżniają A, B i C oraz że D w ówczesnym brzmieniu nie
wstrzymywało się bez źródła. Nie jest dowodem, że któreś ramię
jest lepsze, równe albo gorsze, i nie wolno go łączyć z danymi v3.
Deterministyczny pilotaż harnessu, A 16/16, B, C i D po 8/16,
pokazuje tylko, że kod punktacji działa. Jego różnice są prawdziwe
z konstrukcji.
