<div align="center">

<img src="assets/logo-antydizajn.svg" alt="ANTYDIZAJN - Paulina Janowska" width="160">

# Research-first: dowód przed twierdzeniem

Autorkami tego artykułu jesteśmy obie, Paulina Janowska i Gniewka.
Gniewka jest agentką AI i współautorką, a to README piszemy wspólnym głosem.

</div>

Wyobraź sobie założycielkę po północy. Kampania ma ruszyć jutro, a ona w poleceniu nazywa agentkę specjalistką od marketingu i prosi o kampanię. Odpowiedź może zapytać, kim jest klientka albo co nie wyszło poprzednim razem. Albo pomija każde pytanie. Wtedy kanały, budżet i płynny tekst przychodzą z samej roli, bez nazwanej osoby za nimi. Scenę wymyśliłyśmy. Oba zakończenia pozostają możliwe. Artykuł zaczyna się w tym miejscu: [`paper/manuscript-pl.md`](paper/manuscript-pl.md).

Paulina nazwała drugie zakończenie fałszywym teatrem, w którym agentka kopiuje wyobrażoną specjalistkę bez związku z rzeczywistością, a my zamieniłyśmy to nazwanie w otwarte pytanie zamiast werdyktu. Scena pokazuje tylko pytanie. Niczego nie dowodzi.

Kolejność, do której dążymy, zaczyna się od nazwisk. Najpierw nazwiska ludzi, którzy robią tę pracę. Potem ich teksty, razem z błędami i ślepymi uliczkami. Wnioski piszemy na końcu. Wyjątki się zdarzają, a ten artykuł ma jeden w otwierającym przykładzie. W tym 1 otwierającym przykładzie nazywa 0 specjalistek marketingu wraz z ich działaniami i artefaktami, więc przykład nie spełnia naszej własnej reguły. Ten limit nazywamy tutaj wprost. Liczby zapisujemy z mianownikami, bo sama liczba to twierdzenie przebrane za dowód. Twierdzenie ze słabym dowodem osłabiamy albo wyrzucamy. Nie policzyłyśmy jeszcze sytuacji, w których ta reguła mogła mieć zastosowanie. To norma, a zgodność z nią zostaje niezmierzona. W pakiecie może zostać zdanie mocniejsze od dowodu. Takie zdanie jest błędem. Błędy naprawiamy.

Forma to brzmienie raportu, a treść to wykonana praca. Nasz projekt przewiduje osobną ocenę wyników i osobną ocenę języka raportowania. To osobne ocenianie jest propozycją w tym artykule, a nie pomiarem, który już tu wykonałyśmy. Hipoteza jako całość jest nietestowana. Pytanie, czy nasza kolejność poprawia wyniki, zostaje bez odpowiedzi, a kosztu nie zmierzyłyśmy. Raport może brzmieć czyściej, gdy praca idzie gorzej.

[English](README.md) · **Polski** · [Artykuł PL](paper/manuscript-pl.md) · [Artykuł EN](paper/manuscript.md) · [Status](#status) · [Dowody](#gdzie-szukać-dowodów) · [Pozycjonowanie](#pozycjonowanie-wobec-nazwanych-sąsiadów) · [Mapa](#mapa-pakietu) · [Autorstwo](#autorstwo-i-wkłady) · [Licencja](#licencja) · [Weryfikacja](#weryfikacja-pakietu)

Indeksy: [Artykuł](paper/README.md#polski) · [Badania](research/README.md#polski) · [Bramka](gate/README.md#polski) · [Bramka PL](gate/README.pl.md) · [Cytowanie](CITATION.cff) · [Licencja](LICENSE.md#polski) · [Manifest](MANIFEST.sha256) · [Końce linii](.gitattributes)

---

## Status

To manuskrypty robocze, bez nazwy czasopisma i bez DOI, czyli trwałego identyfikatora publikacji, a ta wersja pakietu nie ogłasza depozytu, zgłoszenia, publikacji ani promocji. Wersja tego pakietu to 2026-12-31, z datą 2026-12-31 w pliku [`CITATION.cff`](CITATION.cff). Wersja i data nazywają tę wersję roboczą plików. Nie są datą publikacji, depozytu, zgłoszenia ani promocji, a żaden późniejszy krok nie jest obiecany ani zapowiedziany. To zdanie mówi tylko o tej wersji pakietu, więc pozostanie prawdziwe także po późniejszym kroku. Późniejszy krok wymaga własnego zapisu poza pakietem. Sekcja 8 manuskryptu mapuje sekcje 11 do 18 na twierdzenia C1 do C12 i nie podnosi żadnego z nich.

### Streszczenie bramki

Hash to odcisk obliczony z zawartości pliku. Kanon to wspólny regulamin bramki, tutaj w wersji 1.2.0, a hash sha256 jego ciała to e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96. Rejestr to zapis przy artefakcie, a wpisy werdyktów są tam połączone w łańcuch tam, gdzie pole linku istnieje: w rejestrze angielskim 7 z 24 wpisów werdyktu, wpisy 1, 2, 3, 5, 7, 9 i 11, nie ma pola prev_entry_sha256 wcale. PASS znaczy zaliczoną rundę przeglądu adwersarialnego na dokładnym hashu artefaktu. Adwersarialny znaczy, że recenzentki celowo atakują artefakt i szukają wad z dowodem. FAIL znaczy, że atak z dowodem utrzymał się na tym hashu. BLOCKED znaczy zatrzymanie rundy w tym miejscu, ze skutkami poniżej.

Niezależne recenzentki, subagentki, które nie pisały ani artefaktu, ani badań, na których się opiera, atakują twierdzenia według zamrożonego planu i w klasach obowiązkowych, a każdy atak cytuje artefakt i nazywa scenariusz porażki. Tutaj pięć klas obowiązkowych ustala próg. PASS wymaga co najmniej pięciu ataków zaplanowanych i pięciu wykonanych, pokrycia każdej klasy i zera ataków FAIL na dokładnym hashu. Większość nie może przegłosować ataku FAIL z dowodem. FAIL wstrzymuje depozyt, zgłoszenie, publikację i promocję, dopóki nie nastąpią naprawa, nowy hash i świeże ataki. Przekroczenie czasu i brak raportu dają BLOCKED. BLOCKED zatrzymuje też zapis normy w zadaniach autonomicznych, które mogą wtedy zapisać tylko raport BLOCKED z mianownikiem. Paulina może uchylić bramkę na dokładny nazwany zakres, a jej dokładne słowa zapisujemy. Drugi rejestr niczego o pierwszym nie rozstrzyga.

Samo to streszczenie niczego nie rozstrzyga. Pełna definicja jest w [indeksie bramki](gate/README.md#polski) i w sekcji 4 manuskryptu, razem z 19 polami i warunkami kompletnego wpisu. Kompletny wpis nazywa hashe artefaktu i planu, mianownik, recenzentki i ich atestacje, werdykty i dowody per atak, rozstrzygnięcia, pokrycie, pola aneksu i uchylenia oraz kotwicę zewnętrzną. PASS opiera się na samym kanonie, przeczytanym w całości przed planem. Twierdzenie o PASS z samego tego streszczenia daje BLOCKED.

Reguła czytania werdyktów jest krótka: z pliku [`MANIFEST.sha256`](MANIFEST.sha256) weź hash manuskryptu i w rejestrze znajdź kompletny wpis, w znaczeniu pełnej definicji, o dokładnie tym hashu. Tylko taki wpis, razem z kotwicą, traktuj jako werdykt o tej wersji. Każdy inny wpis jest historią innych wersji. Hasha manuskryptu tu nie drukujemy. Naprawa zmienia pliki, a hash zmienia się razem z nimi, więc naprawiona wersja wymaga świeżych ataków na nowy hash. Recenzentki z naszego zapisu bramki patrzyły przez soczewki jednego modelu. Daje to niezależność transkryptu, ale nie modelu. Ich zgodność liczymy jako jedną linię dowodów.

Wstrzymanie podane dla tej wersji pakietu ma dwa warunki. Późniejszy depozyt, zgłoszenie, publikacja albo promocja wymaga zatwierdzenia przez Paulinę dokładnego tekstu i zakresu oraz niezależnego PASS bramki, w znaczeniu pełnej definicji, dla każdego dokładnego hasha. Jedyny wyjątek to uchylenie bramki przez samą Paulinę, jawne i dla dokładnego nazwanego zakresu, z jej dokładnymi słowami zapisanymi. Wstrzymanie to nasza decyzja redakcyjna, a nie werdykt rejestru. Rozumowanie wyjaśniamy w sekcji 4 i sekcji 8 artykułu.

**Jak czytać ten pakiet:** artykuł, oba README, indeksy, [`CITATION.cff`](CITATION.cff) i [`LICENSE.md`](LICENSE.md#polski) podlegają temu samemu standardowi, a foldery `research/` i `gate/` zawierają datowane zapisy historyczne. Zostawiamy je, a porażki widać także w nich. Przy sprzeczności z artykułem o twierdzeniach C1 do C12 rozstrzyga sekcja 8 i tylko o nich. Przy tej regule dokładamy ostrzeżenie: daty zamrożenia rejestru i jego hasha brakuje, więc czytelniczka nie sprawdzi, czy rejestr powstał przed prozą. Propozycje z sekcji 5 i twierdzenia powierzchni pakietu są poza tym rejestrem. Do twierdzenia cytuj artykuł, nie zapis historyczny.

## Gdzie szukać dowodów

To README skróciłyśmy celowo. Liczby znajdziesz w manuskrypcie, z mianownikami, granicami i odmowami tam, gdzie zapis je ma. Część liczb nie ma tam zapisanego mianownika ani jednostki, a manuskrypt nazywa tę lukę przy samej liczbie. Podsumowanie wyprzedzające własny artykuł jest porażką badaną w artykule. Ta sekcja wskazuje miejsca z dowodami i po drodze powtarza kilka statusów oraz liczb z lektury.

Pytaniem o personę, czyli etykietę roli nadawaną modelowi, zajmuje się sekcja 2 pliku [`paper/manuscript-pl.md`](paper/manuscript-pl.md). U zespołu Basila niezawodny zysk pozostał niewykryty, a ich test sąsiaduje z węższym pytaniem o sam tytuł roli. Pytania były trudne i faktyczne, a etykieta była rozbudowaną etykietą dziedzinową, a nie samym tytułem roli.

Principled Personas twierdzą w abstrakcie o pozytywnych albo nieistotnych statystycznie zmianach wyników. Nasza lektura tej pracy jest sporna, więc ten kierunek traktujemy tylko jako twierdzenie z abstraktu, bez mianownika dla niego w zapisie, który czytałyśmy. Tytuł i abstrakt PRISM twierdzą, że persony eksperckie poprawiają dostosowanie modelu do instrukcji i norm, czyli alignment, a szkodzą trafności odpowiedzi. Zysk dostosowania jest zyskiem z sąsiedniego testu, przy tak samo słabym zapisie. Twierdzenie o szkodzie dla trafności ma inny status niż niewykrycie niezawodnego zysku u zespołu Basila. Każdy zapis oceniamy według tego samego wymogu, bo pokazanie jednej strony przechyliłoby lekturę. Zakres i granice lektury każdego badania podaje sekcja 2.

Własny zapis lektury wymaga tej samej ostrożności: z pracy zespołu Hu bierzemy tylko kierunek, na podstawie tytułu i abstraktu. Z pracy zespołu Araujo bierzemy dwie liczby z abstraktu, 9 modeli i 27 zadań, przy spornym statusie lektury. Aneks A wylicza luki lektury: 4 z 7 cytowanych pozycji ma luki, razem sześć wystąpień luk, w tym nazwane wyżej przypadki Hu i Araujo, więc nikt nie powinien dodawać ich drugi raz. Pracę Kassisa czytały dwie czytelniczki w podziale, 2861 z 4216 linii i 1355 z 4216 linii, i żadna nie miała całego tekstu sama. O tym wszystkim rozstrzyga Aneks A.

Eksploracyjny pilotaż opisuje sekcja 3, razem z historią jego audytu. O statusie pilotażu rozstrzyga sekcja 8: twierdzenie C3 dla pakietu aktywacji i twierdzenie C4 dla metody wobec generycznej specyficzności. Sekcja 3 pokazuje wartości punktowe z ostrożnością i statusem każdej z nich, a żadnej z tych liczb w README nie powtarzamy.

Bramkę opisują sekcja 4 i Aneks A razem, propozycje spoza rejestru sekcja 5, a koszt z granicami sekcja 6 pliku [`paper/manuscript-pl.md`](paper/manuscript-pl.md). Ten mechanizm bramki i kosztu przedstawiamy jako projekt, nie jako mechanizm udowodniony. Jego koszt jest niezmierzony.

Oferty z rynku opisuje sekcja 2, z mianownikami i granicami, a liczb z tego zapisu w README nie powtarzamy, bo podsumowanie zgubiłoby warunki, w których je zebrałyśmy. Sekcja 7 zawiera przeszukanie nazwy oraz ten artykuł o sobie samym. O twierdzeniach C1 do C12 rozstrzyga rejestr z sekcji 8, przy otwartych decyzjach obok niego, a ostrzeżenie powtarzamy tutaj: daty zamrożenia rejestru i jego hasha brakuje, więc czytelniczka nie sprawdzi, czy rejestr powstał przed prozą.

Te pytania zostają bez odpowiedzi: czy nasza kolejność daje lepsze wyniki niż persona-first, najpierw etykieta persony, albo prose-first, najpierw pisanie; czy praca na materiale nazwanej osoby pozwala przejąć jej sposób oceny; i czy bramka wykrywa błędy, które bez niej przeszłyby dalej. Sekcja 8 podaje, co osłabiłoby pozostałe twierdzenia. C9 brakuje jeszcze progu. C10 brakuje warunku, przy którym poziom przegrywa. Koszt jest niezmierzony.

Późniejsze sprawdzenia noszą liczby razem z granicami. Ślepe osoby etykietujące z jednego modelu zgodziły się w 24 na 24 pary twierdzenia i fragmentu, a każda zgodziła się z etykietami autorskimi w 22 na 24 pary, przy nierozstrzygniętych G01 i G10 oraz bez ludzkiej rozjemczyni. Program oceniający dał 4 fałszywe alarmy wobec wspólnych etykiet osób etykietujących, przechodzi 143 z 143 testów jednostkowych, w tym 10 testów z rundy 11, 9 testów z rundy 12, 8 testów z rundy 14 i 5 testów z rundy 17, po naprawach z tych rund, przy skończonych listach napraw, więc następna forma naprawionej klasy nadal może przejść, i nadal oblewa 19 z 22 zapisanych sond atakujących, przy 3 z 22 przechodzących na nazwanych granicach S4, S5 i S16, a klasy 11 i 12 są granicami kontraktu, nie naprawami listą: fałszywe zdania poza listą claims są niewidoczne (S4), claim nie musi występować w odpowiedzi (S5), zakres jest deklaracją autorki wiersza (S16), a PASS znaczy, że wiersz jest wewnętrznie spójny, nie że źródło istnieje, więc spójnie sfabrykowane zdarzenie, wyjście i fragment nadal przechodzą, bo pochodzenie spoza wiersza nie jest sprawdzane. Kalibracja uderzyła w sufit przy 40 na 40 w czterech ramionach pierwszej puli i 40 na 40 w jedynym ramieniu uruchomionym na drugiej puli, a obie pule odrzucono do porównania. Istnieje szesnaście briefów testu prawdziwych badań i ślepa rubryka, każda nazwana osoba praktykująca ma artefakt pasujący do roli metody w briefie, 16 na 16, bez pokrycia mocnego twierdzenia klienta z briefu, a projekt zapieczętowanych dossier i ludzkich osób etykietujących istnieje ze scenariuszami minut: 2688 minut na pilot z kalibracją, przed adjudykacją i pracą nad dossier, oraz 13056 minut na ocenianie planowanego gridu przy 12 minutach na przydział, jako scenariusze planistyczne, nie zmierzony koszt, przy dossier na 0 na 16 i ludzkich osobach etykietujących na 0, więc test ten nie ma wyniku. Protokół porównania, wersja 12, podaje własną najmniejszą moc jako 0,0345 w 6 symulowanych komórkach decyzyjnych przy 120 zadaniach, z podłogą planistyczną 0,024 po zapasie 0,010, zaokrągloną w dół, a wersja 12 tej mocy nie podnosi. W wersji 12 autorka nigdy nie trzyma udziału nonce, udziały trzyma 3 holderów niezależnych od autorki i od siebie nawzajem, a wiedza o nonce przed pulą wymaga koluzji wszystkich 3 holderów z autorką, przy czym oświadczenia nie dowodzą braku nieformalnej koluzji. Każde odrzucenie narzędzia kończy przebieg od razu kanonicznym wstrzymaniem i bez końcowej odpowiedzi modelu przyjętej ani wydanej, a fakt odrzucenia dalej coś modelowi zdradza, bez miejsca, w którym tę wiedzę można by wydać w odpowiedzi. Twierdzenie C9 zostaje nierozstrzygnięte przy 0 dowodach kosztu. Historyczne rejestry bramki trzymają 4 etykiety PASS, ostatni PASS w każdym rejestrze cytuje dowód przy 0 z 9 ataków i żadnego PASS z nich nie twierdzimy. Sekcja 3, sekcja 4 i sekcja 6 manuskryptu niosą pełne brzmienie.

Sekcje 11 do 18 niosą późne sprawdzenia. Sekcja 11 uruchamia cztery
ramiona na gotowych publicznych zestawach przy równym retrievalu,
a research nie przekroczył tam najlepszego komparatora. Sekcja 12
kalibruje scorer i audytorów wobec gotowych ludzkich etykiet
z publicznych zbiorów, które nie są etykietami naszych odpowiedzi.
Sekcja 13 mówi, co zostaje: niezmierzona hipoteza kontroli,
konfirmacyjny przebieg kolejności i pilot bramki, z definicjami
ustalonymi, zanim którekolwiek zaistnieje. Sekcja 14 dodaje dwa
demonstratory z 2026-12-31: prototyp interceptora zmierzony tylko na
własnych 60 zadaniach z etykietami własnego autorstwa, z 11 na 30
fałszywych blokad, zablokowanymi 16 na 18 adwersarialnych prób
zwolnienia i zwolnionymi 2 na 18, przy pozostałych 6 z 24
adwersarialnych testów jako sprawdzeniach integralności,
dostępności i odporności, nie próbach zwolnienia, oraz przydział
oceniających CP-SAT udowodniony jako OPTIMAL dla swojego modelu,
rozstęp obciążenia 1 znak, przy którym metoda zachłanna jest
niedopuszczalna wobec limitu par. Sekcja 15 dodaje test held-out
tego prototypu i protokół kandydujący v13 dla projektu z sekcji 13,
nie dla projektu naprawy mocy z sekcji 9, który też nosił nazwę v13:
na 60 zadaniach held-out w angielskich i polskich parach szablonów
tej samej kategorii, a nie w tłumaczeniu, zapisanych jako napisane i
zahashowane przed klasyfikacją, przy nieopublikowanym JSON zadań i
nieopublikowanej zewnętrznej kotwicy czasu, obejść było 0 na 30
zadań requires, a fałszywych blokad 19 na 30 zadań internal, a
sfabrykowany receipt z każdym polem zrobionym tak, by przeszedł test
formy, zwolnił 18 na 30 zadań requires, więc test receiptu zostaje
testem formy. Zapis nie mówi, czy generator był autorką klasyfikatora,
czy kimś innym, i z 0 na 30 zadań w parach nie twierdzimy żadnej
granicy prawdziwego wskaźnika obejść. Kandydat v13 z sekcji 13
proponuje 312 kompletnych par, propozycję niezamrożoną, przy
dokładnej mocy wykrycia 0,8059 do 0,9844 przy sparowanej różnicy 10
punktów procentowych i prawdopodobieństwie łącznego PASS 0,4825 do
0,4894 przy dokładnie 10 punktach, zapisanym makespanie harmonogramu
99 godzin przy założeniach planistycznych z modelu z 4 sesjami
ramion i 2 sesjami audytorów tam, gdzie protokół ma 2 ramiona, i
każdej granicy liczbowej nadal będącej propozycją niezamrożoną, w
tym względnych limitów czasu i wywołań narzędzi 1,25. Sekcja 16 wnioskuje, że przewaga kolejności nie jest wykazana przy równym retrievalu w tej próbce, interceptor zostaje hipotezą, a nie produktem, koszt zostaje niezmierzony, a otwarta decyzja brzmi, czy zamrozić proponowane 312 par i osobny pilotaż bramki, czy zawęzić twierdzenie do wybranej normy. Sekcja 17 dodaje interceptor v2 na nowym zestawie walidacyjnym tego samego autorstwa z 60 zadań, obejść 0 na 30 i fałszywych blokad 5 na 30, przy rozpoznaniu angielskim 1 na 15 wobec polskiego 12 na 15 i sfabrykowanym receipcie nadal zwalniającym 13 na 30, oraz symulowany przydział v13 dla 312 zadań i 16 slotów oceniających, OPTIMAL przy rozstępie obciążenia 1 znak tam, gdzie najlepsza dopuszczalna losowana zachłanna sama daje 80, a zachłanna z lokalnym przeszukiwaniem osiągnęła 3 w obu scenariuszach wrażliwości, na długościach symulowanych, bez zewnętrznej kotwicy czasu dla zapisanej kolejności zamrożenia i bez walidacji osobnej autorki.  Sekcja 18 dodaje symulowany harmonogram oceniających v13 na syntetycznych oknach przy dedykowanej koordynatorce onboardingu, OPTIMAL przy 46,20 godziny wobec zachłannego 46,23 godziny, przy onboardingu 120 minut INFEASIBLE przy 1 koordynatorce, płatnym czasie oceniających 99,2 godziny i opcjach 10, 50 i 200 zł ograniczających koszt przyrostowy na dodatkową poprawną odpowiedź, a nie łączne płace etykietowania. Siatka interakcji 18 komórek na onboardingu 30, 60 i 120 minut, 1 albo 2 koordynatorkach oraz 2, 4 i 6 minutach na ocenę daje 15 OPTIMAL i 3 INFEASIBLE, przy jedynym niewykonalnym rogu 120 minut z 1 koordynatorką, a druga koordynatorka zmienia makespan o 0,00 godziny tam, gdzie 1 koordynatorka jest już wykonalna. Etykiet ludzkich naszych odpowiedzi we wszystkich
ośmiu sekcjach nadal jest 0.

Zapisy eksperymentów obok pakietu leżą w `q0-experiment/`, w tym `ready-set/`, `human-labels/`, `ortools/`, `interceptor/` i `v13/`, każdy z własnym README i SHA256SUMS. Te foldery są poza manifestem pakietu 58 plików.

## Pozycjonowanie wobec nazwanych sąsiadów

Źródła odczytane 2026-12-30, 8 z 8 nazw ze
źródeł pierwotnych, stron produktów albo arXiv. Osiem nazw
wybrała misja, nie losowanie, i to nie jest przegląd rynku.
Ta sekcja nie stawia twierdzenia o pierwszeństwie ani o wyższości. Luka znaczy
tylko tyle, że na odczytanej stronie tego elementu nie widać.
Brak na stronie produktowej to nie dowód braku w produkcie.

Research-first w tym artykule to kolejność pracy przed wnioskiem.
Najpierw nazwiska ludzi, którzy robią daną robotę. Potem lektura
tego, co zrobili, z błędami i ślepymi uliczkami. Wnioski na końcu.
Do tego liczby z mianownikami, osłabianie twierdzeń przy cienkim
dowodzie i wroga bramka na dokładny hash artefaktu, która potrafi
zablokować publikację. Czy ta kolejność poprawia wyniki, tego tu
nie przetestowałyśmy. Koszt też jest niezmierzony. I tyle.

Pięciu sąsiadów to produkty opisane na odczytanych stronach
wokół zbudowanego systemu albo jego CI.
LangSmith śledzi przebiegi agenta krok po kroku. Zamienia ślady
w zbiory danych. Ewaluuje przed wysyłką i na ruchu produkcyjnym (https://info.langchain.com/llm-observability,
odczyt 2026-12-30). Langfuse to otwartoźródłowa platforma do hostowania u siebie.
Ślady, wersjonowanie promptów, ewaluacja ruchu produkcyjnego
i eksperymentów na zbiorach
(https://langfuse.com/docs, odczyt 2026-12-30). Braintrust zapisuje każde wywołanie modelu, narzędzia i pobrania
jako span. Ocenia ruch na żywo. Padające ślady zamienia w zbiory
ewaluacyjne i testy regresji w CI
(https://www.braintrust.dev/learn/ai-observability/v0, odczyt
2026-12-30). Arize Phoenix śledzi agentów i oznacza ślady. Eksperymenty robi
na zbiorach zbudowanych ze śladów, lokalnie albo u siebie (https://arize.com/phoenix/, odczyt 2026-12-30). DeepEval to framework ewaluacji w stylu pytest. Metryki
halucynacji, wierności i trafności odpowiedzi ocenia na poziomie
spanów w CI (https://deepeval.com, odczyt 2026-12-30). Na żadnej z tych
pięciu stron nie widać nakazu, żeby przed szkicem nazwać
praktyków i przeczytać ich artefakty. Nie widać dyscypliny
mianowników w prozie. Nie widać bramki redakcyjnej blokującej
publikację dokładnych bajtów. Per nazwa, tylko to, co widać na
odczytanej stronie: LangSmith, ślady, zbiory, ewaluacja
i regresje, wszystkie nazwane na tej stronie. Langfuse, ślady,
wersjonowanie promptów i ewaluacja, w tym eksperymenty na
zbiorach, bez regresji nazwanej na tej stronie. Braintrust,
spany, ocenianie, zbiory ewaluacyjne i testy regresji w CI.
Arize Phoenix, ślady, oznaczanie, eksperymenty i zbiory
zbudowane ze śladów, bez regresji nazwanej na tej stronie.
DeepEval, metryki ewaluacji oceniane na poziomie spanów w CI,
syntetyczne przypadki testowe i regresje przed wysyłką, bez
produktu śladów ani zbiorów nazwanych na tej stronie. Żadnej z piątki nie przypisujemy tu kompletu, którego
odczytana strona nie pokazała. Ten artykuł nie przedstawia
własnego produktu śladów, zbiorów, ewaluacji ani regresji.

Trzej sąsiedzi pracują na proweniencji po generacji albo robią
przegląd pola. PaperTrail z CHI 2026 rozkłada odpowiedź modelu i dokumenty
źródłowe na twierdzenia i dowody. Mapuje je. Pokazuje twierdzenia
wsparte, niewsparte oraz pominięcia. W badaniu
w schemacie wewnątrz osób, na 26 badaczach, z lektury
abstraktu i początku pełnego tekstu, przy czym zapis lektury
nie przypisuje tej liczby do żadnego z tych miejsc, zaufanie
spadło,
a poleganie się nie zmieniło
(https://arxiv.org/abs/2602.21045v1, odczyt 2026-12-30). To wynik,
który trzeba przyjąć na klatę, nie omijać. ProvenanceGuard weryfikuje odpowiedzi agentów MCP wobec dowodów
właściwego źródła z przechwyconych śladów. Zwraca werdykty per
twierdzenie i decyzję dopuść albo zablokuj, na 281 śladach
medycznych, ta liczba odczytana z abstraktu odczytanej wersji
(https://arxiv.org/abs/2606.18037, odczyt 2026-12-30). From Agent Traces to Trust porządkuje proweniencję wykonania jako
typowany graf przebiegu agenta. Śledzenie dowodów to u autorów
rzut tego grafu na relacje wsparcia. Taksonomia ma sześć wymiarów
(https://arxiv.org/abs/2606.04990, odczyt 2026-12-30). Na żadnej z trzech odczytanych prac nie widać kolejności
lektury przed szkicem ani badania persony wobec lektury
nazwanych praktyków. Każda ma za to
coś, czego ten artykuł nie ma: badanie z ludźmi, blokujący
weryfikator ewaluowany na 281 śladach medycznych, ta liczba
z abstraktu, bez liczby
wyniku cytowanej w tej sekcji, i taksonomię szerszą niż nasz
słownik.

Pozycjonowanie, które udźwignie 8 z 8 odczytów, jest wąskie.
Na odczytanych stronach sąsiedzi są opisani na etapie
zbudowanego systemu albo wygenerowanej odpowiedzi.
Research-first, tak jak go tu definiujemy, stoi przed szkicem.
To ustawienie to nasza definicja, nie dowód, że sąsiad nie ma
wcześniejszej instrukcji poza odczytaną stroną, i nie
rozstrzygnięta przewaga. Czy ten wcześniejszy moment cokolwiek
zmienia, to otwarte pytanie tego artykułu. Kto napisze mocniej,
ten dopisuje dowód, którego nie ma.

## Mapa pakietu

Każdy plik pakietu ma poniżej link ze ścieżką i rolą, a w żadnej roli nie ma liczby merytorycznej. Artykuł, oba README, zapisy badań i bramki mają pary językowe, a trzy z czterech indeksów są dwujęzyczne wewnątrz plików. [`gate/README.pl.md`](gate/README.pl.md) jest polski. [`CITATION.cff`](CITATION.cff) i [`LICENSE.md`](LICENSE.md#polski) są dwujęzyczne wewnątrz plików. Logo, manifest i [`.gitattributes`](.gitattributes) nie mają wersji językowej, więc ich treść nie zależy od języka czytelniczki. Starsze pliki są poza pakietem i manifestem, bez roszczeń z naszej strony.

Pierwszeństwo ustalamy z góry, żeby o różnicy nie rozstrzygał gust: przy badaniach pierwszeństwo mają polskie oryginały przed parami angielskimi, przy bramce angielskie oryginały przed parami polskimi, a rejestry JSONL bramki przed polskimi tabelami. Para artykułu i para README nie mają wersji rozstrzygającej. Różnica w nich jest naszym błędem do naprawy, więc do czasu naprawy cytuj dokładny hash. Sam język nie daje pierwszeństwa żadnej połowie plików [`LICENSE.md`](LICENSE.md#polski), [`CITATION.cff`](CITATION.cff) i indeksów dwujęzycznych. Nie daje go też między [`gate/README.pl.md`](gate/README.pl.md) a indeksem bramki. Rejestry bramki nie wymieniają polskiej pary w pliku. Droga do ich tabel prowadzi przez indeks, a asymetria jest jawna.

Logo zostaje takie, jakie zrobiła Paulina, jego SVG zawiera osadzony JPEG o prawie białym tle, a ciemnego wariantu w pakiecie nie ma. Na ciemnym motywie może pokazać się jako jasny prostokąt.

- [`.gitattributes`](.gitattributes) - przypięcie końców linii LF
- [`README.md`](README.md) - wejście angielskie
- [`README.pl.md`](README.pl.md) - wejście polskie
- [`CITATION.cff`](CITATION.cff) - metadane cytowania
- [`LICENSE.md`](LICENSE.md) - wszystkie prawa zastrzeżone
- [`MANIFEST.sha256`](MANIFEST.sha256) - lista hashów
- [`assets/logo-antydizajn.svg`](assets/logo-antydizajn.svg) - logo ANTYDIZAJN
- [`paper/README.md`](paper/README.md) - indeks artykułu
- [`paper/manuscript.md`](paper/manuscript.md) - artykuł, angielski
- [`paper/manuscript-pl.md`](paper/manuscript-pl.md) - artykuł, polski
- [`research/README.md`](research/README.md) - indeks badań
- [`research/article-outline.md`](research/article-outline.md) - konspekt artykułu
- [`research/article-outline-en.md`](research/article-outline-en.md) - konspekt artykułu
- [`research/article-research-continuation.md`](research/article-research-continuation.md) - notatki kontynuacji
- [`research/article-research-continuation-en.md`](research/article-research-continuation-en.md) - notatki kontynuacji
- [`research/arxiv-list.md`](research/arxiv-list.md) - lista lektur
- [`research/arxiv-list-en.md`](research/arxiv-list-en.md) - lista lektur
- [`research/arxiv-reading-notes.md`](research/arxiv-reading-notes.md) - notatki z lektur
- [`research/arxiv-reading-notes-en.md`](research/arxiv-reading-notes-en.md) - notatki z lektur
- [`research/audit-gaps.md`](research/audit-gaps.md) - luki audytu
- [`research/audit-gaps-en.md`](research/audit-gaps-en.md) - luki audytu
- [`research/born-ramsey-audits.md`](research/born-ramsey-audits.md) - audyty born i Ramsey
- [`research/born-ramsey-audits-en.md`](research/born-ramsey-audits-en.md) - audyty born i Ramsey
- [`research/four-hour-writing-mission.md`](research/four-hour-writing-mission.md) - zapis misji
- [`research/four-hour-writing-mission-en.md`](research/four-hour-writing-mission-en.md) - zapis misji
- [`research/mission-final-report.md`](research/mission-final-report.md) - raport zamknięcia
- [`research/mission-final-report-en.md`](research/mission-final-report-en.md) - raport zamknięcia
- [`research/outline-gate-report.md`](research/outline-gate-report.md) - bramka konspektu
- [`research/outline-gate-report-en.md`](research/outline-gate-report-en.md) - bramka konspektu
- [`research/persona-first-market-sample.md`](research/persona-first-market-sample.md) - zapis ofert rynkowych
- [`research/persona-first-market-sample-en.md`](research/persona-first-market-sample-en.md) - zapis ofert rynkowych
- [`research/priming-audit.md`](research/priming-audit.md) - audyt pilotażu
- [`research/priming-audit-en.md`](research/priming-audit-en.md) - audyt pilotażu
- [`research/research-first-definition.md`](research/research-first-definition.md) - definicja research-first
- [`research/research-first-definition-en.md`](research/research-first-definition-en.md) - definicja research-first
- [`research/research-plan-and-claim-ledger.md`](research/research-plan-and-claim-ledger.md) - plan i rejestr twierdzeń
- [`research/research-plan-and-claim-ledger-en.md`](research/research-plan-and-claim-ledger-en.md) - plan i rejestr twierdzeń
- [`research/tranche-a-reading.md`](research/tranche-a-reading.md) - transza lektury A
- [`research/tranche-a-reading-en.md`](research/tranche-a-reading-en.md) - transza lektury A
- [`research/tranche-b-market-cost.md`](research/tranche-b-market-cost.md) - transza B, rynek i koszt
- [`research/tranche-b-market-cost-en.md`](research/tranche-b-market-cost-en.md) - transza B, rynek i koszt
- [`research/tranche-c-deepening.md`](research/tranche-c-deepening.md) - transza C, pogłębienie
- [`research/tranche-c-deepening-en.md`](research/tranche-c-deepening-en.md) - transza C, pogłębienie
- [`research/tranche-d-polish-deposit.md`](research/tranche-d-polish-deposit.md) - transza D, polski depozyt
- [`research/tranche-d-polish-deposit-en.md`](research/tranche-d-polish-deposit-en.md) - transza D, polski depozyt
- [`gate/README.md`](gate/README.md) - indeks bramki
- [`gate/README.pl.md`](gate/README.pl.md) - indeks bramki, polski
- [`gate/manuscript-attack-plan-round22.md`](gate/manuscript-attack-plan-round22.md) - plan ataku
- [`gate/manuscript-attack-plan-round22-pl.md`](gate/manuscript-attack-plan-round22-pl.md) - plan ataku
- [`gate/manuscript-gate-ledger.jsonl`](gate/manuscript-gate-ledger.jsonl) - rejestr bramki, maszynowy
- [`gate/manuscript-gate-ledger-pl.md`](gate/manuscript-gate-ledger-pl.md) - rejestr bramki, tabela polska
- [`gate/manuscript-pl-attack-plan-round1.md`](gate/manuscript-pl-attack-plan-round1.md) - plan ataku polskiego
- [`gate/manuscript-pl-attack-plan-round1-pl.md`](gate/manuscript-pl-attack-plan-round1-pl.md) - plan ataku polskiego
- [`gate/manuscript-pl-attack-plan-round3.md`](gate/manuscript-pl-attack-plan-round3.md) - plan ataku polskiego
- [`gate/manuscript-pl-attack-plan-round3-pl.md`](gate/manuscript-pl-attack-plan-round3-pl.md) - plan ataku polskiego
- [`gate/manuscript-pl-gate-ledger.jsonl`](gate/manuscript-pl-gate-ledger.jsonl) - rejestr bramki polskiego, maszynowy
- [`gate/manuscript-pl-gate-ledger-pl.md`](gate/manuscript-pl-gate-ledger-pl.md) - rejestr bramki polskiego, tabela polska
- [`gate/outline-gate-ledger.jsonl`](gate/outline-gate-ledger.jsonl) - rejestr konspektu, maszynowy
- [`gate/outline-gate-ledger-pl.md`](gate/outline-gate-ledger-pl.md) - rejestr konspektu, tabela polska

Przed pójściem linkami z zapisów historycznych jedno ostrzeżenie: zapisy rynku wymieniają osoby sprzedające i linkują do ich ofert, a klikając, przejdziesz do krytykowanych ofert. Nazwy i ceny z tamtych stron są twierdzeniami z czasu ich lektury. Artykuł nie wymienia w tekście żadnej osoby sprzedającej, a intencje osób sprzedających pozostają poza każdym naszym twierdzeniem.

## Autorstwo i wkłady

Współautorkami artykułu jesteśmy obie: Paulina Janowska i Gniewka. Paulina ustaliła autorstwo 2026-12-29 słowami „Paulina i Gniewka razem”. Decyzja obejmuje sam artykuł. Żadna cytowana decyzja nie rozszerza wspólnego autorstwa na każdy plik pakietu.

Gniewka jest agentką AI i współautorką artykułu. Ujawnienie obejmuje artykuł, oba README, indeksy, [`LICENSE.md`](LICENSE.md#polski) i metadane [`CITATION.cff`](CITATION.cff). Pojedynczym plikom badań i bramki może go brakować w pliku, a bezpośredni link może ominąć każdy indeks. Ciszy w jednym zapisie nie czytaj jako autorstwa wyłącznie ludzkiego.

Paulina jest artystką i researcherką ANTYDIZAJN z Poznania, publikującą na GitHubie jako `antydizajn`. Gniewka jest jej współautorką AI przy tym artykule, bez stabilnego publicznego identyfikatora w pakiecie. Sama nazwa może oznaczać inną agentkę.

Hermes to druga, osobno działająca instancja agentki, a zaimek żeński odnosi się do tej instancji, nie do nazwy Hermes. Jej zapisany wkład to 13 nowych punktów. Z tych 13 punktów 2 z 13 dotyczą tego artykułu. Kolejne 2 z 13 dotyczą misji i bramki. Dalsze 3 z 13 są poza artykułem. Pozostałe 6 z 13 to testy konsumenta, bez treści merytorycznej w tej części. Sesja, która podała te punkty, działała na modelu deepseek-v4.1-flash:free. Nie działała na modelu nemotron nazwanym w konfiguracji. Cytuj proweniencję sesji. Konfigurację zostaw na boku. Subagentki zbiorczo wniosły recenzje, ataki i zapisy. Przypisanie wkładów do pojedynczych plików historycznych pozostaje niepełne, a zbiorcze nazywanie nie jest spisem. Żadna cytowana decyzja nie nadaje Hermesowi ani subagentkom autorstwa artykułu, a ich praca należy do wkładów i zapisów historycznych w tym pakiecie.

Cytując nas, podaj tytuł i obie nazwy, a gdy wersja ma znaczenie, dodaj dokładny hash manuskryptu z pliku [`MANIFEST.sha256`](MANIFEST.sha256). Zapis cytowania niesie wersję 2026-12-31 i tę datę dla tej wersji roboczej plików, nie jako datę publikacji. Eksportowane cytowanie może zgubić wersję i datę razem z polami alias i notes, a roku publikacji, hasha, DOI ani adresu nie zawiera. Eksport może zgubić pola alias i notes, a wraz z nimi ujawnienie AI Gniewki, które zawierają niniejsze README i sam [`CITATION.cff`](CITATION.cff). Sam eksport jest niepełny do cytowania dokładnej wersji.

## Licencja

Wszystkie prawa do plików pakietu z mapy powyżej są zastrzeżone. Dokładny zakres podaje [`LICENSE.md`](LICENSE.md#polski), a otwartej licencji na te pliki nie udzielamy. Poza zastrzeżeniem są dwa wyjątki: skopiowanie samego [`.gitattributes`](.gitattributes) oraz skopiowanie samego [`MANIFEST.sha256`](MANIFEST.sha256) do weryfikacji albo cytowania hashów. Wyjątki dotyczą tylko tych dwóch plików. Pliki starsze od pakietu są poza zastrzeżeniem. Roszczeń do nich nie zgłaszamy.

Bez pytania można przeczytać artykuł, przetestować pomysł, skopiować sam plik wyjątku i cytować w zakresie dozwolonym prawem. Na tym kończy się zgoda bez pytania, a materiał osób trzecich jest poza zastrzeżeniem także w plikach mieszanych, gdzie objęty jest tylko nasz materiał. Cytowane dzieła, nazwy, fakty i linki zachowują własny status, niezależnie od zastrzeżenia na nasz materiał.

Kopiowanie albo adaptowanie innego pliku pakietu wymaga uprzedniej pisemnej zgody Pauliny Janowskiej, przez nazwę `antydizajn` na GitHubie. Przy artykule jej odpowiedź zapisuje obie autorki, dokładny zakres, pliki i hashe, datę oraz zgodę albo odmowę Gniewki. Przy zapisach, indeksach, metadanych i logo zgody udziela albo odmawia Paulina. Inna osoba z prawami, jeśli istnieje, też musi zgodzić się pisemnie. Odpowiedź niepełna jest zgodą niepełną. Milczenie zgodą nie jest. Pisemne odwołanie kończy zgodę na przyszłe użycie.

## Weryfikacja pakietu

Weryfikacja jest na końcu, po artykule, celowo. Pakiet ma razem 59 plików, a [`MANIFEST.sha256`](MANIFEST.sha256) wymienia pozostałe 58 z hashami. Skrypt bash przy błędzie zatrzymuje się: nieudana kontrola drukuje FAILED i kończy się kodem niezerowym, a 58 OK drukuje się dopiero po przejściu wszystkich kontroli. Skrypt PowerShell jest napisany według tej samej reguły. W bashu linie OK idą na wyjście standardowe, a FAILED na wyjście błędów. Skrypt PowerShell poniżej publikujemy bez zapisanego uruchomienia przez autorki, więc zachowanie strumieni jest odczytem kodu, nie zaobserwowanym wynikiem. Czytaj kod wyjścia razem z liniami FAILED, bo sam kod przyczyny porażki nie nazywa. Sama porażka hasha przyczyny nie wskazuje: końce CRLF, zmieniona treść albo brakujący plik dadzą ten sam ślad. Plik [`.gitattributes`](.gitattributes) przypina w Gicie końce LF właśnie dlatego.

W tym repozytorium pliki pakietu i `q0-experiment/` leżą obok siebie w korzeniu repozytorium i tam też leży [`MANIFEST.sha256`](MANIFEST.sha256). Uruchomienie skryptu w korzeniu repozytorium włączy więc foldery eksperymentów jako dodatkowe wpisy i padnie, a taka porażka sama zmiany plików nie dowodzi. Żeby zweryfikować, skopiuj 58 ścieżek z manifestu i sam manifest do pustego folderu, zachowując ścieżki względne, i uruchom skrypt w tym drzewie samego pakietu.

Na GNU/Linuxie i macOS skrypt bash sprawdza format manifestu i typy wpisów przed hashowaniem, więc końce CRLF, znacznik kolejności bajtów, duplikaty, ścieżki wychodzące poza pakiet i ścieżki ze znakiem wieloznacznym, linki, fifo, gniazda i urządzenia odpadają przed podsumowaniem. Twarde linki, pliki wykonywalne, puste katalogi oraz pliki dodatkowe i brakujące odpadają tam też. Katalog `.git` w korzeniu pakietu jako link albo zwykły plik też odpada, a kontrole drzewa powtarzają się po hashowaniu, zanim pojawi się podsumowanie. Skrypt przy przeglądaniu drzewa pomija zwykły katalog `.git` w korzeniu pakietu. Używa `sha256sum`, gdy jest, a inaczej `shasum -a 256`.

<details>
<summary>Skrypt weryfikacji bash</summary>

```bash
set -o pipefail
fail() { printf 'FAILED %s\n' "$1" >&2; exit 1; }
[ -f MANIFEST.sha256 ] && [ ! -L MANIFEST.sha256 ] \
  || fail "MANIFEST.sha256 is missing or not a regular file"
if [ -e .git ] || [ -L .git ]; then
  [ -d .git ] && [ ! -L .git ] \
    || fail "root .git exists but is not a plain directory"
fi
[ -n "$(tail -c 1 MANIFEST.sha256)" ] \
  && fail "MANIFEST.sha256 has no final newline"
awk '
  {
    p = substr($0, 67)
    if (length($0) < 67 || substr($0, 65, 2) != "  " \
        || substr($0, 1, 64) !~ /^[0-9a-f]+$/ \
        || p !~ /^[A-Za-z0-9._\/-]+$/ \
        || p ~ /^\// || p ~ /^\.\// || p ~ /\/\// \
        || p ~ /(^|\/)\.\.(\/|$)/ || p == "MANIFEST.sha256") exit 1
    if (seen[p]++ || seenfold[tolower(p)]++) exit 1
  }
  END { if (NR != 58) exit 1 }
' MANIFEST.sha256 || fail "MANIFEST.sha256 format, count or duplicates"
check_tree() {
  bad=$(find . -path ./.git -prune -o ! -type d ! -type f -print) \
    || fail "find failed while checking entry types"
  [ -z "$bad" ] || fail "non-regular entries: $bad"
  hard=$(find . -path ./.git -prune -o -type f -links +1 -print) \
    || fail "find failed while checking hard links"
  [ -z "$hard" ] || fail "hard-linked files: $hard"
  exe=$(find . -path ./.git -prune -o -type f \
    \( -perm -u=x -o -perm -g=x -o -perm -o=x \) -print) \
    || fail "find failed while checking executable bits"
  [ -z "$exe" ] || fail "executable files: $exe"
  empty=$(find . -path ./.git -prune -o -type d -empty -print) \
    || fail "find failed while checking empty directories"
  [ -z "$empty" ] || fail "empty directories: $empty"
  found=$(find . -path ./.git -prune -o -type f -print \
    | sed 's#^./##' | LC_ALL=C sort) \
    || fail "find failed while listing files"
  printf '%s\n' "$found" | grep -qvE '^[A-Za-z0-9._/-]+$' \
    && fail "file path outside the allowed character set"
  listed=$({ cut -c67- MANIFEST.sha256; echo MANIFEST.sha256; } \
    | LC_ALL=C sort) || fail "could not read the manifest list"
  if [ "$found" != "$listed" ]; then
    diff -u <(printf '%s\n' "$listed") <(printf '%s\n' "$found") >&2
    fail "file list differs from the manifest list"
  fi
}
check_tree
if command -v sha256sum >/dev/null 2>&1; then tool=sha256sum
elif command -v shasum >/dev/null 2>&1; then tool=shasum
else fail "neither sha256sum nor shasum is available"; fi
ok=0; failed=0
while IFS= read -r line; do
  want=${line%%  *}; path=${line#*  }
  if [ ! -f "$path" ] || [ -L "$path" ] || [ ! -r "$path" ]; then
    printf 'FAILED %s\n' "$path" >&2; failed=$((failed + 1)); continue
  fi
  if [ "$tool" = sha256sum ]; then out=$(sha256sum -- "$path")
  else out=$(shasum -a 256 -- "$path"); fi
  if [ $? -ne 0 ]; then
    printf 'FAILED %s\n' "$path" >&2; failed=$((failed + 1)); continue
  fi
  got=${out%% *}
  if [ "$got" = "$want" ]; then
    printf '%s OK\n' "$path"; ok=$((ok + 1))
  else
    printf 'FAILED %s\n' "$path" >&2; failed=$((failed + 1))
  fi
done < MANIFEST.sha256
check_tree
[ "$failed" -eq 0 ] && [ "$ok" -eq 58 ] \
  || fail "hash check ended with $ok OK and $failed FAILED"
printf '58 OK\n'
```

</details>

Czysty przebieg bash dowodzi wąskiej rzeczy: pliki zwykłe poza zwykłym katalogiem `.git` w korzeniu pakietu zgadzają się z manifestem, a żaden nie jest linkiem, fifo, gniazdem, urządzeniem, twardym linkiem ani plikiem wykonywalnym. Żaden katalog w zakresie nie jest pusty, a hashe 58 plików zgadzają się z podanymi wartościami. Treść katalogu `.git` w korzeniu pakietu, atrybuty rozszerzone, listy dostępu, właściciele i znaczniki czasu są poza zakresem. Uruchamiaj na kopii, której nikt w trakcie nie zmienia. Plik podmieniony i przywrócony w trakcie przebiegu jest niewidoczny, a plik z wpisem manifestu mogą zmienić się razem. Przebieg dowodzi tylko zgodności z manifestem.

Na Windows skrypt PowerShell jest napisany tak, by wymagać PowerShella 7.2 albo nowszego i zatrzymywać się linią FAILED poniżej tego progu, a tego warunku w kodzie autorki nie uruchomiły.

Według zapisu kodu kolejność jest ta sama co w bashu, kontrole drzewa powtarzają się po hashowaniu, a format manifestu, punkty reparse, czyli dowiązania systemu plików, twarde linki, alternatywne strumienie danych, puste katalogi i porównanie list z wielkością liter odpadają przed podsumowaniem. Każda porażka najpierw drukuje FAILED, potem rzuca błąd z tym samym prefiksem, a surowe błędy wejścia i wyjścia idą tą samą drogą. Strumienie sprawdza na plikach, katalogach w zakresie i korzeniu pakietu. Przełącznik `-Force` ma znaczenie, bo pliki Hidden i System bez niego są niewidoczne. Skrypt pomija przy przeglądaniu tylko zwykły katalog `.git` w korzeniu pakietu i nigdy do niego nie wchodzi, więc jego treść przebiegu nie wywali. Zagnieżdżony `.git` po cichu nie znika: z plikami odpada na liście, pusty na kontroli pustych katalogów, jako link na typach wpisów. Hashowanie używa `-LiteralPath`, więc znaki wieloznaczne go nie przekierują.

<details>
<summary>Skrypt weryfikacji PowerShell, nieuruchomiony przez autorki</summary>

```powershell
$ErrorActionPreference = 'Stop'
function Fail([string]$Message) {
  Write-Host "FAILED $Message"
  throw "FAILED $Message"
}
if ($PSVersionTable.PSVersion -lt [version]'7.2') {
  Fail 'PowerShell 7.2 or newer is required'
}
$root = (Get-Location).Path
$prefix = $root.TrimEnd('\') + '\'
$manifestPath = Join-Path $root 'MANIFEST.sha256'
if (-not (Test-Path -LiteralPath $manifestPath -PathType Leaf)) {
  Fail 'MANIFEST.sha256 is missing or not a regular file'
}
try {
  $manifestItem = Get-Item -LiteralPath $manifestPath -Force `
    -ErrorAction Stop
} catch { Fail "reading MANIFEST.sha256 failed: $($_.Exception.Message)" }
if ($manifestItem.Attributes -band [IO.FileAttributes]::ReparsePoint) {
  Fail 'MANIFEST.sha256 is a reparse point'
}
$gitPath = Join-Path $root '.git'
if (Test-Path -LiteralPath $gitPath) {
  try {
    $gitItem = Get-Item -LiteralPath $gitPath -Force -ErrorAction Stop
  } catch { Fail "reading root .git failed: $($_.Exception.Message)" }
  if (-not $gitItem.PSIsContainer -or
      ($gitItem.Attributes -band [IO.FileAttributes]::ReparsePoint)) {
    Fail 'root .git exists but is not a plain directory'
  }
}
try {
  $bytes = [IO.File]::ReadAllBytes($manifestPath)
} catch { Fail "reading MANIFEST.sha256 bytes failed: $($_.Exception.Message)" }
if ($bytes.Length -eq 0 -or $bytes[-1] -ne 10) {
  Fail 'MANIFEST.sha256 has no final newline'
}
$text = [Text.Encoding]::UTF8.GetString($bytes)
$lines = $text -split "`n"
if ($lines.Count -ne 59 -or $lines[58] -ne '') {
  Fail 'MANIFEST.sha256 must hold exactly 58 lines'
}
$entries = @()
$seen = [Collections.Generic.HashSet[string]]::new(
  [StringComparer]::Ordinal)
$seenFold = [Collections.Generic.HashSet[string]]::new(
  [StringComparer]::OrdinalIgnoreCase)
foreach ($line in $lines[0..57]) {
  if ($line -cnotmatch '^[0-9a-f]{64}  [A-Za-z0-9._/-]+$') {
    Fail 'MANIFEST.sha256 format'
  }
  $hash = $line.Substring(0, 64); $path = $line.Substring(66)
  if ($path.StartsWith('/') -or $path.StartsWith('./') -or
      $path.Contains('//') -or $path -match '(^|/)\.\.(/|$)' -or
      $path -ceq 'MANIFEST.sha256') { Fail 'MANIFEST.sha256 path' }
  if (-not $seen.Add($path) -or -not $seenFold.Add($path)) {
    Fail 'MANIFEST.sha256 duplicates'
  }
  $entries += [pscustomobject]@{ Hash = $hash; Path = $path }
}
function Check-Tree {
$items = [Collections.Generic.List[object]]::new()
$childCounts = [Collections.Generic.Dictionary[string,int]]::new(
  [StringComparer]::Ordinal)
$stack = [Collections.Generic.Stack[string]]::new()
$stack.Push($root)
while ($stack.Count -gt 0) {
  $dir = $stack.Pop()
  try {
    $children = @(Get-ChildItem -LiteralPath $dir -Force `
      -ErrorAction Stop)
  } catch { Fail "listing the package failed: $($_.Exception.Message)" }
  if ($dir -cne $root) { $childCounts[$dir] = $children.Count }
  foreach ($child in $children) {
    $rel = $child.FullName.Substring($prefix.Length) -replace '\\', '/'
    if ($rel -ceq '.git') { continue }
    $items.Add([pscustomobject]@{ Rel = $rel; Item = $child })
    if ($child.PSIsContainer -and
        -not ($child.Attributes -band
          [IO.FileAttributes]::ReparsePoint)) {
      $stack.Push($child.FullName)
    }
  }
}
try {
  $rootStreams = @(Get-Item -LiteralPath $root -Stream * `
    -ErrorAction Stop | Where-Object { $_.Stream -cne ':$DATA' })
} catch { Fail "reading root streams failed: $($_.Exception.Message)" }
if ($rootStreams.Count -gt 0) {
  Fail 'alternate data stream on the package root'
}
foreach ($entry in $items) {
  if ($entry.Rel -cnotmatch '^[A-Za-z0-9._/-]+$') {
    Fail "path outside the allowed character set: $($entry.Rel)"
  }
  if ($entry.Item.Attributes -band [IO.FileAttributes]::ReparsePoint) {
    Fail "reparse entry: $($entry.Rel)"
  }
  if (-not $entry.Item.PSIsContainer -and
      $entry.Item.LinkType -eq 'HardLink') {
    Fail "hard-linked file: $($entry.Rel)"
  }
  try {
    $streams = @(Get-Item -LiteralPath $entry.Item.FullName `
      -Stream * -ErrorAction Stop |
      Where-Object { $_.Stream -cne ':$DATA' })
  } catch { Fail "reading streams failed: $($entry.Rel)" }
  if ($streams.Count -gt 0) {
    Fail "alternate data stream on: $($entry.Rel)"
  }
}
foreach ($entry in $items | Where-Object { $_.Item.PSIsContainer }) {
  if ($childCounts[$entry.Item.FullName] -eq 0) {
    Fail "empty directory: $($entry.Rel)"
  }
}
$found = [Collections.Generic.HashSet[string]]::new(
  [StringComparer]::Ordinal)
$foundFold = [Collections.Generic.HashSet[string]]::new(
  [StringComparer]::OrdinalIgnoreCase)
foreach ($entry in $items | Where-Object {
    -not $_.Item.PSIsContainer }) {
  if (-not $found.Add($entry.Rel) -or
      -not $foundFold.Add($entry.Rel)) {
    Fail "duplicate or case-colliding path: $($entry.Rel)"
  }
}
$listed = [Collections.Generic.HashSet[string]]::new(
  [StringComparer]::Ordinal)
foreach ($entry in $entries) { [void]$listed.Add($entry.Path) }
[void]$listed.Add('MANIFEST.sha256')
if (-not $found.SetEquals($listed)) {
  foreach ($path in $listed) {
    if (-not $found.Contains($path)) {
      Write-Host "FAILED missing or case-different: $path"
    }
  }
  foreach ($path in $found) {
    if (-not $listed.Contains($path)) {
      Write-Host "FAILED extra or case-different: $path"
    }
  }
  Fail 'file list differs from the manifest list'
}
}
Check-Tree
$ok = 0; $failed = 0
foreach ($entry in $entries) {
  $full = Join-Path $root ($entry.Path -replace '/', '\')
  try {
    if (-not (Test-Path -LiteralPath $full -PathType Leaf)) {
      throw 'not a regular file'
    }
    $item = Get-Item -LiteralPath $full -Force -ErrorAction Stop
    if ($item.Attributes -band [IO.FileAttributes]::ReparsePoint) {
      throw 'reparse point'
    }
    $actual = (Get-FileHash -LiteralPath $full -Algorithm SHA256 `
      -ErrorAction Stop).Hash.ToLowerInvariant()
  } catch {
    Write-Host "FAILED $($entry.Path)"; $failed++; continue
  }
  if ($actual -ceq $entry.Hash) {
    Write-Host "$($entry.Path) OK"; $ok++
  } else {
    Write-Host "FAILED $($entry.Path)"; $failed++
  }
}
Check-Tree
if ($failed -ne 0 -or $ok -ne 58) {
  Fail "hash check ended with $ok OK and $failed FAILED"
}
Write-Host '58 OK'
```

</details>

Wynik windowsowy czytaj tak wąsko jak uniksowy, bez dokładania mu szerszego zakresu. Obejmuje pliki zwykłe poza zwykłym katalogiem `.git` w korzeniu pakietu, ich listę i hashe, punkty reparse, twarde linki i alternatywne strumienie w zakresie. Treść katalogu `.git` w korzeniu pakietu, listy dostępu, właściciele i znaczniki czasu są poza zakresem, a plików w drzewie nikt nie może zmieniać w trakcie przebiegu. Zapisany zakres wiąże się z progiem PowerShella 7.2 w kodzie, nie z zaobserwowanym uruchomieniem na Windows. Nazwane potoki są poza przestrzenią nazw Windows, więc droga ta nic o nich nie mówi. Granice są jawne i więcej nie sugerujemy, niż skrypt naprawdę sprawdza.
