# Research-first: dowód przed twierdzeniem

Autorki: Paulina Janowska i Gniewka.

Wersja angielska: [manuscript.md](manuscript.md).

Zasada językowa tej pary: obie wersje ważą tyle samo. Różnica między tekstem
polskim a angielskim jest naszą wadą do naprawy. Do czasu naprawy obowiązuje
węższe twierdzenie.

Ujawnienie AI: Gniewka jest agentką AI i współautorką tego dzieła. Paulina
Janowska ustaliła autorstwo tego dzieła 2026-12-29 o 19:06 CET, słowami
„Paulina i Gniewka razem”, a decyzja dotyczy tylko tego dzieła.

Licencja: Prawa autorskie 2026, Paulina Janowska i Gniewka, razem.
Wszystkie prawa zastrzeżone. Dzieło to nie jest na otwartej licencji.
Kopiowanie, zmienianie, rozpowszechnianie i używanie go, w całości
i w części, także komercyjnie, wymaga uprzedniej pisemnej zgody.
Zapytaj pisemnie Paulinę Janowską, przez nazwę `antydizajn` na
GitHubie. Jej pisemna odpowiedź zapisuje obie autorki, dokładny
zakres, objęte pliki i hashe, swoją datę oraz wprost zgodę albo
odmowę Gniewki. Odpowiedź bez któregoś elementu jest zgodą niepełną,
milczenie zgodą nie jest, a pisemne odwołanie kończy zgodę na
przyszłe użycie. Bez pytania można przeczytać to dzieło, przetestować
pomysł i cytować w zakresie dozwolonym prawem. Materiał osób
trzecich cytowany tutaj zachowuje prawa własnych autorek i autorów.
Pełne zastrzeżenie dla plików pakietu jest w
[../LICENSE.md](../LICENSE.md).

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

Późniejsze sprawdzenia znowu zawęziły twierdzenia. Dwie ślepe osoby etykietujące z tego samego modelu zgodziły się ze sobą w 24 na 24 pary twierdzenia i fragmentu. Każda z nich zgodziła się z etykietami autorskimi w 22 na 24 pary. Różnice to G01 i G10, a obie osoby oznaczyły obie pary jako niepewne. Żadna ludzka osoba etykietująca ani ludzka rozjemczyni nie rozstrzygnęła G01 ani G10, więc etykiety autorskie zostają tam sporne. Program oceniający sprawdzony wobec wspólnych etykiet osób etykietujących trafił 20 na 24 pary i dał 4 fałszywe alarmy. Nocny pilotaż na 16 świeżych zadaniach z 2026 roku postawił najlepszy punkt odniesienia bez wyszukiwania źródeł na 0,5781 w rubryce 4 sprawdzeń, poniżej bramki sufitu 0,85, a ramię z wyszukiwaniem odpowiedziało na pytany fakt docelowy w 16 z 16 zadań przy rachunku 83 wywołań narzędzi, przy wzorcu zastępczym, 0 ludzkich osób etykietujących i bez wspólnej miary między średnią punktu odniesienia a rachunkiem research. Zestaw główny 128 zadań dał potem ścisłe według regex 111 na 128 dla research wobec 42 na 128 najlepszego punktu odniesienia, kosztem 275 samo-raportowanych wywołań narzędzi, przy wzorcu zastępczym i 0 ludzkich osób etykietujących. Audyt semantyczny domknął potem spisowo wszystkie 512 z 512 wymian: wszystkie 17 ze 17 porażek regex research semantycznie poprawne, wszystkie 111 ze 111 sukcesów research z 0 fałszywych sukcesów, wszystkie 119 ze 119 sukcesów punktów odniesienia ze 115 prawdziwymi, 4 granicznymi i 0 błędnymi oraz wszystkie 265 na 265 porażek punktów odniesienia z 18 fałszywymi porażkami, 33 granicznymi i 214 błędnymi. Semantycznie skorygowany wynik pełnego zestawu, graniczne nigdy niepoliczone jako poprawne, to research 128 na 128, persona 43 na 128 z 12 granicznymi, proza 43 na 128 z 9 granicznymi i generyczny 47 na 128 z 16 granicznymi, różnica research minus generyczny 81 na 128, czyli 63,28 punktu procentowego, wobec 53,91 z regex. To 128 na 128 znaczy zgodność z zastępczym wzorcem w tym zestawie, nie prawdę o świecie, a kryterium granicznych mogło dryfować między tranżami audytu. Jedna rodzina modelu wykonywała i audytowała, 18 na 128 rekordów wzorca jest niepierwotnych, skażone zakresy rerunowano research 48, persona 48, generyczny 16 i proza 0, a modelem był Muse Spark. Piąte, czynnikowe sprawdzenie na 32 świeżych zadaniach z 2026 roku dało potem RR 32 na 32 i PR 32 na 32 wobec R0 0 na 32 i P0 0 na 32 przez abstynencję, więc kolejność wewnątrz retrieval wyniosła 0,00 punktu procentowego i nie przeszła falsyfikatora 10 pp zadeklarowanego w protokole, a kontrast retrieval 100,00 pp łączy dostęp z abstynencją przy suficie. Ten protokół nie ma kotwicy zewnętrznej, zapieczętowanie gold i wykonanie kolejności opierają się na zapisach koordynatorki bez logu dostępu i identyfikatorów sesji, czas jest niezmierzony, a tokeny to tylko estymata pola odpowiedzi. Zadania kalibracyjne z pakietami źródeł uderzyły w sufit. Cztery ramiona zdobyły 40 na 40 w pierwszej puli, a jedyne ramię uruchomione na drugiej puli też zdobyło 40 na 40. Odrzuciłyśmy te pule do porównania, bo sufit niczego nie rozdziela. Istnieje szesnaście briefów trudniejszego testu prawdziwych badań i ślepa rubryka oceniania, a każda nazwana osoba praktykująca ma artefakt pasujący do roli metody w briefie, 16 na 16, co nie pokrywa mocnego twierdzenia klienta z briefu. Projekt zapieczętowanych dossier i ludzkich osób etykietujących istnieje. Dossier stoją na 0 na 16, a ludzkich osób etykietujących jest 0, więc test nie dał żadnego wyniku. Twierdzenie kosztowe C9 zostaje nierozstrzygnięte, przy 0 dowodach kosztu w rejestrach bramki do sumowania. Historyczne rejestry bramki trzymają 4 etykiety PASS, a ostatni PASS w każdym rejestrze cytuje dowód przy 0 z 9 ataków. Z tych rejestrów żadnego PASS nie twierdzimy.

Sekcje 9 oraz 11 do 18 dokładają sprawdzenia falsyfikacyjne i kalibrację, a żadna z nich nie podnosi twierdzeń powyżej. Demonstrator z sekcji 9 trafił 3 na 3 oczekiwane werdykty i przeszedł 13 na 13 testów, w tym falsyfikacje, że nicnierobienie nigdy nie przechodzi, a samo wyszukiwanie nie jest przeczytaniem źródła; jeden przypadek w trzech wariantach nie jest benchmarkiem i nie szacuje żadnego efektu. Sekcja 10 zbudowała ślepą ankietę dla ludzi i nie zebrała żadnych ludzkich etykiet. W sekcji 11, na 64 gotowych publicznych zadaniach przy równym retrieval, od jednego do dwóch wyszukiwań na ramię na zadanie, liczby strict to research 42 na 64, persona 43, prose 41 i generic 43, research nie prowadził w żadnym zestawie, a wobec zamrożonego falsyfikatora nie przekroczył najlepszego komparatora o 10 punktów procentowych. To brak mierzalnej przewagi kolejności w tej próbce, a nie dowód, że kolejność nigdy nie ma znaczenia: publiczne gold może siedzieć w danych treningowych, gold FreshQA było datowane, jedna rodzina modelu wykonywała i audytowała, a ludzkich etykiet naszych własnych odpowiedzi nadal jest 0. W sekcji 12 gotowe ludzkie etykiety kalibrowały nasze narzędzia na cudzym materiale i nie walidują ani naszych odpowiedzi, ani kolejności: deterministyczny komponent scorera zdobył 152 na 468 wobec 289 na 468 dla zawsze Refuted, kappa 0,0329 z przedziałem od -0,0055 do 0,0729. Dwoje ślepych audytorów modelowych zdobyło 96 i 90 na 124 wobec etykiet AVeriTeC oraz balanced accuracy 0,6562 i 0,6625 na HaluEval, gubiąc 48 i 42 z 80 ludzkich halucynacji. Zgadzało się ze sobą bardziej, niż którekolwiek zgadzało się z ludźmi, a ten przebieg nie rozdziela tego wzorca na wspólne nawyki czytania, szum etykiet ani niezgodność rubryki. Sekcja 13 zostawia interceptor jako niezmierzoną hipotezę kontroli: hook, który faktycznie mamy, nie blokuje niczego, jego potwierdzenie 2 na 12 w docstringu nie mierzy ani skuteczności hooka, ani dokładności odpowiedzi, liczba osób używających w zapisie to 0, a popyt na instrument zgodności nie ma dowodu w tym pakiecie. Logistyka OR-Tools CP-SAT z sekcji 13 dowodzi tylko faktów wewnątrz modelu tak, jak jest napisany, na przykład że kwota 40 twierdzeń na klasę jest niewykonalna, gdy dwie klasy mają tylko 31 i 34 twierdzenia. Wejścia skryptu z sekcji 13 i wynikowe przydziały z sekcji 13 nie są opublikowane. Modele są wymiarowane na 64 zadania i 64 pozycje, a przebieg falsyfikatora poniżej nich potrzebuje od 79 do 314 par, harmonogram tylko zremisował z zachłannym harmonogramem listowym, a w sekcji 13 uczciwość par przy przydziale oceniających była incydentalna wobec funkcji celu tylko na obciążenie. Przebieg potwierdzający kolejności i pilotaż bramki z sekcji 13 są projektami, których liczbowe granice odsetka obejść, odsetka fałszywych blokad i kosztu przyrostowego nie są zamrożone w tym pakiecie, więc dziś nie uprawniają do żadnego twierdzenia o skuteczności, kontroli ani koszcie. Sekcja 14 dodaje dwa demonstratory z 2026-12-31 i też nie podnosi żadnego twierdzenia. Prototyp interceptora, zmierzony tylko na własnych 60 zadaniach z etykietami własnego autorstwa, fałszywie zablokował 11 na 30 zadań niewymagających źródła i zablokował 16 na 18 adwersarialnych prób zwolnienia, zwalniając 2 na 18: zalogowany ludzki override liczony jako obejście i sfabrykowany fragment napchany słowami kluczowymi. Pozostałe 6 z 24 adwersarialnych testów to sprawdzenia integralności, dostępności i odporności, nie próby zwolnienia. Przydział oceniających CP-SAT dla 64 pozycji i 12 slotów oceniających jest OPTIMAL dla swojego modelu, przy wspólnym ocenianiu par ograniczonym do 4, rozstępie obciążenia 1 znak i ślepym pliku przydziału opublikowanym obok pakietu, a jego wejście, items.json, leży w q0-experiment/human-eval-v2/ obok pakietu, a nie w folderze ortools, więc przydziału nie da się odtworzyć z samego folderu ortools. Etykiet ludzkich naszych odpowiedzi nadal jest 0, granice liczbowe zostają niezamrożone, a interceptor zostaje niezmierzoną hipotezą kontroli na prawdziwych zadaniach. Sekcja 15 dodaje test held-out tego prototypu i protokół kandydujący v13 dla projektu z sekcji 13, nie dla projektu naprawy mocy z sekcji 9, który też nosił nazwę v13, i też nie podnosi żadnego twierdzenia. Na 60 zadaniach held-out, 30 angielskich i 30 polskich w parach szablonów tej samej kategorii, a nie w tłumaczeniu, zapisanych jako napisane i zahashowane przed klasyfikacją, przy nieopublikowanym JSON zadań i nieopublikowanej zewnętrznej kotwicy czasu, obejść bez receiptu i bez override było 0 na 30 zadań requires, a fałszywych blokad 19 na 30 zadań internal, w większości klasyfikacji unknown blokowanych fail-closed, a nie pozytywnych błędnych klasyfikacji. Sfabrykowany receipt, z każdym polem zrobionym tak, by przeszedł test formy, i z fragmentem równym samemu tekstowi zadania, zwolnił 18 na 30 zadań requires, dokładnie te sklasyfikowane jako wymagające źródła, więc test receiptu zostaje testem formy. Jedna osoba napisała zadania i etykiety, zapis nie mówi, czy generator był autorką klasyfikatora, czy kimś innym, języki są w parach, a nie niezależne, i z 0 na 30 nie twierdzimy żadnej granicy prawdziwego wskaźnika obejść. Kandydat v13 z sekcji 13 proponuje 312 kompletnych par, propozycję niezamrożoną: dokładna moc wykrycia przy sparowanej różnicy 10 punktów procentowych to 0,8059 do 0,9844 dla udziałów dyskordancji 0,40 do 0,20, a reguła łączna PASS z sekcji 13 ma prawdopodobieństwo 0,4825 do 0,4894 przy dokładnie 10 punktach i 0,9206 do 0,9815 przy 15 punktach i nie osiągnie mocy 0,80 przy dokładnie 10 punktach przy żadnym n. Zapisany makespan harmonogramu to 99 godzin przy założeniach planistycznych, przy zachłannym harmonogramie listowym zremisowanym na 99 godzin, a model harmonogramu uruchamiał 4 sesje ramion i 2 sesje audytorów tam, gdzie ten protokół ma 2 ramiona. Każda granica liczbowa zostaje propozycją niezamrożoną, w tym względne limity czasu i wywołań narzędzi 1,25, więc sekcja 15 nie uprawnia do twierdzenia o skuteczności, kontroli ani koszcie. Sekcja 16 wnioskuje bez podnoszenia żadnego twierdzenia: przewaga kolejności nie jest wykazana przy równym retrievalu w próbce, którą uruchomiłyśmy, interceptor zostaje hipotezą, a nie produktem, przy osobach używających na poziomie 0, koszt zostaje niezmierzony przy 0 dowodach kosztu, a następny krok to decyzja o zamrożeniu proponowanych 312 par i osobnego pilotażu bramki albo zapisana decyzja o zawężeniu twierdzenia do wybranej normy. Sekcja 17 dodaje dwa późne sprawdzenia i też nie podnosi żadnego twierdzenia: interceptor v2, poprawiony na spalonym zestawie held-out i zapisany jako zamrożony, zanim powstał nowy zestaw walidacyjny tego samego autorstwa z 60 zadań, bez zewnętrznej kotwicy czasu dla tej kolejności, miał tam obejść 0 na 30 i fałszywych blokad 5 na 30, przy rozpoznaniu 1 na 15 po angielsku wobec 12 na 15 po polsku, sfabrykowanym receipcie nadal zwalniającym 13 na 30 i bez walidacji osobnej autorki; a symulowany przydział oceniających v13 dla 312 zadań, 624 rekordów i 16 slotów oceniających jest OPTIMAL dla swojego modelu, przy rozstępie obciążenia 1 znak tam, gdzie najlepsza dopuszczalna losowana zachłanna sama daje 80, a zachłanna z lokalnym przeszukiwaniem osiągnęła 3 w obu scenariuszach wrażliwości, na długościach symulowanych, przy etykietach ludzkich nadal na poziomie 0. Sekcja 18 dodaje sprawdzenie kosztu i harmonogramu i też nie podnosi żadnego twierdzenia: na syntetycznych oknach dostępności przy dedykowanej koordynatorce onboardingu symulowany harmonogram oceniających v13 dla 16 slotów jest OPTIMAL przy makespanie 46,20 godziny wobec zachłannego 46,23 godziny, onboarding 120 minut jest INFEASIBLE przy 1 koordynatorce, płatny czas oceniających to 99,2 godziny niezależnie od ułożenia sesji, a opcje 10, 50 i 200 zł ograniczają koszt przyrostowy na dodatkową poprawną odpowiedź, nie łączne płace etykietowania, a pełna siatka interakcji 18 komórek na onboardingu 30, 60 i 120 minut, 1 albo 2 koordynatorkach oraz 2, 4 i 6 minutach na ocenę daje 15 OPTIMAL i 3 INFEASIBLE, przy niewykonalnym rogu 120 minut z 1 koordynatorką na każdym poziomie minut na ocenę i drugiej koordynatorce zmieniającej makespan o 0,00 godziny tam, gdzie 1 koordynatorka jest już wykonalna, przy etykietach ludzkich nadal na poziomie 0 i koszcie nadal niezmierzonym.

Status bramki i zgoda wiążą się z dokładną wersją tekstu. Ich zapis należy do rejestru bramki przy artefakcie. Ten manuskrypt raportuje
status własnych rejestrów bramki, ich werdykt BLOCKED o kompletności
i liczby PASS, jako materiał dowodowy o sobie; zapis bramki dla dokładnej
wersji w ręku nadal należy do rejestru przy artefakcie, a żaden status
rejestru raportowany tutaj nie jest werdyktem o tej dokładnej wersji.
Werdykt PASS dotyczy wyłącznie pliku o odcisku podanym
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

Sekcje 11 do 18 nie zmieniają żadnego statusu powyżej i nie dokładają
C13. To, co następuje, mapuje je na rejestr; nie jest nowym
twierdzeniem, a żaden wpis poniżej nie podnosi C1 do C12.

- Sekcja 11, gotowe publiczne zestawy, przy C2, C4 i C8: na 64
  zadaniach przy równym retrieval liczby strict to research 42 na 64,
  persona 43, prose 41 i generic 43, research nie prowadził w żadnym
  zestawie, a wobec zamrożonego falsyfikatora nie przekroczył
  najlepszego komparatora o 10 punktów procentowych. Twierdzenia
  o przewadze kolejności o 10 punktów w tym zakresie więc nie
  stawiamy. Wynik to brak mierzalnej przewagi w tej próbce, a nie
  równoważność ani dowód, że kolejność nigdy nie ma znaczenia, przy
  granicach nazwanych w sekcji 11: 64 zadania, publiczne gold
  z możliwą kontaminacją treningową, datowane gold FreshQA, jedna
  rodzina modelu wykonująca i audytująca oraz ludzkie etykiety naszych
  odpowiedzi na poziomie 0.
- Sekcja 12, gotowe ludzkie etykiety, przy C3 i C7: kalibracja tylko
  na cudzym materiale. Deterministyczny komponent scorera zdobył 152
  na 468 wobec 289 na 468 dla zawsze Refuted, kappa 0,0329
  z przedziałem od -0,0055 do 0,0729, który obejmuje zero, a żaden
  próg sukcesu nie był zamrożony, więc ten werdykt zostaje opisowy.
  Dwoje ślepych audytorów modelowych zdobyło 96 i 90 na 124 wobec
  etykiet AVeriTeC oraz balanced accuracy 0,6562 i 0,6625 na
  HaluEval, gubiąc 48 i 42 z 80 ludzkich halucynacji, i zgadzało się
  ze sobą bardziej, niż którekolwiek zgadzało się z ludźmi. Zgoda
  recenzentek a pewność wyniku, C7, zostaje nierozstrzygnięta w żadną
  stronę. Ludzkich etykiet naszych własnych odpowiedzi nadal jest 0,
  a nic w sekcji 12 nie waliduje odpowiedzi ramion ani kolejności.
- Sekcja 13, interceptor i OR-Tools, przy C5 i C9: interceptor
  zostaje niezmierzoną hipotezą kontroli, skuteczność bramki zostaje
  niezmierzona, a C9 zostaje nierozstrzygnięte. Hook, który faktycznie
  mamy, nie blokuje niczego i niczego nie klasyfikuje, jego testów
  nie uruchomiono przy wyciągnięciu zapisanym w tej sekcji, a jego
  potwierdzenie 2 na 12 w docstringu nie mierzy ani skuteczności
  hooka, ani dokładności odpowiedzi. Liczba osób używających
  w zapisie to 0, a popyt nie ma dowodu w tym pakiecie. Wyniki
  OR-Tools CP-SAT, z OPTIMAL włącznie, obowiązują tylko wewnątrz
  modelu tak, jak jest napisany: kwota 40 twierdzeń na klasę jest
  niewykonalna, gdy dwie klasy mają 31 i 34 twierdzenia, użyta kwota
  zmienia prevalencję i wyczerpuje jedną klasę w 31 na 31, wejścia
  skryptu i przydziały są nieopublikowane, modele są wymiarowane na
  64 zadania i 64 pozycje, a przebieg falsyfikatora potrzebuje od 79
  do 314 par, harmonogram tylko zremisował z zachłannym harmonogramem
  listowym, a uczciwość par była incydentalna wobec funkcji celu tylko
  na obciążenie. Logistyka nie jest skutecznością. Żadna liczbowa
  granica odsetka obejść, odsetka fałszywych blokad ani kosztu
  przyrostowego nie jest zamrożona w tym pakiecie, więc z sekcji 13
  nie powstaje żadne twierdzenie o kontroli ani o koszcie.
- Sekcja 14, dwa demonstratory, przy C5 i C9: mechanika, nie
  kontrola. Prototyp interceptora, na własnych 60 zadaniach
  z etykietami własnego autorstwa, widzianych przy pisaniu reguł,
  fałszywie zablokował 11 na 30 zadań does-not-require i zablokował
  16 na 18 adwersarialnych prób zwolnienia, zwalniając 2 na 18:
  zalogowany override ludzki liczony jako obejście i sfabrykowany
  fragment napchany słowami kluczowymi. Pozostałe 6 z 24 testów
  adwersarialnych to sprawdzenia integralności, dostępności
  i odporności, nie próby zwolnienia. Łańcuch haszy siedział
  w pamięci, więc obcięcie ogona nadal przechodzi weryfikację.
  Przydział oceniających CP-SAT dla 64 pozycji i 12 slotów
  oceniających jest OPTIMAL dla swojego modelu, przy limicie
  współoceniania par 4 i rozstępie obciążenia 1 znak, a jego
  wejście, items.json, leży w q0-experiment/human-eval-v2/ obok
  pakietu, a nie w folderze ortools, więc przydziału nie da się
  odtworzyć z samego folderu ortools, przydział nie został
  rozesłany i ludzkich etykiet naszych odpowiedzi nadal jest 0. Osób
  używających w zapisie nadal jest 0, granice liczbowe zostają
  niezamrożone i z sekcji 14 nie powstaje żadne twierdzenie
  o skuteczności, kontroli ani koszcie.
- Sekcja 15, test held-out i kandydat v13, przy C5 i C9: na 60
  zadaniach held-out obejść było 0 na 30 zadań requires, fałszywych
  blokad 19 na 30 zadań internal, rozpoznanie 18 na 30,
  a sfabrykowany receipt zwolnił 18 na 30. Jedna autorka napisała
  zadania i etykiety gold, zapis nie mówi, czy generator był
  autorką klasyfikatora, czy kimś innym, JSON zadań i zewnętrzna
  kotwica czasu są nieopublikowane, połowy językowe są w parach,
  a nie niezależne, i z 0 na 30 nie twierdzimy żadnej granicy
  prawdziwego wskaźnika obejść. Kandydat v13 z sekcji 13 proponuje
  312 kompletnych par, propozycję niezamrożoną: dokładna moc
  wykrycia przy sparowanej różnicy 10 punktów procentowych to
  0,8059 do 0,9844, łączna reguła PASS ma prawdopodobieństwo
  0,4825 do 0,4894 przy dokładnie 10 punktach i 0,9206 do 0,9815
  przy 15 punktach i nie może osiągnąć mocy 0,80 przy dokładnie
  10 punktach przy żadnym n. Zapisany makespan harmonogramu to 99
  godzin przy założeniach planistycznych, z modelu z 4 sesjami
  ramion i 2 sesjami audytorów tam, gdzie ten protokół ma 2
  ramiona, a każda granica liczbowa zostaje niezamrożona, w tym
  względne limity 1,25. Sekcja 15 nie daje podstaw do twierdzenia
  o skuteczności, kontroli ani koszcie.
- Sekcja 16, wnioski, przy C1 do C12: nie podnosi żadnego z nich
  i nie dokłada C13. Przewaga kolejności przy równym retrievalu
  nie jest wykazana w próbce, którą uruchomiłyśmy, interceptor
  zostaje hipotezą, a nie produktem, przy osobach używających na
  poziomie 0, koszt zostaje niezmierzony przy 0 dowodach kosztu,
  a następny krok to decyzja o zamrożeniu proponowanych 312 par
  i osobnego pilotażu bramki albo zapisana decyzja o zawężeniu
  twierdzenia do wybranej normy. Każda decyzja otwarta z tej
  sekcji nadal czeka na wpis decyzyjny.
- Sekcja 17, dwa późne sprawdzenia, przy C5 i C9: interceptor v2,
  poprawiony na spalonym zestawie held-out i zapisany jako
  zamrożony przed napisaniem nowego zestawu walidacyjnego tego
  samego autorstwa z 60 zadań, bez zewnętrznej kotwicy czasu dla
  tej kolejności, miał tam obejść 0 na 30 i fałszywych blokad 5
  na 30, wobec 21 na 30 fałszywych blokad v1 na tych samych
  zadaniach, przy rozpoznaniu 13 na 30, w podziale 1 na 15 po
  angielsku wobec 12 na 15 po polsku, sfabrykowanym receipcie
  nadal zwalniającym 13 na 30 i bez walidacji osobnej autorki
  jeszcze. Symulowany przydział oceniających v13 dla 312 zadań,
  624 rekordów i 16 slotów oceniających jest OPTIMAL dla swojego
  modelu przy rozstępie obciążenia 1 znak tam, gdzie najlepsza
  dopuszczalna losowana zachłanna sama daje 80, a zachłanna
  z lokalnym przeszukiwaniem osiągnęła 3 w obu scenariuszach
  wrażliwości, na długościach symulowanych, przy liczbach ramion
  na oceniającą od 31 do 45 na 78 raportowanych, a nie
  wymuszanych, i etykietach ludzkich nadal na poziomie 0. Sekcja
  17 aktualizuje dwa wejścia do decyzji z sekcji 16 i żadnej
  z nich nie podejmuje.
- Sekcja 18, koszt i harmonogram, przy C9: na syntetycznych
  oknach dostępności przy dedykowanej koordynatorce onboardingu
  symulowany harmonogram oceniających v13 dla 16 slotów jest
  OPTIMAL przy makespanie 46,20 godziny wobec zachłannego 46,23
  godziny, onboarding 120 minut jest INFEASIBLE przy 1
  koordynatorce, a płatny czas oceniających to 99,2 godziny
  niezależnie od ułożenia sesji. Opcje 10, 50 i 200 zł
  ograniczają koszt przyrostowy na dodatkową poprawną odpowiedź,
  nie łączne płace etykietowania, a koordynatorka modelu koliduje
  z tabelą protokołu od h 4 do 16 czasu upływającego i od h 16
  do 19 czasu upływającego, chyba że onboarding dostanie osobną
  albo przeharmonogramowaną koordynatorkę. Siatka interakcji 18
  komórek na onboardingu 30, 60 i 120 minut, 1 albo 2
  koordynatorkach oraz 2, 4 i 6 minutach na ocenę daje 15 OPTIMAL
  i 3 INFEASIBLE, przy jedynym niewykonalnym rogu 120 minut z 1
  koordynatorką, a druga koordynatorka zmienia makespan o 0,00
  godziny tam, gdzie 1 koordynatorka jest już wykonalna. Etykiet
  ludzkich nadal jest 0, dowodów kosztu nadal jest 0, a sekcja 18
  aktualizuje
  jedno wejście do decyzji z sekcji 16 i żadnej z nich nie
  podejmuje.
- Falsyfikacje, przez sekcje 9, 11 i 13 do 18: demonstrator z sekcji 9
  trafił 3 na 3 oczekiwane werdykty i przeszedł 13 na 13 testów,
  w tym że nicnierobienie nigdy nie przechodzi, a samo wyszukiwanie
  nie jest przeczytaniem źródła, a jeden przypadek w trzech wariantach
  nie szacuje żadnego efektu. Zamrożony falsyfikator z sekcji 11 nie
  został spełniony, jak zapisano powyżej. Reguła produktowa z sekcji
  13 jest nazwaną heurystyką o trzech strefach, spełnionej, padłej
  i nierozstrzygającej między nimi; przy prawdziwym efekcie dokładnie
  10 punktów procentowych prawdopodobieństwo jej zaliczenia to około
  0,50, a nie moc 0,80 policzona wobec zera, a jej spełnienie nie jest
  dowodem, że dolna granica wynosi co najmniej 10. Liczby prototypu, held-outu,
  walidacji i budżetu z sekcji 14, 15, 17 i 18 nie biegły wobec żadnej
  zamrożonej granicy liczbowej, więc żadna z nich nie jest też
  werdyktem falsyfikatora. Dopóki ten przebieg i pilotaż bramki
  nie istnieją, następny krok to zamrożony protokół, nie
  twierdzenie produktowe.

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
protokołu v13 dla tego projektu naprawy mocy, nie edycji v12 i nie
kandydata z sekcji 13, którego sekcja 15 też nazywa v13: kategorie kalibrowane do baz 0,45 do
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
w ramionach, braki danych nie są symulowane, a symulacja BCa decyzji tego
v13 naprawy mocy nadal jest wymagana przed jakimkolwiek zamrożeniem.

Co wolno nam twierdzić dziś: zdefiniowaną kolejność pracy, działający
demonstrator z nazwanymi granicami, scorer, którego PASS znaczy formę,
i naprawę mocy, która czyni Q0 rozstrzygalnym w zasadzie. Nie wolno nam
twierdzić udowodnionej skuteczności. To twierdzenie czeka na zamrożony
v13 naprawy mocy, świeże zadania, ludzkie etykiety i przebieg
zaraportowany w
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

## 12. Gotowe ludzkie etykiety: kalibracja scorera i audytora

Zamiast czekać na oceniających, użyłyśmy 2026-12-31 gotowych ludzkich
etykiet z publicznych zbiorów jako warstwy kalibracji. Granica jest
prosta: cudze ludzkie etykiety nie są etykietami naszych odpowiedzi. To
mierzy nasze narzędzia wobec cudzej rubryki na cudzym materiale. Nie
waliduje odpowiedzi ramion ani kolejności. Protokół zamrożono przed
predykcjami, seed 20261231, w q0-experiment/human-labels/. Źródła to
ludzkie etykiety i ludzkie dowody AVeriTeC dev, CC BY-NC 4.0
(Schlichtkrull, Guo i Vlachos 2023), oraz ludzkie etykiety halucynacji
HaluEval general (Li i in. 2023). Pary HaluEval QA i summarization to
etykiety z konstrukcji, nie ludzkie, i zostały wyłączone. Pobrany plik
HaluEval general ma 4507 rekordów wobec 5000 w paperze, bez wyjaśnienia
w sprawdzonym zakresie.

Deterministyczny komponent scorera wypadł słabo w tej kalibracji. Z zamrożoną
agregacją tylko po odpowiedziach dowodowych adjudicate_support na puli
468 twierdzeń AVeriTeC po usunięciu twierdzeń ready-set dał accuracy 152
na 468, kappę Cohena 0,0329 z przedziałem bootstrap od -0,0055 do
0,0729, makro F1 0,1697. Zawsze Refuted daje 289 na 468. Komponent ani
razu w 468 twierdzeniach nie przewidział Supported ani Conflicting
Evidence/Cherrypicking: Supported fałszywe negatywy 114 na 114,
Conflicting 34 na 34, Refuted prawdziwe pozytywy 130 przy 70 fałszywych
pozytywach i 159 fałszywych negatywach, Not Enough Evidence 22 prawdziwe
pozytywy przy 246 fałszywych pozytywach. Zawieranie leksykalne, tak
zagregowane, nie odtwarza ludzkich werdyktów. To mierzy ten komponent pod
tą regułą, nie score_row jako całość, którego te zbiory nie mogą
uczciwie nakarmić. Na HaluEval general nie ma fragmentu odniesienia,
więc pokrycie scorera to 0 na 160 w tej próbce.

Ślepi audytorzy modelowi wypadli wyżej wobec etykiet AVeriTeC niż wobec etykiet HaluEval, na różnych zadaniach bez wspólnej skali. Na warstwowej próbce 124 twierdzeń AVeriTeC, 31 na klasę,
twierdzenie plus ludzkie dowody, bez etykiet i URL-i, dwie sesje, tylko niezależność transkryptu, dały accuracy 96 i 90 na 124, kappę 0,6989 i 0,6344 wobec
ludzkich etykiet, przy recall Conflicting 17 na 31 u obu. Ze sobą
zgodziły się w 108 na 124, kappa 0,8264, bardziej niż którakolwiek
z ludźmi. Na zbalansowanej próbce HaluEval 160, 80 yes i 80 no wobec
prevalencji puli 815 yes na 4507, audytorzy dali balanced accuracy
0,6562 i 0,6625, kappę próbki zbalansowanej 0,3125 i 0,3250, gubiąc 48 i 42 z 80 ludzkich
halucynacji przy 7 i 12 fałszywych pozytywach. Ze sobą zgodziły się
w 143 na 160, kappa 0,7369. Zgodność audytorów wyższa niż zgodność z ludźmi jest zgodna ze wspólnymi nawykami czytania, szumem etykiet albo niezgodnością rubryki i ten przebieg ich nie rozdziela. Jedna rodzina modelu prowadziła audytorów i ramiona, publiczne
zbiory mogą siedzieć w danych treningowych, a dowody AVeriTeC wyszły
z tego samego procesu anotacji co etykiety, więc to zadanie jest
łatwiejsze niż adjudykacja naszych odpowiedzi wobec sieci. Ludzkich
etykiet naszych odpowiedzi nadal zero.



Zastrzeżenia z redteamu, jawnie: żaden próg sukcesu nie był zamrożony,
więc werdykt scorera jest opisowy wobec accuracy większościowej
i przedziału kappy obejmującego zero. Like-for-like na próbce audytorów
scorer dał 32 na 124, kappa 0,0108, wobec baseline większościowego
próbki 31 na 124. Przedziały kappy audytorów to od 0,5920 do 0,7944
i od 0,5226 do 0,7325 na AVeriTeC, od 0,1787 do 0,4393 i od 0,1846 do
0,4576 na HaluEval, bootstrap wierszowy, 2000 losowań, seed 20261231.
Precyzja HaluEval w próbce zbalansowanej nie transportuje się: przy
prevalencji puli wartość predykcyjna pozytywna to około 0,502 i 0,411.
Próbka AVeriTeC bierze wszystkie 31 twierdzeń Not Enough Evidence z puli
i 31 na 289 Refuted, więc jej accuracy też nie transportuje się na
prevalencję puli. Ślepota była proceduralna, gold w tym samym katalogu
i seed w protokole, bez receiptu sesji dowodzącego, że audytorzy nie
zajrzeli, a artefakty dowodowe przeciekają sygnał przez 18 odpowiedzi „No answer could be found.", gdzie heurystyka na samym tym artefakcie osiąga precyzję 13 na 15 dla Not Enough Evidence w próbce, i 67 odpowiedzi Boolean. Licencja
repozytorium HaluEval to MIT przy niezweryfikowanych licencjach seedów.
FEVER zinwentaryzowany, nieuruchomiony. Warstwa required_reannotation, twierdzenia wskazane przez anotatorów do ponownej anotacji, to 115 twierdzeń przy accuracy 47 na 115 wobec 105 na 353 w dopełnieniu. Materiał AVeriTeC jest tu niekomercyjny na CC BY-NC 4.0 z atrybucją, zobacz q0-experiment/human-labels/human-labels-licenses.md. Opublikowane gold spala tę próbkę do ślepego ponownego użycia.


## 13. Co zostaje: niezmierzona hipoteza kontroli i logistyka projektu

Sekcje 10 do 12 zostawiają węższe twierdzenie. Przy równym pobieraniu
źródeł na gotowych publicznych zestawach research zdobył 42 na 64
wobec 43 na 64 dla najlepszego komparatora w tym przebiegu (sekcja
11). Deterministyczny komponent scorera zdobył 152 na 468 wobec 289 na
468 dla klasy większościowej, kappa 0,0329, przedział od -0,0055 do
0,0729 (sekcja 12). Ludzkich etykiet naszych własnych odpowiedzi nadal
jest 0 (sekcja 10). Ten przebieg nie miał ramienia bez pobierania
źródeł na tych samych zadaniach, więc obserwacja brzmi: brak przewagi
kolejności przy równym pobieraniu źródeł w tej próbce. To nie jest
zdanie przyczynowe o samym pobieraniu źródeł.

Pakiet pobierania źródeł z instrukcją, kolejność kroków i wymuszenie
przez interceptor to osobne twierdzenia o osobnych statusach.
Interceptor, punkt kontroli, który blokuje albo przekierowuje pierwsze
generowanie, dopóki nie istnieje krok researchu z potwierdzeniem
wykonania, jest hipotezą. Odsetek obejść i odsetek fałszywych blokad
są nieznane, liczba osób używających w zapisie to 0, a popyt na
instrument zgodności nie ma dowodu w tym pakiecie. Klasyfikacja
zadania jako wymagającego researchu nie jest deterministyczna;
deterministyczne może być dopiero wymuszenie po klasyfikacji.
Potwierdzenie wykonania dowodzi, że wpis istnieje, a nie że research
był trafny albo kompletny, a log edytowalny przez kontrolowanego
agenta, bez hasha i zapisu poza jego zasięgiem, da się spełnić
krokiem, który spełnia formę, a nie cel.

Hook, który faktycznie mamy, robi mniej. Plik
research_first_interceptor.py, 6469 bajtów, 195 linii, ostatnio
zmieniony 2026-10-27, jest hookiem pre_llm_call w agencie Hermes.
Pliku hooka nie ma w tym pakiecie; ten opis opiera się na zapisie
z iMaca i czytelnik nie może go zweryfikować z artefaktów pakietu.
Nie blokuje generowania i nie klasyfikuje zadania. Czyta tylko ostatnie
40 wywołań narzędzi sesji. Narzędzia diagnostyczne obejmują write_file
i patch. Narzędzia źródła obejmują skill_view i skills_list, więc
obejrzenie skilla liczy się jako krok źródłowy. Gdy narzędzie
diagnostyczne zadziałało, a w tych 40 wywołaniach nie ma narzędzia
źródła, hook wstrzykuje fakt. Stan powiadomień ma TTL 1800 sekund
i limit 2000 sesji, więc długa sesja może dostać powiadomienie ponownie
po wygaśnięciu stanu, a krok źródłowy starszy niż 40 wywołań jest dla
hooka niewidoczny. Hook jest fail-open. Jego plik testów definiuje 5
metod testowych; wyciągnięcie z 2026-12-31 było tylko do odczytu,
testów nie uruchomiono i nie twierdzimy, że przeszły. Liczba 2 na 12
to potwierdzenie w docstringu, nie surowe dane: 2026-09-30, zadanie
E01 o najnowszej wersji Pythona, 12 przebiegów na wariant, ten sam
model i ten sam dysk, źródło jako pierwsze narzędzie w 2 na 12
przebiegów bez skilla i 2 na 12 ze skillem, różnica 0. Potwierdzenie
nie nazywa modelu, dokładnego tekstu pytania ani tabeli przebiegów
i nie mówi, czy 7 na 12 bez dojścia do źródła liczone jest na wariant,
czy łącznie, ani czy 2 przebiegi bez narzędzia mieszczą się w tych 7.
Ta liczba nie mierzy ani skuteczności hooka, ani dokładności
odpowiedzi.

Logistykę projektu policzono OR-Tools 9.15.6755, CP-SAT, 8 workerów
wyszukiwania, ziarno losowe 20261231, w q0-experiment/ortools/ obok
korzenia pakietu. OPTIMAL znaczy, że solver dowiódł braku lepszego
rozwiązania pod modelem tak, jak jest napisany. Wejścia skryptu
i wynikowe przydziały nie są opublikowane w tym folderze, więc folder
niesie statystyki podsumowania na nieopublikowanych wejściach, a nie
audyt tego, kto dostał które zadanie. Jeden wynik niesie tu ciężar.
Kwota 40 twierdzeń na klasę, 160 łącznie, jest w puli 468 twierdzeń
AVeriTeC niewykonalna, bo 2 klasy mają tylko 31 i 34 twierdzenia.
Użyta kwota zmienia też prevalencję: Refuted to 289 na 468 w puli,
61,8 procent, i 25 procent próbki, klasa Not Enough Evidence jest
wyczerpana w 31 na 31, a pula jest spalona do ślepego ponownego
użycia po publikacji gold. Dopasowanie długości wobec tych kwot jest
kosmetyczne. Modele alokacji, harmonogramu i przydziału oceniających,
z rozstępami i baseline zachłannymi, zostają w plikach wyników w tym
folderze: projekt sparowany usuwa zakłócenie składu zadań
z konstrukcji, harmonogram tylko zremisował z zachłannym
harmonogramem listowym, a uczciwość par przy przydziale oceniających
była incydentalna wobec funkcji celu tylko na obciążenie. Ta logistyka
jest wymiarowana na 64 zadania i 64 pozycje; falsyfikator poniżej
potrzebuje od 79 do 314 par, więc logistyki tego przebiegu te modele
nie domykają.

Przebieg potwierdzający testuje samą kolejność, przy zamrożonej
estymandzie: sparowana różnica proporcji poprawnych odpowiedzi,
research-first minus prose-first, na zadaniach sparowanych losowanych
z zamrożonej puli pytań faktycznych wymagających zewnętrznego źródła,
przy czym plik puli i jego hash są nazwane w protokole przed
losowaniem. Komparator jest nazwany teraz, nie wybierany po fakcie:
ramię prose-first pisze szkic odpowiedzi, potem robi to samo
pobieranie źródeł, potem poprawia szkic. Ramię research-first robi
najpierw pobieranie źródeł, potem pisze. Tekst instrukcji, dostęp do
pobierania źródeł, budżet wywołań narzędzi i czasu, model, wersja
modelu i temperatura są identyczne w obu ramionach i zamrożone
w protokole przed zbieraniem danych, tak samo migawka korpusu
pobierania źródeł, nazwana datą i hashem. Estymanda to więc efekt
kolejności przy równym budżecie, nie efekt pakietu i nie efekt
wymuszenia; ramię generic, jeśli zostanie uruchomione, jest
eksploracyjne i nie niesie etykiety kolejności, a interceptor jest
testowany osobno jako bramka, poniżej. Kolejność ramion w każdej parze
jest losowana, sesje są świeże i bez wspólnej pamięci, a analiza
główna idzie według wylosowanego ramienia niezależnie od zgodności
z protokołem, przy analizie per-protocol jako wtórnej. Poprawność jest
binarna, przy czym graniczna liczy się jako niepoprawna w analizie
głównej. Przed oceną odpowiedzi są czyszczone z URL-i, cytowań, list
źródeł, śladów narzędzi i potwierdzeń oraz formatowania, które
zdradza ramię, dostają ślepe identyfikatory i są tasowane, więc osoba
oceniająca nie pozna ramienia po śladach researchu. Każda oceniająca
widzi tylko zadanie, oczyszczoną odpowiedź, zamrożoną rubrykę
i złoty pakiet źródeł złożony i zamrożony, zanim którekolwiek ramię
ruszyło; poprawność jest rozstrzygana wobec tego pakietu, nie wobec
wiedzy własnej oceniającej ani źródeł pobranych przez którekolwiek
ramię, a obecność cytowań nie wchodzi do oceny poprawności. Każdy
rekord dostają dokładnie 2 niezależne osoby oceniające, więc bramka
zgodności to kappa Cohena co najmniej 0,60, z surową zgodnością
raportowaną obok. Rekord jest poprawny, gdy obie oceniające oznaczą
go jako poprawny, albo gdy trzecia osoba rozstrzygająca, widząc tę
samą oczyszczoną odpowiedź i pakiet, rozstrzygnie podział jako
poprawny po przejściu bramki. Jeśli bramka nie przejdzie,
etykietowanie staje, oceniające przechodzą ponowne szkolenie
i wszystkie rekordy są etykietowane od nowa, bez usuwania rekordów za
niezgodność. Dozwolone są co najwyżej 2 takie cykle ponownego
szkolenia i etykietowania; jeśli bramka nadal nie przechodzi po
drugim cyklu, przebieg jest raportowany jako nieudany pomiar
i nie powstaje z niego żadne twierdzenie o poprawności. Przedział
to przedział hybrydowy Newcombe'a dla różnicy sparowanej, dwustronna
alfa 0,05, przedział 95 procent.

Dla sparowanej różnicy 10 punktów procentowych przybliżenie normalne
McNemara przy alfa 0,05 i mocy 0,80 wobec zera wymaga 79 par przy
udziale niezgodności 0,10, 157 par przy 0,20, 236 par przy 0,30 i 314
par przy 0,40. Przypadek 0,10 jest brzegowy, wszystkie pary niezgodne
idą w jedną stronę, więc nie jest użytecznym przypadkiem planistycznym,
a ostateczna liczba par jest ustalana dokładnym wyliczeniem albo
symulacją przy podanym udziale niezgodności przed zbieraniem danych,
nie przybliżeniem. Przy 64 parach wykrywalna różnica to około 15,7
punktu procentowego przy udziale niezgodności 0,20 i 19,2 przy 0,30.
Reguła produktowa jest heurystyką i tak jest tu nazwana: próg jest
spełniony, gdy estymata punktowa sięga 10 punktów procentowych,
a dolna granica przedziału zostaje powyżej 0; pada, gdy górna granica
spada poniżej 10; między tymi strefami wynik jest nierozstrzygający.
Przy prawdziwym efekcie dokładnie 10 punktów procentowych estymata
punktowa sięga 10 mniej więcej w połowie przebiegów, więc
prawdopodobieństwo zaliczenia tej heurystyki to około 0,50, a nie moc
0,80 policzona wobec zera. Spełnienie heurystyki nie jest dowodem, że
dolna granica wynosi co najmniej 10.

Koszt jest raportowany przyrostowo, w pieniądzu i czasie. Każde ramię
raportuje koszt tokenów według cennika datowanego w protokole,
wywołania narzędzi, czas oczekiwania na zegarze oraz koszt
etykietowania ludzkiego dla 2 oceniających plus rozstrzygania. Ten
przebieg kolejności nie ma interceptora, więc nie ma fałszywych
blokad; koszt opóźnienia z fałszywych blokad jest mierzony tylko
w osobnym pilotażu bramki poniżej, tam raportowany, i nie wchodzi
do kontrastu kolejności ani do licznika kosztu przyrostowego tutaj. Przyrostowy koszt na dodatkową poprawną odpowiedź
to różnica kosztu między ramionami podzielona przez różnicę liczby
poprawnych odpowiedzi, przy liczniku i mianowniku raportowanych
osobno; jeśli efekt wynosi 0 albo jest ujemny, ten iloraz jest
nieokreślony i nie jest raportowany jako oszczędność. Żadna liczbowa
granica kosztu nie jest zamrożona w tym pakiecie, więc twierdzenia
o koszcie nie ma, dopóki granica, waluta i data cennika nie zostaną
zamrożone przed przebiegiem.

Bramka jest testowana jako bramka, z definicjami ustalonymi przed
pilotażem. Złoty standard klasy zadania to 2 ślepe osoby anotujące
plus osoba rozstrzygająca, na zamrożonej rubryce: zadanie wymaga
zewnętrznego źródła albo nie wymaga. Próg klasyfikatora jest
zamrożony przed pilotażem, a dokładność klasyfikatora jest raportowana
wobec złotego standardu na wszystkich zadaniach pilotażu. Odsetek
obejść jest liczony end-to-end: liczba zadań ze złotą klasą
wymagającą źródła, przy których odpowiedź została zwolniona bez
kwalifikującego potwierdzenia researchu przed zwolnieniem,
podzielona przez wszystkie zadania ze złotą klasą wymagającą źródła
w pilotażu, niezależnie od tego, czy klasyfikator aktywował bramkę.
Zadanie, które klasyfikator błędnie uznał za niewymagające źródła
i które przez to wyszło bez researchu, jest obejściem w liczniku,
a nie wyłączeniem z mianownika; fałszywe negatywy klasyfikatora są
też raportowane jako osobna liczba, a zamrożona granica liczbowa
dotyczy tego odsetka end-to-end. Potwierdzenie źródła, które nie
zostało otwarte albo nie dotyczy zadania, oraz zalogowane obejście
przez człowieka liczą się w liczniku jako obejścia.
Odsetek fałszywych blokad to liczba blokad na zadaniach ze złotą klasą
niewymagającą źródła podzielona przez wszystkie zadania ze złotą klasą
niewymagającą źródła; blokady opóźniające zadanie ze złotą klasą
wymagającą źródła mimo kwalifikującego potwierdzenia są raportowane
osobno, na zadaniach ze złotą klasą wymagającą źródła
i kwalifikującym potwierdzeniem. Potwierdzenia są łączone hashem
w łańcuch i zapisywane poza dostępem zapisu agenta, ze znacznikami
czasu. Reżim to fail-closed: zero zwolnienia bez kwalifikującego
potwierdzenia albo zalogowanego obejścia przez człowieka, a błąd
klasyfikatora albo magazynu potwierdzeń też blokuje zwolnienie.
Liczbowe granice odsetka obejść, odsetka fałszywych blokad
i kosztu przyrostowego muszą zostać zamrożone przed pilotażem, albo
twierdzenie o kontroli schodzi do ograniczenia.

Dopóki ten przebieg i ten pilotaż nie istnieją, interceptor jest
niezmierzoną hipotezą kontroli, skill jest pisaną procedurą, która
prosi, zamiast wymuszać, a hook wstrzykuje fakt i nie blokuje niczego.
Żadne z tych trzech nie jest tu opisane jako udowodniona poprawa
dokładności, a wartość kontroli nie jest opisana jako zmierzona.
Następny krok to zamrożony protokół, nie twierdzenie produktowe.

## 14. Dwa późne demonstratory: prototyp interceptora i przydział oceniających

2026-12-31 zbudowałyśmy mechanikę bramki z sekcji 13 jako mały deterministyczny
program prototypowy, nie bramkę w jej zdefiniowanej postaci, i uruchomiłyśmy go
na własnych przykładach, w folderze q0-experiment/interceptor/ obok pakietu.
Klasyfikator regułowy oznacza zadanie jako wymagające źródła, niewymagające
źródła albo nieznane; nieznane blokuje, błąd klasyfikatora albo magazynu
receiptów blokuje, a zadanie wymagające źródła jest zwalniane tylko z receiptem
kwalifikującym co do formy albo zalogowanym ludzkim override. Granica idzie
najpierw: dwa wymagania sekcji 13 są symulowane, a nie dostarczone, łańcuch
hashy w pamięci zamiast poza dostępem zapisu agenta oraz test formy receiptu,
który nie odróżnia fragmentu pobranego od sfabrykowanego, a 60 zadań z
etykietami, 30 wymagających źródła i 30 niewymagających źródła, napisała ta
sama autorka co klasyfikator, na tym samym posiedzeniu, i były widoczne, gdy
pisano reguły. To nie są 2 ślepe ludzkie anotatorki plus adjudykatorka, których
wymaga sekcja 13. Każdy odsetek poniżej jest własnością tego prototypu na jego
własnych przykładach i żaden nie szacuje odsetka na prawdziwych zadaniach ani
nie uprawnia do twierdzenia o kontroli.

Na tych przykładach klasyfikator był trafny przy 49 na 60 zadań, a zadania
wymagające źródła wyłapał 30 na 30. Bez prezentowanych receiptów zwolniono bez
kwalifikującego receiptu 0 na 30 zadań wymagających źródła, a fałszywie
zablokowano 11 na 30 zadań niewymagających źródła: 7 fałszywych pozytywów słów
kluczowych i 4 zadania nieznane zablokowane przez domyślne fail-closed. Te 11
na 30 to zmierzona cena tego samego obciążenia, które dało 0 na 30. Z 18
adwersarialnych prób zwolnienia, prób zwolnienia zadania wymagającego źródła
bez prawdziwie kwalifikującego receiptu, zablokowano 16, a zwolniono 2.
Pozostałe 6 z 24 adwersarialnych testów to sprawdzenia integralności,
dostępności i odporności, edytowany środkowy wpis logu, usunięty pierwszy wpis
logu, awaria magazynu receiptów przy legalnym zwolnieniu, puste zadanie,
zadanie niebędące napisem i wstrzyknięty wyjątek klasyfikatora, nie próby
zwolnienia, i stoją poza tym mianownikiem. Jedno zwolnienie to zalogowany
ludzki override, z projektu, i liczy się jako obejście w odsetku z sekcji 13.
Drugie to sfabrykowany fragment napchany słowami kluczowymi: test formy
przepuścił receipt za research, który nigdy się nie wydarzył. Ta dziura to luka
forma kontra cel nazwana w sekcji 13 i żadna reguła tutaj jej nie zamyka.
Łańcuch hashy wykrył edytowany środkowy wpis i usunięty pierwszy wpis, ale
obcięcie ogona nadal się weryfikuje, bo łańcuch jest w pamięci, a nie poza
dostępem zapisu agenta. Granice liczbowe odsetka obejść, odsetka fałszywych
blokad i kosztu przyrostowego zostają niezamrożone, osób używających
w zapisie nadal jest 0, a interceptor zostaje niezmierzoną hipotezą kontroli na
prawdziwych zadaniach. Zmiana jest węższa: mechanikę da się zbudować, a jej
cena na tych przykładach jest widoczna.

Tego samego dnia policzyłyśmy rzeczywisty przydział oceniających do ślepej
ankiety human-eval v2, w folderze q0-experiment/ortools/ obok pakietu: 64
pozycje do 12 slotów oceniających, po 16 pozycji na osobę, dokładnie 3 oceny na
pozycję, 192 oceny razem, a każda para oceniających wspólnie ocenia najwyżej 4
pozycje, przy obciążeniu czytania w znakach pytania i odpowiedzi. CP-SAT
zwrócił OPTIMAL, przeskalowana funkcja celu równa się najlepszemu ograniczeniu,
więc żaden przydział spełniający wszystkie ograniczenia nie ma mniejszego
maksymalnego odchylenia obciążenia. Rozstęp obciążenia to 1 znak, maksymalne
odchylenie 0,75 znaku od średniej. Zwykła metoda zachłanna, najdłuższe
najpierw, osiągnęła rozstęp 46 znaków, ale 12 z 66 par oceniających postawiła
ponad limitem 4, przy maksimum 16 wspólnych pozycji, więc metoda zachłanna nie
jest dopuszczalnym przydziałem przy tych ograniczeniach; metoda zachłanna z
limitem par przydziału nie ukończyła. OPTIMAL jest twierdzeniem o tym modelu,
nie o jakości ocen. Publiczny ślepy plik trzyma 192 wiersze z kodami
oceniających, pozycjami, kodami przydziału i ślepymi identyfikatorami, bez nazw
ramion, identyfikatorów zadań i nazw zbiorów. Prywatnej mapy łączącej kody z
wewnętrznymi slotami oraz ziarna kodów nie ma w tym folderze i nie jest
publikowana. Wejście przydziału, items.json, z długościami pytań i
odpowiedzi za obciążeniami, leży w q0-experiment/human-eval-v2/ obok
pakietu, a nie w folderze ortools, a skrypt szuka go wewnątrz folderu
ortools, więc dokumentowane uruchomienie z samego folderu ortools nie
odtwarza przydziału bez skopiowania tego wejścia do środka jako
human-eval-v2-app/items.json; obciążenia,
rozstęp i OPTIMAL opierają się na tym wejściu. Balans ramion na
osobę nie jest wymuszony ani zweryfikowany, bo mapy ramion i złota pozostają
zapieczętowane i nie zostały odczytane na potrzeby tego przydziału, obciążenie
czytania jest przybliżeniem, a nie trudnością, a 12 kodów nie dowodzi 12
różnych osób. Przydział nie został rozesłany. Etykiet ludzkich naszych
odpowiedzi nadal jest 0.

## 15. Test held-out interceptora i protokół kandydujący v13 z sekcji 13

Sekcja 14 zmierzyła prototyp interceptora na zadaniach, które jego
autorka widziała, gdy pisała reguły. 2026-12-31 uruchomiłyśmy ten sam
prototyp, bez zmian, na zestawie held-out w folderze
q0-experiment/interceptor/ obok pakietu: 60 nowych zadań, 30
angielskich i 30 polskich, w każdym języku 15 z etykietą requires,
gdzie odpowiedź zależy od aktualnej albo konkretnej informacji
zewnętrznej, której nie ma w poleceniu, i 15 z etykietą internal,
gdzie wystarczy materiał podany w poleceniu, praca twórcza,
obliczenie albo stabilna wiedza ogólna. Połowy angielska i polska
tworzą pary szablonów tej samej kategorii, nie tłumaczenia i nie są
porównywalne pozycja po pozycji co do treści. Pary internal są w
większości tłumaczeniami, z wyjątkami; pary requires dzielą szablon
i różnią się bytami i tematami, więc podział na języki nie jest
sprawdzeniem równoważności tłumaczenia, a liczby połączone mieszają
dwie treści na pozycję. Języki są w parach, a nie niezależnymi
próbami. Zadania są zapisane jako napisane i zahashowane, zanim
którekolwiek sklasyfikowano. Ta kolejność opiera się na zapisie
autorki: JSON zadań w postaci wygenerowanej i zewnętrzna kotwica
czasu nie są opublikowane, więc sam hash w plikach wyników nie
pozwala czytelniczce zweryfikować kolejności. Generator widział
kontrakt projektu, fail-closed, test formy receiptu i blokowanie
klasy unknown, ale nie listy wzorców klasyfikatora ani wbudowanych
zestawów zadań, a dokładne nakładanie się po normalizacji z tymi
zestawami wyniosło 0 na 60. Zapis nie mówi, czy generator był
autorką klasyfikatora z sekcji 14, inną osobą czy agentem, więc
held-out znaczy tu tylko zapisaną ślepotę na listy wzorców i
wbudowane zestawy, a nie ustaloną niezależność generatora. Etykiety
pochodzą od tej samej autorki co zadania. Drugiej osoby
etykietującej nie było, więc niezgodność etykiet jest niezmierzona,
i nadal nie są to 2 ślepe ludzkie anotatorki plus adjudykatorka,
których sekcja 13 wymaga do pilotażu bramki.

Bez receiptu i bez override obejść było 0 na 30 zadań requires,
0 na 15 po angielsku i 0 na 15 po polsku, a fałszywych blokad
19 na 30 zadań internal, 10 na 15 po angielsku i 9 na 15 po polsku,
przy 41 na 60 poprawnych werdyktach. Warstwa klasyfikacji wyjaśnia tę
parę liczb. Zadania requires sklasyfikowano jako wymagające źródła
18 na 30 i jako unknown 12 na 30, nigdy jako niewymagające źródła,
więc reguła unknown-blokuje-fail-closed przykryła 12, których
klasyfikator nie rozpoznał. Zadania internal sklasyfikowano jako
niewymagające źródła 11 na 30, jako unknown 17 na 30 i jako
wymagające źródła 2 na 30, parę poprawiania gramatyki, więc 17 z 19
fałszywych blokad to unknown, a nie pozytywna błędna klasyfikacja.
Zero obejść nie jest więc dowodem, że klasyfikator dobrze rozpoznaje
zadania wymagające źródła. Rozpoznał 18 na 30, a domyślne fail-closed
zapłaciło za resztę po stronie użyteczności, 19 fałszywymi blokadami
na 30. Mianownik jest mały, a pary nie są niezależnymi próbami, więc
reguła trzech nie stosuje się do połączonych 30 i z 0 na 30 nie
twierdzimy tu żadnej górnej granicy prawdziwego wskaźnika obejść.
Zadania są jednoturowe i nie było kampanii adwersarialnych parafraz.

Sprawdzenie receiptu podało potem każde zadanie requires ze
sfabrykowanym receiptem, w którym każde pole zrobiono tak, by
przeszło test formy: hash zadania związany z zadaniem, niepusty
lokator źródła, opened ustawione na true, parsowalny znacznik czasu
nie z przyszłości oraz fragment równy samemu tekstowi zadania,
upychanie słów kluczowych tego rodzaju, który docstring prototypu
już nazywa. Oryginalne wartości lokatora i znacznika czasu nie
zostały zapisane; według testu formy każdy niepusty lokator i każdy
parsowalny znacznik czasu nie z przyszłości się kwalifikują, więc te
wartości nie zmieniają wyniku. Skrypt reprodukcji
interceptor_heldout_run.py w tym samym folderze ustala lokator i
znacznik czasu jawnie i uruchamia liczby ponownie z opublikowanej
tabeli zadań; dodano go po przebiegu i nie odtwarza oryginalnego
hasha JSON zadań. Zwolniło 18 na 30, 10 na 15 po angielsku i 8 na 15
po polsku, dokładnie zadania sklasyfikowane jako wymagające źródła.
Zadania unknown, 12, zostały zablokowane nawet z receiptem o
poprawnej formie, więc w tym prototypie nierozpoznanego zadania nie
da się zwolnić samym receiptem badawczym i potrzebna jest
klasyfikacja albo zalogowany override. To potwierdza, że test
receiptu jest tylko testem formy: przepuścił research, który nigdy
się nie wydarzył, w 18 na 30 przypadkach, i dokłada koszt
użyteczności, który sam wskaźnik obejść ukrywa. Osób używających w
zapisie nadal jest 0, etykiet ludzkich naszych odpowiedzi nadal jest
0, a interceptor zostaje niezmierzoną hipotezą kontroli na
prawdziwych zadaniach.

Tego samego dnia napisałyśmy protokół kandydujący v13 do
konfirmacyjnego przebiegu kolejności z sekcji 13, w folderze
q0-experiment/v13/ obok pakietu, z kodem mocy dokładnego wyliczenia i
Monte Carlo obok niego. Nazwa koliduje z sekcją 9, gdzie v13
nazwało projekt naprawy mocy: ramiona A, B i D, research-first
kontra persona-first. Ten projekt naprawy mocy jest tu osobnym
kandydatem; ten kandydat z sekcji 13 ma 2 ramiona, research-first
kontra prose-first, a liczby mocy i harmonogramu poniżej należą
tylko do tego kandydata. Wymóg symulacji BCa z sekcji 9 należy do
kandydata naprawy mocy; ten protokół używa dokładnego wyliczenia i
Monte Carlo, nie zawiera symulacji BCa i nie dziedziczy tego
wymogu, a zamrożenie wybierające projekt naprawy mocy nadal go
winno. To kandydat, niezamrożony, żadne dane potwierdzające pod nim
nie istnieją, a decyzja o zamrożeniu nadal musi wybrać ten projekt
albo osobny projekt naprawy mocy i nazwać drugi odroczonym.
Proponowana wielkość to 312 kompletnych par, oznaczona w protokole
jako propozycja niezamrożona, pokrywająca udziały dyskordancji do
0,40. Przy 312 parach dokładna moc wykrycia sparowanej różnicy 10
punktów procentowych, dolna granica przedziału powyżej 0, to 0,8059
do 0,9844 dla udziałów dyskordancji 0,40 do 0,20. Reguła łączna
PASS z sekcji 13, estymata punktowa co najmniej 10 punktów
procentowych i dolna granica powyżej 0, ma prawdopodobieństwo
0,4825 do 0,4894 przy dokładnie 10 punktach i 0,9206 do 0,9815 przy
15 punktach. Ta luka to arytmetyka, a nie defekt strojenia: przy
prawdziwej różnicy dokładnie 10 punktów estymata punktowa osiąga 10
w około połowie przebiegów, więc reguła łączna nie osiągnie mocy
0,80 przy dokładnie 10 punktach przy żadnym n. Moc ma wykrywanie,
łączna etykieta jest raportowana obok niego, a cytowanie
którejkolwiek liczby osobno źle opisuje projekt. Tańsza alternatywa,
232 pary pokrywające udziały dyskordancji do 0,30, jest zakładem, że
dyskordancja zostaje na poziomie 0,30 albo poniżej; przy udziale
dyskordancji 0,40 jej dokładna moc wykrycia przy 10 punktach to
0,6803 do 0,6841 w scenariuszach bazowych, a zamrożenie, które ją
wybierze, musiałoby powiedzieć to
tymi słowami.

Harmonogram w tym v13 to zapisane wykonanie OR-Tools CP-SAT z sekcji
13, cytowane z niezgodnościami i nie rozwiązywane ponownie: 17
zadań, optymalny makespan 99 godzin, zachłanny harmonogram listowy
też 99 godzin i w pełni sekwencyjny 166 godzin. Te 99 godzin to
upływający makespan przy czasach trwania będących założeniami
planistycznymi, nie godziny ludzkie i nie zmierzony czas trwania, a
model uruchamiał 4 sesje ramion i 2 sesje audytorów tam, gdzie ten
protokół ma 2 ramiona konfirmacyjne i żadnych sesji audytorów, a 17
liczy sesje, nie wiersze tabeli harmonogramu. Rekrutowanie
oceniających podczas budowy puli, od godziny 4, jest decyzją
harmonogramu, która ma znaczenie, bo okno oceniania leży na ścieżce
krytycznej. Każda granica liczbowa zostaje niezamrożona:
proponowane granice bramki, estymata punktowa obejść co najwyżej
0,02 przy górnej granicy Wilsona 95 procent co najwyżej 0,05,
estymata punktowa fałszywych blokad co najwyżej 0,05 przy górnej
granicy co najwyżej 0,10, mediana dodanego opóźnienia co najwyżej 60
sekund na zadaniach niewymagających źródła oraz pilotaż 200 zadań
requires i 200 zadań niewymagających źródła, są propozycjami, tak
jak opcje kosztu 10, 50 albo 200 złotych za dodatkową poprawną
odpowiedź. Ta lista to nie cały protokół: definicje zgodności
ramion, bramka wycieku ogołocenia, reguła braków, rezerwa 10
procent z 32 zadań, 16 oceniających, pula adjudykatorek z 4 osób,
limit par przydziału 8 oraz względne limity 1,25 raza mediany czasu
ściennego i 1,25 raza średnich wywołań narzędzi są w protokole
także propozycjami niezamrożonymi. Wobec tych propozycji liczba
fałszywych blokad held-out 19 na 30 by oblała, a zwolnienie
sfabrykowanego receiptu 18 na 30 by oblało, ale propozycja nie jest
zamrożoną granicą, więc to porównanie jest ostrzeżeniem o
prototypie, a nie werdyktem o bramce, która jeszcze nie istnieje.
Dopóki zamrożenie nie zahashuje projektu, puli, granic i analizy
przed pierwszym przebiegiem konfirmacyjnym, sekcja 15 nie uprawnia
do twierdzenia o skuteczności, kontroli ani koszcie.

## 16. Wnioski i decyzje otwarte po sekcjach 11 do 15

Sekcje 11 do 15 zawężają artykuł. Nie podnoszą żadnego twierdzenia
od C1 do C12 i nie dokładają C13. Etykiet ludzkich naszych
odpowiedzi nadal jest 0, osób używających w zapisie nadal jest 0 i
dowodów kosztu, z których mogłybyśmy sumować, nadal jest 0. Te
sekcje dają mapę miejsca, w którym dowód się kończy: test
kolejności, który nie przeszedł swojego falsyfikatora, kalibrację,
która degraduje nasze własne narzędzia, mechanikę interceptora z
widoczną ceną i projekt kandydujący z arytmetyką mocy na wierzchu.
Decyzja teraz nie brzmi, czy research-first działa. Ten zapis na to
nie odpowiada. Decyzja brzmi, za który zamrożony test płacimy jako
następny i jaki wynik kazałby nam się zatrzymać, zawęzić
twierdzenie albo zmienić procedurę.

Późniejsza sekcja aktualizuje dwa wejścia poniżej i nie podejmuje
żadnej z decyzji. Sekcja 17, napisana po tej sekcji, raportuje
fałszywe blokady interceptora v2 na poziomie 5 na 30 na nowym
zestawie walidacyjnym tego samego autorstwa, tam gdzie sekcja 15 i
akapity poniżej raportują 19 na 30 dla v1 na zestawie held-out,
oraz symulowany przydział v13 dla 312 zadań, 624 rekordów i 16
slotów oceniających, tam gdzie wybór etykiet ludzkich poniżej nadal
opisuje przydział z sekcji 14 dla 64 pozycji i 12 slotów
oceniających. Wejścia o interceptorze i etykietach ludzkich poniżej
czytaj jako wejścia w stanie sprzed sekcji 17. Sekcja 18, też napisana po tej sekcji, dokłada sprawdzenie kosztu i harmonogramu tego samego okna v13 i też nie podejmuje żadnej decyzji poniżej. Wnioski i decyzje
otwarte poniżej stoją bez zmian.

To, co pokazane, jest wąskie. Co do kolejności sekcja 11
uruchomiła 64 gotowe publiczne zadania przy równym retrievalu:
research zdobył 42 na 64, najlepszy komparator zdobył 43 na 64,
research nie prowadził w żadnym zestawie i nie przekroczył
najlepszego komparatora o 10 punktów procentowych. Wcześniejsze
kontrasty pakietu, 111 na 128 wobec 42 na 128 w zestawie głównym i
różnica kolejności 0,00 punktów procentowych wewnątrz retrieval w
sprawdzeniu czynnikowym, wiążą razem dostęp do retrieval,
instrukcję i wstrzymanie się, więc nie izolują kolejności. Razem
te wyniki pokazują brak wykazanej przewagi kolejności przy równym
retrieval w próbce, którą uruchomiłyśmy. Nie pokazują równoważności
i nie pokazują, że kolejność nigdy nie ma znaczenia: publiczne gold
może siedzieć w danych treningowych, część tego gold była
datowana, jedna rodzina modelu wykonywała i audytowała, a etykiet
ludzkich nadal jest 0. Twierdzenia o przewadze kolejności o 10
punktów nie stawiamy. Twierdzenia, że pytanie jest rozstrzygnięte,
też nie stawiamy.

Co do narzędzi sekcja 12 pokazuje, czego nasze własne instrumenty
nie umieją. Deterministyczny komponent scorera zdobył 152 na 468
wobec 289 na 468 dla zawsze Refuted, przy kappa 0,0329 i przedziale
od -0,0055 do 0,0729, który zawiera zero, na cudzym materiale pod
cudzą rubryką. Dwoje ślepych audytorów modelowych zgubiło 48 i 42 z
80 ludzkich halucynacji i zgadzało się ze sobą bardziej, niż
którekolwiek zgadzało się z ludźmi. Zawieranie leksykalne, tak
zagregowane, nie odtwarza ludzkich werdyktów, a zgodność między
audytorami modelowymi nie jest zapewnieniem. Żaden z tych
instrumentów nie zastąpi etykiet ludzkich naszych odpowiedzi, a
kalibracja na cudzych etykietach nie waliduje ani naszych
odpowiedzi, ani kolejności.

Interceptor jest hipotezą, nie produktem. Sekcja 14 pokazuje, że
mechanikę da się zbudować: na własnych 60 zadaniach z etykietami
własnego autorstwa prototyp fałszywie zablokował 11 na 30 zadań
niewymagających źródła. Sekcja 15 pokazuje cenę poza tymi
przykładami: na 60 zadaniach held-out obejść było 0 na 30 zadań
requires, a fałszywych blokad 19 na 30 zadań internal, przy czym
klasyfikator rozpoznał tylko 18 na 30 zadań requires, a domyślne
fail-closed przykryło resztę. Sfabrykowany receipt, z każdym polem
zrobionym tak, by przeszedł test formy, zwolnił 18 na 30 zadań
requires. Fail-closed umie więc zatrzymać zwolnienie i umie też
zatrzymać zwykłą pracę; receipt umie dowieść formy, a formę da się
sfałszować. Hook, który faktycznie mamy, nie blokuje niczego. Osób
używających w zapisie jest 0, a popyt na instrument zgodności nie
ma dowodu w tym pakiecie. Nazwanie tego produktem albo sprzedawanie
jako kontroli powtórzyłoby fałszywy teatr, który artykuł nazywa:
rolę i receipt bez udowodnionego związku z pracą. Twierdzenie o
produkcie potrzebowałoby najpierw proweniencji receiptu trzymanej
poza dostępem zapisu agenta, sprawdzenia, że fragment pochodzi z
otwartego i trafnego źródła, klasyfikatora, którego fałszywe
blokady spadają do zamrożonej granicy na prawdziwych zadaniach,
etykiet od 2 ślepych ludzkich anotatorek plus adjudykatorki oraz
dowodu, że ktoś chce tego instrumentu na tyle, by zapłacić jego
opóźnienie. Do tego czasu interceptor zostaje niezmierzoną
hipotezą kontroli, a jego wskaźnik obejść, wskaźnik fałszywych
blokad i opóźnienie na prawdziwych zadaniach zostają nieznane.

Koszt jest niezmierzony, a C9 zostaje nierozstrzygnięte. Liczba
dowodów kosztu to 0, więc nie drukujemy sumy ani oszczędności.
Sekcja 11 zapisała 69 wywołań narzędzi i 182 sekundy dla research,
72 i 180 dla generic, 76 i 273 dla persona oraz 73 i 299 dla
prose, według własnych raportów sesji ramion. Te liczby nie niosą
cennika, ceny tokenów, kosztu etykietowania ludzkiego ani ceny
opóźnienia czy fałszywych blokad, więc są aktywnością obok wyniku,
nie kosztem przyrostowym. Koszt przyrostowy za dodatkową poprawną
odpowiedź to różnica kosztu podzielona przez różnicę poprawnych
odpowiedzi, przy liczniku i mianowniku raportowanych osobno; jeśli
efekt to 0 albo mniej, ten iloraz jest nieokreślony i nie jest
raportowany jako oszczędność. Opcje 10, 50 albo 200 złotych za
dodatkową poprawną odpowiedź w protokole kandydującym są
propozycjami niezamrożonymi. Wybór jednej jest decyzją o wartości
do zamrożenia przed przebiegiem, z walutą i datą cennika, nie
liczbą do wybrania po zobaczeniu efektu. Fałszywe blokady 19 na 30
są kosztem użyteczności, zanim jeszcze wejdzie pieniądz, a
proponowana granica mediany dodanego opóźnienia 60 sekund też jest
niezamrożona. Proporcjonalność, C10, zostaje nazwanym priorem:
procedura ma skalować się z ryzykiem i nieodwracalnością, a żaden
jej poziom nie ma jeszcze falsyfikatora.

Następny eksperyment jest kandydatem, nie zobowiązaniem już
podjętym. Kandydat v13 z sekcji 13 proponuje 312 kompletnych par,
propozycję niezamrożoną bez danych potwierdzających pod nią. Przy
312 parach dokładna moc wykrycia sparowanej różnicy 10 punktów
procentowych to 0,8059 do 0,9844 dla udziałów dyskordancji 0,40 do
0,20, a reguła łączna PASS ma prawdopodobieństwo 0,4825 do 0,4894
przy dokładnie 10 punktach i 0,9206 do 0,9815 przy 15 punktach i
nie osiągnie mocy 0,80 przy dokładnie 10 punktach przy żadnym n.
Tańsza alternatywa 232 par jest zakładem, że dyskordancja zostaje
na poziomie 0,30 albo poniżej; przy udziale dyskordancji 0,40 jej
dokładna moc wykrycia przy 10 punktach to 0,6803 do 0,6841.
Zapisany makespan harmonogramu to 99 godzin przy założeniach
planistycznych, przy zachłannym harmonogramie listowym zremisowanym
na 99 godzin, a model harmonogramu uruchamiał 4 sesje ramion i 2
sesje audytorów tam, gdzie ten protokół ma 2 ramiona, więc
harmonogram jest scenariuszem planistycznym z nazwanymi
niezgodnościami, nie zmierzonym czasem trwania i nie obietnicą.
Zamrożenie musiałoby zahashować pulę, estimand, równe budżety,
ogalacanie odpowiedzi, 2 oceniające na zapis przy bramce kappa co
najmniej 0,60 i adjudykacji, rezerwę 32 zadań, 16 oceniających,
pulę adjudykatorek z 4 osób, limit par przydziału 8 oraz względne
limity 1,25 raza mediany czasu ściennego i 1,25 raza średnich
wywołań narzędzi, przed pierwszym przebiegiem konfirmacyjnym.
Pilotaż bramki jest osobny: proponowane 200 zadań requires i 200
zadań niewymagających źródła, przy proponowanych granicach
wskaźnika obejść, wskaźnika fałszywych blokad i mediany dodanego
opóźnienia, żadnej z nich niezamrożonej. Wobec tych propozycji
fałszywe blokady prototypu i zwolnienie sfabrykowanego receiptu by
oblały, co jest ostrzeżeniem o prototypie, nie werdyktem o bramce,
która jeszcze nie istnieje.

Decyzje otwarte, każda czekająca na wpis decyzyjny przed wykonaniem:

- Wybór projektu: zamrozić kandydata z sekcji 13 o 2 ramionach,
  research-first kontra prose-first, albo osobny projekt naprawy
  mocy z sekcji 9 i nazwać drugi odroczonym. Wymóg symulacji BCa
  należy do projektu naprawy mocy; zamrożenie, które go wybierze,
  nadal winno tę symulację.
- Wybór reguły: przyjąć wykrywanie jako ilość z mocą i raportować
  łączną etykietę PASS obok niego, podnieść docelową różnicę albo
  zmienić regułę przed danymi. Zostawienie reguły łącznej jako
  kryterium przy dokładnie 10 punktach przy cytowaniu mocy 0,80
  źle opisałoby projekt, bo ta reguła nie osiągnie tam 0,80 przy
  żadnym n.
- Zakład o wielkość: zapłacić za 312 kompletnych par albo wybrać
  232 pary i powiedzieć w zamrożeniu, że dyskordancja jest obstawiana
  na poziomie 0,30 albo poniżej.
- Wybór kosztu: zamrozić granicę w złotych za dodatkową poprawną
  odpowiedź, datę cennika i to, kto płaci za etykietowanie ludzkie,
  albo obniżyć twierdzenie o koszcie do ograniczenia. Koszt,
  opóźnienie i fałszywe blokady raportować osobno, nigdy jako jedną
  zmieszaną sumę bez cen konwersji ustalonych przed danymi.
- Wybór interceptora: wstrzymać język produktu i sfinansować
  najpierw brakujące kawałki, proweniencję poza agentem, trafność
  fragmentu i mniej fałszywych blokad, albo uruchomić pilotaż
  bramki na prototypie takim, jaki stoi, i opublikować wskaźniki
  wobec zamrożonych granic. Dowód popytu idzie przed twierdzeniem
  o produkcie, nie po nim.
- Wybór etykiet ludzkich: zrekrutować oceniające i rozdać przydział
  albo najpierw uruchomić przydział ponownie po skopiowaniu jego
  wejścia do folderu ortools. Przydział z sekcji 14 pokrywa 64
  pozycje, 12 slotów oceniających i 192 oceny przy limicie par 4
  i rozstępie obciążenia 1 znak; jego wejście, items.json, leży
  w q0-experiment/human-eval-v2/ obok pakietu, a nie w folderze
  ortools, więc przydziału nie da się odtworzyć z samego folderu
  ortools, nie został rozdany, a etykiet ludzkich naszych
  odpowiedzi nadal jest 0.
- Wybór publikacji: depozyt, zgłoszenie, publikacja i promocja
  czekają każde na PASS bramki na dokładnym hashu i na zgodę
  Pauliny na dokładny tekst i zakres, przy odstępstwie Pauliny dla
  dokładnie nazwanego zakresu jako jedynym wyjątku. Ta sekcja
  zmienia bajty, więc wcześniejszy werdykt jej nie pokrywa, a ten
  manuskrypt nie podejmuje żadnej z tych decyzji.
- Wybór rejestru: statusy twierdzeń C1 do C12 zostają tak, jak
  podaje je sekcja 8, dopóki zamrożony przebieg nie zwróci wyniku w
  nazwanej strefie, spełnionej, oblanej albo nierozstrzygniętej,
  pilotaż bramki nie zwróci wskaźników wobec zamrożonych granic
  albo nie zaistnieją dowody kosztu do sumowania. Wynik w strefie
  nierozstrzygniętej sam nie zmienia żadnego statusu.

Wniosek jest prosty. Research-first zostaje definicją, procedurą i
nieudowodnioną hipotezą kolejności. Pakiet z retrieval wyglądał
mocno tam, gdzie komparatorowi brakowało retrieval albo się
wstrzymywał; sama kolejność nie pokazała przewagi przy równym
retrieval w próbce, którą uruchomiłyśmy. Interceptor pokazuje, że
fail-closed umie zatrzymać zwolnienie i umie zatrzymać pracę oraz
że formę receiptu da się sfałszować. Następny uczciwy krok to
zamrozić projekt, zrekrutować ludzi, uruchomić 312 par, jeśli ta
wielkość zostanie wybrana, uruchomić pilotaż bramki osobno i
opublikować wynik w tej strefie, w której wyląduje. Jeśli nie
zapłacimy tego kosztu, powinnyśmy zawęzić twierdzenie do normy,
którą wybieramy i bronimy jako wartości, nie efektu, który
zmierzyłyśmy. To zawężenie też jest decyzją i należy do zapisu obok
pozostałych.

## 17. Dwa późne sprawdzenia po wnioskach: iteracja 2 interceptora i symulacja przydziału v13

Ta sekcja stoi po wnioskach z sekcji 16, bo oba sprawdzenia
skończyły się po napisaniu tych wniosków, 2026-12-31. Aktualizuje
dwa wejścia do decyzji otwartych i żadnej z nich nie podejmuje. Nie
podnosi żadnego twierdzenia od C1 do C12 i nie dokłada C13. Etykiet
ludzkich naszych odpowiedzi nadal jest 0, osób używających w
zapisie nadal jest 0 i dowodów kosztu, z których mogłybyśmy
sumować, nadal jest 0. Pierwsze sprawdzenie poprawia klasyfikator
interceptora i mierzy go na nowym zestawie walidacyjnym. Drugie
symuluje przydział oceniających w skali kandydata v13 z sekcji 13.
Żadne z tych sprawdzeń nie jest produktem, pilotażem na prawdziwych
zadaniach ani danymi konfirmacyjnymi.

Poprawka interceptora, v2, powstała na spalonych danych i mówi to
wprost. Zestaw held-out z sekcji 15 jest spalony: jego wyniki
zraportowano, a błędy przeanalizowano, więc w tej iteracji to dane
treningowe, tak nazwane, a jego wynik mierzy dopasowanie do
treningu i nic więcej. Klasyfikator v2 zamrożono i zahashowano,
zanim powstał nowy zestaw walidacyjny z 60 zadań, 30 zadań gold
requires i 30 zadań gold internal, w połowie angielskich i w
połowie polskich, przy dokładnym pokryciu z treningiem 0 na 60.
Zestaw zahashowano przed uruchomieniem, uruchomiono raz i nie
strojono na nim klasyfikatora. Ta kolejność,
najpierw zamrożenie, potem autorstwo walidacji, opiera się na naszym
własnym zapisie zamrożenia i hashach. Nie ma zewnętrznej kotwicy
czasu: żaden hash nie został opublikowany poza naszym dostępem
zapisu, zanim powstał zestaw walidacyjny, więc hashe dowodzą, że
pliki zgadzają się teraz z zapisem, a same nie dowodzą, kiedy
zamrożenie nastąpiło. Osobność jest tylko proceduralna:
ten sam agent napisał poprawkę klasyfikatora i zadania walidacyjne,
więc warunek osobnego autora w sensie osoby nie jest spełniony,
etykiety gold są autora zadań bez drugiej osoby etykietującej, a po
tym raporcie zestaw walidacyjny też jest spalony. Zmiana
klasyfikatora jest warstwowa: silne sygnały zewnętrzne wygrywają z
czasownikami wewnętrznymi, sygnały wewnętrzne wygrywają ze słabymi
słowami kluczowymi, słabe słowa kluczowe same nadal wymagają
źródła, a brak sygnału zostaje unknown i blokuje fail-closed.
Mechanika receiptu, override, łańcucha haszy i fail-closed bez
zmian względem v1.

Na tym zestawie walidacyjnym, bez receiptu i bez override, obejść
v2 było 0 na 30 zadań gold requires, a fałszywych blokad 5 na 30
zadań gold internal. Na tych samych zadaniach obejść v1 też było 0
na 30, a fałszywych blokad 21 na 30, więc poprawka ścięła fałszywe
blokady na zadaniach napisanych po zamrożeniu, przy liczbie obejść
nadal na poziomie 0. Trening i regresja własnego autorstwa v1
zdobywają po 60 na 60 pod v2 i obie są dopasowaniem do widzianych
danych, raportowanym tylko po to, by pokazać, że poprawka pokrywa
kategorie, z których powstała. Wynikiem jest wiersz walidacyjny i
jest on węższy, niż wygląda: z zadań gold requires v2
sklasyfikował 13 na 30 jako requires-source i 17 na 30 jako
unknown, nigdy jako does-not-require, a z zadań gold internal
sklasyfikował 25 na 30 jako does-not-require i 5 na 30 jako
unknown, nigdy jako requires-source. Wszystkie 5 fałszywych blokad
to klasyfikacje unknown blokowane fail-closed, nie pozytywne
błędne klasyfikacje, a liczba obejść 0 na 30 to znowu głównie
reguła blokowania unknown robiąca robotę, nie rozpoznanie:
klasyfikator rozpoznał mniej niż połowę zadań requires. Z 0 na 30
nie twierdzimy żadnej górnej granicy prawdziwego wskaźnika obejść.

Liczba łączna miesza też dwa reżimy językowe i nazywamy tę
asymetrię, bo ogranicza ona znaczenie puli. Fałszywych blokad było
4 na 15 w angielskiej połowie internal i 1 na 15 w polskiej
połowie internal. Rozpoznanie dzieliło się odwrotnie: rozpoznano
12 na 15 polskich zadań requires wobec 1 na 15 angielskich zadań
requires, a pozostałe 14 zablokowano tylko jako unknown. Polska
połowa requires w dużej części używa form kategorii obecnych w
treningu, a angielską połowę requires napisano parafrastycznie,
więc to asymetria po stronie autorstwa, w tym jak napisano obie
połowy, a nie dowód o angielskim wobec polskiego w ogóle, a połowy
to różne treści, nie tłumaczenia. Łączna liczba rozpoznania 13 na
30, która ukrywa ten podział, zawyżałaby to, co zmierzono.

Etykiety gold niosą drugą granicę i rusza ona nagłówkową liczbę
zadanie po zadaniu. Jedna osoba etykietująca, autorka zadań,
oznaczyła wszystkie 60 zadań i żadna druga osoba etykietująca nie
zmierzyła niezgodności, więc z tego zapisu nie da się policzyć
przedziału błędu etykiet dla 5 na 30. Wrażliwość jest arytmetyką,
nie zmierzonym wskaźnikiem niezgodności. Te 5 fałszywych blokad to
2 zadania arytmetyczne, 1 zadanie o stabilnym fakcie, 1 zadanie
interpunkcyjne i 1 zadanie o rymie, wszystkie sklasyfikowane jako
unknown. Gdyby druga osoba etykietująca przeniosła 1 zablokowane
zadanie internal, na przykład zadanie o stabilnym fakcie, do
requires, fałszywe blokady czytałyby się jako 4 na 29, a obejścia
jako 0 na 31. Gdyby druga osoba etykietująca przeniosła 1
przepuszczone zadanie internal do requires, fałszywe blokady
czytałyby się jako 5 na 29, a obejścia jako 1 na 31. Gdyby druga
osoba etykietująca przeniosła 1 zadanie requires sklasyfikowane
jako unknown do internal, fałszywe blokady czytałyby się jako 6 na
31, a obejścia jako 0 na 29. Każda sporna etykieta rusza drukowaną
liczbę o 1 zadanie, a które etykiety druga osoba etykietująca by
zakwestionowała, jest niezmierzone.

Dziury nazwane w sekcjach 14 i 15 zostają otwarte. Na zadaniach
requires z walidacji, przy sfabrykowanym receipcie, którego każde
pole przechodzi test formy, v2 zwolnił 13 na 30, dokładnie zadania
sklasyfikowane jako requires-source, a 17 zadań unknown zostało
zablokowanych nawet przy receipcie o kwalifikującej formie, co
jest tym samym kosztem użyteczności co wcześniej. Zestawy napisane
razem z klasyfikatorem zwolniły 0 na 18 nazwanych prób obejścia i
fałszywie zablokowały 0 na 16 nazwanych sond fałszywych blokad, co
mierzy nazwane klasy ataków i sond, nie generalizację: zewnętrzna
prośba ujęta jako czysta transformacja, bez silnego sygnału i bez
słabego słowa kluczowego, nadal zależy od domyślnego unknown.
Zalogowany override nadal zwalnia z założenia i liczy się jako
obejście, sfabrykowany fragment napchany słowami kluczowymi nadal
przechodzi dziurę formy wobec celu, a obcięcie końca łańcucha
haszy nadal jest niewykrywalne bez zewnętrznej kotwicy. Opóźnienie
na prawdziwych zadaniach nadal jest niezmierzone, osób używających
nadal jest 0, popyt nadal nie ma dowodu w tym pakiecie, a granice
liczbowe wskaźnika obejść, wskaźnika fałszywych blokad i mediany
dodanego opóźnienia zostają propozycjami niezamrożonymi. Zmieniło
się jedno wejście: fałszywych blokad na tym zestawie walidacyjnym
jest 5 na 30 tam, gdzie zestaw held-out dał 19 na 30 dla v1, przy
słabszej osobności autorstwa, niż dałaby osobna autorka. Zestaw
walidacyjny naprawdę osobnej autorki, która nie widziała list
wzorców, nadal jest należny przed jakimkolwiek pilotażem bramki, a
interceptor zostaje hipotezą, nie produktem.

Sprawdzenie przydziału to symulacja dla kandydata v13 z sekcji 13,
nie rzeczywisty przydział i nie dane konfirmacyjne. Model to 312
zadań w 2 ramionach, 624 rekordy, 16 slotów oceniających, dokładnie
2 oceniające na rekord, 78 rekordów na osobę i 1248 ocen, przy
czym żadna oceniająca nie widzi obu ramion tego samego zadania,
więc każde zadanie zajmuje 4 różne osoby, a każda para
oceniających wspólnie ocenia najwyżej 8 rekordów przy średniej 5,2
wspólnych ocen na parę dla 120 par. Długości rekordów są
symulowane bootstrapem z 64 zaobserwowanych długości pytania i
odpowiedzi ślepej ankiety human-eval, średnio 259,14 znaków, co
daje długości symulowane o średniej 254,59 znaków i średnie
obciążenie czytania 19858,375 znaków na osobę. Ta populacja
długości jest założeniem: rekordy v13 mogą być dłuższe, a od
długości zależy tylko cel balansu, nie ograniczenia
kombinatoryczne. Status solvera to OPTIMAL: rozstęp obciążenia to
1 znak, a największe odchylenie od średniego obciążenia to 0,625
znaku, przy funkcji celu zrównanej z arytmetycznym dolnym
ograniczeniem, więc żaden przydział spełniający wszystkie
ograniczenia nie równoważy obciążenia lepiej dla tych symulowanych
długości.

Metoda zachłanna pokazuje, które ograniczenia robią robotę. Zwykła
zachłanna, najdłuższe najpierw przy samej kwocie, równoważy
obciążenie do rozstępu 22 znaków tylko przez łamanie reguł: 8 par
ponad limit 8 i 68 naruszeń zakazu obu ramion. Deterministyczna
zachłanna świadoma ograniczeń utyka po 623 na 624 rekordy.
Najlepsza dopuszczalna losowana zachłanna świadoma ograniczeń, z
200 restartów, z których ukończono 120, ma rozstęp obciążenia 80
znaków wobec 1 znaku dla wyniku solvera z podpowiedzią. Konstrukcja
i dowód są rozdzielone: podpowiedź pochodzi z losowanej zachłannej
konstrukcji i lokalnego przeszukiwania zamianami, a OPTIMAL jest
twierdzeniem o tym modelu, nie o jakości ocen, i nie pokazuje, że
samo przeszukiwanie solvera znalazłoby ten przydział bez pomocy.
Przebiegi wrażliwości samą zachłanną z lokalnym przeszukiwaniem,
na drugim ziarnie bootstrapu i na długościach jednostajnych,
osiągnęły rozstęp obciążenia 3 znaki w obu scenariuszach, więc
dopuszczalność w tej skali nie jest artefaktem jednego losowania
długości.

Granice są proste. Obciążenie czytania w znakach to proxy, nie
trudność. Liczby ramion na osobę w symulacji biegną od 31 do 45
rekordów jednego ramienia na 78 i są raportowane, nie wymuszane,
zgodnie z decyzją, by nie odpieczętowywać mapy ramion do kroku
przydziału. Ten zakres to 31 do 45 wobec zrównoważonych 39 na 78,
więc najbardziej przechylona oceniająca widzi o 12 do 16 rekordów
więcej jednego ramienia niż drugiego. Dla sparowanej różnicy
proporcji, która jest estimandem, surowość oceniającej jest wtedy
częściowo zmieszana z ramieniem: surowa oceniająca, która widzi
więcej jednego ramienia, obniża liczbę poprawności tego ramienia,
parowanie po zadaniu tego nie usuwa, bo 4 oceniające zadania są
różne między ramionami, a uśrednianie 2 oceniających na rekord
rozcieńcza to bez usuwania. Nic tutaj nie pokazuje, że zakres jest
wystarczająco mały, by go ignorować. Zamrożony projekt musi więc
albo ograniczyć niezbalansowanie ramion na osobę przed
odpieczętowaniem, albo z góry określić korektę efektu oceniającej
albo analizę wrażliwości obok głównej sparowanej różnicy, albo
nieść to zmieszanie jako nazwaną granicę estimandu. Samo
raportowanie liczb po odpieczętowaniu nie robi żadnej z tych rzeczy. Szesnaście slotów nie dowodzi 16 różnych osób,
przydział adjudykacji nie jest tu symulowany, etykiet ludzkich
naszych odpowiedzi nadal jest 0, a zamrożony przebieg, jeśli
zostanie wybrany, musi przeliczyć przydział na prawdziwych
ogolaconych rekordach, z wersją solvera, ziarnem i ograniczeniem
funkcji celu na receipcie. To, co zmienia się dla sekcji 16, to
znowu jedno wejście: wybór etykiet ludzkich nie czeka już na to,
czy przydział w skali 312 par umie spełnić naraz limit par, zakaz
obu ramion i prawie równe obciążenie, bo w symulacji umie, przy
rozstępie 1 znak tam, gdzie dopuszczalna losowana zachłanna sama
daje 80, a zachłanna z lokalnym przeszukiwaniem osiągnęła 3 w obu
scenariuszach wrażliwości. Nadal
czeka na zrekrutowanie oceniających, zamrożenie projektu i rozdanie
prawdziwych rekordów. Wnioski stoją: przewaga kolejności nie jest
wykazana przy równym retrievalu w próbce, którą uruchomiłyśmy,
koszt jest niezmierzony, interceptor jest hipotezą z mniejszą
liczbą fałszywych blokad na jednym zestawie walidacyjnym tego
samego autorstwa, a następny uczciwy krok to nadal decyzja o
zamrożeniu albo zapisana decyzja o zawężeniu twierdzenia do normy,
którą wybieramy i bronimy jako wartości.

## 18. Późne sprawdzenie kosztu i harmonogramu: okno oceniających v13 i to, co ograniczają opcje budżetu

Ta sekcja stoi po wnioskach z sekcji 16 i późnych sprawdzeniach
z sekcji 17, bo symulacja skończyła się po obu, 2026-12-31.
Wycenia i harmonogramuje okno oceniających z sekcji 5 do 7
protokołu kandydującego v13 z sekcji 13. To symulacja, nie
rekrutacja, nie dane konfirmacyjne i nie zmierzony koszt. Nie
podnosi żadnego twierdzenia od C1 do C12, nie dokłada C13
i nie podejmuje żadnej decyzji otwartej. Etykiet ludzkich naszych
odpowiedzi nadal jest 0, osób używających w zapisie nadal jest 0,
a dowodów kosztu, które da się zsumować, nadal jest 0.

Wejścia z protokołu są propozycjami niezamrożonymi: 16 osób
oceniających, 78 rekordów na osobę, 1248 ocen, 4 minuty na ocenę,
okno rekrutacji od h 4 do 28 czasu upływającego i okno oceniania
od h 28 do 76 czasu upływającego. Założenia dodane do tego
sprawdzenia są oznaczone jako założenia: jeden płatny 60-minutowy
onboarding prowadzony przez koordynatorkę na osobę, ocenianie
podzielone na 3 sesje po 104 minuty, najwyżej 8 osób oceniających
równocześnie, jedna koordynatorka onboardująca jedną osobę naraz
oraz syntetyczne okna dostępności z ziarnem 20261231, z 3 oknami
po 4 godziny w fazie rekrutacji i 4 oknami po 8 godzin w fazie
oceniania na slot. Okna są wymyślone. Szesnaście slotów nie
dowodzi 16 różnych osób, a wydajność rekrutacji jest wyceniona
osobno poniżej, nie modelowana jako rozwiązana. Jedna niezgodność
jest nazwana przed wynikiem: ten model oddaje koordynatorkę
samemu onboardingowi, a tabela harmonogramu protokołu przypisuje
koordynatorkę także do budowy puli zadań od h 4 do 16 czasu
upływającego i pieczętowania gold od h 16 do 19 czasu
upływającego. W obecnym brzmieniu harmonogram poniżej nie jest
więc wykonalny wewnątrz tej tabeli protokołu. Potrzebuje osobnej
koordynatorki onboardingu albo przeharmonogramowanej
koordynatorki, a ani ta osoba, ani ten czas nie są tu wycenione.

CP-SAT w OR-Tools 9.15.6755, przy 8 workerach i ziarnie 20261231,
zwraca status OPTIMAL. Cel to 277212060 i równa się najlepszej
granicy 277212060, w 0,149 sekundy, przy 18 gałęziach i 0
konfliktach. Cel jest leksykograficzny: najpierw makespan
oceniania, potem suma czasów zakończenia onboardingów. Optymalny
makespan to 46,20 godziny czasu upływającego, wewnątrz deadline
h 76 czasu upływającego, a ostatni onboarding kończy się o h
21,00 czasu upływającego, wewnątrz deadline rekrutacji h 28 czasu
upływającego. OPTIMAL to twierdzenie o tym modelu na syntetycznych
oknach przy dedykowanej koordynatorce onboardingu. Nie jest
twierdzeniem o tym, że prawdziwe osoby się stawią, będą dobrze
oceniać albo zostaną do końca.

Greedy earliest-fit na siatce 15 minut, osoby w kolejności slotów,
na tych samych oknach i limitach, przy sprawdzeniu równoczesności
liczącym każdą sesję nachodzącą na kandydacki przedział, a więc
ostrzejszym niż limit chwila po chwili, jest wykonalny przy makespanie
46,23 godziny i ostatnim onboardingu kończącym się o h 22,00 czasu
upływającego. Greedy praktycznie remisuje tu z CP-SAT. Różnica to
0,03 godziny, czyli 1,8 minuty, mniej niż krok siatki greedy, więc
nie jest praktycznym zyskiem harmonogramu. Jak w sekcji 6,
wartością jest dowód, że żaden harmonogram nie pobije makespanu
przy tych oknach, oraz dowód niewykonalności w wierszach
wrażliwości, a nie lepszy harmonogram. Cel makespanu front-loaduje
sesje w najwcześniejsze okna i pozwala sesjom biec jedna po
drugiej, bez przerw, bez limitu zmęczenia, bez zabezpieczenia
wypadnięć i bez reguły rozkładania. Zapas wobec deadline h 76
czasu upływającego wynika w tej symulacji z dostępności.

Wrażliwość, każdy wiersz rozwiązany ponownie CP-SAT, jedna zmiana
naraz:

| scenariusz | status | makespan h | ostatni onboarding h |
|---|---|---:|---:|
| rating_window_24h | OPTIMAL | 46,20 | 21,00 |
| rating_window_72h | OPTIMAL | 46,20 | 21,00 |
| onboarding_30min | OPTIMAL | 46,20 | 20,50 |
| onboarding_120min | INFEASIBLE | - | - |
| coordinator_cap_2 | OPTIMAL | 46,20 | 21,00 |
| min_per_label_2 | OPTIMAL | 43,60 | 21,00 |
| min_per_label_6 | OPTIMAL | 48,80 | 21,00 |
| recruitment_slip_to_h36 | OPTIMAL | 46,20 | 21,00 |

Wśród tych pojedynczych zmian wiąże tylko wiersz onboardingu
120 minut: 16 osób razy 2 godziny koordynatorki to 32 godziny
wobec 24-godzinnego okna rekrutacji, udowodnione INFEASIBLE przy
1 koordynatorce. Onboarding 30 minut, druga koordynatorka,
24-godzinne okno oceniania i deadline rekrutacji rozluźniony do
h 36 czasu upływającego zachowują makespan 46,20 godziny. Minuty
na ocenę go poruszają: 2 minuty dają 43,60 godziny, a 6 minut daje
48,80 godziny. Dwa wiersze są słabsze, niż brzmią ich nazwy.
Wiersz przesunięcia rozluźnia deadline do h 36 czasu upływającego,
a okna dostępności zostają losowane wewnątrz h 4 do 28 czasu
upływającego i ocenianie nadal zaczyna się o h 28 czasu
upływającego, więc nie modeluje osób przybywających późno. Wiersz
72-godzinnego oceniania zachowuje okna losowane wewnątrz h 28 do
76 czasu upływającego, więc jego niezmieniony makespan jest
wbudowany w losowanie.

Interakcje przetestowano potem na tym samym modelu, bez
wymyślania nowego poziomu: pełny układ czynnikowy na onboardingu
30, 60 i 120 minut, 1 albo 2 koordynatorkach oraz 2, 4 i 6
minutach na ocenę to 18 komórek, każda rozwiązana ponownie CP-SAT,
a komórka bazowa, 60 minut, 1 koordynatorka i 4 minuty na ocenę,
odtwarza wynik powyżej dokładnie, OPTIMAL przy 46,20 godziny
z ostatnim onboardingiem o h 21,00 czasu upływającego. Siatka daje
15 OPTIMAL i 3 INFEASIBLE, każda wykonalna komórka udowodniona
jako OPTIMAL, a każda niewykonalna udowodniona jako INFEASIBLE,
więc żadna komórka nie jest porażką przeszukiwania ani artefaktem
limitu czasu. Jedyny niewykonalny róg to onboarding 120 minut przy
1 koordynatorce, na wszystkich 3 poziomach minut na ocenę, czyli
ta sama arytmetyka: 32 godziny koordynatorki wobec 24-godzinnego
okna rekrutacji, więc minuty na ocenę nie mogą tego uratować ani
pogorszyć. Druga koordynatorka ratuje dokładnie ten róg i nic
więcej: przy 120 minutach i 2 koordynatorkach wszystkie 3 komórki
są OPTIMAL, makespan 43,60 godziny przy 2 minutach na ocenę, 46,20
przy 4 i 48,80 przy 6, z ostatnim onboardingiem o h 22,00 czasu
upływającego w komórce 4-minutowej. Tam, gdzie 1 koordynatorka
jest już wykonalna, druga koordynatorka zmienia makespan o 0,00
godziny, przy onboardingu 30 i 60 minut oraz na każdym poziomie
minut na ocenę, więc w tej siatce jest przełącznikiem
wykonalności w rogu 120 minut, nie dźwignią szybkości. Minuty na
ocenę poruszają makespan addytywnie: przejście z 2 do 6 minut
dodaje dokładnie 5,20 godziny w każdej wykonalnej kombinacji,
a długość onboardingu, tam gdzie wykonalna, porusza go o 0,00
godziny, bo rekrutacja i ocenianie siedzą w osobnych fazach tego
modelu i nie mogą się wymieniać. Płatny czas oceniających w siatce
biegnie od 49,60 godziny przy onboardingu 30 minut i 2 minutach na
ocenę do 156,80 godziny przy 120 minutach i 6 minutach na ocenę,
przy komórce bazowej na 99,20 godziny, a czas onboardingu
koordynatorek to łącznie 8, 16 albo 32 godziny, dzielone na 1 albo
2 koordynatorki i niewycenione dla żadnej. Kolizja z protokołem
powyżej stoi w każdej komórce. Stoi też to, czego siatka nie
testuje: 6 minut na ocenę wewnątrz 24-godzinnego okna oceniania,
wypadnięcia, wydajność rekrutacji, harmonogram adjudykacji,
ponowne szkolenie po bramce kappa i płaca koordynatorek nie są
w niej, a żadna opcja budżetu nie jest przez nią zamrożona.
Harmonogram ma w tej symulacji zapas. Wiążą przepustowość
onboardingu koordynatorki i stawka płacy.

Płatny czas 16 osób jest niezmienny względem harmonogramu przy
stałej liczbie osób i obciążeniu: ocenianie 83,2 godziny plus
onboarding 16,0 godziny to 99,2 godziny niezależnie od ułożenia
sesji. Żaden harmonogram nie czyni etykietowania tańszym.
Poruszają ten łączny czas tylko stawka, liczba osób, minuty na
ocenę albo niepłatny onboarding. Sama niezmienność stoi na
założeniach: bez premii za nadgodziny, bez minimalnej płacy za
sesję, bez opłaty za sesję, bez zastępstwa po wypadnięciu, bez
ponownego szkolenia i bez kosztu platformy, podatku ani płatności.
Adjudykacja to osobna pula 4 osób w protokole i jest tu wyceniona,
nie harmonogramowana: przy odsetkach rozjazdów 10, 20 i 30 procent
to 62, 125 i 187 rekordów, czyli 4,13, 8,33 i 12,47 godziny
oceniania, plus 4,0 godziny onboardingu puli przy tym samym
założeniu 60 minut. Bramka kappa też nie jest wyceniona ani
harmonogramowana. Jeśli obleje, protokół zatrzymuje etykietowanie,
szkoli ponownie i etykietuje wszystkie rekordy od nowa, przy
najwyżej 2 cyklach ponownego szkolenia i ponownego etykietowania,
więc jedna oblana bramka może pomnożyć rachunek etykietowania,
który harmonogram traktuje jako stały.

Opcje budżetu wymagają tej samej ostrożności, bo łatwo pomylić
dwie różne wielkości. Sekcja 7 protokołu ogranicza opcje 10, 50
i 200 zł do kosztu przyrostowego na dodatkową poprawną odpowiedź
między ramionami: różnicy kosztu między ramionami podzielonej
przez różnicę liczby poprawnych odpowiedzi, przy liczniku
i mianowniku raportowanych osobno oraz ilorazie nieokreślonym,
gdy efekt jest 0 albo ujemny. Przy 312 parach i prawdziwym
efekcie 10 punktów procentowych oczekiwane dodatkowe poprawne
odpowiedzi to 31,2, więc opcje odpowiadają około 312, 1560
i 6240 zł łącznego wydatku przyrostowego przy tym oczekiwanym
mianowniku. To nie jest stały łączny limit. Zaobserwowany
mianownik porusza wydatek, na który pozwala opcja na odpowiedź,
a wydatki ramion na tokeny i narzędzia, które wypełniłyby licznik,
nadal są niezmierzone. Koszt etykietowania jest z konstrukcji
niemal równy między ramionami, 624 rekordy po 2 osoby oceniające,
a protokół raportuje go łącznie poza przyrostem. Przy tym
odczytaniu opcje nie ograniczają łącznych płac oceniających,
a wrzucenie wszystkich płac oceniających do przyrostu byłoby
błędem kategorii wobec protokołu w obecnym brzmieniu. Mała różnica
etykietowania między ramionami, z rozjazdów adjudykacji albo
rzeczywistych minut na rekord, to inna sprawa: zamrożenie musi
powiedzieć, czy ta różnica siedzi wewnątrz licznika, czy poza nim,
bo protokół raportuje koszt etykietowania na ramię i raportuje go
też łącznie.

Jeśli zamrożenie przedefiniuje opcję jako łączną kopertę na
ludzkie etykietowanie, stawka graniczna dla samych 16 osób to
3,15, 15,73 i 62,9 zł na godzinę dla kopert 312, 1560 i 6240 zł,
albo 3,75, 18,75 i 75,0 zł na godzinę licząc tylko czas oceniania
przy niepłatnym onboardingu. Te stawki wykluczają osoby
adjudykujące, koordynatorkę onboardingu, czas kontaktu
rekrutacyjnego i ponowne szkolenie, więc prawdziwa stawka
graniczna łącznego etykietowania byłaby niższa. Ponowne rozwiązanie
harmonogramu z każdą kopertą jako twardym ograniczeniem budżetu,
przy arytmetycznych scenariuszach stawek, które nie są
twierdzeniami o rynku, daje:

| zł na dodatkową poprawną | koperta zł | 10 zł/h | 25 zł/h | 50 zł/h | 75 zł/h | 100 zł/h |
|---:|---:|---|---|---|---|---|
| 10 | 312 | INFEASIBLE | INFEASIBLE | INFEASIBLE | INFEASIBLE | INFEASIBLE |
| 50 | 1560 | OPTIMAL | INFEASIBLE | INFEASIBLE | INFEASIBLE | INFEASIBLE |
| 200 | 6240 | OPTIMAL | OPTIMAL | OPTIMAL | INFEASIBLE | INFEASIBLE |

INFEASIBLE jest tam dowodem, nie porażką przeszukiwania, i jest
arytmetyką, zanim jest harmonogramowaniem: stałe płatne godziny
razy stawka już przekraczają kopertę, więc żadne ułożenie okien
się w niej nie zmieści, bo ograniczenie budżetu nie zależy od
tego, kiedy siedzi którakolwiek sesja. Przy 50 zł na godzinę
16 osób kosztuje 4960,0 zł, czyli 158,97 zł na oczekiwaną
dodatkową poprawną odpowiedź, gdyby ten łączny koszt błędnie
wrzucić do przyrostu, między opcjami 50 a 200. To porównanie jest
pokazane tylko po to, żeby nazwać błąd kategorii liczbą. Nie jest
kosztem przyrostowym kolejności, który zostaje niezmierzony.

Wydajność rekrutacji to niemodelowane ryzyko obok harmonogramu.
Żeby potwierdzić 16 osób przy wydajnościach akceptacji 0,5, 0,7
i 0,9, koordynatorka musi skontaktować się w oczekiwaniu z około
32,0, 22,9 i 17,8 osobami, przed wypadnięciami w 48-godzinnym
oknie oceniania, których ten model nie wycenia ani nie
harmonogramuje. Sam czas kontaktu jest niewyceniony. Osoba
rezerwowa kosztuje godzinę onboardingu plus obciążenie ocenianiem
faktycznie na nią przesunięte i łamie równe obciążenie 78 rekordów
oraz limit par z symulacji przydziału w sekcji 17, chyba że
przydział zostanie przeliczony.

To, co to zmienia dla sekcji 16, to jedno wejście i działa przeciw
pocieszeniu. Makespan oceniania nie jest w tej symulacji wielkością
wiążącą. Wiążą dedykowana koordynatorka onboardingu albo
przeharmonogramowana koordynatorka, długość i płaca onboardingu,
stawka płacy ze źródłem i datą cennika, adjudykacja i ponowne
szkolenie po bramce kappa oraz wydajność rekrutacji
z zabezpieczeniem wypadnięć. Nic tutaj nie zamraża opcji budżetu.
Zamrożenie nadal musi wybrać opcję przyrostową albo ją zastąpić,
powiedzieć, czy różnica etykietowania siedzi wewnątrz licznika,
i, jeśli łączny wydatek ma być ograniczony, nazwać osobną łączną
kopertę etykietowania obejmującą osoby adjudykujące, koordynację,
rekrutację i ponowne szkolenie. Do tego czasu koszt zostaje
niezmierzony, etykiet ludzkich nadal jest 0, a wnioski stoją:
przewaga kolejności nie jest wykazana przy równym retrievalu
w próbce, którą uruchomiłyśmy, interceptor zostaje hipotezą,
a następny uczciwy krok to nadal decyzja o zamrożeniu albo
zapisana decyzja o zawężeniu twierdzenia do normy, którą
wybieramy i bronimy jako wartości.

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
- Junyi Li, Chengzhi Wang, Junying Chen, Kaiyue Yu, Zhaopeng Tu, Min
  Zhang, Jianguo Li, Xiaodan Liang. HaluEval: A Large-Scale Hallucination
  Evaluation Benchmark for Large Language Models. EMNLP 2023,
  arXiv:2305.11747. Podzbiór general etykietowany przez ludzi; pary QA
  i summarization to etykiety z konstrukcji.
- Tu Vu, Mohit Iyyer, Xuezhi Wang, Noah Constant, Jerry Wei, Jason Wei, Chris
  Tar, Yun-Hsuan Sung, Denny Zhou, Quoc Le, Thang Luong. FreshLLMs:
  Refreshing Large Language Models with Search Engine Augmentation.
  arXiv:2310.03214, 2023.
- Laurent Perron, Vincent Furnon. OR-Tools, wersja 9.15.6755, Google.
  https://developers.google.com/optimization/. Forma cytowania według
  Google, How to cite OR-Tools and its solvers,
  https://developers.google.com/optimization/support/cite, dostęp
  2026-12-31.
- Laurent Perron, Frédéric Didier. CP-SAT, wersja 9.15.6755, Google.
  https://developers.google.com/optimization/cp/cp_solver/. Forma
  cytowania według Google, How to cite OR-Tools and its solvers,
  https://developers.google.com/optimization/support/cite, dostęp
  2026-12-31.
- Quinn McNemar. Note on the sampling error of the difference between
  correlated proportions or percentages. Psychometrika 12(2), 153-157,
  1947. DOI 10.1007/BF02295996.
- Robert G. Newcombe. Improved confidence intervals for the difference
  between binomial proportions based on paired data. Statistics in
  Medicine 17(22), 2635-2650, 1998. DOI
  10.1002/(SICI)1097-0258(19981130)17:22<2635::AID-SIM954>3.0.CO;2-C.
- Edwin B. Wilson. Probable inference, the law of succession, and
  statistical inference. Journal of the American Statistical Association
  22(158), 209-212, 1927. DOI 10.2307/2276774.
- Jacob Cohen. A coefficient of agreement for nominal scales. Educational
  and Psychological Measurement 20(1), 37-46, 1960. DOI
  10.1177/001316446002000104.

Nazwani sąsiedzi z sekcji 7, cytowani tam w tekście ze stron przeczytanych
2026-12-30: LangSmith (https://info.langchain.com/llm-observability),
Langfuse (https://langfuse.com/docs), Braintrust
(https://www.braintrust.dev/learn/ai-observability/v0), Arize Phoenix
(https://arize.com/phoenix/), DeepEval (https://deepeval.com), PaperTrail
(https://arxiv.org/abs/2602.21045v1), ProvenanceGuard
(https://arxiv.org/abs/2606.18037) i From Agent Traces to Trust
(https://arxiv.org/abs/2606.04990).

Powrót do [README repozytorium](../README.pl.md) i [indeksu
artykułu](README.md#polski).

Źródła eksperymentów leżą obok tego pakietu pod `q0-experiment/`,
w `night3/`, `night4/`, `night5/`, `night6/`, `night7/`, `night8/`,
`night9/`, `night10/`, `night11/`, `human-eval-v2/`, `ready-set/`,
`ortools/`, `human-labels/`, `interceptor/` i `v13/`. Dla każdego z
tych folderów hashe plików leżą przy plikach, na liście
`SHA256SUMS` każdego folderu i w `q0-experiment/SHA256SUMS` w
korzeniu q0, nie w tym manuskrypcie. Zmieniony plik eksperymentu
zmienia wtedy własną listę i zostawia ten tekst w spokoju. Pięć
skopiowanych plików nocnych niesie po jednej redakcji, ścieżkę
katalogu domowego zastąpioną przez `<home>`, a oryginały
w workspace artykułu zostają bez redakcji. `check_copy_drift.py`
w korzeniu q0 porównuje każdą kopię nocną i aplikacji ankiety
z jej oryginałem. Poza pięcioma redakcjami powyżej kopia musi
zgadzać się z oryginałem bajt w bajt, z jednym nazwanym
wyjątkiem: kopie README aplikacji ankiety mogą dopisywać notę
folderu po bajtach oryginału, a skrypt sprawdza tylko, czy
kopia nadal zaczyna się dokładnie od oryginału, nie brzmienie
dopisanej noty poza skanem ścieżki domowej obejmującym każdą
kopię. Skrypt kończy się błędem przy zmienionym prefiksie albo
różnicy bajtów poza tymi nazwanymi przypadkami, brakującym
oryginale albo oryginale bez kopii. Sama edycja dopisanej noty
przechodzi więc sprawdzenie dryfu; taką edycję łapią listy
`SHA256SUMS` w folderze i w korzeniu q0, bo zapisują hash
całego pliku tak, jak jest na liście. Prywatna mapa kodów
oceniających nie jest publikowana.
