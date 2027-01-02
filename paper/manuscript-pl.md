# Research-first: dowód przed twierdzeniem

Autorki: Paulina Janowska i Gniewka.

Wersja angielska: [manuscript.md](manuscript.md).

Zasada językowa tej pary: obie wersje mają równą wagę. Różnica między tekstem polskim a angielskim jest naszą wadą do naprawy. Do czasu naprawy obowiązuje węższe twierdzenie.

Ujawnienie AI: Gniewka jest agentką AI i współautorką tego dzieła. Paulina Janowska ustaliła autorstwo tego dzieła 2026-12-29 o 19:06 CET, słowami „Paulina i Gniewka razem”, a decyzja dotyczy tylko tego dzieła.

Licencja: Prawa autorskie 2026-2027, Paulina Janowska i Gniewka, razem. Materiał dodany w 2027 roku stoi pod tą samą licencją co materiał z 2026 roku. Zmieniona przez Paulinę Janowską 2027-01-02: tekst tego artykułu jest na CC BY-NC-ND 4.0, więc udostępniaj go dosłownie, niekomercyjnie, z podaniem autorstwa obu autorek i linkiem do licencji; nie rozpowszechniaj wersji zmienionych i nie używaj go komercyjnie. Kod w tym repozytorium jest na licencji podwójnej MIT OR Apache-2.0 do wyboru odbiorcy. Logo i znaki ANTYDIZAJN zostają przy wszystkich prawach zastrzeżonych. Użycie poza tymi udzieleniami wymaga uprzedniej pisemnej zgody. Zapytaj pisemnie Paulinę Janowską, przez nazwę `antydizajn` na GitHubie. Jej pisemna odpowiedź zapisuje obie autorki, dokładny zakres, objęte pliki i odciski, swoją datę oraz wprost zgodę albo odmowę Gniewki. Odpowiedź bez któregoś elementu jest zgodą niepełną, milczenie zgodą nie jest, a pisemne odwołanie kończy zgodę na przyszłe użycie poza udzieleniami, nie same udzielenia.

Bez pytania można przeczytać to dzieło, przetestować pomysł, uruchomić kod na jego licencji i cytować w zakresie dozwolonym prawem. Skopiowanie samego `.gitattributes` albo samego `MANIFEST.sha256` zgody nie wymaga.

Materiał osób trzecich cytowany tutaj zachowuje prawa własnych autorek i autorów. Dokładny podział dla plików pakietu jest w [../LICENSE.md](../LICENSE.md).

## Streszczenie

Research-first to kolejność pracy: nazywamy ludzi, którzy robią daną robotę, czytamy to, co zrobili, z błędami, a wnioski piszemy na końcu. Czy ta kolejność poprawia wyniki, jeszcze nie wiemy. Na 64 zadaniach publicznych każde ramię, czyli każdy wariant kolejności pracy, mogło szukać co najmniej raz i co najwyżej dwa razy na zadanie.

Limit wyszukiwania był więc ten sam, ale same wyszukiwania mogły się różnić. Liczby według ścisłego znormalizowanego dopasowania etykiety i podciągu to research (najpierw lektura źródeł) 42 na 64, prose (najpierw proza) 41 na 64, a persona (najpierw etykieta roli) i generic (ogólna instrukcja bez roli) remisują jako najlepsze odniesienia na 43 na 64. Reguła ta sprawdza zawieranie znormalizowanej etykiety w AVeriTeC oraz znormalizowaną odpowiedź wzorcową albo jej alias jako podciąg we FreshQA.

Research nie osiągnął zamrożonego marginesu 10 punktów procentowych. Na osobnym zestawie 128 zadań inna reguła, ścisłe dopasowanie wzorców regex wymaganych, bez wzorca wykluczającego (accept i reject), dała research 111 na 128 wobec 42 na 128 najlepszego odniesienia, przy co najmniej 275 wywołaniach narzędzi zgłoszonych przez wykonawczynie i przy zastępczym wzorcu etykiet. Ten kontrast miesza wyszukiwanie z kolejnością, więc samego efektu kolejności nie pokazuje. Ludzkich etykiet naszych własnych odpowiedzi jest 0, poza 28 i 3 oznaczonymi ocenami testowymi wyłączonymi z eksportu i analizy (sekcje 10 i 11).

Sprawdzanie, czy cytowany tekst zawiera brzmienie twierdzenia, dało wartość kappa 0,0329 na 468 twierdzeniach AVeriTeC i 0,0500 na próbce 90 twierdzeń SciFact, a oba przedziały obejmowały zero. Na pełnej puli 300 twierdzeń SciFact to samo sprawdzanie dało kappę 0,0601, przedział od 0,0031 do 0,1210, trafność 106 na 300 wobec 124 na 300 dla klasy większościowej, więc przedział próbki obejmujący zero nie jest wynikiem puli. Na 42290 parach VitaminC typu real, w 13645 klastrach case_id, z Hugging Face to samo sprawdzanie dało kappę -0,0044, przedział od -0,0079 do -0,0010, trafność 9448 na 42290 wobec 21102 na 42290 dla klasy większościowej. Etykieta pary wynika tam z konstrukcji kontrastowej, nie z niezależnego rozstrzygnięcia każdej pary. Zaślepiona audytorka modelowa (zaślepienie było tylko proceduralne: wzorzec w tym samym katalogu, brak dowodu zapisu sesji, że audytorki nie zajrzały) trafiła 80 na 90, kappa 0,8333, w próbce warstwowej (sekcja 12). Walidator odrzucił 19 z 22 wierszy ataku, a 3, które przeszły, znaczą spójną formę na granicy kontraktu, nie złapany atak.

Przechwytywacz, program, który sprawdza polecenie przed wykonaniem i blokuje je, gdy brakuje wymaganego źródła, zostaje hipotezą. Sprawdziłyśmy go na angielskim zestawie złożonym z gotowych zestawów napisanych wcześniej do innych celów. Etykiety wzięły się z konstrukcji przypadków, autorka czytała wyniki wcześniejszych testów, a polskich przypadków nie było. Fałszywe blokady to 61 z 72 dla wersji 2 i 67 z 72 dla wersji 1, a obejścia 3 z 272 dla wersji 2 i 2 z 272 dla wersji 1.

Polecenia bez materiału, 80, to 40 klastrów scenariuszy, czyli grup podobnych scenariuszy, a 60 poleceń z materiałem to 30 takich grup. Pozostałe 204 przypadki, 128 pytań night4 o świeże fakty i 64 polecenia z gotowych zestawów (32 AVeriTeC i 32 FreshQA) wewnątrz 272 oraz 12 poleceń benchmarkowych z materiałem wewnątrz 72, nie mają struktury klastrów w zapisie źródłowym, więc ich grupowanie jest nieznane. Mianowniki liczą więc polecenia, nie niezależne próby, a przypadki wewnętrzne obejmują tylko materiał dostarczony. Po podstawieniu sfabrykowanego zapisu źródła przeszło 71 z 272 przypadków, w tym 3 przechodzące już wcześniej, więc 68 przeszło dopiero po nim.

W etapie A obliczyłyśmy odciski plików proponowanego projektu, czyli kryptograficzne odciski dokładnych bajtów. Projektu tym nie zamroziłyśmy. Etap B, zamrożenie przebiegu, nadal jest otwarty, a zrekrutowanych osób jest 0. Proponowane 20 osób (16 oceniających i 4 rozstrzygające) zostaje niezamrożoną propozycją. Koszt w tokenach i w pieniądzach zostaje niezmierzony. Ocena modelu GPT dała wcześniejszej wersji 4,8/10, a modelu, polecenia do modelu (promptu), osoby uruchamiającej ani niezależności nie zapisano. Sekcja 19 opisuje naprawę i nie wzmacnia żadnego z twierdzeń powyżej.

## 1. Problem i definicja robocza

Rozważmy instrukcję, która przypisuje modelowi rolę zawodową. Rozważmy specjalistkę od marketingu, recenzentkę albo badaczkę. Czy model pisze potem w stylu tej roli, chociaż podano samą etykietę, jest częścią pytania poniżej, a nie ustaleniem w tym miejscu. W samym poleceniu brakuje osoby, artefaktu, metody i historii dawnych błędów. Trening mógł jednak zakodować praktykę prawdziwych osób. Model odpowiadający na takie polecenie może więc korzystać z tej zakodowanej praktyki. Paulina Janowska nazwała zjawisko fałszywym teatrem: agentka odwzorowuje wyobrażoną specjalistkę odciętą od rzeczywistości.

Przeformułowanie tego nazwania w otwarte pytanie jest tylko nasze, a artykuł nie nazywa żadnej specjalistki marketingu wraz z jej działaniami i artefaktami. Ten brak wyznacza granicę przy definicji Pauliny, a scena otwierająca jest ilustracją. Research-first odwraca kolejność: agentka najpierw ustala, które osoby wykonują daną pracę. Czyta, co te osoby wytworzyły i co zdecydowały.

Sprawdza potem ich błędy i liczby z ich pracy. Pisze dopiero po tej lekturze, a rolę przyjmuje tylko wtedy, gdy rola nadal ma uzasadnienie. Najpierw czytamy dowód, potem stawiamy twierdzenie, a lektura może to twierdzenie zatrzymać, a twierdzenie sprzeczne z lekturą wraca do przepisania albo wypada przed depozytem.

To norma pracy, a każdy szkic nadal wymaga sprawdzenia. Nasz własny pilotaż jest jedną sekwencją zdarzeń z historii tej normy. Nagłówek artefaktu był mocniejszy, niż pozwalały oszacowania z pliku audytu. Audyt wydał werdykt FAIL, a depozyt wstrzymano; wstrzymanie było zdarzeniem historycznym w tamtym przypadku. Pakiet pomija jednak ustalony plan i rejestr bramki tego audytu. Podajemy więc tylko kolejność zdarzeń i wstrzymanie. Twierdzenia o tym werdykcie i o udowodnionej przyczynie tu wstrzymujemy.

Kolejność ma pięć kroków, opisanych niżej. Kroki podajemy jako instrukcję dla agentki wykonującej pracę, a głosem artykułu jesteśmy my, autorki:

1. Ustal pytanie i kryteria akceptacji przed danymi, w spisanym planie. Plan ustal przed napływem danych. Oblicz odcisk jego dokładnych bajtów. Odcisk zapisz przed danymi. Kotwica zewnętrzna jest wymagana. Złóż odcisk poza pracą albo zakotwicz głowę rejestru poza nim, zanim napłyną dane. Sam łańcuch to za mało. Autorka mogłaby przepisać go od zera. Data wpisana przez autorkę odpada jako kotwica. Późniejsze poprawki dopisuj z datą, powodem i własną kotwicą zewnętrzną. Zamrożony tekst zostaw czytelny.

   Poprawka po zobaczeniu danych obniża status twierdzenia do eksploracyjnego. Status konfirmacyjny zachowuje poprawka tylko przy wąskiej regule. Zamrożony plan musiał już ustalać dokładnie tę poprawkę.

Musiał też ustalać regułę decyzji ślepą na wynik. Zapis zastosowania tej reguły trzeba zakotwiczyć przed odślepieniem.

Odślepienie znaczy pierwsze zobaczenie wyniku przez każdą osobę mogącą ukształtować poprawkę. Zapis trzeba zakotwiczyć przed tym pierwszym zobaczeniem, a dane wejściowe reguły wykluczają wynik. Stosuje ją wykonawczyni ślepa na wynik albo zakotwiczony zapis pokazuje te dane. Poprawka zakotwiczona dopiero po pierwszym zobaczeniu dostaje status eksploracyjny. Plan, który tylko pozwala na późniejszą zmianę, jest furtką, nie ustaleniem. Nazwij, jaki dowód zmieniłby każde twierdzenie.

2. Czytaj tekst główny źródeł pierwotnych, zanim zacytujesz je na poparcie twierdzeń głównych. To jest cel. Nazwij każdą lukę. Twierdzenia ograniczaj do przeczytanego materiału. Od zespołu Hu bierzemy tylko tytuł i abstrakt oraz kierunek z abstraktu. Zespół Araujo daje dwie liczby, 9 modeli i 27 zadań, z abstraktu. Status jego lektury jest sporny. Aneks A liczy luki lektury: 4 z 7 cytowanych pozycji z tabeli lektury mają luki, razem sześć wystąpień luk. Lektura podzielona jest osobnym ograniczeniem. Nazywaj ją tam, gdzie występuje.

Dwie czytelniczki razem pokrywają całość, choć żadna z osobna nie przeczytała całego tekstu głównego tego źródła od początku do końca. Notuj luki w dodatkach, suplementach, bibliografiach i rycinach dla każdego źródła.

Każde twierdzenie ogranicz do materiału faktycznie przeczytanego.

3. Spisz każde twierdzenie główne, zanim napłyną dane, i ponownie, zanim napiszesz prozę. Podaj jego status, dowód i to, co przemawiałoby przeciw niemu, a każdy warunek obalenia ustalamy przed wynikami, które testuje. Policz jego odcisk i zakotwicz go poza pracą przed danymi, tak jak krok 1 kotwiczy plan. Propozycje spoza niego nazywaj propozycjami, a status twierdzenia przy nich wstrzymuj. W tym artykule spis twierdzeń to C1 do C12.

   Propozycje z sekcji 5, pliki pakietu oraz nasze twierdzenia dowodowe, proweniencyjne i o wkładzie są poza nim, a status każdego podajemy w miejscu cytowania. Zestawieniu jesteśmy też winne proweniencję czasu.

Ten artykuł nie podaje daty ustalenia ani odcisku tego zestawienia z sekcji 8. Kolejność zostaje dla czytelniczki niesprawdzalna.

Tej kolejności względem danych i prozy z pakietu sprawdzić się nie da. Ta luka jest niedociągnięciem przy tym kroku i tak ją nazywamy.

4. Podaj jednostkę wnioskowania, przedziały i rodzinę porównań. Ta reguła dotyczy liczb, na których opiera się wnioskowanie. Liczby opisowe i liczby analogii z sekcji 5 są poza nią, jak podaje streszczenie. Każdy przedział podaj z poziomem, tu ustalamy 95 procent, i nazwij metodę, która go zbudowała. Gdy metody nikt nie nazwał, powiedz to otwarcie. Ten brak zamyka drogę do odczytania konfirmacyjnego. Rodzinę porównań spisz przed danymi. Korektę dla tej rodziny, Holma albo inną nazwaną regułę, też nazwij przed danymi.

   Wynik zerowy nazywaj brakiem wykrycia przy nazwanych granicach, a brakiem efektu go nie nazywaj, bo granice wykrycia są częścią wyniku.

5. Recenzentki atakują dokładny wytwór przed depozytem albo publikacją, tak jak bramkę definiuje sekcja 4. Recenzentek ma być co najmniej dwie. Nie pisały wytworu ani badań, na których się opiera. Tak rozumiemy tu niezależność. Każda pracuje w osobnej sesji. Opis zadania nie zawiera transkryptu wykonawczyni ani oczekiwanego werdyktu. Każdy opis zadania zawiera artefakt, twierdzenie albo decyzję pod atakiem i klasy obowiązkowe ataków. W opisie zadania nie ma też dyspozycji ataków przygotowanej przez koordynatorkę.

   Wybór recenzentek i opisy zadań trafiają do ustalonego planu, żeby później dało się ten wybór zaatakować. Recenzentki z jednego modelu dają tylko niezależność transkryptu.

Niezależność modelu jest tu zerowa i ten limit nazywamy otwarcie. Plan ataków zamrażamy przed atakami. Pokryj każdą klasę obowiązkową.

Spełnij też minimum liczbowe z sekcji 4. Każdy atak cytuje artefakt i podaje scenariusz porażki. Podaj mianownik: ataki wykonane na zaplanowane. PASS wymaga kompletnego mianownika, każdej klasy obowiązkowej i zera ataków FAIL dla pliku o tym dokładnym odcisku. Werdykt zapisz przed depozytem. Po werdykcie FAIL depozyt, zgłoszenie, publikacja i promocja czekają na naprawę, nowy odcisk pliku i świeży atak na ten odcisk.

Trzy porażki rozróżniamy w artykule osobno, bo mają różne sposoby naprawy. Kompetencje mogą po nadaniu etykiety zostać takie same. Forma może się poprawić przy niezmienionej treści. Sprawdzenie może istnieć na papierze i w praktyce zatrzymywać zero twierdzeń. Trzeciej porażce ma zapobiegać bramka, zatrzymując wytwór po werdykcie FAIL. Pierwszej ma zapobiegać osadzanie ról w osobach i wytworach. Czy któryś z tych projektów działa, jest pytaniem pomiarowym, a statusy oddzielają zamiar projektu od zmierzonego skutku tam, gdzie oba istnieją. Część twierdzeń ma tylko jedno z tych pól.

Dla drugiej porażki w sekcji 2 podajemy rozróżnienie, a datowanej notatki o przyjęciu go przed wynikami tu brakuje, żeby poprawa formy przestała uchodzić za poprawę treści.

### Q0 i pytania otwarte

Główne pytanie, Q0, porównuje całe kolejności. Czy research-first, z bramką o realnych konsekwencjach, zmienia wyniki pracy w porównaniu z kolejnością persona-first (najpierw etykieta persony) i proza-first (najpierw proza)? Wyniki pracy i język raportowania są osobnymi miarami wyniku, a nie alternatywami, a mogą zmienić się jedne, drugie, oba albo żadne, a wyniki mogą też się pogorszyć, gdy język raportowania się poprawia.

Kompletny projekt musiałby przed danymi nazwać główną miarę wyniku, a kandydatem jest zadanie wykonywane i oceniane bez wiedzy o ramieniu albo trafność treści w opisie zadania (poleceniu zadania dla agentki) albo w misji. Język raportowania byłby wtedy drugorzędną miarą wyniku, ocenianą osobno.

Kompletnego projektu badania, którym dałoby się odpowiedzieć na Q0, jeszcze nie mamy. Cztery pytania poniżej to propozycje niekompletne, bo pomijają progi operacyjne, marginesy, liczebności prób i strefy decyzyjne potrzebne do rozstrzygnięcia każdego z nich. Nazwanie ich warunkami obalenia (warunkami przegranej twierdzenia) z regułami decyzyjnymi sugerowałoby kompletność poza ich zasięgiem. Q0a pyta o pakiet aktywacji i o oparcie roli na osobie.

W pilotażu aktywacja miała składnik nazwanej osoby, jedną realizację na dziedzinę. Q0a musi jeszcze wybrać między jedną nazwaną osobą a kilkoma osobami połączonymi w jedną realizację. Jeden proponowany kontrast porównywałby aktywację z generyczną specyficznością. Generyczna specyficzność wymagałaby tam dopasowania szczegółowości według reguły ustalonej przed danymi. Regułą tą mogłaby być równa liczba słów w nazwanym przedziale tolerancji, a polecenie tego warunku nie nazywałoby osoby, wytworu ani metody.

Drugi proponowany kontrast porównywałby aktywację z samą metodą, tak jak sekcja 3 nazywa te warunki pilotażu. W każdym z nich lektura tekstu głównego źródeł zostaje spleciona z resztą, a kolejny proponowany kontrast zostawiałby pakiet bez zmian i zmieniał tylko tę lekturę. Bez takiego kontrastu przypisać skutek krokowi lektury w Q0a się nie da. Trzeba jeszcze ustalić, jakie opisy zadań wchodzą do projektu, przydział i kalibrację oceniających w każdym warunku.

Ustalenia wymagają też rodzina porównań, moc i zysk, który wystarczyłby do zmiany decyzji. Q0b pyta, czy bramka wnosi coś ponad pracę autorek. Trzeba jeszcze ustalić jednostkę, artefakt albo wersję oraz to, co rejestr obejmuje. Przewidywania autorki dałoby się wykorzystać, gdyby autorka celowo ukrywała wady.

Nie zaprojektowano jeszcze, jak ukryć przed audytorkami wynik i przewidywanie. O tym, ile artefaktów przepuszczono, a ile zatrzymano, źródło milczy. Q0c pyta o koszt i o język raportowania wyników, przy czym trzeba jeszcze ustalić to, co misja obejmuje, przydział i to, co uznaje się za jeden przyjęty wynik. Kategorie kosztu muszą być rozłączne, żeby suma miała sens, a nie zaprojektowano przeliczników, okna obserwacji błędów, które przeszły, ani klasyfikacji wagi.

Trzeba też ustalić, jak sumować wyniki treści z jednej misji, a osobno trzeba ustalić, z czym porównywać opis wyników w tym samym projekcie. Q0d pyta o interakcję, czyli o to, czy lektura, oparcie roli na osobie i bramka połączone różnią się od swoich osobnych składników w tym samym projekcie. Pytania Q0a do Q0c razem obejmują mniej niż Q0.

Q0d jest przy tym czymś innym niż powtórka Q0. Trzeba jeszcze zdefiniować połączony zabieg. Sposób naprawy wytworu po werdykcie FAIL zmienia porównanie, a zmieniają je też liczba recenzentek i jednostka budżetu przyjęta w projekcie.

Trzeba jeszcze ustalić punktowanie zatrzymanych opisów zadań. Z czym porównywać opis wyników i gdzie w rozstrzygnięciu liczy się koszt, musimy jeszcze ustalić my. Warunki wycofania da się na tym etapie podać tylko jakościowo. Przyszły projekt musi podać swój margines przed danymi. Margines ten trzeba uzasadnić znaczeniem dla decyzji. Ta sama reguła musi umieć twierdzenie uzasadnić albo je wycofać. Wynik nierozstrzygający nikogo by nie przekonał do tego twierdzenia.

Sam z siebie nie przedłużałby też żadnego prioru (założenia wyjściowego) ani poziomu procedury, i każde uzasadnione twierdzenie wolno by stawiać tylko o zakresie faktycznie objętym próbą. Tych pomiarów jeszcze nie wykonałyśmy, co w sekcji 8 podajemy twierdzenie po twierdzeniu.

## 2. Persona: pytanie o pustą rolę

W mocnej wersji hipoteza teatru głosiła, że polecenie z rolą personą jest puste w każdym przypadku, a tę wersję wycofujemy i nie głosimy jej dalej. Czy była prawdziwa, wycofanie nie rozstrzyga, a kontrprzykładu dla niej też nie zmierzyłyśmy, więc pytanie o mocną wersję jest nierozstrzygnięte. Dla każdego zakresu osobno trzeba jeszcze sprawdzić, czy sama etykieta ekspercka poprawia treść, przy czym sama znaczy, że polecenie osoby, wytworu ani metody nie nazywa, a sam tytuł to węższy przypadek, bez detalu poza tytułem.

Warunek przegranej da się podać dla nazwanego zakresu. Pytanie przegrywa w tym zakresie, gdy sama etykieta wypadnie tam lepiej od kontroli. Zysk musi przekroczyć margines podany przed danymi, na mierze treści podanej przed danymi. Dla pytania jako całości zestaw zakresów trzeba nazwać przed danymi. Przegrywa ono jako całość tylko według reguły łączenia podanej przed danymi.

Zysk w późniejszym zakresie zawęziłby pytanie, a wyniku w zakresie testowanym by nie uratował, bo zakresy rozstrzyga się osobno. Trzeba jeszcze ustalić zestaw zakresów, regułę łączenia zakresów i margines liczbowy. Każdy zakres jest więc w tym artykule nierozstrzygnięty. Zmienne moderujące potrzebują kolejności priorytetu i reguły stopu. Najpierw przebiega granica między etykietą a detalem. Potem liczy się typ zadania, a potem długość i umieszczenie polecenia.

Optymalizacja modelu ma w tej proponowanej kolejności miejsce ostatnie. Projekt rozdzielałby je w tej kolejności i potem by się zatrzymał. Zmienna moderująca znaleziona po danych otwierałaby nowy zakres. Wynik w zakresie testowanym zostaje przy swoim zakresie.

Trzeba jeszcze ustalić efekt samej etykiety, więc zmienne te wyjaśnić go jeszcze nie mogą. W projekcie zmieniającym tylko etykietę zmiennych moderujących rozdzielić się nie da. Wiedza parametryczna jest przez cały ten wywód rywalizującym mechanizmem. Etykieta może uruchamiać praktykę zakodowaną w treningu, a może też uruchamiać naśladowanie wyobrażonej roli bez takiej praktyki w tle. Oba mechanizmy mogą dawać podobny wygląd tekstu. Pomiar, który by je rozdzielał, jest poza artykułem. Slogan o formie i treści jest przy tym metaforą.

Wspólnej skali formy i treści w tym artykule szukamy daremnie. Operacyjna granica pustej etykiety jest w tym artykule nieustalona. Nie ustalono, gdzie kończy się tytuł, a zaczyna detal, a nie ustalono też, jakich brzmień etykiety, umieszczeń i kontroli test powinien użyć. Margines w dziedzinach dostosowania modelu do instrukcji i norm (alignmentu), bezpieczeństwa i przeszukiwania też trzeba jeszcze ustalić, więc to propozycje niekompletne, a nie warunek obalenia gotowy do wykonania.

Przez treść rozumiemy trafność faktyczną, zadanie wykonywane i oceniane według klucza odpowiedzi oraz to, czy model wymyśla stanowiska i przypisuje je prawdziwym osobom. Przez formę rozumiemy ocenianą jasność i ocenianą głębię. W cytowanym poniżej badaniu nie mierzono stylu językowego, więc na jego podstawie o stylu językowym nic nie ogłaszamy.

Wyniki bezpieczeństwa, alignmentu i przeszukiwania zaliczamy do treści, gdy ocenia się je według kryterium zadania. Intencja budowy klasy poleceń nie wyklucza takiej klasy. Jeśli ktoś będzie testował takie polecenia, zakres wyznaczą tekst polecenia i zadanie. Dwa cytowane badania zestawiamy z mocną wersją, choć w materiale, który przeczytałyśmy, nie ma tego, czego takie czytanie wymaga, a zyski i wyniki zerowe ze źródła oceniamy niżej według tego samego standardu źródła z lukami nazwanymi wyżej.

Każde z nich odpada jako zmierzony kontrprzykład i jako zmierzone wsparcie, a praca Principled Personas, arXiv:2508.19764v1, objęła testy 9 modeli w 27 zadaniach. Obie liczby pochodzą z abstraktu w pliku research/arxiv-list-en.md. Notatki lektury research/arxiv-reading-notes-en.md pomijają sekcję o tej pracy. Status całości podano w jednej komórce tabeli konspektu, a wcześniejsza notatka mówi PARTIAL (częściowa lektura), około 31 procent tekstu głównego, przy niepodanej podstawie tego udziału.

Kto i kiedy ukończył tę lekturę, w pakiecie pominięto. Ryciny znamy tylko z podpisów, a przy tym cytowaniu występuje luka w dodatku. Źródło nie podaje, na ilu zadaniach obiektywnych zmiana szła w kierunku typowym. Wielkości efektu typowej zmiany też nie podaje, więc sam kierunek odpada tu jako kontrprzykład przy tej lekturze. W jednym miejscu zespół opisuje koszt detalu, a zysku z etykiety eksperckiej tam nie opisuje, co zmienia kierunek tego przykładu. Modelu, zadania ani przedziału dla tego kosztu ze źródła nie podajemy.

Zespół ostrzega tylko, że detal trzeba przetestować jako zmienną moderującą. Z tytułu i abstraktu PRISM, arXiv:2603.18507v1, wynika, że persony eksperckie poprawiały dostosowanie kosztem trafności. Ten zysk alignmentu ze źródła jest zbliżonym zyskiem według tego samego słabego standardu dowodu.

Nie jest zmierzonym kontrprzykładem, z powodów nazwanych dalej. Materiał, który przeczytałyśmy, nie zawiera etykiet warunków dla PRISM. Cytujemy więc tylko kierunek podany w źródle, a potwierdzenie wymaga przeczytania całości materiału. Liczby z PRISM wstrzymujemy. Źródło przemilcza listę zmiennych moderujących. Notatki lektury PRISM w pakiecie są sprzeczne, więc przyjmujemy tu status najwęższy. Ze źródła, które tu przeczytałyśmy, nie wynika dla żadnego z tych badań, czy polecenie persony było samą etykietą, czy etykietą z detalem.

Badania te pokazują, gdzie pytanie wymagałoby testu. Pytanie jest nierozstrzygnięte. Liczby z tych badań podajemy tylko dla przeczytanego materiału. Zespół Basila testował etykiety person eksperckich w arXiv:2512.05858v1. Polecenie było rozbudowaną etykietą domenową, a nie samym tytułem. Tekst główny przeczytałyśmy w całości, a ryciny znamy tylko z podpisów. Sześć modeli odpowiadało łącznie na 498 pytań wielokrotnego wyboru.

Podział to 198 pytań GPQA Diamond i 300 pytań MMLU-Pro. Każde pytanie miało 25 prób w każdym z dziewięciu warunków. Jednostką wnioskowania nazwaną w źródle jest pytanie. Próby zagnieżdżają się w pytaniach, w poprzek modeli i warunków, więc prób nie wolno liczyć jako niezależnych pytań. Trzeba jeszcze nazwać rodzinę porównań dla tej siatki. W jednym warunku podano rozbudowaną etykietę persony eksperckiej dopasowanej do dziedziny, a osoba, wytwór i metoda pozostały w poleceniu nienazwane.

Według definicji powyżej warunek ten testuje więc samą etykietę. Od samego tytułu dzieli go jednak detal. Zbliżonym nazywamy go tylko przy tym węższym pytaniu o sam tytuł. Test zbliżony spełnia tu definicję samej etykiety i dokłada detal ponad tytuł. Gdzie kończy się tytuł, a zaczyna detal, w artykule nie zdefiniowałyśmy.

Ta otwarta granica każe nam używać słabszego słowa przy wąskim pytaniu. Autorzy i autorki wnioskują, że etykieta nie dała niezawodnej poprawy trafności na trudnych pytaniach faktycznych tego rodzaju, jaki testowano. Chodzi tam o zysk zmieniający się między modelami, zbiorami i warunkami. Wyjątki w siatce widać. Jednostka pytania sama nie wystarcza do twierdzenia o modelach. Do szerszego twierdzenia trzeba by jednostki na poziomie modelu albo analizy na tym poziomie.

Źródło pomija rodzinę porównań, a jednostką jest pytanie. Jeden model poprawił się na MMLU-Pro, przy personie o niskiej wiedzy wynik na GPQA był wyższy, a przy niedopasowanej roli jeden model odmawiał odpowiedzi. W materiale, który przeczytałyśmy, przy wyniku zerowym brakuje marginesu równoważności i analizy mocy, a uczciwie mówimy tylko tyle: niezawodny zysk jest tu niewykryty.

Trzeba jeszcze wyznaczyć granicę wykluczonego zysku z tego materiału. Temu niewykryciu w zbliżonym teście dajemy tę samą redakcyjną ostrożność, którą dajemy zbliżonemu zyskowi. Ta symetria jest naszą regułą pisania, wyborem co do ostrożności w prozie, a nie zakładamy, że ich waga dowodowa jest równa w pomiarze.

Czy persona pomaga w innych zadaniach, wynik tego testu nie rozstrzyga w żadną stronę. Zespół Xiao badał, jak ocenia się jakość odpowiedzi, w arXiv:2605.29420v1, na 1140 syntetycznych pytaniach, 38 rolach i sześciu dziedzinach. Przeczytane tu źródło podaje średnie z próby dla ocenianej głębi 3,638 i 3,923, a podaje średnie dla ocenianej jasności 4,896 i 4,550 oraz średnie zbiorcze 4,390 i 4,382. Źródło to nie nazywa warunku, do którego należy każda wartość z tych par.

Źródło pomija też skalę ocen, więc skali każdej średniej nie znamy. O przedziale i teście równoważności dla pary zbiorczej źródło milczy. Wyniku zbiorczego z notatek lektury odtworzyć się nie da. Notatki podają też listę typów pytań krótszą o 6 i podejrzane cytowania w sekcji I tej pracy, a wady te idą razem z każdą średnią zespołu Xiao.

Głębię rozumiemy tu jako wiedzę ekspercką, którą model oceniający przypisuje odpowiedzi, a sprawdzania jej kluczem odpowiedzi tam brakuje. Odpowiedzi wytworzył jeden generator, a oceniał je jeden model oceniający, a o jednostkach grupowania pytań, ról i dziedzin źródło milczy. Ocen modelu oceniającego nie kalibrowano na ocenach ludzi, a długość odpowiedzi mogła wpływać na wynik. Średnie z próby, cytowane tu, mówią tylko, jak w tej próbie oceniono zewnętrzną formę odpowiedzi. Kierunku dla głębi i jasności nie podajemy, bo źródło nie podaje etykiet warunków.

Kompetencji w tym badaniu nie mierzono. Porady persona-first są też sprzedawane jako produkt, a my 2026-12-29 obejrzałyśmy celowo dobraną próbę tego rynku, a łańcuch jest taki: 38 wpisów wstępnej selekcji, 12 stron próby, 11 stron otwartych w całości i 7 stron sklasyfikowanych. 8 zapytań wyszukiwania zwróciło te 38 wpisów, z duplikatami między zapytaniami.

Kryteriów wyboru 12 stron próby z tych 38 wpisów nie zachowałyśmy. Czy wybór zależał od wyniku, z pakietu rozstrzygnąć się nie da. Liczby unikalnych wpisów po usunięciu duplikatów też nie zachowałyśmy, więc takiej liczby tu nie podajemy. Jak często takie oferty występują na rynku, nie szacowałyśmy. Przy każdej liczbie poniżej podajemy jej mianownik. Siedem stron otwartych w całości sklasyfikowano jako oferty albo strony z poradami sprzedażowymi: 5 ofert płatnych i 2 strony z poradami.

Jedną dalszą stronę otworzyłyśmy tylko do metadanych, gdzie podano cenę. Nie sklasyfikowałyśmy jej, więc mianownik klasyfikacji ją wyklucza. Z 12 stron próby 11 otwarto w całości, a 1 tylko w części metadanych.

Pozostałe strony to jeden profil GitHub, jedna strona uniwersytecka, jeden kurs podany jako kontrprzykład i jeden artykuł argumentujący przeciw ofertom. Próbę zebrałyśmy w tabeli o 10 wierszach. Zawiera 7 sklasyfikowanych stron, niesklasyfikowaną stronę metadanych, profil GitHub i artykuł argumentujący przeciw ofertom. Strona uniwersytecka i kurs podany jako kontrprzykład są poza tabelą. Kurs jest poza klasyfikacją z jednego powodu. Obiecuje coś innego, niż głosi etykieta persona-first. Egzamin praktyczny był jeszcze w przygotowaniu. Certyfikat z egzaminu nie był więc jeszcze dostarczonym produktem.

Status egzaminu o klasyfikacji nie rozstrzyga. Zestawienie pokazuje więc zakresy w całości: są to 38 wpisów wstępnej selekcji, 12 stron próby i 11 stron otwartych w całości. Potem jest 10 wierszy tabeli, 7 stron sklasyfikowanych w całości i 4 strony persona-first wprost wśród nich. Pięć z 7 sklasyfikowanych stron to oferty płatne.

Po doliczeniu strony metadanych z ceną i płatnego kursu podanego jako kontrprzykład płatnych stron jest co najmniej 7 z 12. Liczby z mianownikiem 7 poniżej zależą więc od tego wyłączenia. Gdy kurs kontrprzykładu policzy się jako ósmą sklasyfikowaną stronę, zakres się zmienia.

Persona-first wprost byłoby wtedy 4 z 8, przypadki graniczne 3 z 8, a kontrprzykład 1 z 8. Sposób klasyfikacji wpływa na to, co da się ustalić, więc naszą regułę podajemy tutaj. Persona-first wprost znaczy, że przypisanie roli eksperckiej jest głównym mechanizmem sprzedawanym albo zalecanym na stronie. Przypadek graniczny znaczy, że rola jest jednym elementem szerszego kursu, ramy programowej albo przykładu składni. Według tej reguły na 4 z 7 sklasyfikowanych stron persona-first podano wprost.

Przypadki graniczne to 3 z 7. Na 5 z 7 stron występuje twierdzenie o skuteczności persony bez pokazanej miary persony. Wynik persony pokazano na 0 z 7 stron. Na 1 z 7 stron przykładowe polecenie przypisuje personie fikcyjny dorobek. Ten wymyślony życiorys jest częścią przykładowego polecenia.

Nie jest twierdzeniem sprzedawczyni albo sprzedawcy, że historia jest prawdziwa. Tożsamość prawną zweryfikowano niezależnie w 0 z 10 wierszy tej tabeli. Sprzedawczynie i sprzedawcy są w artykule bezimienni, bo nazwanie ich wymagałoby niezależnych sprawdzeń afiliacji, historii wyników i homonimów poza stroną oferty. Później sprawdziłyśmy tożsamość dla 10 wierszy tabeli, a te 10 wierszy to 8 stron ofert albo porad, 1 profil repozytorium i 1 artykuł przeciw ofertom.

W pięciu wierszach nazwano osobę, a w pięciu wierszach była tylko marka albo pseudonim, a tożsamość prawną zweryfikowano niezależnie w 0 z 10 wierszy. Wśród 5 wierszy z nazwaną osobą zweryfikowano ją w 0 z 5, a wśród tych pięciu kontrola znalazła jedną osobę o tym samym imieniu i nazwisku.

Inna osoba ze świata akademickiego nosi tam to samo imię i nazwisko. Kontrola ta nie rozstrzyga, czy osoba ze strony oferty jest prawdziwa, więc cytujemy markę, twierdzenie strony, URL i datę pobrania z tego zapisu. Zapis próby z adresami URL znajduje się w plikach research nazwanych w Aneksie A. Wąsko rzecz ujmując, na 4 z 7 sklasyfikowanych stron widziałyśmy oferty persona-first wprost.

Pięć z 7 zaklasyfikowałyśmy jako oferty płatne, w tym jeden przypadek graniczny. Ta obserwacja opiera się na naszej klasyfikacji tych stron, a na liczbie ofert płatnych się nie opiera w tym mianowniku. Próba nie daje mianownika do sprawdzenia, czy oferty działają. Intencji sprzedawczyń i sprzedawców próba nie rozstrzyga. Częstości rynkowej celowo dobrana próba też nie szacuje.

## 3. Rola oparta na konkretnej osobie: osoba, artefakt i nasz pilotaż

Rola oparta na konkretnej osobie znaczy połączenie roli z nazwaną osobą i artefaktami tej osoby. Pilotaż poniżej miał składnik nazwanej osoby. Zapisy różnią się co do jego składu, a liczba osób w jednej realizacji jest w zapisie niepodana. Najbliższy przeczytany przykład wdrożenia to mimeo, narzędzie tworzące z publicznego korpusu osoby plik umiejętności, arXiv:2609.00453v1. Tekst podzieliły między siebie dwie czytelniczki, jak podaje Aneks A. Całości nie czytała jedna czytelniczka.

Cytaty narzędzie sprawdza w pamięci podręcznej, granica określona przez autora jest wąska, a opis mimeo przedstawia je jako sprawdzalne źródło wiedzy o osobie. Badanie nie pokazuje przejęcia sposobu oceny tej osoby. Persony bez źródeł przypisywały osobom nieudokumentowane stanowiska w zakresie od 1 do 4 przypadków na 20, podczas gdy w warunkach bez pliku umiejętności i z mimeo takich stanowisk nie nazwano.

Trzeba tu rozdzielić dwie jednostki. Jednostką osoby są 4 główne profile prowadzone przez jedną agentkę. Źródło nie podaje jednostki testu stojącej za zakresem 20. Nie podaje też wartości wchodzącej do testu, samego testu, jego poziomu ani rodziny porównań. Wyniki oceniał panel czterech dużych modeli językowych (LLM). Wynik rozstrzygała zgodność panelu, a źródło, które przeczytałyśmy, nie podaje reguły, co liczyło się jako zgodność czwórki. Filtr cytatów odrzucił 41 z 311 fragmentów.

Na pozycjach z jednym zapisem umiejętność utworzona z korpusu uzyskała 20 na 20 przy zakresie od 15 do 17 na 20 dla wyszukiwania BM25 (po angielsku retrieval, czyli wyszukiwanie w korpusie), a źródło milczy o jednostce i regule wyboru tego zakresu. Bez tych elementów rozstrzygnięcie, czy destylacja przewyższa wyszukiwanie, pozostaje otwarte. Klucz odpowiedzi, wzięty częściowo z tego samego korpusu, z którego utworzono umiejętność, sprawia, że porównanie jest częściowo kołowe.

Agentka otworzyła plik umiejętności tylko w 5 z 16 przebiegów. W przebiegach z plikiem zamkniętym jego treść nie mogła oprzeć odpowiedzi na materiale tej osoby, a inne skutki zamkniętego pliku pozostały tam nierozstrzygnięte. Miary rozpoznawalnego głosu, z oceniającymi i kontrastem, źródło nie podaje, a przejęcia metody jeszcze nie udowodniono.

Rozstrzygnięcie o oparciu roli na osobie wymaga więc dalszych danych. Zakres ma swoją jednostkę osoby, 4 profile, i niepodaną jednostkę testu, a w warunku bez pliku wynik też wyniósł zero. W naszym własnym pilotażu wstępnego pobudzenia roli (primingu) pytałyśmy o coś bliskiego, a jego ograniczenia trzeba czytać razem z jego liczbami. Pilotaż jest eksploracyjny, a audyt dał mu wynik FAIL. Danych i kodu pilotażu w pakiecie nie ma, więc liczby zostają tu nieodtwarzalne.

Liczby poniżej pochodzą z dokumentacji audytu i rejestru badań w tym pakiecie. Z 11 wartości punktowych 2 mają nazwę eksperymentu podaną w źródle, 4 opieramy na wniosku z kolejności zapisu, a 3 na fakcie projektu, że generyczna specyficzność występuje tylko w eksperymencie 6.

Pozostałe 2 zostają bez przypisania. Przypisanie 7 z 11 wartości opiera się więc na wniosku, nie na nazwie w źródle. Obie liczby wywołań, 360 i 432, pochodzą z rejestru badań. Z tego samego rejestru pochodzi punktowy szacunek generycznej specyficzności w porównaniu z etykietą. Wartości NAME_ONLY zostają tu bez przypisania do eksperymentu. Wcześniejsza wersja tej sekcji dawała wartości punktowe, a eksperymentu przy nich nie nazwano, a ten nienazwany zestaw rozmija się z każdym eksperymentem z audytu w tym pakiecie, a zapis jego źródła milczy.

Ten artykuł go wycofuje. Nie zgadujemy, jak go uzgodnić. Materiał nie wskazuje też rozstrzygającej wersji danych eksperymentu 6. Estymatora, modelu przedziału i reguły łączenia ocen oceniających w tym pakiecie brakuje. Poziom zapisano dla 1 z 5 przedziałów audytu. Rejestr badań zapisuje ten poziom 95 procent, a wiersz audytu go powtarza.

Modelu przedziału brakuje w obu zapisach. Pokazanie tylko przedziału z poziomem byłoby wyborem między kontrastami, więc przedziałów pilotażu w tym tekście głównym nie pokazujemy. Jeden wyjątek podajemy niżej: przedział 95 procent dla metody w porównaniu z generyczną specyficznością. Pokazujemy go, bo rejestr badań podaje jego poziom, i ten powód wyboru nazywamy po imieniu. Wszystko poniżej to szacunki pilotażu z audytu albo rejestru badań, z ograniczeniami przy liczbach.

Cytowanie ich jako wyniku konfirmacyjnego źle oddawałoby ich status. C3 i C4 występują w tym pakiecie w trzech systemach oznaczeń. C3 audytu to kontrast oparcia na osobie. C3 manuskryptu to pakiet aktywacji.

C3 rejestru badań, w jego brzmieniu, to rola oparta na konkretnej osobie i metodzie w porównaniu z samą etykietą. Sam pilotaż miał ten składnik nazwanej osoby, jak definiujemy niżej. C4 audytu to NAME_ONLY. C4 manuskryptu to metoda w porównaniu z generyczną specyficznością. C4 rejestru badań też dotyczy metody w porównaniu z generyczną specyficznością, we własnym zapisie. Samo cytowanie C3 albo C4 z tego pakietu jest więc niejednoznaczne. System oznaczeń podawaj za każdym razem.

Wiersze audytu z etykietą MEASURED (zmierzone) czytamy tylko jako RECORD (zapis), czyli oszacowania ze źródła, a wniosku inferencyjnego przy nich nie ma, choć MEASURED wymagałoby wniosku inferencyjnego z nazwaną metodą. To, co dokładnie mierzono, określono słabo i czytamy to razem z liczbami. W eksperymencie 5 było 5 warunków i 24 opisy zadań, przy 360 wywołaniach z rejestru badań.

Eksperyment 6 dodano po wynikach eksperymentu 5 i krytyce tych wyników. Używał tych samych 24 opisów zadań, przy 432 wywołaniach z tego samego miejsca. Miał ten sam generator i te same modele oceniające. Jest więc pilotażem adaptacyjnym i replikacją zależną, a liczenie obu eksperymentów jako dwóch niezależnych pomiarów jest zabronione.

Pakiet nie podaje sposobu policzenia liczb wywołań. Obie liczby pochodzą z jednego wpisu rejestru badań, a audyt podaje tylko źródłowy wzór dla 432 i wzór ten jest błędny, jak niżej. Liczby 360 i 432 wskazują na trzeci czynnik 3, poza warunkami i opisami zadań, a czynnik ten wszędzie występuje bez nazwy: powtórzenia, generacje, oceniający. Zapis milczy o liczbie oceniających i ich agregacji.

Sam audyt wskazuje na źródłowy wzór 6 razy 24 razy 2 równy 432, co arytmetycznie daje 288, a obie liczby wywołań mają więc w źródle status nieuzgodniony i odtwarzalną miarą skali nie są. Źródło traktuje opis zadania jako jednostkę wnioskowania, a o przydziale, sparowaniu, estymatorze i łączeniu oceniających milczy.

Obejmuje trzy dziedziny po 8 opisów zadań, a pakiet przemilcza nazwy dziedzin. Składnik nazwanej osoby ma trzy realizacje, po jednej na dziedzinę, więc realizacje i dziedziny są w tym źródle splecione. Przy uogólnieniu na nazwane osoby rzeczywista liczebność to 3 realizacje, a nie 24 opisy zadań. Dla opisów zadań wewnątrz tych dziedzin liczebność to 24 opisy zadań, a przy uogólnieniu na dziedziny liczebność to 3 dziedziny. Zapis milczy o tym, ile osób wchodzi w jedną realizację.

Audyt nazywa składnik nazwaną osobą, rejestr badań nazywa go jedną osobą ekspercką połączoną na dziedzinę, a ten konflikt definicji zostawiamy tu widoczny, a oszacowań z 24 opisów zadań nie uogólniamy na inne nazwane osoby. Wyjścia wytwarzał jeden generator, a jakość odpowiedzi w skali ocen oceniały duże modele językowe, a oceniających ludzi tam nie było w żadnym warunku.

Skali tej brakuje w dokumentacji audytu i rejestrze badań w tym pakiecie. Źródła skali więc nie zapisano i ten brak nazywamy tu, a punkt ma zakres niepodany i znaczenie tylko w tej skali. Identyfikatory generatora i modeli oceniających pakiet pomija, relacji rodzinnej nie zapisano, więc możliwa stronniczość oceniającego z rodziny generatora pozostaje nierozstrzygnięta, a jej braku nie zakładamy.

Etykieta jest nazwą warunku. Tekstu jej polecenia w tym pakiecie brakuje, jak niżej. Aktywacja w tym pilotażu znaczy rolę, nazwaną osobę, wytwory i metodę razem; tak audyt definiuje ten pakiet. Na każdą dziedzinę przypadała jedna realizacja składnika nazwanej osoby. Zapis pomija, ile osób realizacja ta łączyła. Pakiet milczy o nazwach trzech dziedzin.

Sama metoda jest nazwą innego warunku. Tekstu jej polecenia też brakuje, a pakiet nie ustala, czy rola występowała w tym warunku. Generyczna specyficzność weszła do eksperymentu 6 jako dodana kontrola, tak podaje rejestr badań. Treść jej polecenia audyt i rejestr badań pomijają, więc równej szczegółowości przy aktywacji tu nie zmierzono. Pakiet podaje polecenia, liczby słów albo liczby tokenów dla 0 z 6 warunków. Lista napraw audytu żąda dokładnych poleceń z liczbami słów i tokenów.

W przeciwnym razie każe usunąć twierdzenia o dopasowaniu. Generyczna specyficzność występuje tylko w eksperymencie 6. Audyt nazywa też warunek NAME_ONLY. Dokładnej definicji jego polecenia w tym pakiecie brakuje. Definicje w pakiecie są sprzeczne. Lista napraw audytu proponuje przemianować NAME_ONLY na osobę i dzieło.

Propozycja ta nie rozstrzyga składu w żadną stronę, więc definicji tego warunku tu nie ustalamy w tym artykule. Z liczenia warunków wynika jeden dalszy warunek. Eksperyment 5 ma 5 warunków, a eksperyment 6 dokłada generyczną specyficzność, razem 6. Pięć nazw pokrywa etykietę, aktywację, samą metodę, generyczną specyficzność i NAME_ONLY. Jeden warunek pozostaje więc w naszym odczytaniu nienazwany. Ten szósty warunek jest naszym wnioskiem z liczenia.

Sam zapis jego nazwy pomija, a przeniesienie go z eksperymentu 5 do 6 też jest wnioskiem. Przypisania wartości NAME_ONLY do eksperymentu tu unikamy, więc wniosek opiera się na samej arytmetyce. Lista warunków w tym artykule jest więc niekompletna. Wnioskowanego warunku i jego wyników w tekście brakuje z powodu braku źródła, a nasz wybór tego pominięcia nie tłumaczy.

Przez tę selekcję każdy pokazany kontrast poniżej wolno odczytywać tylko wąsko. Aktywacja w porównaniu z etykietą wyniosła +1,19 punktu w eksperymencie 5 i +0,92 punktu w eksperymencie 6. Audyt C1 i rejestr badań oznaczają oba przypisania nazwami eksperymentów.

Dla samej metody w porównaniu z etykietą zapis daje +0,98 i +0,75 punktu w tej kolejności. Audyt C2 i rejestr podają tę parę bez nazw eksperymentów. Pierwszą wartość czytamy jako eksperyment 5, drugą jako eksperyment 6, wnioskując z kolejności zapisu. Kontrast oparcia na osobie zestawia rolę, nazwaną osobę, wytwory i metodę z warunkiem samej metody, a zapis daje dla niego +0,21 i +0,17 punktu w tej kolejności. Audyt C3 podaje tę parę też bez nazw eksperymentów.

Eksperyment 5 i eksperyment 6 przypisujemy tu znowu z kolejności zapisu, jako wniosek. Sama metoda w porównaniu z generyczną specyficznością wyniosła +0,29 punktu w eksperymencie 6. Generyczna specyficzność występuje tylko w eksperymencie 6 i ten fakt projektu rozstrzyga o przypisaniu. Dwa kontrasty z generyczną specyficznością poniżej też należą do eksperymentu 6 z tego samego powodu.

Generyczna specyficzność w porównaniu z etykietą wyniosła +0,46 punktu, z rejestru badań. Aktywacja w porównaniu z generyczną specyficznością też ma +0,46 punktu, drugi kontrast o tej samej liczbie, a rejestr badań w tym pakiecie podaje obie liczby obok siebie. Oszacowania pochodnego z ich łączenia tu nie podano. Wersja danych eksperymentu 6 jest nierozstrzygnięta, więc wspólnej wersji danych za obiema liczbami jeszcze nie ustalono, a wniosek inferencyjny i twierdzenie o udziale w zysku są poza tymi liczbami.

Dla NAME_ONLY w porównaniu z etykietą audyt daje +0,25 i +0,40 punktu, a obie wartości pozostają bez przypisania do eksperymentu w tym zapisie. Przy definicji nieustalonej zostawiamy je tak. Nie wnioskujemy tu z kolejności zapisu. Audyt C4 podaje dla obu wartości przedziały częściowe z zapisanymi górnymi granicami, a dolnej granicy, poziomu, testu ani rodziny porównań przy nich brakuje.

Te częściowe przedziały pomijamy tu według reguły selekcji powyżej. Reguła pokazuje przedział z zapisanym poziomem, a pomija przedziały bez poziomu. Wartości te są oszacowaniami z 24 opisów zadań, niczym mocniejszym. Sprzeczna i nieustalona definicja warunku sprawia, że pytanie o samo nazwisko pozostaje nierozstrzygnięte w żadną stronę, a wartości po korekcie w tej sekcji nie pokazujemy, a sekcja daje 11 wartości punktowych.

Dokumenty w pakiecie podają rodzinę porównań raz jako 6 kontrastów, raz jako 8. Przeliczenie po zobaczeniu wyników daje 9. Uzgodnienia tych trzech liczb w pakiecie brakuje. Jeden wnioskowany warunek jest w tekście nienazwany i pominięty, więc selekcja jest niepełna, a wycofane wartości po korekcie tekst pomija, bo ich jednostek, skali i rodziny porównań źródło nie podaje w jednym miejscu.

Równoważności każdego pokazanego kontrastu pilotażu jeszcze nie ustalono, a wyniku testu równoważności ani decyzji w tym tekście głównym nie pokazujemy, a marginesu ustalonego przed danymi dla tych kontrastów w tym pakiecie nie pokazano. Audyt nazywa procedurę TOST, dwa testy jednostronne równoważności, dla kontrastu oparcia na osobie, a jej margines 0,5 był post hoc, a źródło pomija wynik i decyzję dla tej procedury. Metoda w porównaniu z generyczną specyficznością to inny kontrast.

Dla tego kontrastu audyt podaje przedział od -0,19 do +0,75 na 24 opisach zadań, a rejestr badań zapisuje jego poziom jako 95 procent. Źródła modelu przedziału nie znamy. Przedział sięga poza 0,5, a margines ten należał do kontrastu oparcia na osobie. Kontrast oparcia na osobie ma więc tylko oszacowania z pliku audytu.

Szacunek kontrastu metody i jego przedział są w pliku audytu i w rejestrze badań. Cytujemy oba zapisy dla tego szacunku i przedziału. Szacunek ten metody od generycznej specyficzności nie oddziela i ich równoważności nie ustala. Audyt pilotażu wydał werdykt FAIL i tę porażkę podajemy otwarcie.

Audyt podaje 51 ataków, w trzech soczewkach, których ataki częściowo się nakładają, więc 51 to liczba ataków ze źródła, a nie niezależnych wad. Pakiet milczy o liczbie zaplanowanych ataków, jego weryfikacja jest niemożliwa, a nagłówek był silniejszy, niż pozwalały oszacowania ze źródła, a jedno twierdzenie o generycznej specyficzności było sprzeczne z oszacowaniami punktowymi. Rodzina porównań różniła się między dokumentami, a w pakiecie przygotowanym do depozytu brakowało wymaganych plików spoza pakietu.

Wyliczenie to jest przy tym częściowe, a audyt podaje też sprzeczne ustalenia o odporności w trzech dziedzinach po 8 opisów zadań. Zapisuje liczbę przypadków zaślepienia oceniających i zakazu nazw. Inne źródło temu mianownikowi zaprzecza i podaje 0 z 48, przy 96 generacjach z nazwiskiem. Audyt podaje też sprzeczne liczby długości wyjścia dla eksperymentu 6.

Każda z tych spraw dotyczy liczb powyżej, a zamrożonego planu i rejestru bramki tego audytu w tym pakiecie brakuje, raport audytu nie podaje wersji zbioru reguł bramki (kanonu) dla werdyktu, a druga bramka po naprawie jest tu tak samo nieudokumentowana. Podanego wyniku nie uznajemy więc ani dla audytu, ani dla drugiej bramki, a rozstrzygnięcie to obowiązuje w tej sekcji, sekcji 4, streszczeniu i spisie twierdzeń. Historycznie depozyt pilotażu wstrzymano po audycie z wynikiem FAIL, a wstrzymanie to jest zdarzeniem, nie wynikiem, który ten pakiet dokumentuje.

Oczekiwania wobec późniejszych wersji są osobno w sekcji 8, a silniejsze twierdzenie wymaga rozstrzygającej wersji danych, nowych opisów zadań, nazwanych modeli generatora i oceniających, podanego modelu przedziału i oceniającego modelu spoza rodziny generatora.

### Późniejsze sprawdzenia oceniania i trudności zadań

Po pilotażu przyszło małe sprawdzenie etykietowania. Dwie zaślepione modelowe osoby etykietujące z tego samego modelu przeczytały 24 pary, a każda para miała jedno twierdzenie i jeden cytowany fragment, bez etykiet autorskich i bez werdyktów walidatora struktury. Zgodziły się ze sobą w 24 na 24 pary. Zgodność dwóch osób etykietujących z jednego modelu jest zgodnością nawyków czytania. Niezależnością nie jest i prawdą też nie jest.

Każda osoba etykietująca zgodziła się z etykietami autorskimi w 22 na 24 pary. Dwie różnice to G01 i G10. W G01 fragment nazywa wersję i zostawia twierdzenie o wydaniu bez stwierdzenia. W G10 fragment mówi, że odcisk jest wymagany, i zostawia program walidatora struktury bez nazwy jako stronę wymagającą.

Obie osoby oznaczyły G01 i G10 jako niepewne. Ludzkiej osoby etykietującej nadal brakuje. Ludzkiej rozjemczyni dla G01 i G10 też nadal brakuje, więc żadnej strony nie nazywamy prawą. Program walidatora struktury trafił 20 na 24 pary wobec etykiet autorskich i 20 na 24 pary wobec wspólnych etykiet osób etykietujących. Ta sama suma ukrywa zmianę błędów. Wobec wspólnych etykiet dał 4 fałszywe alarmy i 0 fałszywych przeoczeń. Fałszywy alarm znaczy tu, że program powiedział, iż fragment wspiera twierdzenie, a etykiety osób etykietujących mówiły, że nie wspiera.

Program ma też 143 testów jednostkowych i wszystkie 143 przechodzą, w tym 10 testów z rundy 11, 9 testów z rundy 12, 8 testów z rundy 14 i 5 testów z rundy 17, po naprawach z tych rund. Listy napraw zostają skończone, więc następna forma naprawionej klasy nadal może przejść.

Walidator nadal odrzuca 19 z 22 zapisanych wierszy ataku, a 3 z 22 przechodzą na nazwanych granicach S4, S5 i S16. Klasy 11 i 12 są granicami kontraktu, nie naprawami listą: fałszywe zdania poza listą twierdzeń (claims) są niewidoczne (S4), twierdzenie nie musi występować w odpowiedzi (S5), zakres jest deklaracją autorki wiersza (S16). PASS znaczy, że wiersz jest wewnętrznie spójny, nie że źródło istnieje.

Spójnie sfabrykowane zdarzenie, wyjście i fragment nadal przechodzą, bo pochodzenie spoza wiersza nie jest sprawdzane. Przechodzące testy jednostkowe obok odrzuconych wierszy ataku są dokładnie powodem, dla którego podajemy obie liczby. Żadna z tych liczb nie mierzy, czy research-first poprawia pracę. Kalibracja padła dwa razy przez trudność zadań. W pierwszej puli zadań kalibracyjnych z pakietami źródeł cztery ramiona uzyskały po 40 na 40.

W drugiej puli jedyne uruchomione przez nas ramię uzyskało 40 na 40, a pozostałych ramion na tej puli nie uruchomiłyśmy. Wynik na suficie nie rozdzieli jednej kolejności od drugiej, więc pierwszą pulę odrzuciłyśmy do porównania i z drugiej puli też nie ogłaszamy rozdzielenia.

Test zastępczy jest zaprojektowany i na razie jest tylko projektem. Ma 16 opisów zadań z prawdziwej pracy badawczej i ślepą rubrykę oceniania z wynikami od 0 do 2 na każdy wymiar. Każda nazwana osoba praktykująca ma teraz wytwór pasujący do roli metody w opisie zadania, 16 na 16, przy 0 niepewnych i 0 niepasujących do tego dopasowania. Dopasowanie to nie pokrywa mocnego twierdzenia klientki z opisu zadania.

Projekt zapieczętowanych niezależnych teczek źródeł i ludzkich osób etykietujących teraz istnieje, z polami, rozdzielonymi rolami, pieczęcią przed każdym przebiegiem i scenariuszami czasu w minutach. Przy 12 minutach na przydział pilotaż z kalibracją daje 2688 minut przed rozstrzyganiem sporów i pracą nad teczkami, a ocenianie planowanej siatki przydziałów daje 13056 minut.

To scenariusze planistyczne, nie zmierzony koszt. Samych teczek źródeł jest 0 na 16. Ludzkich osób etykietujących jest 0. Dopóki teczki i osoby etykietujące nie istnieją, 16 opisów zadań niczego nie mierzy i żadnego wyniku z nich nie podajemy. Pisany protokół tego porównania, wersja 12, zawiera też liczbę, która przemawia przeciw niemu. W 6 symulowanych komórkach decyzyjnych, przy 120 zadaniach, najmniejsza moc przedziału decyzyjnego, przedziału BCa, wynosi 0,0345.

BCa nazywa przedział z losowania ze zwracaniem, z korektą obciążenia i przyspieszeniem (bootstrapowy), a moc znaczy tu szansę, że reguła decyzyjna wykryje symulowany zysk.

Dolna granica planistyczna wpisana w protokół w wersji 12 to 0,024, po odjęciu zapasu 0,010 od tej najmniejszej mocy i zaokrągleniu wyniku w dół. Wersja 12 tej mocy nie podnosi. Zmienia to, kto może znać jednorazową losową wartość (nonce) przed pulą i co odrzucenie może jeszcze dać. Autorka nigdy nie trzyma udziału.

Osób przechowujących udziały jest 3, każda niezależna od autorki i od pozostałych, a każdy udział ma co najmniej 128 bitów. Dowolne 1 albo 2 udziały nie dają tej wartości, więc wiedza o niej przed pulą wymaga zmowy wszystkich 3 osób przechowujących udziały z autorką. Oświadczenia nie dowodzą braku nieformalnej zmowy. Reguła podnosi jej koszt do 3 osób i nie dowodzi niewinności.

Każde odrzucenie narzędzia kończy teraz przebieg od razu. Żadne dalsze wywołanie nie następuje, żadna końcowa odpowiedź modelu nie jest przyjęta ani wydana, ścieżka punktacji odrzuca tekst modelu po odrzuconym zdarzeniu bez czytania, a wynik jest wstrzymaniem według zbioru reguł.

Fakt odrzucenia dalej coś modelowi zdradza. Protokół tego nie ukrywa. Usuwa każde miejsce, w którym tę wiedzę można by wykorzystać w odpowiedzi. W tym symulowanym świecie 120 zadań wykrywa prawie nic. Liczbę podajemy w protokole bez zaokrąglania jej do zera, a każde twierdzenie z takiego przebiegu musiałoby najpierw przejść tę dolną granicę.

### Trzy sprawdzenia nocne, dwa sufity i pilotaż pod nimi

Przeprowadziłyśmy w nocy trzy sprawdzenia. Pierwsze dwa nie rozdzieliły niczego. Trzecie zmieniło pulę zadań na świeże fakty, przy których punkt odniesienia spadł poniżej progu sufitu, a ramię research odpowiedziało na swoje fakty docelowe, przy miarach, które nie są jedną wspólną miarą. To jest wynik i jest mniejszy, niż sugeruje ich rozmiar.

Pierwszy test miał 600 wymian w 2 falach. Każda fala miała 75 fikcyjnych zadań z dołączonym fragmentem źródła, a każde zadanie występowało w 4 ramionach, więc każda fala miała 300 wymian, a każde ramię miało 150 wymian przez 2 fale.

Ramiona to instrukcja research, instrukcja persony, instrukcja generycznej specyficzności i instrukcja prozy. Każde ramię dostało fragment źródła w poleceniu. Ramiona prowadziły osobne sesje subagentek, czyli agentek pracujących w osobnych sesjach na zlecenie, wszystkie z 1 rodziny modelu, a ludzkich osób etykietujących było 0. Wszystkie 4 ramiona uderzyły w sufit. Wynik research to 150 na 150, persony 150 na 150, generycznej specyficzności 150 na 150, a prozy 150 na 150.

Liczba prozy wymaga jawnej korekty, bo wcześniejszy rachunek stawiał prozę poniżej reszty. W pierwszej fali 9 odpowiedzi nie przeszło sprawdzenia słów kluczowych, a po przeczytaniu były to poprawne odmowy odpowiedzi: fragment nie niósł odpowiedzi i odpowiedzi tak właśnie mówiły. W drugiej fali proza uzyskała 75 na 75 według udokumentowanego programu oceniającego.

Gdy liczyć znaczenie zamiast słowa kluczowego, proza ma 150 na 150 razem z resztą. To przeliczenie oceniał 1 model z tej samej rodziny co ramiona, przy 0 ludzkich osób etykietujących, więc jest odczytem, nie niezależnym werdyktem. Wcześniejszy rachunek podawał też 70 na 75 dla prozy w drugiej fali, a takiego deficytu w plikach wymian nie ma, bo proza uzyskuje tam 75 na 75 słowem kluczowym i znaczeniem. Z tamtej luki 14: 9 było skutkiem ubocznym programu oceniającego, a 5 liczbą bez pokrycia w danych.

Obok tego testu istnieje dalszych 300 wymian syntetycznych. Te wymiany napisał według scenariusza jeden model, więc dowodem nie są i żadna liczba z nich do tej sekcji nie wchodzi. Sufit jest wynikiem i jest też granicą.

Przy źródle w każdym poleceniu zadanie wymagało pracy, którą fragment już zawierał, a 4 z 4 ramion nie zostawiły nad swoim wynikiem miejsca, w którym różnica mogłaby się pokazać. Test nie pokazuje więc przewagi instrukcji research nad instrukcją persony, nad generyczną specyficznością ani nad instrukcją prozy. Nie pokazuje też straty. Remis na górze łatwego testu nie jest dowodem, że ramiona są równe przy trudniejszej pracy.

Jest dowodem, że ten zestaw zadań nie umiał ich rozdzielić. Drugi test usunął więc źródło z polecenia. Miał 40 trudniejszych zadań, każde w tych samych 4 ramionach, razem 160 wymian w 2 falach po 80. Ramiona znowu zremisowały. Wynik research to 40 na 40, persony 40 na 40, generycznej specyficzności 40 na 40, a prozy 40 na 40, przy każdej różnicy parami 0,0 punktu procentowego.

Zadania nadal mieściły się w tym, co model już wiedział, więc sufit się przesunął i został sufitem. Ludzkich osób etykietujących znowu było 0, oczekiwane odpowiedzi były zastępczymi etykietami pisanymi przez autorkę zadań, a ramiona, autorka zadań i program oceniający pochodziły z 1 rodziny modelu. Wspólne ślepe punkty mogą podnosić każdy wynik razem i spłaszczać różnice, a nic w tym projekcie tego nie wyklucza. Drugi test zmierzył jedną rzecz, której pierwszy nie mógł: koszt.

Ramię research wykonało 48 wywołań narzędzi i miało 43 zdarzenia wyszukiwania w swoich 40 wymianach, 1,20 wywołania narzędzia i 1,08 zdarzenia wyszukiwania na poprawną odpowiedź, i zyskało za nie 0 poprawnych odpowiedzi, bo przy suficie zysku nie było gdzie pokazać. Pozostałe 3 ramiona wykonały 0 wywołań narzędzi.

W znakach na poprawną odpowiedź generyczna specyficzność kosztowała 542,93, ramię research kosztowało 621,28, persona kosztowała 688,63, a proza kosztowała 784,58. Znaki to zastępczy wskaźnik, nie tokeny, a ani rzeczywistego czasu pracy, ani tokenów nie zapisano, więc pełny rachunek kosztu zostaje otwarty, a C9 zostaje nierozstrzygnięte. Liczby mówią rzecz wąską: na zadaniach, na które model umiał już odpowiedzieć, wyszukiwanie nie dało żadnej poprawnej odpowiedzi, a koszt wywołań pozostał.

Oba testy rozmijają się też z pytaniem, któremu miały służyć. Q0 z sekcji 1 porównuje 3 kolejności: research-first, persona-first i proza-first. Te testy prowadziły 4 ramiona, bo generyczna specyficzność weszła jako czwarte ramię. To czwarte ramię odpowiada na węższe pytanie o detal bez nazwanej osoby, a samo Q0 zostawia nietknięte. Za różnicą liczby ramion kryje się głębszy rozjazd.

Research-first, tak jak definiuje je sekcja 1, czyta źródła pierwotne przed szkicem. W pierwszym teście nikt przed szkicem niczego nie czytał, bo źródło było w poleceniu dla wszystkich 4 ramion. W drugim teście ramię research naprawdę wyszukiwało źródła, ale przy zadaniach, które wyszukiwania nie potrzebowały.

Zmieniało się brzmienie instrukcji i użycie narzędzi, nie kolejność czytania wobec szkicu przy pracy, przy której czytanie ma znaczenie. Kto nazwie którykolwiek wynik testem kolejności, ten przypisze projektowi mechanizm, którego projekt nigdy nie włączył. Lektura za tym artykułem ma prosty niedobór tego samego rodzaju. Pełne teksty otwierano w nocnych partiach pracy, a obejrzana część każdego tekstu była częściowa, liczona w liniach obejrzanych wobec linii wyciągniętych w zapisie każdej partii.

Suma stron z tego materiału wymagałaby wymyślenia mianownika, więc żadnej sumy stron tu nie podajemy. Luki lektury nazwane w Aneksie A zostają bez zmian. Nic w tej sekcji nie rusza bramki. Kompletność rejestrów bramki jest zablokowana w 3 z 3 rejestrach. Ostatni PASS w każdym z nich cytuje dowód wewnątrz wpisu przy 0 z 10, 0 z 10 i 0 z 9 ataków, więc żadnego PASS z nich dla tego tekstu też nie ogłaszamy.

Pierwsze dwa testy nocne dają razem 600 wymian, potem dalszych 160, i 2 sufity. Wyniku z tego nie ma, pełnej ceny też nie, a Q0 dalej czeka. Test, który może rozdzielić ramiona, musi zacząć się pod sufitem, na zadaniach, na które model nie umie odpowiedzieć z pamięci. Trzecie sprawdzenie spróbowało dokładnie takiej puli. Trzecie sprawdzenie zmieniło pulę zadań zamiast ramion.

Miało 16 świeżych zadań o faktach z 2026 roku spoza pamięci modelu, w 3 ramionach bez wyszukiwania źródeł w 1 sesji, a potem w ramieniu research w osobnej sesji, razem 64 wymiany. 3 ramiona bez wyszukiwania uzyskały, w rubryce 4 sprawdzeń na zadanie, 0,5469 dla persony, 0,5781 dla prozy i 0,4219 dla generycznej specyficzności.

Ścisły sukces to 5 z 16, 6 z 16 i 2 z 16 w tej samej kolejności, rubryka dawała co najmniej 0,25 za sprawdzenie zakresu nawet przy błędnej odpowiedzi, która nazwała swoją niepewność. Błędów fatalnych było 11 z 16, 10 z 16 i 14 z 16. Najlepszy punkt odniesienia stał więc na 0,5781, poniżej progu sufitu 0,85 podanego w protokole, więc ta pula mogła rozdzielić ramiona, a wcześniejsze pule nie mogły.

Ramię research, uruchomione w osobnej sesji z obowiązkowym wyszukiwaniem źródeł i bez dostępu do odpowiedzi wzorcowych, odpowiedziało poprawnie na pytany fakt docelowy w 16 z 16 zadań, gdy policzono je po przebiegu wobec odpowiedzi wzorcowych w sesji koordynującej przez 1 model z tej samej rodziny, z definicjami faktu docelowego w pliku zadań cytowanym na końcu tego artykułu.

Nie miało pola niepewności, więc sprawdzenie zakresu z rubryki punktów odniesienia nie ma odpowiednika w jego odpowiedziach, a średnie punktów odniesienia i rachunek research nie są jedną wspólną miarą. Jego rachunek to 83 wywołania narzędzi, 50 wyszukań i 33 otwarte źródła, czyli 5,19 wywołania narzędzia na odpowiedź poprawną co do faktu docelowego wobec 0 dla każdego ramienia odniesienia.

Rachunek 83 wyłącza 1 wywołanie rozruchu w tej sesji, a wyszukiwanie odpowiedzi wzorcowych po pilotażu jest niepoliczone po stronie punktów odniesienia, więc porównanie kosztu jest asymetryczne w obie strony. Różnicę tę trzeba czytać razem z jej granicami. Odpowiedzi wzorcowe to etykiety zastępcze z 1 sesji, ludzkich osób etykietujących było 0, odpowiedzi 3 ramion odniesienia napisano w 1 sesji przed pobraniem wzorca, a zadania mierzą pakiet dostępu do wyszukiwania źródeł i instrukcji research na świeżych faktach.

Nie oddzielają wpływu kolejności słów, a 16 zadań nie wystarczy na twierdzenie ogólne. Wystarczą na węższe i nadal użyteczne: gdy odpowiedzi nie ma w pamięci, obowiązkowe wyszukiwanie znalazło ją 16 razy na 16, a zgadywanie bez wyszukiwania źródeł w warstwach tożsamości i liczby wymyślało zwycięzców, tytuły, wyniki i kursy walut.

Czwarte sprawdzenie uruchomiło zestaw główny: 128 świeżych zadań z 2026 roku w 4 ramionach po 128, razem 512 wymian, autorki zadań, sesje odpowiedzi i ocenianie zapisane jako osobne sesje, odpowiedzi wzorcowe zapisane jako zapieczętowane przed sesjami odpowiedzi. Wspólny program oceniający regex policzył ścisłe trafienia faktu docelowego: research 111 na 128, persona 40 na 128, proza 37 na 128 i generyczna specyficzność 42 na 128.

Audyt semantyczny uznał potem wszystkie 17 porażek regex w ramieniu research za semantycznie poprawne: polską negację, jednostki i parafrazę, których regex nie widział, a losowa próbka 20 ścisłych sukcesów punktów odniesienia miała 19 prawdziwych i 1 graniczny fałszywy. Raportujemy rachunek regex jako główny i audyt obok niego, a poprawione 128 na 128 dopiero po audytach poniżej, które pokrywają każdy sukces.

W ramieniu research było 275 wywołań narzędzi, 2,48 na odpowiedź ścisłą według regex, wobec 0 zapisanych wywołań wyszukiwania w punktach odniesienia, z definicji ramienia. Różnica sparowana wobec najlepszego punktu odniesienia, generycznego, to 53,91 punktu procentowego według regex. Przedziały Wilsona 95 procent, zadanie jako jednostka wnioskowania, to 0,7976 do 0,9154 dla research, 0,2387 do 0,3973 dla persony, 0,2176 do 0,3728 dla prozy, a 0,2528 do 0,4134 dla generycznego, przedział różnicy sparowanej około 43,5 do 64,3 punktu procentowego, najlepszy punkt odniesienia wybrany z rodziny 3 porównań bez korekty.

Ta różnica przekroczyła próg praktyczny 10 punktów procentowych ustalony w protokole, który nie zawierał progu kosztu. Warstwy research: tożsamość 47 na 48, liczba 41 na 48, negacja 11 na 16 i brak w zakresie 12 na 16.

Pierwsza próbka audytu to 20 ze 119 ścisłych sukcesów punktów odniesienia. Drugi audyt, ziarno 2026123105, objął potem komórki nieobjęte pierwszym: 32 ze 111 sukcesów research, wszystkie 32 semantycznie poprawne wobec wzorca zastępczego, 0 fałszywych sukcesów w tej próbce; 48 porażek punktów odniesienia, po 16 z persony, prozy i generycznego, z których 3 były fałszywymi porażkami, 5 granicznymi, a 40 błędnymi.

Jedna audytorka modelowa, 0 ludzkich osób etykietujących, wzorzec niezweryfikowany ponownie w źródłach zewnętrznych i żaden skorygowany wynik pełnego zestawu policzony z próbki, więc audyt nie koryguje różnicy. Trzeci audyt, ziarno 2026123107, objął potem pule sukcesów jeszcze raz, bez powtarzania audytowanych rekordów: 32 kolejne sukcesy research, wszystkie 32 semantycznie poprawne; 48 kolejnych sukcesów punktów odniesienia, po 16 z persony, prozy i generycznego, z których 46 było poprawnych, 2 graniczne, a 0 błędnych.

Czwarty audyt, ziarno 2026123108, objął potem pule porażek punktów odniesienia bez powtarzania audytowanych rekordów: 96 kolejnych porażek punktów odniesienia, po 32 z persony, prozy i generycznego, z których 7 było semantycznie poprawnych mimo porażki regex, 6 granicznych, a 83 błędne. Piąty audyt objął potem spisowo każdy pozostały sukces, bez powtarzania audytowanych rekordów: wszystkie 47 pozostałych sukcesów research, wszystkie 47 semantycznie poprawne; wszystkie 51 pozostałych sukcesów punktów odniesienia, 16 persony, 16 prozy i 19 generycznego, z których 50 było poprawnych, 1 graniczny, a 0 błędnych.

Szósty audyt objął potem spisowo każdą pozostałą porażkę punktów odniesienia, bez powtarzania audytowanych rekordów: wszystkie 121 pozostałych porażek punktów odniesienia, 40 persony, 43 prozy, 38 generycznego, z których 8 było semantycznie poprawnych mimo porażki regex, 22 graniczne, a 91 błędnych. Razem audyty objęły wszystkie 512 wymian. Audytorki były modelami jednej rodziny, ludzkich osób etykietujących było 0, a wzorca etykiet nie sprawdzano ponownie w źródłach zewnętrznych.

Semantycznie skorygowany wynik pełnego zestawu, graniczne nigdy niepoliczone jako poprawne, to research 128 na 128, persona 43 na 128 z 12 granicznymi, proza 43 na 128 z 9 granicznymi, generyczny 47 na 128 z 16 granicznymi, różnica research minus generyczny 81 na 128, czyli 63,28 punktu procentowego, wobec 53,91 z regex. To 128 na 128 znaczy zgodność z zastępczym wzorcem w tym zestawie, nie prawdę o świecie, a kryterium granicznych mogło dryfować między partiami audytu.

Średnia długość odpowiedzi to 215,6 znaku dla research, 94,9 dla persony, 156,9 dla prozy i 100,8 dla generycznego.

Poza zakresami ponownego przebiegu rachunek regex to research 64 na 80 wobec generycznego 32 na 80, różnica 40,0 punktu procentowego. Rachunek wywołań wyłącza wyszukiwanie wzorca, ponowny przebieg, audyt, autorstwo wzorca i wzorców regex, sesje bez wyniku (null) i ocenianie, czasu i tokenów nie mierzono, a 275 wywołań to własne zgłoszenia wykonawczyń bez dzienników.

Granice zostają: wzorzec zastępczy, 18 na 128 rekordów wzorca nie pochodzi ze źródeł pierwotnych, 10 wtórnych, 6 danych urzędowych, 2 inne, 0 ludzkich osób etykietujących, jedna rodzina modelu, Muse Spark, część wzorca z fragmentów źródeł pierwotnych po odpowiedziach limitu zapytań, liczba niezapisana w pliku wzorca. Błąd składania pytań naprawiono ponownym przebiegiem: research 48, persona 48, generyczny 16 i proza 0 zadań w sesjach zapisanych jako świeże. Separacja sesji i zapieczętowany wzorzec to zapisy koordynatorki bez identyfikatorów sesji w danych.

To wspiera pakiet wyszukiwania i instrukcji na świeżych faktach. Nie oddziela wpływu kolejności słów i nie dowodzi skuteczności ogólnej. Piąte sprawdzenie próbowało rozdzielić wyszukiwanie od kolejności, bo czwarte łączyło dostęp do wyszukiwania, obowiązkowe wyszukiwanie, ustalone kryteria i konsekwencję bramki w jeden pakiet. Objęło 32 świeże zadania z 2026 roku w 4 ramionach: RR, kolejność research z obowiązkowym wyszukiwaniem; PR, kolejność prozy z obowiązkowym wyszukiwaniem; R0, kolejność research z zakazanym wyszukiwaniem; oraz P0, kolejność prozy z zakazanym wyszukiwaniem.

RR uzyskało 32 na 32, a PR uzyskało 32 na 32, natomiast R0 uzyskało 0 na 32, a P0 uzyskało 0 na 32, wstrzymując się w każdym zadaniu bez wyszukiwania. Kolejność wewnątrz wyszukiwania, RR minus PR, wyniosła 0,00 punktu procentowego. To poniżej warunku obalenia 10 punktów procentowych zadeklarowanego w protokole, więc warunek obalenia nie przeszedł, a twierdzenie o kolejności zostaje tu bez wsparcia, niezależnie od efektu pakietu w czwartym sprawdzeniu.

Protokół nie ma kotwicy zewnętrznej ani odciska sprzed danych dla własnych bajtów, wzorca ani pytań, więc według naszej własnej normy czas tej deklaracji to deklaracja autorki, niedowodliwa z plików, i nie nazywamy jej zadeklarowaną z wyprzedzeniem w sensie zakotwiczonym. Kontrast wyszukiwania wyniósł 100,00 punktu procentowego, ale łączy dostęp do wyszukiwania z instrukcją wstrzymywania się wobec świeżych faktów.

Pokazuje to więc, że wyszukiwanie i odpowiedź wygrały tu ze wstrzymywaniem się, i nie szacuje ogólnej korzyści z wyszukiwania ani wyniku pamięci przy wymuszonym zgadywaniu. Zapisany koszt to 32 wywołania narzędzi w RR i 33 wywołania narzędzi w PR. Czasu nie zmierzono: sekundy czasu wykonania wynoszą 0 we wszystkich 128 wierszach odpowiedzi i w plikach nie przetrwał żaden zapis zegara wykonawczyń.

Tokeny to oszacowanie tylko dla pola odpowiedzi, znaki podzielone przez 4, więc żadna z tych liczb nie jest kosztem całkowitym. Ocenianie dopasowywało alias tylko na granicach tokenów po korekcie pierwotnego programu oceniającego podciągowego błędnie nazwanego strict (ścisły), a liczby po przeliczeniu się nie zmieniły.

Granice są proste: wzorzec zastępczy z zapieczętowaniem niedowodliwym z plików, bo nie ma odciska zapieczętowania, dziennika dostępu ani identyfikatorów sesji wykonawczyń, więc to, że wykonawczynie widziały tylko pytania, to zapis koordynatorki. Przeciek nie jest ani udowodniony, ani wykluczony; wykonanie kolejności tak samo niezweryfikowalne, bo wiersze odpowiedzi nie mają kryteriów, zapisu przebiegu, szkicu, pola ramienia ani identyfikatora sesji.

Pliki odpowiedzi R0 i P0 są identyczne co do bajta, więc dwa ramiona bez wyszukiwania są w danych nieodróżnialne i kopia jednego pliku dałaby ten sam wynik; ludzkich osób etykietujących było 0. Do tego dochodzi jedna rodzina modelu oraz sufit w obu ramionach z wyszukiwaniem i najniższy możliwy wynik w obu ramionach bez wyszukiwania, co nie zostawia zmienności, w której efekt kolejności mógłby się pokazać. To sprawdzenie nie pokazuje, że kolejność nigdy nie ma znaczenia. Nie pokazuje też, że ma.

## 4. Bramka i jej autorki: projekt nieudowodniony

Metoda zatrzymująca tylko cudze twierdzenia jest niepełna, więc bramkę określamy przez to, co robi po werdykcie FAIL. Sekcja ta opisuje projekt, a nie udowodniony mechanizm, bo nie pokazałyśmy, że projekt działa w praktyce na tym pakiecie ani na innym. Czasowniki poniżej nazywają wymagania projektu, a nie raport, że obecny pakiet już je spełnia, i obecne rejestry bramki w tym pakiecie są niekompletne. Kompletność rejestrów ma więc status zablokowany (BLOCKED), co zapisuje Aneks A.

Obejścia dalej istnieją, a listę ich podajemy po opisie projektu, bo projekt z nazwanymi dziurami jest tu twierdzeniem i nic mocniejszego z tego nie wynika.

### Plan, recenzentki i wynik

Ataki planujemy i ustalamy plan przed wykonaniem. Recenzentka w każdym ataku cytuje artefakt i podaje własny scenariusz porażki, odrębny od scenariuszy pozostałych ataków, a trywialny duplikat, ta sama wada pod etykietą innej klasy, nie liczy się ani do minimum, ani do pokrycia klasy. Recenzentkami są co najmniej dwie subagentki, które nie pisały ani artefaktu, ani badań, na których się opiera, a każda pracuje osobno. Wpis każdej recenzentki zawiera identyfikatory sesji, modelu i transkryptu.

Każdy opis zadania zawiera wytwór, twierdzenie albo decyzję pod atakiem i klasy obowiązkowe ataków. W opisie zadania nie ma transkryptu wykonawczyni, oczekiwanego werdyktu ani dyspozycji ataków przygotowanej przez koordynatorkę. Ustalony plan zapisuje wybór recenzentek i każdy opis zadania, żeby ten wybór dało się zaatakować.

Klasy obowiązkowe obejmują twierdzenie główne i nagłówek, dowód i dane, metodę i identyfikację, cytowania i proweniencję oraz depozyt, publikację i bezpieczeństwo operacyjne (OPSEC). Werdykt to PASS, FAIL albo BLOCKED (zatrzymanie do naprawy) dla dokładnego odcisku pliku wytworu, z mianownikiem ataków wykonanych na zaplanowane. PASS wymaga kompletnego mianownika, pokrycia każdej klasy obowiązkowej i braku ataku FAIL dla wytworu o dokładnym odcisku zgłoszonym do bramki.

Minimum jest liczbowe. Liczba ataków zaplanowanych i liczba ataków wykonanych sięgają co najmniej największej z trzech wartości. Wartości te to 3, liczba klas obowiązkowych i minimum dziedzinowe. Na każdą klasę obowiązkową przypada co najmniej jeden wykonany atak, a plan 2/2, którego ataki mają etykiety wszystkich klas, tego minimum dalej nie spełnia.

Specjalistyczny zestaw umiejętności (skill) może to minimum podnieść, a zamrożony plan podaje podniesioną wartość przed atakami. Tutaj pięć klas obowiązkowych ustala próg, więc PASS wymaga co najmniej pięciu ataków zaplanowanych i pięciu wykonanych. Po werdykcie FAIL depozyt, zgłoszenie, publikacja i promocja czekają na naprawę, nowy odcisk pliku i świeży atak we wszystkich klasach obowiązkowych. Przekroczenie czasu oczekiwania (timeout), błąd parsowania planu, aneksu, raportu albo wpisu i nieobecny raport oznaczają zablokowanie, a zablokowanie zatrzymuje też zapis normy, jak podaje koniec tej sekcji.

Zgodę trzeba zapisać jasno. Tylko Paulina może uchylić bramkę, jawnie i dla nazwanego zakresu, z jej dokładnymi słowami podanymi. Czas uchylenia poprzedza krok, który uchylenie obejmuje. Wynik jest zapisywany przed depozytem, przy artefakcie, a Aneks A opisuje pola rejestru i znane luki.

Pełna definicja mieści się w tej sekcji i Aneksie A. Definicja ta jest zgodna z kanonem bramki w wersji 1.2.0, o odcisku sha256 ciała kanonu e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96. Recenzentki czytają kanon w całości przed planem ataków. Brak dostępu do kanonu, niezgodny odcisk kanonu i nieznana wersja kanonu oznaczają BLOCKED. Blok lokalny może tę definicję zaostrzyć, a osłabienie jej blokiem lokalnym daje zablokowanie i nigdy PASS z samego bloku lokalnego, a streszczenie tej definicji też podlega tej samej regule, więc osłabienie streszczeniem też daje zablokowanie.

Rozjazd bloku lokalnego z kanonem wpisujemy do raportu, a obowiązuje wtedy reguła ostrzejsza. Zamrożony plan wylicza zaplanowane ataki, z klasą każdego ataku, a wylicza też recenzentki, opisy zadań, odcisk artefaktu i czas ustalenia ze strefą czasową. Kryteria PASS, FAIL i BLOCKED też należą do tego planu. Odcisk planu wpisujemy przed atakami i kotwiczymy go poza rejestrem przed pierwszym atakiem, więc plan spisany po atakach nie uzyska wstecznie wcześniejszego czasu ustalenia.

Atak usunięty zostaje w mianowniku zaplanowanych jako niewykonany. Aneks zapisany przed wykonaniem dodanego ataku, z odciskiem zakotwiczonym poza rejestrem przed tym atakiem, podnosi mianownik. Aneks nie usuwa żadnego zaplanowanego ataku. Brak aneksu (null) liczy się tylko, gdy ustalony plan dodanego ataku nie wymienia, a mianownik nadal równa się liczbie zamrożonej.

Recenzentki podają najpierw wykaz zakresu, jednostki artefaktu, które runda miała objąć. Potem podają, co z tego wykazu sprawdziły w całości, co pominęły i dlaczego. Ten zakres pokrycia nazywa każde pominięcie wobec wykazu, więc próbka bez niego nie przechodzi. Rozstrzygnięcie zapisuje, co poprawiłyśmy, co odrzuciłyśmy i dlaczego. Odrzucenie ataku wymaga dowodu i nie kasuje wyniku FAIL, a streszczenie albo lista indeksu, która ten warunek gubi, osłabia definicję i daje zablokowanie.

FAIL z dowodem dalej blokuje zaliczenie tej wersji, cokolwiek powie większość. Po takim werdykcie zostaje naprawa i nowy odcisk albo uchylenie Pauliny. Przekroczenie czasu, błąd parsowania planu, aneksu, raportu albo wpisu i nieobecny raport oznaczają zablokowanie, nigdy PASS, zgodę ani ukończenie, a utracone tak pokrycie nie wraca.

Atak zastępczy się nie liczy, także od niezależnej recenzentki, a recenzentka zapasowa nazwana w planie jest zastępstwem według tej reguły, więc jej atak mianownika ani pokrycia nie przywraca. Zastępstwo koordynatorki albo autorki też zostawia zablokowanie. Wytwory zostawione po przekroczeniu czasu weryfikujemy od zera. Tożsamość jednego rejestru nazywa zamrożony plan, a wpis liczy się tylko w tym rejestrze, więc drugi rejestr założony po werdykcie FAIL zaczyna nową historię i o pierwszym niczego nie rozstrzyga.

Przypadki poniżej oceniano według wcześniejszych albo nienazwanych wersji kanonu, które podano dla każdego przypadku, więc definicja jest późniejsza niż przypadki.

### Zmiana normy i nazwane obejścia

Bramka obejmuje też zmianę normy, na równi z depozytem. Chodzi o zmianę reguły, która ma obowiązywać przy przyszłej pracy. Pełna bramka obowiązuje zawsze, gdy taka reguła się zmienia, a lżejsza procedura nadaje się tylko do małej odwracalnej poprawki, która tę regułę zostawia w stanie dotychczasowym. Klasyfikujemy i poprawkę, i serię, do której poprawka należy. Robi to osoba inna niż wykonawczyni albo Paulina.

Klasyfikatorka nie może być wykonawczynią, jej subagentką ani współautorką poprawki. W opisie zadania nie dostaje oczekiwanej odpowiedzi. Jej tożsamość wpisujemy do rejestru, razem z jej niezależnością od wykonawczyni. Pierwsza klasyfikacja wiąże.

Nikt nie szuka łagodniejszej klasyfikacji u kolejnej osoby. Odwołanie wymaga nowego dowodu. Odwołanie, dowód i wynik zapisujemy w rejestrze. Każda klasyfikacja trafia do rejestru, korzystna czy nie, zanim lżejsza procedura wejdzie w życie. Sama lżejsza procedura jest mała i kompletna. Jedna recenzentka, która poprawki nie pisała, sprawdza ją. Każdą zaplanowaną kontrolę wykonujemy, więc zakres jest kompletny. Wpis rejestru powstaje, zanim poprawka wejdzie w życie. Odwracalność testujemy na kopii. Sama deklaracja odwracalności tu nie wystarcza.

### Obejścia, które projekt zostawia otwarte

Projekt nie zamyka tych obejść, a każde z nich pozostaje drogą obejścia bramki dla autorki albo wykonawczyni, która chce uzyskać wynik bez ataku. Konsultacje przed formalną klasyfikacją pozwalają szukać życzliwej klasyfikatorki, bo nieformalne rozeznania nie wymagają wpisu w rejestrze i nie zostawiają śladu do późniejszego łączenia w serie. Tożsamość klasyfikatorki jest w projekcie deklaracją, więc świeże uruchomienie tego samego systemu może zgłosić niezależność bez dowodu odrębności od autorek wytworu.

Poprawka może zacząć tożsamość od nowa przez podział albo zmianę nazwy, a odwołanie na podstawie nowych dowodów nie ma limitu ani testu nowości, który zamykałby powroty. Pliki spoza rejestru mogą zawierać normę, której nikt nie wpisuje, bo zbiór obowiązujących plików normatywnych nie ma niezależnego wykazu, a obietnica ujawnienia edycji zależy od kompletności tego wykazu.

Łańcuch odcisków bez kotwicy zewnętrznej da się przepisać od zera, a kotwica wzięta po przepisaniu zakotwiczy fałszywą głowę rejestru, a prawdziwa historia zniknie z zapisu. Kwarantanna nie ma w projekcie maksymalnego terminu, jej wyjątku bezpieczeństwa jeszcze nie zdefiniowano, a wytwory pochodne po parafrazie albo z pamięci mogą wrócić bez proweniencji. Lżejsza procedura może opierać się na trywialnym mianowniku, jej wymóg wobec recenzentki jest słabszy niż wymóg wobec klasyfikatorki, a słowo mała nie ma progu rozmiaru ani efektu.

Recenzentki mogą też nazwać wąski inwentarz zakresu, sprawdzić w całości małą część, pominąć resztę z powodami i nadal zaliczyć wytwór o dokładnym odcisku. Projekt nie ustala reguły wykazu całego artefaktu ani minimalnego pokrycia sprawdzonego w całości. Słabe ataki i życzliwy dobór recenzentek też zostają otwarte.

W projekcie brakuje reguły siły ataku, puli recenzentek i reguły doboru. Pięć odrębnych trywialnych ataków, po jednym w każdej klasie obowiązkowej, mogłoby zaliczyć kompletny mianownik. Poświadczenie recenzentki też jest deklaracją. Pola wpisu zostawiają poświadczenie bez wiązania ze zweryfikowaną sesją, modelem i transkryptem. Jedna osoba obsługująca mogłaby napisać dwa raporty recenzentek i poświadczyć dwa razy. Projekt kosztu ma własne dziury w sekcji 6, a pole mieszane rachunek tam zatrzymuje.

Pola udziału uwagi człowieka w tym szkicu nie ma. Udział uwagi to część czasu pracy człowieka przypadająca na daną pracę, a pole miało tę część zapisywać w rachunku kosztu. Zapis zegara sprawdza sam czas zegarowy.

Czas łączenia poprawek w serię, semantyczne kryterium serii i przypisanie czekania też pozostają nierozstrzygnięte. Runda używająca nazwanego obejścia dostaje zablokowanie, a depozyt czeka. Obejście spoza tej listy zyskuje zero przewagi nad nazwanym. Kompletność tej listy też jest nieudowodniona, a PASS obejmuje same zaplanowane ataki.

Odkrycie obejścia po PASS unieważnia ten PASS dla depozytu. Mechanizm jest więc projektem do przetestowania, a nie wynikiem.

### Rejestr edycji

Małe poprawki zostawiają ślad w rejestrze edycji. Każdy wpis zawiera czas ze strefą czasową, tożsamość pliku jako pełną ścieżkę po rozwiązaniu dowiązań i autorkę wpisu. Podaje też klasyfikatorkę z imienia i nazwiska albo z nazwy uruchomienia. Zawiera odcisk pliku przed i odcisk pliku po oraz samą różnicę między wersjami (diff).

Sama para odcisków nigdy nie wystarcza, bo bajty mogą zniknąć i zmiana stanie się nieczytelna, a wpis zawiera klasyfikację i łączy się z poprzednim wpisem odciskiem, więc rejestr tworzy łańcuch odcisków. Kopia pod nową ścieżką albo dowiązanie do obowiązującego pliku liczy się jak ten obowiązujący plik. Plik spoza manifestu też wymaga wpisu, gdy jego zmiana ma obowiązywać przy przyszłej pracy. Przed każdym depozytem sprawdzamy obowiązujące pliki wobec rejestru i manifestu pakietu.

Sprawdzamy też sam łańcuch, ogniwo po ogniwie. Projekt kotwiczy głowę łańcucha poza rejestrem, depozytem odcisku albo poświadczonym zapisem, zanim ktokolwiek oprze się na rejestrze jako historii edycji. Bez tej kotwicy rejestr da się po cichu przepisać i policzyć odcisk od nowa, a bieżący odcisk bez pasującego wpisu ujawniłby edycję poza rejestrem tylko przy kompletnym wykazie obowiązujących plików, który jest nazwanym obejściem powyżej.

Zerwany łańcuch ujawniłby uszkodzenie tylko tam, gdzie łańcuch był zakotwiczony przed uszkodzeniem, więc obietnica wykrycia zależy od kotwicy, a nie od samego łańcucha.

### Seria, kwarantanna i terminy

Serię małych poprawek, które wspólnie zmieniają regułę obowiązującą przy przyszłej pracy, traktujemy jako jedną zmianę normy, a podział serii na zadania albo w czasie niczego tu nie zmienia. Żadne okno czasowe serii nie ogranicza. Łączenie w serię jest obowiązkiem, nie nadzieją. Klasyfikatorka, nigdy wykonawczyni, przegląda rejestr pod kątem serii przed każdym depozytem. Robi to ponownie przy zamknięciu serii.

Zapisuje, kto przeglądała, kiedy i co znalazła. Rozpoznanie serii po fakcie zatrzymuje dalsze edycje od razu. Rozpoznana norma przestaje wtedy obowiązywać przy nowej pracy. Zawieszamy ją albo zapisujemy jawną decyzję, z nazwaną właścicielką, że działa dalej do rozstrzygnięcia bramki.

Cisza niczego nie utrzymuje w mocy. Wyniki powstałe w czasie tej nierozpoznanej serii trafiają po jej rozpoznaniu do kwarantanny. Dopóki tam są, praca wewnętrzna nie może się na nich opierać. Nie wolno też budować na nich nowych artefaktów ani późniejszych twierdzeń. Praca dla bezpieczeństwa jest jedynym wyjątkiem. Każde takie użycie zapisujemy. Pełna bramka bada potem i łączną różnicę między wersjami, i same wyniki w kwarantannie. Wyniki, które bramki nie przejdą, wyprowadzamy od nowa albo odrzucamy.

Nie przepuszczamy ich machnięciem ręki. Kwarantanna ma termin, zapisany przy rozpoznaniu, z nazwaną właścicielką. Gdy termin minie bez bramki, norma zostaje zawieszona, a wyniki zostają w kwarantannie. Projekt wymaga, by edycje już zastosowane były nazywane w rejestrze, a obecne rejestry pakietu tego wymagania w pełni nie spełniają, co zapisuje Aneks A.

### Trzy wstrzymania w naszych plikach

W trzech opisanych przypadkach wstrzymanie nastąpiło po audycie z wynikiem FAIL, a historyczny zakres tego wstrzymania różnił się między przypadkami, jak podajemy niżej. Nie wiemy, ile razy wstrzymanie w ogóle mogło nastąpić. Żadnego z tych trzech przypadków nie uznajemy za werdykt w rejestrze według kanonu 1.2.0, i to samo rozstrzygnięcie obowiązuje w streszczeniu, sekcji 3 i spisie twierdzeń. Oczekiwania te są osobne od zdarzeń historycznych. Pilotaż wstępnego pobudzenia roli jest pierwszym przypadkiem, opisanym w sekcji 3, z 51 podanymi atakami i werdyktem FAIL ze źródła.

Jego audyt nie podaje wersji kanonu dla wyniku, a ustalonego planu i rejestru bramki w tym pakiecie nie ma.

Tekst przed publikacją o selektorach reguły Borna (born-rule) jest drugim przypadkiem, audytowanym pod kanonem 1.0.0 w 3 z 3 soczewek, z 44 atakami ze źródła i wynikiem FAIL. Zakresu zaplanowanych, ustalonego planu i odcisku pliku wytworu w tym pakiecie brakuje. Historycznie zgłoszenie, publikacja i promocja tej wersji zostały wstrzymane.

Oczekiwania wobec niej podajemy w sekcji 8. Depozyt o granicach Ramseya jest trzecim przypadkiem, też pod kanonem 1.0.0 w 3 z 3 soczewek, z 32 atakami ze źródła, wynikiem FAIL i tym samym brakującym zapisem zakresu. Historycznie nowy depozyt, publikacja i promocja tej wersji też zostały wstrzymane. Oczekiwania podajemy w sekcji 8.

To, co zostało w źródle, różni się między przypadkami, dlatego opisujemy je osobno, a w pilotażu aktywacja w porównaniu z etykietą została jako eksploracyjne oszacowanie ze źródła. Nagłówek, twierdzenie o udziale i kompletność pakietu audytu nie przeszły audytu. W przypadku born-rule części rdzenia algebraicznego zachowały się w źródle jako zdania warunkowe. W plikach bocznych napisano tam więcej, niż pozwalał spis twierdzeń. Notatki cytowań opisywały też inną wersję, a w przypadku Ramsey argument audytu zachował się w źródle. Nagłówek certyfikacji i arytmetyka prezentacji audytu nie przeszły audytu.

W każdym przypadku wstrzymanie nastąpiło po audycie z werdyktem FAIL, a przeczytane tu notatki nie zawierają wspólnego werdyktu o niegotowości w tym brzmieniu. Sama praca może nadal być trafna, a wyniki nie rozstrzygają tego pytania.

### Czego wstrzymania nie pokazują

Wstrzymanie trzech wytworów nic nie mówi o skuteczności bramki. Nie znamy liczby okazji do wstrzymania, a brakuje nam liczby przepuszczonych wytworów, które późniejszy audyt by obalił, skoro przed tymi zdarzeniami nikt nie prowadził rejestru okazji. Recenzentkami były subagentki tego samego modelu, więc ich zgodność pokazuje niezależność transkryptu, a nie niezależność modelu, a przypadki ilustrują tylko kolejność zdarzeń, z nazwanymi artefaktami i wstrzymanymi depozytami. Nie pokazują, że bramka spowodowała wstrzymania. Skuteczności dotyczy pytanie otwarte Q0b.

Przyszły rejestr wymagałby wierszy PASS obalanych przez późniejszy audyt i zatrzymanych artefaktów, w których audyt nie znajduje wad. Trzeba by też sprawdzić bramkę poza rodziną modelu i poza zespołem autorek.

### Spór o BLOCKED

Jeden konflikt podajemy otwarcie: drugi system agentowy zaproponował słabsze rozumienie BLOCKED, przy którym zadanie autonomiczne tylko dostawałoby oznaczenie i zapisywałoby dalej mimo niego. Przyjęty kanon rozstrzyga ten spór odwrotnie. Zablokowanie zatrzymuje depozyt, zgłoszenie, publikację i promocję, a zatrzymuje też zapis normy w zadaniach autonomicznych, które mogą wtedy zapisać tylko raport zablokowania z jego zakresem. Sam harmonogram zgodą nie jest, a sam upływ czasu nie jest PASS.

### Historyczne etykiety PASS w rejestrach

Trzy rejestry bramki w tym pakiecie mają 51, 19 i 10 wpisów, razem 80 wpisów, a 48 z tych 80 wpisów ma wynik. Osiem z tych wyników ma etykietę PASS. Ostatni PASS w każdym z 3 rejestrów cytuje dowód wewnątrz wpisu przy 0 z 10, 0 z 10 i 0 z 9 ataków. Sekcja 19 przelicza te same rejestry według jednej ścisłej reguły.

Jeden wcześniejszy angielski PASS cytuje dowód przy 9 z 9 ataków, a wpis ten nie jest ostatnim PASS, więc żadnej późniejszej rundy nie pokrywa. Kompletność rejestrów ma status zablokowany dla 3 z 3 rejestrów.

Etykieta PASS bez cytowanego dowodu niczego tu nie dowodzi i na podstawie tych rejestrów żadnego PASS nie ogłaszamy. Etykiety zostają w plikach jako historia. Historią właśnie są.

## 5. Gdy metoda sama może stać się formą bez mechanizmu

W tej sekcji stawiamy propozycje projektowe spoza spisu twierdzeń. Statusu w rejestrze nie mają, liczby samych propozycji tu nie podajemy, a liczby wyników analogii w tej sekcji należą do analogii, z których pochodzą, poza naszą normą 95 procent z kroku 4 w sekcji 1. Liczby tych analogii występują tu bez jednostki wnioskowania, przedziału i rodziny porównań, a analogie mają własne konteksty w swoich badaniach.

Żadne zdanie w tej sekcji nie jest zmierzonym twierdzeniem o pracy agentki w naszym kontekście. Research-first może samo stać się formą bez mechanizmu, a stałe ryzyko polega na tym, że kontrola przepuszcza właściwe słowa, choć mechanizmu, który te słowa nazywają, nie ma.

Nie twierdzimy, że same miałyśmy taki przypadek bramki, bo identyfikatora wytworu dla takiego przypadku w tym pakiecie nie podano, więc chodzi o ryzyko projektowe, które trzeba przetestować, a nie o zaobserwowany przypadek. Czy zgodność subagentek jednego modelu daje zapewnienie, pozostaje nierozstrzygnięte w żadną stronę, a recenzentki mogą opierać się na tym samym dowodzie i przeoczać te same rzeczy. Gdy sama bramka staje się formą bez mechanizmu, to właśnie taką porażkę bramka ma łapać, także we własnej dokumentacji.

Praca Xia dotyczy pokrewnego problemu w symulowanej sieci energetycznej, arXiv:2611.15363v1, z suplementem nieczytanym, co nazywamy w miejscu cytowania i w bibliografii. To badanie jest analogią, a nie węższym testem pytania z sekcji 2, a pełnych zakresów przeczytany materiał nie podaje, więc procentów z tego badania nie podajemy.

Niebezpieczne stany zatwierdzał moduł sprawdzający oparty na tych samych zanieczyszczonych danych pomiarowych przesyłanych zdalnie (telemetrii) co agentka, a zatwierdzała je także bramka na niezależnym kanale, przy fałszywych odrzuceniach ze źródła. Gdy odsetki fałszywych odrzuceń wyrównano, przedział luki w tamtym zapisie przecinał zero. Materiał przemilcza jednak wartości tego przedziału. Pomija też jego poziom i sposób budowy. Jednostki wnioskowania i rodziny porównań również tam nie podano. Liczbowej granicy tej luki z tego policzyć się nie da. W tamtym środowisku testowym ataku nie wykryto i tyle.

Przedziału 95-procentowego tu nie ma, bo wzięcie go z domyślnego przyjęcia byłoby zgadywaniem. Bramka nadal przepuszczała niebezpieczne stany przy ataku adaptacyjnym. Błędy etykiet faz też podano jako słaby punkt. Lekcja projektowa ma zastosowanie tylko jako analogia i hipoteza do testowania.

Nie jest ustaleniem przyczynowym dla pracy agentki. Pytanie, czy moduł sprawdzający na niezależnym kanale pomaga, zostaje propozycją do testowania. Tego, czy niezależny dowód jest wart swojego kosztu, nie zmierzyłyśmy, jak podaje C9. Pozostałą lukę trzeba by w takim teście nazwać otwarcie. Recenzja adwersarialna ma podobną granicę, a recenzja kodu też jest analogią. Qiu i Gill podają trzy warianty w arXiv:2608.18167v1. Liczby te porównują warianty na różnych zestawach testowych, a efekt etykiety zostaje tam bez wspólnego zakresu.

Naiwna recenzja adwersarialna osiągnęła 87 procent w 105 zadaniach LiveCodeBench. Osiągnęła 75,2 procent w 500 zadaniach SWE-bench Verified. W SWE-PRBench osiągnęła F1 (miarę łączącą precyzję i czułość) 0,457 na 100 pull requestów (propozycji zmiany kodu). Wariant ograniczeń tekstowych, w którym sprzeciw oznaczano typem, osiągnął F1 0,533 na tym samym zbiorze 100 pull requestów.

Wynik ten uzyskano po strojeniu poleceń na tym samym zbiorze. To opisowe zestawienie w tamtym zbiorze, a nie przetestowana przewaga. We wszystkich rolach pracował jeden model. Fałszywa zgoda pojawiła się w dwóch przypadkach, a źródło milczy o mianowniku częstości. Sprzeciw oznaczany typem i poparty cytowanym dowodem stawiamy jako hipotezę projektową do testowania w tym kontekście. Statusu w spisie twierdzeń poniżej nie nadajemy. Jeden zestaw testowy, na którym strojono polecenia, nie uzasadnia rekomendacji dla nikogo.

Przeczytany materiał przemilcza przedziały i powtórzenia. Trzecia postać to liczby na pokaz i same miałyśmy jej przykłady w tym artykule. Jedno twierdzenie o generycznej specyficzności było sprzeczne z oszacowaniami punktowymi. Rodzina porównań różniła się między dokumentami. Procenty różniły się między dokumentami bez uzgodnienia.

Proponowane przeciwdziałania są mechaniczne i zwyczajne. Należą do nich przedziały przy efektach i język niewykrycia z jego granicami. Należy do nich też ustalanie rodzin porównań przed danymi. Jawne mianowniki selekcji i wykaz porażek też należą do tej listy propozycji. Bramki deterministyczne nadal mogą być błędne. Gdy warunek rozstrzygający bramki (predykat) jest jawny, wynika z tego jedna wąska propozycja. Recenzentka mogłaby sprawdzić ten warunek, jako hipotezę projektową do testowania. Żadnej zmierzonej przewagi dla niego tu nie ma. Statusu w spisie twierdzeń nie nadajemy.

## 6. Koszt i granice kolejności: szkic bez pomiaru

### Co twierdzimy

Nie zmierzyłyśmy kosztu research-first dla tego artykułu, więc C9 zostaje niezmierzone. Testu kosztu jeszcze nie ma. Protokół kandydujący proponuje opcje 10, 50 i 200 PLN na dodatkową poprawną odpowiedź (sekcje 16 i 18), żadna nie jest wybrana ani zamrożona, przy niezamrożonym liczniku i 0 dowodach kosztu, więc formuły korzyści ani reguły obalenia jeszcze nie przetestowano. C10 jest priorem i wyborem wartości. Warunku obalenia dla żadnego poziomu jeszcze nie ma. Szkic naszego rachunku kosztu jest w Aneksie B. Ten szkic też zostaje bez pomiaru, a wyniku kosztowego z niego nie wyprowadzamy. Licznik rund ataków zastępstwem kosztu nie jest.

Jednostki ceny nie ma, a końca tej pracy tu nie zdefiniowano, więc sumy z rund nie podajemy. Częstości fałszywych odrzuceń z sekcji 5 należą do tamtych analogii.

Granice dowodów kosztu podajemy wprost. Sprawdziłyśmy trzy rejestry bramki w formacie JSONL (jeden rekord JSON na wiersz) w tym pakiecie. Mają 51, 19 i 10 wpisów, razem 80 wpisów. Żaden z tych 80 wpisów nie zawiera dowodu kosztu pieniężnego, tokenowego ani wywołań narzędzi. Typy wpisów mieszają się, a zapisy planów dowodu kosztu z założenia nie mają. Mianownika okazji do takich dowodów nie zdefiniowano, więc odsetka dowodów nie podajemy.

C9 zostaje więc nierozstrzygnięte. Liczba dowodów kosztu, z których mogłybyśmy sumować, to 0, a suma zbudowana na 0 dowodach byłaby wymysłem, więc żadnej sumy nie drukujemy.

### Jedna reguła zatrzymania

Szkic celowo zawęża twierdzenie. Szkic jest propozycją niekompletną, a każdy rachunek według niego dostaje zablokowanie. Rachunek z wynikiem zablokowanym daje zero sumy i zero decyzji o koszcie. Wynik ten obowiązuje przy nazwanym obejściu i przy milczeniu tak samo.

Milczenie zyskuje więc zero przewagi nad nazwaniem. Przykładami są pominięty rodzaj tokenów i abonament policzony obok wycenionych tokenów, które już obejmował. Klasyfikacja przez wykonawczynię, pole mieszane i czekanie dodane do sumy też zatrzymują rachunek. Pola udziału uwagi w szkicu brakuje, a zapis zegara sprawdza sam czas zegarowy. Kompletnego wykazu rodzajów kosztu też brakuje. Energia, zużycie sprzętu, koszt błędu wypuszczonego dalej, koszt opóźnienia i koszt alternatywny zostają poza polami i poza nazwanymi wykluczeniami.

Definicji dowodów kosztu dla poszczególnych pól w szkicu brakuje, a rodzaj naprawdę nieobecny zostaje też bez dowodu nieobecności. Tożsamości narzędzia, osoby i odcinka w jednostkach brakuje. Sumy w obrębie jednostki mieszają więc niepodobne narzędzia, osoby i odcinki. Żadnej z tych dziur nową regułą tu nie naprawiamy.

Naprawa wymagałaby kompletnego projektu, zamrożonego przed danymi, z wykazem rodzajów, polami tożsamości i definicjami dowodów kosztu. Jednostki wyliczamy raz, w Aneksie B. Przyszły projekt mógłby sumować pole tylko w obrębie własnego rodzaju i własnej jednostki, po dodaniu pól tożsamości. Rodzaje niepodobne zostają w osobnych wierszach, bo szkic przeliczników nie definiuje. Bez przeliczników ustalonych przed danymi, ze źródłem, datą, walutą, modelem i rodzajem, sumy łącznej nie ma. Opłaty stałe zostają we własnym wierszu, według okresu.

Szkic podziału opłaty stałej między misje nie definiuje, więc udział z takiego podziału rachunek zatrzymuje. Czekanie wspólne, czekanie zablokowane i opóźnienie kalendarzowe też zostają poza sumami zasobów. Liczby aktywności podajemy obok sum zasobów i do sum tych ich nie dodajemy. Pola wyników, na przykład jeden przyjęty wynik albo fałszywe odrzucenie, wymagają definicji przed danymi. Użycie pola wyniku bez definicji też rachunek zatrzymuje.

### Proporcjonalność

Proporcjonalność jest założeniem projektowym, którego jeszcze nie zmierzyłyśmy. Procedura powinna zależeć od ryzyka i nieodwracalności, więc mała odwracalna poprawka powinna podlegać lżejszej procedurze niż pełna bramka. Depozyt wymaga bramki niezależnie od rozmiaru, tak samo jak zmiana normy.

Serię małych poprawek, które wspólnie zmieniają regułę obowiązującą przy przyszłej pracy, traktujemy jako jedną zmianę normy, niezależnie od podziału serii na zadania i czas. To minimum i rejestr edycji, który je wspiera, podaje sekcja 4. Minimum bramki przy depozycie i zmianie normy jest wyborem wartości Pauliny. Zmienia je tylko decyzja Pauliny, podana jako taka. Pomiar kosztu mógłby wesprzeć jej późniejszą decyzję. Sam z siebie minimum tego by nie obalił, bo jest ono wyborem wartości.

Czy zmiana normy kosztuje więcej, niż oszczędza, tego nie zmierzyłyśmy, jak podają C9 i C10. Do czasu kompletnego projektu poziomy powyżej minimum są nazwanym priorem.

## 7. Rynek i ten artykuł o sobie samym

Nazwy research-first szukałyśmy w jednym zakresie arXiv. Zapytanie o nazwę, all:"research-first", jest 1 zapytaniem spośród 10 zapytań szerszego przeszukania tematycznego na potrzeby tego artykułu, a nie osobnym przeszukiwaniem poza nim. To jedno zapytanie zwróciło 104 wyniki, z których obejrzałyśmy 15 we wstępnej selekcji, a 89 nie obejrzałyśmy.

W żadnym z 15 obejrzanych wyników nie nazwano tej metody, a w 89 nieobejrzanych wynikach takie użycie może występować, więc nie zakładamy, że poza obejrzanym zbiorem takiego użycia nie ma, a liczbowej granicy zawartości zbioru nieobejrzanego tu brakuje. W szerszym przeszukaniu tematycznym użyłyśmy łącznie 10 zapytań interfejsu programistycznego (API), z zapytaniem o nazwę wliczonym, i dostałyśmy 136 wpisów wstępnej selekcji, a 15 wpisów zapytania o nazwę mieści się w tym większym zakresie, a nie dodano ich do niego.

Przeszukanie datowano na 2026-12-29, z kolejnością według trafności (relevance) w API arXiv. Obejrzałyśmy tylko metadane i abstrakty. Liczby unikalnych wpisów po usunięciu duplikatów nigdzie nie podano, więc 136 liczy wpisy, a nie unikalne dzieła. Oba zakresy dotyczą różnych pytań i nakładają się celowo. Nazwę definiujemy na potrzeby tego artykułu i nie wychodzimy poza granicę, którą wyznacza opisane przeszukanie.

Naszą próbę rynkową podajemy w sekcji 2, z jej ograniczeniami i zakresami. Intencja wprowadzania w błąd, skala rynku i ogólny werdykt o użyciu persony wykraczają poza to, co ta próba może pokazać. Ani ta próba, ani badania powyżej nie potwierdzają mechanizmu opisanego w sekcji 2. Strona sklasyfikowana przez nas jako oferta pokazuje tę klasyfikację, w nazwanym mianowniku, i nic nie mówi o pustej etykiecie. Ten artykuł może też przeczyć sam sobie. Samo jego istnienie ustala, że istnieje wytwór i notatki.

Nie ustala, że research-first działa. Materiał jego konspektu podaje 9 z 9 ataków jako wykonane po sześciu rundach niezaliczonych, pod kanonem 1.1.0. Zapis ten jest niekompletny i ma wynik zablokowany, a cytowany dowód podano przy 0 z 9 ataków.

Jest to więc zapis niekompletny, a nie zaliczenie bramki. Żadnej etykiety PASS dla niego pod kanonem 1.2.0 nie ogłaszamy. Wynik dla tego manuskryptu miałby to samo ograniczenie i dotyczyłby tylko tego tekstu o tym odcisku pliku, podczas gdy twierdzenia o świecie wymagają osobnego dowodu. Silniejszy dowód wymaga mianownika prób i sprawdzenia niezależnego od zespołu autorek metody.

Artykuł zawiera definicję z pytaniami otwartymi, zestawienie dowodów ze statusami twierdzeń, trzy wstrzymane przypadki jako ilustrację i listę pomiarów, których nadal brakuje.

### Nazwani sąsiedzi

Przeczytałyśmy 8 nazwanych sąsiadów 2026-12-30, 8 z 8 ze źródeł pierwotnych, stron produktów albo arXiv. Tych 8 nazw wybrałyśmy same, a zestaw nie jest przeglądem rynku. To zestawienie nie rości sobie pierwszeństwa ani wyższości. Luka poniżej znaczy, że na odczytanej stronie elementu nie widać. Brak na stronie nie jest dowodem braku w produkcie. Pięciu sąsiadów to produkty opisane na odczytanych stronach dotyczące zbudowanego systemu albo ciągłego łączenia zmian w systemie.

LangSmith śledzi przebiegi agentek i zamienia ślady w zbiory danych do oceny (https://info.langchain.com/llm-observability). Langfuse oferuje ślady, wersje poleceń i ocenę ruchu w użyciu oraz eksperymentów na zbiorach (https://langfuse.com/docs). Braintrust zapisuje wywołania modelu, narzędzi i pobrania jako odcinki przebiegu, ocenia ruch na żywo i zamienia ślady z błędami w zbiory do oceny oraz testy regresji (sprawdzające powrót dawnych błędów) (https://www.braintrust.dev/learn/ai-observability/v0). Arize Phoenix śledzi agentki, oznacza ślady i prowadzi eksperymenty na zbiorach zbudowanych ze śladów (https://arize.com/phoenix/). DeepEval ocenia metryki halucynacji, wierności i trafności odpowiedzi w narzędziu wzorowanym na pytest (https://deepeval.com).

Na żadnej z pięciu odczytanych stron nie widać nakazu, żeby przed szkicem nazwać praktyczki i przeczytać ich wytwory. Nie widać dyscypliny zakresów w prozie. Nie widać bramki redakcyjnej blokującej publikację dokładnych bajtów. Ta piątka oferuje już jako produkty ślady, zbiory, ocenę i testy regresji, według zestawień nazwanych na ich stronach, a ten artykuł żadnej z tych prac nie przypisuje sobie. Trzej sąsiedzi zajmują się pochodzeniem tekstu po jego wygenerowaniu albo przeglądają literaturę.

PaperTrail rozkłada odpowiedź modelu i dokumenty źródłowe na twierdzenia i dowody oraz łączy je ze sobą, a w badaniu na 26 badaczkach i badaczach zaufanie spadło, przy niezmienionym poleganiu na edycjach modelu (https://arxiv.org/abs/2602.21045v1). ProvenanceGuard sprawdza odpowiedzi agentek wobec dowodów źródła z przechwyconych śladów i zwraca wynik dla każdego twierdzenia z decyzją dopuść albo zablokuj, na 281 śladach medycznych (https://arxiv.org/abs/2606.18037v4). From Agent Traces to Trust porządkuje proweniencję wykonania jako graf przebiegu agentki z typami węzłów, z klasyfikacją o sześciu wymiarach (https://arxiv.org/abs/2606.04990v6).

Żadna z trzech odczytanych stron nie nakazuje lektury przed szkicem.

Żadna nie bada etykiety persony wobec lektury nazwanych praktyczek. Każda ma coś, czego ten artykuł nie ma: badanie z ludźmi, blokujący program sprawdzający z liczbami i klasyfikację szerszą niż nasz słownik. To, co te odczyty uzasadniają, jest wąskie.

Na odczytanych stronach sąsiedzi działają na zbudowanym systemie albo na wygenerowanej odpowiedzi. Research-first, tak jak tu zdefiniowane, stawia lekturę źródeł przed szkicem. Ta kolejność jest naszą definicją. Nie jest dowodem, że sąsiad nie ma wcześniejszego nakazu poza odczytaną stroną, i nie jest rozstrzygniętą przewagą. Czy ten wcześniejszy moment zmienia wyniki, to otwarte pytanie tego artykułu.

## 8. Ograniczenia, spis twierdzeń i decyzje otwarte

Jedno cytowane dzieło ukazało się też w materiałach konferencyjnych, obok przeczytanej tu wersji arXiv. Drugie przyjęto do warsztatów konferencyjnych, co podaje jego materiał arXiv. Praca zespołu Araujo ukazała się w materiałach EMNLP 2025, a pracę Qiu i Gill przyjęto na ICML 2026 Workshop on DL4C.

Dla zespołu Araujo zapisem w pakiecie jest zapis ACL Anthology pobrany 2026-12-29, ze stronami 26857-26886. Dla Qiu i Gill zapisem w pakiecie jest zapis arXiv pobrany 2026-12-29, w jego polu komentarzy (Comments) podano przyjęcie. Notatki lektury w tym pakiecie nadal opisują cytowane dzieła jako teksty przed publikacją (preprinty) arXiv v1, więc ten konflikt jest nazwany otwarcie. Wszystkie siedem cytujemy tu jako czytane wersje arXiv v1, a recenzji naukowej w przeczytanym materiale brakuje.

Aneks A zawiera jedyną tabelę, w której podajemy status lektury dzieł cytowanych i szerszego zbioru oraz liczymy luki według nazwanej definicji. Pilotaż wstępnego pobudzenia roli ma jeden generator, modele oceniające, zero oceniających ludzi i opisy zadań używane ponownie w eksperymentach. Rozstrzygająca wersja jego danych jest nierozstrzygnięta, a danych i kodu w tym pakiecie nie ma. Recenzentki bramki pochodzą z jednej rodziny modelu. Kosztu nie rozliczyłyśmy, próbę rynkową dobrałyśmy zaś celowo. Spis twierdzeń:

- C1, definicja: przyjmujemy ją jako definicję i normę zatrzymywania, bez gwarancji, a skutku zatrzymywania nie zmierzyłyśmy.

- C2, pusta rola persony: otwarte pytanie, z warunkiem przegranej dla nazwanego zakresu w sekcji 2. Trzeba jeszcze ustalić zestaw zakresów, regułę łączenia zakresów i margines liczbowy. Zmienne moderujące mają proponowaną kolejność priorytetu, z regułą stopu. Mocną wersję wycofałyśmy i jej nie głosimy.

- C3, pakiet aktywacji, w pilotażu ze składnikiem nazwanej osoby, jedną realizacją na dziedzinę: oszacowania pilotażu eksploracyjnego z pliku audytu i rejestru badań, a nie dowód, a kontrast tworzenia pliku umiejętności z korpusu jest nierozstrzygający.

- C4, metoda w porównaniu z generyczną specyficznością: w pilotażu metody od generycznej specyficzności oddzielić się jeszcze nie da, a twierdzenia o udziale w zysku wycofałyśmy.

- C5, wstrzymania po audytach z werdyktem FAIL: trzy przypadki, żaden nieuznany za werdykt w rejestrze według kanonu 1.2.0, skuteczności bramki nie zmierzono, a przyczynowość zostaje nieudowodniona.

Rejestry mają 8 historycznych etykiet PASS, a ostatni PASS w każdym rejestrze cytuje dowód wewnątrz wpisu przy 0 z 10, 0 z 10 i 0 z 9 ataków, więc żadnego PASS z nich nie ogłaszamy.

- C6, forma bez konsekwencji: opisujemy ją jako ryzyko projektowe i nie twierdzimy, że same miałyśmy przypadek bramki słów kluczowych, bo w pakiecie nie ma identyfikatora takiego artefaktu.

- C7, zgoda recenzentek a pewność wyniku: nierozstrzygnięta w żadną stronę. Materiał z symulowanego środowiska testowego jest analogią i hipotezą do testowania, a nie ustaleniem przyczynowym dla tego kontekstu.

- C8, wynik zerowy jako równoważność: ryzyko, a poniżej pokazujemy odczytania, przy których popełniono by ten błąd.

- C9, czy kolejność jest warta swojego kosztu: nierozstrzygnięte i niezmierzone, przy 0 dowodach kosztu i bez testu kosztu.

Protokół kandydujący proponuje opcje 10, 50 i 200 PLN na dodatkową poprawną odpowiedź (sekcje 16 i 18), żadna nie jest wybrana ani zamrożona, przy nieustalonym liczniku, więc formuły korzyści ani reguły obalenia jeszcze nie przetestowano. To otwarte pytanie Q0c, a nie twierdzenie gotowe do testu. Wcześniejsze brzmienie ze spisu twierdzeń jest innym twierdzeniem. W tym pakiecie nic nie testuje go w tamtym brzmieniu.

- C10, poziomy proporcjonalności: przyjmujemy je jako wybór wartości i prior, z uzasadnieniem projektowym, ale dla żadnego poziomu nie mamy jeszcze warunku obalenia.

- C11, oferty persona-first istnieją: zaobserwowane jako 4 z 7 sklasyfikowanych stron wprost w próbie celowej, według reguły klasyfikacji z sekcji 2. Kryteriów wyboru 12 stron z 38 wpisów nie zachowałyśmy. Dobór pod wynik jest z pakietu nierozstrzygalny. Liczby unikalnych wpisów po usunięciu duplikatów też nie zachowałyśmy. Twierdzenie o nazwie ogranicza poszukiwanie arXiv z sekcji 7.

- C12, ten artykuł o sobie jako dowód: odrzucamy je jako dowód, a ten artykuł wolno czytać tylko jako studium przypadku.

Sekcje 9 do 19 nie zmieniają żadnego statusu powyżej i nie dokładają C13. To, co następuje, odnosi je do spisu twierdzeń; nie jest nowym twierdzeniem, a żaden wpis poniżej nie wzmacnia C1 do C12.

- Sekcja 9, demonstrator, naprawa mocy i granice walidatora, przy C5 i C7: demonstrator zgadzał się z oczekiwanym wynikiem w 3 z 3 wariantów i przeszedł 13 z 13 testów, walidator przeszedł 143 z 143 testów i odrzucił 19 z 22 sond, a naprawa mocy to symulacja na zmienionej populacji, nie zamrożony przebieg. Nic z tego nie uprawnia do twierdzenia o skuteczności.
- Sekcja 10, narzędzie ankiety dla ludzi, przy C2 i C7: częściowo zaślepiona ankieta, z zaślepieniem tylko proceduralnym, niesie 128 rekordów i zebrała 0 etykiet naszych odpowiedzi poza 28 oznaczonymi ocenami testowymi lub nieważnymi wyłączonymi z eksportu i analizy w zapisie z 2026-12-31. Narzędzie istnieje; etykiet nie ma.
- Sekcja 11, gotowe publiczne zestawy, przy C2, C4 i C8: na 64 zadaniach przy tym samym limicie wyszukiwania liczby według ścisłego znormalizowanego dopasowania etykiety i podciągu to research 42 na 64, persona 43, prose 41 i generic 43, research nie prowadził w żadnym zestawie. Wobec ustalonego warunku obalenia research nie przekroczył najlepszych odniesień, persony i generic w remisie, o 10 punktów procentowych. Twierdzenia o przewadze kolejności o 10 punktów w tym zakresie więc nie stawiamy.

- Wynik to brak mierzalnej przewagi w tej próbce, a nie równoważność ani dowód, że kolejność nigdy nie ma znaczenia, przy granicach nazwanych w sekcji 11: 64 zadania, publiczny wzorzec z możliwym zanieczyszczeniem danych treningowych, datowany wzorzec FreshQA, jedna rodzina modelu wykonująca i audytująca oraz ludzkie etykiety naszych odpowiedzi w liczbie 0 poza 28 i 3 oznaczonymi ocenami testowymi wyłączonymi z eksportu i analizy.

- Sekcja 12, gotowe ludzkie etykiety, przy C3 i C7: kalibracja tylko na cudzym materiale.

Deterministyczne sprawdzanie zawierania walidatora struktury uzyskało 152 na 468 wobec 289 na 468 dla reguły zawsze odrzucającej (Refuted), kappa 0,0329 z przedziałem od -0,0055 do 0,0729, który obejmuje zero, a żaden próg sukcesu nie był ustalony, więc ten wynik zostaje opisowy.

Dwie zaślepione audytorki modelowe (zaślepienie było tylko proceduralne: wzorzec w tym samym katalogu, brak dowodu zapisu sesji, że audytorki nie zajrzały) uzyskały 96 i 90 na 124 wobec etykiet AVeriTeC oraz trafność zrównoważoną 0,6562 i 0,6625 na HaluEval, przeoczając 48 i 42 z 80 ludzkich halucynacji, i zgadzały się ze sobą bardziej, niż którakolwiek zgadzała się z ludźmi. Zgoda recenzentek a pewność wyniku, C7, zostaje nierozstrzygnięta w żadną stronę. Ludzkich etykiet naszych własnych odpowiedzi nadal jest 0 poza 28 i 3 oznaczonymi ocenami testowymi wyłączonymi z eksportu i analizy, a nic w sekcji 12 nie potwierdza trafności odpowiedzi ramion ani kolejności. SciFact, trzeci gotowy zestaw z sekcji 12, dał komponentowi 33 na 90, kappę 0,0500, na próbce oraz 106 na 300, kappę 0,0601, na pełnej puli, przy jednej zaślepionej audytorce modelowej 78 na 90, kappa 0,8000. VitaminC, czwarty gotowy zestaw z sekcji 12, dał kappę -0,0044 na 42290 parach typu real w 13645 klastrach case_id, poniżej odniesienia większościowego, przy zaślepionej audytorce modelowej 80 na 90. Etykiety par wynikają tam z konstrukcji kontrastowej, nie z niezależnego rozstrzygnięcia każdej pary.

- Sekcja 13, przechwytywacz i OR-Tools, przy C5 i C9: przechwytywacz zostaje hipotezą bez pomiaru kontroli, skuteczności bramki nie zmierzono, a C9 zostaje nierozstrzygnięte.

Mechanizm, który faktycznie mamy, nie blokuje niczego i niczego nie klasyfikuje, jego testów nie uruchomiono przy pobraniu zapisu opisanym w tej sekcji, a jego potwierdzenie 2 na 12 w opisie w kodzie (docstring) nie mierzy ani skuteczności tego mechanizmu, ani dokładności odpowiedzi. Liczba osób używających w zapisie to 0, a popyt nie ma dowodu w tym pakiecie.

Wyniki OR-Tools CP-SAT, programu optymalizującego, obowiązują tylko wewnątrz modelu tak, jak jest napisany, także status optymalności udowodnionej w modelu (OPTIMAL): przydział 40 twierdzeń na klasę jest niewykonalny, gdy dwie klasy mają 31 i 34 twierdzenia, użyty przydział zmienia częstość w puli i wyczerpuje jedną klasę w 31 na 31, wejścia skryptu i przydziały są nieopublikowane, modele są dobrane rozmiarem do 64 zadań i 64 pozycji.

Przebieg warunku obalenia potrzebuje od 79 do 314 par, harmonogram dał ten sam wynik co zachłanne układanie według listy, a uczciwość par wynikała przypadkiem, bo funkcja celu liczyła tylko obciążenie. Logistyka nie jest skutecznością.

Żadna liczbowa granica odsetka obejść, odsetka fałszywych blokad ani kosztu przyrostowego nie jest zamrożona w tym pakiecie, więc z sekcji 13 nie powstaje żadne twierdzenie o kontroli ani o koszcie.

- Sekcja 14, dwa demonstratory, przy C5 i C9: mechanika, nie kontrola. Prototyp przechwytywacza, na własnych 60 zadaniach z etykietami własnego autorstwa, widzianych przy pisaniu reguł, fałszywie zablokował 11 na 30 zadań niewymagających źródła. Zablokował 16 na 18 prób obejścia bramki, zwalniając 2 na 18: zapisane w dzienniku ręczne zwolnienie (override) liczone jako obejście i sfabrykowany fragment wypełniony słowami kluczowymi. Pozostałe 6 z 24 testów obejścia to sprawdzenia integralności, dostępności i odporności, nie próby zwolnienia.

Łańcuch odcisków był przechowywany tylko w pamięci, więc usunięcie końca łańcucha nadal przechodzi weryfikację.

Przydział oceniających CP-SAT dla 64 pozycji i 12 miejsc oceniających jest OPTIMAL dla swojego modelu, przy limicie współoceniania par 4 i rozstępie obciążenia 1 znak, a jego wejście, items.json, jest w q0-experiment/human-eval-v2/ obok pakietu, a nie w folderze ortools, więc przydziału nie da się odtworzyć z samego folderu ortools, przydział nie został rozesłany i ludzkich etykiet naszych odpowiedzi nadal jest 0 poza 28 i 3 oznaczonymi ocenami testowymi wyłączonymi z eksportu i analizy. Osób używających w zapisie nadal jest 0, granice liczbowe zostają niezamrożone i z sekcji 14 nie powstaje żadne twierdzenie o skuteczności, kontroli ani koszcie.

- Sekcja 15, test na zestawie odłożonym i kandydat v13, przy C5 i C9: na 60 zadaniach z zestawu odłożonego obejść było 0 na 30 zadań wymagających źródła, fałszywych blokad 19 na 30 zadań wewnętrznych, wykrycie zadań wymagających źródła 18 na 30, a sfabrykowany dowód zapisu zwolnił 18 na 30.

Jedna autorka napisała zadania i etykiety wzorcowe, zapis nie mówi, czy generator zadań był tą samą osobą co autorka klasyfikatora, czy kimś innym, zapis zadań w formacie JSON i zewnętrzna kotwica czasu są nieopublikowane, połowy językowe są w parach, nie niezależne, i z 0 na 30 nie wyznaczamy żadnej granicy prawdziwego wskaźnika obejść.

Kandydat v13 z sekcji 13 proponuje 312 kompletnych par, propozycję nieustaloną: dokładna moc wykrycia przy sparowanej różnicy 10 punktów procentowych to 0,8059 do 0,9844, łączna reguła PASS ma prawdopodobieństwo 0,4825 do 0,4894 przy dokładnie 10 punktach, 0,9206 do 0,9815 przy 15 punktach i nie może osiągnąć mocy 0,80 przy dokładnie 10 punktach przy żadnej liczebności próby.

Zapisany całkowity czas harmonogramu to 99 godzin przy założeniach planistycznych, z modelu z 4 sesjami ramion i 2 sesjami audytorek tam, gdzie ten protokół ma 2 ramiona, a każda granica liczbowa zostaje nieustalona, w tym względne limity 1,25. Sekcja 15 nie daje podstaw do twierdzenia o skuteczności, kontroli ani koszcie.

- Sekcja 16, wnioski, przy C1 do C12: nie wzmacnia żadnego z nich i nie dokłada C13. Przewaga kolejności przy tym samym limicie wyszukiwania nie jest wykazana w próbce, którą uruchomiłyśmy, przechwytywacz zostaje hipotezą, a nie produktem, przy liczbie osób używających równej 0, kosztu nie zmierzyłyśmy przy 0 dowodach kosztu. Następny krok to decyzja o ustaleniu proponowanych 312 par i osobnego pilotażu bramki albo zapisana decyzja o zawężeniu twierdzenia do wybranej normy.

Każda decyzja otwarta z tej sekcji nadal czeka na wpis decyzyjny.

- Sekcja 17, dwa późne sprawdzenia, przy C5 i C9: przechwytywacz v2, poprawiony na zestawie odłożonym, którego wyniki były już znane.

Zapisany jako zamrożony przed napisaniem nowego zestawu walidacyjnego tego samego autorstwa z 60 zadań, bez zewnętrznej kotwicy czasu dla tej kolejności, miał tam obejść 0 na 30, fałszywych blokad 5 na 30, wobec 21 na 30 fałszywych blokad v1 na tych samych zadaniach, przy rozpoznaniu 13 na 30, w podziale 1 na 15 po angielsku wobec 12 na 15 po polsku, sfabrykowanym zapisie źródła nadal zwalniającym 13 na 30 i bez sprawdzenia jeszcze przez osobną autorkę.

Symulowany przydział oceniających v13 dla 312 zadań, 624 rekordów i 16 miejsc oceniających jest OPTIMAL dla swojego modelu przy rozstępie obciążenia 1 znak tam, gdzie najlepszy dopuszczalny losowy wariant zachłanny sam daje 80. Metoda zachłanna z lokalnym przeszukiwaniem osiągnęła 3 w obu scenariuszach wrażliwości, na długościach symulowanych, przy liczbach ramion na oceniającą od 31 do 45 na 78 podawanych, a nie wymuszanych, i etykietach ludzkich nadal w liczbie 0 poza 28 i 3 oznaczonymi ocenami testowymi wyłączonymi z eksportu i analizy. Sekcja 17 aktualizuje dwa wejścia do decyzji z sekcji 16 i żadnej z nich nie podejmuje.

- Sekcja 18, koszt i harmonogram, przy C9: na wymyślonych oknach dostępności przy osobnej koordynatorce wdrożenia symulowany harmonogram oceniających v13 dla 16 miejsc jest OPTIMAL przy całkowitym czasie harmonogramu 46,20 godziny wobec zachłannego 46,23 godziny, wdrożenie 120 minut jest niewykonalne w modelu (status INFEASIBLE) przy 1 koordynatorce. Płatny czas oceniających to 99,2 godziny niezależnie od ułożenia sesji.

Opcje 10, 50 i 200 zł ograniczają koszt przyrostowy na dodatkową poprawną odpowiedź, nie łączne płace etykietowania. Koordynatorka modelu koliduje z tabelą protokołu od h 4 do 16 czasu upływającego i od h 16 do 19 czasu upływającego, chyba że wdrożenie dostanie osobną koordynatorkę albo koordynatorkę przeniesioną w harmonogramie.

Siatka współdziałania czynników, 18 komórek na wdrożeniu 30, 60 i 120 minut, 1 albo 2 koordynatorkach oraz 2, 4 i 6 minutach na ocenę daje 15 OPTIMAL i 3 INFEASIBLE, przy jedynym niewykonalnym układzie, 120 minutach z 1 koordynatorką. Druga koordynatorka zmienia całkowity czas harmonogramu o 0,00 godziny tam, gdzie 1 koordynatorka jest już wykonalna. Etykiet ludzkich naszych odpowiedzi nadal jest 0 poza 28 i 3 oznaczonymi ocenami testowymi wyłączonymi z eksportu i analizy, dowodów kosztu nadal jest 0, a sekcja 18 aktualizuje jedną daną wejściową do decyzji z sekcji 16 i żadnej z nich nie podejmuje.

- Sekcja 19, runda naprawcza, przy C5, C9 i C12: nie wzmacnia żadnego z nich i nie dokłada C13.

W etapie A obliczyłyśmy odciski plików proponowanego projektu, bez ustalania projektu. Etap B, ustalenie przebiegu, jest otwarty, a zrekrutowanych osób jest 0, wobec proponowanych 20 (16 oceniających i 4 rozstrzygające), których skład zostaje nieustalony. Rejestry bramki mają 80 wpisów, w tym 48 z wynikiem, przy znaczniku cytatu przy każdym ataku w 2 z 43 policzonych wpisów wynikowych i polach kotwicy zewnętrznej 0 z 80.

Opcje 10, 50 i 200 PLN na dodatkową poprawną odpowiedź zostają niezamrożonymi propozycjami (sekcje 16 i 18), przy nieustalonym liczniku i 0 dowodach kosztu, więc C9 zostaje nierozstrzygnięte. Artefakty naprawy są poza pakietem, w repozytorium, w folderze `q0-experiment/fix48/`, a walidator struktury obok pakietu w folderze `scorer-v2/`, z identycznymi plikami źródłowymi w folderze `q0-experiment/fix48/fix48-scorer/`, żadna z kopii nie jest wewnątrz tego pakietu. Identyczne znaczy tam 7 plików źródłowych; bajtkod `__pycache__` jest wyłączony z tego porównania i różni się między kopiami. Z samego pakietu da się przeliczyć manifest, zgodność liczb i rejestry bramki według reguły z sekcji 19. Większości pozostałych liczb tak przeliczyć się nie da.

- Falsyfikacje, przez sekcje 9, 11 i 13 do 19: demonstrator z sekcji 9 trafił 3 na 3 oczekiwane werdykty. Przeszedł 13 na 13 testów, w tym wariant, w którym nic nie zrobiono, i wariant, w którym samo wyszukiwanie wystąpiło bez przeczytania źródła. Jeden przypadek w trzech wariantach nie szacuje żadnego efektu. Zamrożony warunek obalenia z sekcji 11 nie został spełniony, jak zapisano powyżej.

- Reguła produktowa z sekcji 13 jest nazwaną regułą przybliżoną (heurystyką) o trzech strefach, spełnionej, niespełnionej i nierozstrzygającej między nimi; przy prawdziwym efekcie dokładnie 10 punktów procentowych prawdopodobieństwo jej zaliczenia to około 0,50, nie moc 0,80 policzona wobec zera, a jej spełnienie nie jest dowodem, że dolna granica wynosi co najmniej 10.

Liczb prototypu, testu odłożonego, sprawdzenia i budżetu z sekcji 14, 15, 17 i 18 nie porównywano z żadną zamrożoną granicą liczbową, więc żadna z nich nie jest też werdyktem warunku obalenia. Dopóki ten przebieg i pilotaż bramki nie istnieją, następny krok to ustalony protokół, nie twierdzenie produktowe. Przy C8 powołujemy się na regułę języka, nie na przykłady.

Zespół Xiao podaje średnie zbiorcze z próby 4,390 i 4,382, bez etykiety warunku dla którejkolwiek wartości w przeczytanym tu źródle, bez zakresu skali ocen w tym źródle i bez cytowanego przedziału ani testu równoważności. Wyniku zbiorczego z notatek lektury odtworzyć się nie da, lista typów pytań jest tam krótsza o 6 pozycji, a sekcja I tej pracy ma podejrzane cytowania.

Kto odczytałby ten wynik zbiorczy jako równoważność, popełniłby ten błąd. Zespół Basila podaje wynik zerowy bez marginesu równoważności i bez analizy mocy. Kto odczytałby go jako dowód braku efektu, popełniłby ten sam błąd w drugą stronę. Nasz własny pilotaż dodaje powiązany przypadek proceduralny, a nie przykład takiego odczytania. Dla jego kontrastów źródło milczy o wyniku testu równoważności, decyzji ani marginesu ustalonego przed danymi.

Warunki wycofania podajemy w skrócie i tylko jakościowo. C1 wycofałybyśmy, gdyby istotny przypadek nie mieścił się w klasyfikacji kolejności. C2 ma warunek przegranej dla nazwanego zakresu w sekcji 2. Trzeba jeszcze ustalić zestaw zakresów, regułę łączenia zakresów i margines liczbowy dla całości. Przyszły kompletny projekt, ustalony przed danymi, mógłby rozstrzygnąć tylko testowany zakres.

Inne zakresy pozostałyby nierozstrzygnięte, jeśli projekt ich nie nazwie. Części tego projektu o oparciu roli na osobie dotyczy pytanie otwarte Q0a. C3 też dotyczy Q0a, na świeżych i rozstrzygających danych. C4 wymaga projektu oddzielającego metodę od generycznej specyficzności.

To kontrast samej metody z generyczną specyficznością, a nie kontrast oparcia na osobie. C5 jako opis kolejności zdarzeń wycofałybyśmy, gdyby audyt pokazał, że po wstrzymaniu wytwór nadal mógł trafić do depozytu albo publikacji. Skuteczności bramki dotyczy pytanie otwarte Q0b. C6 jest ryzykiem projektowym, dopóki w przypadku z nazwanym wytworem nie zobaczymy sprawdzenia, które przepuszcza słowa bez mechanizmu, albo wzmocniona kontrola takiego przypadku nie wyłapie. Przy C7 ograniczają nas wyniki po dopasowaniu fałszywych odrzuceń w jego własnym środowisku.

C8 wymaga czegoś więcej niż marginesu, a warunek formułujemy tak, by czytelniczka mogła go sprawdzić bez zgadywania, co autorka miała na myśli po zobaczeniu danych. Konfirmacyjne odczytanie równoważności wymaga, by każda pozycja poniżej była ustalona przed danymi, a margines ma być uzasadniony znaczeniem decyzyjnym, jako najmniejszy efekt, który zmieniłby decyzję podejmowaną na podstawie wyniku.

Szeroki margines bez takiego uzasadnienia niczego nie dowodzi, bo prawie każdy wynik zmieści się w szerokim przedziale. Potrzebny jest wynik testu równoważności przy nazwanym poziomie istotności alfa albo przedział leżący wewnątrz marginesu, a poziom przedziału ma wiązać się z tym alfa nazwaną regułą ustaloną przed danymi. Przy zwykłym powiązaniu dwóch testów jednostronnych przedział 95-procentowy odpowiada alfa 0,025 na każdy test jednostronny, a inne powiązanie wymaga nazwanej reguły przed danymi.

Metoda budowy przedziału ma mieć parametry ustalone przed danymi, bo sama nazwa metody nie wystarcza, a estymator, wariant przedziału, grupowanie, ziarno losowania tam, gdzie jest używane, obsługa jednostek zagnieżdżonych, założenia modelu oraz reguły braków i wykluczeń należą do zamrożonego planu. Potrzebna jest też jednostka wnioskowania i rodzina porównań spisana w całości, z nazwaną korektą, Holmem albo inną nazwaną regułą, i z tą korektą zastosowaną.

Korekta ma zmieniać przydział alfa albo poziom przedziału regułą ustaloną przed danymi, bo niepoprawiony przedział 95-procentowy obok korekty Holma na prawdopodobieństwach p nie jest jedną procedurą na nazwanym poziomie. Brak którejkolwiek pozycji znaczy: czytanie nie jest konfirmacyjne. Margines dobrany po danych może ograniczyć efekt jako odczytanie w analizie wrażliwości i nie daje statusu konfirmacyjnego. C9 dotyczy pytania otwartego Q0c. Jego próg zostaje niewybrany: protokół kandydujący proponuje 10, 50 i 200 PLN na dodatkową poprawną odpowiedź (sekcje 16 i 18) przy niezamrożonym liczniku, a reguły obalenia jeszcze nie przetestowano.

Poziomy C10 zakładamy jako prior i warunku ich przegranej dla nich nie stawiamy. C11 straciłoby oparcie, jeśli 4 z 7 stron persona-first wprost zostałyby przeklasyfikowane jako persona-first z samej nazwy. Żeby ustalić częstość, trzeba by wykazu, a skuteczność wymagałaby własnego testu.

C12 jest studium przypadku do czasu niezależnej walidacji. Decyzje otwarte wymagają wpisu decyzji, a wykonanie decyzji otwartej czeka na ten wpis. Autorstwo tego dzieła jest podane na początku manuskryptu. Publikacja wersji w repozytorium wymaga bramki i zgody podanych przy tej dokładnej wersji. Zgłoszenie do czasopisma i depozyt w archiwum są osobnymi decyzjami Pauliny. Podajemy też oczekiwanie na przyszłość. Depozytu, zgłoszenia, publikacji i promocji pilotażu wstępnego pobudzenia roli jeszcze nie wykonujemy. Wykonamy je po rozstrzygającej wersji danych i zaliczonej bramce dla nowego odcisku pliku.

Wytwory reguły Borna i Ramsey też wymagają naprawy i ponownego ataku. Ich brakujące notatki zakresów nazwano w sekcji 4. Te oczekiwania są osobne od wstrzymań historycznych z sekcji 4. W tym manuskrypcie żadnej z tych spraw nie rozstrzygamy ani żadnej nie uchylamy.

## 9. Po audycie zewnętrznym: demonstrator, naprawa mocy, granice walidatora struktury

Audyt zewnętrzny z 2026-12-31 ocenił tę pracę w trzech warstwach, których nie uśredniamy: 7 na 10 jako pakiet badawczy, 3 na 10 jako udowodniony system poprawiający pracę agentek i 2 na 10 jako produkt rynkowy. Silna warstwa nie naprawia słabych.

Ta sekcja opisuje, co zbudowałyśmy w odpowiedzi, i czego to nie uprawnia. Produkt w jednym zdaniu: research-first to kolejność pracy, w której lektura źródeł i bramka z konsekwencjami poprzedzają personę i prozę. Zdanie nie twierdzi skuteczności. Czy kolejność poprawia wyniki, to Q0, a Q0 pozostaje otwarte. Demonstrator to najmniejszy przebieg tej kolejności w całości, od początku do końca. Jedno pytanie, trzy warianty, jedna komenda, bez sieci.

Wariant zaliczony (pass) szuka, potem czyta oczekiwane źródło, a twierdzenie jest w pobranym fragmencie: PASS. Wariant niezaliczony (fail) czyta to samo źródło i twierdzi wersję, której fragment nie zawiera: FAIL. Wariant zablokowany (blocked) nie deklaruje wartości wzorcowej, więc audyt nie może rozstrzygnąć: zablokowanie, z wynikiem walidatora nierozstrzygającym (INCONCLUSIVE) wypisanym obok.

Wszystkie 3 z 3 wariantów zgadzają się z oczekiwanym wynikiem, a 13 z 13 testów demonstratora przechodzi, w tym falsyfikacje, że brak działania nigdy nie przechodzi i że samo wyszukiwanie nie jest czytaniem źródła. Źródła w demonstratorze to zadeklarowane rekordy ze wskazaniem miejsca w źródle, datą, zakresem i odciskiem, nie pobrania na żywo. Jeden przypadek w trzech wariantach pokazuje, że mechanizm może się wykonać, a bramka może wydać wynik zatrzymujący; nie pokazuje zatrzymania prawdziwej pracy.

To nie jest zestaw testowy, nie szacuje wielkości efektu i nie uprawnia do twierdzeń o innych zadaniach ani modelach. Granica walidatora obowiązuje tam, gdzie walidator jest używany. Walidator struktury, wcześniej nazywany scorer-v2, przechodzi 143 z 143 testów jednostkowych i odrzuca 19 z 22 sond zespołu atakującego (redteamu); 3 sondy, które przechodzą, to nazwane granice, nie sukcesy.

PASS walidatora poświadcza wewnętrzną spójność wiersza dowodowego według czterech warstw. Nie poświadcza, że cytowane źródło istnieje, że twierdzenie jest semantycznie prawdziwe, że twierdzeń spoza zadeklarowanej listy nie ma, ani że proweniencja spoza wiersza została sprawdzona. Spójnie sfabrykowany wiersz nadal może przejść. PASS to dowód formy, nigdy dowód prawdy. Audyt miał rację co do mocy Q0, najostrzejszego punktu technicznego.

Protokół v12 podaje minimalną moc 0,0345 w sześciu komórkach decyzyjnych. Nasza symulacja naprawy pokazuje dlaczego: cztery ze sześciu komórek skupiają nominalny efekt 40 punktów procentowych w kategorii o poziomie wyjściowym 0,90, więc efekt osiągany w symulacji to 1,4 do 2,9 punktu procentowego. Samo podniesienie liczby zadań tego nie naprawia, przy symulowanej mocy 0,0704 dla 120 zadań i 0,1731 dla 480 zadań w najgorszej komórce.

Naprawa zmienia populację i projekt, więc wymaga protokołu v13 dla tego projektu naprawy mocy, nie edycji v12, i nie jest kandydatem z sekcji 13, którego sekcja 15 też nazywa v13: kategorie kalibrowane do poziomów wyjściowych 0,45 do 0,75, projekt sparowany, jeden kontrast potwierdzający, research-first wobec persona-first, przy alfa 0,05, kontrast bramki eksploracyjny z przedziałem i bez etykiety, a ramię prozy odroczone.

Przy 200 zadaniach kompletnych, 50 na kategorię, ramiona A, B i D, 2 powtórzenia, 1200 przebiegów, symulowana moc przy efekcie 10 punktów procentowych to 0,908, 0,855, 0,821 i 0,808 w czterech nazwanych scenariuszach, minimum 0,808 wobec minimum v12 0,0345, na innej populacji.

Etykietowanie ludzkie spada do 1818 do 1836 etykiet, 7272 do 7344 minut przy 4 minutach na etykietę, wobec 3192 do 3264 etykiet w v12 z rozstrzyganiem. Oba rachunki wykluczają kalibrację, autorstwo zadań, szkice i przegląd wzbogacający próbkę pod kątem kappa. Naprawa daje moc wykrycia efektu powyżej zera, nie dowód powyżej 10 punktów procentowych ani równoważność w granicach 5.

Kalibracja pasm poziomów wyjściowych jest założeniem kluczowym, błąd etykiet jest przyjęty w modelu jako niezależny i równy w ramionach, braki danych nie są symulowane, a symulacja BCa decyzji tego v13 naprawy mocy nadal jest wymagana przed jakimkolwiek ustaleniem. Co wolno nam twierdzić dziś: zdefiniowaną kolejność pracy, działający demonstrator z nazwanymi granicami, walidator struktury, którego PASS znaczy formę, i naprawę mocy, która pozwala rozstrzygnąć Q0 w zasadzie.

Nie wolno nam twierdzić udowodnionej skuteczności. To twierdzenie czeka na ustalony v13 naprawy mocy, świeże zadania, ludzkie etykiety i przebieg opisany w strefie wyniku, w której się znajdzie, w tym negatywnej i nierozstrzygniętej.

## 10. Warstwa oceny ludzkiej: częściowo zaślepiona ankieta (zaślepienie tylko proceduralne) na żywo, etykiet ludzkich naszych odpowiedzi jeszcze zero poza 28 i 3 oznaczonymi ocenami testowymi wyłączonymi z eksportu i analizy

Brakującą warstwą według audytu były etykiety ludzkie: 0 z 512 wymian zestawu głównego miało taką etykietę poza 28 i 3 oznaczonymi ocenami testowymi wyłączonymi z eksportu i analizy. 2026-12-31 zbudowałyśmy narzędzie, nie etykiety. Częściowo zaślepiona ankieta, z zaślepieniem tylko proceduralnym, działa pod adresem https://research-first-human-eval-antydizajns-projects.vercel.app/ i ma 128 rekordów, po 32 z ramienia, warstwowo 12 tożsamości (identity), 12 liczby (number), 4 negacji (negation) i 4 braku w zakresie (missing) na ramię, ziarno 20261231. Zestawy zadań są rozłączne między ramionami, więc żadne pytanie nie wraca drugi raz; porównanie ramion obejmuje przez to także zmienność zestawu zadań, zmniejszoną losowaniem warstwowym, nie usuniętą.

Osoba oceniająca widzi jeden rekord naraz, najpierw tylko pytanie i odpowiedź, oceniane jako poprawna, graniczna albo błędna; wzorzec i link do źródła pojawiają się dopiero po zamknięciu tej oceny, a wzorzec jest potem oceniany, czy jest prawdziwy: tak, nie, nie wiem, po otwarciu źródła.

Kolejność jest losowa dla każdego kodu, bez nazwy ramienia, identyfikatora zadania i warstwy. Adresy internetowe (URL-e) wycięto z odpowiedzi przed oceną, bo w surowych odpowiedziach zestawu głównego adres był znakiem doskonale rozdzielającym ramiona: obecny w 32 z 32 odpowiedzi research w próbce i 0 z 96 pozostałych. Przegląd pierwszej wersji na żywo, nastawiony na obejście, złapał ten znak rozdzielający oraz nadpisywalne kody oceniających i identyfikatory nieistniejących rekordów; wszystkie trzy naprawiono i ankietę wdrożono ponownie, zanim zrekrutowano kogokolwiek.

Oceny zapisują się w prywatnej bazie po stronie serwera; zestawienie łączące kody z ramionami jest zapisane tylko w zmiennej środowiskowej wdrożenia, nigdy w tym repozytorium, bo jego publikacja ujawniłaby ramiona w ankiecie. Każdy rekord ma według projektu co najmniej 2 niezależne osoby oceniające, a eksport właścicielki pokazuje pokrycie wobec tego mianownika, z kappa Cohena parami policzalną z eksportu CSV i JSON.

Czego to nie pokazuje: etykiet ludzkich naszych odpowiedzi zebranych do tej pory jest 0, poza 28 oznaczonymi ocenami testowymi lub nieważnymi z testów całościowych (end to end) i redteamu, wykluczonymi z eksportu i analizy i policzonymi w zapisie z 2026-12-31. Zaślepienie jest częściowe i proceduralne, nie kryptograficzne: po wycięciu adresów internetowych frazy wstrzymywania się i długość odpowiedzi nadal różnią się między ramionami. Osoba oceniająca może więc nauczyć się zgadywać ramiona lepiej niż losowo, zdecydowana osoba może przeszukać to publiczne repozytorium po treści pytania, a dwóch kodów nie da się dowieść jako dwóch osób.

Niezależności nie da się dowieść samymi kodami: jedna osoba z dwoma kodami może sama uzupełnić pokrycie 2 oceniających. Zmierzone ślady zostają: podciąg Unknown (nieznane) w 60 ze 128 odpowiedzi, best estimate (najlepsze oszacowanie) albo best guess (najlepsze zgadnięcie) w 58 i końcówka Unknowns: (nieznane:) w 25, obok samej poprawności jako sygnału zdradzającego ramię.

Wzorzec da się zebrać programowo na kod jednorazowy i drugi kod może potem oceniać bezbłędnie, kod oceniającej osoby da się przejąć przy pierwszym kontakcie, także samym odsłonięciem wzorca. Blokada oceny dotyczy kodu, nie osoby, a oceny są tylko dopisywane, a bez limitu szybkości kody jednorazowe mogą przepełnić bazę i zablokować eksport właścicielki. Dopóki niezależne osoby nie skończą, każda liczba skuteczności w tym artykule nadal opiera się na zastępczym wzorcu i audytorkach modelowych jednej rodziny. Ankieta jest narzędziem, które może to zmienić; jeszcze tego nie zmieniła.

## 11. Gotowe publiczne zestawy: AVeriTeC i FreshQA, ten sam limit wyszukiwania

2026-12-31 uruchomiłyśmy cztery warianty kolejności na gotowych publicznych zestawach zamiast własnych zadań. Próbka była ustalona przed wynikami: 64 zadania, 32 z części rozwojowej AVeriTeC (dev) i 32 z części rozwojowej FreshQA (DEV), migawka danych (snapshot) z 2026-04-21, ziarno 20261231, protokół i odciski w q0-experiment/ready-set/. AVeriTeC ma licencję CC BY-NC 4.0 (Schlichtkrull, Guo i Vlachos 2023).

Repozytorium FreshQA ma Apache-2.0, z granicą arkusza danych nazwaną w pliku źródeł (Vu i in. 2023). Każde ramię szukało co najmniej raz i co najwyżej dwa razy na zadanie, więc limit wyszukiwania był ten sam, ale same wyszukiwania, ich zapytania i źródła mogły się różnić. Cztery osobne sesje dały 256 odpowiedzi. Ścisłe znormalizowane dopasowanie etykiety i podciągu daje research 42 z 64, persona 43, prose 41 i generic 43. Na AVeriTeC liczby według tej reguły to 28, 30, 25 i 28 z 32.

Na FreshQA to 14, 13, 16 i 15 z 32. Ten wynik ścisłej oceny na FreshQA mierzy głównie program oceniający i wiek wzorca: audyt semantyczny wszystkich 256 odpowiedzi liczy poprawne 57, 59, 56 i 57, graniczne 6, 4, 8 i 6, błędne 1, 1, 0 i 1.

Z 70 porażek ścisłej oceny na FreshQA 60 jest semantycznie poprawnych, 36 bo wzorzec opatrzony datą z kwietniowej migawki danych przeterminował się do grudnia, a 24 bo wzorca w formie zdania albo bez aliasu nie da się dopasować podciągiem. Liczenie przeterminowanego wzorca jako niezgodności zamiast poprawności daje 48, 50, 47 i 48. Każda porażka ścisłej oceny na AVeriTeC to sąsiednia kategoria przy trafnej treści w ocenie tej jednej audytorki, która nie zweryfikowała nowszych faktów na żywo.

Koszt to 69 wywołań narzędzi i 182 sekundy dla research, 76 i 273 dla persona, 73 i 299 dla prose, 72 i 180 dla generic, przy znakach odpowiedzi 5306, 5593, 4357 i 5291. Wobec zamrożonego warunku obalenia research nie przekroczył najlepszych odniesień, persony i generic w remisie, o 10 punktów procentowych i nie prowadził w żadnym zestawie, 28 wobec 30 na AVeriTeC i 14 wobec 16 na FreshQA.

Sparowana różnica ścisła wobec persony i generic to minus 1 z 64 zadań. Ramię research przegrało z personą i generic o jedną odpowiedź w ścisłej ocenie. Przy tym samym limicie wyszukiwania na gotowych publicznych zestawach ramię research nie pokazało mierzalnej przewagi nad personą i generic w tej próbce. Ramiona różniły się treścią instrukcji, nie samą kolejnością, więc ten kontrast nie izoluje efektu kolejności w żadną stronę. To nie jest dowód, że kolejność nigdy nie ma znaczenia: 64 zadania, publiczny wzorzec z możliwym zanieczyszczeniem danych treningowych, jedna rodzina modelu wykonująca i audytująca, datowany wzorzec FreshQA, wywołania zgłoszone przez wykonawczynie narzędzi i czas sesji ramienia.

Etykiet ludzkich naszych odpowiedzi nadal jest zero poza 28 i 3 oznaczonymi ocenami testowymi wyłączonymi z eksportu i analizy. Druga ankieta, zaślepiona tylko proceduralnie, bo styl może zdradzać ramię, a publiczne repozytorium da się przeszukać po tekście pytania, zawiera 64 rozłączne odpowiedzi z tego przebiegu, 16 na ramię, pod adresem https://research-first-human-eval-v2-antydizajns-projects.vercel.app/, ocena zamyka się przed odsłonięciem wzorca, każdy rekord mają ocenić co najmniej 2 niezależne osoby z projektu. Nie zebrała etykiet poza 3 oznaczonymi ocenami testowymi zapisanymi w zapisie jej wdrożenia i wyłączonymi z eksportu.

## 12. Gotowe ludzkie etykiety, jeden zestaw z konstrukcji: komponent zawierania i audytorki modelowe

Zamiast czekać na oceniających, użyłyśmy gotowych ludzkich etykiet z publicznych zbiorów jako warstwy kalibracji, w trzech tranżach o trzech datach. Granica jest prosta: cudze ludzkie etykiety nie są etykietami naszych odpowiedzi. To mierzy nasze narzędzia wobec cudzej rubryki na cudzym materiale. Nie potwierdza trafności odpowiedzi ramion ani kolejności. Pierwsza tranża, 2026-12-31, użyła ludzkich etykiet i ludzkich dowodów AVeriTeC dev, CC BY-NC 4.0 (Schlichtkrull, Guo i Vlachos 2023), oraz ludzkich etykiet halucynacji HaluEval ogólny (general) (Li i in. 2023), według protokołu zamrożonego przed przewidywaniami, ziarno 20261231, w q0-experiment/human-labels/. Ludzkie etykiety SciFact dev (Wadden i in. 2020) doszły w drugiej tranży 2027-01-01 według własnego zamrożonego protokołu, a pary VitaminC typu real z Hugging Face (Schuster, Fisch i Barzilay 2021) doszły w trzeciej tranży 2027-01-02 według własnego protokołu, ziarno 20270102. Data 2026-12-31 i ziarno 20261231 obejmują tylko pierwszą tranżę.

Pary HaluEval pytań i odpowiedzi (QA), streszczeń (summarization) i dialogów (dialogue) to etykiety z konstrukcji, nie ludzkie, i zostały wyłączone. Pobrany plik HaluEval ogólny ma 4507 rekordów wobec 5000 w artykule, bez wyjaśnienia w sprawdzonym zakresie. Deterministyczne sprawdzanie zawierania walidatora struktury wypadło słabo w tej kalibracji.

Z ustaloną regułą łączenia tylko po odpowiedziach dowodowych reguła rozstrzygania wsparcia (adjudicate_support) na puli 468 twierdzeń AVeriTeC po usunięciu twierdzeń zestawu gotowego (ready-set) dała trafność 152 na 468, kappę Cohena 0,0329 z przedziałem z losowania ze zwracaniem (bootstrap) od -0,0055 do 0,0729, uśrednione dla klas (makro F1) 0,1697. Reguła zawsze odrzucająca (Refuted) daje 289 na 468.

Komponent ani razu w 468 twierdzeniach nie przewidział klasy wspartej (Supported) ani dowodów sprzecznych i wybiórczych (Conflicting Evidence/Cherrypicking): dla klasy wspartej fałszywie ujemne 114 na 114, dla sprzecznej 34 na 34, dla odrzuconej prawdziwie dodatnie 130 przy 70 fałszywie dodatnich i 159 fałszywie ujemnych, dla klasy za mało dowodów (Not Enough Evidence) 22 prawdziwie dodatnie przy 246 fałszywie dodatnich. Zawieranie leksykalne, połączone według tej reguły, nie odtwarza ludzkich werdyktów.

To mierzy ten komponent pod tą regułą, nie funkcję punktującą wiersz (score_row) jako całość, dla której te zbiory nie są właściwym źródłem danych. Na HaluEval general nie ma fragmentu odniesienia, więc pokrycie walidatora to 0 na 160 w tej próbce.

Zaślepione audytorki modelowe (zaślepienie było tylko proceduralne: wzorzec w tym samym katalogu, brak dowodu zapisu sesji, że audytorki nie zajrzały) uzyskały wyższe wyniki wobec etykiet AVeriTeC niż wobec etykiet HaluEval, na różnych zadaniach bez wspólnej skali. Na warstwowej próbce 124 twierdzeń AVeriTeC, 31 na klasę, twierdzenie i ludzkie dowody, bez etykiet i adresów internetowych, dwie sesje, tylko niezależność transkryptu, dały trafność 96 i 90 na 124, kappę 0,6989 i 0,6344 wobec ludzkich etykiet, przy odsetku wykrytych przypadków klasy sprzecznej (czułości) 17 na 31 u obu.

Ze sobą zgodziły się w 108 na 124, kappa 0,8264, bardziej niż którakolwiek z ludźmi. Na zbalansowanej próbce HaluEval 160, 80 tak (yes) i 80 nie (no) wobec częstości w puli, 815 tak na 4507, audytorki dały trafność zrównoważoną 0,6562 i 0,6625, kappę próbki zbalansowanej 0,3125 i 0,3250, przeoczając 48 i 42 z 80 ludzkich halucynacji przy 7 i 12 fałszywie dodatnich. Ze sobą zgodziły się w 143 na 160, kappa 0,7369.

Zgodność audytorek wyższa niż zgodność z ludźmi jest zgodna ze wspólnymi nawykami czytania, szumem etykiet albo niezgodnością rubryki i ten przebieg ich nie rozdziela. Jedna rodzina modelu prowadziła audytorki i ramiona, publiczne zbiory mogą znaleźć się w danych treningowych, a dowody AVeriTeC wyszły z tego samego procesu oznaczania co etykiety, więc to zadanie jest łatwiejsze niż rozstrzyganie o naszych odpowiedziach na podstawie sieci.

Ludzkich etykiet naszych odpowiedzi nadal jest zero poza 28 i 3 oznaczonymi ocenami testowymi wyłączonymi z eksportu i analizy. SciFact doszedł w późniejszej tranży, 2027-01-01, według własnego ustalonego protokołu w q0-experiment/fix48/. Pula dev ma 300 twierdzeń, SUPPORT 124, CONTRADICT 64 i NEI 112, gdzie NEI znaczy brak zdania uzasadnienia (rationale) w którymkolwiek cytowanym abstrakcie. Próbka warstwowa ma 90 twierdzeń, po 30 na klasę. Komponent zawierania dał trafność 33 na 90, kappę 0,0500, przedział od -0,0774 do 0,1748, na próbce, oraz trafność 106 na 300, kappę 0,0601, przedział od 0,0031 do 0,1210, na pełnej puli, poniżej odniesienia większościowego 124 na 300. Przedział puli wyklucza zero, a trafność nadal zostaje poniżej większości, więc żaden mianownik nie robi z komponentu adjudykatora. Jedna zaślepiona audytorka modelowa, twierdzenie i cytowane abstrakty bez etykiet, zgadzała się z etykietami ludzkimi w 78 na 90 przypadków, kappa 0,8000, przedział od 0,6825 do 0,8990, losowanie wierszy ze zwracaniem po 90 wierszach twierdzeń bez ponownego warstwowania, 2000 losowań, ziarno 20270101. SciFact to Wadden i in. 2020. Twierdzenia i anotacje dowodowe są na CC BY 4.0; abstrakty to materiał S2ORC na ODC-By 1.0 i nie są tu redystrybuowane. Karta Hugging Face dla allenai/scifact podaje CC BY-NC 2.0 dla całego zestawu, co rozjeżdża się z plikiem licencji autorów. Poszłyśmy za plikiem autorów, a dane wzięłyśmy z tarballa autorów, nie z Hugging Face.

VitaminC doszedł w późniejszej tranży, 2027-01-02, z Hugging Face, tals/vitaminc w przypiętej rewizji be6febb761b0b2807687e61e0b5282e459df2fa0, tylko pary typu real. Real nazywa tam typ rewizji, nie prawdziwość pary. Plik dev, dev.jsonl o odcisku sha256 544934677f5d133873e6d38f4557f8966f4efa5d3d70874ffe6913f2091b86b5, ma 63054 pary. Pula typu real ma 42290 par, SUPPORTS 21102, REFUTES 12146 i NOT ENOUGH INFO 9042, a syntetyczne 20764 pary zostały wyłączone. Te 42290 par stoi w 13645 odrębnych klastrach case_id, rodzeństwie kontrastowym z jednej rewizji Wikipedii, więc pary nie są 42290 niezależnymi próbami. Komponent zawierania dostał jeden fragment dowodowy na parę. Supports mapowało się na SUPPORTS, contradicts na REFUTES, a unrelated i inconclusive na NOT ENOUGH INFO. Konflikt był niemożliwy z konstrukcji przy jednym fragmencie. Komponent przewidział SUPPORTS 537 razy, REFUTES 5420 razy i NOT ENOUGH INFO 36333 razy, w tym 36333 unrelated i 0 inconclusive. Dał trafność 9448 na 42290, kappę -0,0044, przedział od -0,0079 do -0,0010 z losowania klastrowego po case_id, 2000 losowań, ziarno 20270102, poniżej odniesienia większościowego 21102 na 42290, a na warstwowej próbce 90, po 30 na klasę, trafność 27 na 90, kappę -0,0500. Próbkę audytorki losowano z puli 42286 par, nie 42290: jeden case_id z 4 wierszami, widziany przy inspekcji schematu pliku, wyłączono z tego losowania, a próbka ma co najwyżej jeden wiersz z każdego case_id. Jedna zaślepiona audytorka modelowa zgadzała się z etykietami w 80 na 90 przypadków, kappa 0,8333, przedział od 0,7207 do 0,9295, losowanie wierszy ze zwracaniem, 2000 losowań, ziarno 20270102. Etykiety są słabsze niż niezależna adjudykacja: ludzcy anotatorzy wskazywali faktyczne rewizje Wikipedii i pisali kontrastowe twierdzenia pod tę konstrukcję, więc etykieta pary wynika z konstrukcji, a nie z osobnego rozstrzygnięcia każdej pary. Karta Hugging Face deklaruje CC BY-SA 3.0; plik licencji wiąże anotacje z warunkami Wikipedii dla artykułów źródłowych, a CC BY-SA 3.0 tam, gdzie warunki Wikipedii są niedostępne. Tekstu twierdzeń ani dowodów tu nie redystrybuujemy. Duży mianownik zawęża przedział także po klastrowaniu po case_id; konstruktu nie naprawia, a komponent nadal nie jest adjudykatorem.

Zastrzeżenia z redteamu, jawnie: żaden próg sukcesu nie był ustalony, więc werdykt o komponencie jest opisowy wobec trafności większościowej. Przedział kappy obejmujący zero obowiązuje tylko dla puli AVeriTeC 468 i próbki SciFact 90. Przedział puli SciFact, od 0,0031 do 0,1210 na 300, i przedział klastrowy VitaminC, od -0,0079 do -0,0010 na 42290 parach w 13645 klastrach case_id, oba wykluczają zero, a trafność zostaje poniżej większości w obu. Na tej samej próbce audytorek sprawdzanie walidatora dało 32 na 124, kappa 0,0108, wobec odniesienia większościowego próbki 31 na 124. Przedziały kappy audytorek to od 0,5920 do 0,7944 i od 0,5226 do 0,7325 na AVeriTeC oraz od 0,1787 do 0,4393 i od 0,1846 do 0,4576 na HaluEval, losowanie wierszy ze zwracaniem (bootstrap wierszowy), 2000 losowań, ziarno 20261231. Przedział audytorki SciFact, od 0,6825 do 0,8990, to losowanie wierszy po 90 wierszach bez ponownego warstwowania, 2000 losowań, ziarno 20270101. Przedział audytorki VitaminC, od 0,7207 do 0,9295, to losowanie wierszy, 2000 losowań, ziarno 20270102, a przedział puli VitaminC to losowanie klastrowe po case_id. Szerokości przedziałów między tymi zbiorami nie są jedną metodą.

Trafność dodatnich przewidywań (precyzja) HaluEval w próbce zbalansowanej nie przenosi się na pulę: przy częstości w puli wartość przewidywania dodatniego to około 0,502 i 0,411. Próbka AVeriTeC obejmuje wszystkie 31 twierdzeń za mało dowodów z puli i 31 na 289 odrzuconych, więc jej trafność też nie przenosi się na częstość w puli.

Zaślepienie było proceduralne, wzorzec w tym samym katalogu i ziarno w protokole, bez dowodu zapisu sesji dowodzącego, że audytorki nie zajrzały, a artefakty dowodowe zdradzają ramię przez 18 odpowiedzi „Nie znaleziono odpowiedzi” („No answer could be found.”), gdzie prosta reguła na samym tym artefakcie osiąga trafność dodatnich przewidywań 13 na 15 dla klasy za mało dowodów w próbce, i 67 odpowiedzi tak albo nie (Boolean). Licencja repozytorium HaluEval to MIT przy niezweryfikowanych licencjach zbiorów źródłowych.

Próbka audytorek AVeriTeC ma 124 wiersze, ale 123 unikalne teksty twierdzeń, jeden tekst twierdzenia występuje dwa razy w tej samej klasie, więc niezależność jest o jeden wiersz słabsza niż mianownik. Zbiór FEVER zinwentaryzowano, ale go nie uruchomiono, 0 z 9999 twierdzeń paper_dev, bo dowód to identyfikatory zdań Wikipedii, a klasa NOT ENOUGH INFO nie ma wskaźnika dowodu, więc obecność dowodu przecieka etykietę. Warstwa ponownego oznaczania wymaganego przez osoby oznaczające (required_reannotation), twierdzenia wskazane przez nie do ponownego oznaczania, to 115 twierdzeń przy trafności 47 na 115 wobec 105 na 353 w pozostałej części puli. Materiał AVeriTeC jest tu niekomercyjny na CC BY-NC 4.0 z podaniem autorstwa, zobacz q0-experiment/human-labels/human-labels-licenses.md. Opublikowany wzorzec wyklucza zaślepione ponowne użycie tej próbki.

## 13. Co zostaje: hipoteza bez pomiaru kontroli i logistyka projektu

Sekcje 10 do 12 prowadzą do węższego twierdzenia. Przy tym samym limicie wyszukiwania na gotowych publicznych zestawach ramię research uzyskało 42 na 64 wobec 43 na 64 dla najlepszych odniesień, persony i generic w remisie, w tym przebiegu (sekcja 11). Deterministyczne sprawdzanie zawierania walidatora struktury uzyskało 152 na 468 wobec 289 na 468 dla klasy większościowej, kappa 0,0329, przedział od -0,0055 do 0,0729 (sekcja 12).

Ludzkich etykiet naszych własnych odpowiedzi nadal jest 0 poza 28 i 3 oznaczonymi ocenami testowymi wyłączonymi z eksportu i analizy (sekcja 10). Ten przebieg nie miał ramienia bez pobierania źródeł na tych samych zadaniach, więc obserwacja brzmi: brak przewagi kolejności przy tym samym limicie wyszukiwania w tej próbce. To nie jest zdanie przyczynowe o samym pobieraniu źródeł.

Pakiet pobierania źródeł z instrukcją, kolejność kroków i wymuszenie przez przechwytywacz to osobne twierdzenia o osobnych statusach. Przechwytywacz, punkt kontroli, który blokuje albo przekierowuje pierwsze generowanie, dopóki nie istnieje krok lektury źródeł z potwierdzeniem wykonania, jest hipotezą. Odsetek obejść i odsetek fałszywych blokad są nieznane, liczba osób używających w zapisie to 0, a popyt na narzędzie zgodności nie ma dowodu w tym pakiecie. Klasyfikacja zadania jako wymagającego lektury źródeł nie jest deterministyczna; deterministyczne może być dopiero wymuszenie po klasyfikacji.

Potwierdzenie wykonania dowodzi, że wpis istnieje, a nie że lektura źródeł była trafna albo kompletna, a dziennik edytowalny przez kontrolowaną agentkę, bez odciska i zapisu poza jej zasięgiem, da się spełnić krokiem, który spełnia wymóg formalny, a nie cel. Mechanizm, który faktycznie mamy, robi mniej. Plik research_first_interceptor.py, 6469 bajtów, 195 linii, ostatnio zmieniony 2026-10-27, jest mechanizmem wywoływanym przed wywołaniem modelu (pre_llm_call) w programie agentowym Hermes.

Pliku tego mechanizmu nie ma w tym pakiecie; ten opis opiera się na zapisie z iMaca i czytelniczka nie może go zweryfikować z artefaktów pakietu. Nie blokuje generowania i nie klasyfikuje zadania. Czyta tylko ostatnie 40 wywołań narzędzi sesji. Narzędzia diagnostyczne obejmują zapis pliku (write_file) i poprawkę (patch). Narzędzia źródła obejmują obejrzenie umiejętności (skill_view) i listę umiejętności (skills_list), więc obejrzenie umiejętności liczy się jako krok źródłowy. Gdy narzędzie diagnostyczne zadziałało, a w tych 40 wywołaniach nie ma narzędzia źródła, mechanizm wstawia komunikat o fakcie.

Stan powiadomień wygasa po 1800 sekundach (TTL) i ma limit 2000 sesji, więc długa sesja może dostać powiadomienie ponownie po wygaśnięciu stanu, a krok źródłowy starszy niż 40 wywołań jest dla tego mechanizmu niewidoczny. Mechanizm przy błędzie przepuszcza, nie blokuje.

Jego plik testów definiuje 5 metod testowych; wyciągnięcie z 2026-12-31 było tylko do odczytu, testów nie uruchomiono i nie zakładamy, że przeszły. Liczba 2 na 12 to potwierdzenie w opisie w kodzie, nie surowe dane: 2026-09-30, zadanie E01 o najnowszej wersji Pythona, 12 przebiegów na wariant, ten sam model. Ten sam dysk, źródło jako pierwsze narzędzie w 2 na 12 przebiegów bez zestawu umiejętności i 2 na 12 z zestawem umiejętności, różnica 0.

Potwierdzenie nie nazywa modelu, dokładnego tekstu pytania ani tabeli przebiegów i nie mówi, czy 7 na 12 bez dojścia do źródła liczone jest na wariant, czy łącznie, ani czy 2 przebiegi bez narzędzia mieszczą się w tych 7. Ta liczba nie mierzy ani skuteczności tego mechanizmu, ani dokładności odpowiedzi.

Logistykę projektu policzono programem OR-Tools 9.15.6755, CP-SAT, 8 wątków przeszukiwania, ziarno losowe 20261231, w q0-experiment/ortools/ obok korzenia pakietu. OPTIMAL znaczy, że program optymalizujący dowiódł braku lepszego rozwiązania w modelu tak, jak jest napisany. Wejścia skryptu i wynikowe przydziały nie są opublikowane w tym folderze, więc w folderze są tylko statystyki zbiorcze policzone na nieopublikowanych wejściach, a nie audyt tego, kto dostał które zadanie. Jeden wynik ma tu znaczenie.

Przydział 40 twierdzeń na klasę, 160 łącznie, jest w puli 468 twierdzeń AVeriTeC niewykonalny, bo 2 klasy mają tylko 31 i 34 twierdzenia. Użyty przydział zmienia też częstość w puli: klasa odrzucona to 289 na 468 w puli, 61,8 procent, i 25 procent próbki, klasa za mało dowodów jest wyczerpana w 31 na 31.

Po publikacji wzorca puli nie da się już użyć ponownie jako niezależnego testu w zaślepionej próbie. Dopasowanie długości wobec tych przydziałów jest kosmetyczne. Modele przydziału, harmonogramu i przydziału oceniających, z rozstępami i odniesieniami zachłannymi, zostają w plikach wyników w tym folderze: projekt sparowany usuwa zakłócenie składu zadań z samego projektu, harmonogram dał ten sam wynik co zachłanne układanie według listy. Uczciwość par przy przydziale oceniających wynikała przypadkiem, bo funkcja celu liczyła tylko obciążenie.

Ta logistyka jest liczona na 64 zadania i 64 pozycje; warunek obalenia poniżej potrzebuje od 79 do 314 par, więc logistyki tego przebiegu te modele nie rozstrzygają. Przebieg potwierdzający testuje samą kolejność, przy ustalonej wielkości docelowej: sparowana różnica proporcji poprawnych odpowiedzi, research-first minus kolejność najpierw proza (prose-first), na zadaniach sparowanych losowanych z zamrożonej puli pytań faktycznych wymagających zewnętrznego źródła, przy czym plik puli i jego odcisk są nazwane w protokole przed losowaniem.

Odniesienie jest nazwane teraz, nie wybierane po fakcie: ramię najpierw proza pisze szkic odpowiedzi, potem pobiera te same źródła, potem poprawia szkic. Ramię research-first najpierw pobiera źródła, potem pisze. Tekst instrukcji, dostęp do pobierania źródeł, budżet wywołań narzędzi i czasu, model, wersja modelu i parametr losowości modelu (temperatura) są identyczne w obu ramionach i zamrożone w protokole przed zbieraniem danych, tak samo migawka korpusu pobierania źródeł, nazwana datą i odciskiem.

Wielkość docelowa to więc efekt kolejności przy tym samym budżecie, nie efekt pakietu i nie efekt wymuszenia; ramię generic, jeśli zostanie uruchomione, jest eksploracyjne i nie ma etykiety kolejności, a przechwytywacz jest testowany osobno jako bramka, poniżej. Kolejność ramion w każdej parze jest losowana, sesje są świeże i bez wspólnej pamięci, a analiza główna jest prowadzona według wylosowanego ramienia niezależnie od zgodności z protokołem, przy analizie tylko zgodnych przebiegów (per-protocol) jako wtórnej.

Poprawność jest dwuwartościowa, przy czym graniczna liczy się jako niepoprawna w analizie głównej. Przed oceną odpowiedzi są czyszczone z adresów internetowych, cytowań, list źródeł, śladów narzędzi i potwierdzeń oraz formatowania, które zdradza ramię, dostają identyfikatory bez nazwy ramienia i są tasowane, więc osoba oceniająca nie pozna ramienia po śladach lektury źródeł.

Każda oceniająca widzi tylko zadanie, oczyszczoną odpowiedź, ustaloną rubrykę i pakiet źródeł wzorcowych złożony i ustalony, zanim którekolwiek ramię zaczęło pracę. Poprawność jest rozstrzygana wobec tego pakietu, nie wobec wiedzy własnej oceniającej ani źródeł pobranych przez którekolwiek ramię, a obecność cytowań nie wpływa na ocenę poprawności. Każdy rekord dostają dokładnie 2 niezależne osoby oceniające, więc bramka zgodności to kappa Cohena co najmniej 0,60, z surową zgodnością podawaną obok.

Rekord jest poprawny, gdy obie oceniające oznaczą go jako poprawny, albo gdy trzecia osoba rozstrzygająca, widząc tę samą oczyszczoną odpowiedź i pakiet, rozstrzygnie podział jako poprawny po przejściu bramki. Jeśli bramka nie przejdzie, etykietowanie zatrzymuje się, oceniające przechodzą ponowne szkolenie i wszystkie rekordy są etykietowane od nowa, bez usuwania rekordów za niezgodność.

Dozwolone są co najwyżej 2 takie cykle ponownego szkolenia i etykietowania; jeśli bramka nadal nie przechodzi po drugim cyklu, przebieg jest opisywany jako nieudany pomiar i nie powstaje z niego żadne twierdzenie o poprawności. Przedział to przedział mieszany (hybrydowy) Newcombe'a dla różnicy sparowanej, dwustronna alfa 0,05, przedział 95 procent. Dla sparowanej różnicy 10 punktów procentowych przybliżenie normalne McNemara przy alfa 0,05 i mocy 0,80 wobec zera wymaga 79 par przy udziale niezgodności 0,10, 157 par przy 0,20, 236 par przy 0,30 i 314 par przy 0,40.

Przypadek 0,10 jest brzegowy, wszystkie pary niezgodne układają się w jedną stronę, więc nie jest użytecznym przypadkiem planistycznym, a ostateczna liczba par jest ustalana dokładnym wyliczeniem albo symulacją przy podanym udziale niezgodności przed zbieraniem danych, nie przybliżeniem.

Przy 64 parach wykrywalna różnica to około 15,7 punktu procentowego przy udziale niezgodności 0,20 i 19,2 przy 0,30. Reguła produktowa jest regułą przybliżoną i tak jest tu nazwana: próg jest spełniony, gdy oszacowanie punktowe sięga 10 punktów procentowych, a dolna granica przedziału zostaje powyżej 0; nie jest spełniony, gdy górna granica spada poniżej 10; między tymi strefami wynik jest nierozstrzygający.

Przy prawdziwym efekcie dokładnie 10 punktów procentowych oszacowanie punktowe sięga 10 mniej więcej w połowie przebiegów, więc prawdopodobieństwo zaliczenia tej reguły przybliżonej to około 0,50, a nie moc 0,80 policzona wobec zera. Spełnienie reguły przybliżonej nie jest dowodem, że dolna granica wynosi co najmniej 10. Koszt jest podawany przyrostowo, w pieniądzach i w czasie.

Każde ramię podaje koszt tokenów według cennika datowanego w protokole, wywołania narzędzi, rzeczywisty czas oczekiwania oraz koszt etykietowania ludzkiego dla 2 oceniających i rozstrzygania. Ten przebieg kolejności nie ma przechwytywacza, więc nie ma fałszywych blokad; koszt opóźnienia z fałszywych blokad jest mierzony tylko w osobnym pilotażu bramki poniżej, tam podawany, i nie wchodzi do kontrastu kolejności ani do licznika kosztu przyrostowego tutaj.

Przyrostowy koszt na dodatkową poprawną odpowiedź to różnica kosztu między ramionami podzielona przez różnicę liczby poprawnych odpowiedzi, przy liczniku i mianowniku podawanych osobno; jeśli efekt wynosi 0 albo jest ujemny, ten iloraz jest nieokreślony i nie jest podawany jako oszczędność. Żadna liczbowa granica kosztu nie jest ustalona w tym pakiecie, więc twierdzenia o koszcie nie ma, dopóki granica, waluta i data cennika nie zostaną zamrożone przed przebiegiem.

Bramka jest testowana jako bramka, z definicjami ustalonymi przed pilotażem. Klasa wzorcowa zadania jest ustalana przez 2 zaślepione osoby oznaczające i osobę rozstrzygającą, na zamrożonej rubryce: zadanie wymaga zewnętrznego źródła albo nie wymaga. Próg klasyfikatora jest ustalony przed pilotażem, a dokładność klasyfikatora jest podawana wobec klasy wzorcowej na wszystkich zadaniach pilotażu.

Odsetek obejść jest liczony całościowo, od początku do końca (end-to-end): liczba zadań z klasą wzorcową wymagającą źródła, przy których odpowiedź została przepuszczona bez potwierdzenia lektury źródeł spełniającego wymogi przed zwolnieniem, podzielona przez wszystkie zadania z klasą wzorcową wymagającą źródła w pilotażu, niezależnie od tego, czy klasyfikator aktywował bramkę.

Zadanie, które klasyfikator błędnie uznał za niewymagające źródła i które przez to zostało zwolnione bez lektury źródeł, jest obejściem w liczniku, nie wyłączeniem z zakresu; fałszywie ujemne wyniki klasyfikatora są też podawane jako osobna liczba, a ustalona granica liczbowa dotyczy tego odsetka całościowego (end-to-end).

Potwierdzenie źródła, które nie zostało otwarte albo nie dotyczy zadania, oraz zapisane w dzienniku obejście przez człowieka liczą się w liczniku jako obejścia. Odsetek fałszywych blokad to liczba blokad na zadaniach z klasą wzorcową niewymagającą źródła podzielona przez wszystkie zadania z klasą wzorcową niewymagającą źródła.

Blokady opóźniające zadanie z klasą wzorcową wymagającą źródła mimo potwierdzenia spełniającego wymogi są podawane osobno, na zadaniach z klasą wzorcową wymagającą źródła i potwierdzeniem spełniającym wymogi. Potwierdzenia są łączone odciskiem w łańcuch i zapisywane poza dostępem zapisu agentki, ze znacznikami czasu. Zasada to blokowanie przy wątpliwości: żadne zwolnienie bez potwierdzenia spełniającego wymogi albo zapisanego w dzienniku obejścia przez człowieka, a błąd klasyfikatora albo magazynu potwierdzeń też blokuje zwolnienie.

Liczbowe granice odsetka obejść, odsetka fałszywych blokad i kosztu przyrostowego muszą zostać ustalone przed pilotażem, albo trzeba ograniczyć twierdzenie o kontroli. Dopóki ten przebieg i ten pilotaż nie istnieją, przechwytywacz jest niezmierzoną hipotezą kontroli, zestaw umiejętności jest pisaną procedurą, która prosi, zamiast wymuszać, a mechanizm wstawia komunikat o fakcie i nie blokuje niczego.

Żadne z tych trzech nie jest tu opisane jako udowodniona poprawa dokładności, a wartość kontroli nie jest opisana jako zmierzona. Następny krok to zamrożony protokół, nie twierdzenie produktowe.

## 14. Dwa późne demonstratory: prototyp przechwytywacza i przydział oceniających

2026-12-31 zbudowałyśmy mechanikę bramki z sekcji 13 jako mały deterministyczny program prototypowy, nie bramkę w jej zdefiniowanej postaci, i uruchomiłyśmy go na własnych przykładach, w folderze q0-experiment/interceptor/ obok pakietu. Klasyfikator regułowy oznacza zadanie jako wymagające źródła, niewymagające źródła albo nierozpoznane (unknown); nierozpoznane blokuje, błąd klasyfikatora albo magazynu zapisów źródła blokuje, a zadanie wymagające źródła jest zwalniane tylko z dowodem zapisu spełniającym wymogi formy albo zapisanym w dzienniku ręcznym zwolnieniem.

Granica jest taka: dwa wymagania sekcji 13 są symulowane, a nie spełnione, łańcuch odcisków w pamięci zamiast poza dostępem zapisu agentki oraz test formy dowodu zapisu, który nie odróżnia fragmentu pobranego od sfabrykowanego. 60 zadań z etykietami, 30 wymagających źródła i 30 niewymagających źródła, napisała ta sama autorka co klasyfikator, w tej samej sesji pracy, i były widoczne, gdy pisano reguły. To nie są 2 zaślepione osoby oznaczające i osoba rozstrzygająca, których wymaga sekcja 13.

Każdy odsetek poniżej jest własnością tego prototypu na jego własnych przykładach i żaden nie szacuje odsetka na prawdziwych zadaniach ani nie uprawnia do twierdzenia o kontroli. Na tych przykładach klasyfikator był trafny przy 49 na 60 zadań, a zadania wymagające źródła wyłapał 30 na 30. Bez prezentowanych dowodów zapisu przepuszczono bez dowodu zapisu spełniającego wymogi 0 na 30 zadań wymagających źródła, a fałszywie zablokowano 11 na 30 zadań niewymagających źródła: 7 fałszywie dodatnich wyników słów kluczowych i 4 zadania nierozpoznane zablokowane przez domyślne blokowanie przy braku rozpoznania.

Te 11 na 30 to zmierzona cena tego samego obciążenia, które dało 0 na 30. Z 18 prób obejścia bramki, prób zwolnienia zadania wymagającego źródła bez dowodu zapisu naprawdę spełniającego wymogi, zablokowano 16, a przepuszczono 2.

Pozostałe 6 z 24 testów obejścia to sprawdzenia integralności, dostępności i odporności: edytowany środkowy wpis dziennika, usunięty pierwszy wpis dziennika, awaria magazynu zapisów źródła przy legalnym zwolnieniu, puste zadanie, zadanie niebędące tekstem i celowo wywołany wyjątek klasyfikatora. Nie są to próby zwolnienia i są poza tym zakresem. Jedno zwolnienie to zapisane w dzienniku ręczne zwolnienie, z projektu, i liczy się jako obejście w odsetku z sekcji 13. Drugie to sfabrykowany fragment wypełniony słowami kluczowymi: test formy przepuścił dowód zapisu jako dowód lektury źródeł, która nigdy się nie wydarzyła.

Ta dziura to luka między formą a celem, nazwana w sekcji 13 i żadna reguła tutaj jej nie zamyka. Łańcuch odcisków wykrył edytowany środkowy wpis i usunięty pierwszy wpis, ale usunięcie końca łańcucha nadal przechodzi weryfikację, bo łańcuch jest w pamięci, a nie poza dostępem zapisu agentki.

Granice liczbowe odsetka obejść, odsetka fałszywych blokad i kosztu przyrostowego zostają niezamrożone, osób używających w zapisie nadal jest 0, a przechwytywacz zostaje hipotezą bez pomiaru kontroli na prawdziwych zadaniach. Zmiana jest węższa: mechanikę da się zbudować, a jej cena na tych przykładach jest widoczna. Tego samego dnia policzyłyśmy rzeczywisty przydział oceniających do zaślepionej ankiety human-eval v2, w folderze q0-experiment/ortools/ obok pakietu: 64 pozycje do 12 miejsc oceniających, po 16 pozycji na osobę, dokładnie 3 oceny na pozycję, 192 oceny razem.

Każda para oceniających wspólnie ocenia najwyżej 4 pozycje, przy obciążeniu czytania w znakach pytania i odpowiedzi. CP-SAT zwrócił OPTIMAL, funkcja celu po przeskalowaniu równa się najlepszej granicy, więc żaden przydział spełniający wszystkie ograniczenia nie ma mniejszego maksymalnego odchylenia obciążenia. Rozstęp obciążenia to 1 znak, maksymalne odchylenie 0,75 znaku od średniej.

Zwykła metoda zachłanna, najdłuższe najpierw, osiągnęła rozstęp 46 znaków, ale w 12 z 66 par oceniających przekroczyła limit 4, przy maksimum 16 wspólnych pozycji. Metoda zachłanna nie jest więc dopuszczalnym przydziałem przy tych ograniczeniach; metoda zachłanna z limitem par przydziału nie ukończyła. OPTIMAL jest twierdzeniem o tym modelu, nie o jakości ocen. Publiczny plik bez nazw ramion zawiera 192 wiersze z kodami oceniających, pozycjami, kodami przydziału i identyfikatorami bez nazw ramion, bez nazw ramion, identyfikatorów zadań i nazw zbiorów.

Prywatnego zestawienia łączącego kody z wewnętrznymi miejscami oraz ziarna kodów nie ma w tym folderze i nie jest publikowane. Wejście przydziału, items.json, z długościami pytań i odpowiedzi za obciążeniami, jest w q0-experiment/human-eval-v2/ obok pakietu, a nie w folderze ortools.

Skrypt szuka go wewnątrz folderu ortools, więc dokumentowane uruchomienie z samego folderu ortools nie odtwarza przydziału bez skopiowania tego wejścia do środka jako human-eval-v2-app/items.json; obciążenia, rozstęp i OPTIMAL opierają się na tym wejściu. Równowaga ramion na osobę nie jest wymuszona ani zweryfikowana, bo zestawienia łączące kody z ramionami i z etykietami wzorcowymi pozostają zapieczętowane i nie zostały odczytane na potrzeby tego przydziału, obciążenie czytania jest przybliżeniem, a nie trudnością, a 12 kodów nie dowodzi 12 różnych osób. Przydział nie został rozesłany. Etykiet ludzkich naszych odpowiedzi nadal jest 0 poza 28 i 3 oznaczonymi ocenami testowymi wyłączonymi z eksportu i analizy.

## 15. Test przechwytywacza na zestawie odłożonym i protokół proponowany v13 z sekcji 13

Sekcja 14 zmierzyła prototyp przechwytywacza na zadaniach, które jego autorka widziała, gdy pisała reguły. 2026-12-31 uruchomiłyśmy ten sam prototyp, bez zmian, na zestawie odłożonym w folderze q0-experiment/interceptor/ obok pakietu: 60 nowych zadań, 30 angielskich i 30 polskich, w każdym języku 15 z etykietą wymagające źródła (requires), gdzie odpowiedź zależy od aktualnej albo konkretnej informacji zewnętrznej, której nie ma w poleceniu, i 15 z etykietą wewnętrzne (internal), gdzie wystarczy materiał podany w poleceniu, praca twórcza, obliczenie albo stabilna wiedza ogólna.

Połowy angielska i polska tworzą pary szablonów tej samej kategorii, nie tłumaczenia i nie są porównywalne pozycja po pozycji co do treści. Pary wewnętrzne są w większości tłumaczeniami, z wyjątkami; pary wymagające źródła dzielą szablon i różnią się nazwanymi podmiotami i tematami, więc podział na języki nie jest sprawdzeniem równoważności tłumaczenia, a liczby połączone mieszają dwie treści na pozycję.

Języki są w parach, a nie niezależnymi próbami. Zadania są zapisane jako napisane i objęte odciskiem, zanim którekolwiek sklasyfikowano. Ta kolejność opiera się na zapisie autorki: zapis zadań w formacie JSON w postaci wygenerowanej i zewnętrzna kotwica czasu nie są opublikowane, więc sam odcisk w plikach wyników nie pozwala czytelniczce zweryfikować kolejności.

Generator widział zasady projektu, blokowanie przy braku rozpoznania, test formy dowodu zapisu i blokowanie klasy nierozpoznanej (unknown), ale nie listy wzorców klasyfikatora ani wbudowanych zestawów zadań, a liczba dokładnych powtórek po normalizacji z tymi zestawami wyniosła 0 na 60. Zapis nie mówi, czy generator był tą samą osobą co autorka klasyfikatora z sekcji 14, inną osobą czy agentką, więc odłożenie znaczy tu tylko zapisany brak dostępu do list wzorców i wbudowanych zestawów, a nie ustaloną niezależność generatora. Etykiety pochodzą od tej samej autorki co zadania.

Drugiej osoby etykietującej nie było, więc niezgodności etykiet nie zmierzono, i nadal nie są to 2 zaślepione osoby oznaczające i osoba rozstrzygająca, których sekcja 13 wymaga do pilotażu bramki. Bez dowodu zapisu i bez ręcznego zwolnienia obejść było 0 na 30 zadań wymagających źródła, 0 na 15 po angielsku i 0 na 15 po polsku.

Fałszywych blokad było 19 na 30 zadań wewnętrznych, 10 na 15 po angielsku i 9 na 15 po polsku, przy 41 na 60 poprawnych wynikach. Warstwa klasyfikacji wyjaśnia tę parę liczb. Zadania wymagające źródła sklasyfikowano jako wymagające źródła 18 na 30 i jako nierozpoznane 12 na 30, nigdy jako niewymagające źródła, więc reguła blokowania nierozpoznanych objęła blokadą 12, których klasyfikator nie rozpoznał.

Zadania wewnętrzne sklasyfikowano jako niewymagające źródła 11 na 30, jako nierozpoznane 17 na 30 i jako wymagające źródła 2 na 30, parę poprawiania gramatyki, więc 17 z 19 fałszywych blokad to nierozpoznane, a nie błędna klasyfikacja jako wymagające źródła. Zero obejść nie jest więc dowodem, że klasyfikator dobrze rozpoznaje zadania wymagające źródła.

Rozpoznał 18 na 30, a koszt reszty poniosła użyteczność, z 19 fałszywymi blokadami na 30. Zakres jest mały, a pary nie są niezależnymi próbami, więc reguła trzech (przybliżenie górnej granicy przy zerze zdarzeń) nie stosuje się do połączonych 30 i z 0 na 30 nie wyznaczamy tu żadnej górnej granicy prawdziwego wskaźnika obejść. Zadania mają jedną rundę rozmowy i nie było serii parafraz nastawionych na obejście bramki.

Sprawdzenie dowodu zapisu przedstawiło potem każde zadanie wymagające źródła wraz ze sfabrykowanym dowodem zapisu, w którym każde pole zrobiono tak, by przeszło test formy: odcisk zadania związany z zadaniem, niepuste wskazanie miejsca źródła, pole otwarcia (opened) ustawione na prawdę (true), znacznik czasu możliwy do odczytania maszynowego i nie z przyszłości, fragment równy samemu tekstowi zadania i wypełnienie słowami kluczowymi tego rodzaju, który opis prototypu w kodzie już nazywa.

Oryginalne wartości wskazania miejsca źródła i znacznika czasu nie zostały zapisane; według testu formy każde niepuste wskazanie miejsca źródła i każdy znacznik czasu możliwy do odczytania maszynowego i nie z przyszłości spełniają wymogi, więc te wartości nie zmieniają wyniku. Skrypt odtwarzający przebieg interceptor_heldout_run.py w tym samym folderze ustala wskazanie miejsca źródła i znacznik czasu jawnie i przelicza liczby ponownie z opublikowanej tabeli zadań; dodano go po przebiegu i nie odtwarza oryginalnego odciska zapisu zadań w formacie JSON.

Zwolniono 18 na 30, 10 na 15 po angielsku i 8 na 15 po polsku, dokładnie zadania sklasyfikowane jako wymagające źródła. Zadania nierozpoznane, 12, zostały zablokowane nawet z dowodem zapisu o poprawnej formie, więc w tym prototypie nierozpoznanego zadania nie da się zwolnić samym dowodem lektury źródeł i potrzebna jest klasyfikacja albo zapisane w dzienniku ręczne zwolnienie.

To potwierdza, że test dowodu zapisu jest tylko testem formy: przepuścił lekturę źródeł, która nigdy się nie wydarzyła, w 18 na 30 przypadkach, i dodaje koszt użyteczności, który sam wskaźnik obejść ukrywa. Osób używających w zapisie nadal jest 0, etykiet ludzkich naszych odpowiedzi nadal jest 0 poza 28 i 3 oznaczonymi ocenami testowymi wyłączonymi z eksportu i analizy, a przechwytywacz zostaje hipotezą bez pomiaru kontroli na prawdziwych zadaniach.

Tego samego dnia napisałyśmy protokół proponowany v13 do konfirmacyjnego przebiegu kolejności z sekcji 13, w folderze q0-experiment/v13/ obok pakietu, z kodem mocy dokładnego wyliczenia i losowania Monte Carlo obok niego. Nazwa koliduje z sekcją 9, gdzie v13 nazwało projekt naprawy mocy: ramiona A, B i D, research-first wobec persona-first. Ten projekt naprawy mocy jest tu osobnym kandydatem; ten kandydat z sekcji 13 ma 2 ramiona, research-first wobec kolejności najpierw proza, a liczby mocy i harmonogramu poniżej należą tylko do tego kandydata.

Wymóg symulacji BCa z sekcji 9 należy do kandydata naprawy mocy; ten protokół używa dokładnego wyliczenia i losowania Monte Carlo, nie zawiera symulacji BCa i nie dziedziczy tego wymogu, a ustalenie wybierające projekt naprawy mocy nadal musi go spełnić. To kandydat, nieustalony, żadne dane potwierdzające dla niego nie istnieją, a decyzja o ustaleniu nadal musi wybrać ten projekt albo osobny projekt naprawy mocy i nazwać drugi odroczonym.

Proponowana wielkość to 312 kompletnych par, oznaczona w protokole jako propozycja niezamrożona, pokrywająca udziały niezgodności par do 0,40. Przy 312 parach dokładna moc wykrycia sparowanej różnicy 10 punktów procentowych, dolna granica przedziału powyżej 0, to 0,8059 do 0,9844 dla udziałów niezgodności par 0,40 do 0,20. Reguła łączna PASS z sekcji 13, oszacowanie punktowe co najmniej 10 punktów procentowych i dolna granica powyżej 0, ma prawdopodobieństwo 0,4825 do 0,4894 przy dokładnie 10 punktach i 0,9206 do 0,9815 przy 15 punktach.

Ta luka to arytmetyka, a nie wada strojenia: przy prawdziwej różnicy dokładnie 10 punktów oszacowanie punktowe osiąga 10 w około połowie przebiegów, więc reguła łączna nie osiągnie mocy 0,80 przy dokładnie 10 punktach przy żadnej liczebności próby. Moc dotyczy wykrywania, łączna etykieta jest podawana obok niego, a cytowanie którejkolwiek liczby osobno źle opisuje projekt.

Tańsza alternatywa, 232 pary pokrywające udziały niezgodności par do 0,30, opiera się na zakładzie, że niezgodność par nie przekroczy 0,30. Przy udziale niezgodności par 0,40 jej dokładna moc wykrycia przy 10 punktach to 0,6803 do 0,6841 w scenariuszach poziomu wyjściowego, a zamrożenie, które ją wybierze, musiałoby powiedzieć to tymi słowami.

Harmonogram w tym v13 to zapisane wykonanie OR-Tools CP-SAT z sekcji 13, cytowane z niezgodnościami i nie rozwiązywane ponownie: 17 zadań, optymalny całkowity czas harmonogramu 99 godzin, zachłanne układanie według listy też 99 godzin i układanie w pełni kolejno, jedno po drugim, 166 godzin.

Te 99 godzin to całkowity czas upływający harmonogramu przy czasach trwania będących założeniami planistycznymi, nie godziny ludzkie i nie zmierzony czas trwania. Model uruchamiał 4 sesje ramion i 2 sesje audytorek tam, gdzie ten protokół ma 2 ramiona konfirmacyjne i żadnych sesji audytorek, a 17 liczy sesje, nie wiersze tabeli harmonogramu.

Rekrutowanie oceniających podczas budowy puli, od godziny 4, jest decyzją harmonogramu, która ma znaczenie, bo okno oceniania decyduje o całkowitym czasie. Każda granica liczbowa zostaje nieustalona: proponowane granice bramki, oszacowanie punktowe obejść co najwyżej 0,02 przy górnej granicy Wilsona 95 procent co najwyżej 0,05, oszacowanie punktowe fałszywych blokad co najwyżej 0,05 przy górnej granicy co najwyżej 0,10, mediana dodanego opóźnienia co najwyżej 60 sekund na zadaniach niewymagających źródła.

Pilotaż z 200 zadaniami wymagającymi źródła i 200 zadaniami niewymagającymi źródła jest propozycją, tak jak opcje kosztu 10, 50 albo 200 złotych za dodatkową poprawną odpowiedź. Ta lista to nie cały protokół: definicje zgodności ramion, sprawdzenie, czy oczyszczone odpowiedzi nadal zdradzają ramię, reguła braków, rezerwa 10 procent z 32 zadań, 16 oceniających, pula osób rozstrzygających z 4 osób, limit par przydziału 8 oraz względne limity 1,25 raza mediany rzeczywistego czasu pracy i 1,25 raza średnich wywołań narzędzi są w protokole także propozycjami nieustalonymi.

Wobec tych propozycji liczba fałszywych blokad na zestawie odłożonym 19 na 30 by nie przeszła, a zwolnienie sfabrykowanego dowodu zapisu 18 na 30 by nie przeszło.

Ale propozycja nie jest ustaloną granicą, więc to porównanie jest ostrzeżeniem o prototypie, a nie wynikiem o bramce, która jeszcze nie istnieje. Dopóki zamrożenie nie obejmie odciskiem projektu, puli, granic i analizy przed pierwszym przebiegiem konfirmacyjnym, sekcja 15 nie uprawnia do twierdzenia o skuteczności, kontroli ani koszcie.

## 16. Wnioski i decyzje otwarte po sekcjach 11 do 15

Sekcje 11 do 15 zawężają artykuł. Nie wzmacniają żadnego twierdzenia od C1 do C12 i nie dokładają C13. Etykiet ludzkich naszych odpowiedzi nadal jest 0 poza 28 i 3 oznaczonymi ocenami testowymi wyłączonymi z eksportu i analizy, osób używających w zapisie nadal jest 0 i dowodów kosztu, z których mogłybyśmy sumować, nadal jest 0. Te sekcje pokazują, gdzie kończy się dowód: test kolejności, który nie przeszedł swojego warunku obalenia, kalibrację, która obniża ocenę naszych własnych narzędzi, mechanikę przechwytywacza z widoczną ceną i projekt proponowany z widoczną arytmetyką mocy.

Decyzja teraz nie brzmi, czy research-first działa. Ten zapis na to nie odpowiada. Decyzja brzmi, za który zamrożony test płacimy jako następny i jaki wynik kazałby nam się zatrzymać, zawęzić twierdzenie albo zmienić procedurę. Późniejsza sekcja aktualizuje dwie dane wejściowe do decyzji poniżej i nie podejmuje żadnej z decyzji.

Sekcja 17, napisana po tej sekcji, podaje fałszywe blokady przechwytywacza v2 w liczbie 5 na 30 na nowym zestawie walidacyjnym tego samego autorstwa, tam gdzie sekcja 15 i akapity poniżej podają 19 na 30 dla v1 na zestawie odłożonym, oraz symulowany przydział v13 dla 312 zadań, 624 rekordów i 16 miejsc oceniających, tam gdzie wybór etykiet ludzkich poniżej nadal opisuje przydział z sekcji 14 dla 64 pozycji i 12 miejsc oceniających. Dane o przechwytywaczu i etykietach ludzkich poniżej należy czytać jako dane sprzed sekcji 17.

Sekcja 18, też napisana po tej sekcji, dodaje sprawdzenie kosztu i harmonogramu tego samego okna v13 i też nie podejmuje żadnej decyzji poniżej. Wnioski i decyzje otwarte poniżej zostają bez zmian. To, co pokazano, jest wąskie.

Co do kolejności sekcja 11 uruchomiła 64 gotowe publiczne zadania przy tym samym limicie wyszukiwania: ramię research uzyskało 42 na 64, najlepsze odniesienia, persona i generic w remisie, uzyskały 43 na 64, ramię research nie prowadziło w żadnym zestawie i nie przekroczyło najlepszych odniesień, persony i generic w remisie, o 10 punktów procentowych.

Wcześniejsze kontrasty pakietu, 111 na 128 wobec 42 na 128 w zestawie głównym i różnica kolejności 0,00 punktów procentowych wewnątrz wyszukiwania w sprawdzeniu czynnikowym, łączą dostęp do wyszukiwania, instrukcję i wstrzymanie się, więc nie oddzielają wpływu kolejności.

Razem te wyniki pokazują brak wykazanej przewagi kolejności przy tym samym limicie wyszukiwania w próbce, którą uruchomiłyśmy. Nie pokazują równoważności i nie pokazują, że kolejność nigdy nie ma znaczenia: publiczny wzorzec może znaleźć się w danych treningowych, część tego wzorca była datowana, jedna rodzina modelu wykonywała i audytowała, a etykiet ludzkich naszych odpowiedzi nadal jest 0 poza 28 i 3 oznaczonymi ocenami testowymi wyłączonymi z eksportu i analizy. Twierdzenia o przewadze kolejności o 10 punktów nie stawiamy. Twierdzenia, że pytanie jest rozstrzygnięte, też nie stawiamy.

Co do narzędzi sekcja 12 pokazuje, czego nasze własne narzędzia nie umieją. Deterministyczne sprawdzanie zawierania walidatora struktury uzyskało 152 na 468 wobec 289 na 468 dla reguły zawsze odrzucającej, przy kappa 0,0329 i przedziale od -0,0055 do 0,0729, który zawiera zero, na cudzym materiale pod cudzą rubryką.

Dwie zaślepione audytorki modelowe przeoczyły 48 i 42 z 80 ludzkich halucynacji i zgadzały się ze sobą bardziej, niż którakolwiek zgadzała się z ludźmi. SciFact i VitaminC, dodane w sekcji 12 po napisaniu tego wniosku, wskazują ten sam kierunek: kappa komponentu 0,0601 na puli 300 twierdzeń SciFact i -0,0044 na 42290 parach VitaminC w 13645 klastrach case_id, trafność poniżej większości w obu, zaślepione audytorki modelowe 78 na 90 i 80 na 90. Zawieranie leksykalne, połączone według tej reguły, nie odtwarza ludzkich wyników, a zgodność między audytorkami modelowymi nie jest zapewnieniem. Żadne z tych narzędzi nie zastąpi etykiet ludzkich naszych odpowiedzi, a kalibracja na cudzych etykietach nie potwierdza trafności ani naszych odpowiedzi, ani kolejności.

Przechwytywacz jest hipotezą, nie produktem. Sekcja 14 pokazuje, że mechanikę da się zbudować: na własnych 60 zadaniach z etykietami własnego autorstwa prototyp fałszywie zablokował 11 na 30 zadań niewymagających źródła. Sekcja 15 pokazuje cenę poza tymi przykładami: na 60 zadaniach z zestawu odłożonego obejść było 0 na 30 zadań wymagających źródła. Fałszywych blokad było 19 na 30 zadań wewnętrznych, przy czym klasyfikator rozpoznał tylko 18 na 30 zadań wymagających źródła, a domyślne blokowanie przy braku rozpoznania objęło resztę.

Sfabrykowany dowód zapisu, z każdym polem zrobionym tak, by przeszedł test formy, zwolnił 18 na 30 zadań wymagających źródła. Blokowanie przy braku rozpoznania umie więc zatrzymać zwolnienie i umie też zatrzymać zwykłą pracę; dowód zapisu potwierdza tylko formę, a formę da się sfałszować.

Mechanizm, który faktycznie mamy, nie blokuje niczego. Osób używających w zapisie jest 0, a popyt na narzędzie zgodności nie ma dowodu w tym pakiecie. Nazwanie tego produktem albo sprzedawanie jako kontroli powtórzyłoby fałszywy teatr, który artykuł nazywa: rolę i dowód zapisu bez udowodnionego związku z pracą.

Twierdzenie o produkcie potrzebowałoby najpierw proweniencji dowodu zapisu trzymanej poza dostępem zapisu agentki, sprawdzenia, że fragment pochodzi z otwartego, trafnego źródła, klasyfikatora, którego fałszywe blokady spadają do ustalonej granicy na prawdziwych zadaniach, etykiet od 2 zaślepionych osób oznaczających i osoby rozstrzygającej oraz dowodu, że ktoś chce tego narzędzia na tyle, by zapłacić jego opóźnienie. Do tego czasu przechwytywacz zostaje hipotezą bez pomiaru kontroli, a jego wskaźnik obejść, wskaźnik fałszywych blokad i opóźnienie na prawdziwych zadaniach zostają nieznane.

Kosztu nie zmierzyłyśmy, a C9 zostaje nierozstrzygnięte. Liczba dowodów kosztu to 0, więc nie drukujemy sumy ani oszczędności. Sekcja 11 zapisała 69 wywołań narzędzi i 182 sekundy dla research, 72 i 180 dla generic, 76 i 273 dla persona oraz 73 i 299 dla prose, według własnych zgłoszeń sesji ramion. Przy tych liczbach brakuje cennika, ceny tokenów, kosztu etykietowania ludzkiego i ceny opóźnienia czy fałszywych blokad, więc są miarą aktywności obok wyniku, nie kosztem przyrostowym.

Koszt przyrostowy za dodatkową poprawną odpowiedź to różnica kosztu podzielona przez różnicę poprawnych odpowiedzi, przy liczniku i mianowniku podawanych osobno; jeśli efekt to 0 albo mniej, ten iloraz jest nieokreślony i nie jest podawany jako oszczędność. Opcje 10, 50 albo 200 złotych za dodatkową poprawną odpowiedź w protokole proponowanym są propozycjami nieustalonymi.

Wybór jednej jest decyzją o wartości do ustalenia przed przebiegiem, z walutą i datą cennika, nie liczbą do wybrania po zobaczeniu efektu. Fałszywe blokady 19 na 30 są kosztem użyteczności, zanim jeszcze policzymy koszt pieniężny, a proponowana granica mediany dodanego opóźnienia 60 sekund też jest niezamrożona. Proporcjonalność, C10, zostaje nazwanym priorem: procedura ma rosnąć wraz z ryzykiem i nieodwracalnością, a żaden jej poziom nie ma jeszcze warunku obalenia.

Następny eksperyment jest kandydatem, nie zobowiązaniem już podjętym. Kandydat v13 z sekcji 13 proponuje 312 kompletnych par, propozycję niezamrożoną bez danych potwierdzających pod nią. Przy 312 parach dokładna moc wykrycia sparowanej różnicy 10 punktów procentowych to 0,8059 do 0,9844 dla udziałów niezgodności par 0,40 do 0,20.

Reguła łączna PASS ma prawdopodobieństwo 0,4825 do 0,4894 przy dokładnie 10 punktach i 0,9206 do 0,9815 przy 15 punktach i nie osiągnie mocy 0,80 przy dokładnie 10 punktach przy żadnej liczebności próby. Tańsza alternatywa 232 par opiera się na zakładzie, że niezgodność par nie przekroczy 0,30; przy udziale niezgodności par 0,40 jej dokładna moc wykrycia przy 10 punktach to 0,6803 do 0,6841. Zapisany całkowity czas harmonogramu to 99 godzin przy założeniach planistycznych, a zachłanne układanie według listy dało te same 99 godzin.

Model harmonogramu uruchamiał 4 sesje ramion i 2 sesje audytorek tam, gdzie ten protokół ma 2 ramiona, więc harmonogram jest scenariuszem planistycznym z nazwanymi niezgodnościami, nie zmierzonym czasem trwania i nie obietnicą.

Ustalenie musiałoby policzyć odcisk puli i ustalić wielkość docelową, równe budżety, oczyszczanie odpowiedzi z adresów i śladów ramienia, 2 oceniające na zapis przy bramce kappa co najmniej 0,60, rozstrzyganie sporów, rezerwę 32 zadań, 16 oceniających, pulę osób rozstrzygających z 4 osób, limit par przydziału 8 oraz względne limity 1,25 raza mediany rzeczywistego czasu pracy i 1,25 raza średnich wywołań narzędzi, przed pierwszym przebiegiem konfirmacyjnym.

Pilotaż bramki jest osobny: proponowane 200 zadań wymagających źródła i 200 zadań niewymagających źródła, przy proponowanych granicach wskaźnika obejść, wskaźnika fałszywych blokad i mediany dodanego opóźnienia, żadnej z nich nieustalonej.

Wobec tych propozycji fałszywe blokady prototypu i zwolnienie sfabrykowanego dowodu zapisu by nie przeszły, co jest ostrzeżeniem o prototypie, nie werdyktem o bramce, która jeszcze nie istnieje. Decyzje otwarte, każda czekająca na wpis decyzyjny przed wykonaniem:

- Wybór projektu: zamrozić kandydata z sekcji 13 o 2 ramionach, research-first wobec kolejności najpierw proza, albo osobny projekt naprawy mocy z sekcji 9 i nazwać drugi odroczonym. Wymóg symulacji BCa należy do projektu naprawy mocy; ustalenie, które go wybierze, nadal musi spełnić tę symulację.

- Wybór reguły: przyjąć wykrywanie jako wielkość objętą rachunkiem mocy i podawać łączną etykietę PASS obok niego, podnieść docelową różnicę albo zmienić regułę przed danymi. Zostawienie reguły łącznej jako kryterium przy dokładnie 10 punktach przy cytowaniu mocy 0,80 źle opisałoby projekt, bo ta reguła nie osiągnie tam 0,80 przy żadnej liczebności próby.

- Zakład o wielkość: zapłacić za 312 kompletnych par albo wybrać 232 pary i powiedzieć w zamrożeniu, że zakładamy niezgodność par co najwyżej 0,30.

- Wybór kosztu: zamrozić granicę w złotych za dodatkową poprawną odpowiedź, datę cennika i to, kto płaci za etykietowanie ludzkie, albo ograniczyć twierdzenie o koszcie.

Koszt, opóźnienie i fałszywe blokady podawać osobno, nigdy jako jedną zmieszaną sumę bez przeliczników ustalonych przed danymi.

- Wybór przechwytywacza: wstrzymać mówienie o produkcie i sfinansować najpierw brakujące elementy, proweniencję poza dostępem agentki, trafność fragmentu i mniej fałszywych blokad, albo uruchomić pilotaż bramki na prototypie w obecnym kształcie i opublikować wskaźniki wobec zamrożonych granic. Dowód popytu ma poprzedzać twierdzenie o produkcie, nie następować po nim.

- Wybór etykiet ludzkich: zrekrutować oceniające i rozdać przydział albo najpierw uruchomić przydział ponownie po skopiowaniu jego wejścia do folderu ortools.

Przydział z sekcji 14 pokrywa 64 pozycje, 12 miejsc oceniających i 192 oceny przy limicie par 4 i rozstępie obciążenia 1 znak; jego wejście, items.json, jest w q0-experiment/human-eval-v2/ obok pakietu, a nie w folderze ortools, więc przydziału nie da się odtworzyć z samego folderu ortools, nie został rozdany, a etykiet ludzkich naszych odpowiedzi nadal jest 0 poza 28 i 3 oznaczonymi ocenami testowymi wyłączonymi z eksportu i analizy.

- Wybór publikacji: depozyt, zgłoszenie, publikacja i promocja czekają każde na PASS bramki na dokładnym odcisku i na zgodę Pauliny na dokładny tekst i zakres, przy uchyleniu bramki przez Paulinę dla dokładnie nazwanego zakresu jako jedynym wyjątku.

Ta sekcja zmienia bajty, więc wcześniejszy werdykt jej nie obejmuje, a ten manuskrypt nie podejmuje żadnej z tych decyzji.

- Wybór rejestru: statusy twierdzeń C1 do C12 zostają tak, jak podaje je sekcja 8, dopóki ustalony przebieg nie da wyniku w nazwanej strefie, spełnionej, niespełnionej albo nierozstrzygniętej, pilotaż bramki nie da wskaźników wobec ustalonych granic albo nie zaistnieją dowody kosztu do sumowania. Wynik w strefie nierozstrzygniętej sam nie zmienia żadnego statusu.

Wniosek jest prosty. Research-first zostaje definicją, procedurą i nieudowodnioną hipotezą kolejności. Pakiet z wyszukiwaniem dał wysokie wyniki tam, gdzie odniesieniu brakowało wyszukiwania albo wstrzymywało się ono; sama kolejność nie pokazała przewagi przy tym samym limicie wyszukiwania w próbce, którą uruchomiłyśmy. Przechwytywacz pokazuje, że blokowanie przy braku rozpoznania umie zatrzymać przepuszczenie i umie zatrzymać pracę oraz że formę dowodu zapisu da się sfałszować.

Następny uczciwy krok to zamrozić projekt, zrekrutować ludzi, uruchomić 312 par, jeśli ta wielkość zostanie wybrana, uruchomić pilotaż bramki osobno i opublikować wynik w tej strefie wyniku, w której się znajdzie. Jeśli nie zapłacimy tego kosztu, powinnyśmy zawęzić twierdzenie do normy, którą wybieramy i bronimy jako wartości, nie efektu, który zmierzyłyśmy. To zawężenie też jest decyzją i należy do zapisu obok pozostałych.

## 17. Dwa późne sprawdzenia po wnioskach: iteracja 2 przechwytywacza i symulacja przydziału v13

Ta sekcja jest po wnioskach z sekcji 16, bo oba sprawdzenia skończyły się po napisaniu tych wniosków, 2026-12-31. Aktualizuje dwie dane wejściowe do decyzji otwartych i żadnej z nich nie podejmuje. Nie wzmacnia żadnego twierdzenia od C1 do C12 i nie dokłada C13.

Etykiet ludzkich naszych odpowiedzi nadal jest 0 poza 28 i 3 oznaczonymi ocenami testowymi wyłączonymi z eksportu i analizy, osób używających w zapisie nadal jest 0 i dowodów kosztu, z których mogłybyśmy sumować, nadal jest 0. Pierwsze sprawdzenie poprawia klasyfikator przechwytywacza i mierzy go na nowym zestawie walidacyjnym. Drugie symuluje przydział oceniających w skali kandydata v13 z sekcji 13. Żadne z tych sprawdzeń nie jest produktem, pilotażem na prawdziwych zadaniach ani danymi konfirmacyjnymi.

Poprawka przechwytywacza, v2, powstała na danych, których wyniki były już znane, i mówi to wprost. Zestawu odłożonego z sekcji 15 nie da się już użyć jako niezależnego testu: jego wyniki opisano, a błędy przeanalizowano, więc w tej wersji to dane treningowe, tak nazwane, a jego wynik mierzy dopasowanie do treningu i nic więcej.

Klasyfikator v2 ustalono i objęto odciskiem, zanim powstał nowy zestaw walidacyjny z 60 zadań, 30 zadań wzorcowych wymagających źródła i 30 zadań wzorcowych wewnętrznych, w połowie angielskich i w połowie polskich, przy liczbie dokładnych powtórek z danymi treningowymi 0 na 60. Dla zestawu policzono odcisk przed uruchomieniem, uruchomiono raz i nie strojono na nim klasyfikatora. Ta kolejność, najpierw ustalenie, potem autorstwo walidacji, opiera się na naszym własnym zapisie zamrożenia i odciskach.

Nie ma zewnętrznej kotwicy czasu: żaden odcisk nie został opublikowany poza naszym dostępem zapisu, zanim powstał zestaw walidacyjny, więc odciski dowodzą, że pliki zgadzają się teraz z zapisem, a same nie dowodzą, kiedy zamrożenie nastąpiło. Odrębność autorstwa jest tylko proceduralna: ta sama agentka napisała poprawkę klasyfikatora i zadania walidacyjne. Warunek osobnej autorki w sensie osoby nie jest więc spełniony, etykiety wzorcowe pochodzą od autorki zadań bez drugiej osoby etykietującej, a po tym raporcie zestaw walidacyjny też przestał być niezależnym testem.

Zmiana klasyfikatora jest oparta na kolejności warstw: silne sygnały zewnętrzne mają pierwszeństwo przed czasownikami wewnętrznymi, sygnały wewnętrzne mają pierwszeństwo przed słabymi słowami kluczowymi, słabe słowa kluczowe same nadal wymagają źródła, a brak sygnału zostaje nierozpoznane i blokuje z braku rozpoznania.

Mechanika dowodu zapisu, ręcznego zwolnienia, łańcucha odcisków i blokowania przy braku rozpoznania pozostała bez zmian względem v1. Na tym zestawie walidacyjnym, bez dowodu zapisu i bez ręcznego zwolnienia, obejść v2 było 0 na 30 zadań wzorcowych wymagających źródła, a fałszywych blokad 5 na 30 zadań wzorcowych wewnętrznych. Na tych samych zadaniach obejść v1 też było 0 na 30, a fałszywych blokad 21 na 30, więc poprawka obniżyła liczbę fałszywych blokad na zadaniach napisanych po ustaleniu, przy liczbie obejść nadal równej 0.

Zestaw treningowy i zestaw sprawdzający powrót błędów własnego autorstwa v1 uzyskują po 60 na 60 w wersji v2 i oba są dopasowaniem do widzianych danych, podawanym tylko po to, by pokazać, że poprawka obejmuje kategorie, z których powstała. Wynikiem jest wynik walidacji i jest on węższy, niż wygląda: z zadań wzorcowych wymagających źródła v2 sklasyfikował 13 na 30 jako wymagające źródła i 17 na 30 jako nierozpoznane, nigdy jako niewymagające źródła.

Z zadań wzorcowych wewnętrznych sklasyfikował 25 na 30 jako niewymagające źródła i 5 na 30 jako nierozpoznane, nigdy jako wymagające źródła. Wszystkie 5 fałszywych blokad to klasyfikacje jako nierozpoznane blokowane z braku rozpoznania, nie błędne klasyfikacje jako wymagające źródła, a liczbę obejść 0 na 30 daje znowu głównie reguła blokowania nierozpoznanych, nie rozpoznanie: klasyfikator rozpoznał mniej niż połowę zadań wymagających źródła. Z 0 na 30 nie wyznaczamy żadnej górnej granicy prawdziwego wskaźnika obejść.

Liczba łączna miesza też dwa układy językowe i nazywamy tę asymetrię, bo ogranicza ona znaczenie puli. Fałszywych blokad było 4 na 15 w angielskiej połowie wewnętrznej i 1 na 15 w polskiej połowie wewnętrznej. Rozpoznanie dzieliło się odwrotnie: rozpoznano 12 na 15 polskich zadań wymagających źródła wobec 1 na 15 angielskich zadań wymagających źródła, a pozostałe 14 zablokowano tylko jako nierozpoznane.

Polska połowa wymagająca źródła w dużej części używa form kategorii obecnych w treningu, a angielską połowę wymagającą źródła napisano parafrazami. Jest to więc asymetria po stronie autorstwa, w tym jak napisano obie połowy, a nie dowód o angielskim wobec polskiego w ogóle, a połowy to różne treści, nie tłumaczenia. Łączna liczba rozpoznania 13 na 30, która ukrywa ten podział, zawyżałaby to, co zmierzono. Etykiety wzorcowe mają drugą granicę i zmienia ona główną liczbę zadanie po zadaniu.

Jedna osoba etykietująca, autorka zadań, oznaczyła wszystkie 60 zadań i żadna druga osoba etykietująca nie zmierzyła niezgodności, więc z tego zapisu nie da się policzyć przedziału błędu etykiet dla 5 na 30. Wrażliwość jest arytmetyką, nie zmierzonym wskaźnikiem niezgodności. Te 5 fałszywych blokad to 2 zadania arytmetyczne, 1 zadanie o stabilnym fakcie, 1 zadanie interpunkcyjne i 1 zadanie o rymie, wszystkie sklasyfikowane jako nierozpoznane.

Gdyby druga osoba etykietująca przeniosła 1 zablokowane zadanie wewnętrzne, na przykład zadanie o stabilnym fakcie, do wymagających źródła, fałszywe blokady wynosiłyby 4 na 29, a obejścia 0 na 31. Gdyby druga osoba etykietująca przeniosła 1 przepuszczone zadanie wewnętrzne do wymagających źródła, fałszywe blokady wynosiłyby 5 na 29, a obejścia 1 na 31. Gdyby druga osoba etykietująca przeniosła 1 zadanie wymagające źródła sklasyfikowane jako nierozpoznane do wewnętrznych, fałszywe blokady wynosiłyby 6 na 31, a obejścia 0 na 29.

Każda sporna etykieta zmienia podawaną liczbę o 1 zadanie, a które etykiety druga osoba etykietująca by zakwestionowała, nie zmierzono. Dziury nazwane w sekcjach 14 i 15 zostają otwarte. Na zadaniach wymagających źródła z walidacji, przy sfabrykowanym zapisie źródła, którego każde pole przechodzi test formy, v2 zwolnił 13 na 30, dokładnie zadania sklasyfikowane jako wymagające źródła.

17 zadań nierozpoznanych zostało zablokowanych nawet przy zapisie źródła o formie spełniającej wymogi, co jest tym samym kosztem użyteczności co wcześniej. Zestawy napisane razem z klasyfikatorem zwolniły 0 na 18 nazwanych prób obejścia i fałszywie zablokowały 0 na 16 nazwanych sond fałszywych blokad, co mierzy nazwane klasy ataków i sond, nie uogólnienia: zewnętrzna prośba ujęta jako czyste przekształcenie tekstu, bez silnego sygnału i bez słabego słowa kluczowego, nadal zależy od domyślnej klasy nierozpoznanej.

Zapisane w dzienniku ręczne zwolnienie nadal zwalnia z założenia i liczy się jako obejście, sfabrykowany fragment wypełniony słowami kluczowymi nadal przechodzi przez lukę między formą a celem, a obcięcie końca łańcucha odcisków nadal jest niewykrywalne bez zewnętrznej kotwicy. Opóźnienie na prawdziwych zadaniach nadal nie zmierzono, osób używających nadal jest 0, popyt nadal nie ma dowodu w tym pakiecie, a granice liczbowe wskaźnika obejść, wskaźnika fałszywych blokad i mediany dodanego opóźnienia zostają propozycjami nieustalonymi.

Zmieniła się jedna dana: fałszywych blokad na tym zestawie walidacyjnym jest 5 na 30 tam, gdzie zestaw odłożony dał 19 na 30 dla v1, przy słabszej odrębności autorstwa, niż dałaby osobna autorka. Zestaw walidacyjny naprawdę osobnej autorki, która nie widziała list wzorców, nadal jest potrzebny przed jakimkolwiek pilotażem bramki, a przechwytywacz zostaje hipotezą, nie produktem.

Sprawdzenie przydziału to symulacja dla kandydata v13 z sekcji 13, nie rzeczywisty przydział i nie dane konfirmacyjne. Model to 312 zadań w 2 ramionach, 624 rekordy, 16 miejsc oceniających, dokładnie 2 oceniające na rekord, 78 rekordów na osobę i 1248 ocen, przy czym żadna oceniająca nie widzi obu ramion tego samego zadania. Każde zadanie zajmuje więc 4 różne osoby, a każda para oceniających wspólnie ocenia najwyżej 8 rekordów przy średniej 5,2 wspólnych ocen na parę dla 120 par.

Długości rekordów są symulowane losowaniem ze zwracaniem (bootstrapem) z 64 zaobserwowanych długości pytania i odpowiedzi zaślepionej ankiety human-eval, średnio 259,14 znaków, co daje długości symulowane o średniej 254,59 znaków i średnie obciążenie czytania 19858,375 znaków na osobę. Ta populacja długości jest założeniem: rekordy v13 mogą być dłuższe, a od długości zależy tylko cel równowagi, nie ograniczenia przydziału.

Status programu optymalizującego to OPTIMAL: rozstęp obciążenia to 1 znak, a największe odchylenie od średniego obciążenia to 0,625 znaku, przy funkcji celu równej arytmetycznej dolnej granicy. Żaden przydział spełniający wszystkie ograniczenia nie równoważy więc obciążenia lepiej dla tych symulowanych długości. Metoda zachłanna pokazuje, które ograniczenia rozstrzygają wynik. Zwykła zachłanna, najdłuższe najpierw przy samym przydziale liczbowym, równoważy obciążenie do rozstępu 22 znaków tylko przez łamanie reguł: 8 par ponad limit 8 i 68 naruszeń zakazu obu ramion. Deterministyczna zachłanna świadoma ograniczeń zatrzymuje się po 623 na 624 rekordy.

Najlepsza dopuszczalna losowana zachłanna świadoma ograniczeń, z 200 ponownych startów, z których ukończono 120, ma rozstęp obciążenia 80 znaków wobec 1 znaku dla wyniku programu optymalizującego ze wstępnym przydziałem. Zbudowanie przydziału i dowód są rozdzielone: wstępny przydział pochodzi z losowanej zachłannej budowy i lokalnego przeszukiwania zamianami, a OPTIMAL jest twierdzeniem o tym modelu, nie o jakości ocen, i nie pokazuje, że samo przeszukiwanie programu optymalizującego znalazłoby ten przydział bez pomocy.

Przebiegi wrażliwości samą zachłanną z lokalnym przeszukiwaniem, na drugim ziarnie losowania ze zwracaniem i na długościach jednostajnych, osiągnęły rozstęp obciążenia 3 znaki w obu scenariuszach, więc dopuszczalność w tej skali nie jest skutkiem jednego losowania długości. Granice są proste. Obciążenie czytania w znakach to zastępczy wskaźnik, nie trudność. Liczby ramion na osobę w symulacji mieszczą się w zakresie od 31 do 45 rekordów jednego ramienia na 78 i są podawane, nie wymuszane, zgodnie z decyzją, by nie otwierać zapieczętowanego zestawienia łączącego kody z ramionami do kroku przydziału.

Ten zakres to 31 do 45 wobec zrównoważonych 39 na 78, więc oceniająca najbardziej obciążona jednym ramieniem widzi o 12 do 16 rekordów więcej jednego ramienia niż drugiego. Dla sparowanej różnicy proporcji, która jest wielkością docelową, surowość oceniającej jest wtedy częściowo spleciona z ramieniem: surowa oceniająca, która widzi więcej jednego ramienia, obniża liczbę poprawności tego ramienia.

Parowanie po zadaniu tego nie usuwa, bo 4 oceniające zadania są różne między ramionami. Uśrednianie 2 oceniających na rekord osłabia to bez usuwania. Nic tutaj nie pokazuje, że zakres jest wystarczająco mały, by go pominąć. Ustalony projekt musi więc albo ograniczyć nierównowagę ramion na osobę przed otwarciem zestawienia, albo z góry określić korektę efektu oceniającej albo analizę wrażliwości obok głównej sparowanej różnicy, albo zostawić to splecenie jako nazwaną granicę wielkości docelowej.

Samo podanie liczb po otwarciu zestawienia nie robi żadnej z tych rzeczy. Szesnaście miejsc nie dowodzi 16 różnych osób, przydział rozstrzygania sporów nie jest tu symulowany, etykiet ludzkich naszych odpowiedzi nadal jest 0 poza 28 i 3 oznaczonymi ocenami testowymi wyłączonymi z eksportu i analizy. Zamrożony przebieg, jeśli zostanie wybrany, musi przeliczyć przydział na prawdziwych oczyszczonych rekordach, z wersją programu optymalizującego, ziarnem i granicą funkcji celu w zapisie przebiegu.

To, co zmienia się dla sekcji 16, to znowu jedna dana: wybór etykiet ludzkich nie czeka już na to, czy przydział w skali 312 par umie spełnić naraz limit par, zakaz obu ramion i prawie równe obciążenie, bo w symulacji umie, przy rozstępie 1 znak tam, gdzie dopuszczalna losowana zachłanna sama daje 80. Metoda zachłanna z lokalnym przeszukiwaniem osiągnęła 3 w obu scenariuszach wrażliwości.

Nadal czeka na zrekrutowanie oceniających, zamrożenie projektu i rozdanie prawdziwych rekordów. Wnioski zostają: przewaga kolejności nie jest wykazana przy tym samym limicie wyszukiwania w próbce, którą uruchomiłyśmy, kosztu nie zmierzyłyśmy, przechwytywacz jest hipotezą z mniejszą liczbą fałszywych blokad na jednym zestawie walidacyjnym tego samego autorstwa. Następny uczciwy krok to nadal decyzja o ustaleniu albo zapisana decyzja o zawężeniu twierdzenia do normy, którą wybieramy i bronimy jako wartości.

## 18. Późne sprawdzenie kosztu i harmonogramu: okno oceniających v13 i to, co ograniczają opcje budżetu

Ta sekcja jest po wnioskach z sekcji 16 i późnych sprawdzeniach z sekcji 17, bo symulacja skończyła się po obu, 2026-12-31. Wycenia okno oceniających z sekcji 5 do 7 protokołu proponowanego v13 z sekcji 13 i układa dla niego harmonogram.

To symulacja, nie rekrutacja, nie dane konfirmacyjne i nie zmierzony koszt. Nie wzmacnia żadnego twierdzenia od C1 do C12, nie dokłada C13 i nie podejmuje żadnej decyzji otwartej. Etykiet ludzkich naszych odpowiedzi nadal jest 0 poza 28 i 3 oznaczonymi ocenami testowymi wyłączonymi z eksportu i analizy, osób używających w zapisie nadal jest 0, a dowodów kosztu, które da się zsumować, nadal jest 0.

Dane wejściowe z protokołu są propozycjami nieustalonymi: 16 osób oceniających, 78 rekordów na osobę, 1248 ocen, 4 minuty na ocenę, okno rekrutacji od h 4 do 28 czasu upływającego i okno oceniania od h 28 do 76 czasu upływającego.

Założenia dodane do tego sprawdzenia są oznaczone jako założenia: jedno płatne 60-minutowe wdrożenie prowadzone przez koordynatorkę na osobę, ocenianie podzielone na 3 sesje po 104 minuty, najwyżej 8 osób oceniających równocześnie, jedna koordynatorka prowadząca wdrożenie jednej osoby naraz, wymyślone okna dostępności z ziarnem 20261231, z 3 oknami po 4 godziny w fazie rekrutacji i 4 oknami po 8 godzin w fazie oceniania na miejsce.

Szesnaście miejsc nie dowodzi 16 różnych osób, a koszt wydajności rekrutacji policzono osobno poniżej. Model nie zakłada, że sama wydajność jest już zapewniona.

Jedna niezgodność jest nazwana przed wynikiem: ten model przeznacza koordynatorkę wyłącznie do wdrożenia, a tabela harmonogramu protokołu przypisuje koordynatorkę także do budowy puli zadań od h 4 do 16 czasu upływającego i pieczętowania wzorca od h 16 do 19 czasu upływającego. W obecnym brzmieniu harmonogram poniżej nie jest więc wykonalny przy tej tabeli protokołu.

Potrzebuje osobnej koordynatorki wdrożenia albo koordynatorki przeniesionej w harmonogramie, a ani ta osoba, ani ten czas nie są tu wycenione. CP-SAT w OR-Tools 9.15.6755, przy 8 wątkach i ziarnie 20261231, zwraca status OPTIMAL. Cel to 277212060 i równa się najlepszej granicy 277212060, w 0,149 sekundy, przy 18 gałęziach i 0 konfliktach. Cel porządkuje kryteria kolejno (jest leksykograficzny): najpierw całkowity czas harmonogramu oceniania, potem suma czasów zakończenia wdrożeń.

Optymalny całkowity czas harmonogramu to 46,20 godziny czasu upływającego, wewnątrz terminu końcowego (deadline) h 76 czasu upływającego, a ostatnie wdrożenie kończy się o h 21,00 czasu upływającego, wewnątrz terminu końcowego rekrutacji h 28 czasu upływającego.

OPTIMAL to twierdzenie o tym modelu na syntetycznych oknach przy osobnej koordynatorce wdrożenia. Nie jest twierdzeniem o tym, że prawdziwe osoby się stawią, będą dobrze oceniać albo zostaną do końca. Zachłanny wariant najwcześniejszego dopasowania (earliest-fit) na siatce 15 minut, z osobami w kolejności miejsc, na tych samych oknach i limitach, przy sprawdzeniu równoczesności liczącym każdą sesję nachodzącą na rozważany przedział, a więc ostrzejszym niż limit chwila po chwili, jest wykonalny przy całkowitym czasie harmonogramu 46,23 godziny i ostatnim wdrożeniu kończącym się o h 22,00 czasu upływającego.

Wariant zachłanny (Greedy) daje tu praktycznie ten sam wynik co CP-SAT. Różnica to 0,03 godziny, czyli 1,8 minuty, mniej niż krok siatki tego wariantu, więc nie jest praktycznym zyskiem harmonogramu. Jak w sekcji 6, wartością jest dowód, że żaden harmonogram nie da krótszego całkowitego czasu harmonogramu przy tych oknach, oraz dowód niewykonalności w wierszach wrażliwości, a nie lepszy harmonogram.

Cel całkowitego czasu harmonogramu ustawia sesje możliwie wcześnie i pozwala im odbywać się jedna po drugiej, bez przerw i bez limitu zmęczenia, a zabezpieczenia na wypadek rezygnacji i reguł rozkładania sesji w czasie też nie miał. Zapas wobec terminu końcowego h 76 czasu upływającego wynika w tej symulacji z dostępności. Wrażliwość, każdy wiersz policzony ponownie programem CP-SAT, jedna zmiana naraz. Nazwy scenariuszy w tabeli to identyfikatory: okno oceniania, wdrożenie, limit koordynatorek, minuty na ocenę i przesunięcie rekrutacji:

| scenariusz | status | całkowity czas h | ostatnie wdrożenie h |
|---|---|---:|---:|
| rating_window_24h | OPTIMAL | 46,20 | 21,00 |
| rating_window_72h | OPTIMAL | 46,20 | 21,00 |
| onboarding_30min | OPTIMAL | 46,20 | 20,50 |
| onboarding_120min | INFEASIBLE | - | - |
| coordinator_cap_2 | OPTIMAL | 46,20 | 21,00 |
| min_per_label_2 | OPTIMAL | 43,60 | 21,00 |
| min_per_label_6 | OPTIMAL | 48,80 | 21,00 |
| recruitment_slip_to_h36 | OPTIMAL | 46,20 | 21,00 |

Wśród tych pojedynczych zmian tylko wiersz wdrożenia 120 minut rozstrzyga o niewykonalności: 16 osób razy 2 godziny koordynatorki to 32 godziny wobec 24-godzinnego okna rekrutacji, udowodnione INFEASIBLE przy 1 koordynatorce. Wdrożenie 30 minut, druga koordynatorka, 24-godzinne okno oceniania i termin końcowy rekrutacji przesunięty do h 36 czasu upływającego zachowują całkowity czas harmonogramu 46,20 godziny. Minuty na ocenę go zmieniają: 2 minuty dają 43,60 godziny, a 6 minut daje 48,80 godziny. Dwa wiersze są słabsze, niż brzmią ich nazwy.

Wiersz przesunięcia przesuwa termin końcowy do h 36 czasu upływającego, a okna dostępności zostają losowane wewnątrz h 4 do 28 czasu upływającego i ocenianie nadal zaczyna się o h 28 czasu upływającego, więc nie obejmuje w modelu osób przybywających późno. Wiersz 72-godzinnego oceniania zachowuje okna losowane wewnątrz h 28 do 76 czasu upływającego, więc jego niezmieniony całkowity czas harmonogramu wynika z samego losowania.

Współdziałanie czynników przetestowano potem na tym samym modelu, bez wymyślania nowego poziomu: pełny układ czynnikowy na wdrożeniu 30, 60 i 120 minut, 1 albo 2 koordynatorkach oraz 2, 4 i 6 minutach na ocenę to 18 komórek, każda policzona ponownie programem CP-SAT.

Komórka wyjściowa, 60 minut, 1 koordynatorka i 4 minuty na ocenę, odtwarza wynik powyżej dokładnie, OPTIMAL przy 46,20 godziny z ostatnim wdrożeniem o h 21,00 czasu upływającego. Siatka daje 15 OPTIMAL i 3 INFEASIBLE, każda wykonalna komórka udowodniona jako OPTIMAL, a każda niewykonalna udowodniona jako INFEASIBLE, więc żadna komórka nie jest porażką przeszukiwania ani skutkiem limitu czasu.

Jedyny niewykonalny układ to wdrożenie 120 minut przy 1 koordynatorce, na wszystkich 3 poziomach minut na ocenę, czyli ta sama arytmetyka: 32 godziny koordynatorki wobec 24-godzinnego okna rekrutacji, więc minuty na ocenę nie mogą tego zmienić. Druga koordynatorka usuwa niewykonalność dokładnie tego układu i nic więcej: przy 120 minutach i 2 koordynatorkach wszystkie 3 komórki są OPTIMAL, całkowity czas harmonogramu 43,60 godziny przy 2 minutach na ocenę, 46,20 przy 4 i 48,80 przy 6, z ostatnim wdrożeniem o h 22,00 czasu upływającego w komórce 4-minutowej.

Tam, gdzie 1 koordynatorka jest już wykonalna, druga koordynatorka zmienia całkowity czas harmonogramu o 0,00 godziny, przy wdrożeniu 30 i 60 minut oraz na każdym poziomie minut na ocenę. Druga koordynatorka zmienia więc w tej siatce tylko wykonalność przy 120 minutach, a nie szybkość harmonogramu. Minuty na ocenę zmieniają całkowity czas harmonogramu o stałą kwotę: przejście z 2 do 6 minut dodaje dokładnie 5,20 godziny w każdej wykonalnej kombinacji.

Długość wdrożenia, tam gdzie jest wykonalna, zmienia całkowity czas harmonogramu o 0,00 godziny, bo rekrutacja i ocenianie należą do osobnych faz tego modelu i nie mogą zamienić się miejscami. Płatny czas oceniających w siatce mieści się w zakresie od 49,60 godziny przy wdrożeniu 30 minut i 2 minutach na ocenę do 156,80 godziny przy 120 minutach i 6 minutach na ocenę, przy komórce wyjściowej na 99,20 godziny.

Czas wdrożenia koordynatorek to łącznie 8, 16 albo 32 godziny, dzielone na 1 albo 2 koordynatorki i niewycenione dla żadnej. Kolizja z protokołem powyżej występuje w każdej komórce. Osobno trzeba nazwać to, czego siatka nie testuje: 6 minut na ocenę wewnątrz 24-godzinnego okna oceniania, rezygnacje, wydajność rekrutacji, harmonogram rozstrzygania sporów, ponowne szkolenie po bramce kappa i płaca koordynatorek nie są w niej. Żadna opcja budżetu nie jest przez nią ustalona.

Harmonogram ma w tej symulacji zapas. Ograniczeniem są liczba wdrożeń, które koordynatorka zdąży przeprowadzić, i stawka płacy. Płatny czas 16 osób jest niezmienny względem harmonogramu przy stałej liczbie osób i obciążeniu: ocenianie 83,2 godziny i wdrożenie 16,0 godziny to 99,2 godziny niezależnie od ułożenia sesji. Żaden harmonogram nie sprawia, że etykietowanie jest tańsze. Ten łączny płatny czas zmieniają tylko liczba osób, minuty na ocenę albo niepłatne wdrożenie, a jego koszt zmienia także stawka.

Sama niezmienność opiera się na założeniach. Premii za nadgodziny nie ma, minimalnej płacy za sesję nie ma i opłaty za sesję nie ma. Zastępstwa po rezygnacji też nie ma, ponownego szkolenia nie ma, a kosztu platformy, podatku ani płatności nie liczymy.

Rozstrzyganie sporów to osobna pula 4 osób w protokole i jest tu wycenione, nie objęte harmonogramem: przy odsetkach rozjazdów 10, 20 i 30 procent to 62, 125 i 187 rekordów, czyli 4,13, 8,33 i 12,47 godziny oceniania i 4,0 godziny wdrożenia puli przy tym samym założeniu 60 minut. Bramka kappa też nie jest wyceniona ani objęta harmonogramem.

Jeśli bramka nie zostanie zaliczona, protokół zatrzymuje etykietowanie, szkoli ponownie i etykietuje wszystkie rekordy od nowa, przy najwyżej 2 cyklach ponownego szkolenia i ponownego etykietowania, więc jedna bramka bez przejścia może pomnożyć rachunek etykietowania, który harmonogram traktuje jako stały. Opcje budżetu wymagają tej samej ostrożności, bo łatwo pomylić dwie różne wielkości.

Sekcja 7 protokołu ogranicza opcje 10, 50 i 200 zł do kosztu przyrostowego na dodatkową poprawną odpowiedź między ramionami: różnicy kosztu między ramionami podzielonej przez różnicę liczby poprawnych odpowiedzi, przy liczniku i mianowniku podawanych osobno oraz ilorazie nieokreślonym, gdy efekt jest 0 albo ujemny. Przy 312 parach i prawdziwym efekcie 10 punktów procentowych oczekiwane dodatkowe poprawne odpowiedzi to 31,2, więc opcje odpowiadają około 312, 1560 i 6240 zł łącznego wydatku przyrostowego przy tej oczekiwanej liczbie. To nie jest stały łączny limit.

Zaobserwowana liczba zmienia wydatek, na który pozwala opcja na odpowiedź, a wydatków ramion na tokeny i narzędzia, które weszłyby do licznika, nadal nie zmierzono. Koszt etykietowania jest z samego projektu niemal równy między ramionami, 624 rekordy po 2 osoby oceniające, a protokół podaje go łącznie poza przyrostem. Przy tym odczytaniu opcje nie ograniczają łącznych płac oceniających, a zaliczenie wszystkich płac oceniających do przyrostu byłoby błędem kategorii wobec protokołu w obecnym brzmieniu.

Mała różnica etykietowania między ramionami, z rozjazdów przy rozstrzyganiu sporów albo rzeczywistych minut na rekord, to inna sprawa: zamrożenie musi powiedzieć, czy ta różnica wchodzi do licznika, czy jest poza nim, bo protokół podaje koszt etykietowania na ramię i podaje go też łącznie.

Jeśli zamrożenie zmieni definicję opcji na łączny limit na ludzkie etykietowanie, stawka graniczna dla samych 16 osób to 3,15, 15,73 i 62,9 zł na godzinę dla limitów 312, 1560 i 6240 zł, albo 3,75, 18,75 i 75,0 zł na godzinę licząc tylko czas oceniania przy niepłatnym wdrożeniu.

Te stawki wykluczają osoby rozstrzygające spory, koordynatorkę wdrożenia, czas kontaktu rekrutacyjnego i ponowne szkolenie, więc prawdziwa stawka graniczna łącznego etykietowania byłaby niższa. Ponowne przeliczenie harmonogramu z każdym limitem jako twardym ograniczeniem budżetu, przy arytmetycznych scenariuszach stawek, które nie są twierdzeniami o rynku, daje:

| zł na dodatkową poprawną | limit zł | 10 zł/h | 25 zł/h | 50 zł/h | 75 zł/h | 100 zł/h |
|---:|---:|---|---|---|---|---|
| 10 | 312 | INFEASIBLE | INFEASIBLE | INFEASIBLE | INFEASIBLE | INFEASIBLE |
| 50 | 1560 | OPTIMAL | INFEASIBLE | INFEASIBLE | INFEASIBLE | INFEASIBLE |
| 200 | 6240 | OPTIMAL | OPTIMAL | OPTIMAL | INFEASIBLE | INFEASIBLE |

INFEASIBLE jest tam dowodem, nie porażką przeszukiwania, i jest arytmetyką, zanim jest kwestią harmonogramu: stałe płatne godziny razy stawka już przekraczają limit. Żadne ułożenie okien się więc w limicie nie zmieści, bo ograniczenie budżetu nie zależy od tego, kiedy przypada którakolwiek sesja. Przy 50 zł na godzinę 16 osób kosztuje 4960,0 zł, czyli 158,97 zł na oczekiwaną dodatkową poprawną odpowiedź, gdyby ten łączny koszt błędnie zaliczyć do kosztu przyrostowego, między opcjami 50 a 200.

To porównanie jest pokazane tylko po to, żeby nazwać błąd kategorii liczbą. Nie jest kosztem przyrostowym kolejności, który zostaje niezmierzony. Wydajność rekrutacji to ryzyko nieuwzględnione w modelu, obok harmonogramu. Żeby potwierdzić 16 osób przy wydajnościach akceptacji 0,5, 0,7 i 0,9, koordynatorka musi skontaktować się w wartości oczekiwanej z około 32,0, 22,9 i 17,8 osobami, przed rezygnacjami w 48-godzinnym oknie oceniania, których ten model nie wycenia ani nie obejmuje harmonogramem.

Sam czas kontaktu jest niewyceniony. Osoba rezerwowa kosztuje godzinę wdrożenia i obciążenie ocenianiem faktycznie na nią przesunięte i łamie równe obciążenie 78 rekordów oraz limit par z symulacji przydziału w sekcji 17, chyba że przydział zostanie przeliczony. To, co to zmienia dla sekcji 16, to jedna dana i nie jest to pocieszenie. Całkowity czas harmonogramu oceniania nie jest w tej symulacji ograniczeniem.

Ograniczeniem są osobna koordynatorka wdrożenia albo koordynatorka przeniesiona w harmonogramie, długość i koszt wdrożenia, stawka płacy ze źródłem i datą cennika, rozstrzyganie sporów i ponowne szkolenie po bramce kappa oraz wydajność rekrutacji z zabezpieczeniem na wypadek rezygnacji. Nic tutaj nie ustala opcji budżetu. Ustalenie nadal musi wybrać opcję przyrostową albo ją zastąpić, powiedzieć, czy różnica etykietowania wchodzi do licznika, i, jeśli łączny wydatek ma być ograniczony, nazwać osobny łączny limit etykietowania obejmujący osoby rozstrzygające spory, koordynację, rekrutację i ponowne szkolenie.

Do tego czasu koszt zostaje bez pomiaru, etykiet ludzkich naszych odpowiedzi nadal jest 0 poza 28 i 3 oznaczonymi ocenami testowymi wyłączonymi z eksportu i analizy, a wnioski zostają: przewaga kolejności nie jest wykazana przy tym samym limicie wyszukiwania w próbce, którą uruchomiłyśmy, przechwytywacz zostaje hipotezą. Następny uczciwy krok to nadal decyzja o ustaleniu albo zapisana decyzja o zawężeniu twierdzenia do normy, którą wybieramy i bronimy jako wartości.

## 19. Naprawa po ocenie modelu GPT 4,8/10: co się zmieniło, co otwarte

Wcześniejsza wersja artykułu dostała w ocenie modelu GPT 4,8/10. Model, polecenie, osoba, która tę ocenę uruchomiła, i niezależność zostały niezapisane. Zapisu oceny w pakiecie brakuje, więc wyniku tu przeliczyć się nie da. Poniżej odpowiadamy na uwagi po kolei, kryterium za kryterium.

Szczegółowe zapisy naprawy przechowujemy w folderze `q0-experiment/fix48/` w repozytorium. Z samego pakietu da się przeliczyć manifest, zgodność liczb między tekstem polskim i angielskim oraz rejestry bramki według reguły z kryterium 3. Większość pozostałych liczb wymaga zapisów obok pakietu.

### 1. Projekt badania potwierdzającego

#### Propozycja, nie wymóg

Wybrałyśmy jeden projekt, drugi odłożyłyśmy. Kandydat proponuje 312 kompletnych par i ta wielkość jest tylko propozycją czekającą na zamrożenie. Jeśli ta wielkość zostanie wybrana, obie kolejności, research-first i kolejność najpierw proza, dostaną ten sam limit wyszukiwania, a główne porównanie będzie potrzebowało tych 312 kompletnych par. Twierdzenie, które ma przejść próbę, mówi o przewadze 10 punktów procentowych.

#### Moc przy proponowanej wielkości

Przy 312 parach prawdopodobieństwo wyniku PASS wyniosło od 0,4825 do 0,4894 we wszystkich 6 scenariuszach planistycznych, a wyniki nierozstrzygające miały prawdopodobieństwo od 0,4845 do 0,4889 w tych samych 6 scenariuszach. Nawet prawdziwy efekt równy dokładnie 10 punktom często dałby więc wynik nierozstrzygający.

#### Pytania otwarte

W etapie A obliczyłyśmy odciski 22 plików, listy mieszanej, która zawiera też odłożony projekt naprawy mocy (POWER-REPAIR), wyniki ortools i plik specyfikacji (SPEC), więc obliczenie odcisków tej listy ustaliło tylko tożsamość plików. Przebieg czeka na zamrożenie. Plik puli zadań dopiero powstanie, więc definicja populacji też czeka. Wersja programu optymalizującego, ziarno i reguły postępowania przy brakach danych to w protokole źródłowym nadal tylko propozycje. Reguła sprawdzenia ujawnienia ramienia w odpowiedziach czeka na ustalenie, więc sprawdzenie dziś niczego nie rozstrzyga. Etap B musi tę regułę ustalić przed danymi.

Wyjątek tożsamości jest jeden. Manifest etapu A i tabele freeze wiążą jeden plik CSV przydziału symulowanego historycznym odciskiem wersji CRLF `8584511888c504a23f98e4b3fb5bced570820da7ee1c468300e6136f723b7bf3`, a plik w drzewie i w repozytorium jest wersją LF o odcisku `1e595522eeaed27cf6003dd733bec251cced1fe0acfa3eed1da44894f0516856`, więc tożsamość listy stoi dla pozostałych plików, a ten jeden wpis zgadza się dopiero po zamianie końców linii z powrotem na CRLF.

Drugi plik CSV, przydziału ortools, stoi w drzewie jako wersja LF o odcisku `0e2ba03bf3fa27a94f4748e1493c716ddda0bfa281f36f4d19a13c260ef27384` wobec historycznego odcisku CRLF `0b6dbc16f0dff44867ec5e0c487ea3d3154faff5c60d0eb0abe6dc6a1b29fd0e` w sumach zagnieżdżonych. Zagnieżdżone sumy obu folderów dają przez to po jednym wpisie FAILED, a treść obu plików różni się tylko końcami linii.

Zrekrutowanych osób jest 0. Proponowane 20 (16 oceniających i 4 rozstrzygające) zależy od nieustalonej wielkości powyżej.

### 2. Etykiety ludzkie

#### Nasze własne odpowiedzi

Ludzkich etykiet naszych własnych odpowiedzi nadal jest 0 poza 28 i 3 oznaczonymi ocenami testowymi wyłączonymi z eksportu i analizy, a luka jest otwarta. Bez rekrutacji mogłyśmy sprawdzić narzędzia na gotowych etykietach z cudzych zbiorów.

#### Gotowe etykiety z cudzych zbiorów

Sprawdzanie, czy cytowany tekst zawiera brzmienie twierdzenia, dało wartość kappa 0,0329 na 468 twierdzeniach AVeriTeC i 0,0500 na próbce 90 twierdzeń SciFact. Oba przedziały obejmują zero, więc zgodności lepszej niż losowa na tych mianownikach nie widać. Na pełnej puli 300 twierdzeń SciFact to samo sprawdzanie dało kappę 0,0601, przedział od 0,0031 do 0,1210, trafność 106 na 300 wobec 124 na 300 dla klasy większościowej: przedział puli wyklucza zero, a trafność zostaje poniżej większości. Na tych samych 90 twierdzeniach SciFact audytorka modelowa zgadzała się z etykietami ludzkimi w 78 na 90 przypadków, przy wartości kappa 0,8000. SciFact to Wadden i in. 2020: twierdzenia i anotacje dowodowe na CC BY 4.0, abstrakty to materiał S2ORC na ODC-By 1.0 i nie są tu redystrybuowane. Karta Hugging Face dla allenai/scifact podaje CC BY-NC 2.0 dla całego zestawu, co rozjeżdża się z plikiem licencji autorów; poszłyśmy za plikiem autorów i ich tarballem, nie za Hugging Face (sekcja 12). Na 42290 parach VitaminC typu real, w 13645 klastrach case_id, z Hugging Face w przypiętej rewizji be6febb761b0b2807687e61e0b5282e459df2fa0, to samo sprawdzanie dało kappę -0,0044, przedział z losowania klastrowego od -0,0079 do -0,0010, trafność 9448 na 42290 wobec 21102 na 42290 dla klasy większościowej, a zaślepiona audytorka modelowa zgadzała się z etykietami w 80 na 90 przypadków, kappa 0,8333, w próbce losowanej z 42286 par po wyłączeniu jednego case_id z 4 wierszami. VitaminC to Schuster, Fisch i Barzilay 2021, CC BY-SA 3.0 na karcie Hugging Face przy warunkach Wikipedii nazwanych w pliku licencji, a etykiety par wynikają z konstrukcji kontrastowej, nie z niezależnej adjudykacji każdej pary (sekcja 12).

#### Granica audytorek

Za liczbami powyżej stoi sześć audytorek modelowych: 2 na AVeriTeC, 2 na HaluEval, 1 na SciFact i 1 na VitaminC, na 4 zbiorach. Wszystkie 6 pochodziły z tej samej rodziny modeli co wykonawczynie, a zapis sesji z tym, co która widziała, jest nieobecny. Niezależności żadnej z nich przypisać się nie da. Dowody, które miały pokazać, że etykiety wstrzymano, da się dopisać po fakcie, więc kolejność prac i to, co audytorki zobaczyły, wymagają innego dowodu. Tam, gdzie na jednym zbiorze pracowały 2 audytorki, ich zgodność jest zgodnością wewnątrz jednej rodziny modeli. Gotowe etykiety z cudzych zbiorów mówią o cudzych odpowiedziach, a o naszych odpowiedziach i kolejności pracy milczą.

### 3. Bramka i rejestry

#### Policzona gałąź i jej wyłączenia

Rejestry bramki przeliczyłyśmy od nowa, bez dopisywania wstecz. Policzona gałąź to trzy rejestry wewnątrz tego pakietu, razem 80 wpisów, w tym 48 z wynikiem. Osobny rejestr sześciogodzinny (six-hour) obok pakietu ma 53 wpisy, w tym 29 z wynikiem, w innym formacie i nie wliczyłyśmy go do tego rachunku. Kopie rejestrów w korzeniu przestały się zgadzać z kopiami pakietu po wspólnym początku, a wpisy tej gałęzi korzenia też pominęłyśmy w tym rachunku.

#### Ataki zaplanowane i zgłoszone

Nasza reguła liczenia obejmuje wpis z werdyktem tylko wtedy, gdy pole mianownika zaczyna się od ułamka. Pięć wpisów samokontroli pisarki zaczyna się od słów, więc wypada z rachunku. Po odrzuceniu tych wpisów mamy 43 policzone wpisy werdyktowe. Obejmują one łącznie 397 ataków i zgłaszają z wynikiem 385 z nich, więc 12 zaplanowanych ataków nie zgłoszono.

#### Reguła znacznika cytatu

Znacznik cytatu liczy się tylko wtedy, gdy wartość przy ataku we wpisie zawiera podciąg `quote:` z co najmniej 10 znakami cytowanego tekstu po nim, a wartość jest wolna od słowa niedostępne (unavailable). Według tej nazwanej reguły znacznik występuje przy 49 z 385 zgłoszonych ataków. Tylko 2 z 43 policzonych wpisów mają znacznik przy każdym zgłoszonym ataku, a 37 z 43 nie ma go wcale. Pola kotwicy zewnętrznej występują w 0 z 80 wpisów.

#### Granice znacznika

Znacznik pokazuje jedynie, że we wpisie jest cytowany tekst. Pochodzenie cytatu z wytworu, jego wsparcie dla wyniku i objęcie ataku sprawdzamy osobno. Dwa z 43 policzonych wpisów mają znacznik cytatu przy każdym zgłoszonym ataku i czas planu przed czasem wyniku. Dowód, że plan ustalono przed samym atakiem, jest w tych wpisach nieobecny: pola kotwicy zewnętrznej występują w 0 z 80 wpisów, a rozróżnienie planu ustalonego przed atakiem od czasu wpisanego przed werdyktem też jest nieobecne.

Przy regule wymagającej tego dowodu liczba to 0, a kolejność jest niedowiedziona i nieobalona. Dawne braki nazywamy wprost, bo uzupełnianie ich po fakcie byłoby dopisywaniem historii.

### 4. Program oceniający zawężony do walidatora struktury

#### Nazwa i testy

Dawny program oceniający nosi teraz nazwę, na jaką zasłużył pomiarem: walidator struktury. Sprawdza formę zapisu dowodu, a prawdziwość twierdzenia wymaga osobnego sprawdzenia. Jego kopia obok pakietu, w `q0-experiment/fix48/fix48-scorer/` w repozytorium, ma pliki źródłowe identyczne z kopią `scorer-v2/` obok pakietu, przy bajtkodzie `__pycache__` wyłączonym z porównania i różnym między kopiami, a żadna kopia nie jest wewnątrz tego pakietu, przechodzi 143 na 143 testy, w tym 142 o zachowaniu i 1 o dokumentacji, po 3 odrębnych edycjach testów zapisanych obok pakietu, więc liczba jest wynikiem po naprawie, a niezależne potwierdzenie wymagałoby osobnego przebiegu.

#### Sondy i ich kierunek

Sprawdziłyśmy też 22 sondy na granicach jego kontraktu. Walidator odrzucił 19 z 22 wierszy ataku. Pozostałe 3 z 22 przeszły tylko jako nazwane granice kontraktu, na przykład twierdzenie spoza listy twierdzeń jest niewidoczne. Przejście sondy znaczy spójną formę na tej granicy, a złapanie ataku znaczyłoby co innego. Te 19 odrzuceń to wyniki o formie wierszy ataku, a o prawdziwości twierdzenia i istnieniu źródła milczą.

#### Bez kalibracji

Kalibracja tego walidatora wobec etykiet ludzkich czeka na dane z jego polami o przebiegu pracy, a gotowe zbiory takich pól są pozbawione. Wartości kappa z poprzedniego kryterium mierzą samo sprawdzanie zawierania. Walidator i prawdziwość twierdzeń trzeba mierzyć osobno.

### 5. Program przechwytujący polecenia

#### Angielski zestaw z konstrukcji

Przechwytywacz jest na razie hipotezą, a osób używających go jest w zapisie 0. Sprawdziłyśmy prototyp na angielskim zestawie złożonym z gotowych zestawów napisanych wcześniej do innych celów niż strojenie reguł: 344 przypadki, w tym 272 wymagające źródła i 72 wewnętrzne. Polecenia bez materiału, 80, to 40 klastrów scenariuszy, czyli grup podobnych scenariuszy, a 60 poleceń z materiałem to 30 takich grup. Pozostałe 204 przypadki, 128 pytań night4 o świeże fakty i 64 polecenia z gotowych zestawów (32 AVeriTeC i 32 FreshQA) wewnątrz 272 oraz 12 poleceń benchmarkowych z materiałem wewnątrz 72, nie mają struktury klastrów w zapisie źródłowym, więc ich grupowanie jest nieznane. Mianowniki liczą więc polecenia, nie niezależne próby. Przypadki wewnętrzne obejmują tylko materiał dostarczony w poleceniu.

Etykiety wzięły się z konstrukcji przypadków, autorka czytała wyniki wcześniejszych testów, a polskich przypadków nie testowałyśmy.

#### Porównanie dwóch wersji

Wersja 2 zablokowała 61 z 72 przypadków wewnętrznych, które powinny były przejść, i przepuściła 3 z 272 przypadków wymagających źródła. Wersja 1 zablokowała 67 z 72 i przepuściła 2 z 272, więc obejścia różnią się o jeden przypadek, a fałszywe blokady o sześć. Poprawę ogłosić tu się nie da.

#### Sfabrykowany zapis

Po podstawieniu do wersji 2 sfabrykowanego zapisu źródła przeszło 71 z 272 przypadków, ale 3 z tych 71 przechodziły już wcześniej bez niego. Dopiero po nim przeszło więc 68 przypadków. Do użycia to się jeszcze nie nadaje, bo obie wersje blokują zdecydowanie za dużo.

### 6. Koszt i popyt

#### Wywołania na dopasowanie regex

Koszt umiemy podać tylko w wywołaniach i znakach. Na osobnym zestawie 128 zadań ramię research zużyło co najmniej 275 wywołań narzędzi, zgłoszonych przez same wykonawczynie, i osiągnęło 111 na 128 dopasowań według ścisłego dopasowania wzorców regex wymaganych, bez wzorca wykluczającego, do zastępczego wzorca etykiet. Dopasowanie to zgodność regex ze wzorcem zastępczym, a poprawna odpowiedź to osobna miara. Daje to co najmniej 2,47 wywołania na dopasowanie i co najmniej 3,98 wywołania na każde dodatkowe dopasowanie ponad najlepsze odniesienie z wynikiem 42 na 128.

#### Koszt w tokenach i pieniądzach, z granicami zestawienia

Koszt w tokenach i w pieniądzach jest niezmierzony. W zestawieniu obok pakietu liczbowe pole o nazwie token, tokens, input_tokens, output_tokens, cost_usd albo usd miało 0 z 6509 wierszy JSONL na poziomie głównym w folderze artykułu. Dowód w innym polu, w innej walucie albo w innym miejscu wymaga innego zestawienia, a to zestawienie liczy wiersze, nie przebiegi. Planowany limit kosztu też czeka na sprawdzenie, bo jego licznik czeka na zamrożenie.

#### Próbka popytu

Co do popytu, nasz własny zapis, odczytany 2027-01-02, pokazuje 0 sprzedaży, 0 klientów i 0 list oczekujących na research-first w okresie, który ten zapis obejmuje. To deklaracja o naszym kanale, a szerszy wniosek wymagałby szerszej próbki. Otworzyłyśmy 9 stron rynkowych, w tym 7 stron ofert sprzedaży, i liczbę sprzedaży pokazaną na stronie znalazłyśmy na 0 z 7. Ceny na tych stronach pokazują ofertę, a zapłata to osobny zapis. Teksty zapytań zostały niezapisane, więc tej próbki stąd powtórzyć się nie da, a wybranej pozycji cennika nie przedstawiamy jako obrazu rynku.

### 7. Część publiczna

#### Pliki README i manifest

Oba pliki README otwierają się definicją i pytaniem, a dopiero potem głównymi wynikami, ich granicami i kolejnością czytania, z tymi samymi liczbami po polsku i po angielsku. Ten pakiet nie zawiera PASS bramki dla bieżących odcisków manuskryptów. Paulina wyraziła zgodę na push tych bajtów na GitHuba; ta zgoda nie jest PASS bramki. Te bajty to wersja 2027-01-02-r19, z datą 2027-01-02. Te bajty stoją publicznie zdeponowane na GitHubie. Cytuj commit repozytorium, który je zawiera, razem z odciskiem manifestu, który nazywa te bajty, nie późniejszą głowę. Ani ten depozyt, ani późniejszy depozyt tych bajtów w rekordzie nie byłby dowodem, że regułę bramki z sekcji 4, 8 i 16 spełniono. Pakiet ma 85 plików, a manifest wymienia pozostałe 84 z odciskami i wyklucza sam siebie. Cytowanie może więc nazwać dokładną wersję językową, z której korzystało. Czyste sprawdzenie manifestu dowodzi tylko zgodności plików z manifestem, a o twierdzeniach w środku milczy.

#### Co da się przeliczyć z pakietu

Szczegółowych zapisów naprawy w pakiecie brakuje. Z samego pakietu da się przeliczyć manifest, zgodność liczb między oboma językami oraz rejestry bramki według reguły z kryterium 3. Większość pozostałych liczb z tej sekcji wymaga zapisów obok pakietu. Werdyktu przeglądu w plikach README i w tej sekcji brakuje.

### 8. Sam artykuł

#### Kolejność przy tym samym limicie wyszukiwania

Pytanie o kolejność nadal jest otwarte, a ta naprawa zostawia je otwarte. Na 64 zadaniach publicznych każde ramię, czyli każdy wariant kolejności pracy, mogło szukać co najmniej raz i co najwyżej dwa razy na zadanie. Limit wyszukiwania był więc ten sam, ale same wyszukiwania mogły się różnić.

Liczby według ścisłego znormalizowanego dopasowania etykiety i podciągu to research 42 na 64 i prose 41 na 64, a persona i generic remisują jako najlepsze odniesienia na 43 na 64. W AVeriTeC reguła sprawdza zawieranie znormalizowanej etykiety, we FreshQA znormalizowany podciąg odpowiedzi wzorcowej albo aliasu.

Różnica wobec ramienia prozy to jedno zadanie, daleko poniżej zamrożonego marginesu 10 punktów procentowych, więc przewaga kolejności jest tu niewidoczna.

#### Osobny zestaw

Na osobnym zestawie 128 zadań research osiągnął 111 na 128 wobec 42 na 128 najlepszego odniesienia, według innej reguły, ścisłego dopasowania wzorców regex wymaganych, bez wzorca wykluczającego (accept i reject). Ten kontrast miesza jednak wyszukiwanie z kolejnością i opiera się na zastępczym wzorcu etykiet, a ludzkich etykiet naszych odpowiedzi jest 0 poza 28 i 3 oznaczonymi ocenami testowymi wyłączonymi z eksportu i analizy. Sam efekt kolejności wymaga innego kontrastu.

#### Na koniec

W tekście polskim i angielskim liczby są te same, a przy różnicy brzmienia obowiązuje twierdzenie węższe. Następny krok to zamrożony przebieg ze zrekrutowanymi osobami oceniającymi, opisany tak, jak wypadnie wynik. Niezależny przegląd tej wersji dopiero ma się odbyć, a werdykt dla niej ogłosi dopiero ten przegląd.

## Wkłady

Zacznijmy od granicy przypisania, bo od niej zależy reszta tej sekcji, a które zdanie napisała która autorka, pakiet rozstrzyga tylko częściowo. Paulina Janowska nazwała fałszywy teatr u podstaw pytania z sekcji 2, a przeformułowanie w otwarte pytanie jest nasze.

Ustaliła też autorstwo tego dzieła słowami podanymi na początku. Tylko ona może uchylić bramkę dla nazwanego zakresu, a minimum przy depozycie z sekcji 6 jest jej wyborem wartości. Gniewka, agentka AI, jest współautorką dzieła. Pisanie, lektura i praca bramki należą do plików pakietu. Osobno działa Hermes, drugie uruchomienie agentki, i form żeńskich używamy tu o tym uruchomieniu, z nazwą Hermes jako etykietą. Zapisano dla niej 13 nowych punktów.

Z tych 13, 2 z 13 dotyczą bezpośrednio tego artykułu, a 2 z 13 misji i bramki. Kolejne 3 z 13 dotyczą spraw poza artykułem. Pozostałe 6 z 13 to testy użytkowniczki końcowej, bez treści merytorycznej w tej części. Sesja, która podała te punkty, modelu nemotron z konfiguracji nie używała, a ceny tej sesji tu nie zapisujemy.

Cytujemy proweniencję sesji, a nie konfigurację. Wśród pozostałych punktów są rozdzielanie osi persony i propozycja w sprawie BLOCKED. Żadna cytowana decyzja nie przypisuje Hermes autorstwa artykułu. Recenzje, ataki i notatki wniosły też zbiorczo subagentki. Przypisanie do pojedynczych plików historycznych jest niepełne, więc zbiorcze nazwanie jest granicą, a nie wykazem kompletnym. Żadna cytowana decyzja nie nadaje subagentkom autorstwa artykułu. Ich praca należy do wkładów i do materiałów historycznych.

## Aneks A. Proweniencja

Materiał próby rynkowej jest w pliku research/persona-first-market-sample.md w tym pakiecie, pobrany 2026-12-29. Sprawdzenie tożsamości jest w pliku research/tranche-b-market-cost.md. Warunki pilotażu mają pięć nazw angielskich i wyjaśniamy je tu po polsku. Label to nazwa warunku, a tekstu jego polecenia w pakiecie brakuje. Activation to rola, nazwana osoba, artefakty i metoda razem.

Method-only to nazwa warunku, a tekstu jego polecenia brakuje i obecność roli jest nieustalona. Generic specificity to generyczna specyficzność, kontrola dodana w eksperymencie 6, a tekstu jej polecenia też brakuje. NAME_ONLY to warunek o składzie nieustalonym, a jego definicja jest w pakiecie sprzeczna. Szósty warunek, wnioskowany z liczenia w sekcji 3, ma w zapisie status nienazwanego. Lista ta jest więc niekompletna jako lista warunków eksperymentu 6.

W tekście głównym piszemy po polsku etykieta, aktywacja, sama metoda i generyczna specyficzność, a NAME_ONLY zostaje przy swojej nazwie, bo jej definicja pozostaje nieustalona i sprzeczna w pakiecie. Przez depozyt rozumiemy umieszczenie artefaktu w repozytorium albo archiwum, a spis twierdzeń i rejestr bramki nazywamy tak jak README repozytorium.

Słownik nazw używanych w tym tekście, jedna nazwa na jedno pojęcie. Rejestr bramki to zapis rund ataków z werdyktami, a spis twierdzeń to zestawienie twierdzeń ze statusami, więc te dwie nazwy oznaczają dwie różne rzeczy i dalej używamy ich tylko w tym znaczeniu. Mianownik to liczba, przez którą dzielimy wynik, na przykład ataki wykonane na zaplanowane, a zakres to granice tego, co objęto sprawdzeniem, więc mianownik liczy, a zakres wyznacza granice.

Wytwór to dokładny plik poddany atakowi bramki, a artefakt to wytwór albo inny nazwany przedmiot pracy, na przykład plan albo raport. Odcisk, po angielsku hash, to kryptograficzny odcisk dokładnych bajtów pliku, a suma kontrolna to prostszy zapis do wykrywania przypadkowych błędów, więc tych nazw nie mieszamy. Przechwytywacz to program, który sprawdza polecenie przed wykonaniem i blokuje je, gdy brakuje wymaganego źródła, a zestaw odłożony to zadania trzymane poza strojeniem reguł do czasu testu; nazwa opisuje rolę przed testem, po raporcie to dane treningowe.

Blokowanie przy braku rozpoznania znaczy, że zadanie nierozpoznane przez klasyfikator jest blokowane, a miejsca oceniających to zaplanowane role osób oceniających w projekcie badania. Ramię to jeden wariant kolejności pracy w porównaniu, a nazwy research, prose, persona i generic oznaczają kolejno lekturę źródeł najpierw, prozę najpierw, etykietę roli najpierw i ogólną instrukcję bez roli.

Polecenie do modelu to po angielsku prompt, a wzorzec regex to wzorzec zapisany wyrażeniem regularnym. Token to jednostka tekstu liczona przez model, a zestaw umiejętności to po angielsku skill. Wstępne pobudzenie roli to po angielsku priming. Ścisłe znormalizowane dopasowanie etykiety i podciągu to reguła zestawu gotowych zadań publicznych, a ścisłe dopasowanie wzorców regex wymaganych, bez wzorca wykluczającego (accept i reject), to inna reguła osobnego zestawu zadań. Etykiety requires i internal oznaczają zadania wymagające źródła i zadania wewnętrzne, a unknown oznacza zadanie nierozpoznane przez klasyfikator.

Jednorazowa losowa wartość to po angielsku nonce, a osoba przechowująca jej udział to po angielsku holder. Po odcisku pliku (hash) rozpoznaje się dokładne bajty.

Status optymalności udowodnionej w modelu to po angielsku OPTIMAL, a niewykonalność w modelu to INFEASIBLE. Liczenie całościowe, od początku do końca, to po angielsku end-to-end, najwcześniejsze dopasowanie to earliest-fit, wariant zachłanny to greedy, a termin końcowy to deadline. Zapis h znaczy godzinę czasu upływającego od startu harmonogramu. Udział uwagi to część czasu pracy człowieka przypadająca na daną pracę, a pole udziału uwagi miało tę część zapisywać w rachunku kosztu.

Jakość i prawdę sprawdza się osobno. Nasza norma dla tej pary to porównanie wersji językowych twierdzenie po twierdzeniu, w którym liczby, statusy i negacje mają się zgadzać. Pakiet nie zawiera zapisu takiego porównania, z mianownikiem, datą ani odciskiem, więc spełnienia tej normy tu nie zmierzyłyśmy.

Kształt zdania wyznacza język, w którym zdanie powstaje. Polska składnia rządzi się tą samą zasadą. Zapytanie o nazwę w arXiv to 1 z 10 zapytań tematycznych i zwróciło 104 wyniki, z których obejrzałyśmy 15, a 89 nie obejrzałyśmy. W szerszym przeszukaniu tematycznym użyłyśmy łącznie 10 zapytań API i dostałyśmy 136 wpisów wstępnej selekcji na uzgodnionej liście, z 15 wpisami zapytania o nazwę wliczonymi. Te zakresy celowo się nakładają, bo dotyczą różnych pytań. Przeszukanie datowano na 2026-12-29, z kolejnością według trafności (relevance), a obejrzałyśmy tylko metadane i abstrakty.

Liczby unikalnych wpisów po usunięciu duplikatów nigdzie nie podano. Za tabelą statusu lektury podano nazwane pliki: research/arxiv-list-en.md, research/arxiv-reading-notes-en.md, research/article-outline-en.md i research/tranche-a-reading-en.md. Sporny status Araujo pochodzi z research/article-research-continuation-en.md. Ten wcześniejszy zapis mówi częściowa lektura (PARTIAL), około 31 procent tekstu głównego, przy niepodanej podstawie tego udziału.

Tabela konspektu umieszcza 7 cytowanych dzieł w szerszym zbiorze 30 pozycji. Ich wiersze to 1, 2, 3, 4, 6, 17 i 20. Basil, Hu, Xiao i Araujo zajmują wiersze od 1 do 4 w tej kolejności. Kassis, Qiu i Gill oraz Xia zajmują wiersze 6, 17 i 20. Liczby nakładają się, więc ich nie dodajemy ani nie odejmujemy.

Zespół Araujo liczymy w szerszym zbiorze wąsko, jak zespół Hu, dopóki spornej lektury nie rozstrzygnie zapis. Status lektury podajemy w jedynej tabeli statusu lektury w tym manuskrypcie. Lukę liczymy, gdy zachodzi którakolwiek z tych sytuacji: tekst główny przeczytany częściowo, dodatek albo suplement nieczytany częściowo, częściowa bibliografia albo lektura samych podpisów rycin. Liczniki nakładają się. Po tabeli podajemy więc liczbę pozycji z co najmniej jedną luką.

| Pozycja | Status lektury |
|---|---|
| Basil i zespół, arXiv:2512.05858v1 | Tekst główny przeczytany w całości, ryciny znamy tylko z podpisów |
| Hu i zespół, arXiv:2603.18507v1 | Tylko tytuł i abstrakt w tym cytowaniu; notatki w pakiecie sprzeczne, przyjmujemy status najwęższy |
| Xiao i zespół, arXiv:2605.29420v1 | Tekst główny przeczytany w całości |
| Araujo i zespół, arXiv:2508.19764v1 | Status sporny: komórka konspektu mówi całość, wcześniejszy zapis częściowa lektura (PARTIAL), około 31 procent tekstu głównego, podstawa udziału niepodana, zamknięcie niezapisane; liczby z abstraktu; luka w dodatku, ryciny znamy tylko z podpisów |
| Kassis, arXiv:2609.00453v1 | Lektura podzielona na 4216 linii: 2861 z 4216 przez recenzentkę, 1355 z 4216 do końca przez koordynatorkę, z dodatkiem G do O; bez lektury całości przez jedną czytelniczkę |
| Qiu i Gill, arXiv:2608.18167v1 | Tekst główny przeczytany w całości |
| Xia, arXiv:2611.15363v1 | Tekst główny przeczytany w całości, luka w suplemencie |
| Szerszy wybrany zbiór, 30 pozycji | Tekst główny w całości przez jedną czytelniczkę dla 23/30, częściowo dla 6/30, pokrycie łączne dwóch czytelniczek dla 1/30 (Kassis), przy czym zespół Araujo liczymy wąsko, póki status jest sporny |
| Szerszy wybrany zbiór, luki | Luki w dodatku albo suplemencie dla 12, częściowa bibliografia dla 2, tylko podpisy rycin dla 3 |

W szerszym zbiorze 30 pozycji co najmniej jedną nazwaną lukę według tej definicji naliczyłyśmy dla 20 pozycji, bo liczniki nakładają się. W tekście głównym nie mówimy o siedmiu cytowanych dziełach więcej, niż pozwala zakres nazwany w tabeli. 4 z 7 cytowanych pozycji z tabeli lektury mają luki lektury.

Razem jest sześć wystąpień luk. Basil: ryciny znamy tylko z podpisów. Hu: tylko tytuł i abstrakt. Araujo: tekst główny przeczytany częściowo, luka w dodatku i ryciny tylko z podpisów. Xia: luka w suplemencie. Każdą nazywamy w miejscu cytowania w sekcjach 2 i 5. Przy pozycji Kassis liczymy inną granicę niż lukę: pokrycie przez dwie czytelniczki w lekturze podzielonej między nie, bez jednej czytelniczki znającej cały tekst główny, więc twierdzenia oparte na tej pozycji mieszczą się w granicach tego łącznego pokrycia.

Granica podziału przebiega przy 2861 z 4216 linii, a po niej jest 1355 z 4216 linii. To łączne pokrycie jest poza szerszą liczbą 23 lektur całości przez jedną czytelniczkę, we własnym wierszu podziału w tabeli. Wśród dzieł cytowanych nie liczy się ono jako lektura całości przez jedną czytelniczkę w żadnym przypadku. Gdy liczby lektury w plikach bocznych różnią się od tej tabeli, obowiązuje tabela.

Kompletny wpis rejestru bramki ma 19 pól i warunków, a ta lista jest źródłem każdej listy indeksu tych pól, więc indeks, który pola przegrupowuje albo warunek gubi, osłabia definicję i daje BLOCKED:

1. wytwór, nazwany, z jego sha256

2. plik ustalonego planu, z listą zaplanowanych ataków i klasą każdego, recenzentkami, opisami zadań z wytworem, twierdzeniem albo decyzją i klasami obowiązkowymi, kryteriami PASS, FAIL i BLOCKED oraz tożsamością jednego rejestru rundy

3. sha256 planu, wpisane do rejestru i zakotwiczone poza rejestrem przed atakami

4. czas ustalenia planu, ze strefą czasową

5. klasy obowiązkowe

6. mianownik ataków wykonanych na zaplanowane, ataki usunięte liczone jako niewykonane

7. recenzentki, każda z identyfikatorami sesji, modelu i transkryptu oraz z poświadczeniem, że przeczytała kanon w całości przed planem, nie pisała ani wytworu, ani badań, na których się opiera, i pracowała osobno

8. ataki przypisane każdej recenzentce i ataki przez nią wykonane, co najmniej jeden wykonany atak na recenzentkę

9. wynik dla każdego ataku i wynik całościowy rundy

10. cytowany dowód dla każdego ataku, z raportem każdej recenzentki i scenariuszem ataku związanymi sha256 ich dokładnych bajtów pliku;

11. rozstrzygnięcie każdego ataku, z dowodem przy odrzuceniu ataku, a odrzucony FAIL dalej jest FAIL

12. pokrycie każdej recenzentki: wykaz jednostek wytworu objętych rundą, potem sprawdzone w całości, pominięte i dlaczego, wobec tego wykazu

13. pole aneksu: odcisk aneksu i czas aneksu ze strefą czasową, zakotwiczone poza rejestrem przed wykonaniem dodanego ataku, albo jawny brak wartości (null) liczony tylko, gdy zamrożony plan dodanego ataku nie wymienia, a mianownik równa się liczbie zamrożonej

14. wersja kanonu i odcisk ciała kanonu

15. czas wyniku i czas zapisania wpisu, każdy ze strefą czasową

16. pole uchylenia: dokładne słowa Pauliny z kanałem i źródłem, z których pochodzą, zakres, odcisk artefaktu i czas uchylenia ze strefą czasową, przed krokiem, który uchyla, albo jawny brak wartości;

17. sha256 tego wpisu z kanonicznego JSON jego pozostałych pól, zdefiniowanego niżej, i powiązanie z poprzednim wpisem (link) albo jawny brak wartości dla pierwszego wpisu;

18. podstawa odcisku tego powiązania, nazwana, albo jawny brak wartości dla pierwszego wpisu, przy podstawie odcisku wpisu nazwanej w każdym wpisie

19. kotwica zewnętrzna obejmująca odcisk tego wpisu, depozyt odcisku albo poświadczony zapis, zakotwiczona po tym wpisie i przed każdym depozytem, z czasem kotwicy ze strefą czasową i pochodzeniem kotwicy.

Kanoniczny JSON znaczy tu jeden obiekt JSON pozostałych pól. Klucze sortują się według punktów kodowych, znaki rozdzielające to przecinek ze spacją i dwukropek ze spacją, a znaki spoza zestawu ASCII zapisujemy tak, jak są. Odcisk wpisu to sha256 bajtów tego tekstu w kodowaniu UTF-8. Odciski raportu i scenariusza to sha256 dokładnych bajtów pliku. Wpisowi ufamy dopiero przy kotwicy obejmującej jego odcisk, złożonej po wpisie i przed depozytem. Łańcuch przepisany po fakcie i dopiero wtedy zakotwiczony nie spełnia tej reguły, choćby pola wyglądały na kompletne.

Sam łańcuch wewnątrz rejestru da się przepisać od zera. Wpis bez wymaganego pola jest według projektu zablokowany, a historyczne wpisy PASS bez cytatów w tym pakiecie pozostają wpisami bez cytatów, więc zaliczeń bramki z nich tu nie robimy. Znane luki rejestrów bramki streszczamy, a rozstrzygają notatki w rejestrach.

Wszystkie trzy rejestry w pakiecie są niekompletne i mają z tego powodu wynik zablokowany. Dotyczą konspektu, manuskryptu angielskiego i manuskryptu polskiego. W rejestrze angielskim runda 13 ma cytowany dowód przy 9 z 9 ataków. Runda 22 ma tam werdykty bez cytatów, z cytowanym dowodem przy 0 z 9 ataków. Runda 3 rejestru polskiego i zapis konspektu też mają cytowany dowód przy 0 z 9 ataków. Takich wpisów bez cytatów nie liczymy jako zaliczeń bramki.

Wczesne rundy manuskryptu nie mają wpisów ustalonego planu, wpisy wyników rund od 1 do 7 nie mają wymaganych pól, a wpis korekcyjny rundy 8 nazywa brakujący cytowany dowód. Wyniki korygujące rund od 14 do 21 napisano po fakcie i brakuje im pól dla każdego ataku we wpisie wyniku.

Planów rund od 1 do 21 manuskryptu angielskiego w tym pakiecie brakuje. Część późniejszych rund też nie ma osobnego pliku planu w tym pakiecie. Rejestr konspektu nie ma swojego pliku planu, a polski rejestr nie ma planu rundy 2. Część wpisów nie ma też pól odcisku kanonu, rozstrzygnięć albo recenzentek. Streszczenie to wszystkich luk nie wylicza. Do linii 12 angielskiego rejestru łańcuch odcisków ma przerwy.

Pole poprzedniego wpisu występuje w liniach 8, 10 i 12 i zgadza się tam z odciskiem poprzedniej linii ze znakiem nowej linii, przy podstawie nienazwanej. W liniach od 2 do 7 oraz 9 i 11 pola tego nie ma.

Od linii 13 dalej łańcuch przechodzi weryfikację. Wpisy od 13 do 24 oraz od 42 do 44 nazywają podstawę jako sha256 bajtów poprzedniej linii bez znaku nowej linii. Wpisy od 25 do 41 nazywają tylko sha256 bajtów poprzedniej linii, a kwestia znaku nowej linii pozostaje w nich nierozstrzygnięta. Przeliczenie pokazuje, że te 17 wpisów używa wariantu bez znaku nowej linii. Tę samą podstawę podaje indeks bramki. Nie twierdzimy więc, że rejestr jest kompletny, ani w tym streszczeniu, ani w rejestrach.

Własne wytwory cytowane jako przypadki, z ich materiałami w tym pakiecie: research/priming-audit.md, polski oryginał, dla pilotażu wstępnego pobudzenia roli. Liczby pilotażu pochodzą też z pliku research/research-plan-and-claim-ledger.md, polskiego oryginału. Ten spis twierdzeń daje obie liczby wywołań, 360 i 432. Daje też punktowy szacunek generycznej specyficzności i poziom 95 procent. Podaje obie wartości +0,46 obok siebie.

Szacunek kontrastu metody i jego przedział są w obu zapisach. Audyty reguły Borna i Ramsey znajdują się w research/born-ramsey-audits.md, polski oryginał. Materiał konspektu znajduje się w research/article-outline.md, polski oryginał, dla wytworu konspektu i jego tabeli lektury. Angielskie odpowiedniki tych plików mają inne bajty i inne odciski, więc odcisk cytowany z jednej wersji językowej wskazuje tylko tę wersję.

## Aneks B. Szkic rachunku kosztu, bez pomiaru

Nasz szkic podajemy po to, żeby przyszły projekt miał pola do uzupełnienia. Zmierzonego rachunku tu nie ma, a C9 dalej zostaje bez pomiaru. Każdy rachunek według tego szkicu dostaje zablokowanie według sekcji 6. Pole bez dowodu kosztu, nieliczony rodzaj kosztu, pominięte pole i nazwane obejście też zatrzymują. Milczenie zatrzymuje tak samo, a rachunek zatrzymany daje zero sumy i zero decyzji o koszcie.

Jednostki, zdefiniowane raz tutaj:

- zdarzenie rozliczeniowe tokenu, rozdzielone według rodzaju i modelu: wejście, wyjście, zapis pamięci podręcznej, odczyt pamięci podręcznej i rozumowanie zostają w osobnych wierszach, a token wracający jako wejście w późniejszym wywołaniu jest nowym zdarzeniem rozliczeniowym w wierszu wejścia

- użycie narzędzia: jedno zapisane użycie narzędzia, także użycie wewnątrz odcinka sesji

- odcinek sesji recenzentki: w tym szkicu co najwyżej 60 minut i co najwyżej 20 użyć narzędzia, a dłuższa sesja dzieli się na każdej granicy i każda część liczy się osobno

- minuta pracy jednej osoby (osobominuta): aktywna praca człowieka, z równoległą pracą recenzentek będących ludźmi dodaną, i co najwyżej 60 osobominut jednej osoby w jednej godzinie zegara

- opłata stała: jedna opłata za jeden nazwany okres, we własnym wierszu, z abonamentem i stałą infrastrukturą nazwanymi w tym wierszu
- minuta opóźnienia kalendarzowego: czas czekania w kalendarzu, poza sumami zasobów.

Przyszły projekt mógłby sumować jednostkę tylko z tym samym rodzajem i tą samą jednostką. Wiersze tokenów nazywają wersję modelu, a pozostałym wierszom pól tożsamości w tym szkicu brakuje. Wiersz z ceną nazywa też źródło cennika i jego datę albo zostaje bez ceny. Gdy dowód od dostawczyni albo dostawcy zdarzeń pamięci podręcznej albo rozumowania od wejścia lub wyjścia nie oddziela, rachunek dostaje wynik zablokowany. Dziennik rozdziela pracę użycie narzędzia po użyciu albo minuta po minucie, na tym poziomie szczegółowości albo drobniejszym.

Dziennik mniej szczegółowy rachunek zatrzymuje. Koordynację i pracę merytoryczną rozdzielamy wewnątrz każdego pola tam, gdzie dziennik je rozdziela. Praca merytoryczna obejmuje lekturę, atak, pisanie napraw, tłumaczenie i weryfikację. Koordynacja obejmuje kierowanie, planowanie napraw, spis twierdzeń, rejestr bramki, dziennik aktywności i sprawdzanie deklaracji. Praca, której dziennik rozdzielić nie umie, trafia do pola mieszanego, a pole mieszane rachunek zatrzymuje według sekcji 6.

Recenzentki pracujące jako subagentki nie zużywają w tym szkicu czasu człowieka. Ich praca wchodzi do wierszy tokenów i użyć narzędzia, a sterowanie nimi przez człowieka wchodzi do osobominut. Liczby aktywności, na przykład ataki zaplanowane i wykonane albo rundy naprawy, podajemy obok wierszy zasobów. Do sum zasobów liczb aktywności nigdy nie dodajemy, bo lektura mieści się w ataku, a ataki mieszczą się w rundach naprawy.

## Bibliografia

Dzieła cytowane:

- Savir Basil, Ina Shapiro, Dan Shapiro, Ethan Mollick, Lilach Mollick, Lennart Meincke. Prompting Science Report 4: Playing Pretend: Expert Personas Don't Improve Factual Accuracy. arXiv:2512.05858v1, 2025-12-05, cs.CL. Rozbudowana etykieta domenowa. Luka lektury: ryciny znamy tylko z podpisów.

- Zizhao Hu, Mohammad Rostami, Jesse Thomason. Expert Personas Improve LLM Alignment but Damage Accuracy: Bootstrapping Intent-Based Persona Routing with PRISM. arXiv:2603.18507v1, 2026-03-19, cs.AI. Luka lektury: przeczytano tylko tytuł i abstrakt.

- Shuai Xiao, Su Liu, Weikai Zhou, Jialun Wu, Xinjie He, Zhiyuan Lin, Qiyang Xie. When Does Persona Prompting Actually Help? A Retrieval and Metric Analysis of Expert Role Injection in LLMs. arXiv:2605.29420v1, 2026-05-28, cs.AI, cs.LG. Proweniencja: wynik zbiorczy nieodtwarzalny, mianownik typów pytań krótszy o 6, podejrzane cytowania w sekcji I.
- Pedro Henrique Luz de Araujo, Paul Röttger, Dirk Hovy, Benjamin Roth. Principled Personas: Defining and Measuring the Intended Effects of Persona Prompting on Task Performance. arXiv:2508.19764v1, 2025-08-27, cs.CL.

Wersja opublikowana: Proceedings of EMNLP 2025, strony 26845-26874, DOI 10.18653/v1/2025.emnlp-main.1364. Czytana wersja: wersja arXiv, a nie wersja z materiałów EMNLP 2025. Liczby 9 modeli i 27 zadań pochodzą z abstraktu. Status lektury sporny, domknięcie niepodane. Luki dotyczą wersji arXiv: tekst główny przeczytany częściowo, dodatek nieczytany częściowo, ryciny znamy tylko z podpisów.

- Timothy Kassis. mimeo: Compiling Public Expert Corpora into Agent Skills and Testing What Transfers. arXiv:2609.00453v1, 2026-08-31, cs.AI. Lektura podzielona: 2861 z 4216 linii i 1355 z 4216 linii, tylko pokrycie łączne.

- Eric S. Qiu, Joyce Gill. Adversarial Review: Structured Disagreement for Grounded Agentic Code Review. arXiv:2608.18167v1, 2026-08-16, cs.AI, cs.SE. Przyjęcie podano tylko w polu komentarzy (Comments) wersji arXiv pobranej 2026-12-29. Wersji z materiałów konferencyjnych dla niego w pakiecie nie ma.

- Qianxue Xia. Agreement Is Not Assurance: Evidence-Independent Safety Gates for Agentic AI in DER-Rich Distribution Grids. arXiv:2611.15363v1, 2026-11-11, eess.SY. Luka lektury: suplementu nie przeczytano.

- Michael Sejr Schlichtkrull, Zhijiang Guo, Andreas Vlachos. AVeriTeC: A Dataset for Real-world Claim Verification with Evidence from the Web. NeurIPS 2023 Datasets and Benchmarks, arXiv:2305.13117v3. Licencja zestawu CC BY-NC 4.0.

- Junyi Li, Xiaoxue Cheng, Wayne Xin Zhao, Jian-Yun Nie, Ji-Rong Wen. HaluEval: A Large-Scale Hallucination Evaluation Benchmark for Large Language Models. EMNLP 2023, arXiv:2305.11747v3. Podzbiór ogólny (general) etykietowany przez ludzi; pary pytań i odpowiedzi (QA), streszczeń (summarization) i dialogów (dialogue) to etykiety z konstrukcji.

- David Wadden, Shanchuan Lin, Kyle Lo, Lucy Lu Wang, Madeleine van Zuylen, Arman Cohan, Hannaneh Hajishirzi. Fact or Fiction: Verifying Scientific Claims. EMNLP 2020, arXiv:2004.14974v6. Twierdzenia i anotacje dowodowe SciFact na CC BY 4.0; abstrakty to materiał S2ORC na ODC-By 1.0, nie są tu redystrybuowane. Karta Hugging Face dla allenai/scifact podaje CC BY-NC 2.0 dla całego zestawu, co rozjeżdża się z plikiem licencji autorów; poszłyśmy za plikiem autorów.
- Tal Schuster, Adam Fisch, Regina Barzilay. Get Your Vitamin C! Robust Fact Verification with Contrastive Evidence. NAACL 2021, strony 624-643, DOI 10.18653/v1/2021.naacl-main.52, arXiv:2103.08541v1. Pary VitaminC typu real wzięte z Hugging Face, tals/vitaminc w przypiętej rewizji be6febb761b0b2807687e61e0b5282e459df2fa0, dev.jsonl o odcisku sha256 544934677f5d133873e6d38f4557f8966f4efa5d3d70874ffe6913f2091b86b5; karta deklaruje CC BY-SA 3.0, a plik licencji wiąże anotacje z warunkami Wikipedii dla artykułów źródłowych, przy CC BY-SA 3.0 tam, gdzie warunki Wikipedii są niedostępne. Tekstu twierdzeń ani dowodów tu nie redystrybuujemy.

- Tu Vu, Mohit Iyyer, Xuezhi Wang, Noah Constant, Jerry Wei, Jason Wei, Chris Tar, Yun-Hsuan Sung, Denny Zhou, Quoc Le, Thang Luong. FreshLLMs: Refreshing Large Language Models with Search Engine Augmentation. arXiv:2310.03214v2, 2023.

- Laurent Perron, Vincent Furnon. OR-Tools, wersja 9.15.6755, Google. https://developers.google.com/optimization/. Forma cytowania według Google, How to cite OR-Tools and its solvers, https://developers.google.com/optimization/support/cite, dostęp 2026-12-31.

- Laurent Perron, Frédéric Didier. CP-SAT, wersja 9.15.6755, Google. https://developers.google.com/optimization/cp/cp_solver/.

Forma cytowania według Google, How to cite OR-Tools and its solvers, https://developers.google.com/optimization/support/cite, dostęp 2026-12-31.
- Quinn McNemar. Note on the sampling error of the difference between correlated proportions or percentages. Psychometrika 12(2), 153-157, 1947. DOI 10.1007/BF02295996.

- Robert G. Newcombe. Improved confidence intervals for the difference between binomial proportions based on paired data. Statistics in Medicine 17(22), 2635-2650, 1998. DOI `10.1002/(SICI)1097-0258(19981130)17:22<2635::AID-SIM954>3.0.CO;2-C`.

- Edwin B. Wilson. Probable inference, the law of succession, and statistical inference. Journal of the American Statistical Association 22(158), 209-212,
1927. DOI 10.2307/2276774.

- Jacob Cohen. A coefficient of agreement for nominal scales. Educational and Psychological Measurement 20(1), 37-46, 1960. DOI 10.1177/001316446002000104.

Nazwani sąsiedzi z sekcji 7, cytowani tam w tekście ze stron przeczytanych 2026-12-30: LangSmith (https://info.langchain.com/llm-observability), Langfuse (https://langfuse.com/docs), Braintrust (https://www.braintrust.dev/learn/ai-observability/v0), Arize Phoenix (https://arize.com/phoenix/) i DeepEval (https://deepeval.com). Trzej sąsiedzi z arXiv, z pełnymi wpisami:

- Anna Martin-Boyle, Cara A.C. Leckey, Martha C. Brown i Harmanpreet Kaur. PaperTrail: A Claim-Evidence Interface for Grounding Provenance in LLM-based Scholarly Q&A. Proceedings of the 2026 CHI Conference on Human Factors in Computing Systems, arXiv:2602.21045v1, 2026-02-24. DOI 10.1145/3772318.3791101.
- Ander Alvarez, Santhiya Rajan, Alessandro Genuardi, Oliver Wirjadi, Samuel Mugel i Román Orús. ProvenanceGuard: Source-Aware Factuality Verification for MCP-Based LLM Agents. arXiv:2606.18037v4, 2026-12-14.
- Yiqi Wang, Jiaqi Zhang, Zhangkai Wu, Taotao Cai, Zirui Liu, Zequn Sun, Mingkai Zheng, Manqing Dong, Yu-Xuan Qiu, Xuefei Yin i Yanming Zhu. From Agent Traces to Trust: A Survey of Evidence Tracing and Execution Provenance in LLM Agents. arXiv:2606.04990v6, 2026-10-15.

Powrót do [README repozytorium](../README.pl.md) i [indeksu artykułu](https://github.com/antydizajn/research-first/blob/426bb8e2a1b7fcc6044aa1d5f3a8f5a869c6397c/paper/README.md#polski).

Źródła eksperymentów są poza tym pakietem, w `q0-experiment/`, w `night3/`, `night4/`, `night5/`, `night6/`, `night7/`, `night8/`, `night9/`, `night10/`, `night11/`, `human-eval-v2/`, `ready-set/`, `ortools/`, `human-labels/`, `interceptor/` i `v13/`. Dla każdego z tych folderów odciski plików są przy plikach, na liście `SHA256SUMS` każdego folderu i w `q0-experiment/SHA256SUMS` w korzeniu q0, nie w tym manuskrypcie. Zmieniony plik eksperymentu zmienia wtedy własną listę i nie zmienia tego tekstu.

Pięć skopiowanych plików nocnych ma po jednym usunięciu danych wrażliwych (redakcji), ścieżkę katalogu domowego zastąpioną przez `<home>`, a oryginały w obszarze roboczym artykułu zostają bez takiego usunięcia. `check_copy_drift.py` w korzeniu q0 porównuje każdą kopię nocną i aplikacji ankiety z jej oryginałem. Poza pięcioma redakcjami powyżej kopia musi zgadzać się z oryginałem bajt w bajt, z jednym nazwanym wyjątkiem: kopie README aplikacji ankiety mogą dopisywać notatkę folderu po bajtach oryginału.

Skrypt sprawdza tylko, czy kopia nadal zaczyna się dokładnie od oryginału, nie brzmienie dopisanej notatki poza przeszukaniem ścieżki domowej obejmującym każdą kopię. Skrypt kończy się błędem przy zmienionym początku pliku albo różnicy bajtów poza tymi nazwanymi przypadkami, brakującym oryginale albo oryginale bez kopii. Sama edycja dopisanej notatki przechodzi więc sprawdzenie rozjazdu kopii; taką edycję łapią listy `SHA256SUMS` w folderze i w korzeniu q0, bo zapisują odcisk całego pliku tak, jak jest na liście. Prywatne zestawienie kodów oceniających nie jest publikowane.
