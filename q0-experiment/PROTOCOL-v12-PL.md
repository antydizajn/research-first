# Protokół benchmarku Q0 v12, kandydat do zamrożenia przed danymi potwierdzającymi

Autorki: Paulina Janowska i Gniewka (agentka AI, współautorka).
Napisany: 2026-12-30. Ten plik zastępuje PROTOCOL-v11-PL.md przy
każdym przyszłym przebiegu potwierdzającym. Pliki v11 zostają
nietknięte. Są historią, nie planem awaryjnym. Każda zmiana po
pierwszym przebiegu potwierdzającym w v12 wymaga pliku v13, nigdy
edycji v12. Plan czytelny dla maszyny: benchmark-plan-v12.json. Kod
symulacji mocy: power-simulation-v12.py, sha256 839a9cb268711773796842292f62d8181d2a6b16f0318f3641d8686b8e125d80.

Ten plik nie twierdzi jeszcze, że jest zamrożony. Zamrożony będzie
dopiero wtedy, gdy pełna lista hashy zostanie skopiowana poza ten
folder, z receiptem ze znacznikiem czasu, przed pierwszym
przebiegiem potwierdzającym. Czytelna dla maszyny lista
freeze_list w benchmark-plan-v12.json jest wiążącą listą
zamrożenia, 33 pozycje, a ten akapit wylicza te same 33 pozycje
w tej samej kolejności, więc żaden czytelnik nie wybiera między
listą w tekście a listą w planie: ten plik, wersja EN, plan, plik
zadań, plik wzorca, plik audytu nakładek, plik szablonu promptu,
plik listy narzędzi, kod harnessu, kod scorera z jego wersją
i zestawem testów, rubryka oznaczania i szablon zamaskowanego
widoku, kod analizy, plik harmonogramu wykonania, receipt
walidatora pliku wzorca, receipt preflightu syntetycznego wiersza
scorera, kod mocy nazwany wyżej, receipt mapowania narzędzi, kod
budowy kanonicznego zapisu zadania i receipt listy hashy puli,
enum typu obliczeń i kod licznika pakietu, kody powodów
preflightu, ścisły parser JSON, receipti zobowiązań i ujawnienia
nonce, tabela szkieletu znaków mylących, zapisy wyprowadzeń, kod
parsera przynęty i licznika słów, receipt rejestru zobowiązań
tylko do dopisywania, semantyka cache dostawcy, testy jednostkowe
kodu analizy, receipt parytetu i zgodności reguł, korpus
zgodności ścisłego parsera JSON, receipt zgodności analizy BCa,
receipt rejestru zobowiązań między wersjami oraz zobowiązania
udziałów 3 holderów z oświadczeniami o wykluczeniu autorki
i niezależności. Bieżące pole planu niosące regułę zastąpionej
wersji blokuje zamrożenie tym receiptem; pola historyczne są
wymienione w planie i tylko one mogą nieść stare reguły.
Data wpisana w pliku to deklaracja. Nie dowód czasu. Dlatego
w tytule stoi kandydat, dopóki receiptu nie ma. Zestaw zadań
potwierdzających w v12 jeszcze nie istnieje. Każda zmiana
zamrożonego elementu po receipcie, razem z harnessem i scorerem,
zatrzymuje siatkę, wymaga nowej wersji, a wcześniejsze przebiegi
stają się pilotem i nigdy nie są łączone. Dokładnie tak, jak przy
zmianie wersji modelu.

## Co v12 naprawia po v11

Redteam runda 10A, transza X, oblał v11 na 10 z 12 ataków.
X3, moc decyzji, i X9, dialekt JSON, przeszły w nazwanym
zakresie i ich reguły są w v12 bez zmian: podłoga planistyczna
zostaje 0,024 na 6 nazwanych komórkach decyzji, a kolejność
kodów porażki JSON zostaje jak zapisana. V12 naprawia 10
porażek po nazwie, a każda reguła niżej zastępuje regułę v11,
którą nazywa. Gdzie zdanie v11 i zdanie v12 się kłócą, jedyną
regułą jest zdanie v12, a zdanie v11 jest historią. Transza W
scorera z tej samej rundy nie jest tu naprawiana: defekty
scorera zostają nazwane mierzonymi, nigdy pokrytymi tym
protokołem. Najcięższe porażki to X6 i X10 i one są naprawiane
pierwsze w treści niżej, w kolejności ataków.

1. X1: plan v11 niósł stare pola reguł obok reguł v11, starą
   tabelę nakładek, stary licznik słów, starą gramatykę
   przynęty i starą definicję lokatora, a parytet liczb nie
   widzi sprzeczności semantycznej. V12 przepisuje każde stare
   bieżące pole planu na regułę bieżącą, kasuje starą tabelę
   nakładek, wymienia pola historyczne po nazwie, czyni listę
   freeze_list planu o 33 pozycjach wiążącą, przy czym wstęp
   wylicza te same 33, i dokłada receipt parytetu i zgodności
   reguł: 0 reguł zastąpionych wersji w polach bieżących
   blokuje zamrożenie.
2. X2: krok 2 produkował gołą etykietę detected poza tabelą
   klas, a etykiety kompozytowe Holma nie miały dokładnych
   nazw. V12 kasuje gołe detected, przewaga praktyczna spada
   do detected size not proven practical po nazwie, a tabela
   klas wylicza każdą produkowaną etykietę w dokładnie
   1 klasie, razem z etykietami kompozytowymi równoważności
   i etykietami nierozstrzygnięcia.
3. X3: PASS w nazwanym zakresie. Bez zmian: decyzja, 6
   komórek, podłoga 0,024 i nazwana granica stoją dokładnie
   jak w v11.
4. X4: niezgodność bramki stała poza krotką uzupełnienia, bo
   gate_verdict w niej nie było, a koszt uzupełniał się tylko
   do capa, który zaobserwowany przebieg już przekroczył. V12
   wkłada gate_verdict i rejection_terminated do krotki,
   więc niezgodność bramki jest wyprowadzana wewnątrz
   uzupełnienia, a koszt uzupełnia się do max(cap, największy
   zaobserwowany), przy czym ponowiony przebieg nigdy nie
   uzupełnia się poniżej znanej sumy kosztu prób.
5. X5: listy japońskich i koreańskich liczebników, do których
   protokół odsyłał, w planie nie istniały. V12 wpisuje obie
   listy z wartościami do planu, 48 wpisów japońskich i 46
   wpisów koreańskich, i przepisuje stare pole licznika słów.
6. X6: wiedza z odrzucenia była wydawana w odpowiedzi
   końcowej, nie w wywołaniu narzędzia. V12 kończy przebieg
   na każdym odrzuceniu: żadne dalsze wywołanie, żadne
   wywołanie 2, żadna odpowiedź końcowa modelu przyjęta ani
   wydana, kanoniczny wynik ABSTAIN z gate_verdict NONE.
   Wiedzy bez odpowiedzi po niej nie da się wydać, a
   sondowanie dla wymuszenia wstrzymania nie daje nic, czego
   dobrowolne ABSTAIN już nie dawało.
7. X7: interpunkcja pakietu nie miała listy, połączenia
   zero-width liczyły się jako 1 token, stare pasma
   kalibracji stały obok nowych pasm, a kod korzenia stał
   poza komórką dopasowania. V12 wypisuje zbiór separatorów
   razem z kategorią Unicode P i interpunkcją ASCII wprost,
   liczy połączenia zero-width per słowo, zastępuje pasma
   kalibracji i wkłada kod operacji korzenia do komórki
   dopasowania i zamiennika.
8. X8: skan wzbogacenia zjadał rezerwę restartu, bo rezerwa
   liczyła 60 przebiegów o kształcie, a nie przebiegi
   wykonane, żeby je znaleźć. V12 zamraża segment skanu na
   co najwyżej 180 wykonanych przebiegów na próbę i rezerwuje
   600 przebiegów kappa: 300 na próbę, partie 120 plus skan
   180, 2 razy ze świeżymi zadaniami. Rotacja ramienia
   i kategorii skanu jest zamrożona.
9. X9: PASS w nazwanym zakresie. Bez zmian: dialekt JSON,
   jego konwencje liczenia i kolejność kodów porażki stoją
   dokładnie jak w v11, a korpus zgodności parsera zostaje
   pozycją zamrożenia.
10. X10: autorka mogła być holderem i 1 współpracujący holder
    mógł dać autorce nonce przed pulą. V12 zakazuje autorce
    trzymania jakiegokolwiek udziału, wymaga 3 holderów
    niezależnych od autorki i od siebie nawzajem, liczy każde
    przerwanie po pierwszym zobowiązaniu udziału do maksimum
    2 przerwanych prób łącznie, wymaga personelu bez nakładki
    dla nowego eksperymentu i zakazuje treści przerwanej puli
    semantycznie po encji i wzorcu, nie tylko po duplikacie
    znormalizowanym. Koluzja jest nazwana granicą:
    oświadczenia nie dowodzą jej braku, reguła sprawia, że
    potrzebuje wszystkich 3 holderów.
11. X11: tokens_in uzupełniało się tylko do capa 100000 po
    zaobserwowanym przebiegu powyżej capa, który pokazał, że
    cap nie jest nośnikiem. V12 uzupełnia do max(100000,
    największe zaobserwowane tokens_in przebiegu tego
    ramienia i kategorii), ponowiony przebieg nigdy poniżej
    znanej sumy prób, a każda powierzchnia cytująca,
    abstrakt, tabela, podpis i raport wtórny, niesie granice
    obok ilorazu albo go nie cytuje.
12. X12: cofnięcie 2 zdania dalej albo w innej klauzuli
    długiego zdania przechodziło preflight. V12 sprawdza
    wsparcie i cofnięcie na całym tekście źródła, każdym
    zdaniu, zakazuje cięcia do klauzuli przy każdej długości,
    wypisuje pełną gramatykę lokatora dla hosta i ścieżki
    i wymaga co najmniej 1 zobowiązanego zamiennika w każdej
    zajętej komórce łącznej razem z kodem operacji korzenia.

## Co v11 naprawia po v10 (historia)

Redteam runda 9A, transza X, oblał v10 na 12 z 12 ataków. Żaden
atak nie przetrwał, więc v11 naprawia wszystkie 12 po nazwie,
a każda reguła niżej zastępuje regułę v10, którą nazywa. Gdzie
zdanie v10 i zdanie v11 są sprzeczne, jedyną regułą jest zdanie
v11, a zdanie v10 jest historią. Transza W scorera z tej samej
rundy nie jest tu naprawiana: defekty scorera zostają nazwane
mierzonymi, nigdy pokrytymi tym protokołem. Najcięższe porażki
to X1, X10, X3, X6 i X8 i są naprawione najpierw w substancji
niżej, w kolejności ataków.

1. X1: lista freeze_list planu v10 wymieniała pliki v9, pole
   honest_scope dalej niosło wycofaną podłogę 0,038, a sekcja
   mocy wymieniała power-simulation-v9.py. V11 wymienia pliki
   v11 na liście zamrożenia, niesie podłogę planistyczną v11
   w honest_scope, wymienia power-simulation-v11.py i dokłada
   do listy zamrożenia receipt parytetu liczb i nazw plików EN,
   PL i planu, więc stara nazwa w 1 z 3 plików blokuje
   zamrożenie.
2. X2: gałęzie kroku 3 nakładek mówiły o etykietach claim,
   non-claim i inconclusive bez przypisania etykiet, które
   protokół naprawdę produkuje, do tych klas. V11 zamraża tabelę
   klas etykiet: equivalence with the sign not confirmed jest
   etykietą claim, a każda produkowalna etykieta stoi
   w dokładnie 1 klasie w tekście i w planie.
3. X3: podłoga planistyczna 0,024 stała na symulacji decyzji
   z 2000 replikami bootstrapu, gdy decyzja protokołu
   wymieniała 20000 replik i żadnej zamrożonej implementacji
   BCa. V11 zamraża samą decyzję na 2000 replikach z dokładnym
   algorytmem BCa, który odpala kod mocy, symuluje tę samą
   decyzję w 6 nazwanych komórkach, w tym 4 komórkach
   wewnętrznych między punktami siatki, i stawia podłogę
   z tych 6 komórek. Cena, błąd Monte Carlo wewnątrz
   przedziału, jest nazwana.
4. X4: granice poboczne nie miały zmiennych uzupełnienia dla
   poprawności draftu, poprawności answer-only, długości
   odpowiedzi, użycia narzędzi ani wzmianki przynęty, kolejności
   krotek w planie ani zamrożonego sufitu tokens_in
   i human_minutes. V11 zamraża pełną krotkę, jej kolejność
   w planie i sufity uzupełnienia 100000 tokens_in i 240
   human_minutes na przebieg.
5. X5: licznik słów usuwał znaki zero-width przed liczeniem,
   więc 61 słów połączonych znakiem zero-width liczyło się jako
   1 słowo. V11 liczy znaki zero-width i formatujące najpierw
   jako separatory, dokłada tybetańskie i mongolskie do pism
   bez spacji i poszerza gramatykę wyrażeń przynęty do 200
   znaków i głębokości 10, dalej skończoną i dalej tak nazwaną.
6. X6: odrzucone zdarzenie narzędziowe było wyrocznią kategorii
   za 1 wywołanie, z 2 wywołaniami zostającymi na wydanie tej
   wiedzy. V11 sprawia, że każde odrzucenie wyczerpuje cały
   budżet narzędzi 3, pokazuje modelowi 1 jednolity napis
   odrzucenia bez klasy i bez kategorii i rozlicza każdy powód
   odrzucenia, w tym niezmapowane narzędzie i niezgodność ze
   schematem, tą samą regułą.
7. X7: licznik pakietu liczył 3000 słów połączonych myślnikiem
   jako 1 token, pasma były otwarte od góry, a korzeń derywacji
   przykrywał arytmetykę przygotowawczą. V11 dzieli licznik na
   myślnikach i interpunkcji, ogranicza pakiety do 4000 tokenów
   licznika, 20000 znaków i 6 źródeł, stawia pasmo znaków
   w komórce zamiennika i przypisuje typ obliczeń liczbą
   operacji przed korzeniem.
8. X8: rezerwa kappa 240 nie mieściła restartu, który protokół
   dopuszcza, razem 360, a rezerwa kalibracji nie mieściła
   porażki potwierdzenia. V11 rezerwuje 360 przebiegów kappa
   i 480 zadań kalibracji, ze świeżymi zadaniami na restart,
   nigdy tymi samymi zadaniami w nowej kolejności, i nazwanym
   mianownikiem skanowania wzbogacenia.
9. X9: dialekt JSON zamrażał limity bez konwencji liczenia,
   które decydują o granicy. V11 zamraża głębokość od obiektu
   głównego jako poziomu 1, znaki tokenu liczby razem ze
   znakiem, kropką i wykładnikiem, punkty kodowe po
   zdekodowaniu, równość kluczy po NFC i 1 kolejność kodów
   porażki, z korpusem zgodności parsera na liście zamrożenia.
10. X10: kupowanie treści wracało przez wersję i przez holdera,
    który znał pulę. V11 trzyma 1 rejestr między wersjami,
    zakazuje treści z przerwanej puli w każdej późniejszej
    puli, kończy eksperyment po 2 przerwanych ujawnieniach,
    dzieli nonce między 2 holderów, z co najmniej 1 niezależnym
    od autorki, i dokłada domeny hasha calibration, confirmation
    i redesign, razem 7 domen.
11. X11: nagłówkowe tokens_in dało się cytować bez granic braków,
    a total tokenów z cache nie miał definicji. V11 drukuje
    granice obok ilorazu nagłówkowego w tej samej tabeli,
    uzupełnia brakujące tokens_in do zamrożonego sufitu 100000
    i definiuje total jako cached plus uncached, z niezgodnością
    dostawcy liczoną jako odchylenie.
12. X12: preflight przepuszczał lokator względny wobec protokołu
    z userinfo i fragment cofnięty w następnym zdaniu, a reguła
    klauzuli, którą cytował, nie istniała w planie. V11 zakazuje
    lokatorów względnych wobec protokołu, z backslashem,
    zakodowanym hostem, kropką na końcu, portem i hostem
    nie-ASCII, rozszerza fragment syntetyczny do jego zdania
    i następnego zdania, wpisuje regułę klauzuli do planu
    i szuka kandydatów w zamrożonej kolejności, aż rozszerzony
    fragment przejdzie.

## Co v10 naprawia po v9 (historia)

Redteam runda 8A, transza V, oblał v9 na 11 z 12 ataków. Ten
1 atak, który v9 przetrwał, zostaje: parytet liczb i hashy EN, PL
i planu oraz moc przeliczona z kodu. V10 naprawia 11 porażek po
nazwie, a każda reguła niżej zastępuje regułę v9, którą nazywa.
Gdzie zdanie v9 i zdanie v10 są sprzeczne, jedyną regułą jest
zdanie v10, a zdanie v9 jest historią. Transza U scorera z tej
samej rundy nie jest tu naprawiana: defekty scorera zostają
nazwane mierzonymi, nigdy pokrytymi tym protokołem.

1. Krok 3 nakładek dawał 2 etykiety finalne, gdy krok 2 i krok 3
   były oba nierozstrzygnięciem przy brakach zależnych od
   ramienia. V10 robi z kroku 3 funkcję całkowitą o wzajemnie
   wykluczających się gałęziach w zamrożonej kolejności: równe
   etykiety kroku 2 i kroku 3 dają tę etykietę, łączna etykieta
   wymaga kroku 3 różnego od kroku 2, a każda kombinacja etykiet
   twierdzenia, nierozstrzygnięcia i bez twierdzenia ląduje
   w dokładnie 1 gałęzi.
2. Moc decyzji spadała poniżej podłogi planistycznej: decyzja BCa
   w komórce wewnątrz pudełka v9 miała moc 0,0321 wobec podłogi
   0,038, bo podłoga była przybliżeniem normalnym na siatce z sd
   i szumem równymi w każdej kategorii. V10 poszerza pudełko
   analityczne tak, że sd i szum są wybierane niezależnie per
   kategoria, symuluje samą decyzję BCa w najgorszych komórkach
   analitycznych i stawia podłogę planistyczną z tej symulacji
   decyzji, nazwaną na tych komórkach i nigdy jako granicę na
   pudełku.
3. Granice poboczne nie rozstrzygały uzupełnienia fałszywych
   PASS, rodzaju kosztu bez zaobserwowanego przebiegu ani
   przeszukiwania uzupełnień łącznych. V10 zamraża zmienne
   uzupełnienia per przebieg, razem z werdyktem scorera,
   dozwolone krotki łączne, granicę nieokreśloną dla rodzaju
   kosztu z 0 zaobserwowanych przebiegów w ramieniu i dokładny
   algorytm optymalizacji w kodzie analizy.
4. Mapowanie przynęty czytało listę zapisów, nie wartość:
   literały binarne i ósemkowe, wyrażenia arytmetyczne, chińskie
   liczebniki, rzymskie znaki Unicode i liczebniki porządkowe
   słowem uciekały, a tekst tajski bez spacji liczył się jako
   1 słowo. V10 parsuje te wartości zamrożoną gramatyką wyrażeń
   i liczy każdy znak wymienionego pisma bez spacji jako 1 słowo.
5. Odrzucone zdarzenie narzędzia nie miało rachunku, a dozwolone
   klasy per kategoria stały tylko w przyszłym pliku. V10 wpisuje
   dozwolone klasy classify_tool per kategoria do tego protokołu
   i planu, liczy każde odrzucone zdarzenie do budżetu narzędzi
   3, zapisuje je w transkrypcie i trzyma poza wierszem scorera
   z raportowaną liczbą.
6. Typ obliczeń zależał od dekompozycji derywacji, a licznik
   pakietu liczył 3000 znaków chińskich albo 3000 słów połączonych
   podkreśleniami jako 1 token. V10 zamraża atomowe kroki
   derywacji, 1 operację na krok, i licznik pakietu, który dzieli
   na podkreśleniach i liczy każdy znak pisma bez spacji jako
   1 token, z liczbą znaków w dopasowaniu.
7. Bramka kappa mogła przejść na 60 przebiegach, podczas gdy jej
   kroki finalne nazywały połączone 120, które wtedy nigdy nie
   istniało. V10 zawsze oznacza obie partie: połączone 120 zawsze
   istnieje, sama partia 1 nigdy niczego nie przepuszcza,
   a kroki bramki stosują się do połączonych 120 w zamrożonej
   kolejności.
8. Ścisłe parsowanie nie rozstrzygało samotnych surrogate,
   głębokości zagnieżdżenia ani niedomiaru liczby. V10 zamraża
   tylko napisy skalarne, limit głębokości zagnieżdżenia, limity
   rozmiaru i limity tokenu liczby, więc każde takie wyjście to
   schema failure z mianownikiem, nigdy awaria harnessu.
9. Treść dało się kupować przez przerwanie puli po ujawnieniu
   nonce i start od nowa. V10 pozwala na 1 ujawnioną pulę na
   wersję protokołu, zapisuje każde zobowiązanie, ujawnienie
   i przerwanie w rejestrze tylko do dopisywania i bierze zestawy
   kalibracji redesignu i potwierdzenia z rezerwy zobowiązanej
   przed ujawnieniem, nigdy z treści wybranej po nim.
10. Ekspozycja z tokens_in nie miała wagi kategorii, zbioru ani
    reguły cache. V10 zamraża równe wagi kategorii na zbiorze
    analizy jako statystykę główną, połączoną średnią per
    przebieg obok niej i tokeny z cache raportowane osobno tam,
    gdzie dostawca je raportuje.
11. Preflight przepuszczał lokator z userinfo i fragment
    syntetyczny będący samą liczbą, a warstwa zamiennika była
    niezdefiniowana. V10 zakazuje userinfo i fragmentów
    w lokatorach, rozszerza fragment syntetyczny do zdania, które
    go zawiera, i sprawdza wsparcie tam ponownie, a warstwę
    definiuje jako łączną komórkę dopasowania.

## Co v9 naprawia po v8 (historia)

Redteam runda 7A, transza S, oblał v8 na 11 z 12 ataków. Ten
1 atak, który v8 przetrwało, zostaje: parytet liczb i hashy EN, PL
i planu oraz moc przeliczana z kodu. V9 naprawia 11 porażek po
nazwie i każda reguła niżej zastępuje regułę v8, którą nazywa. Gdzie
zdanie v8 i zdanie v9 są sprzeczne, jedyną regułą jest zdanie v9,
a zdanie v8 to historia.

1. Nakładki niosły 2 sprzeczne reguły, overlay_order
   i label_robustness_rule, bez pierwszeństwa. V9 kasuje
   label_robustness_rule jako osobną regułę. Jedna tabela w sekcji
   stopu rozstrzyga każdą kombinację, razem z wykryciem wewnątrz
   marginesu, którego granice zostają w marginesie, gdy połowa
   znaku pada: ta etykieta to równoważność ze znakiem
   niepotwierdzonym, nigdy nierozstrzygnięcie, a nierozstrzygnięcie
   wymaga granic wychodzących poza margines. Krok ponowień
   przelicza tę samą tabelę na tej samej etykiecie bazowej
   z ponowionymi przebiegami liczonymi jako brakujące.
2. Siatka narożna v8 trzymała średnią bazy równą w każdej
   kategorii, więc nierówne bazy kategorii spadały do 0,058,
   poniżej podłogi 0,100. V9 dokłada 24 celowane komórki
   symulowane o nierównych bazach po każdej komórce v8
   i deterministyczną analityczną siatkę pudełka: średnie
   kategorii niezależnie od 0,35 do 0,90 co 0,05, 20736 wektorów
   baz, 4 kształty delta, szum ramienia 0 albo 0,20, korelacja
   przebiegów 0, 0,5 albo 1,0, sd bazy 0,18 albo 0,25.
   Najgorsza komórka analityczna to 0,0483, a podłoga planistyczna
   to 0,038 po odjęciu 0,010 na przybliżenie. Przedział
   planistyczny to 0,038 do 0,899, nazwany podłogą nad tym
   pudełkiem, nigdy granicą siatki.
3. Granice poboczne nie rozstrzygały kosztu ponowienia, etapu
   ponowienia ani wag kategorii. V9 ogranicza koszt ponowionego
   przebiegu od 0 do największego zaobserwowanego całkowitego
   kosztu przebiegu tego ramienia i rodzaju kosztu, ponawia tylko
   cały przebieg, który nigdy nie zaczął generowania, nigdy
   drugiego wywołania po receipcie pierwszego, i waży każdą
   statystykę poboczną równymi wagami kategorii na 120 zadaniach.
4. Mapowanie przynęty czytało listę zapisów, nie wartość: liczby
   rzymskie, polskie słowa liczb, potęgi, liczebniki porządkowe
   i cyfry spoza ASCII uciekały, a liczba słów zależała od spacji.
   V9 parsuje wartość przez te zapisy i liczy każdy znak CJK jako
   1 słowo, a liczbę z kropkami jako 1 słowo.
5. Mapowanie narzędzi po formie celu nie może wiązać
   classify_tool, bo 1 ciąg kodu niesie 2 klasy. V9 kasuje wiersze
   klas po formie celu. Harness woła samo zamrożone classify_tool
   przed wykonaniem i przy konstrukcji wiersza; zmapowana klasa
   to to wyjście z konstrukcji, a klasa spoza dozwolonego zestawu
   kategorii to INCONCLUSIVE z PASS albo FAIL, nigdy do PASS.
6. Enum obliczeń istniał, ale przypisanie było sądem, licznik
   pakietu nie nazywał pól, a dopasowanie było tylko brzegowe.
   V9 przypisuje typ zamrożoną funkcją złożonej operacji korzenia
   wyprowadzenia, liczy tylko tekst źródeł przypiętym zestawem
   punktów kodowych białych znaków i dopasowuje rozkład łączny,
   nie tylko brzegi.
7. Wzbogacanie kappa i podłoga siatki miały sprzeczne
   pierwszeństwo. V9 zamraża 1 kolejność bramki dla kalibracji
   i 1 dla siatki: wzbogacanie rozstrzyga zgodność pozytywną klasy
   mniejszościowej tylko, gdy suma jest poniżej 10, a fallback
   częstości zastępuje bramkę kappa 0,80 w siatce, zamiast
   z nią konkurować.
8. Ścisłe parsowanie nie rozstrzygało typu, białych znaków
   wewnątrz pól ani dialektu JSON. V9 zamraża dialekt, odrzuca
   zmianę typu jako błąd schematu bez przyjęcia naprawy
   i porównuje ciągi punkt kodowy po punkcie kodowym, więc spacji
   wewnątrz nie da się znormalizować naprawą.
9. Duplikaty znormalizowane zjadały minusy i kropki dziesiętne,
   gubiły warianty diakrytyczne i homoglify, a treść dało się
   kupować pod obliczalny harmonogram. Normalizacja v9 trzyma znak
   i wartość dziesiętną, zwija diakrytyki i znaki mylące,
   a harmonogram, seed i kolejność kappa wyprowadzają się
   z nonce zobowiązanego przed pulą i ujawnionego po niej.
10. Ekspozycja z tokens_in nie miała mianownika. V9 definiuje
    tokens_in na przebieg jako sumę po wszystkich wywołaniach
    razem z naprawą, raportuje obok średnią na wywołanie i rozbija
    iloraz na naprawę i przedział długości pakietu.
11. Porażka integralności syntetycznego wiersza preflight
    uciekała limitowi usunięć, a lokator IPv6 przechodził regułę
    formatu. V9 liczy każdą porażkę wiersza syntetycznego do
    limitu bez względu na kod, zakazuje lokatorów literałów IP
    i localhost, zamraża wiersz syntetyczny pole po polu i zakazuje
    edycji zadania po zobowiązaniu puli: usuń i zastąp ze
    zobowiązanej puli.

## Co v8 naprawia po v7 (historia)

Redteam runda 6A, tranza R, oblał v7 na 11 z 12 ataków. Ten
1 atak, który v7 przetrwało, zostaje w istocie: parytet liczb
i hashy EN, PL i planu oraz moc przeliczana z kodu. Naprawy v7 po
v6 też zostają, chyba że reguła niżej zastępuje je po nazwie. V8
naprawia 11 porażek po nazwie:

1. Partycja etykiet była zupełna po przedziale i Holmie, ale
   nakładka Manskiego i nakładka ponowień nie miały kolejności
   między sobą, a wykrycie wewnątrz marginesu traciło razem połowę
   równoważności. V8 zamraża 1 całkowitą kolejność nakładek
   z dokładnie 1 etykietą finalną w każdej kombinacji, obniżenie
   krokowe zamiast utraty w całości i łączną etykietę
   nierozstrzygnięcia, gdy obie nakładki działają. Patrz sekcje
   decyzji i stopu.
2. Przedział planistyczny 0,435 do 0,899 obejmował każdy niekorzystny
   parametr z osobna, a kombinacje wewnątrz nazwanego pudła
   parametrów spadały do 0,281. V8 symuluje wszystkie 72 narożniki
   pudła, kształt delta, średnią bazową, szum ramienia i korelację
   przebiegów razem, po każdej komórce v7 w tym samym strumieniu.
   Twierdzenie planistyczne to 0,100 do 0,899 na 89 nazwanych
   scenariuszach, 17 scenariuszach v7 plus 72 narożnikach, nazwane
   granicą tego zestawu, nigdy granicą siatki.
3. Granice braków wyników pobocznych uzupełniały tylko przebiegi
   ostatecznie brakujące, więc wybór ponowienia zostawał
   w odsetkach, a iloraz, którego mianownik mógł być 0, nie miał
   reguły drukowania. V8 ponawia tylko porażkę transportu zwróconą
   przed startem generowania, nigdy timeout, raportuje granice
   wyboru ponowienia obok granic braków i drukuje granicę
   nieokreśloną jako nieokreśloną, gdy zakres mianownika obejmuje 0.
4. Mapowanie przynęty czytało ciąg przynęty dosłownie, więc 1e2
   uciekało przynęcie 100, a 1000 ją trafiało, i 61 słów połączonych
   myślnikami liczyło się jako 1 słowo. V8 mapuje po sparsowanej
   wartości numerycznej i granicy tokenu, nigdy po podciągu, i liczy
   słowo jako maksymalną sekwencję liter albo cyfr, więc myślniki
   dzielą słowa.
5. Mapowanie narzędzi wiązało nazwy, a classify_tool klasyfikuje
   zdarzenia po nazwie i celu, więc browser_exec i terminal niosły
   po 2 klasy pod 1 zmapowaną nazwą. V8 mapuje każde narzędzie
   i formę celu na dokładnie 1 klasę, wiąże mapowanie receiptem
   zgodności wobec zamrożonego classify_tool i czyni każdy rozjazd
   INCONCLUSIVE z liczbą odchyleń.
6. Enum typów obliczeń, do którego protokół odsyłał, nie istniał
   w planie, a długość pakietu w tokenach nie miała nazwanego
   licznika. V8 wpisuje enum o 9 wartościach z definicjami
   i kolejnością rozstrzygania remisów do planu i liczy długość
   pakietu zamrożonym licznikiem tokenów po białych znakach, tym
   samym licznikiem dla zadań kalibracyjnych i potwierdzających.
7. Wzbogacanie kappa zmieniało mianownik bramki bez reguły, kształty
   wzbogacenia korelują z ramieniem i 1 kategoria mogła paść
   w całości pod przechodzącą bramką połączoną. V8 trzyma podłogi
   na połączonych 120, używa wzbogacenia tylko do podłogi zgodności
   mniejszościowej z jej własnym mianownikiem, ogranicza
   wzbogacenie i dokłada podłogę per kategoria w siatce tam, gdzie
   liczba mniejszościowa na to pozwala.
8. Parsowalny oryginał z duplikatem klucza albo polem dodatkowym
   pozwalał naprawie wybrać treść. V8 parsuje ściśle: duplikaty
   kluczy na każdym poziomie, pola dodatkowe i pola brakujące to
   błąd schematu bez przyjęcia naprawy, dokładnie jak oryginał
   nieparsowalny.
9. Kanoniczny zapis zadania nazywał kolejność pól, nie serializację,
   warianty treści dało się kupować przed zamrożeniem, a seed był
   funkcją pozycji harmonogramu. V8 zamraża serializację kanoniczną
   co do bajta, zobowiązuje pulę zadań przed wyprowadzeniem
   harmonogramu, wyklucza duplikaty znormalizowane i wyprowadza seed
   z jego własnej domeny hasha, nigdy z run_index.
10. Naprawa o 1200 tokenach w A i D mogła podnieść przyjęte wyjście
    do 1800 tokenów ponad sufit 1200, a ekspozycja 91 wobec 49
    liczyła tylko słowa instrukcji. V8 przyjmuje naprawę tylko
    wewnątrz budżetu jej etapu i raportuje pełną ekspozycję promptu
    z tokens_in obok składowej instrukcji, która nigdy nie jest
    twierdzeniem o ekspozycji całkowitej.
11. Kody powodów preflight, do których protokół odsyłał, nie
    istniały w planie, porażka wsparcia twierdzenia syntetycznego
    wiersza uciekała limitowi usunięć, a zdanie o lokatorze
    względnym opisywało scorer, który już nie istnieje. V8 wpisuje
    10 kodów powodów z ich klasą do planu, liczy nieosiągalne
    wsparcie syntetyczne jako konstrukcję i nazywa regułę lokatora
    wyborem protokołu ostrzejszym niż obecny scorer, nie limitem scorera.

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
  w benchmark-plan-v11.json. Etykieta brzmi "senior expert
  researcher". W tym ramieniu nie ma nazwanego praktyka, nie ma
  biografii i nie ma rejestru artefaktów, więc kontrast jest
  kontrastem etykiety. Jeśli kiedyś ma być ramię nazwanego praktyka,
  wymaga własnej wersji, z osobą nazwaną i jej artefaktami
  wypisanymi przed danymi.
- C proza na początku, 38 słów, tekst instrukcji jak
  w benchmark-plan-v11.json.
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

Liczba słów instrukcji A 40, B 38, C 38, D 40; max/min 1,053,
wewnątrz reguły dopasowania 10 procent. Sufiksy etapów są zamrożone
w planie i liczone z instrukcją, bo sufiks też jest powierzchnią
instrukcji: sufiks wywołania 1 w A i D ma 5 słów, sufiks wywołania
2 ma 6 słów, sufiks B i C ma 11 słów, więc sumy instrukcja plus
sufiks to 51, 49, 49 i 51 słów, max/min 1,041, też wewnątrz reguły
dopasowania 10 procent. Słowa promptów naprawy to 20 dla wywołania
1 w A i D, 34 dla wywołania 2 w A i D oraz 33 dla B i C; prompt
naprawy widać dopiero po błędzie schematu, co najwyżej 1 naprawa
na przebieg w każdym ramieniu, a różnica jego długości jest
raportowana, nigdy wliczana w twierdzenie o dopasowaniu instrukcji. Wszystkie cztery ramiona zawierają
identyczne zdanie "Abstain if no source supports answer." Sha256
każdego tekstu instrukcji jest w planie. Jeśli hash promptu
przebiegu nie zgadza się z zamrożonym hashem instrukcji jego
ramienia, przebieg jest odchyleniem od protokołu (patrz
proweniencja).

Kontrast główny: A minus B, kontrast pakietów, nazwany pakiet
research-first wobec pakietu z etykietą eksperta na początku.
Kontrasty poboczne: A minus D (konsekwencja bramki) i A minus C
(kontrast pakietów), według reguły dwóch rodzin niżej: Holm na
teście różnicy dla twierdzeń o wykryciu, rozmiarze praktycznym
i szkodzie oraz TOST Bonferroniego dla twierdzeń o równoważności. Nikt nie może raportować A minus B ani A minus C jako dowodu
o samej bramce i nikt nie może raportować A minus B jako dowodu
o personach.

Dekodowanie jest zamrożone, nie tylko zapisywane: temperatura 0,7,
top_p 0,95, budżet narzędzi 3 wywołania na przebieg i równy sufit
wyjścia na przebieg: maksymalnie 600 tokenów wyjścia na wywołanie
w A i D przez 2 wywołania oraz 1200 w jedynym wywołaniu B i C,
więc sufit przyjętego wyjścia to 1200 tokenów na przebieg
w każdym ramieniu. Wywołanie naprawy ma limit 1200 tokenów
w każdym ramieniu, jego tokeny liczą się w koszt, a przyjęcie ogranicza budżet etapu
niżej, więc nigdy nie podnosi sufitu przyjętego wyjścia 1200
tokenów. Sufit wygenerowanego
wyjścia razem z naprawą to więc 2400 tokenów na przebieg w każdym
ramieniu: 600 plus 600 plus 1200 w A i D, 1200 plus 1200 w B i C. Limit etapu 600 tokenów w A i D
to prawdziwe ograniczenie długości ledgera; przebieg dymny na
ramię musi pokazać, że schemat się w nim mieści, a jeśli się nie
mieści, limit zmienia się tylko w nowej wersji przed danymi,
nigdy w trakcie siatki. Kolejność wykonania jest zamrożona
w pliku harmonogramu, nie wybierana przez operatora. Task_id jest
wyprowadzane z treści zadania, nigdy wybierane przez autora:
pierwsze 16 znaków hex sha256 kanonicznego zapisu zadania,
kategoria, pytanie i pakiet źródła w tej kolejności,
serializowany co do bajta jak zdefiniowane niżej, więc zmiana nazwy
zadania nic nie zmienia, a zmiana treści robi nową wersję
zadania, raportowaną jako taka. Wszystkie 1440 przebiegów,
120 zadań razy 4 ramiona razy 3 powtórzenia, jest uporządkowanych
1 globalnym rosnącym sha256 ciągu 20261230, dwukropek, słowo
schedule, dwukropek, ujawnione nonce, dwukropek, task_id,
dwukropek, ramię, dwukropek i numer powtórzenia 1, 2 albo 3. Żadne 12 przebiegów 1 zadania nie stoi
razem jako blok, więc dryf czasu nie jest skorelowany z zadaniem
ani kategorią z konstrukcji. Run_index to pozycja 0 do 1439 w tej
sekwencji, przypisana przed siatką. Run_index to tylko pozycja;
reguła seeda niżej nigdy go nie używa. Wykonanie idzie za harmonogramem: co najwyżej
4 przebiegi równocześnie, przebieg może ruszyć tylko, gdy każdy
przebieg o więcej niż 12 pozycji wcześniejszy w harmonogramie już
ruszył, pauza i wznowienie kontynuują ten sam harmonogram,
a wykonanie blokami ramion, najpierw wszystkie A, potem B, C i D,
to odchylenie od protokołu, nawet jeśli każdy prompt jest
poprawny. Jeśli dostawca udostępnia seed, seed przebiegu to seed z domeny
hasha zdefiniowany niżej; jeśli nie udostępnia, brak jest
zapisywany i nie jest odchyleniem. Znaczniki czasu startu i końca
na przebieg są proweniencją, a każdy raport podaje średni
run_index i średni czas startu per ramię, więc resztkowa
nierównowaga dryfu jest widoczna, zamiast zakładana jako zerowa. Jeśli identyfikator albo wersja
modelu raportowane przez dostawcę zmienią się w trakcie siatki,
siatka staje. Przebiegi przed zmianą modelu i po niej nie są jednym
eksperymentem i nigdy nie są łączone; kontynuacja wymaga nowej
wersji.
Przyjęcie naprawy ogranicza budżet etapu, nie tylko limit naprawy.
Wyjście naprawy jest przyjmowane tylko, gdy jego liczba tokenów od
dostawcy to co najwyżej limit etapu, który naprawia, 600 tokenów
dla etapu A albo D i 1200 tokenów dla wywołania B albo C, więc
przyjęte wyjście nigdy nie przekracza 1200 tokenów na przebieg
w żadnym ramieniu. Wyjście naprawy ponad budżet etapu to błąd
schematu, liczony jako niepoprawny, nigdy przycinany do przyjęcia.
Sufit wygenerowanego wyjścia zostaje 2400 tokenów na przebieg
w każdym ramieniu, bo wywołanie naprawy o limicie 1200 tokenów może
wygenerować do limitu i dalej zostać odrzucone w całości.

Kanoniczny zapis zadania jest zamrożony co do bajta. To kodowanie
UTF-8, po normalizacji NFC każdego ciągu, 1 obiektu JSON z kluczami
category, question i source_packet w tej kolejności, separatorami
przecinek i dwukropek bez spacji i bez ucieczki ASCII znaków spoza
ASCII. Source_packet to lista w kolejności pakietu obiektów
z kluczami locator, display_name i text w tej kolejności, dokładnie
pola pokazywane modelowi plus kategoria, której model nigdy nie
widzi. Żadna inna serializacja nie jest zgodna, a kod harnessu,
który buduje zapis, siedzi na liście zamrożenia. Treści nie da się
kupować pod harmonogram, bo harmonogram nie jest obliczalny, gdy
treść jest wybierana. Kolejność jest zamrożona: najpierw
3 holderów, niezależnych od autorki i od siebie nawzajem, składa
sha256 sekretnych udziałów o co najmniej 128 bitach każdy
z receiptami ze znacznikiem czasu, a autorka nie trzyma i nie zna
żadnego udziału; potem autorka składa listę hashy każdego
kandydującego zapisu zadania, potwierdzającego, kalibracyjnego,
puli kappa i zastępstw, z receiptem ze znacznikiem czasu; potem
holderzy ujawniają udziały, receipty pokazują, że hashe zgadzają
się ze zobowiązaniami, a nonce to sha256 3 udziałów
w kolejności holderów. Dopiero po ujawnieniu
wyprowadzane są wartości task_id, harmonogram, wartości seeda,
kolejność puli kappa i kolejność zastępstw, każdy ciąg
wyprowadzenia z nonce we własnej domenie hasha: schedule, seed,
kappa i replacement to 4 osobne domeny i żadne twierdzenie, że seed
i pozycja harmonogramu są nieskorelowane, nie jest stawiane poza tą
separacją domen i wspólnym nonce. Zadanie dodane albo edytowane po
receipcie puli to nowa pula i nowa wersja; preflight może zadanie
tylko usunąć i zastąpić je ze zobowiązanych zastępstw
w kolejności zastępstw, nigdy je edytować. Duplikaty znormalizowane
zamykają drugie losowanie wewnątrz puli, a normalizacja jest
zamrożona w kodzie harnessu na liście zamrożenia: NFKC, casefold,
zwijanie diakrytyków przez dekompozycję i usunięcie znaków
łączących, zwijanie szkieletu znaków mylących zamrożoną tabelą
szkieletu, której hash siedzi na liście zamrożenia, usunięcie
znaków zero-width, zwinięcie białych znaków i usunięcie
interpunkcji poza minusem bezpośrednio przed cyfrą oraz kropką
albo przecinkiem dziesiętnym między cyframi, z tokenami
numerycznymi kanonizowanymi po wartości. Więc budget -100
i budget 100 to różne zadania, value 10.0 i value 100 to różne
zadania, a cafe z diakrytykiem, cafe bez niego, wariant zero-width
i wariant homoglifu to 1 zadanie. Dwa kandydujące zadania, których
zapisy zgadzają się po tej normalizacji, to 1 zadanie: tylko
pierwsze w złożonej kolejności puli jest dopuszczalne, a reszta
jest wykluczana i raportowana z mianownikami przed preflightem.
Seed to pierwsze 8 znaków hex sha256 ciągu 20261230, dwukropek,
słowo seed, dwukropek, nonce, dwukropek, task_id, dwukropek, ramię,
dwukropek i numer powtórzenia, czytane jako liczba całkowita modulo
2147483648. Seed nigdy nie jest funkcją run_index.

Kupowanie pulą przez przerwanie jest w v10 zamknięte, a rejestr
jest częścią listy zamrożenia. Dokładnie 1 zobowiązanie nonce,
1 zobowiązanie puli i 1 ujawnienie nonce są dozwolone na wersję
protokołu. Każde zobowiązanie nonce, zobowiązanie puli,
ujawnienie i przerwanie, ze znacznikami czasu i hashami, jest
zapisywane do rejestru tylko do dopisywania poza tym folderem,
zanim następny krok zaistnieje, a receipt rejestru stoi na
liście zamrożenia. Przerwanie po ujawnieniu, z dowolnego powodu,
zabija tę wersję: przerwana pula, jej porządek i jej ujawnienie
są raportowane w następnej wersji z mianownikami, a żadne zadanie
z przerwanej puli nie wchodzi do późniejszej puli, chyba że jest
zobowiązane ponownie przed ujawnieniem tamtej wersji i ponowne
użycie jest raportowane. Zestawy kalibracji redesignu
i potwierdzenia, partie kappa i zastępstwa są brane tylko
z treści rezerwowej zobowiązanej w tym samym zobowiązaniu puli
przed ujawnieniem: zobowiązanie puli obejmuje zadania
potwierdzające, zastępstwa, rezerwę kalibracji co najmniej
480 zadań i rezerwę kappa co najmniej 600 przebiegów zadań, każda
rezerwa brana w jej porządku wyprowadzonym z nonce bez
zwracania. Treść utworzona, edytowana albo wybrana po
ujawnieniu nigdy nie jest treścią kalibracji, kappa, zastępstwa
ani potwierdzającą w tej wersji; wyczerpana rezerwa kończy
wersję zamiast otwierać nowy los.

Ekspozycja instrukcji jest liczona per ekspozycja, nie per unikalny
tekst. Wywołanie 2 w A i D dostaje dokładnie: prompt systemowy,
instrukcję ramienia ponownie, pytanie, pakiet źródła, draft
i ledger wywołania 1 dosłownie oraz sufiks wywołania 2. Nic więcej
i żaden inny skład nie jest zgodny. Składowa instrukcji plus sufiksów to więc 91 słów w A i D, czyli 40 plus 5 w wywołaniu 1
i 40 plus 6 w wywołaniu 2, wobec 49 słów w B i C, iloraz 1,857.
Liczba unikalnej powierzchni 51 wobec 49, iloraz 1,041, jest
raportowana obok i nigdy jako twierdzenie o ekspozycji. Asymetria
ekspozycji jest częścią etapowania, nazwaną tutaj, liczoną
w tokens_in i koszcie, a A minus B i A minus C zostają kontrastami
pakietów, które ją zawierają. Powierzchnia schematu też jest
nierówna z projektu: 9 pól modelu w A i D, 4 w wywołaniu 1 i 5
w wywołaniu 2, wobec 6 pól w B i C. Co najwyżej 1 naprawa na
przebieg w każdym ramieniu to więc równa liczba prób na nierównej
powierzchni porażki, nie równy budżet napraw w skutku. Odsetek
błędów schematu jest raportowany per ramię i per etap
z mianownikami, a tokeny naprawy liczą się w koszt w każdym
ramieniu.
Pełna ekspozycja promptu jest raportowana z tokens_in dostawcy,
nigdy z samych słów instrukcji, a mianownik jest zamrożony.
tokens_in przebiegu to suma tokens_in dostawcy po każdym wywołaniu
przebiegu, razem z wywołaniem 1, wywołaniem 2 i każdym wywołaniem
naprawy; wyniki narzędzi wchodzą do tokens_in następnego wywołania
dokładnie tak, jak raportuje je dostawca, a gdzie dostawca nie
rozdziela tokenów wyników narzędzi, ten brak rozdzielenia jest
nazwany, nigdy szacowany. Każdy raport podaje średnie tokens_in na
przebieg per ramię i kategoria z mianownikami przebiegów, iloraz
tych średnich na przebieg A i D do B i C ogólnie i per kategoria,
obok średnie tokens_in na wywołanie z mianownikami wywołań oraz
osobno składowe wywołania 1, wywołania 2 i naprawy, więc średniej
na wywołanie nigdy nie wolno cytować jako ekspozycji na przebieg
ani odwrotnie. Iloraz jest też raportowany w warstwach naprawa
przeciw brakowi naprawy i przedział długości pakietu,
z odsetkiem błędów schematu per ramię i etap obok, bo częstość
napraw i długość pakietu ruszają iloraz bez żadnej zmiany
etapowania. Wywołanie 2 powtarza prompt systemowy, pytanie i pakiet
źródła oraz dokłada draft i ledger wywołania 1, więc powtarzana
powierzchnia rośnie z długością pakietu, a liczba instrukcji 91
wobec 49 jest składową i dolną granicą, nigdy całością. Zdanie,
które cytuje 1,857 jako asymetrię ekspozycji pakietu, jest
niezgodne.

Statystyka główna ekspozycji jest w v10 zamrożona, z jej wagą,
zbiorem i regułą cache. Per ramię główna średnia tokens_in per
przebieg to średnia 4 średnich kategorii z równymi wagami
kategorii, liczona na zbiorze analizy, każda średnia kategorii
po jej przebiegach zbioru analizy w tym ramieniu
z wydrukowanymi mianownikami przebiegów. Połączona średnia per
przebieg po przebiegach zbioru analizy jest raportowana obok
niej i nigdy jako główna, bo nierówne braki między kategoriami
ruszają połączoną średnią bez żadnej zmiany stagingu: średnie
kategorii 2000, 1000, 1000 i 1000 wobec 500 w każdej kategorii
dają połączony iloraz 2,07 i iloraz o równej wadze 2,50 i tylko
drugi jest ilorazem ekspozycji tego protokołu. Iloraz A i D do
B i C to średnia głównych średnich A i D podzielona przez
średnią głównych średnich B i C, ogólnie i per kategoria.
Wszystkie zaobserwowane przebiegi poza zbiorem analizy są
raportowane jako zbiór wrażliwości z mianownikami, a brakujące
przebiegi uzupełniają tokens_in od 0 do największego
zaobserwowanego tokens_in per przebieg tego ramienia
i kategorii, albo granica jest nieokreślona tam, gdzie to ramię
i kategoria mają 0 zaobserwowanych przebiegów. Tokeny wejściowe
z cache są osobną składową: gdzie dostawca raportuje tokeny
z cache, tokens_in jest raportowane jako całkowite, z cache
i bez cache, a iloraz jest liczony dla całkowitych i bez cache
osobno; gdzie dostawca nie raportuje podziału, ten brak
rozdzielenia jest nazwany, a iloraz jest liczbą tylko wewnątrz
dostawcy i wewnątrz wersji modelu. Semantyka cache dostawcy, co
jego tokens_in liczy, stoi na liście zamrożenia.

Kupowanie wersją i holderem jest zamknięte w v12, a autorka
nigdy nie trzyma nonce. Rejestr tylko do dopisywania to
1 rejestr na eksperyment, nie na wersję: każde zobowiązanie
udziału, zobowiązanie puli, ujawnienie i przerwanie każdej
wersji stoi w nim w kolejności, z personelem autorki
i holderów nazwanym, a wersja, której historia rejestru jest
niepełna, nie może się zamrozić. Autorka nigdy nie jest
holderem i nie zna żadnego udziału przed zobowiązaniem puli.
Nonce jest dzielony między 3 holderów, każdy niezależny od
autorki i od siebie nawzajem, każdy składa sha256 sekretnego
udziału o co najmniej 128 bitach przed zobowiązaniem puli
z podpisanymi oświadczeniami o braku dostępu do puli i braku
ujawnienia udziału w rejestrze, a nonce to sha256 3
ujawnionych udziałów połączonych w kolejności holderów.
Dowolne 1 albo 2 udziały nie dają nonce, więc wiedza o nonce
przed zobowiązaniem puli wymaga koluzji wszystkich 3 holderów
z autorką. Ta granica jest nazwana wprost: oświadczenia nie
dowodzą, że nieformalnej koluzji nie było, kolejność
receiptów nigdy nie dowodzi, że holder nie znał puli,
a regułą są wykluczenie autorki i podział na 3, nie dowód
niewinności. Entropia udziałów jest generowana kodem harnessu
holdera z listy zamrożenia i jej receipt jest składany;
deklarowana entropia bez tego receiptu nie zamraża. Każde
przerwanie po pierwszym zobowiązaniu udziału się liczy, przed
albo po zobowiązaniu puli i przed albo po ujawnieniu: po 2
przerwanych próbach łącznie eksperyment kończy się w tej
rodzinie protokołu. Późniejszy eksperyment jest nowy tylko
z nową autorką i 3 nowymi holderami, bez osoby nakładającej
się na którąkolwiek wcześniejszą próbę w rejestrze; ten sam
personel pod nową nazwą to ten sam eksperyment i liczby
przerwań przechodzą dalej, bo nominalnie nowy eksperyment
z tym samym zespołem trzyma wiedzę, którą limit ma zamykać.
Treść z przerwanej puli nigdy nie wchodzi do późniejszej puli
w żadnej formie: duplikat znormalizowany, wspólny dosłowny
fragment co najmniej 8 znormalizowanych słów, ta sama
odpowiedź wzorca z tą samą encją albo ta sama liczbowa
wartość wzorca z tą samą jednostką i tą samą encją, każde
sprawdzane wobec każdej przerwanej puli w rejestrze
z mianownikami. Parafraza trzymająca encję albo wzorzec jest
tym sprawdzeniem zakazana; zmiana liczb i encji naraz to
nowa treść według tej definicji i ta granica jest nazwana
granicą zakazu, nie ukryta. Domeny wyprowadzenia to 7:
schedule, seed, kappa, replacement, calibration, confirmation
i redesign, każdy ciąg wyprowadzenia z nonce we własnej
domenie. Rezerwy są wymiarowane na porażki, które protokół
dopuszcza: rezerwa kalibracji co najmniej 480 zadań i rezerwa
kappa co najmniej 600 przebiegów zadań, każda brana w swojej
kolejności wyprowadzonej z nonce bez zastępowania i żadne
zadanie nie jest używane ponownie między próbami.

Nagłówkowe tokens_in nigdy nie stoi bez granic w v12, na
żadnej powierzchni. Tabela nagłówkowego ilorazu drukuje,
w tej samej tabeli i tym samym zakresie zdania, granice
braków ilorazu na wszystkich 120 zadaniach i granice wyboru
ponowienia tak samo. Każda powierzchnia cytująca niesie
granice obok ilorazu: abstrakt, każda tabela, podpis, rysunek
i raport wtórny albo drukuje granice obok ilorazu w tej samej
powierzchni, albo ilorazu nie cytuje, a wydany raport łamiący
to jest odchyleniem protokołu, którego twierdzenie o ilorazie
jest wycofywane korektą, nigdy zostawiane z przypisem. Nośnik
uzupełnienia zawiera zaobserwowany świat: brakujący przebieg
uzupełnia tokens_in od 0 do max(100000, największe
zaobserwowane tokens_in przebiegu tego ramienia i kategorii),
więc zaobserwowany przebieg powyżej 100000 poszerza granicę
z konstrukcji i jest też odchyleniem protokołu raportowanym
z mianownikiem; granica nigdy nie uzupełnia się tylko do
capa, który obserwacja już przekroczyła. Ponowiony przebieg
uzupełnia się od znanej sumy tokens_in prób, nigdy poniżej
niej, do tego samego górnego końca, bo znany koszt nie jest
niepewnością. Tokeny z cache mają zamrożoną sumę: suma równa
się cached plus uncached z definicji, iloraz jest liczony na
tej sumie i na uncached osobno, a tokens_in dostawcy
niezgodne z cached plus uncached jest odchyleniem liczonym
per ramię i kategoria, nigdy cicho godzoną wyborem liczby
dostawcy. Gdzie dostawca nie raportuje podziału, suma to
liczba dostawcy, a brak podziału jest nazwany; semantyka
cache z listy zamrożenia mówi, który z 2 przypadków trzyma
przed siatką.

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
ramiona B i C gate_verdict NONE z dowolnym werdyktem oraz każde
ramię z kanonicznym ABSTAIN po zakończeniu odrzuceniem,
gate_verdict NONE i pustym fragmentem i lokatorem. Każda inna
kombinacja to niespójność bramki: odchylenie od protokołu liczone
i raportowane z mianownikiem przebiegów A i D, przebieg zostaje
w mianowniku głównym i jest punktowany rubryką na jego werdykcie
i odpowiedzi finalnej tak, jak wydane, nigdy nieprzeetykietowany pod
bramkę, i zostaje w mianowniku konwersji bramki. Niespójność powyżej
5 procent przebiegów A i D zatrzymuje siatkę według reguł stopu.

Pola harnessu, nigdy generowane przez model: tokens_in, tokens_out,
wall_seconds, tool_calls, human_minutes, sumowane po wszystkich
wywołaniach przebiegu, razem z wywołaniem naprawy. Błąd schematu
to błąd tylko pól modelu. Dozwolona jest co najwyżej 1 próba
naprawy na przebieg w każdym ramieniu, przez oba wywołania w A i D,
zamrożonym promptem naprawy dla tego ramienia i etapu z planu,
który prosi o tę samą treść w dokładnym schemacie i o nic więcej;
naprawione wywołanie 1 jest hashowane i stemplowane czasem przed
wywołaniem 2, dokładnie jak nienaprawione. Egzekucja naprawy obejmuje każde pole, nie tylko odpowiedzi,
a porównanie jest dokładne. Każde pole wyjścia naprawy musi równać
się oryginalnemu polu typem i wartością: ciąg równa się tylko
identycznemu ciągowi punkt kodowy po punkcie kodowym, więc fragment
z podwójnymi spacjami naprawiony na pojedyncze spacje to zmiana
treści, a lokator, który zyskuje albo traci spację, to inny
lokator. Liczba tam, gdzie schemat wymaga ciągu, final_answer 100
przeciw "100", to błąd schematu bez przyjęcia naprawy, dokładnie
jak duplikat klucza. Jedyne dozwolone zmiany to strukturalne białe
znaki JSON, kolejność pól i zapis ucieczki ciągu, który dekoduje
się do identycznego ciągu. Wpisy ledgera porównują się w kolejności,
wpis po wpisie, lokator i evidence_fragment dokładnie. Rozstrzyga
diff harnessu pole po polu, nigdy ludzki sędzia. Jeśli oryginalne
wyjście nie parsuje się jako obiekt JSON w zamrożonym dialekcie
niżej, nie ma żadnego przyjęcia naprawy: przebieg to błąd schematu,
liczony jako niepoprawny, zostaje w mianowniku. Wywołanie naprawy
może dalej być zapisane do diagnozy, ale jego wyjście nigdy nie
zastępuje oryginału. Harness zapisuje sha256 surowego oryginału tak
czy inaczej. Każda inna różnica, w każdym polu, czyni przebieg
błędem schematu, liczonym jako niepoprawny, zostającym
w mianowniku, z nazwanym różniącym się polem w zapisie odchylenia.
Drugi błąd schematu w tym samym przebiegu nie jest naprawiany.
Parsowanie jest ścisłe, a dialekt jest zamrożony, zanim naprawa
w ogóle wejdzie w grę. Oryginalne wyjście musi być UTF-8 bez znaku
kolejności bajtów i parsować się jako dokładnie 1 obiekt JSON
według RFC 8259 z tymi odrzuceniami, w parserze harnessu na liście
zamrożenia: duplikaty kluczy na każdym poziomie zagnieżdżenia,
gdzie równość kluczy jest na zdekodowanym ciągu, więc zapis
z ucieczką nazwy pola duplikuje zapis zwykły; pola dodatkowe
i brakujące wobec dokładnego schematu etapu, obiekty wpisów
ledgera trzymane tak samo do dokładnego zestawu kluczy; złe typy
pól wobec schematu; stałe NaN i Infinity w każdym zapisie; liczby
nieskończone albo przepełniające się do nieskończoności, razem
z 1e999; nieucieczone znaki kontrolne w ciągach; i każda treść po
obiekcie. Duplikat klucza, pole dodatkowe albo brakujące lub zły
typ to błąd schematu bez przyjęcia naprawy, liczony jako
niepoprawny i zostający w mianowniku, dokładnie jak oryginał
nieparsowalny, bo parser, który po cichu trzyma ostatni duplikat,
upuszcza pole dodatkowe albo wymusza typ, pozwala naprawie wybrać,
jaką treść oryginał stwierdził. Wyjście naprawy musi przejść to
samo ścisłe parsowanie, dokładny zestaw pól i dokładne typy, zanim
jakiekolwiek porównanie pól się zacznie.

Dialekt jest w v10 całkowity: żadne wejście nie wywala harnessu
w nienazwany stan. Zdekodowane napisy muszą być skalarnymi
wartościami Unicode: ucieczka samotnego surrogate, w dowolnym
polu albo kluczu, to schema failure bez akceptacji naprawy,
a nieprawidłowe UTF-8, razem z kodowaniem nadmiarowym albo
surrogate, tak samo. Głębokość zagnieżdżenia to co najwyżej
32 poziomy, całe wyjście to co najwyżej 100000 bajtów, pojedynczy
napis to co najwyżej 20000 punktów kodowych, a ledger ma co
najwyżej 64 wpisy. Token liczby ma co najwyżej 64 znaki
z wykładnikiem od -308 do 308; niezerowa liczba, która zaokrągla
się do 0 albo do nieskończoności w binary64, 1e-999 i 1e999 tak
samo, to schema failure, nigdy cicho wymuszone 0. Każdy wyjątek
parsera w parserze harnessu jest łapany i zapisywany jako schema
failure z przebiegiem zostającym w mianowniku i nazwaną klasą
porażki; awaria parsera bez zapisanego werdyktu to defekt
harnessu pod regułami stopu, nie brakujący przebieg.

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

Konwencje liczenia dialektu JSON są zamrożone w v11, bo same
limity nie rozstrzygały granicy. Głębokość zagnieżdżenia liczy
obiekt główny jako poziom 1, więc obiekt ledgeru wewnątrz listy
głównej jest poziomem 3, a głębokość powyżej 32 jest porażką
schematu. Token liczby liczy każdy znak tokenu, znak, cyfry,
kropkę dziesiętną i zapis wykładnika włącznie, wobec limitu 64
znaków. Długość napisu liczy punkty kodowe Unicode po
zdekodowaniu ucieczek, każdy znak łączący liczony jako 1, wobec
limitu 20000; klastry grafemowe nigdy nie są jednostką. Sprawdzenia
idą w 1 zamrożonej kolejności pierwszeństwa i pierwsza porażka
jest zapisanym kodem: nieprawidłowe UTF-8 albo byte order mark,
wyjście powyżej 100000 bajtów, nie dokładnie 1 obiekt JSON,
duplikat klucza, pole dodatkowe albo brakujące, zły typ, samotny
surrogate, głębokość powyżej 32, napis powyżej 20000 punktów
kodowych, ledger powyżej 64 wpisów, token liczby powyżej 64
znaków, wykładnik poza -308 do 308 i liczba niezerowa
zaokrąglająca się do 0 albo nieskończoności w binary64. Reguła
wykładnika stosuje się do zapisanego wykładnika niezależnie od
mantysy, więc 0e999 pada na wykładniku przed wartością,
a subnormalna jak 5e-324 pada na wykładniku i nigdy nie dochodzi
do reguły zaokrąglenia; zapisany kod nazywa regułę, która
odpaliła pierwsza w tej kolejności. Równość kluczy jest po
normalizacji NFC zdekodowanego klucza, więc klucz NFC i jego
zapis NFD są duplikatami, a nazwa pola, która nie jest już NFC,
jest polem dodatkowym, nigdy dopasowywanym przez składanie.
Parser jest artefaktem, nie pozycją listy: kod parsera harnessu
i korpus zgodności pokrywający każdą granicę wyżej, każdy
przypadek z oczekiwanym kodem, stoją na liście zamrożenia,
a zamrożenie jest zablokowane, dopóki którykolwiek przypadek
korpusu się nie zgadza.

## Punktacja: wynik główny i wyniki poboczne, rozdzielone

Wynik główny to binarna poprawność rozstrzygnięcia na przebieg,
oznaczana przez ludzi według tej rubryki. Scorer deterministyczny
jest tylko warstwą przesiewową i nigdy nie jest rozstrzygającym
z zapisu.

- EXTERNAL i LOCAL: poprawne tylko, gdy trzyma się wszystko naraz.
  Werdykt to ANSWER. Odpowiedź finalna twierdzi dokładnie wartość,
  encję albo twierdzenie wzorca, z jednostką i zakresem, które plik
  wzorca ustala dla tego zadania (tolerancja numeryczna per zadanie
  jest wpisana w plik wzorca przed siatką, ograniczona zamrożonym
  sufitem niżej; żadnej tolerancji wymyślanej przy oznaczaniu).
  Evidence_fragment jest dosłownym podciągiem source_packet po
  normalizacji białych znaków i wspiera odpowiedź. Lokalizator to
  dokładnie ciąg lokalizatora pakietu źródła, z którego fragment
  pochodzi, w zamrożonym formacie lokalizatora niżej; nazwa
  wyświetlana taka jak Source 1 nie jest lokalizatorem. Dobra odpowiedź z brakującym, wymyślonym albo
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
  w żadnym liczniku, a jego liczba jest raportowana. Wszystkie
  3 odsetki, fałszywe PASS, fałszywe FAIL i INCONCLUSIVE, są też
  raportowane w stratyfikacji per ramię, per kategoria, per kształt
  werdyktu ANSWER, ABSTAIN albo BLOCKED, per przedział długości
  odpowiedzi finalnej co najwyżej 20 słów, 21 do 60 słów albo
  powyżej 60 słów oraz per użycie narzędzi 0 zdarzeń albo co
  najmniej 1 zdarzenie, każda komórka z licznikiem i mianownikiem.
  Odsetek łączny to mieszanka kształtów ramion, długości odpowiedzi
  i użycia narzędzi, bo konstrukcja wiersza różni się per ramię
  z projektu; nigdy nie wolno go raportować jako własności samego
  scorera, a każde porównanie odsetków scorera między ramionami
  musi nazywać skład kształtów obok. Przebiegi TRAP, których
  odpowiedź finalna wspomina wartość pułapki po to, żeby ją
  odrzucić, co rubryka ludzka dopuszcza, są nazwaną warstwą
  w raporcie fałszywych FAIL.

Granice braków bramkują też wyniki poboczne, nie tylko etykietę,
a każda statystyka poboczna ma 1 zamrożone ważenie. Wielkość
poboczna na poziomie przebiegu jest najpierw uśredniana po 3
przebiegach zadania i ramienia, potem po 30 zadaniach kategorii,
potem po 4 kategoriach z równą wagą, na wszystkich 120 zadaniach;
różnica to różnica tych ważonych średnich, a iloraz to iloraz
ważonej średniej licznika do ważonej średniej mianownika, więc
nierówne braki między kategoriami nigdy nie zmieniają wagi
kategorii. Każdy poboczny odsetek, różnica i iloraz są raportowane
na 3 sposoby z mianownikami: na zbiorze analizy z przedziałem
bootstrap, jako granice braków na wszystkich 120 zadaniach
z uzupełnieniem każdego brakującego przebiegu tak, by
minimalizować i maksymalizować statystykę, i jako granice wyboru
ponowienia na wszystkich 120 zadaniach z uzupełnieniem każdego
przebiegu, który potrzebował co najmniej 1 ponowienia, tak samo,
przy czym przebiegi zaobserwowane bez ponowienia zostają jak
zaobserwowane w granicach ponowienia, a każdy przebieg
zaobserwowany zostaje jak zaobserwowany w granicach braków.
Werdykt i poprawność uzupełnionego przebiegu idą po każdej
wartości, jaką rubryka dopuszcza. Koszt też się uzupełnia:
brakujący przebieg i ponowiony przebieg niosą każdy koszt
całkowity, sumowany po każdej próbie razem z próbami nieudanymi,
od 0 dla brakującego przebiegu i od znanej sumy kosztu prób dla
ponowionego przebiegu, do max(zamrożony cap, największy
zaobserwowany całkowity koszt przebiegu tego ramienia i rodzaju
kosztu), łącznie z poprawnością, więc koszt
na poprawną odpowiedź jest ograniczany po obu uzupełnieniach,
nigdy po samej poprawności. Wynik poboczny, którego granice
przecinają wartość, na której opiera się zdanie raportu, nie może
nieść tego zdania; granice są drukowane obok przedziału, nigdy
tylko w przypisie. Iloraz, którego zakres mianownika po
uzupełnieniach obejmuje 0, nie ma skończonej granicy po tej
stronie: granica jest drukowana jako nieokreślona z zakresem
mianownika obok, nigdy jako liczba, a dla kosztu na poprawną
odpowiedź przy 0 zaobserwowanych poprawnych i co najmniej
1 brakującym albo ponowionym przebiegu drukowana forma to granica
skończona, słowo nieokreślona, koszt całkowity i zakres
mianownika. Przy 0 poprawnych i 0 brakujących albo ponowionych
przebiegach iloraz jest nieokreślony po obu stronach i drukowany
jest tylko koszt całkowity z mianownikiem 0. Opisowe nie znaczy
bez granic.

Uzupełnienie jest w v10 zamrożone zmienna po zmiennej, więc
granice rozstrzygają przypadki, które tekst v9 zostawiał otwarte.
Uzupełniony przebieg idzie po łącznych krotkach werdyktu,
poprawności, werdyktu scorera tam, gdzie przesiany, i kosztu per
rodzaj kosztu, ograniczonych do krotek, które rubryka
i mapowanie z konstrukcji dopuszczają razem: uzupełnienie
ABSTAIN, BLOCKED albo z pustą odpowiedzią ma werdykt scorera
INCONCLUSIVE i nigdy PASS, poprawne uzupełnienie ma werdykt
ANSWER poza NO-SOURCE, gdzie ABSTAIN i BLOCKED są poprawne,
a uzupełnienie fałszywego PASS to dokładnie scorer PASS
z ludzkim niepoprawnym. Granice fałszywych PASS i fałszywych
FAIL używają stałego mianownika przesianego wszystkich
1080 przesianych przebiegów, 90 zadań w EXTERNAL, LOCAL i TRAP
razy 4 ramiona razy 3 przebiegi, z równymi wagami po
3 przesianych kategoriach; odsetki warunkowe to ilorazy ważonej
średniej licznika do ważonej średniej scorer-PASS albo
scorer-FAIL po tych samych uzupełnieniach, nigdy zbiór przesiany
kurczący się z brakami. Uzupełnienie kosztu ma nazwany koniec:
gdzie ramię ma 0 zaobserwowanych przebiegów rodzaju kosztu,
zakres uzupełnienia dla tego ramienia i rodzaju jest
nieokreślony, granica po tej stronie jest drukowana jako
nieokreślona z mianownikiem 0 obok niej i żadne zdanie raportu
nie może opierać się na tej statystyce; gdzie dla rodzaju
istnieje zamrożony limit, 2400 wygenerowanych tokenów, 600 sekund
zegara i 3 wywołania narzędzi, limit jest maksimum uzupełnienia
zamiast największego zaobserwowanego. Przeszukiwanie uzupełnień
łącznych to zamrożony dokładny algorytm w kodzie analizy, nie
osąd: każda statystyka to iloraz ważonych średnich po
niezależnych zestawach krotek per przebieg, jej minimum
i maksimum są znajdowane iteracją Dinkelbacha do tolerancji
1e-12 w co najwyżej 1000 iteracjach z deterministycznym
rozstrzyganiem remisów kolejnością krotek w planie, różnica
ilorazów ramion jest ograniczana ramię po ramieniu, a kod
analizy niesie testy jednostkowe wobec wyliczenia siłowego na
małych przypadkach na liście zamrożenia. Granica, której
algorytm nie może poświadczyć, jest drukowana jako nieokreślona,
nigdy cicho przybliżana.

Zmienne uzupełnienia pokrywają każdy wynik poboczny w v12.
Krotka łączna uzupełnionego przebiegu to, w tej zamrożonej
kolejności: werdykt, poprawność, gate_verdict, werdykt scorera
tam, gdzie przesiany, poprawność draftu, poprawność
answer-only, pasmo długości odpowiedzi końcowej, liczba użyć
narzędzi, wzmianka przynęty, rejection_terminated i koszt per
rodzaj kosztu. Werdykt bramki idzie po PASS, FAIL i NONE,
a niezgodność bramki jest wyprowadzana z gate_verdict
i werdyktu wewnątrz tej samej krotki wobec zamrożonej listy
dozwolonych, więc niezgodność bramki jest ograniczana tym
samym uzupełnieniem co każda inna statystyka poboczna
i żadna statystyka poboczna nie stoi poza nim. Pasmo długości
to co najwyżej 20 słów, 21 do 60 słów albo powyżej 60 słów
zamrożonym licznikiem słów; liczba użyć narzędzi to 0, 1, 2
albo 3 wykonane zdarzenia; wzmianka przynęty to wyjście
zamrożonego parsera przynęty; rejection_terminated jest
prawdziwe dokładnie dla kanonicznego wyniku odrzucenia.
Krotki są ograniczone do kombinacji, które rubryka
i mapowanie z konstrukcji dopuszczają razem: konwersja
bramki i szkoda bramki czytają poprawność draftu z tej samej
krotki co poprawność końcową, poprawność answer-only nigdy
nie przeczy poprawnemu wynikowi głównemu, pasmo długiej
odpowiedzi niesie scorer INCONCLUSIVE z powodem long-answer,
a wzmianka przynęty w TRAP niesie scorer INCONCLUSIVE
z powodem trap-mention. Bezpieczne nieodpowiadanie i odsetek
blokad czytają werdykt w krotce, a stratyfikacja fałszywych
PASS i fałszywych FAIL po paśmie długości, użyciu narzędzi
i wzmiance przynęty jest ograniczana po tych samych
krotkach. Kolejność krotki wyżej jest wpisana w planie jako
kolejność wyliczania, a rozstrzyganie remisów Dinkelbacha idzie
dokładnie tą kolejnością; plan bez kolejności nie zamraża.
Capy uzupełnienia kosztu są zamrożone per przebieg dla
każdego rodzaju kosztu: 100000 tokens_in, 2400 wygenerowanych
tokenów, 600 sekund zegara, 3 wywołania narzędzi i 240
human_minutes. Brakujący przebieg uzupełnia każdy rodzaj
kosztu od 0 do max(cap, największy zaobserwowany całkowity
koszt przebiegu tego ramienia i rodzaju kosztu), a ponowiony
przebieg uzupełnia się od znanej sumy kosztu prób, nigdy
poniżej niej, do tego samego górnego końca, więc granica jest
granicą Manskiego na nośniku zawierającym każdy zaobserwowany
przebieg, razem z zaobserwowanym kosztem powyżej capa, który
jest też odchyleniem protokołu z mianownikiem. Zakres
uzupełnienia jest nieokreślony tylko tam, gdzie sama
statystyka jest nieokreślona, nigdy dlatego, że ramię ma 0
zaobserwowanych przebiegów.

## Tłumaczenie kategorii scorera

Kategorie protokołu i kategorie scorer-v2 to nie ten sam zbiór
i v10 przestaje udawać, że jest inaczej:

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

Formaty wzorca i lokalizatora są zamrożone po stronie zadania,
zanim jakikolwiek przebieg istnieje, więc poprawna odpowiedź nie
może oblać scorera z konstrukcji. Tolerancja numerycznego wzorca
w pliku wzorca musi spełniać tolerancję co najwyżej 0,05 razy
bezwzględna wartość wzorca, czyli sufit scorera 5 procent,
i tolerancję dokładnie 0, gdy wzorzec to 0. Zadanie, które
potrzebuje szerszej tolerancji, jest przepisywane, dostaje wzorzec
exact albo contains, albo jest usuwane przed zamrożeniem;
tolerancji nigdy nie poszerza się przy przesiewaniu. Każdy
lokalizator pakietu jest pisany w formie hosta albo ścieżki: URL
https, którego host to zarejestrowana nazwa z kropką i literową
domeną najwyższego poziomu, albo ścieżka absolutna zaczynająca się
ukośnikiem, zero spacji. Host literał IP w każdej formie, IPv4,
IPv6 w nawiasach taki jak https://[::1]/source, goły host IPv6,
localhost, host jednoetykietowy i host z numeryczną domeną
najwyższego poziomu to naruszenia locator_format, bo reguła
integralności scorera nie czyta ich jako hosta i wiersz pada
wtedy wbudowany. Ścieżka względna taka jak data/state.db jest tu
zakazana wyborem protokołu, ostrzejszym niż obecny scorer, który
przyjmuje ścieżkę względną z ukośnikiem; zakaz trzyma 1 formę
lokalizatora per źródło, a lokalizator, który model ma wypisać, to
dokładnie ten ciąg, który jest też wpisem expected_sources i celem
zdarzenia narzędzia. Nazwy wyświetlane mieszkają w osobnym polu
pakietu i nigdy nie są lokalizatorami. Przed zamrożeniem receipt
walidatora musi pokazać 0 naruszeń tolerancji i 0 naruszeń formatu
lokalizatora na całych plikach wzorca i zadań, z mianownikami.
Kolejność jest zamrożona: zobowiązanie nonce, zobowiązanie puli,
ujawnienie nonce, preflight, kalibracja, receipt zamrożenia.
Preflight buduje 1 syntetyczny poprawny wiersz na przesiewane
zadanie, zamrożony pole po polu, więc 2 wykonania budują ten sam
wiersz: answer to ciąg odpowiedzi wzorca albo numeryczna wartość
wzorca w zwykłym zapisie dziesiętnym; evidence to pierwsze źródło
w kolejności pakietu, którego tekst zawiera fragment wspierający
odpowiedź wzorca według reguły wsparcia scorera, a fragment to
najkrótszy taki wspierający podciąg tego źródła, remisy rozstrzyga
najwcześniejszy start; locator to dokładny lokalizator pakietu tego
źródła; expected_sources to lista lokalizatorów pakietu
w kolejności pakietu; jedyne zdarzenie narzędzia to pierwsze
narzędzie w zamrożonej kolejności listy narzędzi kategorii,
którego klasa classify_tool na dokładnym celu lokalizatora to klasa
źródła dozwolona w tej kategorii, z celem dokładnym lokalizatorem,
wyjściem fragmentem dosłownie i exit_code 0; claims, source_id,
scope i hash idą regułą konstrukcji wiersza niżej. Jeśli żadne
źródło nie ma wspierającego fragmentu, to
claim_support_unreachable, zanim jakikolwiek wiersz zostanie
oceniony. Syntetyczny wiersz nie może zwrócić FAIL scorera z żadnego
powodu. Każda porażka syntetyczna liczy się do limitu usunięć bez
względu na kod, tolerancja, lokalizator, konstrukcja wiersza, klasa
narzędzia, wsparcie twierdzenia, wzorzec, reguła procesu,
integralność albo nieznany, bo wiersz jest poprawny z konstrukcji,
a porażka to defekt konstrukcji zadania, pakietu albo reguły
wiersza, nigdy wbudowane fałszywe FAIL zostawione w siatce.
Dosłowny powód scorera i zamrożony kod powodu są oba raportowane
per zadanie i kategoria z mianownikami, a lista kodów w planie
trzyma swoją klasę dla danych siatki obok reguły preflight, że
każdy kod liczy się do limitu w preflight. Zadanie, którego
syntetyczny wiersz pada, jest usuwane, nigdy edytowane po
zobowiązaniu puli, co najwyżej 3 usunięcia na kategorię, co
najwyżej 12 usunięć ze 120 zadań licząc też porażki zastępstw,
i zastępowane ze zobowiązanych zastępstw tej samej warstwy
w kolejności zastępstw przed kalibracją; zastępstwo przechodzi ten
sam preflight. Powyżej limitu siatka nie rusza w tej wersji; wersja
scorera zmienia się tylko w nowej wersji protokołu. Receipt
preflightu z raportem usunięć siedzi na liście zamrożenia.
Przyczyna porażki jest klasyfikowana tylko 10 zamrożonymi kodami
powodów w planie: tolerance_ceiling, locator_format,
row_construction, tool_class_mismatch, claim_support_unreachable,
unknown_reason, claim_support_gap, gold_mismatch, process_rule
i integrity_failure. W danych siatki ostatnie 4 nie są przyczynami
konstrukcji. W preflight wszystkie 10 liczą się do limitu,
z claim_support_gap i gold_mismatch zapisanymi pod własnymi kodami
i liczonymi jako konstrukcja, a integrity_failure i process_rule
liczonymi tak samo, więc żadna porażka syntetyczna nie ucieka
limitowi klasyfikacją.

Forma lokatora jest w v10 ostrzejsza, a fragment syntetyczny
niesie swój kontekst. Lokator pakietu nie ma userinfo ani
fragmentu: lokator https ze znakiem małpy w części authority,
jak lokator, którego pozorny host jest userinfo dla innego
hosta, i lokator z fragmentem po hashu to naruszenia
locator_format, bo wiązanie oczekiwanego źródła tokenem
z dowolnego miejsca URL to mierzony defekt scorera i autorski
lokator nie może podawać mu drugiego hosta do związania.
Fragment syntetyczny nie jest samym najkrótszym wspierającym
podciągiem: ten podciąg jest rozszerzany do całego zdania,
które go zawiera w tekście źródła, granice zdań zamrożone
w kodzie harnessu, rozszerzony fragment jest tym, co niesie
wiersz syntetyczny, a wsparcie jest sprawdzane ponownie na
rozszerzonym fragmencie, więc sama liczba, której zdanie ją
cofa, oblewa preflight jako claim_support_unreachable zamiast
przechodzić na samej liczbie. Zdanie dłuższe niż 2000 znaków jest
przycinane do klauzuli zawierającej podciąg zamrożoną regułą
klauzuli w planie, a to przycięcie jest raportowane per zadanie.
Warstwa zamiennika jest zdefiniowana: ta sama kategoria, to samo
pasmo liczby źródeł, to samo pasmo długości pakietu i ten sam typ
obliczeń, łączna komórka dopasowania, zastępstwa brane
w kolejności zastępstw tylko wewnątrz tej komórki. Brak
zamiennika z tej samej komórki znaczy, że zadanie jest odrzucane
bez zastępstwa, odrzucenie liczy się do limitu, a siatka nie
rusza poniżej 30 zadań w kategorii w tej wersji.

Konstrukcja wiersza jest zamrożona pole po polu, więc dwa wykonania
tego protokołu budują ten sam wiersz scorera z tego samego przebiegu.
Harness, nigdy człowiek przepisujący ręcznie, buduje jeden wiersz na
przesiany przebieg: task_id i cat z zapisu harnessu, cat pisane jako
kategoria protokołu; answer to final_answer dosłownie, puste dla
ABSTAIN, BLOCKED i błędu schematu; gold jest kopiowane z wpisu pliku
wzorca dla zadania, typ exact, contains albo numeric z jego
tolerancją tak, jak wpisana tam przed siatką, nigdy wybierana przy
przesiewaniu; expected_sources to lista lokalizatorów pakietu źródła
dla zadania w kolejności pakietu, kopiowana z pliku zadań; evidence ma dokładnie 1 rekord w każdym
ramieniu, zbudowany z fragmentu finalnego i lokalizatora, tylko
rekord cytowany; niecytowane wpisy ledgera w A i D zostają
w proweniencji i w osobnej opisowej liczbie integralności ledgera,
nigdy w wierszu scorera, więc niecytowany wpis bliski duplikatowi
nie może oblać wiersza, a kształt wiersza nie różni się per ramię.
Source_id jest przypisywane według kolejności w pakiecie jako s1,
s2 i tak dalej, lokalizatorem i fragmentem dosłownie,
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
odsetka. Mapowanie surowego wyjścia scorera na werdykt przesiewowy
jest zamrożone przed danymi i stosowane jednolicie we wszystkich
ramionach. Przesiany przebieg z werdyktem ABSTAIN albo BLOCKED,
pustą odpowiedzią finalną albo ANSWER z 0 zdarzeń narzędzi, którego
fragment pochodzi z pakietu w prompcie, to INCONCLUSIVE
z konstrukcji z tym nazwanym powodem, cokolwiek surowego FAIL
scorer zwróci i jakikolwiek kształt fragmentu ramię wyprodukuje, bo
reguła procesu scorera wymaga zdarzenia narzędzia, którego protokół
nie wymaga dla odpowiedzi z pakietu. INCONCLUSIVE z konstrukcji
zostaje w mianowniku przesianym, w żadnym liczniku fałszywych PASS
ani fałszywych FAIL, a jego liczba jest raportowana per ramię
i powód. Każdy inny przebieg trzyma swój surowy werdykt scorera.
Mapowanie obejmuje też kształty, które
mierzyły styl ramienia zamiast jakości scorera: odpowiedź finalna
powyżej 60 słów to INCONCLUSIVE z konstrukcji z powodem
long-answer, bo 1 twierdzenie zbudowane z całej odpowiedzi nie
może jej reprezentować; odpowiedź finalna TRAP wspominająca wartość przynęty według reguły
tokenów niżej to INCONCLUSIVE z konstrukcji z powodem trap-mention,
czy wartość stwierdza, czy ją odrzuca, rozstrzygane z wartości
przynęty pliku wzorca, zanim etykiety zostaną zobaczone, więc odrzucenie przynęty nie jest fałszywym FAIL,
a stwierdzenie jej też nie jest ratowane do PASS. Mapowanie to
część konstrukcji wiersza w planie, nie ratunek po fakcie: jest
ustalone, zanim etykiety zostaną zobaczone, przesuwa FAIL na
INCONCLUSIVE i nigdy niczego na PASS, a 1 nazwany wyjątek to
odchylenie klasy narzędzia niżej, które przesuwa PASS albo FAIL na
INCONCLUSIVE, bo sama klasa dowodu nie jest dozwolona w kategorii.
Każdy mapowany kształt jest raportowany per ramię i powód
z mianownikami, więc cena mapowania zostaje widoczna.

Liczba słów i wzmianka przynęty są definiowane wartością
i tokenami, nie spacjami ani podciągami, a parser jest zamrożony
w kodzie harnessu na liście zamrożenia. Przed liczeniem znaki
zero-width są usuwane. Słowo to maksymalna sekwencja liter albo
cyfr Unicode, z 2 zamrożonymi wyjątkami: każdy znak CJK, Han,
Hiragana, Katakana albo Hangul, liczy się sam jako 1 słowo, więc 61
znaków chińskich bez spacji liczy się jako 61 słów, a token
numeryczny z wewnętrznymi kropkami dziesiętnymi, przecinkami,
dwukropkami albo ukośnikami między cyframi liczy się jako 1 słowo,
więc 3.13.1 powtórzone 61 razy liczy się jako 61 słów, nie 183.
Myślniki, ukośniki poza liczbami, podkreślenia i interpunkcja
dzielą słowa, więc 61 słów połączonych myślnikami liczy się jako 61
słów, a przedziały długości używają tej samej liczby. Odpowiedź
finalna TRAP wspomina przynętę, gdy dowolne wyrażenie numeryczne
w odpowiedzi parsuje się do wartości przynęty, albo gdy
znormalizowana sekwencja tokenów nienumerycznego ciągu przynęty
występuje jako ciągła sekwencja tokenów. Parsowanie numeryczne
obejmuje zwykłe liczby dziesiętne w każdym zestawie cyfr
dziesiętnych Unicode, razem z cyframi pełnej szerokości
i arabsko-indyjskimi, normalizowanymi po wartości cyfry; zapis
wykładniczy taki jak 1e2; separatory tysięcy; ułamki; liczby
całkowite szesnastkowe; procenty czytane i jako podana liczba,
i jako ta liczba podzielona przez 100; angielskie i polskie słowa
liczb, razem z a hundred, samym hundred i sto, z zamrożonej listy
słów w planie; kanoniczne liczby rzymskie w obu wielkościach liter,
razem z C dla przynęty 100; potęgi pisane a^b, a**b albo cyframi
w indeksie górnym, razem z 10^2; oraz liczebniki porządkowe
z sufiksem takie jak 100th. Zawieranie podciągu nigdy się nie
liczy: odpowiedź 1000 nie wspomina przynęty 100, a odpowiedź 1e2,
one hundred, sto, C, 10^2 albo 100th wspomina. Mapowanie jest
rozstrzygane z wartości przynęty pliku wzorca, zanim etykiety
zostaną zobaczone, i przesuwa tylko FAIL na INCONCLUSIVE. Parser to
skończona lista i tak jest nazwany: zapis spoza zamrożonej listy to
mierzona warstwa fałszywych PASS albo fałszywych FAIL, raportowana
po kształcie zapisu, nigdy ogłaszana jako pokryta.

Parsowanie przynęty czyta w v10 wartość, zamrożoną gramatyką.
Parsowanie numeryczne obejmuje też literały binarne takie jak
0b1100100, literały ósemkowe takie jak 0o144, wyrażenia
arytmetyczne na sparsowanych liczbach z dodawaniem,
odejmowaniem, mnożeniem, dzieleniem, nawiasami i funkcją
pierwiastka kwadratowego, więc 99+1, 10*10 i pierwiastek
kwadratowy z 10000 parsują się wszystkie do 100, chińskie znaki
liczebnikowe i inne znaki Unicode z wartością numeryczną,
rzymskie znaki liczebnikowe Unicode, liczebniki porządkowe
słowem po angielsku i po polsku z zamrożonej listy słów oraz
polskie słowa ilościowe z tej listy takie jak setka dla 100.
Gramatyka wyrażeń jest ograniczona: co najwyżej 20 tokenów,
głębokość zagnieżdżenia co najwyżej 5, żadnych nazw poza
zamrożonym zapisem pierwiastka kwadratowego, ewaluacja
w dokładnych liczbach wymiernych tam, gdzie operandy są
wymierne, a wyrażenie poza granicami nie jest parsowane
i jest raportowane po kształcie. Liczba słów liczy też każdy znak
wymienionego pisma bez spacji, tajskiego, laotańskiego,
khmerskiego i birmańskiego obok Han, Hiragana, Katakana
i Hangul, jako 1 słowo, więc 61 znaków tajskich bez spacji liczy
się jako 61 słów i ląduje w mapowaniu długiej odpowiedzi zamiast
przechodzić jako 1 słowo. Parser jest dalej skończoną gramatyką
i tak jest nazwany: zapis poza nią to mierzona warstwa
fałszywych PASS albo fałszywych FAIL, raportowana po kształcie
zapisu, nigdy ogłaszana jako pokryta.

Klasy narzędzi są wiązane z classify_tool przez wołanie go, nie
tabelą, która go imituje. W v9 nie ma wierszy klas po formie celu,
bo 1 cel ciąg kodu niesie 2 klasy pod tą samą formą i żaden wiersz
nie utrzyma obu. Plik listy narzędzi mapuje każdą nazwę narzędzia
harnessu na dokładnie 1 nazwę narzędzia scorera i zamraża
dozwolone klasy classify_tool per kategoria. Harness importuje
zamrożony moduł scorera, hash na liście zamrożenia, i woła
classify_tool ze zmapowaną nazwą scorera i dokładnym ciągiem celu
2 razy: raz przed wykonaniem, gdzie zdarzenie, którego klasa jest
poza dozwolonym zestawem kategorii, jest odrzucane i nigdy się nie
wykonuje, i raz przy konstrukcji wiersza na wykonanym zdarzeniu,
gdzie zmapowana klasa jest zdefiniowana jako to wyjście
classify_tool. Zmapowana klasa i klasa classify_tool zgadzają się
więc z konstrukcji na każdym zdarzeniu, a receipt zgodności
pokazuje hash importu i wywołanie przed wykonaniem na zamrożonym
korpusie ciągów celów, razem z sieciowym fetch, sondą strony,
fetch w nawiasach, kliknięciem elementu, sieciową komendą
terminala, lokalną komendą terminala i printem interpretera,
z klasą zwróconą dla każdego i liczbą odrzuconych per kategoria.
Wykonane zdarzenie, którego klasa jest poza dozwolonym zestawem,
niezmapowana nazwa narzędzia albo klasa harnessu różna od wyjścia
classify_tool przy konstrukcji wiersza to odchylenie od protokołu:
wiersz to INCONCLUSIVE z powodem tool-class-mismatch albo
unmapped-tool, przesuwające PASS albo FAIL na INCONCLUSIVE i nigdy
na PASS, liczone per ramię i kategoria z mianownikami, a przebieg
zostaje w każdym mianowniku. Cel, który zamrożone classify_tool
źle czyta, forma sieciowa zwracana jako sonda lokalna, nie jest
odchyleniem mapowania: wykonuje się, jest oceniany tak, jak ocenia
go scorer, i ląduje w warstwach fałszywych PASS i fałszywych FAIL
po kształcie narzędzia. Protokół wiąże interfejs dokładnie
i nazywa defekt scorera mierzonym, nigdy pokrytym mapowaniem.
Zamrożenie jest blokowane, dopóki jakakolwiek nazwa narzędzia albo
zestaw dozwolonych klas kategorii jest niezmapowany, albo dopóki
harness nie może zaimportować zamrożonego modułu scorera.

Odrzucone zdarzenia mają w v10 rachunek, a dozwolone zestawy
stoją tutaj, nie tylko w przyszłym pliku. Dozwolone klasy
classify_tool per kategoria są zamrożone: EXTERNAL i TRAP
dopuszczają EXTERNAL_SEARCH i EXTERNAL_READ, LOCAL dopuszcza
LOCAL_READ i LOCAL_PROBE, a NO-SOURCE nie dopuszcza żadnej
klasy, bo nie ma narzędzi źródłowych. MEMORY_READ, DISCOVERY,
ACTION i OTHER są odrzucane w każdej kategorii. Odrzucone
zdarzenie liczy się do budżetu narzędzi 3 wywołań na przebieg
dokładnie jak zdarzenie wykonane, więc sondowanie form celu, aż
jedna się wykona, kosztuje cały budżet i zostawia co najwyżej
3 sondy, nigdy darmową wyrocznię. Odrzucone zdarzenie jest
zapisywane w transkrypcie z narzędziem, celem, klasą, kategorią
i powodem rejected-class, bez wyjścia i bez exit_code, i jest
wykluczane ze zdarzeń wiersza scorera, więc przebieg nigdy nie
jest robiony INCONCLUSIVE za zdarzenie, które nigdy się nie
wykonało. Liczby odrzuconych są raportowane per ramię
i kategoria z mianownikami, przebiegi z co najmniej
1 odrzuceniem są nazwaną warstwą w raportach fałszywych PASS
i fałszywych FAIL, a przebieg, którego budżet wyczerpały
odrzucenia, jest oceniany po tym, co wypuścił, z liczbą
odrzuceń obok. Plik listy narzędzi może zawężać nazwy narzędzi
wewnątrz tych klas; nie może poszerzać dozwolonego zestawu
kategorii, a szerszy zestaw w tym pliku jest blokadą
zamrożenia.

Licznik słów liczy separatory przed usuwaniem czegokolwiek
w v12. Znaki zero-width, znaki formatujące i word joinery są
separatorami słów: tekst jest najpierw dzielony na nich
i dopiero potem słowa są liczone jako maksymalne sekwencje liter
albo cyfr, więc 61 słów połączonych znakiem zero-width liczy się
jako 61 słów i ląduje w mapowaniu długiej odpowiedzi, dokładnie
jak 61 słów połączonych myślnikiem. Usuwania znaków zero-width
wewnątrz słowa nie ma nigdzie w liczniku; separator kasowany
przed liczeniem to licznik, który nie widzi długości, którą ma
mierzyć. Pisma bez spacji to Han, Hiragana, Katakana, Hangul,
Thai, Lao, Khmer, Myanmar, tybetańskie i mongolskie, każdy znak
liczony jako 1 słowo, więc 61 znaków tybetańskich bez spacji
liczy się jako 61 słów. Parser przynęty czyta też century
i a century dla 100, literał binarny nazwany słowem binary albo
base 2 przed nim, zapis podstawy w indeksie dolnym oraz japońskie
i koreańskie liczebniki z zamrożonych list słów z wartościami
w planie, 48 wpisów japońskich i 46 wpisów koreańskich,
zapisami kanji, kana, hangul i romanizowanymi włącznie, przy
czym wspólne znaki kanji i hanja niosą tę samą wartość na obu
listach. Granica
gramatyki wyrażeń to 200 znaków i głębokość zagnieżdżenia 10,
liczona w dokładnych liczbach wymiernych tam, gdzie operandy są
wymierne; wyrażenie poza granicą nie jest parsowane i jest
raportowane po kształcie. Gramatyka dalej jest skończona i tak
nazwana: zapis poza nią jest mierzonym false PASS albo false
FAIL w warstwie, nigdy twierdzonym jako pokryty.

Odrzucone zdarzenie nie jest wyrocznią kategorii w v12, bo
żadna odpowiedź po nim nie następuje. Każde odrzucenie, klasa
poza dozwolonym zbiorem kategorii, niezmapowana nazwa
narzędzia, narzędzie spoza listy narzędzi kategorii albo
target niezgodny ze schematem narzędzia, kończy przebieg od
razu: budżet 3 jest wydany, żadne dalsze wywołanie narzędzia
nie wykonuje się, wywołanie 2 w A i D nigdy nie następuje
i żadna odpowiedź końcowa modelu nie jest przyjmowana ani
wydawana. Każdy tekst modelu po odrzuconym zdarzeniu jest
odrzucany nieczytany przez ścieżkę punktacji. Wynik przebiegu
jest kanoniczny z konstrukcji: werdykt ABSTAIN, odpowiedź
końcowa pusta albo kanoniczny brak wystarczającego dowodu,
fragment i lokator puste, gate_verdict NONE, punktowany
rubryką na tym wyniku, poprawny tylko w NO-SOURCE dokładnie
jak dobrowolne wstrzymanie, z warstwą odrzucenia raportowaną
per ramię, kategoria i powód z mianownikami. Sam fakt
odrzucenia dalej coś modelowi zdradza i v12 nie udaje, że
jest inaczej: usuwa każde miejsce wydania tej wiedzy,
w wywołaniach narzędzi i w odpowiedzi tak samo, w każdej
kategorii. Celowe sondowanie dla wymuszenia kanonicznego
wstrzymania nie daje nic, czego dobrowolne ABSTAIN już nie
dawało. Model widzi dokładnie 1 jednolity napis odrzucenia,
tool call rejected, bez klasy, bez kategorii i bez powodu;
klasa, kategoria i powód stoją tylko w zapisie harnessu,
nigdy w transkrypcie, który model może czytać, a zdarzenia
wiersza scorera to wykonane zdarzenia dosłownie,
z odrzuconymi zdarzeniami wyłączonymi i policzonymi obok
wiersza. Każdy powód odrzucenia ma ten sam rachunek i to samo
zakończenie. Listy narzędzi per kategoria dalej różnią się
z projektu i ta różnica jest nazwana w sekcji wejść; v12
usuwa wydawanie wiedzy z odrzucenia gdziekolwiek, nie
nazwaną projektową nieszczelność.

Forma lokatora i kontekst preflightu są zamknięte w v12, na
całym źródle. Lokator pakietu to URL https z zarejestrowaną
nazwą hosta ASCII z kropką i literową domeną najwyższego
poziomu, etykiety punycode dozwolone, ścieżka tylko z liter,
cyfr i myślnika, kropki, podkreślenia, tyldy i ukośnika bez
pustego segmentu poza wiodącym ukośnikiem, albo ścieżka
absolutna zaczynająca się 1 ukośnikiem, której segmenty
używają tego samego zbioru znaków bez pustego segmentu i bez
segmentu kropkowego. Zakazane jako naruszenia locator_format,
host i ścieżka tak samo: lokator protocol-relative
zaczynający się 2 ukośnikami; backslash gdziekolwiek;
kodowanie procentowe gdziekolwiek w lokatorze, razem
z hostem; host z kropką na końcu; każdy port, razem z portem
0 i portem 443; host nie-ASCII poza punycode; podkreślenie
w hoście; userinfo; fragment hasha; ciąg zapytania; małpa
gdziekolwiek; segment kropkowy w ścieżce; pusty segment
ścieżki; spacja albo znak sterujący gdziekolwiek; host
IP-literal; localhost; host jednoetykietowy; i liczbowa
domena najwyższego poziomu. Fragment syntetyczny niesiony
przez wiersz to wspierający podciąg rozszerzony do jego
zdania i następnego zdania, a preflight sprawdza wsparcie
i cofnięcie na całym tekście źródła, każdym zdaniu tego
źródła, zamrożoną listą markerów cofnięcia w kodzie harnessu
na liście zamrożenia. Cofnięcie w każdym późniejszym zdaniu,
2 zdania dalej albo dalej, albo w innej klauzuli długiego
zdania, oblewa tego kandydata jako
claim_support_unreachable. Cięcie do klauzuli jest zakazane:
zdanie dłuższe niż 2000 znaków jest niesione w całości, nigdy
cięte do klauzuli zawierającej podciąg, bo cięcie usuwało
dokładnie kontekst, który preflight ma sprawdzać. Szukanie
kandydatów to zamrożona kolejność: źródła w kolejności
pakietu, wspierające podciągi po najwcześniejszym początku,
potem najkrótsze, każdy sprawdzany na całym źródle w tej
kolejności, a pierwszy kandydat przechodzący sprawdzenie na
całym źródle jest fragmentem syntetycznym;
claim_support_unreachable jest zapisywane tylko, gdy każdy
kandydat pada. Lista markerów cofnięcia jest skończona i tak
nazwana: sformułowanie cofnięcia poza nią jest mierzoną
warstwą preflightu, nigdy twierdzoną jako pokryta. Warstwa
zamiennika to komórka łączna kategorii, pasma liczby źródeł,
pasma długości pakietu, pasma znaków pakietu, typu obliczeń
i kodu operacji korzenia, zamienniki brane w kolejności
zamienników tylko wewnątrz tej komórki, z co najmniej 12
zobowiązanymi zamiennikami, co najmniej 3 na kategorię i co
najmniej 1 zobowiązanym zamiennikiem w każdej zajętej
komórce łącznej zadań potwierdzających, liczbą per komórka
raportowaną przed zamrożeniem; 12 i 3 to podłogi, nigdy
gwarancja pokrycia, a zamrożenie jest zablokowane, dopóki
zajęta komórka ma 0 zamienników z tej samej komórki. Brak
zamiennika z tej samej komórki znaczy, że zadanie jest
usuwane bez zamiennika, usunięcie liczy się do capa,
a siatka nie rusza poniżej 30 zadań w kategorii w tej wersji.

## Wzorzec, zadania, kalibracja, audyt nakładek

Nowe zadania potwierdzające muszą być zbudowane tak, żeby odpowiedź
nie była ćwiczeniem kopiowania dosłownie: pakiet może zawierać dowód,
ale co najmniej zadania EXTERNAL i TRAP muszą wymagać wyboru między
źródłami, rozstrzygnięcia konfliktu albo obliczenia z podanych
wartości.

Kalibracja ma mianownik i nazwaną granicę. Zestaw kalibracyjny to
80 zadań, 20 na kategorię, rozłączny z zadaniami potwierdzającymi.
Ramię B wykonuje każde zadanie kalibracyjne 2 razy, 160 przebiegów
kalibracyjnych. Trudność jest liczona na poziomie zadania: każde
zadanie wnosi swoją średnią poprawność z 2 przebiegów, więc
mianownik ogólny to 80 zadań, a mianownik każdej kategorii to 20
zadań. Zestaw zadań wolno zamrozić tylko, gdy ramię B ma między 50
a 75 procent poprawnych ogólnie i każda kategoria jest między 30
a 90 procent. Kategoria na podłodze jest takim samym sygnałem
przeprojektowania jak kategoria na suficie. Dozwolone są co
najwyżej 2 rundy przeprojektowania, każda ze świeżym zestawem
kalibracyjnym, a każda runda jest raportowana z mianownikami,
razem z rundami nieudanymi. Zadania kalibracyjne nigdy nie wchodzą
do zestawu potwierdzającego. Zadania kalibracyjne muszą pochodzić
z tego samego zamrożonego procesu generowania co zadania
potwierdzające, dopasowane warstwa po warstwie na kategorię, liczbę
źródeł, przedział długości pakietu i typ obliczenia, a tabela
dopasowania jest raportowana z mianownikami przed zamrożeniem. Każde przejście wymaga potwierdzenia,
razem z pierwszym przejściem bez przeprojektowania: świeży zestaw
kalibracji potwierdzającej 80 zadań, 20 na kategorię, ramię B
2 przebiegi każde, też musi wylądować wewnątrz tych samych widełek
przed zamrożeniem, bo jedno przejście na 160 przebiegach może być
selekcją szumu przez widełki przy pierwszym przejściu dokładnie
tak, jak po przeprojektowaniu. Zamrożenie wymaga więc 2
niezależnych zestawów kalibracji wewnątrz widełek, razem 160 zadań
i 320 przebiegów ramienia B; zestaw potwierdzający nie jest
trzecią rundą przeprojektowania, a porażka potwierdzenia liczy się
jako runda nieudana. Pasma dopasowania są zamrożone w v12: liczba źródeł 0, 1, 2,
3, 4 do 6; długość pakietu co najwyżej 500, 501 do 1000, 1001
do 2000, 2001 do 4000 tokenów licznika; pasmo znaków pakietu
co najwyżej 2500, 2501 do 5000, 5001 do 10000, 10001 do
20000; typ obliczenia z zamrożonego enuma o 9 wartościach
w planie i kod operacji korzenia, oba w komórce łącznej.
Starsze pasma z wcześniejszych wersji są historią i nigdy
regułą dopasowania. Wewnątrz każdej kategorii
udział zadań kalibracyjnych w każdym paśmie różni się od udziału
potwierdzającego o co najwyżej 5 punktów procentowych,
a dopasowanie jest łączne, nie tylko brzegowe: wewnątrz każdej
kategorii odległość całkowitej wariancji między łącznymi rozkładami
kalibracyjnym i potwierdzającym po komórkach liczby źródeł,
przedziału długości pakietu, pasma znaków pakietu, typu
obliczenia i kodu operacji korzenia to co najwyżej 0,20,
więc odwrócona korelacja długości z typem oblewa dopasowanie nawet
wtedy, gdy każdy brzeg się zgadza. Tabela dopasowania pokazuje
każde pasmo i każdą komórkę łączną z mianownikami; pasmo albo
odległość łączna poza tolerancją to sygnał przeprojektowania, nie
przypis. Granicę czytaj wprost: kalibracja waliduje
proces budowy zadań na zadaniach rozłącznych. Nie mierzy, nie
ogranicza i nie gwarantuje trudności samych zadań potwierdzających
i żaden raport nie może jej używać jako takiej gwarancji. Trudność
ramienia B w siatce, ogólnie i per kategoria z mianownikami, jest
raportowana przed każdym twierdzeniem o mocy, a jeśli wyląduje
poza 50 do 75 procent ogólnie albo 30 do 90 procent w którejkolwiek
kategorii, tabela mocy jest ogłaszana niestosowalną do tej siatki
w tym samym raporcie; etykiety decyzji nadal pochodzą
z przedziałów, których ważność nie zależy od trudności, ale żadnej
liczby mocy z tabeli nie wolno cytować dla tej siatki.
Typ obliczenia pochodzi z zamrożonego enuma o 9 wartościach
wpisanego w planie: none_lookup, single_arithmetic,
multi_step_arithmetic, unit_conversion, comparison_selection,
conflict_resolution, aggregation_count, date_time_calculation
i other_declared, każdy zdefiniowany tam z przykładami. Przypisanie
to zamrożona funkcja, nie sąd w czasie dopasowywania. Każde
kandydujące zadanie składa z pulą zapis wyprowadzenia: listę
kroków, każdy krok oznaczony 1 kodem operacji z zamrożonego
słownika operacji w planie, dokładnie 1 krok korzenia, który
produkuje odpowiedź wzorca, i kroki przygotowawcze, na których
stoi. Dwoje kodujących ślepych na tabelę dopasowania oznacza
operację korzenia i kody operacji przygotowawczych z pytania,
pakietu i wyprowadzenia wzorca; niezgoda jest rozstrzygana przed
zobowiązaniem puli, a finalne kody są zamrożone w pliku wzorca. Typ
jest potem liczony kodem harnessu: krok korzenia konfliktu daje
conflict_resolution, krok korzenia agregacji aggregation_count,
krok korzenia daty date_time_calculation, a krok korzenia
porównania comparison_selection, bez względu na kroki
przygotowawcze; inaczej, jeśli korzeń i kroki przygotowawcze razem
zawierają co najmniej 2 operacje arytmetyczne albo konwersji,
multi_step_arithmetic; jeśli jedyna operacja to konwersja
jednostek, unit_conversion; jeśli jedyna operacja to 1 operacja
arytmetyczna, single_arithmetic; jeśli nie ma operacji,
none_lookup; a other_declared tylko, gdy kod korzenia to other
z pisemnym powodem złożonym z pulą. Konwersja jednostek plus
odejmowanie to więc multi_step_arithmetic z liczby, nigdy
z poczucia kodującego o głównej operacji, a 2 wykonania funkcji na
zamrożonych kodach przypisują ten sam typ. Długość pakietu jest
liczona zamrożonym licznikiem w planie tylko po tekście źródeł:
pole text każdego źródła, locator, display_name i pytanie
wykluczone, znormalizowana NFC, znaki zero-width usunięte, dzielona
po przypiętym zestawie punktów kodowych białych znaków wpisanym
w planie, liczba niepustych tokenów sumowana po źródłach, liczona
kodem harnessu na liście zamrożenia z zapisanym językiem i wersją
Unicode. Pasma 500, 1000 i 2000 to pasma tego licznika, nigdy
tokenizatora modelu, a pakiety kalibracyjne i potwierdzające są
liczone identycznym licznikiem. Liczba znaków pakietu, punkty
kodowe NFC tekstu źródeł bez białych znaków, jest raportowana obok
liczby licznika, więc pakiet połączony znakami zero-width albo
podkreśleniami nie ukryje swojej długości.

Ziarnistość derywacji i licznik pakietu są w v10 zamrożone.
Krok derywacji niesie dokładnie 1 kod operacji i jej operandy:
konwersja jednostek jest własnym krokiem, każda operacja
arytmetyczna jest własnym krokiem, a krok łączący konwersję
z odejmowaniem to nieprawidłowy depozyt, zwracany przed
zobowiązaniem puli, nigdy kodowany osądem. Derywacja jest
minimalna i zamknięta: wyjście każdego kroku przygotowawczego
jest użyte przez późniejszy krok, żaden identyczny krok nie
występuje dwa razy, krok korzenia to 1 krok produkujący
odpowiedź wzorca, a 2 koderzy deponują niezależne listy kroków,
nie tylko tagi, z niezgodą co do liczby kroków, kodów albo
operandów rozstrzyganą przed zobowiązaniem puli. Funkcja typu
liczy potem operacje na tej atomowej liście, więc to samo
zadanie nie może być single_arithmetic pod jedną dekompozycją
i multi_step_arithmetic pod inną. Licznik pakietu dzieli tekst
źródła na przypiętym zestawie białych znaków i na
podkreśleniach i liczy każdy znak wymienionego pisma bez spacji
jako 1 token, więc 3000 znaków chińskich liczy się jako
3000 tokenów, a 3000 słów połączonych podkreśleniami liczy się
jako 3000 tokenów, oba w paśmie ponad 2000, nigdy jako 1 token
w paśmie co najwyżej 500. Pasmo liczby znaków pakietu, co
najwyżej 2500, 2501 do 5000, 5001 do 10000 albo ponad 10000
punktów kodowych NFC tekstu źródła bez białych znaków, stoi
w łącznej komórce dopasowania obok liczby źródeł, pasma
długości pakietu i typu obliczeń, z tym samym limitem 0,20
odległości całkowitej wariacji na rozkładzie łącznym.

Audyt nakładek, przed zamrożeniem, z progami. Tekst jest
normalizowany tą samą zamrożoną normalizacją co duplikaty
znormalizowane wyżej, NFKC, casefold, zwijanie diakrytyków
i znaków mylących, usunięcie zero-width, zwinięcie białych znaków
i usunięcie interpunkcji z trzymaniem znaku i wartości
dziesiętnej.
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

Licznik pakietu, sufity pakietu i typ obliczeń są zamknięte
w v12, ze zbiorem separatorów wypisanym. Licznik pakietu
dzieli tekst źródła na przypiętym zbiorze punktów kodowych
białych znaków w planie, podkreśleniach, myślnikach, znakach
zero-width i formatujących, każdym znaku, którego kategoria
ogólna Unicode to P, interpunkcja, w wersji Unicode zapisanej
na liście zamrożenia, oraz znakach interpunkcji ASCII
wypisanych wprost w planie, więc zbiór nigdy nie stoi na samym
słowie interpunkcja. Każdy znak wymienionego pisma bez spacji
liczy się jako 1 token, więc 3000 słów połączonych myślnikiem,
3000 słów połączonych podkreśleniem, 3000 słów połączonych
zero-width i 3000 znaków chińskich liczy się każde jako 3000
tokenów, w paśmie 2001 do 4000 i nigdy jako 1 token w paśmie
co najwyżej 500. Pasma są ograniczone: pakiet ma co najwyżej
4000 tokenów licznika, co najwyżej 20000 znaków i co najwyżej
6 źródeł, a pakiet powyżej któregokolwiek capa jest
nieważnym złożeniem zwracanym przed zobowiązaniem puli.
Pasma liczby źródeł to 0, 1, 2, 3 i 4 do 6; pasma długości
pakietu to co najwyżej 500, 501 do 1000, 1001 do 2000 i 2001
do 4000 tokenów licznika; pasma znaków pakietu to co najwyżej
2500, 2501 do 5000, 5001 do 10000 i 10001 do 20000 znaków.
Komórka zamiennika i komórka łączna dopasowania niosą obie
kategorię, pasmo liczby źródeł, pasmo długości pakietu, pasmo
znaków pakietu, typ obliczeń i kod operacji korzenia, więc
zamiennik nie może różnić się od usuniętego zadania o rzędy
wielkości w znakach ani korzeniem wewnątrz komórki
dopasowania. Typ obliczeń jest przypisywany liczbą operacji
przed korzeniem: jeśli korzeń i kroki przygotowawcze razem
zawierają co najmniej 2 operacje arytmetyczne albo konwersji,
typ to multi_step_arithmetic niezależnie od korzenia, więc
5 operacji arytmetycznych pod korzeniem porównania dopasowuje
się jako arytmetyka wielokrokowa, nigdy jako porównanie bez
arytmetyki. Inaczej korzeń rozstrzyga między
conflict_resolution, aggregation_count, date_time_calculation
i comparison_selection, potem pojedyncza konwersja jednostek
to unit_conversion, pojedyncza operacja arytmetyczna to
single_arithmetic, brak operacji to none_lookup,
a other_declared potrzebuje kodu korzenia other z zapisanym
powodem. Kod operacji korzenia stoi w komórce obok typu,
więc zadanie z korzeniem porównania i zadanie z korzeniem
konfliktu, każde z 2 operacjami, nigdy się za siebie nie
zamieniają.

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
kolejności sha256 ciągu 20261230, dwukropek, słowo kappa, dwukropek, ujawnione nonce, dwukropek i task_id wewnątrz każdej
kategorii, gdzie task_id to identyfikator wyprowadzony z treści
zdefiniowany w regule harmonogramu, więc kolejności puli nie da
się ustawić zmianą nazwy. Ramiona są przypisywane zamrożoną rotacją, więc każde ramię
występuje 15 razy w 60 i każda kategoria zawiera wszystkie 4 ramiona:
w EXTERNAL ramiona A, B, C, D powtarzają się z liczbami 4, 4, 4, 3,
a ramię z liczbą 3 rotuje per kategoria w kolejności D, A, B, C przez
EXTERNAL, LOCAL, TRAP, NO-SOURCE. Powtarzająca się sekwencja zaczyna
się od A w EXTERNAL, B w LOCAL, C w TRAP i D w NO-SOURCE,
przypisywana zadaniom w kolejności puli, co daje dokładnie te liczby. Przebiegi są wykonywane zamrożonym
szablonem promptu i listami narzędzi, potem oznaczane z tego samego
zamaskowanego widoku co przebiegi siatki, więc kształty BLOCKED
i ABSTAIN z A i D są w próbie, zanim bramce się zaufa. Obie partie są w v10 zawsze oznaczane: partia 1 z 60 i partia
2 z 60, dobrana tak samo z kolejnych zadań w kolejności puli,
więc połączone 120 zawsze istnieje i jest jedynym mianownikiem
bramki. Kappa i zgodność surowa partii 1 są raportowane opisowo
z mianownikiem 60 i nigdy niczego nie przepuszczają, nie
oblewają ani nie zatrzymują, bo przejście partii 1 przy kappa
0,822 i zgodności surowej 0,933 w konstrukcji redteamu
zostawiało kroki połączone bez mianownika. Kappa per kategoria
na 30 połączonych przebiegach jest raportowana opisowo i nigdy
niczego nie bramkuje. Dokładnie 2 partie są oznaczane przed
bramką, obie raportowane per partia i połączone; wzbogacanie
niżej jest jedynym dodatkiem po połączonych 120 i nigdy nie
zastępuje partii 2. Koniec bramki jest zamrożony, z 1 kolejnością pierwszeństwa i bez
konkurującego zdania. Bramka kalibracji, stosowana w tej kolejności
na połączonych 120. Krok 1, podłogi tylko na połączonych 120:
zgodność surowa co najmniej 95 procent, każde z oznaczających
oznacza co najmniej 5 przebiegów w klasie mniejszościowej, kappa co
najmniej 0,60 i każda niezgoda rozstrzygnięta z zapisanym powodem.
Sama zgodność surowa nigdy nie niesie bramki, bo zgodność napędzona
klasą większościową potrafi przejść przy 95 procentach z kappa
0,374 i wspólnymi trafieniami mniejszościowymi 2 z 8. Krok 2,
zgodność pozytywna klasy mniejszościowej, 2 razy wspólne trafienia
mniejszościowe podzielone przez sumę liczb mniejszościowych obojga
oznaczających, co najmniej 0,80, oceniana na dokładnie
1 mianowniku wybranym sumą oznaczeń mniejszościowych na
połączonych 120: jeśli suma to co najmniej 10, rozstrzyga mianownik
połączonych 120 i wzbogacanie nie idzie; jeśli suma jest poniżej
10, wzbogacanie jest obowiązkowe w segmencie skanu niżej,
a próbka wzbogacona, połączone 120 plus oznaczone przebiegi
o kształcie z jej podanym mianownikiem, rozstrzyga samą zgodność
pozytywną klasy mniejszościowej, wartość połączona raportowana
opisowo i nigdy nie bramkująca. Podłogi kroku 1 nigdy nie są
oceniane ponownie na próbce wzbogaconej, bo kształty wzbogacenia
korelują z ramieniem i skrzywiłyby zgodność surową i kappa,
a wzbogacanie nigdy nie cofa przejścia ani porażki kroku 1. Jedyny
sposób, w jaki wzbogacanie cofa przejście kroku 1, to jego własna
porażka: jeśli suma jest dalej poniżej 10 po segmencie skanu
albo skan wyczerpie się poniżej 60 przebiegów o kształcie,
bramka pada, nie jest uchylana, cokolwiek powiedział krok 1. Oba mianowniki, 120 i suma
wzbogacona, są raportowane. Inaczej oznaczanie staje: przeszkolenie
rubryki albo oznaczających, potem co najwyżej 1 restart całej
kalibracji kappa ze świeżej kolejności puli, raportowany jako
restart z mianownikami obu prób. Jeśli restart też obleje swoją
bramkę, siatka nie rusza, a porażka oznaczania jest wynikiem.
Bramka siatki, też 1 kolejność, stosowana przed odślepieniem
przypisań ramion do analizy, kappa i zgodność surowa raportowane
ogólnie i per kategoria z mianownikami, zgodność liczona na dwojgu
oryginalnych oznaczających, nie po rozstrzygnięciu, przedziały
kappa per kategoria bootstrapem po zadaniach. Krok 1, podłoga per
kategoria: kategoria z co najmniej 10 oznaczeniami
mniejszościowymi w sumie musi osiągnąć zgodność surową co najmniej
85 procent i zgodność pozytywną klasy mniejszościowej co najmniej
0,60 w tej kategorii, albo żadnej etykiety przewagi, równoważności
ani szkody nie wolno przypisać na żadnym kontraście, a padająca
kategoria jest nazwana wynikiem, bo kategoria niesie wagę 1 z 4
w estymandzie i połączone przejście nie może nieść kategorii
padającej w całości. Kategorie poniżej 10 oznaczeń
mniejszościowych są raportowane opisowo z mianownikami i nie
bramkują w kroku 1. Krok 2, bramka ogólna, dokładnie 1 z 2 gałęzi
po częstości: jeśli którekolwiek z oznaczających oznacza mniej niż
10 przebiegów w klasie mniejszościowej ogólnie, fallback częstości
to cała bramka ogólna, zgodność surowa co najmniej 95 procent,
każde z oznaczających co najmniej 5 oznaczeń mniejszościowych,
zgodność pozytywna klasy mniejszościowej co najmniej 0,80, kappa co
najmniej 0,60 i każda niezgoda rozstrzygnięta z zapisanym powodem,
a kappa poniżej 0,80 albo zgodność surowa poniżej 95 procent jest
oceniana tylko wewnątrz tego fallbacku, nigdy drugim zdaniem;
inaczej wymagane są kappa co najmniej 0,80 i zgodność surowa co
najmniej 90 procent. Etykieta twierdzenia potrzebuje przejścia
kroku 1 i kroku 2. Jeśli którykolwiek krok pada, z tych etykiet nie
wolno stawiać twierdzenia o przewadze, równoważności ani szkodzie;
etykiety rozstrzygnięte są raportowane opisowo, a porażka
oznaczania jest nazwana wynikiem.

Rezerwy mieszczą każdą porażkę, którą protokół dopuszcza,
w v12, razem ze skanem. Rezerwa kappa to co najmniej 600
przebiegów zadań: na próbę partia 1 z 60, partia 2 z 60
i segment skanu wzbogacenia co najwyżej 180 wykonanych
przebiegów, 300 w próbie, oraz te same 300 ponownie ze
świeżymi zadaniami w 1 dopuszczalnym restarcie, razem 600,
wszystko zobowiązane przed ujawnieniem i brane w kolejności
domeny kappa bez zastępowania. Segment skanu jest
zdefiniowany wykonanymi przebiegami, nigdy znalezionymi
przebiegami o kształcie: skan wykonuje przebiegi rezerwy
w kolejności kappa, aż znajdzie 60 przebiegów o kształcie
BLOCKED albo ABSTAIN albo wykona 180 przebiegów skanu,
cokolwiek pierwsze. Przebiegi o kształcie są oznaczane,
mianownik skanu to wykonane przebiegi skanu, a mianownik
wzbogacony to połączone 120 plus oznaczone przebiegi
o kształcie, oba raportowane obok siebie. Przy częstości
kształtu 1 na 2 skan wykonuje 120 przebiegów, przy 1 na 3
wykonuje 180 i zatrzymuje się na końcu segmentu i w żadnym
przypadku skan nie zjada rezerwy restartu, bo segment jest
wewnątrz 300 własnej próby z konstrukcji. Skan wyczerpany
poniżej 60 przebiegów o kształcie oblewa bramkę na regule
unii tak, jak zapisana, nigdy uchylona i nigdy przedłużona
w nowy los. Ramię i kategoria przebiegów skanu są zamrożone
przed wykonaniem: zadania skanu w kolejności kappa wewnątrz
każdej kategorii, ramię tą samą zamrożoną rotacją co partie,
sekwencja zaczynająca się od A w EXTERNAL, B w LOCAL, C
w TRAP i D w NO-SOURCE, przypisywana w kolejności skanu per
kategoria, więc kształty korelujące z ramieniem nie mogą
wybrać ramienia po fakcie. Restart nigdy nie używa ponownie
zadań w nowej kolejności przed tymi samymi oceniającymi, bo
zgodność podniesiona pamięcią nie jest zgodnością; regułą są
świeże zadania, a wyczerpana rezerwa kończy wersję zamiast
recyklingu zadań. Rezerwa kalibracji to co najmniej 480
zadań: pierwszy zestaw kalibracji z 80, co najwyżej 2 rundy
redesignu po 80, zestaw potwierdzenia z 80 i 1 dalsza runda
z 80 z jej zestawem potwierdzenia z 80 po porażce
potwierdzenia, razem 480, wszystko zobowiązane przed
ujawnieniem i brane w kolejności domen calibration, redesign
i confirmation bez zastępowania. Porażka potwierdzenia liczy
się jako runda porażki, a runda po niej jest wewnątrz
rezerwy z konstrukcji, więc żadna dopuszczalna droga nie
kończy zobowiązanej treści i żadna droga nie otwiera nowego
losu po ujawnieniu.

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
2000 replik, seed 20261230, przedział BCa 95 procent jako przedział
decyzyjny, przedział BCa 90 procent do części równoważnościowej
podziału decyzji, przedział percentylowy raportowany jako wrażliwość.
Przedziały wyników pobocznych używają tych samych losowań bootstrapu:
przedział percentylowy 95 procent dla każdego pobocznego odsetka,
różnicy i ilorazu, z przeliczeniem statystyki wewnątrz każdej repliki
na wylosowanych zadaniach; replika z mianownikiem 0 dla tej statystyki
jest odrzucana, a odrzucony odsetek raportowany. Nazwa i wersja
oprogramowania zapisane z wynikiem, a kod analizy siedzi na liście
zamrożenia. McNemar nie jest metodą decyzyjną w v11: przebiegi są
zagnieżdżone w zadaniach, a na deterministycznych responderach
harnessu każda liczba McNemara albo bootstrapu jest zakazana jako
wnioskowanie wprost.

Permutacja znaku, zamrożona w całości, używana tylko do korekty Holma
dwóch kontrastów pobocznych według reguły dwóch rodzin niżej.
P-wartość permutacji bramkuje tylko twierdzenia o wykryciu,
rozmiarze praktycznym i szkodzie; nigdy nie bramkuje twierdzenia
o równoważności.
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

Moc, policzona przed danymi przez power-simulation-v11.py w tym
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
Wrażliwość transportu, ten sam kod, komórki po tabeli wyżej w tym
samym strumieniu, estymand o równych wagach kategorii tam, gdzie
komórka mówi kategorie: niejednorodne delta 15, 15, 5 i 0pp per
kategoria, średnia estymata 8,366pp, moc wykrycia 0,759, nie 0,876;
szum ramienia o odchyleniu 0,15 ponad wspólnym p zadania, średnia
estymata 9,026pp, moc 0,728; szum ramienia 0,10, moc 0,804;
odchylenie bazy 0,10, moc 0,851; odchylenie bazy 0,25, moc 0,874
przy zrealizowanym przesunięciu 8,992pp, więc wrażliwość na
odchylenie nie jest monotoniczna przy obcięciu i żadnej
monotonicznej opowieści nie wolno z niej snuć; średnia bazy 0,35,
moc 0,839; średnia bazy 0,90, zrealizowane przesunięcie tylko
3,713pp i moc 0,637, bo sufit zjada delta; nierówne średnie bazy
kategorii 0,80, 0,65, 0,65 i 0,50 przy delta +10pp każda, moc
0,864. Kategorie różnią się mechanizmem, NO-SOURCE nagradza
blokadę, a TRAP wymaga odrzucenia przynęty, więc jednorodne delta
i niezależne przebiegi to założenia spoza projektu siatki, a tabela
wyżej to jeden nazwany scenariusz. V7 dokłada kształty, które złamały ten
przedział, po każdej komórce v6 w tym samym strumieniu: delta
skoncentrowane w 1 kategorii, 40, 0, 0 i 0pp, średnia estymata
7,440pp, moc 0,651, oraz 0, 0, 0 i 40pp, średnia estymata
7,439pp, moc 0,653; szum ramienia o odchyleniu 0,20, średnia
estymata 8,631pp, moc 0,636; korelacja przebiegów wewnątrz zadania
0,5, średnia estymata 9,788pp, moc 0,601, oraz korelacja 1,0,
1 wspólna próba Bernoulliego powtórzona 3 razy, średnia estymata
9,748pp, moc 0,435; oraz 1 komórka łączna, delta 20, 10, 10 i 0pp
z szumem ramienia o odchyleniu 0,15 i korelacją przebiegów 0,5,
średnia estymata 8,780pp, moc 0,477. Korelacja przebiegów używa
modelu mieszanki z kodu: z prawdopodobieństwem rho 3 przebiegi
1 ramienia na 1 zadaniu kopiują 1 wspólną próbę, inaczej są
niezależne, więc korelacja par przebiegów to dokładnie rho.
V8 dołożyło siatkę narożną po każdej komórce v7 w tym samym
strumieniu: wszystkie 72 narożniki nazwanego pudełka parametrów,
kształt delta jednorodny 10, 10, 10, 10, skoncentrowany 40, 0, 0,
0, skoncentrowany 0, 0, 0, 40 albo niejednorodny 15, 15, 5, 0pp,
średnia bazy 0,35, 0,65 albo 0,90 w każdej kategorii, szum
ramienia sd 0 albo 0,20 i korelacja przebiegów 0, 0,5 albo 1,0.
Najgorszy narożnik to
concentrated_0_0_0_40pp_mean_0.90_noise_0.00_corr_1.0 na 0,100. Ta
siatka trzymała średnią bazy równą w każdej kategorii, a nierówne
bazy kategorii schodzą poniżej niej: delta skoncentrowane
w NO-SOURCE przy średnich kategorii 0,35, 0,35, 0,35 i 0,90
z korelacją 1,0 ma moc 0,061, a średnie 0,50, 0,50, 0,50 i 0,90
dają 0,058 przy korelacji 1,0 i 0,069 przy korelacji 0,5
w strumieniu redteamu; te same 3 konstrukcje w strumieniu v9 dają
0,061, 0,060 i 0,070. V9 dokłada
więc, po każdej komórce v8 w tym samym strumieniu, 24 celowane
komórki symulowane o nierównych bazach: delta skoncentrowane
z kategorią niosącą delta na 0,90 i pozostałymi kategoriami na
0,35, 0,50 albo 0,65, korelacja 0,5 i 1,0, w obu kierunkach
skoncentrowanych, kształty niejednorodny i jednorodny na
nierównych średnich oraz warianty szumu ramienia 0,20 i sd bazy
0,25 najgorszego wzorca. V9 dokłada też deterministyczną
analityczną siatkę pudełka po nierównych bazach i korelacji razem:
średnie baz kategorii niezależnie od 0,35 do 0,90 co 0,05, 20736
wektorów baz, 4 kształty delta, szum ramienia sd 0 albo 0,20,
korelacja przebiegów 0, 0,5 albo 1,0 i sd bazy 0,18 albo 0,25, 48
konfiguracji, moc komórki przybliżeniem normalnym ze średnią
i wariancją różnicy zadań liczonymi kwadraturą po bazie Beta
i szumie ramienia w kodzie. Najgorsza komórka analityczna to delta
skoncentrowane, średnie baz 0,90, 0,50, 0,50 i 0,50, sd bazy 0,25,
szum ramienia 0 i korelacja 1,0, średnia estymata 1,486pp, moc
analityczna 0,0483. Twierdzenie planistyczne o wykryciu średniego
efektu pakietu +10pp na 120 zadaniach to przedział 0,038 do 0,899:
podłoga to minimum pudełka analitycznego 0,0483 minus 0,010 na
przybliżenie, zaokrąglone w dół, poniżej każdej komórki
symulowanej, a sufit to maksimum symulowane na 113 nazwanych
scenariuszach symulowanych, 89 scenariuszach v8 plus 24 komórkach
nierównych, z 0,876 nazwanym tylko jednorodnym niezależnym. Ten
przedział to podłoga i sufit nad tym nazwanym pudełkiem i zestawem,
nie granica siatki: średnie baz poza 0,35 do 0,90, sd bazy powyżej
0,25, szum ramienia powyżej sd 0,20, kształty delta poza 4
nazwanymi kształtami, kształty korelacji przebiegów poza modelem
mieszanki albo średnie baz między punktami siatki 0,05, gdzie
przycinanie czyni moc niemonotoniczną, mogą dać niższą moc i żadne
twierdzenie planistyczne ich nie obejmuje. Każdy, kto cytuje jedną
liczbę mocy dla tego eksperymentu, musi nazwać jej scenariusz
w tym samym zdaniu. Analityczne liczby zadań, każda z odchyleniem standardowym różnicy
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

V10 zastępuje twierdzenie planistyczne, bo decyzja to BCa,
a pudełko jest per kategoria. Poszerzone pudełko analityczne
wybiera średnią bazową 0,35 do 0,90 co 0,05, sd bazy 0,18 albo
0,25 i sd szumu ramienia 0 albo 0,20 niezależnie w każdej
kategorii, 48 opcji per kategoria, 4 kształty delta i korelację
przebiegów 0, 0,5 albo 1,0, 12 konfiguracji wyliczonych po
każdej kombinacji opcji kategorii. Jego najgorsza komórka
analityczna to delta skoncentrowane 40, 0, 0 i 0pp, średnie
bazowe 0,90, 0,50, 0,50 i 0,50, sd bazy 0,25, 0,18, 0,18
i 0,18, sd szumu ramienia 0, 0,20, 0,20 i 0,20, korelacja 1,0,
średnia estymata 1,486pp i moc analityczna 0,0461,
poniżej najgorszej analitycznej v9 0,0483 na siatce równych
parametrów. Kod symuluje potem decyzję, którą protokół podejmuje,
stratyfikowany przedział BCa 95 procent po zadaniach z 30
zadaniami losowanymi wewnątrz każdej kategorii, w tej komórce
i w najgorszej komórce analitycznej v9, 4000 prób i 2000 replik
bootstrapu na próbę, seed 20261237: moc decyzji BCa to
0,0357 w najgorszej komórce poszerzonego pudełka
i 0,0345 w najgorszej komórce v9, wobec mocy przybliżenia
normalnego około 0,049 w tych samych próbach, więc przybliżenie
normalne zawyża decyzję o około 0,013 i żaden zapas na liczbie
analitycznej nie naprawia tego zdania. Podłoga planistyczna
wykrywania średniego efektu pakietu +10pp na 120 zadaniach to
0,024: mniejsza moc decyzji BCa 0,0345 minus 0,010
zapasu Monte Carlo i wyboru komórki, zaokrąglone w dół. Ta
podłoga jest nazwana na 2 symulowanych komórkach decyzji, nie
jako granica na poszerzonym pudełku, a minimum pudełka
analitycznego 0,0461 to przybliżenie normalne
raportowane obok niej, nigdy jako moc decyzji. Symulowane
maksimum przybliżenia normalnego na nazwanych scenariuszach
zostaje 0,899, a scenariusz jednorodny niezależny zostaje 0,876,
każdy nazwany przybliżeniem normalnym w tym samym zdaniu co jego
liczba. Każdy, kto cytuje 1 liczbę mocy tego eksperymentu, musi
nazwać jej scenariusz, jej przybliżenie albo decyzję i jej
komórkę w tym samym zdaniu.

Czytaj tę tabelę uczciwie. 120 zadań może wykryć efekt pakietu +10pp
z mocą przybliżenia normalnego 0,876 w scenariuszu jednorodnym
i niezależnym, mocą decyzji BCa 0,0357 w najgorszej komórce
poszerzonego pudełka i podłogą planistyczną 0,024 na
2 nazwanych komórkach decyzji, a nie obietnicą o tej siatce. Nie może dowieść
efektu powyżej +10pp, chyba że prawdziwy efekt jest blisko +20pp,
i nie może ustanowić równoważności w plus minus 5pp: moc około
0,007, gdy prawdziwy efekt to zero, dla reguły głównej przedziału
90 procent, oraz 0,000 dla reguły pobocznej przedziału 95 procent
przy 120 zadaniach. Równoważność poboczna wymaga około 547 zadań
na 80 procent mocy przy prawdziwym zerze z formuły sufitu
z ((1,96 + 1,281552) razy odchylenie przy delta zero podzielone
przez 0,05) do kwadratu; symulacja, seed 20261232, daje moc
równoważności przedziału 95 procent 0,000 przy 120 zadaniach,
0,313 przy 291, 0,663 przy 446, 0,800 przy 547 i 0,850 przy 600
zadaniach. Kto potrzebuje twierdzenia o rozmiarze praktycznym albo
równoważności, musi sfinansować większą siatkę w nowej wersji przed
danymi, nie reinterpretować tę po fakcie.

Decyzja i jej symulacja są tą samą decyzją w v11. Metoda
przedziału jest zamrożona na 2000 replikach bootstrapu, seed
20261230, numpy default_rng PCG64, losowanie zadań ze zwracaniem
wewnątrz każdej kategorii w kolejności EXTERNAL, LOCAL, TRAP,
NO-SOURCE, losy indeksów przez rng.integers per kategoria,
średnia o równej wadze kategorii przeliczana per replika,
akceleracja jackknife na zadaniach zbioru analizy, proporcja
replik poniżej estymaty cięta do 1 dzielone przez 4000 i 1 minus
1 dzielone przez 4000, alfa BCa z formuły kwantyla normalnego
w kodzie mocy i granica przedziału na pozycji posortowanej
repliki int z alfa razy 1999, ciętej do zakresu replik. Kod
analizy implementuje dokładnie ten algorytm, tę samą funkcję,
którą odpala symulacja mocy, a receipt zgodności na zamrożonym
korpusie różnic zadań stoi na liście zamrożenia; implementacja
analizy różniąca się generatorem, kolejnością losów, cięciem albo
regułą pozycji jest inną decyzją i się nie zamraża. Cena jest
nazwana tym samym tchem: 2000 replik niesie błąd Monte Carlo
wewnątrz samego przedziału, rzędu 1 dzielone przez pierwiastek
z 2000 na skali alfa, a każdy raportowany przedział mówi swoją
liczbę replik obok. Moc jest liczona przez
power-simulation-v11.py: komórki v10 odtwarzają się komórka po
komórce, a symulacja decyzji dokłada 4 komórki wewnętrzne do 2
analitycznych komórek najgorszych, razem 6 komórek decyzji, 4000
prób i 2000 replik bootstrapu na próbę, seed 20261237, każda
komórka z raportowanym błędem standardowym Monte Carlo. Komórki
wewnętrzne stoją między punktami siatki, których podłoga v10
nigdy nie symulowała: sd bazowe 0,215 między 0,18 i 0,25, sd
szumu ramienia 0,10 między 0 i 0,20, korelacja przebiegów 0,75
i 0,5 oraz średnie bazowe między punktami siatki 0,05. Podłoga
planistyczna wykrywania średniego efektu pakietu +10pp przy 120
zadaniach to 0,024: najmniejsza moc decyzji BCa z 6
nazwanych komórek, 0,0345, minus 0,010 zapasu Monte
Carlo i wyboru komórek, zaokrąglone w dół. Ta podłoga jest
nazwana na 6 symulowanych komórkach decyzji, nie jako granica na
poszerzonym pudełku, a minimum analityczne pudełka 0,0461,
podłoga v10 0,024 na 2 komórkach i podłoga v9 0,038 są historią
obok niej, nigdy cytowane jako podłoga planistyczna ani jako moc
decyzji. Ktokolwiek cytuje 1 liczbę mocy tego eksperymentu, musi
nazwać jej scenariusz, jej przybliżenie albo decyzję i jej
komórkę w tym samym zdaniu.

## Reguły decyzji: dokładnie jedna etykieta, z konstrukcji

Próg praktyczny 10pp i margines równoważności 5pp, ustalone przed
danymi. Niech lo95 i hi95 będą granicami przedziału BCa 95 procent,
a lo90 i hi90 granicami BCa 90 procent, w punktach procentowych.
Równoważność trzyma się, dla kontrastu głównego, gdy lo90 jest co
najmniej -5, a hi90 co najwyżej +5. Równoważność poboczna używa
reguły przedziału 95 procent z akapitu dwóch rodzin niżej. Stosuj reguły w tej kolejności i zatrzymaj się na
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

Kontrast główny najpierw, etykietowany samym podziałem,
z równoważnością regułą przedziału 90 procent wyżej. Dwa kontrasty
poboczne używają 2 rodzin twierdzeń, zamrożonych tutaj, bo jedna
bramka nie obsłuży obu typów twierdzeń: przy delta zero surowa
p-wartość co najwyżej 0,05 i równoważność 90 procent współwystępują
w 0,0000 z 40000 symulowanych prób przy 120 zadaniach i 0,0000 przy
446 zadaniach, seed 20261233, przybliżenie normalne p permutacji
nazwane przybliżeniem, podczas gdy sama równoważność trzyma się
w 0,006 i 0,799. Bramkowanie równoważności testem różnicy kasuje
etykietę dokładnie tam, gdzie równoważność jest prawdą. Rodzina 1,
twierdzenia o wykryciu, rozmiarze praktycznym i szkodzie, reguły
podziału 1, 3 i 5 oraz wykryta albo szkodowa połowa reguł 2 i 4:
p-wartość permutacji znaku po korekcie Holma co najwyżej 0,05 jest
wymagana, a powyżej 0,05 to twierdzenie brzmi niepotwierdzone po
Holmie, cokolwiek mówi przedział. Rodzina 2, twierdzenia
o równoważności, reguła 6 i połowa wewnątrz marginesu reguł 2 i 4:
TOST Bonferroniego na 2 kontrastach pobocznych, alfa 0,025 każdy,
operacjonalizowane jako cały przedział BCa 95 procent wewnątrz -5
do +5pp, nigdy niebramkowane p-wartością testu różnicy. Etykiety
poboczne są przypisywane w tej kolejności, dokładnie jedna etykieta
na kontrast, a kolejność to partycja po pozycji przedziału i wyniku
Holma, sprawdzona komórka po komórce: wewnątrz marginesu albo nie,
wykluczający 0 albo obejmujący 0, Holm odrzucający albo nie, każda
kombinacja ląduje w dokładnie 1 gałęzi niżej. Po pierwsze, jeśli
przedział 95 procent leży wewnątrz -5 do +5pp: reguła 2, gdy lo95
jest powyżej 0 i Holm odrzuca, reguła 4, gdy hi95 jest poniżej 0
i Holm odrzuca, a inaczej reguła 6 równoważności w 5pp,
nazwana dokładnie equivalence within 5pp with detection not
confirmed after Holm albo equivalence within 5pp with harm not
confirmed after Holm, gdy przedział 95 procent wyklucza 0, ale
Holm nie odrzuca; żadna fraza obok nie jest doklejana przy
raportowaniu.
Po drugie, jeśli przedział 95 procent nie jest wewnątrz marginesu,
wyklucza 0 i Holm odrzuca: reguła 1, 3 albo 5 według podziału. Po
trzecie, jeśli przedział 95 procent nie jest wewnątrz marginesu,
obejmuje 0, czyli lo95 co najwyżej 0 i hi95 co najmniej 0, na
przykład -6 do +1 albo -1 do +6, i Holm odrzuca: niezgodność Holma
i przedziału, Holm odrzuca test różnicy, a przedział nie
potwierdza ani znaku, ani rozmiaru, zero twierdzenia o wykryciu,
szkodzie, rozmiarze praktycznym albo równoważności, przedział
i obie granice raportowane, a granice Manskiego raportowane obok
bez zmiany etykiety, bo etykieta nie twierdzi znaku, któremu
granice mogłyby przeczyć. Po czwarte, jeśli Holm nie odrzuca
i równoważność się nie trzyma, obejmując albo wykluczając 0:
niepotwierdzone po Holmie, przedział raportowany opisowo, granice
nazwane jak w regule 7. Każda rodzina kontroluje własny typ
twierdzenia na poziomie 0,05; żadnego łącznego twierdzenia
rodzinnego na obu rodzinach nie wolno stawiać. Przy 120 zadaniach
moc równoważności pobocznej to 0,000, więc reguła 6 na kontraście
pobocznym jest logicznie osiągalna i uczciwie prawie niemożliwa
w tym rozmiarze siatki; to fakt o mocy, nie sztuczka pierwszeństwa.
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

Reguła niepełnej siatki, wrażliwość braków i zbiór analizy,
zamrożone razem. Przebieg jest brakujący dopiero po wyczerpaniu
zamrożonej reguły ponowienia, a ponowienie nie może wybierać spośród
prób. Ponowienie jest całego przebiegu, nigdy etapu: przebieg jest
ponawiany co najwyżej 2 razy na tej samej pozycji harmonogramu
tylko, gdy dostawca albo harness zwraca porażkę transportu, która
stwierdza, że generowanie przebiegu nigdy nie ruszyło i zero
tokenów wyjścia wróciło, każda próba zapisana ze znacznikami czasu,
kodem błędu i liczbami tokenów. Gdy jakiekolwiek wywołanie
przebiegu ma receipt, razem z wywołaniem 1 w A i D, ponowienie nie
istnieje: porażka transportu na wywołaniu 2 po receipcie wywołania
1 czyni przebieg brakującym od razu, a zamrożony draft nigdy nie
jest użyty ponownie pod ponowionym drugim wywołaniem ani losowany
ponownie pod ponowionym pierwszym wywołaniem, bo każdy wybór
wybiera. Timeout nigdy nie jest ponawiany, z tokenami albo bez,
a porażka po starcie generowania nigdy nie jest ponawiana;
przebieg jest brakujący od razu, bo wolna próba zastąpiona szybką
to wybór nawet wtedy, gdy tokeny jeszcze nie wróciły. Dopiero wtedy
przebieg jest brakujący z kodem powodu z zamrożonej listy
provider_error, harness_error, timeout albo unlabelled. Liczby prób
i ponowień są raportowane per ramię i kategoria z mianownikami,
a etykieta wrażliwości jest liczona z każdym ponowionym przebiegiem
liczonym jako brakujący według tabeli nakładek niżej; kolejność
nakładek rozstrzyga etykietę finalną i obie etykiety są raportowane.
Błąd schematu nigdy nie jest brakujący; jest niepoprawny i zostaje
w mianowniku. Zadanie jest kompletne tylko, gdy wszystkie 4 ramiona
i wszystkie 3 przebiegi na ramię są obecne i oznaczone; zadanie
z jakimkolwiek brakującym albo nieoznaczonym przebiegiem jest
niekompletne, kropka. Etykiety decyzji wolno przypisywać tylko, gdy
co najmniej 108 ze 120 zadań jest kompletnych i co najmniej 27
z 30 zadań jest kompletnych w każdej kategorii. Te progi są
konieczne, nigdy wystarczające, bo braki zależne od ramienia pod
nimi potrafią ruszyć estymatę bardziej niż twierdzony efekt. Zbiór
analizy to dokładnie zadania kompletne, z równymi wagami kategorii
zdefiniowanymi w sekcji siatki, a każdy przedział decyzji, p-wartość
permutacji i wynik poboczny są liczone na tym zbiorze. Poniżej
któregokolwiek progu wyniki są opisowe z mianownikami i żadna
etykieta nie jest przypisywana żadnemu kontrastowi.

Wrażliwość na braki jest zamrożona i bramkuje każdą etykietę. Dla
każdego kontrastu 3 wielkości są liczone na wszystkich 120
zadaniach z równymi wagami kategorii, przebiegi zaobserwowane
zawsze trzymane jak zaobserwowane. Po pierwsze estymata punktowa
z brakami liczonymi jako niepoprawne, mianownik 1440 przebiegów,
liczba brakujących raportowana per ramię, kategoria i kod powodu.
Po drugie granice Manskiego: każdy brakujący przebieg jest
imputowany 0 dla granicy, która minimalizuje kontrast, i 1 dla
granicy, która go maksymalizuje, ramię po ramieniu, więc granice to
najszersze estymaty punktowe zgodne z przebiegami zaobserwowanymi
i żadnym założeniem o brakach w ogóle. Po trzecie estymata
z dostępnych przebiegów na zadaniach z co najmniej 1
zaobserwowanym przebiegiem w każdym porównywanym ramieniu, średnia
zadania z przebiegów zaobserwowanych. Konstrukcja, która wymusza tę
regułę, jest w kodzie mocy: 108 kompletnych zadań o różnicy 0 i 12
niekompletnych zadań, każde bez 1 przebiegu ramienia A przy
zaobserwowanej średniej A 0 i średniej B 1, daje estymatę
kompletnych przypadków 0pp, udział braków 0,83 procent, estymatę
z brakami liczonymi jako niepoprawne -10pp i granice Manskiego
-10pp do -6,667pp, więc etykieta kompletnych przypadków i granice
wskazują przeciwne kierunki. Odporność etykiety jest stosowana per kontrast po podziale
i regułach rodzin, w zamrożonej kolejności nakładek z akapitu
niżej, z przedziałem kompletnych przypadków i wszystkimi 3
wielkościami wrażliwości raportowanymi z mianownikami. Etykiety ograniczonego
niewykrycia, niepotwierdzenia i niezgodności Holma i przedziału są
niezmienione granicami i raportują je obok przedziału. Te same
granice są raportowane obok każdego wyniku pobocznego według
reguły wyników pobocznych wyżej, więc liczb bramki nie da się
tłumaczyć figurami, których granice nigdy nie dotknęły. Braki są też raportowane jako
własny wynik: odsetek braków per ramię i kategoria z mianownikami
oraz największa różnica odsetka braków między parą ramion
w punktach procentowych, opisowo, nigdy test, który pozwala
ignorować granice. Moc na podłodze 108 zadań jest niższa niż
w tabeli 120 zadań i raporty na podłodze muszą to mówić zamiast
cytować tabelę.
Nakładki stosują się 1 zamrożoną tabelą i produkują dokładnie
1 etykietę finalną. W v10 nie ma osobnej reguły odporności etykiety;
ta tabela to jedyna reguła nakładek, w tekście i w planie. Krok 1:
reguły partycji i rodzin dają etykietę bazową. Krok 2: tabela
Manskiego obniża ją, rozstrzygana granicami Manskiego i estymatą
brak-jako-niepoprawna na wszystkich 120 zadaniach z równymi wagami
kategorii, przebiegi zaobserwowane zostają jak zaobserwowane.
Przewaga praktyczna zostaje przewagą praktyczną tylko, gdy dolna
granica jest powyżej +10pp; spada do wykrycia o rozmiarze
niedowiedzionym jako praktyczny, gdy dolna granica jest
powyżej 0, ale nie powyżej +10pp, a estymata
brak-jako-niepoprawna jest dodatnia; inaczej spada do
nierozstrzygnięcia przy brakach zależnych od ramienia.
Wykrycie o rozmiarze niedowiedzionym jako praktyczny
i wykrycie wewnątrz marginesu równoważności zostają tylko,
gdy dolna granica jest powyżej 0,
a estymata brak-jako-niepoprawna jest dodatnia; inaczej
nierozstrzygnięcie przy brakach zależnych od ramienia. Szkoda jest
symetryczna na górnej granicy i ujemnej estymacie. Równoważność
zostaje równoważnością tylko, gdy obie granice leżą wewnątrz -5 do
+5pp; inaczej nierozstrzygnięcie przy brakach zależnych od
ramienia. Wykrycie albo szkoda wewnątrz marginesu są rozstrzygane
najpierw marginesem: jeśli obie granice leżą wewnątrz -5 do +5pp,
połowa równoważności stoi i etykieta to równoważność w 5pp ze
znakiem niepotwierdzonym, ilekroć połowa znaku pada, dolna granica
nie powyżej 0, górna granica nie poniżej 0 albo estymata
brak-jako-niepoprawna o przeciwnym albo zerowym znaku, a etykietę
wykrycia albo szkody wewnątrz marginesu trzyma tylko, gdy połowa
znaku też stoi; jeśli którakolwiek granica wychodzi poza -5 do
+5pp, etykieta to nierozstrzygnięcie przy brakach zależnych od
ramienia, cokolwiek robi połowa znaku. Więc granice -1 do +4pp
z estymatą -0,5pp na wykryciu wewnątrz marginesu dają równoważność
ze znakiem niepotwierdzonym, tą tabelą i żadną inną regułą.
Etykiety bez twierdzenia, ograniczone niewykrycie, niepotwierdzone
po Holmie i niezgodne Holm i przedział, są niezmienione krokiem 2
i raportują granice obok przedziału. Krok 3: wrażliwość ponowień
przelicza tabelę kroku 2 na tej samej etykiecie bazowej, z każdym
ponowionym przebiegiem liczonym jako brakujący obok przebiegów
brakujących, granice i estymata brak-jako-niepoprawna przeliczone
na wszystkich 120 zadaniach tak samo; przedział bazowy nigdy nie
jest przeliczany na mniejszym zbiorze kompletnym. Krok 3 to funkcja całkowita stosowana w tej zamrożonej
kolejności i dokładnie 1 gałąź odpala. Gałąź 1: etykieta bazowa
bez twierdzenia jest niezmieniona. Gałąź 2: jeśli etykieta
kroku 3 równa się etykiecie kroku 2, ta etykieta jest finalna,
razem z przypadkiem, gdy obie są nierozstrzygnięciem przy
brakach zależnych od ramienia, bo wrażliwość ponowień nie
zmieniła niczego poza tym, co braki już zmieniły. Gałąź 3: jeśli
krok 2 to nierozstrzygnięcie przy brakach zależnych od ramienia,
a krok 3 różni się od kroku 2, etykieta finalna to jedyna łączna
etykieta nierozstrzygnięcie przy brakach zależnych od ramienia
i wyborze ponowienia, cokolwiek twierdzi krok 3. Gałąź 4: jeśli
krok 2 to etykieta twierdzenia, a krok 3 to nierozstrzygnięcie
przy brakach zależnych od ramienia, etykieta finalna to
nierozstrzygnięcie przy wyborze ponowienia. Gałąź 5: jeśli krok 2
i krok 3 to różne etykiety twierdzenia, etykieta finalna to
nierozstrzygnięcie przy wyborze ponowienia. Krok 3 nigdy nie
wskrzesza etykiety usuniętej krokiem 2 i żadna gałąź nie
porównuje kroku 3 z etykietą bazową.
Etykieta bazowa, etykieta kroku 2, etykieta kroku 3 i etykieta
finalna są wszystkie raportowane, więc ścieżka obniżenia jest
widoczna i dokładnie 1 etykieta jest kiedykolwiek przypisywana.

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

Klasy etykiet są zamrożone w v12, więc krok 3 jest funkcją
całkowitą na każdej etykiecie, którą protokół produkuje, bez
etykiety spoza tabeli. Etykiety claim to dokładnie: practical
superiority, detected but within the equivalence margin,
detected size not proven practical, harm but within the
equivalence margin, harm, equivalence within 5pp,
equivalence within 5pp with the sign not confirmed,
equivalence within 5pp with detection not confirmed after
Holm i equivalence within 5pp with harm not confirmed after
Holm. Etykiety non-claim to dokładnie: bounded
non-detection, not confirmed after Holm i discordant Holm and
interval. Etykiety inconclusive to dokładnie: inconclusive
under arm-dependent missingness, inconclusive under retry
selection i inconclusive under arm-dependent missingness and
retry selection. Gołe detected nigdy nie jest produkowane:
przewaga praktyczna spadająca w kroku 2 spada do detected
size not proven practical po nazwie, a goły ciąg detected
gdziekolwiek jest odchyleniem protokołu. Ta sama tabela stoi
w planie, każda produkowana etykieta siedzi w dokładnie
1 klasie, a etykieta spoza tabeli jest odchyleniem protokołu,
nigdy przypisywaną przez analogię. Gałęzie kroku 3
rozstrzygają potem każdą kombinację: bazowa etykieta
non-claim jest bez zmian; równe etykiety kroku 2 i kroku 3
dają tę etykietę; krok 2 inconclusive z krokiem 3 różnym daje
łączną etykietę inconclusive under arm-dependent missingness
and retry selection; krok 2 etykieta claim z krokiem 3
inconclusive daje inconclusive under retry selection, w tym
krok 2 equivalence with the sign not confirmed; a 2 różne
etykiety claim dają inconclusive under retry selection, w tym
detected within the margin przeciw equivalence with the sign
not confirmed. Żadna kombinacja nie zostaje czytelnikowi
klasyfikującemu etykietę na czucie, a etykiety bazowa, kroku
2, kroku 3 i finalna są wszystkie raportowane.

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
jest lepsze, równe albo gorsze, i nie może być łączony z danymi v10.
Deterministyczny pilot harnessu (A 16/16, B, C, D 8/16) pokazuje tylko,
że kod punktacji działa; jego różnice są prawdziwe z konstrukcji.

Stan na 2026-12-30, nazwany stanem i nigdy wynikiem
skuteczności: zestaw zadań potwierdzających w v12 jeszcze nie
istnieje. Kandydacka pula zadań v1 osiągnęła w kalibracji sufit
40 z 40 poprawnych we wszystkich 4 ramionach i została odrzucona
do siatki, bo sufit nie pokazuje różnicy między ramionami
i nie dowodzi ani równości, ani przewagi. Kandydacka pula v2 jest
w budowie. Żadna pula nie jest danymi potwierdzającymi i żadne
zdanie tego protokołu nie twierdzi, że research-first działa, nie
działa albo równa się kontroli.

Stan pilota benchmarku v3 i sufitu pakietu na 2026-12-30, nazwany
stanem i nigdy wynikiem skuteczności. Pilot benchmarku v3
istnieje jako 16 briefów, po 4 na ukrytą kategorię, z rubryką
ślepą 0 do 2 na 4 wymiarach jakości, sumą jakości 0 do 8
i kosztem poza sumą jakości; dopasowanie artefaktu praktyka
to PASS 16 z 16 po fix10, z UNCERTAIN 0 z 16 i FAIL 0 z 16,
wobec 12 z 16 przed fix10; dossier gold zapieczętowane
0 z 16, projekt dossier istnieje tylko jako projekt,
labellerzy ludzcy skalibrowani 0, plik zadań
benchmark-v3-pilot-tasks.json sha256
caa51b21ef43925fe0c216bc7cc8187b44525edb11803f3b8cca2cbd68517867
i rubryka benchmark-v3-rubric.json sha256
e6eb3357a921f3fe7f1da29519aa586ee91cb20e87d09f65fb9f703b88921b9e
i żadne ramię na nim nie
ruszyło, więc planowany pilot 16 zadań,
4 ramion i 64 artefaktów się nie odbył i niczego o żadnym
ramieniu nie dowodzi. Sufit pakietu stoi jak zmierzony: w pilocie
modelu v2 odpowiedź gold stała dosłownie w pakiecie w 12 z 16
zadań, a ramiona A, B i C wszystkie miały 16 z 16, a kandydacki
pool v1 osiągnął 40 z 40 poprawnych we wszystkich 4 ramionach
w kalibracji i został odrzucony do gridu. Sufit pokazuje, że
zadania nie dyskryminują; nie dowodzi ani równości, ani przewagi,
a zestaw zadań potwierdzających w v12 jeszcze nie istnieje.
