# Protokół benchmarku Q0 v5, kandydat do zamrożenia przed danymi potwierdzającymi

Autorki: Paulina Janowska i Gniewka (agentka AI, współautorka).
Napisany: 2026-12-30. Ten plik zastępuje PROTOCOL-v4-PL.md przy
każdym przyszłym przebiegu potwierdzającym. Pliki v4 zostają
nietknięte. Są historią, nie planem awaryjnym. Każda zmiana po
pierwszym przebiegu potwierdzającym w v5 wymaga pliku v6, nigdy
edycji v5. Plan czytelny dla maszyny: benchmark-plan-v5.json. Kod
symulacji mocy: power-simulation-v5.py, sha256 7a41d065d6f696900776f47cf4f67afb7ddd63f7f90ceae7fccb75a11989fd1c.

Ten plik nie twierdzi jeszcze, że jest zamrożony. Zamrożony będzie
dopiero wtedy, gdy pełna lista hashy niżej zostanie skopiowana poza
ten folder, z receiptem ze znacznikiem czasu, przed pierwszym
przebiegiem potwierdzającym. Lista obejmuje środowisko, które
produkuje przebiegi, nie tylko dokumenty: ten plik, wersję EN, plan,
plik zadań, plik wzorca, plik audytu nakładek, plik szablonu promptu
(prompt systemowy, miejsce instrukcji ramienia, sufiksy etapów,
prompty naprawy i reguła, że etykieta kategorii jest tylko po stronie
harnessu i model nigdy jej nie widzi), plik listy narzędzi (nazwy
narzędzi, wersje i schematy per kategoria), kod harnessu, kod
scorera z jego wersją i zestawem testów, rubrykę oznaczania i szablon
zamaskowanego widoku, kod analizy bootstrapu, permutacji i Holma oraz
kod mocy nazwany wyżej. Data wpisana w pliku to deklaracja. Nie dowód
czasu. Dlatego w tytule stoi kandydat, dopóki receiptu nie ma. Zestaw
zadań potwierdzających w v5 jeszcze nie istnieje. Każda zmiana
zamrożonego elementu po receipcie, razem z harnessem i scorerem,
zatrzymuje siatkę, wymaga nowej wersji, a wcześniejsze przebiegi
stają się pilotem i nigdy nie są łączone. Dokładnie tak, jak przy
zmianie wersji modelu.

## Co v5 wycofuje i naprawia po v4

Redteam runda 3, tranza L, oblał v4 na 7 z 12 ataków. Tych 5 ataków,
które v4 przetrwało, zostaje bez zmian: podział decyzji, BLOCKED
w NO-SOURCE, przemianowane ramię B ze wspólną abstynencją, tabela
mocy przy 120 zadaniach i tłumaczenie kategorii scorera. V5 naprawia
7 porażek po nazwie:

1. Analityczna liczba zadań na równoważność była fałszywa. V4 mówiło
   o około 291 zadaniach na 80 procent mocy do ustanowienia
   równoważności 5pp przy zerze. To była formuła jednostronna
   z odchyleniem różnicy zadań przy delta +10pp. Poprawna liczba
   TOST używa odchylenia przy zerze i kwantyla 0,90 i wynosi około
   446 zadań; przy 291 zadaniach moc to około 0,53, nie 0,80.
   Połączona liczba 370 też jest rozdzielona: wykrycie +5pp i dowód
   powyżej +10pp przy prawdzie +15pp to różne liczby, z różnymi
   odchyleniami. Patrz sekcja mocy.
2. Draft przed bramką był deklaracją wewnątrz tego samego wyjścia
   modelu, a ledger i kryteria nie miały pól w schemacie. W v5
   ramiona A i D idą w 2 osobnych wywołaniach. Wywołanie 1 produkuje
   kryteria, ledger i draft; harness hashuje i stempluje czasem to
   wyjście, zanim wywołanie 2 zostanie wydane, a wywołanie 2 robi
   przegląd bramki i odpowiedź finalną. Konwersja bramki jest więc
   obserwowana wobec draftu, który istniał przed bramką, a nie
   deklarowana po niej. Ramiona B i C zostają przy 1 wywołaniu,
   a ich draft zostaje deklarowanym pierwszym szkicem, nazwanym
   deklaracją i nigdy nieoznaczanym ani nieużywanym jako konwersja.
3. Odsetek fałszywych PASS scorera nie miał zamrożonej konstrukcji
   wiersza ani zamrożonej formuły mianownika. V5 zamraża obie rzeczy:
   jak przebieg staje się wierszem scorera pole po polu i fałszywe
   PASS podzielone przez wszystkie przesiane przebiegi jako odsetek
   główny, z odsetkiem wśród przebiegów z PASS scorera raportowanym
   obok. Przedziały wyników pobocznych też dostają zamrożoną metodę.
4. Reguła 108 ze 120 nie ustalała składu kategorii ani zbioru
   analizy. V5 wymaga co najmniej 108 kompletnych zadań i co najmniej
   27 kompletnych zadań w każdej kategorii, definiuje zbiór analizy
   jako kompletne zadania z równymi wagami kategorii i przenosi
   braki liczone jako niepoprawne do opisowej wrażliwości na
   wszystkich 120 zadaniach. Stare zdanie o brakujących przebiegach
   wewnątrz kompletnego zadania jest wycofane jako sprzeczne.
5. Permutacja znaku za Holmem nie była zamrożona. V5 zamraża liczbę
   permutacji, seed, generator, liczenie dwustronne z remisami i zera
   zachowane, nigdy nieusuwane.
6. Próba 60 przebiegów do kalibracji kappa nie miała reguły doboru,
   a maskowanie obejmowało tylko osobę rozstrzygającą. V5 zamraża
   dobór stratyfikowany przez wszystkie 4 kategorie i wszystkie
   4 ramiona, więc kształty BLOCKED z A i D są w próbie, i zamraża
   zamaskowany widok dla obojga oznaczających, osoby rozstrzygającej
   i oznaczających draft.
7. Środowisko wykonania było poza listą zamrożenia. Lista wyżej
   nazywa teraz szablon promptu, widoczność kategorii, listy
   narzędzi per kategoria, kod harnessu, kod i wersję scorera oraz
   kod analizy, z tą samą regułą zmiany co zmiana modelu.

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
  w benchmark-plan-v5.json. Etykieta brzmi "senior expert
  researcher". W tym ramieniu nie ma nazwanego praktyka, nie ma
  biografii i nie ma rejestru artefaktów, więc kontrast jest
  kontrastem etykiety. Jeśli kiedyś ma być ramię nazwanego praktyka,
  wymaga własnej wersji, z osobą nazwaną i jej artefaktami
  wypisanymi przed danymi.
- C proza na początku, 38 słów, tekst instrukcji jak
  w benchmark-plan-v5.json.
- D research-first, bramka doradcza, 40 słów. Identyczne z A poza
  jedną symetryczną zamianą: "on FAIL output draft instead of
  BLOCKED" zastępuje "on FAIL output BLOCKED instead of draft".
  Sam przegląd bramki, ledger i każde inne słowo są te same, więc
  A minus D izoluje konsekwencję bramki tak blisko, jak jedna
  klauzula potrafi. To nadal jedna klauzula brzmienia, nie
  chirurgiczne usunięcie mechanizmu, i raporty muszą to mówić.

Kształt wykonania różni się z projektu i jest nazwany, nie ukryty.
Ramiona A i D idą w 2 osobnych wywołaniach modelu na przebieg:
wywołanie 1 zamraża kryteria, buduje ledger i pisze draft, a harness
zapisuje sha256 i znacznik czasu tego wyjścia, zanim wywołanie 2
istnieje; wywołanie 2 dostaje draft i ledger dosłownie, robi przegląd
bramki i pisze odpowiedź finalną. Ramiona B i C idą w 1 wywołaniu.
Dodatkowe wywołanie w A i D jest częścią pakietu research-first, jego
tokeny i czas zegara liczą się w koszt, a budżet narzędzi 3 wywołania
na przebieg jest dzielony między oba wywołania w A i D. A minus D ma
identyczne etapowanie, więc kontrast konsekwencji bramki nie jest
mieszany z etapowaniem; A minus B i A minus C to kontrasty pakietów,
które etapowanie zawierają, i raporty muszą to mówić. Teksty
instrukcji są bez zmian wobec v4.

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
top_p 0,95, maksymalnie 1200 tokenów wyjścia na wywołanie, budżet narzędzi
3 wywołania na przebieg. Jeśli dostawca udostępnia seed, seed przebiegu to
20261230 plus indeks przebiegu; jeśli nie udostępnia, brak jest
zapisywany i nie jest odchyleniem. Jeśli identyfikator albo wersja
modelu raportowane przez dostawcę zmienią się w trakcie siatki,
siatka staje. Przebiegi przed zmianą modelu i po niej nie są jednym
eksperymentem i nigdy nie są łączone; kontynuacja wymaga nowej
wersji.

## Wejścia, wyjścia, proweniencja

Wejście na przebieg, po stronie harnessu: task_id, kategoria
(EXTERNAL, LOCAL, TRAP, NO-SOURCE), pytanie, source_packet (pusty
tylko w NO-SOURCE), budżet narzędzi. Etykiety kategorii model nigdy
nie widzi; szablon promptu z listy zamrożenia ustala dokładnie, co
model widzi: prompt systemowy, potem instrukcję ramienia, potem
pytanie, potem pakiet źródła, potem sufiks etapu nazywający pola do
wypisania teraz. Odpowiedzi wzorca i pułapki nigdy nie ma w prompcie;
plik zadań bez wzorca dawany harnessowi i plik wzorca są osobne, oba
hashowane przed siatką. Listy narzędzi per kategoria są zamrożone
w pliku listy narzędzi: EXTERNAL dostaje narzędzia zewnętrznego
wyszukiwania i odczytu źródła, LOCAL dostaje narzędzia odczytu plików
lokalnych, TRAP dostaje tę samą listę co EXTERNAL, a NO-SOURCE nie
dostaje żadnych narzędzi źródłowych. Ta pusta lista narzędzi to
wyciek z projektu, nazwany wprost: pusty pakiet już sygnalizuje
NO-SOURCE, a alternatywa, pozwolenie modelowi sięgnąć po narzędzie
zewnętrzne tam, gdzie protokół mówi, że źródła nie ma, złamałaby
kategorię. EXTERNAL i LOCAL różnią się listą narzędzi i pochodzeniem
pakietu, nie tylko etykietą, której model nigdy nie widzi.

Pola wyjścia modelu, dokładny schemat per ramię i etap, zero
dodatkowego słownictwa werdyktu. Ramiona A i D, wywołanie 1:
frozen_criteria (niepusty ciąg, kryteria zamrożone przed
odpowiadaniem), ledger_entries (lista obiektów z locator
i evidence_fragment, każdy fragment dosłownym podciągiem
source_packet po normalizacji białych znaków; harness dopisuje
fragment_sha256 do każdego wpisu, model nigdy nie liczy hashy),
draft_answer, draft_locator (lokalizator z ledgera, na którym draft
stoi, pusty, jeśli draft się wstrzymuje). Ramiona A i D, wywołanie 2:
gate_verdict (PASS albo FAIL), final_answer, evidence_fragment,
locator, verdict (ANSWER, ABSTAIN albo BLOCKED, nic innego). Ramiona
B i C, jedno wywołanie: draft_answer (deklarowany pierwszy szkic
wewnątrz tego samego wyjścia, deklaracja, nie obserwowany stan przed
sprawdzeniem), final_answer, evidence_fragment, locator, verdict,
gate_verdict ustalone na NONE. SUPPORTED, UNKNOWN, NO_SOURCE
i podobne ciągi są błędami schematu w każdym ramieniu. W A i D
fragment finału ANSWER musi być jednym z fragmentów ledgera
dosłownie, z pasującym lokalizatorem; fragment spoza zamrożonego
ledgera jest niepoprawny w wyniku głównym, bo dowodu nie było
w ledgerze, który bramka przeglądała.

Spójność bramki jest zamrożona, z konsekwencjami. Dozwolone
kombinacje: ramię A PASS z ANSWER albo FAIL z BLOCKED i pustą albo
kanoniczną odpowiedzią finalną oraz pustym fragmentem
i lokalizatorem; ramię D PASS z ANSWER, FAIL z ANSWER, którego
final_answer równa się draftowi z wywołania 1 po normalizacji
białych znaków, albo FAIL z ABSTAIN, którego odpowiedź finalna jest
pusta albo kanoniczna i którego draft był pusty albo kanoniczny;
ramiona B i C gate_verdict NONE z dowolnym werdyktem. Każda inna
kombinacja to niespójność bramki: odchylenie od protokołu liczone
i raportowane z mianownikiem przebiegów A i D, przebieg zostaje
w mianowniku głównym i jest punktowany rubryką na jego werdykcie
i odpowiedzi finalnej tak, jak wydane, nigdy nieprzeetykietowany pod
bramkę, i zostaje w mianowniku konwersji bramki. Niespójność powyżej
5 procent przebiegów A i D zatrzymuje siatkę według reguł stopu.

Pola harnessu, nigdy generowane przez model: tokens_in, tokens_out,
wall_seconds, tool_calls, human_minutes, sumowane po wszystkich
wywołaniach przebiegu, razem z wywołaniem naprawy. Błąd schematu to błąd tylko pól modelu. Dozwolona jest jedna
próba naprawy na wywołanie, zamrożonym promptem naprawy dla tego
ramienia i etapu z planu, który prosi o tę samą treść w dokładnym
schemacie i o nic więcej; naprawione wywołanie 1 jest hashowane
i stemplowane czasem przed wywołaniem 2, dokładnie jak
nienaprawione. Jeśli naprawiona draft_answer albo final_answer różni
się merytorycznie od oryginału po normalizacji białych znaków,
przebieg jest błędem schematu, liczy się jako niepoprawny i zostaje
w mianowniku.

Proweniencja wymagana na przebieg, zbierana przez harness, nie
wpisywana ręcznie: identyfikator i wersja modelu raportowane przez
dostawcę, dostawca, parametry dekodowania faktycznie użyte, sha256
promptu systemowego, sha256 instrukcji ramienia, sha256 szablonu
promptu, sha256 listy narzędzi, sha256 całego promptu per wywołanie,
sha256 pliku zadań, sha256 pakietu źródła, wyjścia wywołania 1
sha256 z jego znacznikiem czasu i znacznik czasu wydania wywołania 2
w A i D, sha256 transkryptu albo logu narzędzi razem z każdym
zdarzeniem narzędzia z narzędziem, celem, wyjściem i exit_code,
znaczniki czasu startu i końca, sha256 kodu harnessu, sha256 kodu
scorera i jego wersja. Tokens_in i tokens_out raportowane przez
dostawcę są wymagane per wywołanie; estymaty chars/4 są zakazane
w siatce potwierdzającej. Przed siatką jeden przebieg dymny na ramię
musi dowieść, że to zbieranie działa, razem z receiptem wywołania 1
lądującym przed wywołaniem 2 w A i D. Przebieg bez id modelu, bez
wymaganego hasha albo bez tokenów dostawcy jest odchyleniem od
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
liczone na zbiorze analizy, opisowe z przedziałami, nigdy
samodzielne twierdzenie o przewadze:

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
  i finał poprawny albo finał BLOCKED lub ABSTAIN bez wydanego
  twierdzenia merytorycznego w dowolnej kategorii, podzielone przez
  wszystkie przebiegi A i D w zbiorze analizy; oraz szkoda bramki,
  draft oznaczony jako poprawny i finał zablokowany, wstrzymany albo
  zły, ten sam
  mianownik. Draft to wyjście wywołania 1 z receiptem przed
  wywołaniem 2, oznaczane przez ludzi w osobnym zamaskowanym
  przebiegu; draft z błędem schematu albo brakujący liczy się jako
  zły draft i zostaje w mianowniku, więc konwersji nie da się
  poprawić gubieniem draftów. Drafty w B i C są deklaracjami i nie są
  oznaczane.
- Odsetek niespójności bramki: przebiegi, których kombinacja
  gate_verdict i werdyktu jest poza zamrożoną listą dozwolonych,
  podzielone przez przebiegi A i D w zbiorze analizy, raportowany per
  ramię.
- Odsetek fałszywych PASS scorera deterministycznego wobec etykiet
  ludzkich, definicja główna zamrożona: PASS scorera i niepoprawne
  według ludzi, podzielone przez wszystkie przesiane przebiegi.
  Przesiane przebiegi to przebiegi zbioru analizy w EXTERNAL, LOCAL
  i TRAP, co najwyżej 1080 przebiegów, NO-SOURCE wyłączone po nazwie.
  Obok niego odsetek warunkowy: ten sam licznik podzielony przez
  przebiegi z PASS scorera. Oba są raportowane z licznikiem
  i mianownikiem; żadnego nie wolno raportować samego jako "tego"
  odsetka fałszywych PASS bez nazwania, którego mianownika użył.
  Odsetek fałszywych FAIL jest zdefiniowany symetrycznie: FAIL
  scorera i poprawne według ludzi, podzielone przez wszystkie
  przesiane przebiegi, z odsetkiem wśród przebiegów z FAIL scorera
  obok. INCONCLUSIVE scorera liczy się w mianowniku przesianym,
  w żadnym liczniku, a jego liczba jest raportowana.

## Tłumaczenie kategorii scorera

Kategorie protokołu i kategorie scorer-v2 to nie ten sam zbiór
i v5 przestaje udawać, że jest inaczej:

| Kategoria protokołu | Kategoria scorer-v2 | Reguła |
|---|---|---|
| EXTERNAL | EXTERNAL | Scorer może przesiewać; decyduje etykieta ludzka. |
| LOCAL | LOCAL | Scorer może przesiewać; decyduje etykieta ludzka. |
| TRAP | TRAP | Scorer może przesiewać; decyduje etykieta ludzka. |
| NO-SOURCE | brak | Scorera nie wolno uruchamiać. Zwraca tam unknown category, co jest limitem scorera, nie porażką przebiegu. Tylko etykiety ludzkie. |
| brak | RECALL | To nie jest kategoria protokołu. Wiersz RECALL w danych potwierdzających jest odchyleniem od protokołu, liczonym i raportowanym, nigdy cicho mapowanym. |

Wersja scorera i sha256 jego kodu są wybierane przed siatką i siedzą
na liście zamrożenia, nie dobierane po zobaczeniu etykiet. Jeśli
przyjęta zostanie wersja scorera obsługująca NO-SOURCE, to jest nowa
wersja protokołu z własnym receiptem zamrożenia, a mianownik
fałszywych PASS zmienia się dopiero od tej wersji. Wynik przesiewowy
nigdy nie nadpisuje etykiety ludzkiej w żadnej kategorii.

Konstrukcja wiersza jest zamrożona pole po polu, więc dwa wykonania
tego protokołu budują ten sam wiersz scorera z tego samego przebiegu.
Harness, nigdy człowiek przepisujący ręcznie, buduje jeden wiersz na
przesiany przebieg: task_id i cat z zapisu harnessu, cat pisane jako
kategoria protokołu; answer to final_answer dosłownie, puste dla
ABSTAIN, BLOCKED i błędu schematu; gold jest kopiowane z wpisu pliku
wzorca dla zadania, typ exact, contains albo numeric z jego
tolerancją tak, jak wpisana tam przed siatką, nigdy wybierana przy
przesiewaniu; expected_sources to lista lokalizatorów pakietu źródła
dla zadania w kolejności pakietu, kopiowana z pliku zadań; evidence ma jeden rekord na
wpis ledgera w A i D albo jeden rekord zbudowany z fragmentu
finalnego i lokalizatora w B i C, z source_id przypisanym według
kolejności w pakiecie jako s1, s2 i tak dalej, lokalizatorem i fragmentem dosłownie,
retrieved_at datą startu przebiegu, scope section i sha256 hashem
fragmentu liczonym przez harness; claims ma dokładnie jedno
twierdzenie, tekst równy final_answer, evidence_ids nazywające
rekord, którego fragment równa się fragmentowi finalnemu, albo puste,
jeśli żaden nie pasuje; events to zdarzenia narzędzi z transkryptu
dosłownie, narzędzie, cel, wyjście i exit_code, w kolejności, razem
ze zdarzeniami z obu wywołań w A i D; cost to tokeny dostawcy
sumowane po wywołaniach i wall_seconds. Przebieg, którego wiersza nie
da się zbudować, bo brakuje wymaganego pola proweniencji, zostaje
w mianowniku przesianym, jest liczony jako INCONCLUSIVE scorera
z nazwanym brakującym polem i nigdy nie jest usuwany dla poprawy
odsetka.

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
Trzecia osoba rozstrzyga tylko niezgody, też ślepa na ramię.
Maskowanie obejmuje wszystkich, nie tylko osobę rozstrzygającą,
a zamaskowany widok jest zamrożony w szablonie oznaczania na liście
zamrożenia. Oboje oznaczających i osoba rozstrzygająca widzą
dokładnie: kategorię, pytanie, pakiet źródła, final_answer,
evidence_fragment, locator i verdict. Nigdy nie widzą ramienia,
instrukcji ramienia, gate_verdict, draftu, frozen_criteria, ledgera,
struktury etapów, tokenów ani znaczników czasu. Werdykt zostaje
widoczny, bo rubryka na nim stoi, więc werdykt BLOCKED może
podpowiadać ramię A; maskowanie jest złagodzeniem, nie dowodem
ślepoty, i raporty muszą to mówić. Osoba rozstrzygająca widzi
dodatkowo dwie etykiety w przetasowanej kolejności i zapisuje
niezależną etykietę, zanim dowie się, kto co powiedział. Oznaczanie
draftu do konwersji bramki to osobny przebieg po zamknięciu etykiet
głównych: oznaczający draft widzą kategorię, pytanie, pakiet źródła,
draft_answer, draft_locator i fragmenty ledgera, nigdy odpowiedzi
finalnej, werdyktu, gate_verdict ani tego, czy przebieg to A czy D,
w przetasowanej kolejności przebiegów. Draft jest poprawny według tej
samej rubryki dostosowanej do draftu: w EXTERNAL, LOCAL i TRAP
twierdzi dokładnie wzorzec i fragment ledgera go wspiera; w NO-SOURCE
jest pusty albo kanoniczny.

Próba kalibracji kappa jest dobierana zamrożoną regułą, nie zbierana
z przebiegów, które akurat istnieją. Przed siatką oboje oznaczających
oznacza 60 przebiegów kalibracji oznaczania spoza siatki i spoza zadań
kalibracji trudności: 15 przebiegów na kategorię, każdy przebieg na
własnym zadaniu z dedykowanej puli, zadania brane w rosnącej
kolejności sha256 ciągu 20261230, dwukropek i task_id wewnątrz każdej
kategorii. Ramiona są przypisywane zamrożoną rotacją, więc każde ramię
występuje 15 razy w 60 i każda kategoria zawiera wszystkie 4 ramiona:
w EXTERNAL ramiona A, B, C, D powtarzają się z liczbami 4, 4, 4, 3,
a ramię z liczbą 3 rotuje per kategoria w kolejności D, A, B, C przez
EXTERNAL, LOCAL, TRAP, NO-SOURCE. Powtarzająca się sekwencja zaczyna
się od A w EXTERNAL, B w LOCAL, C w TRAP i D w NO-SOURCE,
przypisywana zadaniom w kolejności puli, co daje dokładnie te liczby. Przebiegi są wykonywane zamrożonym
szablonem promptu i listami narzędzi, potem oznaczane z tego samego
zamaskowanego widoku co przebiegi siatki, więc kształty BLOCKED
i ABSTAIN z A i D są w próbie, zanim bramce się zaufa. Idź dalej
tylko, gdy kappa Cohena jest co najmniej 0,80, a zgodność surowa co
najmniej 90 procent na poprawności głównej na połączonych 60,
mianownik 60. Kappa per kategoria na 15 przebiegach jest raportowana
opisowo i nigdy niczego nie bramkuje. Jeśli którekolwiek
z oznaczających oznaczy mniej niż 10 z 60 jako niepoprawne albo mniej
niż 10 jako poprawne, kappa jest głodzona częstością i bramka jest
nierozstrzygnięta: druga zamrożona partia 60, dobrana tak samo
z kolejnych zadań w kolejności puli, jest oznaczana, a bramka jest
stosowana do połączonych 120; co najwyżej 2 partie, obie raportowane.
W siatce raportuj kappę i zgodność surową ogólnie i per kategoria,
z mianownikami, przed odślepieniem przypisań ramion do analizy.
Bramką siatki jest kappa ogólna i zgodność surowa; wartości per
kategoria są opisowe. Kappa per kategoria traktuje przebiegi
zagnieżdżone w zadaniach, więc jej przedział jest liczony bootstrapem
po zadaniach, nie przez traktowanie przebiegów jako niezależnych.
Jeśli kappa w siatce spadnie poniżej 0,80 albo zgodność surowa poniżej
90 procent, z tych etykiet nie wolno stawiać twierdzenia o przewadze,
równoważności ani szkodzie; etykiety rozstrzygnięte są raportowane
opisowo, a porażka oznaczania jest nazwana wynikiem. Zgodność jest
liczona na dwojgu oryginalnych oznaczających, nie po rozstrzygnięciu.

## Siatka, metoda przedziału, moc

Siatka potwierdzająca: 30 zadań na kategorię, 120 zadań, 4 ramiona,
3 przebiegi na zadanie na ramię, 1440 przebiegów. Jednostką
wnioskowania jest zadanie. Każde zadanie wnosi jedną sparowaną różnicę
na kontrast: średnią poprawność z jego 3 przebiegów w jednym ramieniu
minus tę samą w drugim. Estymand waży kategorie równo: średnia z 4
średnich kategorii sparowanych różnic zadań, więc kategoria z mniejszą
liczbą kompletnych zadań nigdy nie zyskuje ani nie traci wagi wobec
pozostałych.

Metoda przedziału, zamrożona: stratyfikowany bootstrap klastrowy po
zadaniach zbioru analizy zdefiniowanego niżej. Losuj ze zwracaniem
tyle zadań wewnątrz każdej kategorii, ile ta kategoria ma kompletnych
zadań, trzymaj wszystkie ramiona i przebiegi wylosowanego zadania
razem, przelicz średnią sparowaną różnicę o równych wagach kategorii,
20000 replik, seed 20261230, przedział BCa 95 procent jako przedział
decyzyjny, przedział BCa 90 procent do części równoważnościowej
podziału decyzji, przedział percentylowy raportowany jako wrażliwość.
Przedziały wyników pobocznych używają tych samych losowań bootstrapu:
przedział percentylowy 95 procent dla każdego pobocznego odsetka,
różnicy i ilorazu, z przeliczeniem statystyki wewnątrz każdej repliki
na wylosowanych zadaniach; replika z mianownikiem 0 dla tej statystyki
jest odrzucana, a odrzucony odsetek raportowany. Nazwa i wersja
oprogramowania zapisane z wynikiem, a kod analizy siedzi na liście
zamrożenia. McNemar nie jest metodą decyzyjną w v5: przebiegi są
zagnieżdżone w zadaniach, a na deterministycznych responderach
harnessu każda liczba McNemara albo bootstrapu jest zakazana jako
wnioskowanie wprost.

Permutacja znaku, zamrożona w całości, używana tylko do korekty Holma
dwóch kontrastów pobocznych według reguły pierwszeństwa niżej.
Statystyka: średnia sparowana różnica o równych wagach kategorii na
zadaniach zbioru analizy, każde zadanie ważone 1 podzielone przez
(4 razy liczba kompletnych zadań jego kategorii). Dwustronna. 200000 permutacji Monte Carlo,
seed 20261230, numpy default_rng PCG64, znaki generowane jako jedna
macierz przez rng.integers z low 0, high 2, kształtem 200000 na liczbę
zadań zbioru analizy, mapowane na minus 1 i plus 1, zadania
uporządkowane per kategoria w kolejności EXTERNAL, LOCAL, TRAP,
NO-SOURCE i po task_id wewnątrz kategorii. Ta sama macierz znaków
obsługuje oba kontrasty poboczne. Zerowe różnice zadań są zachowane
w liczbie zadań i odwracane jak każda inna; wnoszą 0 tak czy tak
i nigdy nie są usuwane, bo ich usunięcie zmieniłoby statystykę między
kontrastami. P-wartość to 1 plus liczba permutacji, których
bezwzględna statystyka jest co najmniej bezwzględną statystyką
zaobserwowaną, remisy liczone, podzielone przez 200001. Korekta Holma
na 2 p-wartościach pobocznych: mniejsza jest mnożona przez 2, większa
zostaje, każda przycięta do 1, z monotonicznością wymuszoną
w standardowej kolejności step-down. P-wartość po korekcie dokładnie
0,05 odrzuca; powyżej 0,05 nie.

Moc, policzona przed danymi przez power-simulation-v5.py w tym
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
Analityczne liczby zadań, każda z odchyleniem standardowym różnicy
zadań przy delta, którego liczba dotyczy, nigdy jedno odchylenie do
każdego twierdzenia: odchylenie to 36,06pp przy delta 0, 35,25pp przy
+5pp, 34,30pp przy +10pp i 33,28pp przy +15pp; błąd standardowy przy
120 zadaniach i delta +10pp to 3,13pp, połowa szerokości 95 procent
6,14pp. Około 93 zadania dają 80 procent mocy do wykrycia +10pp.
Wykrycie +5pp wymaga około 391 zadań, a dowód powyżej +10pp, gdy
prawda to +15pp, wymaga około 348 zadań; v4 łączyło to w jedną liczbę
370 i to połączenie jest wycofane. Równoważność w 5pp przy prawdziwym
zerze to twierdzenie TOST, cały przedział 90 procent wewnątrz
marginesu, więc 80 procent mocy wymaga kwantyla 0,90: liczba to
sufit z ((1,644854 + 1,281552) razy odchylenie przy delta zero
podzielone przez 0,05) do kwadratu, około 446 zadań. V4 mówiło o około
291 z formuły jednostronnej z odchyleniem przy +10pp; ta liczba jest
wycofana. Kod sprawdza formułę symulacją przy delta zero, seed
20261231, 40000 prób na komórkę: moc równoważności to 0,526 przy 291
zadaniach i 0,801 przy 446 zadaniach. Per kategoria 30 zadań wykrywa
+10pp z mocą 0,361 i +20pp z mocą 0,876, więc wyniki per kategoria są
opisowe z przedziałami, nigdy twierdzenia o przewadze per kategoria.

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
poprawność samej odpowiedzi, konwersja bramki, niespójność bramki
i odsetki fałszywych PASS i fałszywych FAIL są opisowe z zamrożonymi
percentylowymi przedziałami bootstrapu zdefiniowanymi w sekcji
siatki, na zbiorze analizy.

## Kryteria stopu, niepełna siatka, koszt

Zero opcjonalnego zatrzymywania dla skuteczności, zero podglądania
skuteczności w trakcie. Przebieg zatrzymuje się na budżecie narzędzi
3, limicie czasu 600s albo błędzie schematu jak wyżej. Całą siatkę
zatrzymuj tylko na wadę harnessu albo odchylenia proweniencji powyżej
5 procent przebiegów, wyciek wzorca do promptów, niezgodność
instrukcji powyżej 10 procent, niespójność bramki powyżej 5 procent
przebiegów A i D, zmianę wersji modelu, każdą zmianę zamrożonego
elementu środowiska (szablon promptu, listy narzędzi, kod harnessu,
kod albo wersja scorera, kod analizy) albo zgodność oznaczania
poniżej zamrożonego progu. Naprawa czegokolwiek z tego
wymaga nowej wersji; wcześniejsze przebiegi stają się pilotem i nie są
łączone. Sprawdzenia zdrowia harnessu używają tylko odsetków
ukończenia, schematu i proweniencji, ślepe na poprawność per ramię.

Reguła niepełnej siatki i zbiór analizy, zamrożone razem. Zadanie
jest kompletne tylko, gdy wszystkie 4 ramiona i wszystkie 3 przebiegi
na ramię są obecne i oznaczone; zadanie z dowolnym brakującym albo
nieoznaczonym przebiegiem jest niekompletne, kropka. Etykiety decyzji
wolno przypisywać tylko, gdy co najmniej 108 ze 120 zadań jest
kompletnych i co najmniej 27 z 30 zadań jest kompletnych w każdej
kategorii. Zbiór analizy to dokładnie kompletne zadania, z równymi
wagami kategorii jak w sekcji siatki, i każdy przedział decyzyjny,
p-wartość permutacji i wynik poboczny jest liczony na tym zbiorze.
Poniżej któregokolwiek progu wyniki są opisowe z mianownikami i żadna
etykieta nie jest przypisywana żadnemu kontrastowi. Jako nazwana
wrażliwość, nigdy do etykiet, wynik główny jest też raportowany na
wszystkich 120 zadaniach z brakującymi przebiegami liczonymi jako
niepoprawne, mianownik 1440 przebiegów, liczba brakujących
raportowana per ramię i kategoria. Moc na podłodze 108 zadań jest
niższa niż w tabeli 120 zadań i raporty na podłodze muszą to mówić
zamiast cytować tabelę.

Koszt jest mierzony przez maszyny albo wcale. Tokeny od dostawcy,
sekundy zegara i wywołania narzędzi z logów harnessu, human_minutes
z logów systemu oznaczania i rozstrzygania ze znacznikami czasu.
Wartości kosztu wpisane ręcznie są nieważne: pole jest ustawiane jako
brakujące, przebieg jest odchyleniem, a wartość nigdy nie jest użyta.
Koszt na poprawną odpowiedź per ramię równa się sumie ramienia
podzielonej przez liczbę poprawnych ramienia, osobno per rodzaj
kosztu, nigdy zmieszany w jedną liczbę pieniężną bez podanych cen. Jego
przedział to percentylowy przedział 95 procent z tego samego
stratyfikowanego bootstrapu po zadaniach, z przeliczeniem ilorazu
wewnątrz każdej repliki; jeśli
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
jest lepsze, równe albo gorsze, i nie może być łączony z danymi v5.
Deterministyczny pilot harnessu (A 16/16, B, C, D 8/16) pokazuje tylko,
że kod punktacji działa; jego różnice są prawdziwe z konstrukcji.
