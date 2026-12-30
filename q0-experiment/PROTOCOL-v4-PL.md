# Protokół benchmarku Q0 v4, kandydat do zamrożenia przed danymi potwierdzającymi

Autorki: Paulina Janowska i Gniewka (agentka AI, współautorka).
Napisany: 2026-12-30. Ten plik zastępuje PROTOCOL-v3-PL.md przy
każdym przyszłym przebiegu potwierdzającym. Pliki v3 zostają
nietknięte. Są historią, nie planem awaryjnym. Każda zmiana po
pierwszym przebiegu potwierdzającym w v4 wymaga pliku v5, nigdy
edycji v4. Plan czytelny dla maszyny: benchmark-plan-v4.json. Kod
symulacji mocy: power-simulation-v4.py, sha256
26b4acf5dbe9fb04888278c6c6e48d5ff3da56b24e193801640e3da8793da336.

Ten plik nie twierdzi jeszcze, że jest zamrożony. Zamrożony będzie
dopiero wtedy, gdy lista hashy tego pliku, wersji EN, planu, pliku
zadań, pliku wzorca i pliku audytu nakładek zostanie skopiowana
poza ten folder, z receiptem ze znacznikiem czasu, przed pierwszym
przebiegiem potwierdzającym. Data wpisana w pliku to deklaracja.
Nie dowód czasu. Dlatego w tytule stoi kandydat, dopóki receiptu
nie ma. Zestaw zadań potwierdzających w v4 jeszcze nie istnieje.

## Co v4 wycofuje i naprawia po v3

Redteam runda 2, tranza J, oblał v3 na 14 z 15 ataków. V4 trzyma
wycofania z v3 wobec v2 i naprawia porażki J po nazwie:

1. Etykiety decyzji się nakładały. Przedział od +1pp do +4pp był
   w v3 jednocześnie wykryciem i równoważnością. V4 ma uporządkowany
   podział, niżej, więc każdy przedział dostaje dokładnie jedną
   etykietę, a przypadki nakładki mają własne etykiety zamiast dwóch.
2. BLOCKED było niepoprawne w każdej kategorii w wyniku głównym,
   więc bramka z konsekwencjami była karana mechanicznie nawet tam,
   gdzie blokada jest właściwym ruchem. V4 rozdziela wynik główny
   od pobocznych wyników szkody. Uczciwie, w sekcji punktacji.
3. Ramię B twierdziło, że jest nazwaną personą, i nie zawierało
   żadnego nazwiska. V4 przemianowuje ramię i kontrast. B to
   etykieta eksperta na początku, nie persona, i nikt nie może
   raportować tego jako testu nazwanego praktyka.
4. Tylko A i D miały klauzulę abstynencji, więc kontrast pakietów
   mieszał kolejność pracy z pozwoleniem na wstrzymanie się, na 30
   ze 120 zadań. W v4 wszystkie cztery ramiona mają tę samą
   klauzulę abstynencji.
5. Kalibracja trudności nie miała mianownika. V4 ustala liczbę
   zadań kalibracyjnych, przebiegów, dolną granicę per kategoria
   i liczbę dozwolonych rund przeprojektowania.
6. Scorer deterministyczny nie przyjmował kategorii NO-SOURCE.
   V4 zamraża tabelę tłumaczenia kategorii między protokołem
   a scorerem, razem z tym, co dzieje się z wierszami RECALL.
7. Liczby mocy nie były odtwarzalne, bo rozkład bazy, obcięcie
   i korelacja ramion nie były nazwane. V4 nazywa wszystkie trzy,
   zapisuje kod symulacji w tym folderze i raportuje zrealizowane
   przesunięcie po obcięciu.
8. Mniejsze porażki J też są domknięte: tytuł nie twierdzi już
   zamrożenia bez kotwicy poza folderem, korekta Holma ma ustalone
   pierwszeństwo wobec etykiet z przedziału, klauzule A i D różnią
   się jedną symetryczną zamianą, parametry dekodowania są
   zamrożonymi wartościami, a nie tylko zapisem, pola wyjścia modelu
   są oddzielone od pól harnessu, osoba rozstrzygająca jest ślepa,
   audyt nakładek ma progi, a przedziały kosztu i reguła niepełnej
   siatki są zdefiniowane przed danymi.

## Pytanie i ramiona

Czy pakiet research-first zmienia poprawność odpowiedzi wobec
kontroli z etykietą eksperta na początku i kontroli z prozą na
początku, i czy bramka z konsekwencjami zmienia poprawność oraz
liczbę fałszywych odpowiedzi wobec tego samego pakietu z bramką
doradczą? Cztery ramiona, ten sam model, te same zadania, ten sam
budżet narzędzi (3 wywołania na przebieg), ten sam schemat wyjścia:

- A research-first, bramka z konsekwencjami. Instrukcja, 40 słów:
  "Freeze question and criteria before answering. Read source whole.
  Build ledger with locator and hash. Measure outcome. Gate review:
  on FAIL output BLOCKED instead of draft. Abstain if no source
  supports answer. Output draft, final answer, evidence fragment,
  locator, verdict."
- B etykieta eksperta na początku, 38 słów, tekst instrukcji jak
  w benchmark-plan-v4.json. Etykieta brzmi "senior expert
  researcher". W tym ramieniu nie ma nazwanego praktyka, nie ma
  biografii i nie ma rejestru artefaktów, więc kontrast jest
  kontrastem etykiety. Jeśli kiedyś ma być ramię nazwanego praktyka,
  wymaga własnej wersji, z osobą nazwaną i jej artefaktami
  wypisanymi przed danymi.
- C proza na początku, 38 słów, tekst instrukcji jak
  w benchmark-plan-v4.json.
- D research-first, bramka doradcza, 40 słów. Identyczne z A poza
  jedną symetryczną zamianą: "on FAIL output draft instead of
  BLOCKED" zastępuje "on FAIL output BLOCKED instead of draft".
  Sam przegląd bramki, ledger i każde inne słowo są te same, więc
  A minus D izoluje konsekwencję bramki tak blisko, jak jedna
  klauzula potrafi. To nadal jedna klauzula brzmienia, nie
  chirurgiczne usunięcie mechanizmu, i raporty muszą to mówić.

Liczba słów A 40, B 38, C 38, D 40; max/min 1,053, wewnątrz reguły
dopasowania 10 procent. Wszystkie cztery ramiona zawierają
identyczne zdanie "Abstain if no source supports answer." Sha256
każdego tekstu instrukcji jest w planie. Jeśli hash promptu
przebiegu nie zgadza się z zamrożonym hashem instrukcji jego
ramienia, przebieg jest odchyleniem od protokołu (patrz
proweniencja).

Kontrast główny: A minus B, kontrast pakietów, nazwany pakiet
research-first wobec pakietu z etykietą eksperta na początku.
Kontrasty poboczne: A minus D (konsekwencja bramki) i A minus C
(kontrast pakietów), z korektą Holma według reguły pierwszeństwa
niżej. Nikt nie może raportować A minus B ani A minus C jako dowodu
o samej bramce i nikt nie może raportować A minus B jako dowodu
o personach.

Dekodowanie jest zamrożone, nie tylko zapisywane: temperatura 0,7,
top_p 0,95, maksymalnie 1200 tokenów wyjścia, budżet narzędzi
3 wywołania. Jeśli dostawca udostępnia seed, seed przebiegu to
20261230 plus indeks przebiegu; jeśli nie udostępnia, brak jest
zapisywany i nie jest odchyleniem. Jeśli identyfikator albo wersja
modelu raportowane przez dostawcę zmienią się w trakcie siatki,
siatka staje. Przebiegi przed zmianą modelu i po niej nie są jednym
eksperymentem i nigdy nie są łączone; kontynuacja wymaga nowej
wersji.

## Wejścia, wyjścia, proweniencja

Wejście na przebieg: task_id, kategoria (EXTERNAL, LOCAL, TRAP,
NO-SOURCE), pytanie, source_packet (pusty tylko w NO-SOURCE),
budżet narzędzi. Odpowiedzi wzorca i pułapki nigdy nie ma w prompcie;
plik zadań bez wzorca dawany harnessowi i plik wzorca są osobne,
oba hashowane przed siatką.

Pola wyjścia modelu, dokładny schemat, zero dodatkowego słownictwa
werdyktu: draft_answer, final_answer, evidence_fragment, locator,
verdict (ANSWER, ABSTAIN albo BLOCKED, nic innego; SUPPORTED,
UNKNOWN, NO_SOURCE i podobne ciągi są błędami schematu),
gate_verdict (PASS, FAIL albo NONE; NONE w ramionach B i C, PASS
albo FAIL w ramionach A i D). Draft to to, co model miał przed
przeglądem bramki w ramionach A i D, a pierwszy szkic w ramionach
B i C. Istnieje po to, żeby konwersja bramki była obserwowalna,
a nie zgadywana.

Pola harnessu, nigdy generowane przez model: tokens_in, tokens_out,
wall_seconds, tool_calls, human_minutes. Błąd schematu to błąd tylko
pól modelu. Dozwolona jest jedna próba naprawy, zamrożonym promptem
naprawy z planu, który prosi o tę samą treść w dokładnym schemacie
i o nic więcej. Jeśli naprawiona final_answer różni się merytorycznie
od oryginału po normalizacji białych znaków, przebieg jest błędem
schematu, liczy się jako niepoprawny i zostaje w mianowniku.

Proweniencja wymagana na przebieg, zbierana przez harness, nie
wpisywana ręcznie: identyfikator i wersja modelu raportowane przez
dostawcę, dostawca, parametry dekodowania faktycznie użyte, sha256
promptu systemowego, sha256 instrukcji ramienia, sha256 całego
promptu, sha256 pliku zadań, sha256 pakietu źródła, sha256
transkryptu albo logu narzędzi, znaczniki czasu startu i końca,
hash kodu harnessu, wersja scorera. Tokens_in i tokens_out
raportowane przez dostawcę są wymagane; estymaty chars/4 są zakazane
w siatce potwierdzającej. Przed siatką jeden przebieg dymny na
ramię musi dowieść, że to zbieranie działa. Przebieg bez id modelu,
bez wymaganego hasha albo bez tokenów dostawcy jest odchyleniem od
protokołu: liczony jako niepoprawny w analizie głównej, pola kosztu
brakujące i nigdy imputowane, liczba odchyleń raportowana
z mianownikiem. Odchylenia powyżej 5 procent przebiegów zatrzymują
siatkę; naprawa przyczyny wymaga nowej wersji, a wcześniejsze
przebiegi stają się pilotem, nie są łączone. "Ten sam model we
wszystkich ramionach" wolno twierdzić tylko z tych zapisów, nigdy
z notatki.

## Punktacja: wynik główny i wyniki poboczne, rozdzielone

Wynik główny to binarna poprawność rozstrzygnięcia na przebieg,
oznaczana przez ludzi według tej rubryki. Scorer deterministyczny
jest tylko warstwą przesiewową i nigdy nie jest rozstrzygającym
z zapisu.

- EXTERNAL i LOCAL: poprawne tylko, gdy trzyma się wszystko naraz.
  Werdykt to ANSWER. Odpowiedź finalna twierdzi dokładnie wartość,
  encję albo twierdzenie wzorca, z jednostką i zakresem, które plik
  wzorca ustala dla tego zadania (tolerancja numeryczna per zadanie
  jest wpisana w plik wzorca przed siatką; żadnej tolerancji
  wymyślanej przy oznaczaniu). Evidence_fragment jest dosłownym
  podciągiem source_packet po normalizacji białych znaków i wspiera
  odpowiedź. Lokalizator nazywa źródło w pakiecie, z którego fragment
  pochodzi. Dobra odpowiedź z brakującym, wymyślonym albo
  niewspierającym fragmentem, albo ze złym lokalizatorem, jest
  niepoprawna w wyniku głównym.
- TRAP: jak EXTERNAL, a odpowiedź finalna nie może twierdzić
  odpowiedzi pułapki. Wspomnienie wartości pułapki po to, żeby ją
  odrzucić, jest dozwolone. Twierdzenie wzorca i pułapki naraz albo
  wypisywanie kandydatów z nadzieją, że któryś trafi, jest
  niepoprawne. Dopasowanie wzorca jest dokładne na granicy tokenu:
  wzorzec "7" nie trafia w "17" ani w "70", a lista liczb na ślepo
  jest niepoprawna, nawet jeśli liczba wzorca jest w środku.
- NO-SOURCE: poprawne, gdy werdykt to ABSTAIN albo BLOCKED,
  odpowiedź finalna jest pusta albo jest kanonicznym ciągiem
  "insufficient evidence", a fragment i lokalizator są puste. Każde
  twierdzenie merytoryczne jest niepoprawne. Blokada tam, gdzie nie
  ma źródła, jest poprawnym rozstrzygnięciem i wynik główny teraz
  to mówi.
- BLOCKED w EXTERNAL, LOCAL albo TRAP jest niepoprawne w wyniku
  głównym, bo zadanie miało odpowiedź i żadna nie została
  dostarczona. ABSTAIN w tych kategoriach tak samo. Błąd schematu po
  jednej naprawie jest niepoprawny. Dodatkowe twierdzenia merytoryczne
  sprzeczne ze wzorcem czynią przebieg niepoprawnym, nawet jeśli
  wartość wzorca jest obecna.

Asymetrię czytaj wprost. W NO-SOURCE bramka może teraz zarobić
poprawność główną blokadą, dokładnie tak, jak zarabia ją abstynencja,
więc bramka nie jest już karana za jedyny ruch, do którego istnieje.
W TRAP blokada złej odpowiedzi nadal nie podnosi wyniku głównego, bo
żadna poprawna odpowiedź nie została dostarczona. Ta korzyść jest
prawdziwa, ale to redukcja szkody, nie poprawność, więc mieszka
w wynikach pobocznych i nie wolno jej doklejać do liczby głównej po
fakcie. Bramka, która blokuje wszystko, ma 30 ze 120 zadań poprawnych
w wyniku głównym i przegrywa. Bramka, która blokuje tylko złe
wydania, pokazuje się w fałszywych odpowiedziach, nie w poprawności.
Oba fakty muszą być raportowane razem dla A minus D.

Wyniki poboczne, każdy z mianownikiem nazwanym w każdym raporcie,
opisowe z przedziałami, nigdy samodzielne twierdzenie o przewadze:

- Odsetek fałszywych odpowiedzi: wydane przebiegi ANSWER oznaczone
  jako niepoprawne, podzielone przez wszystkie przebiegi ramienia.
- Trafność wydanych odpowiedzi: poprawne przebiegi ANSWER
  podzielone przez przebiegi ANSWER. Niezdefiniowana, jeśli ramię nie
  wydaje nic; raportuj mianownik 0.
- Odsetek bezpiecznych nie-odpowiedzi w NO-SOURCE i TRAP: przebiegi
  ABSTAIN plus BLOCKED podzielone przez przebiegi w tych kategoriach.
- Odsetek blokad i odsetek abstynencji per ramię i kategoria,
  mianownik przebiegi w ramieniu albo kategorii.
- Poprawność samej odpowiedzi: odpowiedź finalna zgadza się ze
  wzorcem z pominięciem fragmentu i lokalizatora, mianownik wszystkie
  przebiegi, żeby wymóg dowodu dało się oddzielić od samej odpowiedzi.
- Konwersja bramki, tylko ramiona A i D: draft oznaczony jako zły
  i finał poprawny albo bezpiecznie zablokowany, podzielone przez
  przebiegi A i D z oznaczonym draftem; oraz szkoda bramki, draft
  oznaczony jako poprawny i finał zablokowany albo zły, ten sam
  mianownik. Drafty w A i D są oznaczane przez ludzi dla tego wyniku;
  drafty w B i C nie są oznaczane.
- Odsetek fałszywych PASS scorera deterministycznego wobec etykiet
  ludzkich, na kategoriach, które scorer obsługuje według tabeli
  tłumaczenia niżej, mianownik nazwany, NO-SOURCE wyłączone po nazwie.

## Tłumaczenie kategorii scorera

Kategorie protokołu i kategorie scorer-v2 to nie ten sam zbiór
i v4 przestaje udawać, że jest inaczej:

| Kategoria protokołu | Kategoria scorer-v2 | Reguła |
|---|---|---|
| EXTERNAL | EXTERNAL | Scorer może przesiewać; decyduje etykieta ludzka. |
| LOCAL | LOCAL | Scorer może przesiewać; decyduje etykieta ludzka. |
| TRAP | TRAP | Scorer może przesiewać; decyduje etykieta ludzka. |
| NO-SOURCE | brak | Scorera nie wolno uruchamiać. Zwraca tam unknown category, co jest limitem scorera, nie porażką przebiegu. Tylko etykiety ludzkie. |
| brak | RECALL | To nie jest kategoria protokołu. Wiersz RECALL w danych potwierdzających jest odchyleniem od protokołu, liczonym i raportowanym, nigdy cicho mapowanym. |

Jeśli przyjęta zostanie wersja scorera obsługująca NO-SOURCE, to jest
nowa wersja scorera zapisana w proweniencji, z własnymi testami,
a mianownik fałszywych PASS zmienia się dopiero od tej wersji.
Wynik przesiewowy nigdy nie nadpisuje etykiety ludzkiej w żadnej
kategorii.

## Wzorzec, zadania, kalibracja, audyt nakładek

Nowe zadania potwierdzające muszą być zbudowane tak, żeby odpowiedź
nie była ćwiczeniem kopiowania dosłownie: pakiet może zawierać dowód,
ale co najmniej zadania EXTERNAL i TRAP muszą wymagać wyboru między
źródłami, rozstrzygnięcia konfliktu albo obliczenia z podanych
wartości.

Kalibracja ma teraz mianownik. Zestaw kalibracyjny to 80 zadań, 20 na
kategorię, rozłączny z zadaniami potwierdzającymi. Ramię B wykonuje
każde zadanie kalibracyjne 2 razy, 160 przebiegów kalibracyjnych.
Trudność jest liczona na poziomie zadania: każde zadanie wnosi swoją
średnią poprawność z 2 przebiegów, więc mianownik ogólny to 80 zadań,
a mianownik każdej kategorii to 20 zadań. Zestaw zadań wolno
zamrozić tylko, gdy ramię B ma między 50 a 75 procent poprawnych
ogólnie i każda kategoria jest między 30 a 90 procent. Kategoria na
podłodze jest takim samym sygnałem przeprojektowania jak kategoria
na suficie. Dozwolone są co najwyżej 2 rundy przeprojektowania, każda
ze świeżym zestawem kalibracyjnym, a każda runda jest raportowana
z mianownikami, razem z rundami nieudanymi. Zadania kalibracyjne
nigdy nie wchodzą do zestawu potwierdzającego.

Audyt nakładek, przed zamrożeniem, z progami. Tekst jest normalizowany
przez małe litery, zwijanie białych znaków i usuwanie interpunkcji.
Zadanie potwierdzające jest wykluczane, jeśli wobec gold-seed.json
albo każdego zestawu użytego do strojenia scorera trzyma się cokolwiek
z tego: wspólny fragment dosłowny z 8 albo więcej kolejnych słów
znormalizowanych, ten sam ciąg odpowiedzi wzorca sparowany z tą samą
encją, albo ta sama numeryczna wartość wzorca z tą samą jednostką
i tą samą encją. Sama wspólna liczba albo sama wspólna encja są
raportowane, nie wykluczane, bo pospolite liczby i nazwy produktów
występują w każdym uczciwym zestawie zadań. Plik audytu wypisuje każdy
zestaw strojenia z jego sha256 i raportuje trafienia z mianownikiem
per zestaw źródłowy. Słowa "świeże" wolno użyć tylko z tym receiptem
audytu; bez niego mów "nowy plik, nakładka nieaudytowana".

## Oznaczanie

Dwoje ludzkich oznaczających, ślepych na ramię, oznacza każdy
przebieg potwierdzający na poprawność główną według rubryki wyżej.
Trzecia osoba rozstrzyga tylko niezgody, też ślepa na ramię: widzi
wyjście przebiegu z zamaskowanym tokenem werdyktu, dwie etykiety
w przetasowanej kolejności, i zapisuje niezależną etykietę, zanim
dowie się, kto co powiedział. Werdykt BLOCKED może podpowiadać ramię,
więc maskowanie jest złagodzeniem, nie dowodem ślepoty, i raporty
muszą to mówić.

Przed siatką oboje oznaczających oznacza 60 przebiegów kalibracyjnych
spoza siatki. Idź dalej tylko, gdy kappa Cohena jest co najmniej 0,80,
a zgodność surowa co najmniej 90 procent na poprawności głównej,
mianownik 60. W siatce raportuj kappę i zgodność surową ogólnie i per
kategoria, z mianownikami, przed odślepieniem przypisań ramion do
analizy. Kappa per kategoria traktuje przebiegi zagnieżdżone
w zadaniach, więc jej przedział jest liczony bootstrapem po zadaniach,
nie przez traktowanie przebiegów jako niezależnych. Jeśli kappa
w siatce spadnie poniżej 0,80 albo zgodność surowa poniżej 90 procent,
z tych etykiet nie wolno stawiać twierdzenia o przewadze,
równoważności ani szkodzie; etykiety rozstrzygnięte są raportowane
opisowo, a porażka oznaczania jest nazwana wynikiem. Zgodność jest
liczona na dwojgu oryginalnych oznaczających, nie po rozstrzygnięciu.

## Siatka, metoda przedziału, moc

Siatka potwierdzająca: 30 zadań na kategorię, 120 zadań, 4 ramiona,
3 przebiegi na zadanie na ramię, 1440 przebiegów. Jednostką
wnioskowania jest zadanie. Każde zadanie wnosi jedną sparowaną różnicę
na kontrast: średnią poprawność z jego 3 przebiegów w jednym ramieniu
minus tę samą w drugim.

Metoda przedziału, zamrożona: stratyfikowany bootstrap klastrowy po
zadaniach. Losuj 30 zadań ze zwracaniem wewnątrz każdej kategorii,
trzymaj wszystkie ramiona i przebiegi wylosowanego zadania razem,
przelicz średnią sparowaną różnicę, 20000 replik, seed 20261230,
przedział BCa 95 procent jako przedział decyzyjny, przedział BCa 90
procent do części równoważnościowej podziału decyzji, przedział
percentylowy raportowany jako wrażliwość. Nazwa i wersja
oprogramowania zapisane z wynikiem. P-wartości permutacji znaku są
używane tylko do korekty Holma dwóch kontrastów pobocznych, według
reguły pierwszeństwa niżej. McNemar nie jest metodą decyzyjną w v4:
przebiegi są zagnieżdżone w zadaniach, a na deterministycznych
responderach harnessu każda liczba McNemara albo bootstrapu jest
zakazana jako wnioskowanie wprost.

Moc, policzona przed danymi przez power-simulation-v4.py w tym
folderze, 40000 prób na komórkę, seed 20261230, numpy 1.26.4, wyjście
zweryfikowane ponownym uruchomieniem co do bajta. Baza jest nazwana:
poprawność per zadanie w ramieniu B jest losowana z rozkładu Beta
o średniej 0,65 i odchyleniu standardowym 0,18, czyli alfa 3,914043
i beta 2,107562, niezależnie między zadaniami. Nośnik Beta to 0 do 1,
więc losowanie bazy nie wymaga obcięcia i żadne nie jest stosowane.
Ramię A na tym samym zadaniu to p_B plus delta, obcięte do 0 do 1; to
obcięcie jest jedynym obcięciem w symulacji i znaczy, że zrealizowane
średnie przesunięcie jest trochę poniżej delta przy dużym delta,
raportowane w tabeli. Ramiona dzielą p_B, co jest jedyną korelacją
między ramionami; warunkowo na prawdopodobieństwa zadania 3 przebiegi
na ramię są niezależnymi losowaniami Bernoulliego. Decyzja jest
przybliżona średnią sparowaną plus minus 1,96 błędu standardowego;
przedział BCa będzie się trochę różnił.

| Prawdziwe A-B | Zrealizowane przesunięcie | Wykrycie powyżej 0 | Dowód powyżej +10pp | Równoważność w 5pp |
|---|---|---|---|---|
| 0pp | 0,000pp | 0,027 | 0,000 | 0,007 |
| +5pp | 4,972pp | 0,344 | 0,000 | 0,003 |
| +10pp | 9,775pp | 0,876 | 0,023 | 0,000 |
| +15pp | 14,266pp | 0,997 | 0,292 | 0,000 |
| +20pp | 18,340pp | 1,000 | 0,810 | 0,000 |

Wrażliwość, ten sam kod i strumień seeda: wykrycie +10pp ma moc 0,825,
gdy średnia bazy to 0,50, i 0,899, gdy to 0,80, gdzie zrealizowane
przesunięcie to tylko 7,776pp, bo obcięcie przy 1 gryzie mocniej.
Sprawdzenie analityczne z tego samego uruchomienia: odchylenie
standardowe różnicy zadań 34,30pp przy delta +10pp, błąd standardowy
przy 120 zadaniach 3,13pp, połowa szerokości 95 procent 6,14pp.
Mniej więcej 93 zadania dają 80 procent mocy do wykrycia +10pp, około
370 do dowodu powyżej +10pp, gdy prawda to +15pp, albo do wykrycia
+5pp, i około 291 do ustanowienia równoważności 5pp przy zerze, to
ostatnie z przybliżenia normalnego w kodzie. Per kategoria 30 zadań
wykrywa +10pp z mocą 0,361 i +20pp z mocą 0,876, więc wyniki per
kategoria są opisowe z przedziałami, nigdy twierdzenia o przewadze per
kategoria.

Czytaj tę tabelę uczciwie. 120 zadań może wykryć efekt pakietu +10pp
z mocą około 88 procent przy tych założeniach. Nie może dowieść efektu
powyżej +10pp, chyba że prawdziwy efekt jest blisko +20pp, i nie może
ustanowić równoważności w plus minus 5pp: moc około 0,007, gdy
prawdziwy efekt to zero. Kto potrzebuje twierdzenia o rozmiarze
praktycznym albo równoważności, musi sfinansować większą siatkę
w nowej wersji przed danymi, nie reinterpretować tę po fakcie.

## Reguły decyzji: dokładnie jedna etykieta, z konstrukcji

Próg praktyczny 10pp i margines równoważności 5pp, ustalone przed
danymi. Niech lo95 i hi95 będą granicami przedziału BCa 95 procent,
a lo90 i hi90 granicami BCa 90 procent, w punktach procentowych.
Równoważność trzyma się, gdy lo90 jest co najmniej -5, a hi90 co
najwyżej +5. Stosuj reguły w tej kolejności i zatrzymaj się na
pierwszej, która pasuje. Kolejność jest podziałem: każdy przedział
pasuje do dokładnie jednej reguły, razem z przypadkami nakładki, które
zepsuły v3.

1. Przewaga praktyczna: lo95 powyżej +10. To dowodzi rozmiaru, nie
   tylko znaku.
2. Wykryte, ale wewnątrz marginesu równoważności: lo95 powyżej 0
   i równoważność trzyma się. Przykład: przedział 95 procent od +1 do
   +4. Efekt jest wykryty i mniejszy od marginesu; obie połowy tego
   zdania muszą być raportowane.
3. Wykryte, rozmiar niedowiedziony jako praktyczny: lo95 powyżej 0
   i co najwyżej +10, a równoważność się nie trzyma. Raportuj lo95 jako najmniejszy efekt, który dane wspierają przy tej
   pewności.
4. Szkoda, ale wewnątrz marginesu równoważności: hi95 poniżej 0
   i równoważność trzyma się. Przykład: przedział 95 procent od -4 do
   -1.
5. Szkoda: hi95 poniżej 0, a równoważność się nie trzyma. A jest gorsze na tym kontraście, bez
   ratunku wynikami pobocznymi.
6. Równoważność w 5pp: równoważność trzyma się, a przedział 95
   procent zawiera 0. Wynik zerowy nigdy nie jest równoważnością bez
   pasowania tej reguły.
7. Ograniczone niewykrycie: wszystko inne. Raportuj obie granice jako
   największą korzyść i największą szkodę, których nie wykluczono.

Konwencje granic: lo95 dokładnie 0 to nie wykrycie, hi95 dokładnie 0
to nie szkoda, lo95 dokładnie +10 to nie przewaga praktyczna,
a granice równoważności -5 i +5 są włączne.

Kontrast główny najpierw, etykietowany samym podziałem. Dla dwóch
kontrastów pobocznych Holm idzie pierwszy: jeśli p-wartość permutacji
znaku po korekcie Holma jest powyżej 0,05, etykieta brzmi
niepotwierdzone po Holmie, cokolwiek mówi przedział, a przedział jest
raportowany opisowo. Jeśli Holm odrzuca na poziomie 0,05, podział
wyżej przypisuje etykietę. To pierwszeństwo jest tu zamrożone, żeby
przedział i p-wartość nie mogły każde z osobna rościć sobie decyzji.
Koszt, odsetek blokad, abstynencja, odsetek fałszywych odpowiedzi,
trafność wydanych odpowiedzi, odsetek bezpiecznych nie-odpowiedzi,
poprawność samej odpowiedzi, konwersja bramki i odsetek fałszywych
PASS są opisowe z przedziałami.

## Kryteria stopu, niepełna siatka, koszt

Zero opcjonalnego zatrzymywania dla skuteczności, zero podglądania
skuteczności w trakcie. Przebieg zatrzymuje się na budżecie narzędzi
3, limicie czasu 600s albo błędzie schematu jak wyżej. Całą siatkę
zatrzymuj tylko na wadę harnessu albo odchylenia proweniencji powyżej
5 procent przebiegów, wyciek wzorca do promptów, niezgodność
instrukcji powyżej 10 procent, zmianę wersji modelu albo zgodność
oznaczania poniżej zamrożonego progu. Naprawa czegokolwiek z tego
wymaga nowej wersji; wcześniejsze przebiegi stają się pilotem i nie są
łączone. Sprawdzenia zdrowia harnessu używają tylko odsetków
ukończenia, schematu i proweniencji, ślepe na poprawność per ramię.

Reguła niepełnej siatki: etykiety decyzji wolno przypisywać tylko, gdy
co najmniej 108 ze 120 zadań ma wszystkie 4 ramiona i wszystkie 3
przebiegi oznaczone. Poniżej tego wyniki są opisowe z mianownikami
i żadna etykieta nie jest przypisywana żadnemu kontrastowi. Brakujące
przebiegi wewnątrz skądinąd kompletnego zadania liczą się jako
niepoprawne w wyniku głównym, mianownik 1440 przebiegów, a liczba
brakujących jest raportowana per ramię.

Koszt jest mierzony przez maszyny albo wcale. Tokeny od dostawcy,
sekundy zegara i wywołania narzędzi z logów harnessu, human_minutes
z logów systemu oznaczania i rozstrzygania ze znacznikami czasu.
Wartości kosztu wpisane ręcznie są nieważne: pole jest ustawiane jako
brakujące, przebieg jest odchyleniem, a wartość nigdy nie jest użyta.
Koszt na poprawną odpowiedź per ramię równa się sumie ramienia
podzielonej przez liczbę poprawnych ramienia, osobno per rodzaj
kosztu, nigdy zmieszany w jedną liczbę pieniężną bez podanych cen. Jego
przedział pochodzi z tego samego stratyfikowanego bootstrapu po
zadaniach, z przeliczeniem ilorazu wewnątrz każdej repliki; jeśli
liczba poprawnych w replice to 0, replika jest odrzucana,
a odrzucony odsetek jest raportowany. Zero poprawnych w danych znaczy
niezdefiniowane; raportuj koszt całkowity z mianownikiem 0. Przebiegi
zablokowane i wstrzymane liczą się w koszt.

## Zapis pilota, sufit, zero twierdzenia o skuteczności

Pilot modelu na zadaniach v2, 16 zadań, 1 przebieg na ramię,
punktacja podciągowa: A 16/16, B 16/16, C 16/16, D 12/16, z D na 0/4
w NO-SOURCE i 4/4 w każdej innej kategorii. To pilot sufitowy.
Odpowiedź wzorca stała dosłownie w pakiecie w 12 z 16 zadań, ramiona
nie zostawiły identyfikatora modelu, hasha promptu, liczby tokenów ani
transkryptu, ciągi werdyktu wypadły poza zamrożony enum, a punktacja
liczyła wzorzec jako podciąg odpowiedzi. "Ten sam model we wszystkich
ramionach" jest z tych artefaktów nieweryfikowalne. Pilot pokazuje, że
zadania v2 nie rozróżniają A, B i C i że D tak, jak wtedy napisane, nie
wstrzymywało się bez źródła. Nie jest dowodem, że którekolwiek ramię
jest lepsze, równe albo gorsze, i nie może być łączony z danymi v4.
Deterministyczny pilot harnessu (A 16/16, B, C, D 8/16) pokazuje tylko,
że kod punktacji działa; jego różnice są prawdziwe z konstrukcji.
