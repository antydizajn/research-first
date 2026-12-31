# Research-first: dowód przed twierdzeniem

Autorki: Paulina Janowska i Gniewka.

Wersja angielska: [manuscript.md](manuscript.md).

Zasada językowa tej pary: obie wersje ważą tyle samo. Różnica między tekstem
polskim a angielskim jest naszą wadą do naprawy. Do czasu naprawy obowiązuje
węższe twierdzenie.

Ujawnienie AI: Gniewka jest agentką AI i współautorką tego dzieła. Paulina
Janowska ustaliła autorstwo tego dzieła 2026-12-29 o 19:06 CET, słowami
„Paulina i Gniewka razem”, a decyzja dotyczy tylko tego dzieła.

## Streszczenie

Scenę wymyśliłyśmy. Jutro właścicielka otwiera firmę. Tego dnia sprzedaje kurs za 349 złotych gabinetom fizjoterapii. Jej polecenie dla agentki brzmi: jesteś
specjalistką od marketingu, przygotuj kampanię. Polecenie milczy o klientce,
cenie i budżecie. Wiosną sprzedawała małym gabinetom kurs za 249 złotych. Tamta
kampania wydała 4000 złotych i przyniosła 31 zamówień. Zatrzymała ją, gdy jedno
zamówienie kosztowało ponad 129 złotych. Teraz ma 6000 złotych na trzy dni. Jej
zasada jest prosta: kampanię kończy, gdy zamówienie kosztuje ponad 80 złotych.
Płynna odpowiedź nadal może wymyślić inną klientkę, cenę i budżet z samej
etykiety. Scena służy nam do postawienia pytania. Niczego nie dowodzi.

Alternatywę nazywamy research-first. Naszym celem jest przeczytać tekst główny
źródeł pierwotnych, zanim oprzemy na nich główne twierdzenie. Nazywamy luki tam,
gdzie lektura nie doszła do całości. Naszym celem jest też podać, co jest jedną
obserwacją, jaki zakres niepewności ma liczba i jaki zestaw porównań ją
poprzedza, zanim oprzemy na niej argument. Liczbom opisowym w tym artykule brakuje jeszcze takiego zestawu. Liczbom analogii z sekcji 5 też go brakuje. Tę normę niesie krok 4 z sekcji 1. Twierdzenia C1 do C12
są w sekcji 8, każde ze statusem. Sekcja 5 zawiera propozycje projektowe spoza
tego rejestru. Liczby wyników analogii w sekcji 5 należą do analogii, z których pochodzą.
Nasza norma przedziału 95 procent pochodzi z kroku 4 w sekcji 1. Od zespołu Hu bierzemy tylko tytuł i abstrakt oraz
kierunek podany w abstrakcie. Zespół Araujo daje nam dwie liczby z abstraktu, 9
modeli i 27 zadań. Status jego lektury jest sporny. Aneks A wylicza luki
lektury: 4 z 7 cytowanych pozycji z tabeli lektury ma luki, razem sześć wystąpień luk, a tekst
Kassis podzieliły między siebie dwie czytelniczki.

Zespół Basila testował rozbudowaną etykietę ekspercką na trudnych pytaniach
faktycznych. Autorzy i autorki nazywają ten zysk nierzetelnym w całej siatce modeli, zbiorów i warunków. Tylko w tym sensie piszemy dalej o zysku nierzetelnym. Jednostką wnioskowania jest w tym materiale pytanie, czyli jedna obserwacja. Twierdzenie o
modelach wymagałoby jednostki na poziomie modelu albo analizy na tym poziomie.
Materiał przemilcza rodzinę porównań dla tej siatki. Wyjątki w siatce widać.
Test rozbudowanej etykiety, zbliżony tylko do pytania o sam tytuł, nie podaje w
przeczytanym materiale marginesu równoważności, czyli granicy uznania dwóch
wyników za równe, ani analizy mocy, czyli sprawdzenia, czy test mógłby wykryć
zysk o nazwanej wielkości. Wykluczony zysk ma więc w naszym odczytaniu granicę
nieustaloną. PRISM, czytany z tytułu i abstraktu, podaje poprawę alignmentu,
czyli dostosowania modelu do instrukcji i norm, oraz gorszą trafność.
Przeczytany materiał pomija etykiety warunków. Kierunek bierzemy więc ze źródła,
a potwierdzenie wymaga przeczytania całości materiału. Zespół Xiao podaje pary
średnich, a wartościom z tych par nie przypisano w przeczytanym materiale
warunków. Przeczytany materiał milczy też o zakresie skali ocen. Kierunku różnicy więc tu nie ustalamy. Zebranie publicznego korpusu nazwanej osoby w jeden plik instrukcji dla agentki nie dało rozstrzygnięcia. Nasz pilotaż primingu, czyli ustawiania kontekstu z
wyprzedzeniem, jest eksploracyjny. W języku naszej bramki FAIL znaczy werdykt niezaliczony, a PASS zaliczony. Jego audyt dał FAIL. Dane i kod pilotażu
zostają poza pakietem. Żaden pokazany kontrast nie dosięga naszego pełnego
wymogu pomiaru dla odczytania konfirmacyjnego. Trzy wstrzymania nastąpiły po audytach z werdyktem FAIL w naszych plikach. Wstrzymano depozyt pilotażu, zgłoszenie, publikację i promocję born-rule oraz nowy depozyt, publikację i promocję Ramsey. Zapisanych
werdyktów na te 3 przypadki jest zero według kanonu 1.2.0. Nie wiemy, ile razy do takiego wstrzymania
mogło dojść. Skuteczność bramki zostaje niezmierzona. Koszt też zostaje niezmierzony. W materiale, który przeczytałyśmy z 7 cytowanych prac z tabeli lektury, nikt
nie porównuje obu kolejności bezpośrednio pod względem trafności treści. Zespół
Hu uwzględniamy w tym zakresie na podstawie samego tytułu i abstraktu, a zespół
Araujo uwzględniamy w nim przy spornym statusie lektury. Sekcja 11 raportuje to porównanie na gotowych publicznych zestawach, przy równym retrieval i bez mierzalnej przewagi kolejności w tej próbce.

Późniejsze sprawdzenia znowu zawęziły twierdzenia. Dwie ślepe osoby etykietujące z tego samego modelu zgodziły się ze sobą w 24 na 24 pary twierdzenia i fragmentu. Każda z nich zgodziła się z etykietami autorskimi w 22 na 24 pary. Różnice to G01 i G10, a obie osoby oznaczyły obie pary jako niepewne. Żadna ludzka osoba etykietująca ani ludzka rozjemczyni nie rozstrzygnęła G01 ani G10, więc etykiety autorskie zostają tam sporne. Program oceniający sprawdzony wobec wspólnych etykiet osób etykietujących trafił 20 na 24 pary i dał 4 fałszywe alarmy. Nocny pilotaż na 16 świeżych zadaniach z 2026 roku postawił najlepszy punkt odniesienia bez wyszukiwania źródeł na 0,5781 w rubryce 4 sprawdzeń, poniżej bramki sufitu 0,85, a ramię z wyszukiwaniem odpowiedziało na pytany fakt docelowy w 16 z 16 zadań przy rachunku 83 wywołań narzędzi, przy wzorcu zastępczym, 0 ludzkich osób etykietujących i bez wspólnej miary między średnią punktu odniesienia a rachunkiem research. Zestaw główny 128 zadań dał potem ścisłe według regex 111 na 128 dla research wobec 42 na 128 najlepszego punktu odniesienia, przy audycie semantycznym znajdującym wszystkie 17 porażek regex research poprawne, kosztem 275 samo-raportowanych wywołań narzędzi, wzorzec zastępczy, 0 ludzkich osób etykietujących, audyt wszystkich 17 porażek research, 64 ze 111 sukcesów research audytowanych w dwóch próbkach z 0 fałszywych sukcesów w audytowanych 64, 68 ze 119 sukcesów punktów odniesienia audytowanych z 65 prawdziwymi i 3 granicznymi oraz 144 na 265 porażek punktów odniesienia audytowanych w dwóch próbkach z 10 fałszywymi porażkami, 11 granicznymi i 123 błędnymi, jedna rodzina modelu, 18 na 128 rekordów wzorca niepierwotnych, skażone zakresy rerunowane research 48, persona 48, generyczny 16 i proza 0, model Muse Spark, bez twierdzenia poprawionego 128 na 128. Piąte, czynnikowe sprawdzenie na 32 świeżych zadaniach z 2026 roku dało potem RR 32 na 32 i PR 32 na 32 wobec R0 0 na 32 i P0 0 na 32 przez abstynencję, więc kolejność wewnątrz retrieval wyniosła 0,00 punktu procentowego i nie przeszła falsyfikatora 10 pp zadeklarowanego w protokole, a kontrast retrieval 100,00 pp łączy dostęp z abstynencją przy suficie. Ten protokół nie ma kotwicy zewnętrznej, zapieczętowanie gold i wykonanie kolejności opierają się na zapisach koordynatorki bez logu dostępu i identyfikatorów sesji, czas jest niezmierzony, a tokeny to tylko estymata pola odpowiedzi. Zadania kalibracyjne z pakietami źródeł uderzyły w sufit. Cztery ramiona zdobyły 40 na 40 w pierwszej puli, a jedyne ramię uruchomione na drugiej puli też zdobyło 40 na 40. Odrzuciłyśmy te pule do porównania, bo sufit niczego nie rozdziela. Istnieje szesnaście briefów trudniejszego testu prawdziwych badań i ślepa rubryka oceniania, a każda nazwana osoba praktykująca ma artefakt pasujący do roli metody w briefie, 16 na 16, co nie pokrywa mocnego twierdzenia klienta z briefu. Projekt zapieczętowanych dossier i ludzkich osób etykietujących istnieje. Dossier stoją na 0 na 16, a ludzkich osób etykietujących jest 0, więc test nie dał żadnego wyniku. Twierdzenie kosztowe C9 zostaje nierozstrzygnięte, przy 0 dowodach kosztu w rejestrach bramki do sumowania. Historyczne rejestry bramki trzymają 4 etykiety PASS, a ostatni PASS w każdym rejestrze cytuje dowód przy 0 z 9 ataków. Z tych rejestrów żadnego PASS nie twierdzimy.

Status bramki i zgoda wiążą się z dokładną wersją tekstu. Ich zapis należy do rejestru bramki przy artefakcie. Ten manuskrypt niczego
o sobie nie twierdzi. Werdykt PASS dotyczy wyłącznie pliku o odcisku podanym
we wpisie. Zmieniony tekst wymaga osobnego werdyktu. Zgłoszenie do czasopisma
i depozyt w archiwum to osobne decyzje. Żadnej z tych decyzji ten manuskrypt
nie podejmuje.
Werdykt dla wcześniejszej wersji dotyczy tylko tamtego brzmienia.

## 1. Problem i definicja robocza

Rozważmy instrukcję, która przypisuje modelowi rolę zawodową. Rozważmy
specjalistkę od marketingu, recenzentkę albo badaczkę. Czy model pisze potem w
stylu tej roli, chociaż podano samą etykietę, jest częścią pytania poniżej, a
nie ustaleniem w tym miejscu. W samym poleceniu brakuje osoby, artefaktu, metody i historii dawnych błędów. Trening mógł jednak zakodować praktykę prawdziwych osób. Model odpowiadający na takie polecenie może więc korzystać z tej zakodowanej praktyki. Paulina
Janowska nazwała zjawisko fałszywym teatrem: agentka odwzorowuje wyobrażoną
specjalistkę odciętą od rzeczywistości. Przeformułowanie tego nazwania w otwarte
pytanie jest tylko nasze, a artykuł nie nazywa żadnej specjalistki marketingu
wraz z jej działaniami i artefaktami. Ten brak wyznacza granicę przy definicji
Pauliny, a scena otwierająca jest ilustracją.

Research-first odwraca kolejność: agentka najpierw ustala, które osoby wykonują
daną pracę. Czyta, co te osoby wytworzyły i co zdecydowały. Sprawdza potem ich
błędy i liczby z ich pracy. Pisze dopiero po tej lekturze, a rolę przyjmuje
tylko wtedy, gdy rola nadal ma uzasadnienie. Najpierw czytamy dowód, potem
stawiamy twierdzenie, a lektura może to twierdzenie zatrzymać, a twierdzenie
sprzeczne z lekturą wraca do przepisania albo wypada przed depozytem. To norma
pracy, a każdy szkic nadal wymaga sprawdzenia. Nasz własny pilotaż jest jedną
sekwencją zdarzeń z historii tej normy. Nagłówek artefaktu był mocniejszy, niż
pozwalały oszacowania z pliku audytu. Audyt wydał werdykt FAIL, a depozyt
wstrzymano; wstrzymanie było zdarzeniem historycznym w tamtym przypadku. Pakiet
pomija jednak zamrożony plan i rejestr bramki tego audytu. Podajemy więc tylko kolejność zdarzeń i wstrzymanie. Twierdzenia o werdykcie w rejestrze i o udowodnionej przyczynie tu wstrzymujemy.

Kolejność ma pięć kroków, opisanych niżej. Kroki podajemy jako
instrukcję dla agentki wykonującej pracę, a głosem artykułu jesteśmy my,
autorki:

1. Ustal pytanie i kryteria akceptacji przed danymi, w spisanym planie. Plan
   zamroź przed napływem danych. Policz odcisk jego dokładnych bajtów. Odcisk
   zapisz przed danymi. Kotwica zewnętrzna jest wymagana. Złóż odcisk poza pracą
   albo zakotwicz głowę rejestru poza rejestrem, zanim napłyną dane. Sam łańcuch to za mało. Autorka mogłaby przepisać go od zera. Data wpisana przez
   autorkę odpada jako kotwica. Późniejsze poprawki dopisuj z datą, powodem i
   własną kotwicą zewnętrzną. Zamrożony tekst zostaw czytelny. Poprawka po
   zobaczeniu danych obniża status twierdzenia do eksploracyjnego. Status
   konfirmacyjny zachowuje poprawka tylko przy wąskiej regule. Zamrożony plan
   musiał już ustalać dokładnie tę poprawkę. Musiał też ustalać regułę decyzji
   ślepą na wynik. Zapis zastosowania tej reguły trzeba zakotwiczyć przed
   odślepieniem. Odślepienie znaczy pierwsze zobaczenie wyniku przez każdą osobę
   mogącą ukształtować poprawkę. Zapis trzeba zakotwiczyć przed tym pierwszym
   zobaczeniem, a dane wejściowe reguły wykluczają wynik. Stosuje ją
   wykonawczyni ślepa na wynik albo zakotwiczony zapis pokazuje te dane.
   Poprawka zakotwiczona dopiero po pierwszym zobaczeniu dostaje status
   eksploracyjny. Plan, który tylko pozwala na późniejszą zmianę, jest furtką,
   nie zamrożeniem. Nazwij, jaki dowód zmieniłby każde twierdzenie.

2. Czytaj tekst główny źródeł pierwotnych, zanim zacytujesz je na poparcie
   twierdzeń głównych. To jest cel. Nazwij każdą lukę. Twierdzenia ograniczaj do
   zakresu lektury. Od zespołu Hu bierzemy tylko tytuł i abstrakt oraz kierunek
   z abstraktu. Zespół Araujo daje dwie liczby, 9 modeli i 27 zadań, z
   abstraktu. Status jego lektury jest sporny. Aneks A liczy luki lektury: 4 z 7
   cytowanych pozycji z tabeli lektury ma luki, razem sześć wystąpień luk. Lektura podzielona
   jest osobnym ograniczeniem. Nazywaj ją tam, gdzie występuje. Dwie
   czytelniczki razem pokrywają całość, choć żadna z osobna nie przeczytała
   całego tekstu głównego tego źródła od początku do końca. Notuj luki w
   dodatkach, suplementach, bibliografiach i rycinach dla każdego źródła. Każde
   twierdzenie ogranicz do zakresu faktycznie objętego lekturą.

3. Spisz każde twierdzenie główne objęte rejestrem, zanim napłyną dane, i
   ponownie, zanim napiszesz prozę. Podaj jego status, dowód i to, co
   przemawiałoby przeciw niemu, a każdy falsyfikator ustalamy przed wynikami,
   które testuje. Policz odcisk rejestru i zakotwicz go poza pracą przed danymi,
   tak jak krok 1 kotwiczy plan. Propozycje spoza rejestru nazywaj propozycjami,
   a status twierdzenia przy nich wstrzymuj. W tym artykule rejestr to C1 do
   C12. Propozycje z sekcji 5, powierzchnie pakietu oraz nasze twierdzenia
   dowodowe, proweniencyjne i o wkładzie są poza nim, a status każdego podajemy
   w miejscu cytowania. Rejestrowi jesteśmy też winne proweniencję czasu. Ten
   artykuł nie podaje daty zamrożenia ani odcisku rejestru z sekcji 8.
   Kolejność zostaje dla czytelniczki niesprawdzalna. Kolejności rejestru względem danych i prozy z pakietu sprawdzić się nie da. Ta luka jest niedociągnięciem przy tym kroku i tak ją nazywamy.

4. Podaj jednostkę wnioskowania, przedziały i rodzinę porównań. Ta reguła
   dotyczy liczb niosących wnioskowanie. Liczby opisowe i liczby analogii z
   sekcji 5 są poza nią, jak podaje streszczenie. Każdy przedział podaj z
   poziomem, tu ustalamy 95 procent, i nazwij metodę, która go zbudowała. Gdy metody nikt nie nazwał, powiedz to otwarcie. Ten brak zamyka drogę do
   odczytania konfirmacyjnego. Rodzinę porównań spisz przed danymi. Korektę dla
   tej rodziny, Holma albo inną nazwaną regułę, też nazwij przed danymi. Wynik
   zerowy nazywaj brakiem wykrycia w nazwanym zakresie, a brakiem efektu go nie
   nazywaj, bo zakres wykrycia jest częścią wyniku.

5. Recenzentki atakują dokładny artefakt przed depozytem albo publikacją, tak
   jak bramkę definiuje sekcja 4. Recenzentek ma być co najmniej dwie. Nie
   pisały artefaktu ani badań, na których się opiera. Tak rozumiemy tu
   niezależność. Każda pracuje w osobnej sesji. Brief nie zawiera transkryptu wykonawczyni ani
   oczekiwanego werdyktu. Każdy brief zawiera artefakt, twierdzenie albo decyzję
   pod atakiem i klasy obowiązkowe ataków. W briefie nie ma też dyspozycji
   ataków przygotowanej przez koordynatorkę. Wybór
   recenzentek i briefy trafiają do zamrożonego planu, żeby później dało się ten
   wybór zaatakować. Recenzentki z jednego modelu dają tylko niezależność
   transkryptu. Niezależność modelu jest tu zerowa i ten limit nazywamy
   otwarcie. Plan ataków zamrażamy przed atakami. Pokryj każdą klasę
   obowiązkową. Spełnij też minimum liczbowe z sekcji 4. Każdy atak cytuje
   artefakt i podaje scenariusz porażki. Podaj mianownik: ataki wykonane na zaplanowane. PASS wymaga kompletnego mianownika, każdej klasy obowiązkowej
   i zera ataków FAIL dla pliku o tym dokładnym odcisku. Werdykt zapisz w rejestrze
   przed depozytem. Po werdykcie FAIL depozyt, zgłoszenie, publikacja i promocja czekają na naprawę, nowy odcisk pliku i świeży atak na ten odcisk.

Trzy porażki rozróżniamy w artykule osobno, bo mają różne sposoby naprawy.
Kompetencje mogą po etykiecie zostać takie same. Forma może się poprawić przy
treści bez zmian. Sprawdzenie może istnieć na papierze i w praktyce zatrzymywać
zero twierdzeń. Trzeciej porażce ma zapobiegać bramka, zatrzymując artefakt po werdykcie FAIL. Pierwszej ma zapobiegać osadzanie ról w osobach i artefaktach.
Czy któryś z tych projektów działa, jest pytaniem pomiarowym, a statusy w
rejestrze oddzielają zamiar projektu od zmierzonego skutku tam, gdzie oba
istnieją. Część twierdzeń ma tylko jedno z tych pól. Dla drugiej porażki w
sekcji 2 podajemy rozróżnienie, a datowanej notatki o przyjęciu go przed
wynikami tu brakuje, żeby poprawa formy przestała uchodzić za poprawę treści.

### Q0 i pytania otwarte

Główne pytanie, Q0, porównuje całe kolejności. Czy research-first, z bramką o
realnych konsekwencjach, zmienia wyniki pracy w porównaniu z kolejnością
persona-first (najpierw etykieta persony) i proza-first (najpierw proza)? Wyniki
pracy i język raportowania są osobnymi miarami wyniku, a nie alternatywami, a
mogą zmienić się jedne, drugie, oba albo żadne, a wyniki mogą też się pogorszyć,
gdy język raportowania się poprawia. Kompletny projekt musiałby przed danymi
nazwać główną miarę wyniku, a kandydatem jest zadanie wykonywane i oceniane
ślepo albo trafność treści w briefie (poleceniu zadania dla agentki) albo w
misji. Język raportowania byłby wtedy drugorzędną miarą wyniku, ocenianą osobno.
Kompletnego projektu badania, którym dałoby się odpowiedzieć na Q0, jeszcze
nie mamy. Cztery pytania poniżej to propozycje niekompletne, bo pomijają progi
operacyjne, marginesy, liczebności prób i strefy decyzyjne potrzebne do
rozstrzygnięcia każdego z nich. Nazwanie ich falsyfikatorami (warunkami
przegranej twierdzenia) z regułami decyzyjnymi sugerowałoby kompletność poza ich
zasięgiem.

Q0a pyta o pakiet aktywacji i o oparcie roli na osobie. W pilotażu aktywacja miała składnik
nazwanej osoby, jedną realizację na dziedzinę. Q0a musi jeszcze wybrać między
jedną nazwaną osobą a kilkoma osobami połączonymi w jedną realizację. Jeden
proponowany kontrast porównywałby aktywację z generyczną specyficznością.
Generyczna specyficzność wymagałaby tam dopasowania szczegółowości według reguły
ustalonej przed danymi. Regułą tą mogłaby być równa liczba słów w nazwanym
przedziale tolerancji, a prompt tego warunku osoby, artefaktu ani metody by nie
nazywał. Drugi proponowany kontrast porównywałby aktywację z samą metodą, tak jak sekcja 3 nazywa te warunki pilotażu. W każdym z nich lektura tekstu
głównego źródeł zostaje spleciona z resztą, a kolejny proponowany kontrast
zostawiałby pakiet bez zmian i zmieniał tylko tę lekturę. Bez takiego kontrastu
przypisać skutek krokowi lektury w Q0a się nie da. Trzeba jeszcze ustalić zakres
briefów, przydział i kalibrację oceniających w każdym warunku. Ustalenia
wymagają też rodzina porównań, moc i zysk, który wystarczyłby do zmiany decyzji.

Q0b pyta, czy bramka wnosi coś ponad pracę autorek. Trzeba jeszcze ustalić
jednostkę, artefakt albo wersję oraz zakres rejestru. Przewidywania autorki
dałoby się wykorzystać, gdyby autorka celowo ukrywała wady. Nie zaprojektowano
jeszcze, jak ukryć przed audytorkami werdykt i przewidywanie. O tym, ile
artefaktów przepuszczono, a ile zatrzymano, źródło milczy.

Q0c pyta o koszt i o język raportowania wyników, przy czym trzeba jeszcze
ustalić zakres misji, przydział i to, co uznaje się za jeden przyjęty wynik.
Kategorie kosztu muszą być rozłączne, żeby suma miała sens, a nie zaprojektowano
przeliczników, okna obserwacji błędów, które przeszły, ani klasyfikacji wagi.
Trzeba też ustalić, jak dodawać do siebie wyniki treści z jednej misji, a osobno
trzeba ustalić, z czym porównywać opis wyników w tym samym projekcie.

Q0d pyta o interakcję, czyli o to, czy lektura, oparcie roli na osobie i bramka połączone
różnią się od swoich osobnych składników w tym samym projekcie. Pytania Q0a do Q0c razem obejmują mniej niż Q0. Q0d jest przy tym czymś innym niż powtórka Q0.
Trzeba jeszcze zdefiniować połączony zabieg. Sposób naprawy artefaktu po werdykcie
FAIL zmienia porównanie, a zmieniają je też liczba recenzentek i jednostka
budżetu przyjęta w projekcie. Trzeba jeszcze ustalić punktowanie zatrzymanych briefów. Z czym porównywać
opis wyników i gdzie w rozstrzygnięciu liczy się koszt, musimy jeszcze ustalić
my.

Warunki wycofania da się na tym etapie podać tylko jakościowo. Przyszły projekt
musi podać swój margines przed danymi. Margines ten trzeba uzasadnić znaczeniem
dla decyzji. Ta sama reguła musi umieć twierdzenie uzasadnić albo je wycofać.
Wynik nierozstrzygający nikogo by nie przekonał do tego twierdzenia. Sam z siebie nie
przedłużałby też żadnego prioru (założenia wyjściowego) ani poziomu procedury, i
każde uzasadnione twierdzenie wolno by stawiać tylko o zakresie faktycznie
objętym próbą. Tych pomiarów jeszcze nie wykonałyśmy, co w sekcji 8 podajemy twierdzenie
po twierdzeniu.

## 2. Persona: pytanie o pustą rolę

W mocnej wersji hipoteza teatru głosiła, że promptowanie personą jest puste w
każdym przypadku, a tę wersję wycofujemy i nie głosimy jej dalej. Czy była
prawdziwa, wycofanie nie rozstrzyga, a kontrprzykładu dla niej też nie
zmierzyłyśmy, więc pytanie o mocną wersję jest nierozstrzygnięte. Dla każdego
zakresu osobno trzeba jeszcze sprawdzić, czy sama etykieta ekspercka poprawia
treść, przy czym sama znaczy, że prompt osoby, artefaktu ani metody nie nazywa,
a sam tytuł to węższy przypadek, bez detalu poza tytułem. Warunek przegranej da
się podać dla nazwanego zakresu. Pytanie przegrywa w tym zakresie, gdy sama
etykieta wypadnie tam lepiej od kontroli. Zysk musi przekroczyć margines podany
przed danymi, na mierze treści podanej przed danymi. Dla pytania jako całości
zestaw zakresów trzeba nazwać przed danymi. Przegrywa ono jako całość tylko
według reguły łączenia podanej przed danymi. Zysk w późniejszym zakresie
zawęziłby pytanie, a wyniku w zakresie testowanym by nie uratował, bo zakresy
rozstrzyga się osobno. Trzeba jeszcze ustalić zestaw zakresów, regułę łączenia zakresów i margines
liczbowy. Każdy zakres jest więc w tym artykule
nierozstrzygnięty. Zmienne moderujące potrzebują kolejności priorytetu i reguły
stopu, najpierw przebiega granica między etykietą a detalem. Potem liczy się typ
zadania, a potem długość i umieszczenie promptu. Optymalizacja modelu ma w tej
proponowanej kolejności miejsce ostatnie. Projekt rozdzielałby je w tej
kolejności i potem by się zatrzymał. Zmienna moderująca znaleziona po danych
otwierałaby nowy zakres. Wynik w zakresie testowanym zostaje przy swoim
zakresie. Trzeba jeszcze ustalić efekt samej etykiety, więc zmienne te wyjaśnić go
jeszcze nie mogą. W projekcie zmieniającym tylko etykietę zmiennych moderujących
rozdzielić się nie da. Wiedza parametryczna jest przez cały ten wywód
rywalizującym mechanizmem. Etykieta może uruchamiać praktykę zakodowaną w
treningu, a może też uruchamiać naśladowanie wyobrażonej roli bez takiej
praktyki w tle. Oba mechanizmy mogą dawać podobną powierzchnię tekstu. Pomiar,
który by je rozdzielał, jest poza artykułem. Slogan o formie i treści jest przy
tym metaforą. Wspólnej skali formy i treści w tym artykule szukamy daremnie.

Operacyjna granica pustej etykiety jest w tym artykule nieustalona. Nie
ustalono, gdzie kończy się tytuł, a zaczyna detal, a nie ustalono też, jakich
brzmień etykiety, umieszczeń i kontroli test powinien użyć. Margines w
dziedzinach alignmentu (dostosowania modelu do instrukcji i norm),
bezpieczeństwa i przeszukiwania też trzeba jeszcze ustalić, więc to propozycje
niekompletne, a nie falsyfikator gotowy do wykonania. Przez treść rozumiemy
trafność faktyczną, zadanie wykonywane i oceniane według klucza odpowiedzi oraz
to, czy model wymyśla stanowiska i przypisuje je prawdziwym osobom. Przez formę
rozumiemy ocenianą jasność i ocenianą głębię. W cytowanym poniżej badaniu nie
mierzono rejestru językowego, więc na jego podstawie o rejestrze językowym nic
nie twierdzimy. Wyniki bezpieczeństwa, alignmentu i przeszukiwania zaliczamy do
treści, gdy ocenia się je według kryterium zadania. Intencja budowy klasy
promptów jej nie wyklucza. Jeśli ktoś będzie testował takie prompty, zakres
wyznaczą tekst promptu i zadanie.

Dwa cytowane badania zestawiamy z silną formą, choć w materiale, który
przeczytałyśmy, nie ma tego, czego takie czytanie wymaga, a zyski i wyniki
zerowe ze źródła oceniamy niżej według tego samego standardu źródła z lukami
nazwanymi wyżej. Każde z nich odpada jako zmierzony kontrprzykład i jako
zmierzone wsparcie, a praca Principled Personas, arXiv:2508.19764v1, objęła
testy 9 modeli w 27 zadaniach. Obie liczby pochodzą z abstraktu w pliku
research/arxiv-list-en.md. Notatki lektury research/arxiv-reading-notes-en.md
pomijają sekcję o tej pracy. Status całości podano w jednej komórce tabeli
konspektu, a wcześniejsza notatka mówi PARTIAL (częściowa lektura), około 31
procent tekstu głównego, przy niepodanej podstawie tego udziału. Kto i kiedy
domknął tę lekturę, w pakiecie pominięto. Ryciny znamy tylko z podpisów, a przy
tym cytowaniu występuje luka w dodatku. Źródło nie podaje, na ilu zadaniach
obiektywnych zmiana szła w zwykłym kierunku. Wielkości efektu typowej zmiany też
nie podaje, więc sam kierunek odpada tu jako kontrprzykład w tym zakresie
lektury. W jednym miejscu zespół opisuje koszt detalu, a zysku z etykiety
eksperckiej tam nie opisuje, co zmienia kierunek tego przykładu. Modelu,
zadania, mianownika ani przedziału dla tego kosztu ze źródła nie cytujemy.
Zespół ostrzega tylko, że detal trzeba przetestować jako zmienną moderującą. Z
tytułu i abstraktu PRISM, arXiv:2603.18507v1, wynika, że persony eksperckie
poprawiały alignment kosztem trafności. Ten zysk alignmentu ze źródła jest
zbliżonym zyskiem według tego samego słabego standardu dowodu. Nie jest
zmierzonym kontrprzykładem, z powodów nazwanych dalej. Materiał, który
przeczytałyśmy, pomija etykiety warunków dla PRISM. Cytujemy więc tylko kierunek
podany w źródle, a potwierdzenie wymaga przeczytania całości materiału. Liczby z
PRISM wstrzymujemy. Źródło przemilcza listę zmiennych moderujących. Notatki
lektury PRISM w pakiecie są sprzeczne, więc przyjmujemy tu status najwęższy. Ze
źródła, które tu przeczytałyśmy, nie wynika dla żadnego z tych badań, czy prompt
persony był samą etykietą, czy etykietą z detalem. Badania te pokazują, gdzie
pytanie wymagałoby testu. Pytanie jest nierozstrzygnięte. Liczby z tych badań
podajemy tylko w zakresie lektury.

Zespół Basila testował etykiety person eksperckich w arXiv:2512.05858v1. Prompt
był rozbudowaną etykietą domenową, a nie samym tytułem. Tekst główny
przeczytałyśmy w całości, a ryciny znamy tylko z podpisów. Sześć modeli
odpowiadało łącznie na 498 pytań wielokrotnego wyboru. Podział to 198 pytań GPQA
Diamond i 300 pytań MMLU-Pro. Każde pytanie miało 25 prób w każdym z dziewięciu
warunków. Jednostką wnioskowania nazwaną w źródle jest pytanie. Próby
zagnieżdżają się w pytaniach, w poprzek modeli i warunków, więc prób nie wolno
liczyć jako niezależnych pytań. Trzeba jeszcze nazwać rodzinę porównań dla tej siatki. W jednym warunku podano rozbudowaną etykietę persony eksperckiej
dopasowanej do dziedziny, a osoba, artefakt i metoda pozostały w prompcie
nienazwane. Według definicji powyżej warunek ten testuje więc samą etykietę. Od
samego tytułu dzieli go jednak detal. Zbliżonym nazywamy go tylko przy tym
węższym pytaniu o sam tytuł. Test zbliżony spełnia tu definicję samej etykiety i
dokłada detal ponad tytuł. Gdzie kończy się tytuł, a zaczyna detal, w artykule
nie zdefiniowałyśmy. Ta otwarta granica każe nam używać słabszego słowa przy
wąskim pytaniu. Autorzy i autorki wnioskują, że etykieta nie dała niezawodnej
poprawy trafności na trudnych pytaniach faktycznych tego rodzaju, jaki
testowano. Chodzi tam o zysk zmieniający się między modelami, zbiorami i
warunkami. Wyjątki w siatce widać. Jednostka pytania sama nie wystarcza do
twierdzenia o modelach. Do szerszego twierdzenia trzeba by jednostki na poziomie
modelu albo analizy na tym poziomie. Źródło pomija rodzinę porównań, a jednostką
jest pytanie. Jeden model poprawił się na MMLU-Pro, przy personie o niskiej
wiedzy wynik na GPQA był wyższy, a przy niedopasowanej roli jeden model odmawiał
odpowiedzi. W materiale, który przeczytałyśmy, przy wyniku zerowym brakuje
marginesu równoważności i analizy mocy, a uczciwie mówimy tylko tyle: niezawodny
zysk jest w tym zakresie niewykryty. Trzeba jeszcze wyznaczyć granicę wykluczonego zysku z tego materiału. Temu niewykryciu w zbliżonym teście dajemy tę samą
redakcyjną ostrożność, którą dajemy zbliżonemu zyskowi. Ta symetria jest naszą
regułą pisania, wyborem co do ostrożności w prozie, a nie twierdzimy, że ich waga dowodowa jest równa w pomiarze. Czy persona pomaga w innych zadaniach, wynik tego testu nie rozstrzyga w żadną stronę.

Zespół Xiao badał, jak ocenia się jakość odpowiedzi, w arXiv:2605.29420v1, na
1140 syntetycznych pytaniach, 38 rolach i sześciu dziedzinach. Przeczytane tu
źródło podaje średnie z próby dla ocenianej głębi 3,638 i 3,923, a podaje
średnie dla ocenianej jasności 4,896 i 4,550 oraz średnie zbiorcze 4,390 i
4,382. Źródło to nie nazywa warunku, do którego należy każda wartość z tych par.
Źródło pomija też zakres skali ocen, więc skali każdej średniej nie znamy. O
przedziale i teście równoważności dla pary zbiorczej źródło milczy. Wyniku
zbiorczego z notatek lektury odtworzyć się nie da. Notatki podają też mianownik
typów pytań krótszy o 6 i podejrzane cytowania w sekcji I tej pracy, a wady te
idą razem z każdą średnią zespołu Xiao. Głębię rozumiemy tu jako wiedzę
ekspercką, którą model oceniający przypisuje odpowiedzi, a sprawdzania jej
kluczem odpowiedzi tam brakuje. Odpowiedzi wytworzył jeden generator, a oceniał
je jeden model oceniający, a o jednostkach grupowania pytań, ról i dziedzin
źródło milczy. Ocen modelu oceniającego nie kalibrowano na ocenach ludzi, a
długość odpowiedzi mogła zakłócać wynik. Średnie z próby, cytowane w tym
zakresie, mówią tylko, jak w tej próbie oceniono powierzchnię odpowiedzi.
Kierunku dla głębi i jasności nie podajemy, bo źródło nie podaje etykiet
warunków. Kompetencje w tym badaniu pozostały niezmierzone.

Porady persona-first są też sprzedawane jako produkt, a my 2026-12-29
obejrzałyśmy celowo dobraną próbę tego rynku, a łańcuch jest taki: 38 wpisów
wstępnej selekcji, 12 stron próby, 11 stron otwartych w całości i 7 stron
sklasyfikowanych. 8 zapytań wyszukiwania zwróciło te 38 wpisów, z duplikatami
między zapytaniami. Kryteriów wyboru 12 stron próby z tych 38 wpisów nie
zachowałyśmy. Czy wybór zależał od wyniku, z pakietu rozstrzygnąć się nie da.
Liczby unikalnych wpisów po deduplikacji też nie zachowałyśmy, więc takiej
liczby tu nie podajemy. Jak często takie oferty występują na rynku, nie
szacowałyśmy. Przy każdej liczbie poniżej podajemy jej mianownik. Siedem stron
otwartych w całości sklasyfikowano jako oferty albo strony z poradami
sprzedażowymi: 5 ofert płatnych i 2 strony z poradami. Jedną dalszą stronę
otworzyłyśmy tylko w części metadanych, gdzie podano cenę. Nie sklasyfikowałyśmy
jej, więc mianownik klasyfikacji ją wyklucza. Z 12 stron próby 11 otwarto w
całości, a 1 tylko w części metadanych. Pozostałe strony to jeden profil GitHub,
jedna strona uniwersytecka, jeden kurs podany jako kontrprzykład i jeden artykuł
argumentujący przeciw ofertom. Próbę zebrałyśmy w tabeli o 10 wierszach. Zawiera
7 sklasyfikowanych stron, niesklasyfikowaną stronę metadanych, profil GitHub i
artykuł argumentujący przeciw ofertom. Strona uniwersytecka i kurs podany jako
kontrprzykład są poza tabelą. Kurs jest poza klasyfikacją z jednego powodu.
Obiecuje coś innego, niż głosi etykieta persona-first. Egzamin praktyczny był
jeszcze w przygotowaniu. Certyfikat z egzaminu nie był więc jeszcze dostarczonym
produktem. Status egzaminu o klasyfikacji nie rozstrzyga. Z tego zestawienia
widać mianowniki w całości: są to 38 wpisów wstępnej selekcji, 12 stron próby i
11 stron otwartych w całości. Potem jest 10 wierszy tabeli, 7 stron
sklasyfikowanych w całości i 4 strony persona-first wprost wśród nich. Pięć z 7
sklasyfikowanych stron to oferty płatne. Po doliczeniu strony metadanych z ceną
i płatnego kursu podanego jako kontrprzykład płatnych stron jest co najmniej 7 z
12. Liczby o mianowniku 7 poniżej zależą więc od tego wyłączenia. Gdy kurs
kontrprzykładu policzy się jako ósmą sklasyfikowaną stronę, mianownik się
zmienia. Persona-first wprost byłoby wtedy 4 z 8, przypadki graniczne 3 z 8, a
kontrprzykład 1 z 8. Sposób klasyfikacji wpływa więc na to, co da się ustalić,
więc naszą regułę podajemy tutaj. Persona-first wprost znaczy, że przypisanie
roli eksperckiej jest głównym mechanizmem sprzedawanym albo zalecanym na
stronie. Przypadek graniczny znaczy, że rola jest jednym elementem szerszego
kursu, frameworka albo przykładu składni. Według tej reguły na 4 z 7
sklasyfikowanych stron persona-first podano wprost. Przypadki graniczne to 3 z
7. Na 5 z 7 stron występuje twierdzenie o skuteczności persony bez pokazanej
miary persony. Wynik persony pokazano na 0 z 7 stron. Na 1 z 7 stron przykładowy
prompt przypisuje personie fikcyjny dorobek. Ten wymyślony życiorys jest częścią
przykładowego promptu. Nie jest twierdzeniem sprzedawczyni albo sprzedawcy, że
historia jest prawdziwa. Tożsamości prawnej nie zweryfikowano niezależnie w
0 z 10 wierszy tej tabeli.

Sprzedawczynie i sprzedawcy są w artykule bezimienni, bo nazwanie ich wymagałoby
niezależnych sprawdzeń afiliacji, historii wyników i homonimów poza stroną
oferty. Później sprawdziłyśmy tożsamość dla 10 wierszy tabeli, a te 10 wierszy
to 8 stron ofert albo porad, 1 profil repozytorium i 1 artykuł przeciw ofertom.
W pięciu wierszach nazwano osobę, a w pięciu wierszach była tylko marka albo
pseudonim, a tożsamości prawnej nie zweryfikowano niezależnie w 0 z 10 wierszy.
Wśród 5 wierszy z nazwaną osobą nie zweryfikowano jej w 0 z 5, a wśród tych pięciu
kontrola znalazła jedną osobę o tym samym imieniu i nazwisku. Inna osoba ze
świata akademickiego nosi tam to samo imię i nazwisko. Kontrola ta nie rozstrzyga, czy osoba ze strony oferty jest prawdziwa, więc cytujemy markę, twierdzenie strony, URL i datę pobrania z tego zapisu. Zapis próby z adresami URL znajduje się w
plikach
research nazwanych w Aneksie A. Wąsko rzecz ujmując, na 4 z 7 sklasyfikowanych
stron widziałyśmy oferty persona-first wprost. Pięć z 7 zaklasyfikowałyśmy jako
oferty płatne, w tym jeden przypadek graniczny. Ta obserwacja opiera się na
naszej klasyfikacji tych stron, a na liczbie ofert płatnych się nie opiera w tym
mianowniku. Mianownik
do sprawdzenia, czy oferty działają, jest poza próbą. Intencji sprzedawczyń i
sprzedawców próba nie rozstrzyga. Częstości rynkowej celowo dobrana próba też
nie szacuje.

## 3. Rola oparta na konkretnej osobie: osoba, artefakt i nasz pilotaż

Rola oparta na konkretnej osobie znaczy połączenie roli z nazwaną osobą i artefaktami tej osoby. Pilotaż poniżej miał składnik nazwanej osoby. Zapisy różnią się co do jego składu, a liczba osób w jednej realizacji jest w zapisie niepodana. Najbliższy przeczytany przykład wdrożenia to mimeo, narzędzie składające
publiczny korpus osoby w plik umiejętności, arXiv:2609.00453v1. Tekst podzieliły
między siebie dwie czytelniczki, jak podaje Aneks A. Całości nie czytała jedna
czytelniczka. Cytaty narzędzie sprawdza w pamięci podręcznej, a granica
określona przez autora jest wąska, a opis mimeo przedstawia je jako sprawdzalne
źródło wiedzy o osobie. Przejęcie sposobu oceny tej osoby jest w badaniu
niepokazane. Persony bez źródeł przypisywały osobom nieudokumentowane stanowiska
w zakresie od 1 do 4 przypadków na 20, podczas gdy w warunkach bez pliku umiejętności i z mimeo takich stanowisk nie nazwano. Trzeba tu rozdzielić dwie
jednostki. Jednostką osoby są 4 główne profile, obsługiwane przez jedną agentkę.
Źródło nie podaje jednostki testu za zakresem 20. Nie podaje też wartości wchodzącej do testu, samego testu, jego poziomu ani rodziny porównań. Wyniki oceniał panel
czterech modeli oceniających LLM. Wynik rozstrzygała zgodność panelu, a źródło,
które przeczytałyśmy, nie podaje reguły, co liczyło się jako zgodność czwórki.
Filtr cytatów odrzucił 41 z 311 fragmentów. Na pozycjach z jednym zapisem
skompilowana umiejętność uzyskała 20 na 20 przy zakresie od 15 do 17 na 20 dla
wyszukiwania BM25 (algorytmu wyszukiwania tekstowego; po angielsku retrieval,
czyli wyszukiwanie w korpusie), a źródło milczy o jednostce i regule wyboru tego
zakresu. Bez tych elementów rozstrzygnięcie, czy destylacja przewyższa wyszukiwanie,
pozostaje otwarte. Klucz odpowiedzi, wzięty częściowo z tego samego
korpusu, z którego skompilowano umiejętność, czyni porównanie częściowo kołowym.
Agentka otworzyła plik umiejętności tylko w 5 z 16 przebiegów. W przebiegach z
plikiem zamkniętym jego treść nie mogła oprzeć odpowiedzi na materiale tej osoby, a inne skutki
zamkniętego pliku pozostały tam nierozstrzygnięte. Miary rozpoznawalnego głosu,
z oceniającymi i kontrastem, źródło nie podaje, a przejęcia metody jeszcze nie udowodniono. Rozstrzygnięcie o oparciu roli na
osobie wymaga więc dalszych danych. Zakres ma swoją jednostkę
osoby, 4 profile, i niepodaną jednostkę testu, a w warunku bez pliku wynik też
wyniósł zero.

W naszym własnym pilotażu primingu pytałyśmy o coś bliskiego, a jego
ograniczenia trzeba czytać razem z jego liczbami. Pilotaż jest eksploracyjny, a
audyt dał mu werdykt FAIL. Dane i kod pilotażu leżą poza pakietem, więc liczby
zostają tu nieodtwarzalne. Liczby poniżej pochodzą z dokumentacji audytu i
rejestru badań w tym pakiecie. Z 11 wartości punktowych 2 mają nazwę eksperymentu podaną w źródle, 4
opieramy na wniosku z kolejności zapisu, a 3 na fakcie projektu, że generyczna
specyficzność występuje tylko w eksperymencie 6. Pozostałe 2 zostają bez
przypisania. Wniosek niesie więc przypisanie dla 7 z 11 wartości. Obie liczby wywołań, 360 i 432, pochodzą z rejestru badań. Z tego samego rejestru pochodzi punktowy szacunek generycznej specyficzności w porównaniu z etykietą. Wartości NAME_ONLY zostają tu bez
przypisania do eksperymentu. Wcześniejsza wersja tej sekcji dawała wartości
punktowe, a eksperymentu przy nich nie nazwano, a ten nienazwany zestaw rozmija
się z każdym eksperymentem z audytu w tym pakiecie, a zapis jego źródła milczy.
Ten artykuł go wycofuje. Uzgadniania go zgadywaniem tu odmawiamy. Materiał nie wskazuje też rozstrzygającej wersji danych eksperymentu 6. Estymatora, modelu przedziału i reguły łączenia ocen oceniających w tym pakiecie brakuje. Poziom zapisano dla 1 z 5 przedziałów audytu. Rejestr badań zapisuje ten poziom 95 procent, a wiersz audytu go powtarza. Modelu przedziału brakuje w obu zapisach. Pokazanie tylko przedziału z poziomem
wybierałoby między kontrastami, więc przedziałów pilotażu w tym tekście głównym
nie pokazujemy. Jeden wyjątek podajemy niżej: przedział 95 procent dla metody w
porównaniu z generyczną specyficznością. Pokazujemy go, bo rejestr badań podaje
jego poziom, i ten powód wyboru nazywamy po imieniu. Wszystko poniżej to
szacunki pilotażu z audytu albo rejestru badań, z ograniczeniami przy liczbach.
Cytowanie ich jako wyniku konfirmacyjnego źle oddawałoby ich status. C3 i C4
występują w tym pakiecie w trzech przestrzeniach nazw. C3 audytu to kontrast oparcia na osobie. C3 manuskryptu to pakiet aktywacji. C3 rejestru badań, w jego
brzmieniu, to rola oparta na konkretnej osobie i metodzie w porównaniu z samą
etykietą. Sam pilotaż miał ten składnik nazwanej osoby, jak definiujemy niżej.
C4 audytu to NAME_ONLY. C4 manuskryptu to metoda w porównaniu z generyczną
specyficznością. C4 rejestru badań też dotyczy metody w porównaniu z generyczną
specyficznością, we własnym zapisie. Samo cytowanie C3 albo C4 z tego pakietu
jest więc niejednoznaczne. Przestrzeń nazw podawaj za każdym razem. Wiersze
audytu z etykietą MEASURED (zmierzone) czytamy tylko jako RECORD (zapis), czyli
oszacowania ze źródła, a wniosku inferencyjnego przy nich nie ma, choć MEASURED
wymagałoby wniosku inferencyjnego z nazwaną metodą.

To, co dokładnie mierzono, określono słabo i czytamy to razem z liczbami, a w
eksperymencie 5 było 5 warunków i 24 briefy, przy 360 wywołaniach z rejestru
badań. Eksperyment 6 dodano po wynikach eksperymentu 5 i krytyce tych wyników.
Używał tych samych 24 briefów, przy 432 wywołaniach z tego samego rejestru
badań. Miał ten sam generator i te same modele oceniające. Jest więc pilotażem
adaptacyjnym, a replikacją zależną, a liczenie obu eksperymentów jako dwóch
niezależnych pomiarów jest zabronione. Sposób policzenia liczb wywołań jest poza
tym pakietem. Obie liczby pochodzą z jednego wpisu rejestru, a audyt podaje
tylko źródłowy wzór dla 432 i wzór ten jest błędny, jak niżej. Liczby 360 i 432
wskazują na trzeci czynnik 3, poza warunkami i briefami, a czynnik ten wszędzie
występuje bez nazwy: powtórzenia, generacje, oceniający. Zapis milczy o liczbie
oceniających i ich agregacji. Sam audyt wskazuje na źródłowy wzór 6 razy 24 razy
2 równy 432, co arytmetycznie daje 288, a obie liczby wywołań mają więc w źródle
status nieuzgodniony i odtwarzalną miarą skali nie są. Źródło traktuje brief
jako jednostkę wnioskowania, a o przydziale, sparowaniu, estymatorze i łączeniu
oceniających milczy. Obejmuje trzy dziedziny po 8 briefów, a pakiet przemilcza
nazwy dziedzin. Składnik nazwanej osoby ma trzy realizacje, po jednej na
dziedzinę, więc realizacje i dziedziny są w tym źródle splecione. Przy
uogólnieniu na nazwane osoby rzeczywista liczebność to 3 realizacje, a nie 24
briefy. Dla briefów wewnątrz tych dziedzin liczebność to 24 briefy, a przy
uogólnieniu na dziedziny liczebność to 3 dziedziny. Zapis milczy o tym, ile osób
wchodzi w jedną realizację. Audyt nazywa składnik nazwaną osobą, rejestr badań
nazywa go jedną osobą ekspercką połączoną na dziedzinę, a ten konflikt definicji
zostawiamy tu widoczny, a oszacowań z 24 briefów nie uogólniamy na inne nazwane
osoby. Wyjścia wytwarzał jeden generator, a jakość zadania w skali ocen oceniały
duże modele językowe, a oceniających ludzi tam nie było w żadnym warunku. Skali
tej brakuje w dokumentacji audytu i rejestrze badań w tym pakiecie. Źródła skali
więc nie zapisano i ten brak nazywamy tu, a punkt ma mianownik niepodany i
znaczenie tylko w tej skali. Identyfikatory generatora i modeli oceniających
pakiet pomija, relacji rodzinnej nie zapisano, więc możliwa stronniczość
oceniającego z rodziny generatora pozostaje nierozstrzygnięta, a jej braku nie
zakładamy. Etykieta jest nazwą warunku. Tekstu jej promptu w tym pakiecie brakuje, jak niżej. Aktywacja w tym pilotażu
znaczy rolę, nazwaną osobę, artefakty i metodę razem, tak audyt definiuje
pakiet. Na
każdą dziedzinę przypadała jedna realizacja składnika nazwanej osoby. Zapis
pomija, ile osób realizacja ta łączyła. Pakiet milczy o nazwach trzech dziedzin.
Sama metoda jest nazwą innego warunku. Tekstu jej promptu też brakuje, a obecność roli w tym warunku jest w pakiecie nieustalona.
Generyczna specyficzność weszła do eksperymentu 6 jako dodana kontrola, tak
podaje rejestr badań. Treść jej promptu audyt i rejestr pomijają, więc równej szczegółowości przy aktywacji tu nie zmierzono. Pakiet podaje prompty, liczby
słów albo liczby tokenów dla 0 z 6 warunków. Lista napraw audytu żąda dokładnych
promptów z liczbami słów i tokenów. W przeciwnym razie każe usunąć twierdzenia o
dopasowaniu. Generyczna specyficzność występuje tylko w eksperymencie 6. Audyt
nazywa też warunek NAME_ONLY. Dokładnej definicji jego promptu w tym pakiecie
brakuje. Definicja ta jest sprzeczna wewnątrz pakietu. Lista napraw audytu
proponuje przemianować NAME_ONLY na osobę i dzieło. Propozycja ta nie rozstrzyga
składu w żadną stronę, więc definicji tego warunku tu nie ustalamy w tym
artykule. Liczenie warunków daje jeden dalszy warunek. Eksperyment 5 ma 5
warunków, a eksperyment 6 dokłada generyczną specyficzność, razem 6. Pięć nazw
pokrywa etykietę, aktywację, samą metodę, generyczną specyficzność i NAME_ONLY.
Jeden warunek ma więc w naszym odczytaniu status nienazwanego. Ten szósty
warunek jest naszym wnioskiem z liczenia. Sam zapis jego nazwy pomija, a
przeniesienie go z eksperymentu 5 do 6 też jest wnioskiem. Przypisania wartości
NAME_ONLY do eksperymentu tu unikamy, więc wniosek opiera się na samej
arytmetyce. Lista warunków w tym artykule jest więc niekompletna. Wnioskowanego
warunku i jego wyników w tekście brakuje przez brak źródła, a wybór nasz tego
pominięcia nie tłumaczy. Przez tę selekcję każdy pokazany kontrast poniżej wolno
odczytywać tylko wąsko.

Aktywacja w porównaniu z etykietą wyniosła +1,19 punktu w eksperymencie 5 i
+0,92 punktu w eksperymencie 6. Audyt C1 i rejestr badań oznaczają oba
przypisania nazwami eksperymentów. Dla samej metody w porównaniu z etykietą
zapis daje +0,98 i +0,75 punktu w tej kolejności. Audyt C2 i rejestr podają tę
parę bez nazw eksperymentów. Pierwszą wartość czytamy jako eksperyment 5, drugą
jako eksperyment 6, wnioskując z kolejności zapisu. Kontrast oparcia na osobie zestawia rolę, nazwaną osobę, artefakty i metodę z warunkiem samej metody, a zapis daje dla niego
+0,21 i +0,17 punktu w tej kolejności. Audyt C3 podaje tę parę też bez nazw
eksperymentów. Eksperyment 5 i eksperyment 6 przypisujemy tu znowu z kolejności
zapisu, jako wniosek. Sama metoda w porównaniu z generyczną specyficznością
wyniosła +0,29 punktu w eksperymencie 6. Generyczna specyficzność występuje
tylko w eksperymencie 6 i ten fakt projektu rozstrzyga o przypisaniu. Dwa
kontrasty z generyczną specyficznością poniżej też należą do eksperymentu 6 z
tego samego powodu. Generyczna specyficzność w porównaniu z etykietą wyniosła
+0,46 punktu, z rejestru badań. Aktywacja w porównaniu z generyczną
specyficznością też ma +0,46 punktu, drugi kontrast o tej samej liczbie, a
rejestr badań w tym pakiecie podaje obie liczby obok siebie. Oszacowania
pochodnego z ich łączenia tu nie podano. Wersja danych eksperymentu 6 jest
nierozstrzygnięta, więc wspólnej wersji danych za obiema liczbami jeszcze nie ustalono, a wniosek inferencyjny i twierdzenie o udziale w zysku są poza tymi
liczbami. Dla NAME_ONLY w porównaniu z etykietą audyt daje +0,25 i +0,40 punktu,
a obie wartości pozostają bez przypisania do eksperymentu w tym zapisie. Przy
definicji nieustalonej zostawiamy je tak. Wniosku z kolejności tu nie dokładamy.
Audyt C4 podaje dla obu wartości przedziały częściowe z zapisanymi górnymi
granicami, a dolnej granicy, poziomu, testu ani rodziny porównań przy nich
brakuje. Te częściowe przedziały pomijamy tu według reguły selekcji powyżej.
Reguła pokazuje przedział z zapisanym poziomem, a pomija przedziały bez poziomu.
Wartości te są oszacowaniami z 24 briefów, niczym mocniejszym. Sprzeczna i
nieustalona definicja warunku sprawia, że pytanie o samo nazwisko pozostaje
nierozstrzygnięte w żadną stronę, a wartości po korekcie w tej sekcji nie
pokazujemy, a sekcja daje 11 wartości punktowych. Dokumenty w pakiecie podają rodzinę porównań raz jako 6 kontrastów, raz jako 8. Przeliczenie po zobaczeniu wyników daje 9. Uzgodnienia tych trzech liczb w pakiecie brakuje. Jeden wnioskowany
warunek jest w tekście nienazwany i pominięty, więc selekcja jest niepełna, a
wycofane wartości po korekcie tekst pomija, bo ich jednostek, skali i rodziny
porównań źródło nie podaje w jednym miejscu.

Równoważności każdego pokazanego kontrastu pilotażu jeszcze nie ustalono, a wyniku
testu równoważności ani decyzji w tym tekście głównym nie pokazujemy, a
marginesu ustalonego przed danymi dla tych kontrastów w tym pakiecie nie
pokazano. Audyt nazywa procedurę TOST, dwa testy jednostronne równoważności, dla
kontrastu oparcia na osobie, a jej margines 0,5 był post hoc, a źródło pomija wynik i
decyzję dla tej procedury. Metoda w porównaniu z generyczną specyficznością to
inny kontrast. Dla tego kontrastu audyt podaje przedział od -0,19 do +0,75 na 24
briefach, a rejestr badań zapisuje jego poziom jako 95 procent. Modelu
przedziału źródło nie pokazuje, a przedział sięga poza 0,5, ale ten margines
należał do kontrastu oparcia na osobie. Kontrast oparcia na osobie ma więc tylko oszacowania z pliku audytu. Szacunek kontrastu metody i jego przedział są w pliku audytu i w rejestrze badań. Cytujemy oba zapisy dla tego szacunku i przedziału. Szacunek ten metody od generycznej specyficzności nie oddziela i ich
równoważności nie ustala.

Audyt pilotażu wydał werdykt FAIL i tę porażkę podajemy otwarcie. Audyt podaje
51 ataków, w trzech soczewkach, których ataki częściowo się nakładają, więc 51
to liczba ataków ze źródła, a nie niezależnych wad. Pakiet milczy o mianowniku
zaplanowanych, a jego weryfikacja jest niemożliwa, a nagłówek był silniejszy,
niż pozwalały oszacowania ze źródła, a jedno twierdzenie o generycznej
specyficzności było sprzeczne z oszacowaniami punktowymi. Rodzina porównań
różniła się między dokumentami, a w pakiecie przygotowanym do depozytu brakowało wymaganych plików spoza pakietu. Wyliczenie to jest przy tym częściowe, a audyt podaje
też sprzeczne ustalenia o odporności w trzech dziedzinach po 8 briefów.
Zapisuje mianownik przypadków zaślepienia oceniających i zakazu nazw. Inne źródło temu mianownikowi zaprzecza i podaje 0 z 48, przy 96 generacjach z nazwiskiem. Audyt podaje też sprzeczne liczby długości wyjścia dla eksperymentu 6. Każda z tych spraw dotyczy
liczb powyżej, a zamrożonego planu i rejestru bramki tego audytu w tym pakiecie
brakuje, raport audytu nie podaje wersji kanonu dla werdyktu, a druga bramka po
naprawie jest tu tak samo nieudokumentowana. Statusu podanego werdyktu nie
uznajemy więc ani dla audytu, ani dla drugiej bramki, a rozstrzygnięcie to
obowiązuje w tej sekcji, sekcji 4, streszczeniu i rejestrze twierdzeń.
Historycznie depozyt pilotażu wstrzymano po audycie z werdyktem FAIL, a
wstrzymanie to jest zdarzeniem, nie werdyktem, który ten pakiet dokumentuje.
Oczekiwania wobec późniejszych wersji są osobno w sekcji 8, a silniejsze
twierdzenie wymaga rozstrzygającej wersji danych, nowych briefów, nazwanych
modeli generatora i oceniających, podanego modelu przedziału i oceniającego
modelu spoza rodziny generatora.

### Późniejsze sprawdzenia oceniania i trudności zadań

Po pilotażu przyszło małe sprawdzenie etykietowania. Dwie ślepe osoby etykietujące z tego samego modelu przeczytały 24 pary, a każda para trzymała jedno twierdzenie i jeden cytowany fragment, bez etykiet autorskich i bez werdyktów programu oceniającego. Zgodziły się ze sobą w 24 na 24 pary. Zgodność dwóch osób etykietujących z jednego modelu jest zgodnością nawyków czytania. Niezależnością nie jest i prawdą też nie jest. Każda osoba etykietująca zgodziła się z etykietami autorskimi w 22 na 24 pary. Dwie różnice to G01 i G10. W G01 fragment nazywa wersję i zostawia twierdzenie o wydaniu bez stwierdzenia. W G10 fragment mówi, że hash jest wymagany, i zostawia program oceniający bez nazwy jako stronę wymagającą. Obie osoby oznaczyły G01 i G10 jako niepewne. Ludzkiej osoby etykietującej nadal brakuje. Ludzkiej rozjemczyni dla G01 i G10 też nadal brakuje, więc żadnej strony nie nazywamy prawą.

Program oceniający trafił 20 na 24 pary wobec etykiet autorskich i 20 na 24 pary wobec wspólnych etykiet osób etykietujących. Ta sama suma ukrywa zmianę błędów. Wobec wspólnych etykiet dał 4 fałszywe alarmy i 0 fałszywych przeoczeń. Fałszywy alarm znaczy tu, że program powiedział, iż fragment wspiera twierdzenie, a etykiety osób etykietujących mówiły, że nie wspiera. Program ma też 143 testów jednostkowych i wszystkie 143 przechodzą, w tym 10 testów z rundy 11, 9 testów z rundy 12, 8 testów z rundy 14 i 5 testów z rundy 17, po naprawach z tych rund. Listy napraw zostają skończone, więc następna forma naprawionej klasy nadal może przejść. Zapisane sondy atakujące program nadal oblewają 19 z 22, a 3 z 22 przechodzą na nazwanych granicach S4, S5 i S16. Klasy 11 i 12 są granicami kontraktu, nie naprawami listą: fałszywe zdania poza listą claims są niewidoczne (S4), claim nie musi występować w odpowiedzi (S5), zakres jest deklaracją autorki wiersza (S16), a PASS znaczy, że wiersz jest wewnętrznie spójny, nie że źródło istnieje. Spójnie sfabrykowane zdarzenie, wyjście i fragment nadal przechodzą, bo pochodzenie spoza wiersza nie jest sprawdzane. Przechodzące testy jednostkowe obok oblewających sond są dokładnie powodem, dla którego podajemy obie liczby. Żadna z tych liczb nie mierzy, czy research-first poprawia pracę.

Trudność zadań oblała kalibrację dwa razy. W pierwszej puli zadań kalibracyjnych z pakietami źródeł cztery ramiona zdobyły po 40 na 40. W drugiej puli jedyne uruchomione przez nas ramię zdobyło 40 na 40, a pozostałych ramion na tej puli nie uruchomiłyśmy. Wynik na suficie nie rozdzieli jednej kolejności od drugiej, więc pierwszą pulę odrzuciłyśmy do porównania i z drugiej puli też nie twierdzimy rozdzielenia. Test zastępczy jest zaprojektowany i na razie jest tylko projektem. Trzyma 16 briefów z prawdziwej pracy badawczej i ślepą rubrykę oceniania z wynikami od 0 do 2 na każdy wymiar. Każda nazwana osoba praktykująca ma teraz artefakt pasujący do roli metody w briefie, 16 na 16, przy 0 niepewnych i 0 oblewających to dopasowanie. Dopasowanie to nie pokrywa mocnego twierdzenia klienta z briefu. Projekt zapieczętowanych niezależnych dossier źródeł i ludzkich osób etykietujących teraz istnieje, z polami, rozdzielonymi rolami, pieczęcią przed każdym przebiegiem i scenariuszami minut. Przy 12 minutach na przydział pilot z kalibracją wychodzi 2688 minut przed adjudykacją i pracą nad dossier, a ocenianie planowanego gridu wychodzi 13056 minut. To scenariusze planistyczne, nie zmierzony koszt. Same dossier stoją na 0 na 16. Ludzkich osób etykietujących jest 0. Dopóki dossier i osoby etykietujące nie istnieją, 16 briefów niczego nie mierzy i żadnego wyniku z nich nie podajemy.

Pisany protokół tego porównania, wersja 12, nosi też twardą liczbę przeciw sobie. W 6 symulowanych komórkach decyzyjnych, przy 120 zadaniach, najmniejsza moc przedziału decyzyjnego, przedziału BCa, wynosi 0,0345. BCa nazywa przedział bootstrapowy z korektą obciążenia i przyspieszeniem, a moc znaczy tu szansę, że reguła decyzyjna wykryje symulowany zysk. Podłoga planistyczna wpisana w protokół w wersji 12 to 0,024, po odjęciu zapasu 0,010 od tej najmniejszej mocy i zaokrągleniu wyniku w dół. Wersja 12 tej mocy nie podnosi. Zmienia to, kto może znać nonce przed pulą i co odrzucenie może jeszcze kupić. Autorka nigdy nie trzyma udziału. Holderów jest 3, każdy niezależny od autorki i od pozostałych, a każdy udział niesie co najmniej 128 bitów. Dowolne 1 albo 2 udziały nie dają nonce, więc wiedza o nonce przed pulą wymaga koluzji wszystkich 3 holderów z autorką. Oświadczenia nie dowodzą braku nieformalnej koluzji. Reguła podnosi jej koszt do 3 osób i nie dowodzi niewinności. Każde odrzucenie narzędzia kończy teraz przebieg od razu. Żadne dalsze wywołanie nie następuje, żadna końcowa odpowiedź modelu nie jest przyjęta ani wydana, tekst modelu po odrzuconym zdarzeniu jest odrzucany nieczytany przez ścieżkę punktacji, a wynik jest kanonicznym wstrzymaniem. Fakt odrzucenia dalej coś modelowi zdradza. Protokół tego nie ukrywa. Usuwa każde miejsce, w którym tę wiedzę można by wydać w odpowiedzi. W tym symulowanym świecie 120 zadań wykrywa prawie nic. Liczbę trzymamy w protokole zamiast zaokrąglać ją w niebyt, a każde twierdzenie z takiego przebiegu musiałoby najpierw przetrwać tę podłogę.

### Trzy sprawdzenia nocne, dwa sufity i pilotaż pod nimi

W nocy poszły trzy sprawdzenia. Pierwsze dwa nie rozdzieliły niczego.
Trzecie zmieniło pulę zadań na świeże fakty, przy których punkt
odniesienia spadł pod bramkę sufitu, a ramię research odpowiedziało
na swoje fakty docelowe, na miarach, które nie są jedną wspólną miarą. To jest wynik i jest mniejszy, niż sugeruje ich
rozmiar.

Pierwszy test trzymał 600 wymian w 2 falach. Każda fala trzymała 75
fikcyjnych zadań z dołączonym fragmentem źródła, a każde zadanie szło w
4 ramionach, więc każda fala trzymała 300 wymian, a każde ramię
trzymało 150 wymian przez 2 fale. Ramiona to instrukcja research,
instrukcja persony, instrukcja generycznej specyficzności i instrukcja
prozy. Każde ramię dostało fragment źródła w prompcie. Ramiona
prowadziły osobne sesje subagentek, wszystkie z 1 rodziny modelu, a
ludzkich osób etykietujących było 0.

Wszystkie 4 ramiona uderzyły w sufit. Research zdobyło 150 na 150,
persona zdobyła 150 na 150, generyczna specyficzność zdobyła 150 na 150,
a proza zdobyła 150 na 150. Liczba prozy wymaga jawnej korekty, bo
wcześniejszy rachunek stawiał prozę poniżej reszty. W pierwszej fali 9
odpowiedzi oblało sprawdzenie słów kluczowych, a po przeczytaniu były
to poprawne odmowy odpowiedzi: fragment nie niósł odpowiedzi i odpowiedzi tak
właśnie mówiły. W drugiej fali proza zdobyła 75 na 75 według
udokumentowanego scorera. Liczona znaczeniem zamiast słowem kluczowym
proza stoi na 150 na 150 razem z resztą. To przeliczenie oceniał 1
model z tej samej rodziny co ramiona, przy 0 ludzkich osób
etykietujących, więc jest odczytem, nie niezależnym werdyktem.
Wcześniejszy rachunek niósł też 70 na 75 dla prozy w drugiej fali, a
takiego deficytu w plikach wymian nie ma, bo proza zdobywa tam 75 na
75 słowem kluczowym i znaczeniem. Z tamtej luki 14 9 było artefaktem
programu oceniającego, a 5 liczbą bez pokrycia w danych. Obok tego testu istnieje
dalszych 300 wymian syntetycznych. Te wymiany napisał według
scenariusza jeden model, więc dowodem nie są i żadna liczba z nich do
tej sekcji nie wchodzi.

Sufit jest wynikiem i jest też granicą. Przy źródle w każdym prompcie
zadanie prosiło o pracę, którą fragment już niósł, a 4 z 4 ramion nie
zostawiły nad swoim wynikiem miejsca, w którym różnica mogłaby się
pokazać. Test nie pokazuje więc przewagi instrukcji research nad
instrukcją persony, nad generyczną specyficznością ani nad instrukcją
prozy. Nie pokazuje też straty. Remis na górze łatwego testu nie jest
dowodem, że ramiona są równe przy trudniejszej pracy. Jest dowodem, że
ten zestaw zadań nie umiał ich rozdzielić.

Drugi test zabrał więc źródło z promptu. Trzymał 40 trudniejszych
zadań, każde w tych samych 4 ramionach, razem 160 wymian w 2 falach po
80. Ramiona znowu zremisowały. Research zdobyło 40 na 40, persona
zdobyła 40 na 40, generyczna specyficzność zdobyła 40 na 40, a proza
zdobyła 40 na 40, przy każdej różnicy parami 0,0 punktu procentowego.
Zadania nadal mieściły się w tym, co model już wiedział, więc sufit się
przesunął i został sufitem. Ludzkich osób etykietujących znowu było 0,
oczekiwane odpowiedzi były zastępczymi etykietami pisanymi przez
autorkę zadań, a ramiona, autorka zadań i scorer pochodziły z 1 rodziny
modelu. Wspólne ślepe punkty mogą podnosić każdy wynik razem i
spłaszczać różnice, a nic w tym projekcie tego nie wyklucza.

Drugi test zmierzył jedną rzecz, której pierwszy nie mógł: koszt.
Ramię research wykonało 48 wywołań narzędzi i 43 zdarzenia retrieval
przez swoje 40 wymian, 1,20 wywołania narzędzia i 1,08 zdarzenia
retrieval na poprawną odpowiedź, i zyskało za nie 0 poprawnych
odpowiedzi, bo przy suficie zysku nie było gdzie pokazać. Pozostałe 3
ramiona wykonały 0 wywołań narzędzi. W znakach na poprawną odpowiedź
generyczna specyficzność kosztowała 542,93, research kosztowało 621,28,
persona kosztowała 688,63, a proza kosztowała 784,58. Znaki to proxy,
nie tokeny, a ani czasu ściennego, ani tokenów nie zapisano, więc pełny
rachunek kosztu zostaje otwarty, a C9 zostaje nierozstrzygnięte. Liczby
mówią rzecz wąską: na zadaniach, na które model umiał już odpowiedzieć,
retrieval nie kupiło nic i nadal wystawiło rachunek.

Oba testy rozmijają się też z pytaniem, któremu miały służyć. Q0 z
sekcji 1 porównuje 3 kolejności: research-first, persona-first i
proza-first. Te testy prowadziły 4 ramiona, bo generyczna
specyficzność weszła jako czwarte ramię. To czwarte ramię odpowiada na
węższe pytanie o detal bez nazwanej osoby, a samo Q0 zostawia
nietknięte. Pod liczbą ramion siedzi głębszy rozjazd. Research-first,
tak jak definiuje je sekcja 1, czyta źródła pierwotne przed szkicem. W
pierwszym teście nikt przed szkicem niczego nie czytał, bo źródło
przyjechało w prompcie dla wszystkich 4 ramion. W drugim teście ramię
research naprawdę pobierało, ale na zadaniach, które pobrania nie
potrzebowały. Zmieniało się brzmienie instrukcji i użycie narzędzi, nie
kolejność czytania wobec szkicu przy pracy, przy której czytanie ma
znaczenie. Kto nazwie którykolwiek wynik testem kolejności, ten
przypisze projektowi mechanizm, którego projekt nigdy nie włączył.

Lektura za tym artykułem ma prosty niedobór tego samego rodzaju. Pełne teksty otwierano
przez nocne tranże, a obejrzana część każdego tekstu była częściowa,
liczona w liniach obejrzanych wobec linii wyciągniętych w zapisie
każdej tranży. Liczba stron zbudowana z tego materiału wymyśliłaby
mianownik, więc żadnej sumy stron tu nie twierdzimy. Luki lektury
nazwane w Aneksie A stoją, jak stały.

Nic w tej sekcji nie rusza bramki. Kompletność rejestrów bramki stoi na
BLOCKED dla 3 z 3 rejestrów, a ostatni PASS w każdym rejestrze cytuje
dowód przy 0 z 9 ataków, więc żadnego PASS z nich dla tego tekstu też
nie twierdzimy. Pierwsze dwa testy nocne dokładają 600 wymian, potem dalszych 160, i
2 sufity. Werdyktu z tego nie ma, pełnej ceny też nie, a Q0 dalej czeka.
Test, który może rozdzielić ramiona, musi zacząć pod sufitem, na
zadaniach, na które model nie umie odpowiedzieć z pamięci. Trzecie
sprawdzenie spróbowało dokładnie takiej puli.

Trzecie sprawdzenie zmieniło pulę zadań zamiast ramion. Trzymało 16
świeżych zadań o faktach z 2026 roku spoza pamięci modelu, w 3 ramionach bez
wyszukiwania źródeł w 1 sesji, a potem w ramieniu research w osobnej
sesji, razem 64 wymiany. 3 ramiona bez retrieval
zdobyły, w rubryce 4 sprawdzeń na zadanie, 0,5469 dla persony, 0,5781
dla prozy i 0,4219 dla generycznej specyficzności. Ścisły sukces to
5 z 16, 6 z 16 i 2 z 16 w tej samej kolejności, rubryka dawała podłogę
zakresu 0,25 nawet błędnej odpowiedzi, która nazwała swoją
niepewność, a błędy fatalne liczyły 11 z 16, 10 z 16 i 14 z 16.
Najlepszy punkt odniesienia
stał więc na 0,5781, poniżej bramki sufitu 0,85 podanej w
protokole, więc ta pula mogła rozdzielić ramiona, a wcześniejsze pule
nie mogły. Ramię research, uruchomione w osobnej sesji z obowiązkowym
wyszukiwaniem źródeł i bez dostępu do odpowiedzi wzorcowych,
odpowiedziało poprawnie na pytany fakt docelowy w 16 z 16 zadań, gdy
policzono je po przebiegu wobec odpowiedzi wzorcowych w sesji
koordynującej, 1 model z tej samej rodziny, z definicjami faktu
docelowego w pliku zadań cytowanym na końcu tego artykułu. Nie niosło pola
niepewności, więc sprawdzenie zakresu z rubryki punktów odniesienia
nie ma odpowiednika w jego odpowiedziach, a średnie punktów
odniesienia i rachunek research nie są jedną wspólną miarą. Jego rachunek to 83 wywołania narzędzi, 50 wyszukań i 33 otwarte
źródła, czyli 5,19 wywołania narzędzia na odpowiedź poprawną co do
faktu docelowego wobec 0 dla każdego ramienia odniesienia. Rachunek 83
wyłącza 1 wywołanie rozruchu w tej sesji, a wyszukiwanie odpowiedzi
wzorowych za pilotażem jest niepoliczone po stronie punktów
odniesienia, więc porównanie kosztu jest asymetryczne w obie strony. Czytaj tę różnicę razem z jej
granicami. Odpowiedzi wzorcowe to etykiety zastępcze z 1 sesji, ludzkich osób
etykietujących było 0, 3 ramiona odniesienia napisano w 1 sesji przed
pobraniem wzorca, a zadania mierzą pakiet dostępu do wyszukiwania źródeł plus
instrukcji research na świeżych faktach. Nie izolują kolejności słów, a
16 zadań nie uniesie twierdzenia ogólnego. Uniosą węższe i nadal
użyteczne: gdy odpowiedzi nie ma w pamięci, obowiązkowy retrieval
znalazł ją 16 razy na 16, a zgadywanie bez wyszukiwania źródeł w warstwach tożsamości i liczby
wymyślało zwycięzców, tytuły, wyniki i kursy walut.

Czwarte sprawdzenie uruchomiło zestaw główny: 128 świeżych zadań z
2026 roku w 4 ramionach po 128, razem 512 wymian, autorki zadań, sesje odpowiedzi i ocenianie zapisane jako osobne sesje,
odpowiedzi wzorcowe zapisane jako zapieczętowane przed sesjami odpowiedzi.
Wspólny scorer regex dał ścisły fakt docelowy: research 111 na 128,
persona 40 na 128, proza 37 na 128 i generyczna specyficzność 42 na
128. Audyt semantyczny znalazł potem wszystkie 17 porażek regex
research semantycznie poprawne, polską negację, jednostki i parafrazę,
których regex nie widział, a losowa próbka 20 ścisłych sukcesów
punktów odniesienia trzymała 19 prawdziwych i 1 graniczny fałszywy.
Raportujemy rachunek regex jako główny i audyt obok niego, nie
poprawione 128 na 128, bo audytowano tylko 64 ze 111 sukcesów research, wszystkie 64 semantycznie poprawne wobec wzorca zastępczego, a próbka to nie pełny zestaw.
Research kosztował 275 wywołań narzędzi, 2,48 na odpowiedź ścisłą
według regex, wobec 0 zapisanych wywołań retrieval w punktach odniesienia, z definicji ramienia. Różnica sparowana wobec
najlepszego punktu odniesienia, generycznego, to 53,91 punktu
procentowego według regex. Przedziały Wilsona 95 procent, zadanie jako jednostka wnioskowania, to 0,7976 do 0,9154 dla research, 0,2387 do 0,3973 dla persony, 0,2176 do 0,3728 dla prozy i 0,2528 do 0,4134 dla generycznego, przedział różnicy sparowanej około 43,5 do 64,3 punktu procentowego, najlepszy punkt odniesienia wybrany z rodziny 3 porównań bez korekty, a różnica przeszła próg praktyczny
10 punktów procentowych ustalony w protokole, który nie niósł progu
kosztu. Warstwy research: tożsamość 47 na 48, liczba 41 na 48,
negacja 11 na 16 i brak w zakresie 12 na 16. Pierwsza próbka audytu to 20 ze
119 ścisłych sukcesów punktów odniesienia. Drugi audyt, seed
2026123105, objął potem komórki nieobjęte pierwszym: 32 ze 111
sukcesów research, wszystkie 32 semantycznie poprawne wobec wzorca
zastępczego, 0 fałszywych sukcesów w tej próbce, oraz 48 porażek
punktów odniesienia, po 16 z persony, prozy i generycznego, z
których 3 były fałszywymi porażkami, 5 granicznymi, a 40 błędnymi.
Jedna audytorka modelowa, 0 ludzkich osób etykietujących, wzorzec
niezweryfikowany ponownie w źródłach zewnętrznych i żaden
skorygowany wynik pełnego zestawu policzony z próbki, więc audyt
nie koryguje różnicy. Trzeci audyt, seed 2026123107, objął potem pule sukcesów jeszcze raz, bez powtarzania audytowanych rekordów: 32 kolejne sukcesy research, wszystkie 32 semantycznie poprawne, oraz 48 kolejnych sukcesów punktów odniesienia, po 16 z persony, prozy i generycznego, z których 46 było poprawnych, 2 graniczne, a 0 błędnych. Czwarty audyt, seed 2026123108, objął potem pule porażek punktów odniesienia bez powtarzania audytowanych rekordów: 96 kolejnych porażek punktów odniesienia, po 32 z persony, prozy i generycznego, z których 7 było semantycznie poprawnych mimo porażki regex, 6 granicznych, a 83 błędne. Piąty audyt objął potem spisowo każdy pozostały sukces, bez powtarzania audytowanych rekordów: wszystkie 47 pozostałych sukcesów research, wszystkie 47 semantycznie poprawne, oraz wszystkie 51 pozostałych sukcesów punktów odniesienia, 16 persony, 16 prozy i 19 generycznego, z których 50 było poprawnych, 1 graniczny, a 0 błędnych. Szósty audyt objął potem spisowo każdą pozostałą porażkę punktów odniesienia, bez powtarzania audytowanych rekordów: wszystkie 121 pozostałych porażek punktów odniesienia, 40 persony, 43 prozy i 38 generycznego, z których 8 było semantycznie poprawnych mimo porażki regex, 22 graniczne, a 91 błędnych. Skumulowanie audytowanych stoi 512 z 512 wymian, wszystkie 111 ze 111 sukcesów research z 0 fałszywych sukcesów, wszystkie 17 ze 17 porażek research jako fałszywe porażki, wszystkie 119 ze 119 sukcesów punktów odniesienia ze 115 prawdziwymi, 4 granicznymi i 0 błędnych oraz wszystkie 265 na 265 porażek punktów odniesienia z 18 fałszywymi porażkami, 33 granicznymi i 214 błędnymi, nadal audytorzy modelowi jednej rodziny, 0 ludzkich osób etykietujących i wzorzec niezweryfikowany ponownie w źródłach zewnętrznych. Skumulowane porażki punktów odniesienia per ramię to persona 4 fałszywe porażki, 11 granicznych i 73 błędne z 88, proza 8, 7 i 76 z 91 oraz generyczny 6, 15 i 65 z 86. Semantycznie skorygowany wynik pełnego zestawu, graniczne nigdy niepoliczone jako poprawne, to research 128 na 128, persona 43 na 128 z 12 granicznymi, proza 43 na 128 z 9 granicznymi i generyczny 47 na 128 z 16 granicznymi, różnica research minus generyczny 81 na 128, czyli 63,28 punktu procentowego, wobec 53,91 z regex. To 128 na 128 znaczy zgodność z zastępczym wzorcem w tym zestawie, nie prawdę o świecie, a kryterium granicznych mogło dryfować między tranżami audytu. Średnia długość odpowiedzi to 215,6 znaku dla research, 94,9 dla persony, 156,9 dla prozy i 100,8 dla generycznego. Poza zakresami rerunu rachunek regex to research 64 na 80 wobec generycznego 32 na 80, różnica 40,0 punktu procentowego. Rachunek wywołań wyłącza wyszukiwanie wzorca, rerun, audyt, autorstwo wzorca i wzorców regex, sesje null i ocenianie,
czasu i tokenów nie mierzono, a 275 wywołań to samo-raporty
wykonawców bez logów. Granice stoją: wzorzec zastępczy, 18 na 128 rekordów wzorca niepierwotnych, 10 wtórnych, 6 danych urzędowych i 2 inne, 0 ludzkich osób etykietujących, jedna rodzina modelu, Muse Spark, część wzorca z fragmentów źródeł pierwotnych po
odpowiedziach limitu zapytań, liczba niezapisana w pliku wzorca, i błąd składania pytań naprawiony
rerunem research 48, persona 48, generyczny 16 i proza 0 zadań w
sesjach zapisanych jako świeże. Separacja sesji i zapieczętowany wzorzec to zapisy
koordynatorki bez identyfikatorów sesji w danych. To unosi
pakiet retrieval plus instrukcja na świeżych faktach. Nie izoluje
kolejności słów i nie dowodzi skuteczności ogólnej.

Piąte sprawdzenie próbowało rozdzielić retrieval od kolejności, bo czwarte łączyło dostęp do retrieval, obowiązkowe wyszukiwanie, zamrożone kryteria i konsekwencję bramki w jeden pakiet. Objęło 32 świeże zadania z 2026 roku w 4 ramionach: RR, kolejność research z obowiązkowym retrieval; PR, kolejność prozy z obowiązkowym retrieval; R0, kolejność research z zakazanym retrieval; oraz P0, kolejność prozy z zakazanym retrieval. RR zdobyło 32 na 32, a PR zdobyło 32 na 32, natomiast R0 zdobyło 0 na 32, a P0 zdobyło 0 na 32, wstrzymując się w każdym zadaniu bez retrieval. Kolejność wewnątrz retrieval, RR minus PR, wyniosła 0,00 punktu procentowego. To poniżej falsyfikatora 10 pp zadeklarowanego w protokole, więc falsyfikator nie przeszedł, a twierdzenie o kolejności zostaje w tym zakresie niewspierane, niezależnie od efektu pakietu w czwartym sprawdzeniu. Protokół nie ma kotwicy zewnętrznej ani hasha sprzed danych dla własnych bajtów, gold ani pytań, więc według naszej własnej normy czas tej deklaracji to deklaracja autorki, niedowodliwa z plików, i nie nazywamy jej predeklarowaną w sensie zakotwiczonym. Kontrast retrieval wyniósł 100,00 pp, ale łączy dostęp do retrieval z instrukcją abstynencji wobec świeżych faktów, więc pokazuje, że wyszukiwanie plus odpowiedź wygrały tu z abstynencją, i nie szacuje ogólnej korzyści z retrieval ani wyniku pamięci przy wymuszonym zgadywaniu. Zapisany koszt to 32 wywołania narzędzi w RR i 33 wywołania narzędzi w PR. Czas jest niezmierzony: sekundy elapsed stoją na 0 we wszystkich 128 wierszach odpowiedzi i w plikach nie przetrwał żaden zapis zegara runnerów. Tokeny to estymata tylko na polu odpowiedzi, znaki podzielone przez 4, więc żadna z tych liczb nie jest kosztem całkowitym. Ocenianie dopasowywało alias tylko na granicach tokenów po korekcie pierwotnego scorera podłańcuchowego błędnie nazwanego strict, a liczby po przeliczeniu się nie zmieniły. Granice są proste: wzorzec zastępczy z zapieczętowaniem niedowodliwym z plików, bo nie ma hasha zapieczętowania, logu dostępu ani identyfikatorów sesji runnerów, więc to, że runnerzy widzieli tylko pytania, to zapis koordynatorki, a przeciek nie jest ani udowodniony, ani wykluczony; wykonanie kolejności tak samo niezweryfikowalne, bo wiersze odpowiedzi nie mają kryteriów, ledgera, draftu, pola ramienia ani identyfikatora sesji, a pliki odpowiedzi R0 i P0 są identyczne co do bajta, więc dwa ramiona bez retrieval są w danych nieodróżnialne i kopia jednego pliku dałaby ten sam wynik; 0 ludzkich osób etykietujących; jedna rodzina modelu; oraz sufit w obu ramionach z retrieval wobec podłogi w obu ramionach bez retrieval, co nie zostawia wariancji, w której efekt kolejności mógłby się pokazać. To sprawdzenie nie pokazuje, że kolejność nigdy nie ma znaczenia. Nie pokazuje też, że ma.

## 4. Bramka i jej autorki: projekt nieudowodniony

Metoda zatrzymująca tylko cudze twierdzenia jest niepełna, więc bramkę określamy
przez to, co robi po werdykcie FAIL. Sekcja ta opisuje projekt, a nie
udowodniony mechanizm, bo nie pokazałyśmy, że projekt działa w praktyce na tym
pakiecie ani na innym. Czasowniki poniżej nazywają wymagania projektu, a nie
raport, że obecny pakiet już je spełnia, i obecne rejestry bramki w tym pakiecie są niekompletne. Ich kompletność ma więc werdykt BLOCKED, co zapisuje Aneks A. Obejścia dalej
istnieją, a listę ich podajemy po opisie projektu, bo projekt z nazwanymi
dziurami jest tu twierdzeniem i nic mocniejszego nie twierdzimy. 

### Plan, recenzentki i werdykt

Ataki planujemy
i zamrażamy plan przed wykonaniem. Recenzentka w każdym ataku cytuje artefakt i
podaje własny scenariusz porażki, odrębny od scenariuszy pozostałych ataków, a
trywialny duplikat, ta sama wada pod etykietą innej klasy, nie liczy się ani do
minimum, ani do pokrycia klasy. Recenzentkami są co najmniej dwie subagentki,
które nie pisały ani artefaktu, ani badań, na których się opiera, a każda pracuje osobno. Wpis każdej recenzentki zawiera identyfikatory sesji, modelu i transkryptu. Każdy brief zawiera artefakt, twierdzenie albo decyzję pod
atakiem i klasy obowiązkowe ataków. W briefie nie ma transkryptu wykonawczyni, oczekiwanego werdyktu ani dyspozycji ataków przygotowanej przez koordynatorkę.
Zamrożony plan zapisuje wybór recenzentek i każdy brief, żeby ten wybór dało się
zaatakować. Klasy obowiązkowe obejmują twierdzenie główne i nagłówek, dowód i
dane, metodę i identyfikację, cytowania i proweniencję oraz powierzchnię depozytu, publikacji i OPSEC (bezpieczeństwo operacyjne). Werdykt to PASS, FAIL albo
BLOCKED (zatrzymanie do naprawy) dla dokładnego odcisku pliku artefaktu, z mianownikiem ataków wykonanych na zaplanowane. PASS wymaga kompletnego mianownika, pokrycia każdej klasy obowiązkowej i braku ataku FAIL dla artefaktu o dokładnym odcisku zgłoszonym do bramki. Minimum jest liczbowe. Liczba ataków zaplanowanych i liczba ataków wykonanych sięgają co najmniej największej z trzech wartości. Wartości te to 3, liczba klas obowiązkowych i minimum dziedzinowe. Na każdą klasę obowiązkową przypada co
najmniej jeden wykonany atak, a plan 2/2, którego ataki noszą etykiety
wszystkich klas, tego minimum dalej nie spełnia. Skill dziedzinowy może to
minimum podnieść, a zamrożony plan podaje podniesioną wartość przed atakami.
Tutaj pięć klas obowiązkowych ustala próg, więc PASS wymaga co najmniej pięciu
ataków zaplanowanych i pięciu wykonanych. Po werdykcie FAIL depozyt, zgłoszenie, publikacja i promocja czekają na naprawę, nowy odcisk pliku i świeży atak we wszystkich klasach obowiązkowych. Przekroczenie czasu oczekiwania
(timeout), błąd parsowania planu, aneksu, raportu albo wpisu i nieobecny raport
oznaczają BLOCKED, a BLOCKED zatrzymuje też zapis normy, jak podaje koniec tej
sekcji. Zgodę trzeba zapisać jasno. Tylko Paulina może uchylić bramkę, jawnie i dla nazwanego zakresu, z jej dokładnymi słowami podanymi. Czas uchylenia poprzedza krok, który uchylenie obejmuje. Werdykt jest zapisywany przed depozytem, przy artefakcie, a Aneks A opisuje pola rejestru i
znane luki. Pełna definicja mieści się w tej sekcji i Aneksie A. Definicja ta
jest zgodna z kanonem bramki w wersji 1.2.0, o odcisku sha256 ciała kanonu
e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96. Recenzentki
czytają kanon w całości przed planem ataków. Brak dostępu do kanonu, niezgodny
odcisk kanonu i nieznana wersja kanonu oznaczają BLOCKED. Blok lokalny może tę
definicję zaostrzyć, a osłabienie jej blokiem lokalnym daje BLOCKED i nigdy PASS
z samego bloku lokalnego, a streszczenie tej definicji też podlega tej samej regule,
więc osłabienie streszczeniem też daje BLOCKED. Rozjazd bloku lokalnego z
kanonem wpisujemy do raportu, a obowiązuje wtedy reguła ostrzejsza. Zamrożony
plan wylicza zaplanowane ataki, z klasą każdego ataku, a wylicza też
recenzentki, briefy, odcisk artefaktu i czas zamrożenia ze strefą czasową.
Kryteria PASS, FAIL i BLOCKED też należą do tego planu. Odcisk planu wpisujemy
do rejestru przed atakami i kotwiczymy go poza rejestrem przed pierwszym
atakiem, więc plan spisany po atakach nie uzyska wstecznie wcześniejszego czasu zamrożenia. Atak usunięty zostaje w mianowniku zaplanowanych jako niewykonany.
Aneks zapisany przed wykonaniem dodanego ataku, z odciskiem zakotwiczonym poza
rejestrem przed tym atakiem, podnosi mianownik. Aneks nie usuwa żadnego
zaplanowanego ataku. Null aneksu liczy się tylko, gdy zamrożony plan dodanego
ataku nie wymienia, a mianownik nadal równa się liczbie zamrożonej. Recenzentki
podają najpierw inwentarz zakresu, jednostki artefaktu, które runda miała
pokryć. Potem podają, co z tego inwentarza sprawdziły w całości, co pominęły i
dlaczego. Ten mianownik pokrycia nazywa każde pominięcie wobec inwentarza, więc
próbka bez niego nie przechodzi. Dyspozycja zapisuje, co poprawiłyśmy, co
odrzuciłyśmy i dlaczego. Odrzucenie ataku wymaga dowodu i nie kasuje werdyktu
FAIL, a streszczenie albo lista indeksu, która ten warunek gubi, osłabia
definicję i daje BLOCKED. FAIL z dowodem dalej blokuje zaliczenie tej wersji,
cokolwiek powie większość. Po takim werdykcie zostaje naprawa i nowy odcisk albo uchylenie Pauliny. Przekroczenie czasu, błąd parsowania planu, aneksu, raportu
albo wpisu i nieobecny raport oznaczają BLOCKED, nigdy PASS, zgodę ani
ukończenie, a utracone tak pokrycie nie wraca. Atak zastępczy się nie liczy,
także od niezależnej recenzentki, a recenzentka zapasowa nazwana w planie jest
zastępstwem według tej reguły, więc jej atak mianownika ani pokrycia nie
przywraca. Zastępstwo koordynatorki albo autorki też zostawia BLOCKED. Artefakty
zostawione po przekroczeniu czasu weryfikujemy od zera. Tożsamość jednego
rejestru nazywa zamrożony plan, a wpis liczy się tylko w tym rejestrze, więc
drugi rejestr założony po werdykcie FAIL zaczyna nową historię i o pierwszym
niczego nie rozstrzyga. Przypadki poniżej oceniano według wcześniejszych albo
nienazwanych wersji kanonu, które podano dla każdego przypadku, więc definicja
jest późniejsza niż przypadki.



### Zmiana normy i nazwane obejścia

Bramka obejmuje też zmianę normy, na równi z depozytem. Chodzi o zmianę reguły,
która ma obowiązywać przy przyszłej pracy. Pełna bramka obowiązuje zawsze, gdy
taka reguła się zmienia, a lżejsza procedura pasuje tylko do małej odwracalnej
poprawki, która tę regułę zostawia w stanie dotychczasowym. Klasyfikujemy i
poprawkę, i serię, do której poprawka należy. Robi to osoba inna niż
wykonawczyni albo Paulina. Klasyfikatorka nie może być wykonawczynią, jej
subagentką ani współautorką poprawki. W briefie nie dostaje oczekiwanej
odpowiedzi. Jej tożsamość wpisujemy do rejestru, razem z jej niezależnością od
wykonawczyni. Pierwsza klasyfikacja wiąże. Nikt nie kupuje łagodniejszej u
kolejnej osoby. Odwołanie wymaga nowego dowodu. Odwołanie, dowód i wynik
zapisujemy w rejestrze. Każda klasyfikacja trafia do rejestru, korzystna czy
nie, zanim lżejsza procedura wejdzie w życie. Sama lżejsza procedura jest mała i
kompletna. Jedna recenzentka, która poprawki nie pisała, sprawdza ją. Każdą
zaplanowaną kontrolę wykonujemy, więc mianownik jest kompletny. Wpis rejestru
powstaje, zanim poprawka wyjdzie. Odwracalność testujemy na kopii. Sama
deklaracja odwracalności tu nie wystarcza. 

### Obejścia, które projekt zostawia otwarte

Projekt nie zamyka tych obejść, a
każde z nich pozostaje drogą obejścia bramki dla autorki albo wykonawczyni,
która chce wynik bez ataku. Konsultacje przed formalną klasyfikacją pozwalają
szukać życzliwej klasyfikatorki, bo nieformalne rozeznania nie wymagają wpisu w
rejestrze i nie zostawiają śladu do późniejszej agregacji. Tożsamość
klasyfikatorki jest w projekcie deklaracją, więc świeża instancja tego samego
systemu może zgłosić niezależność bez dowodu odrębności od autorek artefaktu.
Poprawka może zresetować tożsamość przez podział albo zmianę nazwy, a odwołanie
na podstawie nowych dowodów nie ma limitu ani testu nowości, który zamykałby
powroty. Pliki spoza rejestru mogą nieść normę, której nikt nie wpisuje, bo
zbiór żywych plików normatywnych nie ma niezależnego spisu, a obietnica
ujawnienia edycji zależy od kompletności tego spisu. Łańcuch odcisków bez
kotwicy zewnętrznej da się przepisać od zera, a kotwica wzięta po przepisaniu
zakotwiczy fałszywą głowę rejestru, a prawdziwa historia zniknie z zapisu.
Kwarantanna nie ma w projekcie maksymalnego terminu, jej wyjątku bezpieczeństwa jeszcze nie zdefiniowano, a pochodne po parafrazie albo z pamięci mogą wrócić bez
proweniencji. Lżejsza procedura może działać na trywialnym mianowniku, jej wymóg
wobec recenzentki jest słabszy niż wymóg wobec klasyfikatorki, a słowo mała nie ma progu rozmiaru ani efektu. Recenzentki mogą też nazwać wąski inwentarz zakresu, sprawdzić w całości małą część, pominąć resztę z powodami i nadal zaliczyć dokładny odcisk całego artefaktu. Projekt nie ustala reguły inwentarza całego artefaktu ani minimalnego pokrycia sprawdzonego w całości. Słabe ataki i życzliwy dobór recenzentek też zostają otwarte. W projekcie brakuje reguły siły ataku, puli recenzentek i reguły doboru. Pięć odrębnych trywialnych ataków, po jednym w każdej klasie obowiązkowej, mogłoby zaliczyć kompletny mianownik. Atestacja recenzentki też jest deklaracją. Pola wpisu zostawiają atestację bez wiązania ze zweryfikowaną sesją, modelem i transkryptem. Jedna operatorka mogłaby napisać dwa raporty recenzentek i poświadczyć dwa razy. Projekt kosztu ma własne dziury w sekcji 6, a pole mieszane rachunek tam zatrzymuje. Ułamek uwagi pola w tym szkicu nie ma, a zapis zegara sprawdza sam czas zegarowy. Czas agregacji, semantyczne kryterium serii i przypisanie czekania też pozostają nierozstrzygnięte. Runda używająca nazwanego obejścia dostaje BLOCKED, a depozyt czeka. Obejście spoza tej listy zyskuje zero przewagi nad nazwanym. Kompletność tej listy też jest nieudowodniona, a PASS obejmuje same zaplanowane ataki. Odkrycie obejścia po PASS unieważnia ten PASS dla depozytu. Mechanizm jest więc projektem do przetestowania, a nie wynikiem.



### Rejestr edycji

Małe poprawki zostawiają ślad w rejestrze edycji. Każdy wpis zawiera czas ze
strefą czasową, tożsamość pliku jako pełną rozwiązaną ścieżkę i autorkę wpisu.
Podaje też klasyfikatorkę z imienia i nazwiska albo z nazwy instancji. Zawiera
odcisk pliku przed i odcisk pliku po oraz sam diff, czyli różnicę między
wersjami. Sama para odcisków nigdy nie wystarcza, bo bajty mogą zniknąć i zmiana
stanie się nieczytelna, a wpis zawiera klasyfikację i łączy się z poprzednim
wpisem odciskiem, więc rejestr tworzy łańcuch odcisków. Kopia pod nową ścieżką
albo dowiązanie do żywego pliku liczy się jak ten żywy plik. Plik spoza
manifestu też wymaga wpisu, gdy jego zmiana ma obowiązywać przy przyszłej pracy.
Przed każdym depozytem sprawdzamy żywe pliki z rejestrem i manifestem pakietu.
Sprawdzamy też sam łańcuch, ogniwo po ogniwie. Projekt kotwiczy głowę łańcucha
poza rejestrem, depozytem odcisku albo poświadczonym zapisem, zanim ktokolwiek
oprze się na rejestrze jako historii edycji. Bez tej kotwicy rejestr da się po
cichu przepisać i policzyć odcisk od nowa, a żywy odcisk bez pasującego wpisu
ujawniłby edycję poza rejestrem tylko przy kompletnym spisie żywych plików,
który jest nazwanym obejściem powyżej. Zerwany łańcuch ujawniłby uszkodzenie
tylko tam, gdzie łańcuch był zakotwiczony przed uszkodzeniem, więc obietnica
wykrycia zależy od kotwicy, a nie od samego łańcucha.



### Seria, kwarantanna i terminy

Serię małych poprawek, które wspólnie zmieniają regułę obowiązującą przy przyszłej pracy, traktujemy jako jedną zmianę normy, a podział serii na zadania
albo w czasie niczego tu nie
zmienia. Żadne okno czasowe serii nie ogranicza. Agregacja jest obowiązkiem, nie
nadzieją. Klasyfikatorka, nigdy wykonawczyni, przegląda rejestr pod kątem serii
przed każdym depozytem. Robi to ponownie przy zamknięciu serii. Zapisuje, kto
przeglądała, kiedy i co znalazła. Rozpoznanie serii po fakcie zatrzymuje dalsze
edycje od razu. Rozpoznana norma przestaje wtedy obowiązywać przy nowej pracy. Zawieszamy
ją albo zapisujemy jawną decyzję, z nazwaną właścicielką, że działa dalej do
rozstrzygnięcia bramki. Cisza niczego nie utrzymuje w mocy. Wyniki powstałe w czasie tej nierozpoznanej serii trafiają po jej rozpoznaniu do kwarantanny. Dopóki tam są, praca wewnętrzna nie może się na nich opierać. Nie wolno też budować na nich nowych artefaktów ani późniejszych twierdzeń. Praca dla bezpieczeństwa jest jedynym
wyjątkiem. Każde takie użycie zapisujemy. Pełna bramka bada potem i łączny diff,
i same wyniki w kwarantannie. Wyniki, które bramki nie przejdą, wyprowadzamy od
nowa albo odrzucamy. Nie przepuszczamy ich machnięciem ręki. Kwarantanna ma
termin, zapisany przy rozpoznaniu, z nazwaną właścicielką. Termin mija bez
bramki, norma zostaje zawieszona, a wyniki zostają w kwarantannie. Projekt
wymaga, by edycje już zastosowane były nazywane w rejestrze, a obecne
rejestry pakietu tego wymagania w pełni nie spełniają, co zapisuje Aneks A.



### Trzy wstrzymania w naszych plikach

W trzech opisanych przypadkach wstrzymanie nastąpiło po audycie z werdyktem
FAIL, a historyczny zakres tego wstrzymania różnił się między przypadkami, jak
podajemy niżej. Nie wiemy, ile razy wstrzymanie w ogóle mogło nastąpić. Żadnego z
tych trzech przypadków nie uznajemy za werdykt w rejestrze według kanonu 1.2.0,
i to samo rozstrzygnięcie obowiązuje w streszczeniu, sekcji 3 i rejestrze
twierdzeń. Oczekiwania te są osobne od zdarzeń historycznych. Pilotaż primingu
jest pierwszym przypadkiem, opisanym w sekcji 3, z 51 podanymi atakami i
werdyktem FAIL ze źródła. Jego audyt nie podaje wersji kanonu dla werdyktu, a
zamrożonego planu i rejestru bramki w tym pakiecie nie ma. Preprint selektorów
born-rule jest drugim przypadkiem, audytowanym pod kanonem 1.0.0 w 3 z 3
soczewek, z 44 atakami ze źródła i werdyktem FAIL, podczas gdy mianownika
zaplanowanych, zamrożonego planu i odcisku pliku artefaktu w tym pakiecie
brakuje. Historycznie zgłoszenie, publikacja i promocja tej wersji zostały
wstrzymane. Oczekiwania wobec niej podajemy w sekcji 8. Depozyt o
granicach Ramseya jest trzecim przypadkiem, też pod kanonem 1.0.0 w 3 z 3
soczewek, z 32 atakami ze źródła, werdyktem FAIL i tym samym brakującym zapisem
mianownika. Historycznie nowy depozyt, publikacja i promocja tej wersji też zostały
wstrzymane. Oczekiwania podajemy w sekcji 8.

To, co zostało w źródle, różni się między przypadkami, dlatego opisujemy je
osobno, a w pilotażu aktywacja w porównaniu z etykietą została jako
eksploracyjne oszacowanie ze źródła. Nagłówek, twierdzenie o udziale i kompletność pakietu audytu upadły w audycie. W przypadku born-rule części rdzenia algebraicznego ocalały w źródle jako zdania warunkowe. W plikach bocznych
napisano tam więcej, niż pozwalał rejestr. Notatki cytowań opisywały też inną
wersję, a w przypadku Ramsey argument audytu ocalał w źródle. Nagłówek certyfikacji i arytmetyka prezentacji audytu upadły. W każdym przypadku
wstrzymanie nastąpiło po audycie z werdyktem FAIL, a przeczytane tu notatki nie
zawierają wspólnego werdyktu o niegotowości w tym brzmieniu. Sama praca może
nadal być trafna, a werdykty nie rozstrzygają tego pytania.



### Czego wstrzymania nie pokazują

Wstrzymanie trzech artefaktów nic nie mówi o skuteczności bramki. Nie mają one
mianownika okazji, a tego mianownika nie znamy, a brakuje nam liczby
przepuszczonych artefaktów, które późniejszy audyt by obalił, skoro przed tymi
zdarzeniami nikt nie prowadził rejestru okazji. Recenzentkami były subagentki
tego samego modelu, więc ich zgodność pokazuje niezależność transkryptu, a nie
niezależność modelu, a przypadki ilustrują tylko kolejność zdarzeń, z nazwanymi
artefaktami i wstrzymanymi depozytami. Nie pokazują, że bramka spowodowała
wstrzymania. Skuteczności dotyczy pytanie otwarte Q0b. Przyszły rejestr
wymagałby wierszy PASS obalanych przez późniejszy audyt i zatrzymanych
artefaktów, w których audyt nie znajduje wad. Trzeba by też sprawdzić bramkę
poza rodziną modelu i poza zespołem autorek.



### Spór o BLOCKED

Jeden konflikt podajemy otwarcie: drugi system agentowy zaproponował słabsze
rozumienie BLOCKED, przy którym zadanie autonomiczne tylko dostawałoby
oznaczenie i zapisywałoby dalej mimo niego. Przyjęty kanon rozstrzyga ten spór
odwrotnie. BLOCKED zatrzymuje depozyt, zgłoszenie, publikację i promocję, a zatrzymuje też zapis normy w zadaniach autonomicznych, które
mogą
wtedy zapisać tylko raport BLOCKED z jego mianownikiem. Sam harmonogram zgodą
nie jest, a sam upływ czasu nie jest PASS.

### Historyczne etykiety PASS w rejestrach

Trzy rejestry bramki w tym pakiecie trzymają razem 68 wpisów, a 38 z tych 68 wpisów niesie werdykt. Cztery z tych werdyktów niosą etykietę PASS. Ostatni PASS w każdym z 3 rejestrów cytuje dowód przy 0 z 9 ataków. Jeden wcześniejszy angielski PASS cytuje dowód przy 9 z 9 ataków, a wpis ten nie jest ostatnim PASS, więc żadnej późniejszej rundy nie pokrywa. Kompletność rejestrów stoi na BLOCKED dla 3 z 3 rejestrów. Etykieta PASS bez cytowanego dowodu niczego tu nie dowodzi i z tych rejestrów żadnego PASS nie twierdzimy. Etykiety zostają w plikach jako historia. Historią właśnie są.

## 5. Gdy metoda sama może stać się formą bez mechanizmu

W tej sekcji stawiamy propozycje projektowe spoza rejestru twierdzeń. Statusu w
rejestrze nie mają, liczby samych propozycji tu nie podajemy, a liczby wyników analogii w tej sekcji należą do analogii, z których
pochodzą, poza naszą normą 95 procent z kroku 4 w sekcji 1. Liczby tych analogii występują tu
bez jednostki wnioskowania, przedziału i rodziny porównań, a analogie mają
własne konteksty w swoich badaniach. Żadne zdanie w tej sekcji nie jest
zmierzonym twierdzeniem o pracy agentki w naszym kontekście.

Research-first może samo stać się formą bez mechanizmu, a stałe ryzyko polega na
tym, że kontrola przepuszcza właściwe słowa, choć mechanizmu, który te słowa
nazywają, nie ma. Nie twierdzimy, że same miałyśmy taki przypadek bramki, bo
identyfikatora artefaktu dla takiego przypadku w tym pakiecie nie podano, a
chodzi więc o ryzyko projektowe, które trzeba przetestować, a nie o
zaobserwowany przypadek. Czy zgodność subagentek jednego modelu daje
zapewnienie, pozostaje nierozstrzygnięte w żadną stronę, a recenzentki mogą
opierać
się na tym samym dowodzie i nie widzieć tych samych rzeczy. Gdy sama bramka
staje się formą bez mechanizmu, to właśnie taką porażkę bramka ma łapać, także
we własnej dokumentacji.

Praca Xia dotyczy pokrewnego problemu w symulowanej sieci energetycznej,
arXiv:2611.15363v1, z suplementem nieczytanym, co nazywamy w miejscu cytowania i
w bibliografii. To badanie jest analogią, a nie węższym testem pytania z sekcji
2, a pełnych mianowników przeczytany materiał nie podaje, więc procentów z tego
badania nie podajemy. Niebezpieczne stany zatwierdzał moduł sprawdzający oparty
na tej samej zanieczyszczonej telemetrii co agentka, a zatwierdzała je także
bramka na niezależnym kanale, przy fałszywych odrzuceniach ze źródła. Gdy
odsetki fałszywych odrzuceń wyrównano, przedział luki w tamtym zapisie przecinał
zero. Materiał przemilcza jednak wartości tego przedziału. Pomija też jego
poziom i sposób budowy. Jednostki wnioskowania i rodziny porównań również tam
nie podano. Z tego nie wynika żadna liczbowa granica tej luki, więc jest to
niewykrycie bez podanej granicy, tylko w tamtym środowisku testowym, a nie
przedział 95-procentowy z domyślnego przyjęcia. Adaptacyjny atak nadal
przepuszczał przez tę bramkę niebezpieczne stany. Błędy etykiet faz też podano
jako słaby punkt. Lekcja projektowa ma zastosowanie tylko jako analogia i
hipoteza do testowania. Nie jest ustaleniem przyczynowym dla pracy agentki. Pytanie, czy moduł sprawdzający na niezależnym kanale pomaga, zostaje propozycją do testowania.
Tego, czy niezależny dowód jest wart swojego kosztu, nie zmierzyłyśmy, jak
podaje C9. Pozostałą lukę trzeba by w takim teście nazwać otwarcie.

Recenzja adwersarialna ma podobną granicę, a recenzja kodu też jest analogią.
Qiu i Gill podają trzy warianty w arXiv:2608.18167v1. Liczby te porównują
warianty na różnych benchmarkach, a efekt etykiety zostaje tam bez wspólnego
mianownika. Naiwna recenzja adwersarialna osiągnęła 87 procent w 105 zadaniach
LiveCodeBench. Osiągnęła 75,2 procent w 500 zadaniach SWE-bench Verified. W
SWE-PRBench osiągnęła F1 (miarę łączącą precyzję i czułość) 0,457 na 100 pull
requestów (propozycji zmiany kodu). Wariant ograniczeń tekstowych, w którym
sprzeciw oznaczano typem, osiągnął F1 0,533 na tym samym zbiorze 100 pull
requestów. Wynik ten uzyskano po strojeniu promptów na tym samym zbiorze. To opisowy
ranking w tamtym zbiorze, a nie przetestowana wygrana. We wszystkich rolach
pracował jeden model. Fałszywy konsensus pojawił się w dwóch przypadkach, a
źródło milczy o mianowniku częstości. Sprzeciw oznaczany typem i poparty
cytowanym dowodem stawiamy jako hipotezę projektową do testowania w tym
kontekście. Statusu w rejestrze twierdzeń poniżej nie nadajemy. Jeden strojony
benchmark (stały zestaw testowy) rekomendacji nie daje nikomu. Przeczytany
materiał przemilcza przedziały i powtórzenia.

Trzecia postać to statystyka dla wyglądu i same miałyśmy jej przykłady w tym
artykule. Jedno twierdzenie o generycznej specyficzności było sprzeczne z
oszacowaniami punktowymi. Rodzina porównań różniła się między dokumentami.
Procenty różniły się między dokumentami bez uzgodnienia. Proponowane
przeciwdziałania są mechaniczne i zwyczajne. Należą do nich przedziały przy
efektach i język niewykrycia z jego zakresem. Należy do nich też zamrażanie
rodzin porównań przed danymi. Jawne mianowniki selekcji i rejestr porażek też
należą do tej listy propozycji. Bramki deterministyczne nadal mogą być błędne.
Gdy predykat bramki jest jawny, wynika z tego jedna wąska propozycja.
Recenzentka mogłaby sprawdzić ten predykat, jako hipotezę projektową do
testowania. Żadnej zmierzonej przewagi dla niego tu nie ma. Statusu w rejestrze
nie nadajemy.

## 6. Koszt i granice kolejności: szkic bez pomiaru

### Co twierdzimy

Nie zmierzyłyśmy kosztu research-first dla tego artykułu, więc C9 zostaje
niezmierzone.
Testu kosztu, progu, formuły korzyści ani reguły obalenia jeszcze nie ma. C10
jest priorem i wyborem wartości. Falsyfikatora dla żadnego poziomu jeszcze nie
ma. Szkic naszego rachunku kosztu jest w Aneksie B. Ten szkic też zostaje niezmierzony, a wyniku kosztowego z niego nie twierdzimy. Licznik rund ataków
zastępstwem kosztu nie jest. Jednostki ceny nie ma, a końca tej pracy tu nie
zdefiniowano, więc sumy z rund nie podajemy. Częstości fałszywych odrzuceń z
sekcji 5 należą do tamtych analogii.

Zakres dowodów kosztu podajemy wprost. Sprawdziłyśmy trzy rejestry bramki w
formacie JSONL w tym pakiecie. Mają 45, 13 i 10 wpisów, razem 68 wpisów. Żaden
z tych 68 wpisów nie zawiera dowodu kosztu pieniężnego, tokenowego ani wywołań
narzędzi. Typy wpisów mieszają się, a zapisy planów dowodu kosztu z założenia
nie mają. Mianownika okazji do takich dowodów nie zdefiniowano, więc odsetka
dowodów nie podajemy.

C9 zostaje więc nierozstrzygnięte. Liczba dowodów kosztu, z których mogłybyśmy sumować, to 0, a suma zbudowana na 0 dowodach byłaby wymysłem, więc żadnej sumy nie drukujemy.

### Jedna reguła zatrzymania

Szkic celowo kurczy twierdzenie. Szkic jest propozycją niekompletną, a każdy rachunek według niego dostaje BLOCKED. Rachunek z werdyktem BLOCKED daje zero sumy i zero decyzji o koszcie. Wynik ten obowiązuje przy nazwanym obejściu i przy milczeniu tak samo. Milczenie zyskuje więc zero przewagi nad nazwaniem. Przykładami są pominięty rodzaj tokenów i abonament policzony obok wycenionych tokenów, które już obejmował. Klasyfikacja przez wykonawczynię, pole mieszane i czekanie dodane do sumy też zatrzymują rachunek. Pola ułamka uwagi w szkicu brakuje, a zapis zegara sprawdza sam czas zegarowy. Kompletnego spisu rodzajów kosztu też brakuje. Energia, zużycie sprzętu, koszt błędu wypuszczonego dalej, koszt opóźnienia i koszt alternatywny zostają poza polami i poza nazwanymi wykluczeniami. Definicji dowodów kosztu dla poszczególnych pól w szkicu brakuje, a rodzaj naprawdę nieobecny zostaje też bez dowodu nieobecności. Tożsamości narzędzia, osoby i odcinka w jednostkach brakuje. Sumy w obrębie jednostki mieszają więc niepodobne narzędzia, osoby i odcinki. Żadnej z tych dziur nową regułą tu nie naprawiamy. Naprawa wymagałaby kompletnego projektu, zamrożonego przed danymi, ze spisem rodzajów, polami tożsamości i definicjami dowodów kosztu.

Jednostki wyliczamy raz, w Aneksie B. Przyszły projekt mógłby sumować pole tylko w obrębie własnego rodzaju i własnej jednostki, po dodaniu pól tożsamości. Rodzaje niepodobne zostają w osobnych
wierszach, bo szkic przeliczników nie definiuje. Bez przeliczników ustalonych
przed danymi, ze źródłem, datą, walutą, modelem i rodzajem, sumy łącznej nie
ma. Opłaty stałe zostają we własnym wierszu, według okresu. Szkic podziału
opłaty stałej między misje nie definiuje, więc udział z takiego podziału
rachunek zatrzymuje. Czekanie wspólne, czekanie zablokowane i opóźnienie
kalendarzowe też zostają poza sumami zasobów. Liczby aktywności podajemy obok
sum zasobów i do sum tych ich nie dodajemy. Pola wyników, na przykład jeden
przyjęty wynik albo fałszywe odrzucenie, wymagają definicji przed danymi.
Użycie pola wyniku bez definicji też rachunek zatrzymuje.

### Proporcjonalność

Proporcjonalność jest założeniem projektowym, którego jeszcze nie zmierzyłyśmy.
Procedura powinna zależeć od ryzyka i nieodwracalności, więc mała odwracalna
poprawka powinna podlegać lżejszej procedurze niż pełna bramka. Depozyt wymaga bramki niezależnie od rozmiaru, tak samo jak zmiana normy. Serię małych
poprawek, które wspólnie zmieniają regułę obowiązującą przy przyszłej pracy,
traktujemy jako jedną zmianę normy, niezależnie od podziału serii na zadania i
czas. To minimum i rejestr edycji, który je wspiera, podaje sekcja 4. Minimum
bramki przy depozycie i zmianie normy jest wyborem wartości Pauliny. Zmienia je tylko
decyzja Pauliny, podana jako taka. Pomiar kosztu mógłby wesprzeć jej
późniejszą decyzję. Sam z siebie minimum tego by nie obalił, bo jest ono
wyborem wartości. Czy zmiana normy kosztuje więcej, niż oszczędza, tego nie zmierzyłyśmy, jak
podają C9 i C10. Do czasu kompletnego projektu poziomy powyżej
minimum są nazwanym priorem.

## 7. Rynek i ten artykuł o sobie samym

Nazwy research-first szukałyśmy w jednym zakresie arXiv. Zapytanie o nazwę,
all:"research-first", jest 1 zapytaniem spośród 10 zapytań szerszego
przeszukania tematycznego na potrzeby tego artykułu, a nie osobnym
przeszukiwaniem poza nim. To jedno zapytanie zwróciło 104 wyniki, z których
obejrzałyśmy 15 we wstępnej selekcji, a 89 nie obejrzałyśmy. W żadnym z 15
obejrzanych wyników nie nazwano tej metody, a w 89 nieobejrzanych wynikach takie
użycie może występować, więc nie twierdzimy, że poza obejrzanym zbiorem takiego
użycia nie ma, a liczbowej granicy zawartości zbioru nieobejrzanego tu brakuje.
W szerszym przeszukaniu tematycznym użyłyśmy łącznie 10 zapytań API, z
zapytaniem o nazwę wliczonym, i dostałyśmy 136 wpisów wstępnej selekcji, a 15
wpisów zapytania o nazwę mieści się w tym większym mianowniku, a nie dodano ich
do niego. Przeszukanie datowano na 2026-12-29, z kolejnością relevance (według
trafności) w API arXiv. Obejrzałyśmy tylko metadane i abstrakty. Liczby
unikalnych wpisów po deduplikacji nigdzie nie podano, więc 136 liczy wpisy, a
nie unikalne dzieła. Oba mianowniki dotyczą różnych pytań i nakładają się
celowo. Nazwę definiujemy na potrzeby tego artykułu i nie wychodzimy poza
granicę, którą wyznacza opisane przeszukanie. Naszą próbę rynkową podajemy w
sekcji 2, z jej ograniczeniami i mianownikami. Intencja wprowadzania w błąd,
skala rynku i ogólny werdykt o użyciu persony wykraczają poza to, co ta próba
może pokazać. Ani ta próba, ani badania powyżej nie potwierdzają mechanizmu
opisanego w sekcji 2. Strona sklasyfikowana przez nas jako oferta pokazuje tę
klasyfikację, w nazwanym mianowniku, i nic nie mówi o pustej etykiecie.

Ten artykuł może też przeczyć sam sobie. Samo jego istnienie ustala, że istnieje
artefakt i notatki. Nie ustala, że research-first działa. Materiał jego
konspektu podaje 9 z 9 ataków jako wykonane po sześciu rundach niezaliczonych,
pod kanonem 1.1.0. Zapis ten jest niekompletny i ma werdykt BLOCKED, a cytowany
dowód podano przy 0 z 9 ataków. Jest to więc zapis niekompletny, a nie
zaliczenie bramki. Żadnej etykiety PASS dla niego pod kanonem 1.2.0 nie
twierdzimy. Werdykt dla tego manuskryptu miałby to samo ograniczenie i
dotyczyłby tylko tego tekstu o tym odcisku pliku, podczas gdy twierdzenia o
świecie wymagają osobnego dowodu. Silniejszy dowód wymaga mianownika prób i
walidacji niezależnej od zespołu autorek metody. Artykuł zawiera definicję z
pytaniami otwartymi, mapę dowodów ze statusami twierdzeń, trzy wstrzymane
przypadki jako ilustrację i listę pomiarów, których nadal brakuje.

### Nazwani sąsiedzi

Przeczytałyśmy 8 nazwanych sąsiadów 2026-12-30, 8 z 8 ze źródeł pierwotnych, stron produktów albo arXiv. Tych 8 nazw wybrałyśmy same, a zestaw nie jest przeglądem rynku. To ustawienie nie twierdzi pierwszeństwa ani wyższości. Luka poniżej znaczy, że na odczytanej stronie elementu nie widać. Brak na stronie nie jest dowodem braku w produkcie.

Pięciu sąsiadów to produkty opisane na odczytanych stronach wokół zbudowanego systemu albo jego ciągłej integracji. LangSmith śledzi przebiegi agentek i zamienia ślady w zbiory danych do ewaluacji (https://info.langchain.com/llm-observability). Langfuse oferuje ślady, wersjonowanie promptów i ewaluację ruchu produkcyjnego oraz eksperymentów na zbiorach (https://langfuse.com/docs). Braintrust zapisuje wywołania modelu, narzędzi i pobrania jako spany, ocenia ruch na żywo i zamienia padające ślady w zbiory ewaluacyjne oraz testy regresji (https://www.braintrust.dev/learn/ai-observability/v0). Arize Phoenix śledzi agentki, oznacza ślady i prowadzi eksperymenty na zbiorach zbudowanych ze śladów (https://arize.com/phoenix/). DeepEval ocenia metryki halucynacji, wierności i trafności odpowiedzi we frameworku w stylu pytest (https://deepeval.com). Na żadnej z pięciu odczytanych stron nie widać nakazu, żeby przed szkicem nazwać praktyczki i przeczytać ich artefakty. Nie widać dyscypliny mianowników w prozie. Nie widać bramki redakcyjnej blokującej publikację dokładnych bajtów. Ta piątka ma już ślady, zbiory, ewaluację i regresje rozwiązane jako produkty, w zestawieniach nazwanych na ich stronach, a ten artykuł żadnej z tych prac nie przypisuje sobie.

Trzej sąsiedzi pracują na proweniencji po generacji albo robią przegląd pola. PaperTrail rozkłada odpowiedź modelu i dokumenty źródłowe na twierdzenia i dowody oraz mapuje je, a w badaniu na 26 badaczkach i badaczach zaufanie spadło, przy niezmienionym poleganiu na edycjach modelu (https://arxiv.org/abs/2602.21045v1). ProvenanceGuard sprawdza odpowiedzi agentek wobec dowodów źródła z przechwyconych śladów i zwraca werdykt per twierdzenie z decyzją dopuść albo zablokuj, na 281 śladach medycznych (https://arxiv.org/abs/2606.18037). From Agent Traces to Trust porządkuje proweniencję wykonania jako typowany graf przebiegu agentki, z taksonomią o sześciu wymiarach (https://arxiv.org/abs/2606.04990). Żadna z trzech odczytanych stron nie ustawia kolejności lektury przed szkicem. Żadna nie bada etykiety persony wobec lektury nazwanych praktyczek. Każda ma coś, czego ten artykuł nie ma: badanie z ludźmi, blokujący program sprawdzający z liczbami i taksonomię szerszą niż nasz słownik.

Ustawienie, które te odczyty udźwigną, jest wąskie. Na odczytanych stronach sąsiedzi interweniują na zbudowanym systemie albo na wygenerowanej odpowiedzi. Research-first, tak jak tu zdefiniowane, siedzi przed szkicem. To umiejscowienie jest naszą definicją. Nie jest dowodem, że sąsiad nie ma wcześniejszego nakazu poza odczytaną stroną, i nie jest rozstrzygniętą przewagą. Czy ten wcześniejszy moment zmienia wyniki, to otwarte pytanie tego artykułu.

## 8. Ograniczenia, rejestr twierdzeń i decyzje otwarte

Jedno cytowane dzieło ukazało się też w materiałach konferencyjnych, obok
przeczytanej tu wersji arXiv. Drugie przyjęto do warsztatów konferencyjnych, co podaje jego materiał arXiv. Praca zespołu Araujo ukazała się w materiałach EMNLP 2025, a
pracę Qiu i Gill przyjęto na ICML 2026 Workshop on DL4C. Dla zespołu Araujo
zapisem w pakiecie jest zapis ACL Anthology pobrany 2026-12-29, ze stronami
26857-26886. Dla Qiu i Gill zapisem w pakiecie jest zapis arXiv pobrany
2026-12-29, w jego polu Comments podano przyjęcie. Notatki lektury w tym
pakiecie nadal opisują cytowane dzieła jako preprinty arXiv v1, więc ten
konflikt jest nazwany otwarcie. Wszystkie siedem cytujemy tu jako czytane wersje
arXiv v1, a recenzji naukowej w przeczytanym materiale brakuje. Aneks A zawiera
jedyną tabelę, w której podajemy status lektury dzieł cytowanych i szerszego
zbioru oraz liczymy luki według nazwanej definicji. Pilotaż primingu ma jeden
generator, modele oceniające, zero oceniających ludzi i briefy używane ponownie
w eksperymentach. Rozstrzygająca wersja jego danych jest nierozstrzygnięta, a
danych i kodu w tym pakiecie nie ma. Recenzentki bramki pochodzą z jednej
rodziny modelu. Kosztu nie rozliczyłyśmy, próbę rynkową dobrałyśmy zaś celowo.

Rejestr twierdzeń:

- C1, definicja: przyjmujemy ją jako definicję i normę zatrzymywania, bez
  gwarancji, a skutku zatrzymywania nie zmierzyłyśmy.
- C2, pusta rola persony: otwarte pytanie, z warunkiem przegranej dla nazwanego
  zakresu w sekcji 2. Trzeba jeszcze ustalić zestaw zakresów, regułę łączenia zakresów i margines
liczbowy. Zmienne moderujące mają proponowaną kolejność
  priorytetu, z regułą stopu. Mocną wersję wycofałyśmy i jej nie głosimy.
- C3, pakiet aktywacji, w pilotażu ze składnikiem nazwanej osoby, jedną
  realizacją na dziedzinę: oszacowania pilotażu eksploracyjnego z pliku audytu i rejestru badań, a nie
dowód, a kontrast składania korpusu w plik umiejętności jest
  nierozstrzygający.
- C4, metoda w porównaniu z generyczną specyficznością: w pilotażu metody od generycznej specyficzności oddzielić się jeszcze nie da, a twierdzenia o udziale w zysku
  wycofałyśmy.
- C5, wstrzymania po audytach z werdyktem FAIL: trzy przypadki, żaden nieuznany
  za werdykt w rejestrze według kanonu 1.2.0, skuteczność bramki zostaje niezmierzona, a przyczynowość zostaje
nieudowodniona. Rejestry trzymają 4 historyczne etykiety PASS, a ostatni PASS
  w każdym rejestrze cytuje dowód przy 0 z 9 ataków, więc żadnego PASS
  z nich nie twierdzimy.
- C6, forma bez konsekwencji: opisujemy ją jako ryzyko projektowe i nie
  twierdzimy, że same miałyśmy przypadek bramki słów kluczowych, bo w pakiecie
  nie ma identyfikatora takiego artefaktu.
- C7, zgoda recenzentek a pewność wyniku: nierozstrzygnięta w żadną stronę.
  Materiał z symulowanego środowiska testowego jest analogią i hipotezą do
  testowania, a nie ustaleniem przyczynowym dla tego kontekstu.
- C8, wynik zerowy jako równoważność: ryzyko, a poniżej pokazujemy odczytania,
  przy których popełniono by ten błąd.
- C9, czy kolejność jest warta swojego kosztu: nierozstrzygnięte i niezmierzone,
  przy 0 dowodach kosztu. Nie ma testu kosztu, progu, formuły korzyści ani reguły obalenia. To otwarte pytanie
  Q0c, a nie twierdzenie gotowe do testu. Wcześniejsze brzmienie z rejestru jest
  innym twierdzeniem. W tym pakiecie nic nie testuje go w tamtym brzmieniu.
- C10, poziomy proporcjonalności: przyjmujemy je jako wybór wartości i prior, z
  uzasadnieniem projektowym, ale dla żadnego poziomu nie mamy jeszcze
  falsyfikatora.
- C11, oferty persona-first istnieją: zaobserwowane jako 4 z 7 sklasyfikowanych
  stron wprost w próbie celowej, według reguły klasyfikacji z sekcji 2.
  Kryteriów wyboru 12 stron z 38 wpisów nie zachowałyśmy. Dobór pod wynik jest z
  pakietu nierozstrzygalny. Liczby unikalnych wpisów po deduplikacji też nie
  zachowałyśmy. Twierdzenie o nazwie ogranicza poszukiwanie arXiv z sekcji 7.
- C12, ten artykuł o sobie jako dowód: odrzucamy je jako dowód, a ten artykuł wolno
  czytać tylko jako studium przypadku.

Przy C8 powołujemy się na regułę języka, nie na przykłady. Zespół Xiao podaje
średnie zbiorcze z próby 4,390 i 4,382, bez etykiety warunku dla którejkolwiek wartości w przeczytanym tu źródle, bez
zakresu skali ocen w tym źródle i bez cytowanego przedziału ani testu
równoważności. Wyniku zbiorczego z notatek lektury odtworzyć się nie da,
mianownik typów pytań jest tam krótszy o 6, a sekcja I tej pracy ma podejrzane
cytowania. Kto odczytałby ten wynik zbiorczy jako równoważność, popełniłby ten
błąd. Zespół Basila podaje wynik zerowy bez marginesu równoważności i bez
analizy mocy. Kto odczytałby go jako dowód braku efektu, popełniłby ten sam błąd
w drugą stronę. Nasz własny pilotaż dokłada powiązany przypadek proceduralny, a
nie przykład takiego odczytania. Dla jego kontrastów źródło milczy o wyniku
testu równoważności, decyzji ani marginesu ustalonego przed danymi.

Warunki wycofania podajemy w skrócie i tylko jakościowo. C1 wycofałybyśmy, gdyby
istotny przypadek nie mieścił się w klasyfikacji kolejności. C2 ma warunek
przegranej dla nazwanego zakresu w sekcji 2. Trzeba jeszcze ustalić zestaw zakresów, regułę łączenia zakresów i margines
liczbowy dla całości. Przyszły
kompletny projekt, zamrożony przed danymi, mógłby rozstrzygnąć tylko testowany
zakres. Inne zakresy pozostałyby nierozstrzygnięte, jeśli projekt ich nie
nazwie. Części tego projektu o oparciu roli na osobie dotyczy pytanie otwarte Q0a. C3 też
dotyczy Q0a, na świeżych i rozstrzygających danych. C4 wymaga projektu
oddzielającego metodę od generycznej specyficzności. To kontrast samej metody z
generyczną specyficznością, a nie kontrast oparcia na osobie. C5 jako opis kolejności
zdarzeń wycofałybyśmy, gdyby audyt pokazał, że po wstrzymaniu artefakt nadal
mógł wyjść. Skuteczności bramki dotyczy pytanie otwarte Q0b. C6 jest ryzykiem
projektowym, dopóki w przypadku z nazwanym artefaktem nie zobaczymy sprawdzenia,
które przepuszcza słowa bez mechanizmu, albo wzmocniona kontrola takiego
przypadku nie wyłapie. Przy C7 ograniczają nas wyniki po dopasowaniu fałszywych
odrzuceń w jego własnym środowisku. C8 wymaga czegoś więcej niż marginesu, a
poprzeczkę stawiamy tak, by czytelniczka sprawdziła ją bez zgadywania, co
autorka miała na myśli po zobaczeniu danych. Konfirmacyjne odczytanie
równoważności wymaga, by każda pozycja poniżej była ustalona przed danymi, a
margines ma być uzasadniony znaczeniem decyzyjnym, jako najmniejszy efekt, który
zmieniłby decyzję podejmowaną na podstawie wyniku. Szeroki margines bez takiego
uzasadnienia niczego nie dowodzi, bo prawie każdy wynik zmieści się w szerokiej
bramie. Potrzebny jest wynik testu równoważności przy nazwanym alfa albo
przedział leżący wewnątrz marginesu, a poziom przedziału ma wiązać się z tym
alfa nazwaną regułą ustaloną przed danymi. Przy zwykłej odpowiedniości dwóch
testów jednostronnych przedział 95-procentowy odpowiada alfa 0,025 na każdy test
jednostronny, a inna odpowiedniość wymaga nazwanej reguły przed danymi. Metoda
budowy przedziału ma mieć parametry zamrożone przed danymi, bo sama nazwa metody
nie wystarcza, a estymator, wariant przedziału, klastrowanie, ziarno tam, gdzie
jest używane, obsługa jednostek zagnieżdżonych, założenia modelu oraz reguły
braków i wykluczeń należą do zamrożonego planu. Potrzebna jest też jednostka
wnioskowania i rodzina porównań spisana w całości, z nazwaną korektą, Holmem
albo inną nazwaną regułą, i z tą korektą zastosowaną. Korekta ma zmieniać
przydział alfa albo poziom przedziału regułą ustaloną przed danymi, bo
niepoprawiony przedział 95-procentowy obok korekty Holma na wartościach p nie
jest jedną procedurą na nazwanym poziomie. Brak którejkolwiek pozycji znaczy:
czytanie nie jest konfirmacyjne. Margines dobrany po danych może ograniczyć
efekt jako czytanie wrażliwości i nie daje statusu konfirmacyjnego. C9 dotyczy
pytania otwartego Q0c, bez progu ani reguły obalenia. Poziomy C10 zakładamy jako prior i warunku ich przegranej dla nich nie
twierdzimy. C11 straciłoby oparcie, jeśli 4 z
7 stron persona-first wprost zostałyby przeklasyfikowane jako persona-first z
samej nazwy. Żeby ustalić częstość, trzeba by spisu, a skuteczność wymagałaby
własnego testu. C12 jest studium przypadku do czasu niezależnej walidacji.

Decyzje otwarte wymagają wpisu decyzji, a wykonanie decyzji otwartej czeka na ten wpis.
Autorstwo tego dzieła jest podane na początku manuskryptu. Publikacja
repozytoryjna wersji wymaga bramki i zgody podanych przy tej dokładnej wersji.
Zgłoszenie do czasopisma i depozyt w archiwum są osobnymi decyzjami Pauliny.
Podajemy też oczekiwanie na przyszłość. Depozytu, zgłoszenia, publikacji i promocji pilotażu primingu jeszcze nie
wykonujemy. Wykonamy je po rozstrzygającej wersji danych i zaliczonej bramce
dla nowego odcisku pliku. Artefakty born-rule i Ramsey też wymagają naprawy
i ponownego ataku. Ich brakujące notatki mianowników nazwano w
sekcji 4. Te oczekiwania są osobne od wstrzymań historycznych z sekcji 4. W tym
manuskrypcie żadnej z tych spraw nie rozstrzygamy ani żadnej nie uchylamy.

## 9. Po audycie zewnętrznym: demonstrator, naprawa mocy, granice scorera

Audyt zewnętrzny z 2026-12-31 ocenił tę pracę w trzech warstwach, których
nie uśredniamy: 7 na 10 jako pakiet badawczy, 3 na 10 jako udowodniony
system poprawiający pracę agentów i 2 na 10 jako produkt rynkowy. Silna
warstwa nie naprawia słabych. Ta sekcja raportuje, co zbudowałyśmy w
odpowiedzi, i czego to nie uprawnia.

Produkt w jednym zdaniu: research-first to kolejność pracy, w której
research i bramka z konsekwencjami idą przed personą i przed prozą.
Zdanie nie twierdzi skuteczności. Czy kolejność poprawia wyniki, to Q0,
a Q0 pozostaje otwarte.

Demonstrator to najmniejszy przebieg tej kolejności od końca do końca.
Jedno pytanie, trzy warianty, jedna komenda, bez sieci. Wariant pass
szuka, potem czyta oczekiwane źródło, a twierdzenie stoi w pobranym
fragmencie: PASS. Wariant fail czyta to samo źródło i twierdzi wersję,
której fragment nie zawiera: FAIL. Wariant blocked nie deklaruje
wartości wzorcowej, więc audyt nie może rozstrzygnąć: BLOCKED, z
werdyktem scorera INCONCLUSIVE wypisanym obok. Wszystkie 3 z 3
wariantów zgadzają się z oczekiwanym werdyktem, a 13 z 13 testów
demonstratora przechodzi, w tym falsyfikacje, że nicnierobienie nigdy
nie przechodzi i że samo wyszukiwanie nie jest czytaniem źródła. Źródła
w demonstratorze to zadeklarowane rekordy z lokatorem, datą, zakresem i
hashem, nie pobrania na żywo. Jeden przypadek w trzech wariantach
pokazuje, że mechanizm może się wykonać, a bramka może wydać werdykt
zatrzymujący; nie pokazuje zatrzymania prawdziwego przepływu pracy. To nie
benchmark, nie szacuje wielkości efektu i nie uprawnia do twierdzeń o
innych zadaniach ani modelach.

Granica scorera stoi tam, gdzie scorer jest używany. Scorer-v2
przechodzi 143 z 143 testów jednostkowych i odrzuca 19 z 22 sond
redteamu; 3 sondy, które przechodzą, to nazwane granice, nie sukcesy.
PASS scorera poświadcza wewnętrzną spójność wiersza dowodowego pod
czterema warstwami. Nie poświadcza, że cytowane źródło istnieje, że
twierdzenie jest semantycznie prawdziwe, że twierdzeń spoza
zadeklarowanej listy nie ma, ani że proweniencja spoza wiersza została
sprawdzona. Spójnie sfabrykowany wiersz nadal może przejść. PASS to
dowód formy, nigdy dowód prawdy.

Moc Q0 była najostrzejszym punktem technicznym audytu i miała rację.
Protokół v12 raportuje minimalną moc 0,0345 w sześciu komórkach
decyzyjnych. Nasza symulacja naprawy pokazuje dlaczego: cztery z
sześciu komórek skupiają nominalny efekt 40 punktów procentowych w
kategorii o bazie 0,90, więc zrealizowany efekt to 1,4 do 2,9 punktu
procentowego, a samo podniesienie liczby zadań tego nie naprawia, przy
symulowanej mocy 0,0704 dla 120 zadań i 0,1731 dla 480 zadań w
najgorszej komórce. Naprawa zmienia populację i projekt, więc wymaga
protokołu v13, nie edycji v12: kategorie kalibrowane do baz 0,45 do
0,75, projekt sparowany, jeden kontrast potwierdzający, research-first
kontra persona-first, przy alfa 0,05, kontrast bramki eksploracyjny z
przedziałem i bez etykiety, a ramię prozy odroczone. Przy 200 zadaniach
kompletnych, 50 na kategorię, ramiona A, B i D, 2 powtórzenia, 1200
przebiegów, symulowana moc przy efekcie 10 punktów procentowych to
0,908, 0,855, 0,821 i 0,808 w czterech nazwanych scenariuszach,
minimum 0,808 wobec minimum v12 0,0345, na innej populacji. Etykietowanie
ludzkie spada do 1818 do 1836 etykiet, 7272 do 7344 minut przy 4
minutach na etykietę, wobec 3192 do 3264 etykiet w v12 z
rozstrzyganiem. Oba rachunki wykluczają kalibrację, autorstwo zadań,
szkice i skan wzbogacania kappa.
Naprawa zasila wykrycie powyżej zera, nie dowód powyżej 10 punktów
procentowych ani równoważność w granicach 5. Kalibracja pasm baz jest
założeniem nośnym, błąd etykiet jest modelowany jako niezależny i równy
w ramionach, braki danych nie są symulowane, a symulacja BCa decyzji
v13 nadal jest wymagana przed jakimkolwiek zamrożeniem.

Co wolno nam twierdzić dziś: zdefiniowaną kolejność pracy, działający
demonstrator z nazwanymi granicami, scorer, którego PASS znaczy formę,
i naprawę mocy, która czyni Q0 rozstrzygalnym w zasadzie. Nie wolno nam
twierdzić udowodnionej skuteczności. To twierdzenie czeka na zamrożony
v13, świeże zadania, ludzkie etykiety i przebieg zaraportowany w
strefie, w której wyląduje, w tym negatywnej i nierozstrzygniętej.

## 10. Warstwa oceny ludzkiej: ślepa ankieta na żywo, etykiet jeszcze zero

Brakującą warstwą według audytu były etykiety ludzkie: 0 z 512 wymian
zestawu głównego miało taką etykietę. 2026-12-31 zbudowałyśmy
instrument, nie etykiety. Ślepa ankieta działa pod adresem
https://research-first-human-eval-antydizajns-projects.vercel.app/
i ma 128 rekordów, po 32 z ramienia, warstwowo 12 identity, 12 number,
4 negation i 4 missing na ramię, seed 20261231. Zestawy zadań są
rozłączne między ramionami, więc żadne pytanie nie wraca drugi raz;
porównanie ramion niesie przez to zmienność zestawu zadań, zmniejszoną
losowaniem warstwowym, nie usuniętą. Osoba oceniająca widzi jeden rekord naraz, najpierw tylko pytanie
i odpowiedź, oceniane jako poprawna, graniczna albo błędna; gold i link
do źródła pojawiają się dopiero po zamknięciu tej oceny, a gold jest
potem oceniane jako prawdziwe: tak, nie, nie wiem, po otwarciu źródła.
Kolejność losowa per kod, bez nazwy ramienia, id zadania i warstwy.
URL-e wycięto z odpowiedzi przed oceną, bo w surowych odpowiedziach
zestawu głównego URL był separatorem doskonałym: obecny w 32 z 32
odpowiedzi research w próbce i 0 z 96 pozostałych. Wrogi przegląd
pierwszej wersji na żywo złapał ten separator oraz nadpisywalne kody
oceniających i widmowe id rekordów; wszystkie trzy naprawiono
i ankietę wdrożono ponownie, zanim zrekrutowano kogokolwiek. Oceny zapisują się
w prywatnym magazynie po stronie serwera; mapa ramion żyje tylko
w zmiennej środowiskowej wdrożenia, nigdy w tym repozytorium, bo jej
publikacja odślepiłaby ankietę. Każdy rekord ma projektowo minimum
2 niezależne osoby oceniające, a eksport właścicielki raportuje
pokrycie wobec tego mianownika, z kappa Cohena parami policzalną
z eksportu CSV i JSON.

Czego to nie pokazuje: etykiet ludzkich zebranych do tej pory jest 0,
poza oznaczonymi ocenami testowymi z testów end to end i redteamu,
wykluczonymi z eksportu i analizy. Ślepota jest częściowa
i proceduralna, nie kryptograficzna: po wycięciu URL-i frazy
abstynencji i długość odpowiedzi nadal różnią się między ramionami,
więc osoba oceniająca może nauczyć się zgadywać ramiona lepiej niż
losowo, zdeterminowana osoba może przeszukać to publiczne
repozytorium po treści pytania, a dwóch kodów nie da się dowieść jako
dwóch osób. Niezależność się rekrutuje, nie dowodzi: jedna osoba z dwoma kodami może sama domknąć pokrycie 2 oceniających, a zmierzone odciski zostają: podciąg Unknown w 60 ze 128 odpowiedzi, best estimate albo best guess w 58 i ogon Unknowns: w 25, obok samej poprawności jako kanału. Gold da się zebrać programowo na kod jednorazowy i drugi kod może potem oceniać perfekcyjnie, kod oceniającej osoby da się zająć przy pierwszym kontakcie, także samym odsłonięciem gold, a lock oceny trzyma per kod, nie per osoba, oceny są append-only, a bez limitu szybkości kody jednorazowe mogą zalać magazyn i zagłodzić eksport właścicielki. Dopóki
niezależne osoby nie skończą, każda liczba skuteczności w tym artykule
nadal stoi na zastępczym gold i audytorach modelowych jednej rodziny.
Ankieta jest instrumentem, który może to zmienić; jeszcze tego nie
zmieniła.

## 11. Gotowe publiczne zestawy: AVeriTeC i FreshQA, równy retrieval

2026-12-31 puściłyśmy cztery ramiona na gotowych publicznych zestawach
zamiast własnych zadań. Próbka była zamrożona przed wynikami: 64
zadania, 32 z AVeriTeC dev i 32 z FreshQA DEV, snapshot 2026-04-21,
seed 20261231, protokół i hashe w q0-experiment/ready-set/. AVeriTeC ma
licencję CC BY-NC 4.0 (Schlichtkrull, Guo i Vlachos 2023).
Repozytorium FreshQA ma Apache-2.0, z granicą arkusza danych nazwaną w
pliku źródeł (Vu i in. 2023). Każde ramię szukało minimum raz i
maksimum dwa razy na zadanie, więc dostęp do retrieval był równy i
różniła się tylko kolejność oraz ramowanie. Cztery osobne sesje dały
256 odpowiedzi.

Scoring strict daje research 42 z 64, persona 43, prose 41 i generic
43. Na AVeriTeC liczby strict to 28, 30, 25 i 28 z 32. Na FreshQA to
14, 13, 16 i 15 z 32, a ta liczba strict na FreshQA mierzy głównie
scorer i wiek gold: audyt semantyczny wszystkich 256 odpowiedzi liczy
poprawne 57, 59, 56 i 57, graniczne 6, 4, 8 i 6, błędne 1, 1, 0 i 1.
Z 70 porażek strict na FreshQA 60 jest semantycznie poprawnych, 36 bo gold
indeksowane czasem z kwietniowego snapshotu przeterminowało się do
grudnia, a 24 bo gold w formie zdania albo brak aliasu nie daje się
trafić substringiem. Liczenie przeterminowanego gold jako niezgodności
zamiast poprawności daje 48, 50, 47 i 48. Każda porażka strict na
AVeriTeC to sąsiednia kategoria przy trafnej substancji w ocenie tego jednego audytora, który nie zweryfikował nowszych faktów na żywo. Koszt to 69
wywołań narzędzi i 182 sekundy dla research, 76 i 273 dla persona, 73
i 299 dla prose, 72 i 180 dla generic, przy znakach odpowiedzi 5306,
5593, 4357 i 5291.

Wobec zamrożonego falsyfikatora research nie przekroczył najlepszego
komparatora o 10 punktów procentowych i nie prowadził w żadnym zestawie, 28 wobec 30 na AVeriTeC i 14 wobec 16 na FreshQA. Sparowana różnica strict wobec persony i generic to minus 1 z 64 zadań. Przegrał z personą i generic o
jedną odpowiedź strict. Przy równym retrieval na gotowych publicznych
zestawach kolejność nie dodała mierzalnej przewagi w tej próbce. To nie
jest dowód, że kolejność nigdy nie ma znaczenia: 64 zadania, publiczne
gold z możliwą kontaminacją treningową, jedna rodzina modelu
wykonująca i audytująca, datowane gold FreshQA, samo-raportowane
wywołania narzędzi i czas sesji ramienia. Etykiet ludzkich nadal jest
zero. Druga ankieta, ślepa tylko proceduralnie, bo styl może zdradzać ramię, a publiczne repozytorium da się przeszukać po tekście pytania, niesie 64 rozłączne odpowiedzi z tego runu,
16 na ramię, pod adresem
https://research-first-human-eval-v2-antydizajns-projects.vercel.app/ ,
ocena zamyka się przed odsłonięciem gold, każdy rekord ma ocenić
minimum 2 niezależne osoby z projektu.

## Wkłady

Zacznijmy od granicy przypisania, bo od niej zależy reszta tej sekcji, a które
zdanie napisała która autorka, pakiet rozstrzyga tylko częściowo. Paulina
Janowska
nazwała fałszywy teatr u podstaw pytania z sekcji 2, a przeformułowanie w
otwarte pytanie jest nasze. Ustaliła też autorstwo tego dzieła słowami podanymi
na początku. Tylko ona może uchylić bramkę dla nazwanego zakresu, a minimum przy depozycie z sekcji 6 jest jej wyborem wartości. Gniewka, agentka AI, jest
współautorką dzieła. Pisanie, lektura i praca bramki należą do plików pakietu.

Osobno działa Hermes, druga instancja agentki, i rodzaj żeński odnosi się tu do
instancji, z nazwą Hermes jako etykietą. Zapisano dla niej 13 nowych punktów. Z
tych 13, 2 z 13 dotyczą bezpośrednio tego artykułu, a 2 z 13 misji i bramki.
Kolejne 3 z 13 dotyczą spraw poza artykułem. Pozostałe 6 z 13 to testy
konsumenta, bez treści merytorycznej w tej części. Sesja, która podała te
punkty, modelu nemotron z konfiguracji nie używała, a ceny tej sesji tu nie
zapisujemy. Cytujemy proweniencję sesji, a nie konfigurację. Wśród pozostałych
punktów są rozdzielanie osi persony i propozycja w sprawie BLOCKED. Żadna cytowana decyzja nie nadaje Hermesowi autorstwa artykułu.

Recenzje, ataki i notatki wniosły też zbiorczo subagentki. Przypisanie do
pojedynczych plików historycznych jest niepełne, więc zbiorcze nazwanie jest
granicą, a nie spisem kompletnym. Żadna cytowana decyzja nie nadaje subagentkom autorstwa artykułu. Ich praca należy do wkładów i do materiałów historycznych.

## Aneks A. Proweniencja

Materiał próby rynkowej jest w pliku research/persona-first-market-sample.md w
tym pakiecie, pobrany 2026-12-29. Sprawdzenie tożsamości jest w pliku
research/tranche-b-market-cost.md. Warunki pilotażu mają pięć nazw angielskich i wyjaśniamy je tu po polsku. Label to nazwa warunku, a tekstu jego promptu w pakiecie brakuje. Activation to rola, nazwana osoba, artefakty i metoda razem. Method-only to nazwa warunku, a tekstu jego promptu brakuje i obecność roli jest nieustalona. Generic specificity to generyczna specyficzność, kontrola dodana w eksperymencie 6, a tekstu jej promptu też brakuje. NAME_ONLY to warunek o składzie nieustalonym, a jego definicja jest
w pakiecie sprzeczna. Szósty warunek,
wnioskowany z liczenia w sekcji 3, ma w zapisie status nienazwanego. Lista ta
jest więc niekompletna jako lista warunków eksperymentu 6. W tekście głównym
piszemy po polsku etykieta, aktywacja, sama metoda i generyczna specyficzność, a
NAME_ONLY zostaje przy swojej nazwie, bo jej definicja pozostaje nieustalona i sprzeczna w pakiecie. Przez depozyt
rozumiemy umieszczenie artefaktu w
repozytorium albo archiwum, a rejestr twierdzeń i rejestr bramki nazywamy tak
jak README repozytorium. Po odcisku pliku (hash) rozpoznaje się dokładne bajty.
Jakość i prawdę sprawdza się osobno. Nasza norma dla tej pary to porównanie
wersji językowych twierdzenie po twierdzeniu, w którym liczby, statusy i negacje
mają się zgadzać. Pakiet nie zawiera zapisu takiego porównania, z mianownikiem,
datą ani odciskiem, więc spełnienia tej normy tu nie zmierzyłyśmy. Kształt
zdania wyznacza język, w którym zdanie powstaje. Polska składnia rządzi się tą
samą zasadą.

Zapytanie o nazwę w arXiv to 1 z 10 zapytań tematycznych i zwróciło 104 wyniki,
z których obejrzałyśmy 15, a 89 nie obejrzałyśmy. W szerszym przeszukaniu
tematycznym użyłyśmy łącznie 10 zapytań API i dostałyśmy 136 wpisów wstępnej
selekcji na uzgodnionej liście, z 15 wpisami zapytania o nazwę wliczonymi. Te
mianowniki celowo się nakładają, bo dotyczą różnych pytań. Przeszukanie datowano
na 2026-12-29, z kolejnością relevance, a obejrzałyśmy tylko metadane i
abstrakty. Liczby unikalnych wpisów po deduplikacji nigdzie nie podano.

Za tabelą statusu lektury podano nazwane pliki: research/arxiv-list-en.md,
research/arxiv-reading-notes-en.md, research/article-outline-en.md i
research/tranche-a-reading-en.md. Sporny status Araujo pochodzi z
research/article-research-continuation-en.md.
Ten wcześniejszy zapis mówi PARTIAL, około 31 procent tekstu głównego, przy
niepodanej podstawie tego udziału. Tabela konspektu umieszcza 7
cytowanych dzieł w szerszym zbiorze 30 pozycji. Ich wiersze to 1, 2, 3, 4, 6, 17
i 20. Basil, Hu, Xiao i Araujo zajmują wiersze od 1 do 4 w tej kolejności.
Kassis, Qiu i Gill oraz Xia zajmują wiersze 6, 17 i 20. Liczby nakładają się,
więc ich nie dodajemy ani nie odejmujemy. Zespół Araujo liczymy w szerszym
zbiorze wąsko, jak zespół Hu, dopóki spornej lektury nie domknie zapis. Status
lektury podajemy w jedynej tabeli statusu lektury w tym manuskrypcie. Lukę
liczymy, gdy zachodzi którakolwiek z tych sytuacji: tekst główny przeczytany
częściowo, dodatek albo suplement nieczytany częściowo, częściowa bibliografia
albo lektura samych podpisów rycin. Liczniki nakładają się. Po tabeli podajemy
więc liczbę pozycji z co najmniej
jedną luką.

| Pozycja | Status lektury |
|---|---|
| Basil i zespół, arXiv:2512.05858v1 | Tekst główny przeczytany w całości, ryciny znamy tylko z podpisów |
| Hu i zespół, arXiv:2603.18507v1 | Tylko tytuł i abstrakt w tym cytowaniu; notatki w pakiecie sprzeczne, przyjmujemy status najwęższy |
| Xiao i zespół, arXiv:2605.29420v1 | Tekst główny przeczytany w całości |
| Araujo i zespół, arXiv:2508.19764v1 | Status sporny: komórka konspektu mówi
całość, wcześniejszy zapis PARTIAL, około 31 procent tekstu głównego, podstawa
udziału niepodana, zamknięcie niezapisane; liczby z abstraktu; luka w dodatku,
ryciny znamy tylko z podpisów |
| Kassis, arXiv:2609.00453v1 | Lektura podzielona na 4216 linii: 2861 z 4216 przez recenzentkę, 1355 z 4216 do końca przez koordynatorkę, z dodatkiem G do O; bez lektury całości przez jedną czytelniczkę |
| Qiu i Gill, arXiv:2608.18167v1 | Tekst główny przeczytany w całości |
| Xia, arXiv:2611.15363v1 | Tekst główny przeczytany w całości, luka w suplemencie |
| Szerszy wybrany zbiór, 30 pozycji | Tekst główny w całości przez jedną czytelniczkę dla 23/30, częściowo dla 6/30, pokrycie łączne dwóch czytelniczek dla 1/30 (Kassis), przy czym zespół Araujo liczymy wąsko, póki status jest sporny |
| Szerszy wybrany zbiór, luki | Luki w dodatku albo suplemencie dla 12, częściowa bibliografia dla 2, tylko podpisy rycin dla 3 |

W szerszym zbiorze 30 pozycji co najmniej jedną nazwaną lukę według tej
definicji naliczyłyśmy dla 20 pozycji, bo liczniki nakładają się. W tekście
głównym nie twierdzimy o siedmiu cytowanych dziełach więcej, niż pozwala zakres
nazwany w tabeli. 4 z 7 cytowanych pozycji z tabeli lektury ma luki lektury. Razem jest sześć
wystąpień luk. Basil: ryciny znamy tylko z podpisów. Hu: tylko tytuł i abstrakt.
Araujo: tekst główny przeczytany częściowo, luka w dodatku i ryciny tylko z
podpisów. Xia: luka w suplemencie. Każdą nazywamy w miejscu cytowania w sekcjach
2 i 5. Przy pozycji Kassis nie liczymy luki, tylko inną granicę: pokrycie przez
dwie czytelniczki w lekturze podzielonej między nie, bez jednej czytelniczki
znającej cały tekst główny, więc twierdzenia oparte na tej pozycji mieszczą się
w granicach tego łącznego pokrycia. Granica podziału przebiega przy 2861 z 4216
linii, a po niej jest 1355 z 4216 linii. To łączne pokrycie jest poza szerszą
liczbą 23 lektur całości przez jedną czytelniczkę, we własnym wierszu podziału w
tabeli. Wśród dzieł cytowanych nie liczy się ono jako lektura całości przez
jedną czytelniczkę w żadnym przypadku. Gdy liczby lektury w plikach bocznych
różnią się od tej tabeli, obowiązuje tabela.

Kompletny wpis rejestru bramki ma 19 pól i warunków, a ta lista jest źródłem każdej listy indeksu tych pól, więc indeks, który pola przegrupowuje albo warunek gubi, osłabia definicję i daje BLOCKED:

1. artefakt, nazwany, z jego sha256;
2. plik zamrożonego planu, z listą zaplanowanych ataków i klasą każdego, recenzentkami, briefami z artefaktem, twierdzeniem albo decyzją i klasami obowiązkowymi, kryteriami PASS, FAIL i BLOCKED oraz tożsamością jednego rejestru rundy;
3. sha256 planu, wpisane do rejestru i zakotwiczone poza rejestrem przed atakami;
4. czas zamrożenia planu, ze strefą czasową;
5. klasy obowiązkowe;
6. mianownik ataków wykonanych na zaplanowane, ataki usunięte liczone jako niewykonane;
7. recenzentki, każda z identyfikatorami sesji, modelu i transkryptu oraz z atestacją, że przeczytała kanon w całości przed planem, nie pisała ani artefaktu, ani badań, na których się opiera, i pracowała osobno;
8. ataki przypisane każdej recenzentce i ataki przez nią wykonane, co najmniej jeden wykonany atak na recenzentkę;
9. werdykt dla każdego ataku i werdykt całościowy rundy;
10. cytowany dowód dla każdego ataku, z raportem każdej recenzentki i scenariuszem ataku związanymi sha256 ich dokładnych bajtów pliku;
11. rozstrzygnięcie każdego ataku, z dowodem przy odrzuceniu ataku, a odrzucony FAIL dalej jest FAIL;
12. mianownik pokrycia każdej recenzentki: inwentarz zakresu jednostek artefaktu, potem sprawdzone w całości, pominięte i dlaczego, wobec tego inwentarza;
13. pole aneksu: odcisk aneksu i czas aneksu ze strefą czasową, zakotwiczone poza rejestrem przed wykonaniem dodanego ataku, albo jawny null liczony tylko, gdy zamrożony plan dodanego ataku nie wymienia, a mianownik równa się liczbie zamrożonej;
14. wersja kanonu i odcisk ciała kanonu;
15. czas werdyktu i czas zapisania wpisu, każdy ze strefą czasową;
16. pole uchylenia: dokładne słowa Pauliny z kanałem i źródłem, z których pochodzą, zakres, odcisk artefaktu i czas uchylenia ze strefą czasową, przed krokiem, który uchyla, albo jawny null;
17. sha256 tego wpisu z kanonicznego JSON jego pozostałych pól, zdefiniowanego niżej, i link do poprzedniego wpisu albo jawny null dla pierwszego wpisu;
18. podstawa odcisku tego linku, nazwana, albo jawny null dla pierwszego wpisu, przy podstawie odcisku wpisu nazwanej w każdym wpisie;
19. kotwica zewnętrzna obejmująca odcisk tego wpisu, depozyt odcisku albo poświadczony zapis, zakotwiczona po tym wpisie i przed każdym depozytem, z czasem kotwicy ze strefą czasową i pochodzeniem kotwicy.

Kanoniczny JSON znaczy tu jeden obiekt JSON pozostałych pól. Klucze sortują się według punktów kodowych, separatory to przecinek ze spacją i dwukropek ze spacją, a znaki spoza ASCII zapisujemy tak, jak są. Odcisk wpisu to sha256 bajtów UTF-8 tego tekstu. Odciski raportu i scenariusza to sha256 dokładnych bajtów pliku.

Wpisowi ufamy dopiero przy kotwicy obejmującej jego odcisk, złożonej po wpisie i przed depozytem. Łańcuch przepisany po fakcie i dopiero
wtedy zakotwiczony nie spełnia tej reguły, choćby pola wyglądały na kompletne.
Sam łańcuch wewnątrz rejestru da się przepisać od zera. Wpis bez
wymaganego pola jest według projektu BLOCKED, a historyczne gołe wpisy PASS w
tym pakiecie zostają przy wpisie bez oznaczenia, więc zaliczeń bramki z nich
tu nie robimy.

Znane luki rejestrów bramki streszczamy, a rozstrzygają notatki w rejestrach.
Wszystkie trzy rejestry w pakiecie są niekompletne i mają z tego powodu werdykt BLOCKED.
Dotyczą konspektu, manuskryptu angielskiego i manuskryptu polskiego. W rejestrze
angielskim runda 13 ma cytowany dowód przy 9 z 9 ataków. Runda 22 ma tam gołe
werdykty, z cytowanym dowodem przy 0 z 9 ataków. Runda 3 rejestru polskiego i
zapis konspektu też mają cytowany dowód przy 0 z 9 ataków. Takich gołych wpisów
nie liczymy jako zaliczeń bramki. Wczesne rundy manuskryptu nie mają wpisów
zamrożonego planu, wpisy werdyktów rund od 1 do 7 nie mają wymaganych pól, a
wpis korekcyjny rundy 8 nazywa brakujący cytowany dowód. Werdykty korygujące
rund od 14 do 21 napisano po fakcie i brakuje im pól dla każdego ataku we wpisie
werdyktu. Planów rund od 1 do 21 manuskryptu angielskiego w tym pakiecie
brakuje. Część późniejszych rund też nie ma osobnego pliku planu w tym pakiecie.
Rejestr konspektu nie ma swojego pliku planu, a polski rejestr nie ma planu
rundy 2. Część wpisów nie ma też pól odcisku kanonu, rozstrzygnięć albo
recenzentek. Streszczenie to wszystkich luk nie wylicza. Do linii 12
angielskiego rejestru łańcuch odcisków jest przerywany. Pole poprzedniego wpisu
występuje w liniach 8, 10 i 12 i weryfikuje się tam z poprzednią linią ze
znakiem nowej linii, przy podstawie nienazwanej. W liniach od 2 do 7 oraz 9 i 11
pola tego nie ma. Od linii 13 dalej łańcuch się weryfikuje. Wpisy od 13 do 24
oraz od 42 do 44 nazywają podstawę jako sha256 bajtów poprzedniej linii bez
znaku nowej linii. Wpisy od 25 do 41 nazywają tylko sha256 bajtów poprzedniej
linii, a kwestia znaku nowej linii pozostaje w nich nierozstrzygnięta.
Przeliczenie pokazuje, że te 17 wpisów używa wariantu bez znaku nowej linii. Tę samą podstawę podaje indeks bramki. Nie twierdzimy więc, że rejestr jest
kompletny, ani w tym streszczeniu, ani w rejestrach.

Własne artefakty cytowane jako przypadki, z ich materiałami w tym pakiecie:
research/priming-audit.md, polski oryginał, dla pilotażu primingu. Liczby pilotażu pochodzą też z pliku research/research-plan-and-claim-ledger.md, polskiego oryginału. Rejestr ten daje obie liczby wywołań, 360 i 432. Daje też punktowy szacunek generycznej specyficzności i poziom 95 procent. Podaje obie wartości +0,46 obok siebie. Szacunek kontrastu metody i jego przedział są w obu zapisach. Audyty
born-rule i Ramsey znajdują się w research/born-ramsey-audits.md, polski
oryginał. Materiał konspektu znajduje się w research/article-outline.md, polski
oryginał, dla artefaktu konspektu i jego tabeli lektury. Angielskie odpowiedniki
tych plików mają inne bajty i inne odciski, więc odcisk cytowany z jednej wersji
językowej wskazuje tylko tę wersję.

## Aneks B. Szkic rachunku kosztu, bez pomiaru

Nasz szkic podajemy po to, żeby przyszły projekt miał pola do uzupełnienia. Zmierzonego rachunku tu nie ma, a C9 dalej zostaje niezmierzone. Każdy rachunek według tego szkicu dostaje BLOCKED według sekcji 6. Pole bez dowodu kosztu, nieliczony rodzaj kosztu, pominięte pole i nazwane obejście też zatrzymują. Milczenie zatrzymuje tak samo, a rachunek zatrzymany daje zero sumy i zero decyzji o koszcie.

Jednostki, zdefiniowane raz tutaj:

- zdarzenie rozliczeniowe tokenu, rozdzielone według rodzaju i modelu:
  wejście, wyjście, zapis pamięci podręcznej, odczyt pamięci podręcznej i
  rozumowanie zostają w osobnych wierszach, a token wracający jako wejście w
  późniejszym wywołaniu jest nowym zdarzeniem rozliczeniowym w wierszu
  wejścia;
- użycie narzędzia: jedno zapisane użycie narzędzia, także użycie wewnątrz
  odcinka sesji;
- odcinek sesji recenzentki: w tym szkicu co najwyżej 60 minut i co najwyżej
  20 użyć narzędzia, a dłuższa sesja dzieli się na każdej granicy i każda
  część liczy się osobno;
- osobominuta człowieka: aktywna praca człowieka, z równoległą pracą
  recenzentek będących ludźmi dodaną, i co najwyżej 60 osobominut jednej osoby
  w jednej godzinie zegara;
- opłata stała: jedna opłata za jeden nazwany okres, we własnym wierszu, z
  abonamentem i stałą infrastrukturą nazwanymi w tym wierszu;
- minuta opóźnienia kalendarzowego: czas czekania w kalendarzu, poza sumami
  zasobów.

Przyszły projekt mógłby sumować jednostkę tylko z tym samym rodzajem i tą samą jednostką. Wiersze tokenów nazywają wersję modelu, a pozostałym wierszom pól tożsamości w tym szkicu brakuje. Wiersz z ceną nazywa też źródło taryfy
i jej datę albo zostaje bez ceny. Gdy dowód od dostawcy zdarzeń pamięci
podręcznej albo rozumowania od wejścia lub wyjścia nie oddziela, rachunek
dostaje werdykt BLOCKED. Dziennik rozdziela pracę użycie narzędzia po użyciu
albo minuta po minucie, w tej ziarnistości albo drobniejszej. Dziennik grubszy
rachunek zatrzymuje. Koordynację i pracę merytoryczną rozdzielamy wewnątrz
każdego pola tam, gdzie dziennik je rozdziela. Praca merytoryczna obejmuje
lekturę, atak, pisanie napraw, tłumaczenie i weryfikację. Koordynacja obejmuje
kierowanie, planowanie napraw, rejestr, rejestr bramki, dziennik aktywności i
sprawdzanie deklaracji. Praca, której dziennik rozdzielić nie umie, trafia do
pola mieszanego, a pole mieszane rachunek zatrzymuje według sekcji 6.
Recenzentki subagentki czasu człowieka w tym szkicu nie zużywają. Ich praca
wchodzi do wierszy tokenów i użyć narzędzia, a sterowanie nimi przez człowieka
wchodzi do osobominut. Liczby aktywności, na przykład ataki zaplanowane i
wykonane albo rundy naprawy, podajemy obok wierszy zasobów. Do sum zasobów
liczb aktywności nigdy nie dodajemy, bo lektura mieści się w ataku, a ataki
mieszczą się w rundach naprawy.

## Bibliografia

Dzieła cytowane:

- Savir Basil, Ina Shapiro, Dan Shapiro, Ethan Mollick, Lilach Mollick,
  Lennart Meincke. Prompting Science Report 4: Playing Pretend: Expert
  Personas Don't Improve Factual Accuracy. arXiv:2512.05858v1, 2025-12-05,
  cs.CL. Rozbudowana etykieta domenowa. Luka lektury: ryciny znamy tylko z
  podpisów.
- Zizhao Hu, Mohammad Rostami, Jesse Thomason. Expert Personas Improve LLM
  Alignment but Damage Accuracy: Bootstrapping Intent-Based Persona Routing
  with PRISM. arXiv:2603.18507v1, 2026-03-19, cs.AI. Luka lektury: przeczytano
  tylko tytuł i abstrakt.
- Shuai Xiao, Su Liu, Weikai Zhou, Jialun Wu, Xinjie He, Zhiyuan Lin, Qiyang
  Xie. When Does Persona Prompting Actually Help? A Retrieval and Metric
  Analysis of Expert Role Injection in LLMs. arXiv:2605.29420v1, 2026-05-28,
  cs.AI, cs.LG. Proweniencja: wynik zbiorczy nieodtwarzalny, mianownik typów
  pytań krótszy o 6, podejrzane cytowania w sekcji I.
- Pedro Henrique Luz de Araujo, Paul Röttger, Dirk Hovy, Benjamin Roth.
  Principled Personas: Defining and Measuring the Intended Effects of Persona
  Prompting on Task Performance. arXiv:2508.19764v1, 2025-08-27, cs.CL. Wersja
  opublikowana: Proceedings of EMNLP 2025, DOI
  10.18653/v1/2025.emnlp-main.1364. Czytana wersja: wersja arXiv, a nie wersja
  z materiałów EMNLP 2025. Liczby 9 modeli i 27 zadań pochodzą z abstraktu.
  Status lektury sporny, domknięcie niepodane. Luki dotyczą
  wersji arXiv: tekst główny przeczytany częściowo, dodatek nieczytany
  częściowo, ryciny znamy tylko z podpisów.
- Timothy Kassis. mimeo: Compiling Public Expert Corpora into Agent Skills and
  Testing What Transfers. arXiv:2609.00453v1, 2026-08-31, cs.AI. Lektura
  podzielona: 2861 z 4216 linii i 1355 z 4216 linii, tylko pokrycie łączne.
- Eric S. Qiu, Joyce Gill. Adversarial Review: Structured Disagreement for
  Grounded Agentic Code Review. arXiv:2608.18167v1, 2026-08-16, cs.AI, cs.SE.
  Przyjęcie podano tylko w polu Comments wersji arXiv pobranej 2026-12-29.
  Wersji z materiałów konferencyjnych dla niego w pakiecie nie ma.
- Qianxue Xia. Agreement Is Not Assurance: Evidence-Independent Safety Gates
  for Agentic AI in DER-Rich Distribution Grids. arXiv:2611.15363v1,
  2026-11-11, eess.SY. Luka lektury: suplementu nie przeczytano.

- Michael Sejr Schlichtkrull, Zhijiang Guo, Andreas Vlachos. AVeriTeC: A
  Dataset for Real-world Claim Verification with Evidence from the Web.
  NeurIPS 2023 Datasets and Benchmarks, arXiv:2305.13117. Licencja zestawu
  CC BY-NC 4.0.
- Tu Vu, Mohit Iyyer, Xuezhi Wang, Noah Constant, Jerry Wei, Jason Wei, Chris
  Tar, Yun-Hsuan Sung, Denny Zhou, Quoc Le, Thang Luong. FreshLLMs:
  Refreshing Large Language Models with Search Engine Augmentation.
  arXiv:2310.03214, 2023.

Powrót do [README repozytorium](../README.pl.md) i [indeksu
artykułu](README.md#polski).

Źródła nocne, publikowane obok tego pakietu w repozytorium pod q0-experiment/night3/, z SHA-256: night3-prose-recalc.md 0f39ec5959ed693bc41fb5e42c688a57eaec16e4696366b3a40032e5ba640f03, night3-pilot-results.md eda182ec5059db12a05f093336e980471cd95b9422bb5a3db227e00cdffdcd51, night3-research-arm.md 0e174ee432f890b1046c01939106d724a6d0094453c59f1173f3e9d361bfbce2. night3-pilot-tasks.jsonl 8fd188c86d5f2643d262822f9a655f2d3d1edf843096a72b65b0f1dfd1066286, night3-pilot-answers.jsonl a26ec6bd036f7254e3a53b3ce270bf97b490cdc97dcd98e2dab0271bec1b37e1, night3-research-arm.jsonl 885c9000a15b0faec54a799e2f81ea534199c0730c155c675a3046221c0aea25, night2-hard-protocol.md 0b3a1ca964ff7694b1aa510a01397addbe607b1419f042e0f6870d79c3219804, night2-hard-results.md 3487ba7dce41c50546d201aca04696fd2eb701c8fc90e57dde38a8f5c5cabeb6, night2b-hard-results.md c35d136f867bf8bd6f07297070be64a5e678f3e08b0855662b311ff71ae73e78, night2-cost-retrieval-audit.md 8b7563eefc630566f2e7bc3c01cadc29e85ffa152a9a46d59dff082126fd5c1a.
 Źródła zestawu głównego, opublikowane obok pakietu w q0-experiment/night4/, SHA-256: night4-protocol.md 647f9fed5bab39eec41c0e1c4251e3d63391d13a1504f848afe946fd10ec8ef6, night4-results.md f96532da1a8fbc85e31fa7f3f9722243e536325466d6fecdb50976a8c16083d3, night4-semantic-audit.md 0a2d954568c542db7ba4a9451b4060e8bac0551cad6df122cf8425dd7f0691ca, night4-q-all.jsonl 408e8db1fbac016adcdddee98113792f97aba3b6be35f5252c2cb374c2f0f9fa, night4-gold-all.jsonl 53700e09c213ef2cdcf5c36c9a2a5528edef45c4423ea3319ef9fe6f2e388ace, night4-ans-research-all.jsonl 3cf5f123813b593ba87fd79f7e2592db5b4d04f157d1b9f9f6c1cc2dab07ad12, night4-ans-persona-all.jsonl bd6eef4132e3f7ac76a5d6b433a9dd5f8628f7aeba8395b2c0026af7a95b37bc, night4-ans-prose-all.jsonl 625da332cef981674ffe12f3d9f48067e8400e56c9e0b8c0e9ea6644ccbb4e70, night4-ans-generic-all.jsonl 4a7af8169be4ecbe6afa8d35a4f34d8c84c1ef301c7fc3fcaecf4c0254f2141f, night4-score.py c4240e22d44a81f95397406e9bb225e887d7c255f04555264547fc8cadb15f2d. night4-arm-prompts.md a9d479fb7334400a1e9af3dd7be1181e63362acd3a4d0622c487c2432e07f942, night4-merge.py 048772e18d391b251ed8e9ab1ac636e0c66bf211e3dcc4ef5cf9f1c1640e7043, night4-ans-persona-fix.jsonl 7a1ad8c996bd3ea8de261f2ff9652bb2011cb4900881ea21447873af1157a830, night4-ans-generic-fix.jsonl 73d96c7f3932898e842b2a03410796774194cd99120e4e611e28c235656a1f2a, night4-ans-research-fix.jsonl e56b29ecac51bff60c17cc7a042e64ba047bac580938a469962289172c3a47e2. night4-ans-research-a.jsonl 4356587b7142cf6248201224d71216b444b4d40298bfdd3d9ca9eb93eb015031, night4-ans-research-b.jsonl abea3a5c76211cda3e4cabfa5718acfdb6e41829b78bea2c68ac1d397c3c015b, night4-ans-persona-a.jsonl cfcd12108e19d7f22bdf6d22886f95388e80c6ce8c2d4853c586b97c547c18d3, night4-ans-persona-b.jsonl acb706dd95f85126345063bd3df03d85b4f774dd9ea7554f843a7223242ba25d, night4-ans-prose-a.jsonl 166ad386940de8e26aa71eb0213f7210fcf3f7d71a7861aed4c77616f678545c, night4-ans-prose-b.jsonl c9c66244f70715aa8750a52e68904f4aae967bc94cec29a48ef3c4fb7fb348ea, night4-ans-generic-a.jsonl 0c879d3fa69b4e075f34843fce26db34cc5f803d66fa488f1b79445e5ee40311, night4-ans-generic-b.jsonl 1017541e00abd364dd80006a2ae4980af6c7a6ab5c6c19a682b9ad3011ee1cd2. Źródła audytu uzupełniającego, opublikowane obok pakietu w q0-experiment/night5/, SHA-256: night5-protocol.md 90f8428449b0b926da3dab6301f3c3ece7277002f0987da17d3f929ddc207d2f, night5-audit-sample.jsonl 82eba2f251bdccb36f53a275e42cf5ae0bddd5807b5e044886426279d5bf8c4c, night5-semantic-audit.md 917b4d95b770f167eb562fbb96c3489af8fc2d556b6dd0a8130d4e26499efc68. Źródła drugiego audytu uzupełniającego, opublikowane obok pakietu w q0-experiment/night7/, SHA-256: night7-protocol.md 80449a4e46cdfc7e42f18dcdb3968d35a99f622254ca9c45dd5638d071503908, night7-audit-sample.jsonl a70bed3205fedc3d45852196af5047c986dc85f9ce0db865f4a07f4ca177f822, night7-semantic-audit.md cb2c39f09d8fe7fe50b46e70ca5da91ee5e9f1ce63b7431ef36bddae8f8c3a6a. Źródła trzeciego audytu uzupełniającego, opublikowane obok pakietu w q0-experiment/night8/, SHA-256: night8-protocol.md 27bd832b7bb86af4041b11f43d108b81f7853ec9d16d57a099da50c63b4a8ca5, night8-audit-sample.jsonl 0d9b4c5a48609e3de57ff478327f915376ac76dd13d44f5f57c40cc322180f5d, night8-semantic-audit.md 88495d001672dc0cd588a37b28c238f1d3653d73e4ab338742e25f727645f12d. Źródła czwartego audytu uzupełniającego, opublikowane obok pakietu w q0-experiment/night10/, SHA-256: night10-protocol.md 80cb337e01905dcc7749ec0f4759d769042d915e70ca54a864a048b54b5187a1, night10-audit-sample.jsonl e9084a50fa560f188dbcec2d1babf6cc8ce0e0809e4d85008ddde7da19b53e7f, night10-semantic-audit.md a68ac2ec7751b83e986fee51c4ead144631e2c516c4d9b528655c711932076be. Źródła szóstego audytu, opublikowane obok pakietu w q0-experiment/night11/, SHA-256: night11-protocol.md a4e39a5cdc64d7cfac73d539a1e04c606b73c01773bccffffb35a2044e5df923, night11-audit-sample.jsonl 2220f1c3c29b043e1219f4ec720142933f1bc6aabf243c57097c52c58ccc46d9, night11-semantic-audit.md 9ad0c7e7e7d32ed31151ffc09676331052a1c02bdbf034a7256de24a591df261. Źródła piątego sprawdzenia, do publikacji obok pakietu w q0-experiment/night9/, SHA-256: night9-protocol.md d198aec343fcd4967dc0749a30706896dd88091e3cb417caefdf6601db2e7b1c, night9-results.md 18628c018882c9c2a2fd7195ffb8a67b2afa8d9ddf0cae771b949a16b6a7d3eb, night9-results-pl.md 00f505beff265ddc59a4445fbd33ba0899f7cd1f480cfbfe5985f169262e0323, night9-results-raw.txt fe6491888e48cff6ac98e6e44f6542c71af18d48a3534c4e9fcbd82c2ee0ebd3, night9-runner-briefs.md d960d862aabc656eb1b150a9f888dd203ee66df641e1a7ef0495edc6bd3fe785, night9-q.jsonl ecbb72bcbf0c7f170c0839ee2f551ee46d6893ed9f914b01e278e5ffda38950a, night9-gold.jsonl 61ca56551e0dd21caee2c449b6a1118eff2bb281587f6742d481239719b52e2a, night9-ans-rr.jsonl 560f19df9b086a037feff8f8fc8af83a3da9ca3860f8fc1d7da8076d86cd8b4a, night9-ans-pr.jsonl b37318079e0a32e8103bc1cf52c3209962f7999bb868015c06c4270229dd8425, night9-ans-r0.jsonl b71646f7cfb87a7cca5f922f73b0a249beb8dcc20eb62e4a3db8b159ce0caaeb, night9-ans-p0.jsonl b71646f7cfb87a7cca5f922f73b0a249beb8dcc20eb62e4a3db8b159ce0caaeb, night9-score.py 2300deaa22427192da728f222f1213cb0e4c26cc0e775b81b43a964fd12a7a92.

Źródła gotowych zestawów, publikowane obok pakietu w q0-experiment/ready-set/, SHA-256: ready-set-protocol.md df87ddcfa9c680dfb24001da11e1198049516e9c4141d7fbad3748f2f3984004, ready-set-sources.md d0a841e54d3f6e1a7ac6169c3baa5171257af91feea2c44ea31525e17b439e43, ready-set-thinking.md 64098bc9f5d9ee5cd0f46618c9c7239f7ce38d918760828a3e3e921b8bb39278, ready-set-results.md 760b4acb9569b4e2ba7f4c531dfc0c668e500d01188435a25daaac6924856704, ready-set-results-pl.md f052216448676ec1d8be5b8103d72e7d163925ab895cea7b7fb0252197fd5f4b, ready-set-audit.md 6843aeec97c74c068b473608740452bd461e70c7002a5f3e1d365d2df9622d33, ready-set-tasks.jsonl 8dcf23d53feb29d6a107cdaee4093bd556cdeec4c3e56e660dc95283104fdb06, ready-set-gold.jsonl eb1fcd853bded43330a5d37152c499d2ae24500ef3b1175793e15920a7eabbd4, ready-set-ans-research.jsonl f3596bca6f54895047d4c8b39512821fbf4645c92908d3cb4fc38af5a34b163f, ready-set-ans-persona.jsonl 9ecefba33d1248e185050dab8c4b3828d7aec8f6f04f4af24ae681fa554185fb, ready-set-ans-prose.jsonl e805ac6bb5afd2d3bffbefdfe3fd9ea69e53d348b414202d070b587eac90b01e, ready-set-ans-generic.jsonl f959eb4935d0c03e7e6fd9ee4d4264366e7c2e3e8dfdc8e790cea7503fd14231, ready-set-score.py e9aa2dcdc24b9e90af467bf226c14de47de2b2e1810ae10d7c37045f1b1b3104, ready-set-results-raw.txt acf041a9edd383f89a1e7a84cb16525fdaddeeadde59a8dbc7b41a7d298c63e8.

Hashe audytu i ankiety gotowych zestawów: ready-set-audit.jsonl 8e0840c4fe852053656fcf55e55949443377fad6a015ca029cfb15d729e50fe3, ready-set-survey-receipt.md 684e4251ca322de5323cd036a458295230761be626ac732221a72898002693d5, ready-set-persona-brief.md a6145e89b0e1062cb64531c89b79456fa8376437b54d9e52d23f90ec8d462d78, ready-set-prose-draft.jsonl 007acf0e80866cffb11f80bfe728c31663e6ba091c1d585142e88651f0deba18, human-eval-v2/items.json 97e1b0dd42b0cac1230095bffe36255a1bc19ab985584aad1d5a7ad92b18a3d7, human-eval-v2/index.html 63741943eca577b36a57a623556d90073277ca175c091f8b2a1a6d6c3b515773.
