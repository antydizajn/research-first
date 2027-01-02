# Standardy zawodowe badań eksperymentalnych LLM a Q0 v13

Data: 2027-01-02. Autorki zapisu: Paulina Janowska i Gniewka.
Status: notatka robocza do decyzji o zamrożeniu. Niczego nie
zamraża, nie rejestruje i nie tworzy twierdzenia o skuteczności.
Podstawa lokalna: `q0-experiment/v13/PROTOCOL-v13-PL.md`
(zewnętrzny wobec tego pakietu depozytu, w repozytorium obok
pakietu, poza MANIFEST.sha256) oraz
`CURRENT-STANDARD-PL.md` z 2027-01-02. Q0 v13 jest tam kandydatem
niezamrożonym, bez danych konfirmacyjnych, z 312 proponowanymi
kompletnymi parami i 0 ludzkich etykiet własnych odpowiedzi poza 28 i 3 oznaczonymi ocenami testowymi wyłączonymi z eksportu i analizy.
Źródła zewnętrzne poniżej są pierwotne tam, gdzie oznaczono;
liczby z protokołu v13 są cytowane z jego mianownikami i granicami.

## Werdykt wprost

Q0 v13 jest już powyżej przeciętnej praktyki ewaluacji LLM w trzech
miejscach: jeden kontrast główny, moc liczona dokładną enumeracją
z tabelą wrażliwości oraz ślepe ocenianie z falsyfikatorem wycieku.
To nie jest mało. Większość porównań promptów nie ma żadnej z tych
rzeczy.

Słabość leży dokładnie tam, gdzie zawodowy standard gryzie
najmocniej i gdzie wewnętrzna dyscyplina nie zastąpi zewnętrznego
dowodu:

1. **Nie ma prerejestracji.** Checklista zamrożenia z hashem
   trzymanym poza folderem to zobowiązanie wewnętrzne. Nie ma
   niezależnego znacznika czasu, identyfikatora rejestracji ani DOI.
   `CURRENT-STANDARD-PL.md` mówi to samo o depozycie: tylko GitHub,
   bez depozytu zapisowego z DOI. Data wpisana w pliku jest
   deklaracją, nie dowodem czasu - protokół sam to przyznaje.
2. **Kappa Cohena nie pasuje do projektu przydziału.** Przy
   16 oceniających rotujących w parach, z capem 8 współocen na parę,
   nie istnieje jedna para oceniających, dla której kappa Cohena
   była zdefiniowana. Kappa policzona na zlepku różnych par jest
   liczbą o niejasnej populacji. Właściwym współczynnikiem głównym
   jest alfa Krippendorffa, nominalna, bo obsługuje dowolną liczbę
   oceniających i braki.
3. **Bramka 0,60 jest za niska i arbitralna.** U Krippendorffa
   0,667 to podłoga wniosków wstępnych, a 0,800 podłoga wniosków
   twardych. Bramka Q0 stoi poniżej podłogi wstępnej, a jej
   pochodzenie z konwencji Landisa i Kocha nie jest uzasadnieniem
   empirycznym. Przy binarnej poprawności i wysokiej prevalencji
   jednej klasy kappa dodatkowo karze zgodność samą strukturą
   marginesów, więc bramka może paść albo przejść z powodów
   niezwiązanych z jakością rubryki.
4. **Etykieta PASS jest heurystyką produktową i tak musi zostać
   nazywana wszędzie.** Protokół mówi to uczciwie: przy prawdziwym
   efekcie dokładnie 10 punktów procentowych prawdopodobieństwo
   PASS to około 0,49 przy n = 312, a moc 0,80 dotyczy wykrycia,
   nie PASS. Ryzyko nie jest w arytmetyce, tylko w cytowaniu:
   jedna liczba wyrwana z tej pary opisze projekt źle.
5. **Jeden przebieg na zadanie i ramię miesza efekt kolejności
   z szumem losowania modelu.** Estymanda jest wtedy efektem
   polityki jednoprzebiegowej. To jest obronione, jeśli tak się ją
   nazwie. Nie jest obronione jako efekt kolejności w ogóle.

Reszta tego pliku: co robi zawodowy standard, co z niego wynika
dla Q0 v13 i jaka decyzja musi zapaść przed zamrożeniem.

## 1. Prerejestracja OSF

Center for Open Science definiuje prerejestrację jako zapisanie
hipotez, metod i planu analizy przed przeprowadzeniem badania,
tak żeby testowanie hipotezy dało się odróżnić od jej generowania
na tych samych danych (COS, strona o otwartej nauce, cos.io).
Mechanizm jest prosty: plan dostaje znacznik czasu poza kontrolą
autorek, więc późniejsza zmiana jest widoczna jako zmiana, a nie
jako pierwotna intencja.

Zastosowanie do Q0 v13:

- Zamrożenie z sekcji 10 protokołu ma zostać złożone jako
  rejestracja OSF przed pierwszym przebiegiem konfirmacyjnym,
  z szablonem prerejestracji obejmującym hipotezę, projekt,
  plan próbkowania, zmienne i plan analizy. Sam protokół v13
  jako załącznik nie wystarczy, jeśli pola szablonu zostają
  puste: recenzentka ma móc porównać plan z raportem pole po polu.
- Rejestracja musi nazwać to, co protokół dziś zostawia jako
  propozycje niezamrożone: n, psi i p2 planistyczne, definicje
  zgodności z procedurą, próg wycieku ogołocenia, reguły braków,
  wiersz granicy kosztu z walutą i datą cennika, granice pilotażu
  bramki. Prerejestracja z otwartymi liczbami jest prerejestracją
  intencji, nie planu.
- Deklaracja wiedzy wstępnej jest obowiązkowa merytorycznie:
  Night4, Night9 i Night11 istnieją, są eksploracyjne i wpłynęły
  na projekt. Rejestracja, która udaje dziewiczy start, jest
  gorsza niż brak rejestracji, bo zamienia uczciwe tło
  eksploracyjne w ukryte. Wpisać wprost, które decyzje projektowe
  pochodzą z przebiegów eksploracyjnych.
- Pułapka praktyczna z 2027 roku: OSF wygasza projekty jako
  przestrzeń plików. Według pomocy OSF nowych projektów nie da
  się tworzyć od 16 listopada 2026, a istniejące projekty stają
  się tylko do odczytu 19 lutego 2027; rejestracje i preprinty
  działają dalej, a OSF nie będzie już repozytorium danych
  (help.osf.io, artykuł 725). Wniosek: OSF do rejestracji planu,
  osobne repozytorium z DOI do danych i kodu, powiązanie
  identyfikatorami. Planowanie projektu OSF jako domu danych
  w styczniu 2027 jest planowaniem na zamykaną usługę.
- Embargo rejestracji, jeśli użyte, ma datę końca przed
  raportowaniem wyników. Embargo bez daty publicznej odsłony
  przed analizą kasuje wartość dowodową znacznika czasu
  dla czytelniczki, choć formalnie istnieje.

Decyzja do zamrożenia: rejestracja OSF publiczna albo z embargo
o nazwanej dacie, złożona przed pierwszym przebiegiem, z numerem
rejestracji wpisanym do protokołu i manuskryptu. Bez tego słowo
konfirmacyjny jest deklaracją autorek, nie własnością zapisu.

## 2. CONSORT i SPIRIT, adaptacja, nie kostium

CONSORT 2025 to zaktualizowana wytyczna raportowania badań
randomizowanych (Hopewell i in., BMJ 2025, 388:e081123,
doi:10.1136/bmj-2024-081123). SPIRIT 2025 to odpowiednik dla
protokołów (Chan i in., BMJ 2025, 389:e081477,
doi:10.1136/bmj-2024-081477). Oba zestawy mają teraz sekcję
otwartej nauki na górze: rejestracja, dostęp do protokołu
i planu analizy statystycznej, udostępnianie danych, finansowanie
i konflikty. Rozszerzenia CONSORT-AI i SPIRIT-AI dla interwencji
z AI (Liu i in., Nature Medicine 2020, 26:1364-1374,
doi:10.1038/s41591-020-1034-x) dokładają 14 pozycji: wersja
algorytmu, dane wejściowe i ich kwalifikacja, integracja
w środowisku, interakcja człowiek-AI, analiza błędów, dostęp
do kodu i interwencji. Rozszerzenia AI budowano na CONSORT 2010,
więc łączenie ich z rdzeniem 2025 jest adaptacją autorek
i tak ma być nazwane, nie zgodnością z jednym dokumentem.

Q0 nie jest badaniem klinicznym. Kopiowanie pozycji o szkodach
dla pacjentek, zgodzie uczestniczek badania klinicznego czy
rejestrze badań klinicznych byłoby kostiumem. Adaptacja ma sens
tylko jako przekład mechanizmów błędu:

| Mechanizm w badaniu klinicznym | Odpowiednik w Q0 v13 | Stan w protokole |
|---|---|---|
| Uczestniczka i kwalifikacja | Zadanie z zamrożonej puli, kryteria włączenia do puli | Pula i hash nazwane, kryteria budowy puli do dopisania |
| Interwencja i komparator | Kolejność research-first wobec prose-first, teksty bajt w bajt poza kolejnością | Jest, z definicjami zgodności jako propozycją |
| Randomizacja i ukrycie przydziału | Losowanie zadań, rezerwy i kolejności ramion w parze; ziarno zobowiązane hashem przed losowaniem, ujawnione po | Kolejność losowana jest; zobowiązanie ziarna hashem dopisać, inaczej ziarno da się dobrać po wyniku |
| Zaślepienie | Model nie może być ślepy na instrukcję, bo instrukcja jest interwencją; ślepe są oceniające i, do zamknięcia analizy, analityczka | Oceniające tak; zaślepienie analizy nazwać wprost, z osobą trzymającą klucz poza autorkami wyniku |
| Wynik główny i drugorzędne | Binarna poprawność wobec gold; koszt, zgodność, wyciek jako drugorzędne i falsyfikatory | Jest, jedna etykieta decyzyjna |
| Liczebność i moc | 312 par, enumeracja dokładna, wrażliwość na psi | Jest, patrz sekcja o mocy |
| Przepływ uczestniczek | Diagram przepływu zadań: pula, wylosowane, rezerwa, ukończone pary, utracone per ramię, analizowane główne i per-protocol | Reguły braków są propozycją; diagramu przepływu nie ma i ma powstać w raporcie |
| Analiza według przydziału | Główna niezależnie od zgodności, per-protocol drugorzędna | Jest, poprawnie |
| Szkody | Koszt, opóźnienie, fałszywe blokady bramki, obciążenie oceniających | Koszt i bramka są; obciążenie oceniających policzone w minutach, bez granicy zatrzymania |
| Wersja protokołu i role | Identyfikator wersji z datą, role: koordynatorka, autorki gold, oceniające, adjudykatorki, trzymająca klucz | Role częściowo; identyfikator wersji i dziennik odstępstw są w checkliście |
| Finansowanie i konflikty | Kto płaci za tokeny i etykietowanie, czyja jest norma pod testem | Brak. Autorki normy oceniają własną normę; to konflikt intelektualny do nazwania, nie wstyd do ukrycia |

Dwie pozycje SPIRIT, których Q0 dziś nie ma, a zawodowy protokół
ma zawsze: monitorowanie i reguły zatrzymania oraz etyka pracy
ludzi. Oceniające to ludzie: zgoda, wynagrodzenie, prawo
wycofania, obciążenie 78 rekordów na osobę przy założeniu
4 minut na etykietę, czyli 312 minut na osobę przed adjudykacją.
To nie jest biurokracja kliniczna, to warunki, od których zależy,
czy 16 niezależnych oceniających w ogóle istnieje.

Decyzja do zamrożenia: wypełniona lista adaptacji CONSORT 2025
plus SPIRIT 2025 plus pozycje AI, z każdą pozycją oznaczoną jako
zastosowana, zaadaptowana z nazwą odpowiednika albo niezastosowana
z powodem. Lista ma być załącznikiem rejestracji, nie ozdobą
raportu końcowego.

## 3. Moc, SESOI i uczciwość etykiety

Lakens (Collabra: Psychology 2022, 8(1):33267,
doi:10.1525/collabra.33267) porządkuje uzasadnianie liczebności:
moc a priori jest jedną z dróg, obok ograniczeń zasobów, planowania
na precyzję przedziału i jawnego braku uzasadnienia; a wielkość
efektu do planowania ma pochodzić z najmniejszego efektu, który
jeszcze ma znaczenie, SESOI, albo z literatury skorygowanej
o błąd publikacyjny, nie z nadziei. Moc policzona po fakcie
z zaobserwowanego efektu nie dodaje nic ponad wartość p.

Q0 v13 robi większość tego dobrze: moc a priori, siatka scenariuszy
psi i p2, kontrola Monte Carlo 200000 prób na komórkę, pominięta
masa enumeracji nazwana, tańsza alternatywa 232 par nazwana
zakładem o psi co najwyżej 0,30. Trzy luki:

1. **10 punktów procentowych nie ma uzasadnienia SESOI.**
   Dlaczego efekt 9 punktów nie wart jest kosztu, a 10 wart?
   Odpowiedź musi łączyć się z granicą kosztu z sekcji 7
   protokołu: przy n = 312 i efekcie 10 punktów oczekiwane
   dodatkowe poprawne odpowiedzi to 31,2, więc granica kosztu
   na odpowiedź wyznacza łączny budżet przyrostowy. Bez tego
   połączenia 10 jest liczbą okrągłą, nie decyzją.
2. **Psi jest założeniem bez kotwicy.** Dyskordancja par zależy
   od zadań, modelu i rubryki; ludzkich etykiet własnych
   odpowiedzi jest 0 poza 28 i 3 oznaczonymi ocenami testowymi wyłączonymi z eksportu i analizy, więc żaden przebieg eksploracyjny nie
   szacuje psi dla tego pomiaru. Tabela wrażliwości ratuje
   uczciwość, ale zamrożenie 312 par jest zakładem, że psi nie
   przekroczy 0,40. Zawodowa alternatywa to pilotaż pomiarowy
   na osobnych zadaniach, który szacuje psi i zgodność
   oceniających przed rejestracją liczebności, albo jawny zapis,
   że zakład jest świadomy i NIEROZSTRZYGNIĘTE jest ceną.
3. **Precyzja obok mocy.** Przy n = 312 szerokość przedziału
   dla różnicy sparowanej jest wielkością, którą czytelniczka
   faktycznie dostanie. Raport ma pokazać oczekiwaną szerokość
   w scenariuszach psi, nie tylko prawdopodobieństwa stref.
   Inaczej projekt z mocą wykrycia może nadal dawać przedział
   zbyt szeroki, by rozstrzygnąć koszt.

I twarda granica językowa: PASS przy mocy około 0,49 dla efektu
równego SESOI nie jest wadą do naprawienia większą próbą, tylko
własnością reguły łącznej. Kto chce mocy PASS 0,80, musi nazwać
efekt planistyczny powyżej SESOI i uzasadnić go z zewnątrz,
nie z optymizmu. Protokół to mówi; manuskrypt i każdy opis
publiczny muszą mówić to samo, w tym samym zdaniu co PASS.

## 4. Ślepe oceniające

Hróbjartsson i in. (BMJ 2012, 344:e1119, doi:10.1136/bmj.e1119)
w przeglądzie 21 badań z oceną ślepą i nieślepą tego samego
binarnego wyniku znaleźli przeciętne zawyżenie ilorazu szans
o 36 procent przy ocenie nieślepej, przy medianie zgodności
oceniających 78 procent. Mała liczba przeklasyfikowanych
przypadków, mediana 3 procent na badanie, wystarczała. Przekład
na Q0 jest bezpośredni: poprawność wobec gold jest sądem
z pograniczem, a oceniająca znająca ramię ma powód, by graniczne
rozstrzygać zgodnie z normą autorek. Ogołocenie z cytatów, URL
i śladów narzędzi plus tasowanie i ślepe identyfikatory to
właściwa odpowiedź, a falsyfikator wycieku przez zgadywanie
ramienia jest powyżej standardu, bo mierzy zaślepienie zamiast
je deklarować.

Czego brakuje zawodowo:

- **Szkolenie i kalibracja na materiale spoza próby
  konfirmacyjnej**, z progiem kwalifikacji oceniającej przed
  dopuszczeniem do rekordów głównych. Dziś protokół ma
  doszkalanie dopiero po padniętej bramce zgodności, czyli
  po wydaniu pieniędzy na 1248 ocen.
- **Kontrola dryfu w trakcie oceniania**: zaślepione rekordy
  kalibracyjne wszyte w kolejność, liczone osobno, z regułą
  zatrzymania. Bez tego zmęczenie w 48-godzinnym oknie jest
  niewidzialne.
- **Konstrukt po ogołoceniu nazwany wprost.** Odpowiedź bez
  cytatów oceniana wobec gold mierzy poprawność treści, nie
  poparcie źródłami. Research-first może wygrywać poprawnością
  i przegrywać poparciem, albo odwrotnie. Estymanda ma to
  powiedzieć, bo norma research-first mówi o dowodzie przed
  twierdzeniem, a wynik główny dowodu nie widzi.
- **Niezależność imienna, nie kodowa.** Protokół sam zauważa,
  że 16 kodów nie dowodzi 16 osób. Rekrutacja, wykluczenie
  autorek zadań i gold oraz zakaz oceniania obu ramion tego
  samego zadania są w projekcie; zapis niezależności ma być
  artefaktem zamrożenia, nie obietnicą.

## 5. Krippendorff zamiast samej kappy

Hayes i Krippendorff (Communication Methods and Measures 2007,
1(1):77-89, doi:10.1080/19312450709336664) proponują alfę
Krippendorffa jako standardowy współczynnik rzetelności kodowania,
bo uogólnia wcześniejsze współczynniki na dowolną liczbę
kodujących, braki danych i różne skale. Krippendorff (Human
Communication Research 2004, 30(3):411-433,
doi:10.1111/j.1468-2958.2004.tb00738.x) stawia progi: alfa co
najmniej 0,800 dla wniosków twardych, 0,667 do 0,800 tylko dla
wniosków wstępnych, poniżej 0,667 danych nie należy używać
w tej formie. Sam autor nazywa te liczby konwencją, nie magią;
próg ma wynikać z kosztu błędnego wniosku i być ustalony przed
danymi.

Zastosowanie do Q0 v13 jest niekorzystne dla obecnego projektu
i trzeba to powiedzieć bez łagodzenia:

- Bramka kappa co najmniej 0,60 stoi poniżej podłogi wstępnej
  0,667. Kappa i alfa nie są tą samą liczbą, więc nie wolno ich
  utożsamiać, ale kierunek jest jasny: projekt dopuszcza pomiar,
  który standard kodowania nazwałby jeszcze nie wstępnym.
- Przy 16 rotujących oceniających alfa nominalna jest
  współczynnikiem głównym z konstrukcji, a kappa może zostać
  jako statystyka opisowa z nazwaną populacją par. Odwrotna
  kolejność jest błędem dopasowania narzędzia do projektu.
- Bramka na samej estymacie punktowej ignoruje niepewność.
  Raport ma dać przedział ufności alfy z bootstrapu klastrowanego
  po zadaniach, bo rekordy tego samego zadania nie są niezależne,
  oraz surową zgodność, marginesy klas i prevalencję poprawnych.
  Bez marginesów nie da się odróżnić słabej rubryki od paradoksu
  prevalencji.
- Cykle doszkalania i ponownego etykietowania, maksymalnie 2,
  są dobrą regułą zatrzymania. Brakuje reguły, co dzieje się
  z twierdzeniem, gdy alfa ląduje między 0,667 a 0,800:
  zawodowa odpowiedź to degradacja wniosku do wstępnego
  z nazwą w raporcie, nie przejście bramki w ciszy.

Decyzja do zamrożenia: alfa Krippendorffa nominalna jako bramka
główna z progiem i konsekwencją per przedział, kappa i surowa
zgodność raportowane obok, przedział ufności obowiązkowy.
Jeśli próg 0,800 jest nieosiągalny dla tej rubryki, to jest
informacja o rubryce, nie powód do obniżenia progu po cichu.

## 6. Dane, kod, FAIR i granice licencji

Wytyczne TOP (Nosek i in., Science 2015, 348:1422-1425,
doi:10.1126/science.aab2374) ustawiają drabinę: poziom 1 to
oświadczenie, czy dane i kod są dostępne i gdzie; poziom 2 to
depozyt w zaufanym repozytorium z wyjątkami nazwanymi przy
zgłoszeniu; poziom 3 dokłada niezależne odtworzenie analiz
przed publikacją. Zasady FAIR (Wilkinson i in., Scientific Data
2016, 3:160018, doi:10.1038/sdata.2016.18) wymagają trwałego
identyfikatora, bogatych metadanych, dostępu protokołem
standardowym, interoperacyjnych formatów i jasnej licencji
ponownego użycia. Dla oprogramowania FAIR4RS dokłada osobne
identyfikatory wersji i komponentów oraz kwalifikowane
odniesienia do zależności (Barker i in., 2022,
doi:10.15497/RDA00068).

Stan Q0 wobec tej drabiny: GitHub bez DOI to poniżej poziomu 2
TOP i poniżej F1 FAIR, bo adres repozytorium nie jest trwałym
identyfikatorem wersji. Kod analizy mocy, przydziału i harmonogramu
istnieje i odtwarza liczby, co jest mocne; brakuje depozytu
wersji z DOI, metadanych i słownika danych.

Zastosowanie, pozycja po pozycji:

- **Depozyt z DOI** dla zamrożonego protokołu, kodu analizy,
  danych rekordowych po odślepieniu, etykiet oceniających
  w formie zanonimizowanej i dziennika odstępstw. Rejestracja OSF
  linkuje depozyt, depozyt linkuje rejestrację.
- **Słownik danych** dla każdego pliku: ślepy identyfikator,
  zadanie, ramię po odślepieniu, oceniające jako kody, etykiety,
  adjudykacja, zgodność z procedurą, koszt, wywołania narzędzi.
  Bez słownika dane są zrzutem, nie materiałem do odtworzenia.
- **Wyjątki nazwane z góry.** Pakiety gold zawierają cudze źródła;
  ich pełna redystrybucja może być prawnie niedostępna. Poziom 2
  TOP wymaga, by wyjątek był nazwany przy zgłoszeniu, z formą
  zastępczą: metadane źródeł, hashe, lokalizatory i zakres
  fragmentów, który wolno pokazać. Milczenie o gold przy
  deklaracji otwartości jest luką, nie dyskrecją.
- **Licencje rozdzielone per warstwa.** Kod na MIT OR Apache-2.0
  spełnia wymóg jasnej licencji. Tekst i zapisy na CC BY-NC-ND 4.0
  są jasne, ale ND blokuje utwory zależne, więc ponowne użycie
  w sensie FAIR jest ograniczone z decyzji autorek. To jest ich
  prawo; raport nie może jednocześnie twierdzić pełnej
  reużywalności. Dane etykiet potrzebują własnej licencji,
  osobnej od licencji tekstu, inaczej nikt nie wie, czy wolno
  mu przeliczyć alfę.
- **Wersje modelu i środowiska jako metadane.** FAIR4RS dla kodu
  i pozycje AI z CONSORT-AI zbiegają się tu: wersja modelu,
  data okna przebiegu, parametry dekodowania, migawka korpusu
  pobierania z hashem, wersje solvera i bibliotek. Blackwell
  (arXiv:2410.03492) pokazuje, że nawet temperatura 0 z ziarnem
  nie gwarantuje determinizmu w API, a ten sam model przez różne
  API daje różne wyniki; zapis parametrów jest więc częścią
  danych, nie przypisem.

## 7. Registered Reports jako najmocniejsza droga

Registered Report dzieli recenzję na dwa etapy: etap 1 ocenia
pytanie, hipotezy, metody i plan analizy przed badaniem,
a pomyślna ocena daje wstępną akceptację, in-principle acceptance,
która zobowiązuje czasopismo do publikacji niezależnie od wyniku,
o ile protokół był przestrzegany; po akceptacji protokół jest
rejestrowany, a etap 2 sprawdza zgodność i interpretację
(Chambers i Tzavella, Nature Human Behaviour 2022, 6:29-42,
doi:10.1038/s41562-021-01193-7; Henderson i Chambers, PLoS
Computational Biology 2022, doi:10.1371/journal.pcbi.1010571).

Q0 jest podręcznikowym kandydatem na tę formę z jednego powodu:
wynik zerowy albo FAIL jest tu równie informacyjny jak PASS,
a norma autorek jest stawką, więc pokusa selektywnego
raportowania jest realna i nazwana. Prerejestracja OSF usuwa
część tej pokusy; Registered Report usuwa też nagrodę za wynik
pozytywny i dokłada recenzję surowości testu przed wydaniem
pieniędzy na 1248 ocen.

Uczciwe ograniczenia tej drogi dla Q0:

- Etap 1 musi ujawnić przebiegi eksploracyjne Night4, Night9
  i Night11 oraz to, jak wpłynęły na projekt. Czasopismo może
  uznać, że pytanie jest już częściowo rozstrzygnięte
  eksploracyjnie; to jest decyzja redakcyjna, nie powód
  do ukrywania tła.
- Manuskrypt roboczy miesza dziś normę, przebiegi eksploracyjne
  i projekt konfirmacyjny. Etap 1 wymaga rozdzielenia: wstęp
  i metody konfirmacyjne osobno, eksploracyjne jako tło
  oznaczone, zero wyników konfirmacyjnych, bo ich nie ma.
- Jeśli żadne czasopismo nie przyjmie etapu 1, zastępstwem nie
  jest cisza, tylko prerejestracja OSF plus publiczny protokół
  z DOI plus zobowiązanie raportowania wyniku niezależnie
  od etykiety, zapisane w rejestracji.

## 8. Specyfika LLM, której kliniczny standard nie widzi

Adaptacja CONSORT i SPIRIT jest konieczna i niewystarczająca.
Trzy mechanizmy są własne dla badań LLM i żaden formularz
kliniczny ich nie wymusi:

1. **Dryf modelu i korpusu w oknie przebiegu.** Harmonogram ma
   99 godzin; model API i korpus pobierania mogą się zmienić
   w środku. Losowana kolejność ramion w parze i przeplatanie
   ramion w czasie chronią kontrast, ale tylko, jeśli okno
   przebiegu, wersja zwracana przez API per wywołanie i hash
   migawki korpusu są logowane per rekord. Zmiana wersji
   w środku okna to odstępstwo z dziennika, nie ciekawostka.
2. **Kontaminacja puli.** Zadania faktyczne wymagające źródła
   mogą siedzieć w danych treningowych modelu albo w korpusie
   pobierania w formie gotowej odpowiedzi. Protokół ma nazwać,
   jak pula była budowana, czy zadania są świeże po dacie
   odcięcia modelu i jak sprawdzono wyciek odpowiedzi do gold.
   Bez tego poprawność mierzy pamięć albo wyciek, nie kolejność.
3. **Szum jednoprzebiegowy.** Jeden przebieg na ramię i zadanie
   oznacza, że dyskordancja psi zawiera szum losowania modelu.
   Powtórzenia na podpróbie zadań, z oszacowaniem składowej
   wariancji przebiegu, pozwoliłyby powiedzieć, ile z psi jest
   zadaniem, a ile rzutem kością. Jeśli powtórzeń nie ma,
   estymanda nazywa się efektem polityki jednoprzebiegowej
   i koniec.

## 9. Checklista dopisków do zamrożenia

Do sekcji 10 protokołu v13 dopisać, przed pierwszym przebiegiem:

- [ ] Rejestracja OSF złożona, numer i data w protokole,
      deklaracja przebiegów eksploracyjnych i ich wpływu
      na projekt wpisana w rejestracji
- [ ] Lista adaptacji CONSORT 2025, SPIRIT 2025 i pozycji AI
      z oznaczeniem zastosowana, zaadaptowana albo niezastosowana
      z powodem, jako załącznik rejestracji
- [ ] Uzasadnienie SESOI 10 punktów procentowych połączone
      z granicą kosztu; oczekiwana szerokość przedziału
      w scenariuszach psi dopisana do sekcji mocy
- [ ] Decyzja o psi: pilotaż pomiarowy na osobnych zadaniach
      albo jawny zapis zakładu psi co najwyżej 0,40 z ceną
      NIEROZSTRZYGNIĘTE
- [ ] Alfa Krippendorffa nominalna jako bramka główna z progiem,
      konsekwencją dla przedziału wstępnego i przedziałem
      ufności z bootstrapu po zadaniach; kappa opisowo
- [ ] Kalibracja oceniających przed próbą główną, próg
      kwalifikacji, rekordy kontrolne dryfu, zgoda
      i wynagrodzenie oceniających, granica obciążenia
- [ ] Zaślepienie analizy: osoba trzymająca klucz poza autorkami
      wyniku, analiza wykonana na ślepych etykietach przed
      odślepieniem, zobowiązanie ziarna losowania hashem
- [ ] Diagram przepływu zadań w planie raportu, z mianownikami
      per ramię dla utraconych par i analiz
- [ ] Depozyt z DOI dla protokołu, kodu i danych, słownik
      danych, licencja danych osobna od licencji tekstu,
      wyjątek gold nazwany z formą zastępczą
- [ ] Log per rekord: wersja modelu zwracana przez API, okno
      czasowe, parametry dekodowania, hash migawki korpusu;
      reguła odstępstwa przy zmianie wersji
- [ ] Budowa puli i kontrola kontaminacji opisane; świeżość
      zadań wobec daty odcięcia modelu nazwana
- [ ] Estymanda nazwana efektem polityki jednoprzebiegowej
      albo powtórzenia na podpróbie z planem wariancji
- [ ] Finansowanie, konflikty i autorstwo normy nazwane
      w protokole i manuskrypcie
- [ ] Droga publikacji zdecydowana: etap 1 Registered Report
      albo prerejestracja OSF ze zobowiązaniem raportowania
      niezależnie od etykiety

## Źródła pierwotne

- Hopewell S. i in. CONSORT 2025 Statement. BMJ 2025, 388:e081123.
  doi:10.1136/bmj-2024-081123.
- Chan A.-W. i in. SPIRIT 2025 statement. BMJ 2025, 389:e081477.
  doi:10.1136/bmj-2024-081477.
- Liu X. i in. CONSORT-AI extension. Nature Medicine 2020,
  26:1364-1374. doi:10.1038/s41591-020-1034-x.
- Center for Open Science. What is open science, preregistration.
  https://www.cos.io/open-science
- OSF Support. OSF Projects Transition FAQs.
  https://help.osf.io/article/725-faqs
- Chambers C. D., Tzavella L. The past, present and future of
  Registered Reports. Nature Human Behaviour 2022, 6:29-42.
  doi:10.1038/s41562-021-01193-7.
- Henderson E. L., Chambers C. D. Ten simple rules for writing
  a Registered Report. PLoS Computational Biology 2022.
  doi:10.1371/journal.pcbi.1010571.
- Lakens D. Sample size justification. Collabra: Psychology 2022,
  8(1):33267. doi:10.1525/collabra.33267.
- Hróbjartsson A. i in. Observer bias in randomised clinical
  trials with binary outcomes. BMJ 2012, 344:e1119.
  doi:10.1136/bmj.e1119.
- Hayes A. F., Krippendorff K. Answering the call for a standard
  reliability measure for coding data. Communication Methods
  and Measures 2007, 1(1):77-89. doi:10.1080/19312450709336664.
- Krippendorff K. Reliability in content analysis. Human
  Communication Research 2004, 30(3):411-433.
  doi:10.1111/j.1468-2958.2004.tb00738.x.
- Nosek B. A. i in. Promoting an open research culture.
  Science 2015, 348:1422-1425. doi:10.1126/science.aab2374.
- Wilkinson M. D. i in. The FAIR Guiding Principles. Scientific
  Data 2016, 3:160018. doi:10.1038/sdata.2016.18.
- Barker M. i in. FAIR Principles for Research Software.
  Research Data Alliance 2022. doi:10.15497/RDA00068.
- Blackwell R. E. Towards Reproducible LLM Evaluation.
  arXiv:2410.03492.

Granica tego zapisu: progi Landisa i Kocha oraz szczegóły
szablonów OSF przywołano za źródłami wtórnymi i dokumentacją
COS, nie za tekstem pierwotnym z 1977 roku; przed cytowaniem
ich w manuskrypcie sprawdzić oryginały. Reszta twierdzeń
o standardach oparta jest na źródłach z listy powyżej,
a twierdzenia o Q0 v13 na protokole i mapie standardu
z 2027-01-02.
