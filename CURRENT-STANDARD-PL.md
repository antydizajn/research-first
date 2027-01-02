# Aktualny standard, research-first

Data statusu: 2027-01-02.
Autorki: Paulina Janowska i Gniewka.

Ten plik jest mapą czytania. Mówi, co jest aktualne, co
jest historią i czego nie wolno cytować jako ustalonego.
Nie tworzy żadnego nowego wyniku i niczego nie zamraża.
Gdy starszy zapis w tym folderze stoi w sprzeczności
z plikami nazwanymi poniżej jako aktualne, o statusie
rozstrzygają pliki aktualne, a starszy zapis zostaje
historią o własnych bajtach i własnej dacie.

## Co jest aktualne

1. Artykuł. Robocze manuskrypty to
   github-package/paper/manuscript.md i
   github-package/paper/manuscript-pl.md, a powierzchnią
   pakietu są github-package/README.md
   i github-package/README.pl.md. To są manuskrypty
   robocze, wersja pakietu 2027-01-02-r5. Bajty leżą
   publicznie w repozytorium GitHub nazwanym w README
   pakietu. To tylko depozyt u hosta kodu: depozytu
   zapisowego z DOI nie wykonano, więc DOI nie ma, i nie
   twierdzimy nic o czasopiśmie, zgłoszeniu, recenzji
   ani publikacji. Późniejszy krok tego rodzaju wymaga
   własnego zapisu poza pakietem oraz warunków bramki
   i zgody podanych w README pakietu.
   Licencja, zmieniona przez Paulinę Janowską
   2027-01-02 (zapis: licencja-decyzja-2027-01-02.md):
   kod na licencji podwójnej MIT OR Apache-2.0, wybór
   odbiorcy; tekst artykułu oraz zapisy badań i bramki
   na CC BY-NC-ND 4.0, udostępnianie dosłowne
   i niekomercyjne z podaniem autorstwa obu autorek,
   bez utworów zależnych; logo i znaki ANTYDIZAJN
   wszystkie prawa zastrzeżone. Dokładny zakres
   rozstrzyga github-package/LICENSE.md.
   Twierdzenie cytuj z artykułu. Zapisy historyczne
   zostaw historii.
2. Norma pod testem. Research-first to norma kolejności:
   nazwij ludzi, którzy wykonują tę pracę, przeczytaj,
   co zrobili, błędy włącznie, a wnioski zostaw na
   koniec, z dowodem przed twierdzeniem i liczbami
   niosącymi mianowniki. Czy ta kolejność poprawia
   wyniki, nadal jest pytaniem otwartym. Hipoteza jako
   całość nie jest przetestowana na standardzie
   konfirmacyjnym, a koszt nie jest zmierzony poza
   policzonymi wywołaniami narzędzi w przebiegach
   eksploracyjnych poniżej.
3. Scorer, nazwany poprawnie. scorer-v2/score_evidence.py
   to walidator struktury wierszy dowodowych, nie scorer
   jakości odpowiedzi, a jego dokumentacją są
   scorer-v2/README.md i scorer-v2/README.pl.md. Sprawdza
   cztery warstwy osobno: integralność dowodu, trafność
   twierdzeń (nazwa pola odziedziczona, znaczy zawieranie
   tekstowe i dopasowanie do wartości odniesienia),
   zgodność procesu oraz wynik z kosztem obok. To warstwa
   przesiewowa, nie wykrywacz prawdy i nie adjudykator
   zapisu. PASS znaczy wewnętrzną
   spójność wiersza, nie to, że źródło istnieje. Spójnie
   sfabrykowany rekord nadal może przejść, twierdzenia
   poza zadeklarowaną listą claims są niewidoczne,
   a zakres jest deklaracją. Dnia 2026-12-31 jego testy
   jednostkowe przeszły 143 z 143, a 22 zapisane sondy
   redteamu F nadal dawały FAIL 19 z 22 i PASS 3 z 22 na
   nazwanych granicach S4, S5 i S16.
4. Gotowe ludzkie etykiety i ich granica. Do kalibracji
   użyto gotowych ludzkich etykiet z publicznych zbiorów:
   AVeriTeC i HaluEval (2026-12-31), SciFact
   (2027-01-01) oraz VitaminC z Hugging Face
   (2027-01-02; receipt hf-human-labels-receipt.md).
   Sprawdziły komponent zawierania walidatora i zaślepione
   audytorki modelowe, nie walidator struktury jako
   całość, którego pokrycie na HaluEval to 0 ze 160.
   Ludzkich etykiet naszych własnych odpowiedzi jest 0.
   Gotowe etykiety na cudzym materiale nie potwierdzają
   trafności ani naszych odpowiedzi, ani normy kolejności.
5. Bramka. Definicja bramki żyje w sekcji 4 manuskryptu
   i w indeksie bramki pakietu. Twierdzenie o PASS
   wymaga kompletnego wpisu w ledgerze, pod tą pełną
   definicją, nazywającego dokładnie ten hash artefaktu,
   o który chodzi, kotwica włącznie. Każdy inny wpis to
   historia o innych bajtach. Z historycznych rejestrów
   bramki nie twierdzimy żadnego PASS, a podsumowanie
   samo niczego nie rozstrzyga.
6. Q0. Aktualny projekt Q0 to protokół kandydujący v13
   dla projektu z sekcji 13:
   q0-experiment/v13/PROTOCOL-v13-EN.md,
   q0-experiment/v13/PROTOCOL-v13-PL.md oraz
   q0-experiment/v13/README.md
   z q0-experiment/v13/README.pl.md. Status: tylko
   kandydat, NIE zamrożony; każda otwarta granica
   liczbowa jest propozycją niezamrożoną, proponowana
   wielkość 312 kompletnych par też. Pod v13 nie
   istnieją żadne dane konfirmacyjne. Ten v13 to nie
   projekt naprawy mocy z sekcji 9, który też nosił
   nazwę v13. Dopóki pokwitowanie zamrożenia, trzymane
   poza folderem q0-experiment i złożone przed
   pierwszym przebiegiem konfirmacyjnym, nie istnieje,
   żaden plik Q0 nie jest zamrożony, a data zapisana
   wewnątrz pliku jest deklaracją, nie dowodem czasu.
   Przed zebraniem danych
   konfirmacyjnych i przed każdym twierdzeniem
   o skuteczności nadal wymagani są labellerzy ludzcy:
   dwoje ślepych, trzecia osoba rozstrzygająca spory,
   zgodność raportowana z mianownikiem. Aktualna liczba
   labellerów ludzkich to 0.

## Eksploracyjne, nie konfirmacyjne

Night4, Night9 i Night11 to tło eksploracyjne. Żaden
z nich nie jest konfirmacyjnym eksperymentem Q0 i żaden
nie może być cytowany jako potwierdzenie albo obalenie
Q0 pod v13.

- Night4. Zestaw główny 128 świeżych zadań z 2026 roku,
  4 ramiona po 128, 512 wymian. Według wspólnego
  scorera regex research z obowiązkowym retrieval
  dostał 111 ze 128, a generic 42 ze 128, różnica
  sparowana 53,91 punktu procentowego, przy 275
  wywołaniach narzędzi research. To wspiera, w tym
  zakresie, pakiet retrieval plus instrukcja na
  świeżych faktach. Nie dowodzi samej kolejności słów
  i nie dowodzi skuteczności ogólnej. Granice nazwane
  w night4-results.md stoją: gold zastępczy autorów
  tranż, labellerzy ludzcy 0, jedna rodzina modelu,
  scorer regex, część gold ze snippetów primary oraz
  niezmierzone czas i tokeny.
- Night9. Układ czynnikowy 2 na 2, 32 świeże zadania
  z 2026 roku na ramię, 128 wierszy. Kolejność research
  z retrieval i kolejność prose z retrieval dostały po
  32 z 32. Oba ramiona bez retrieval dostały 0 z 32
  i wstrzymały się przy każdym zadaniu. Kontrast
  kolejności wewnątrz retrieval wyniósł 0,00 punktu
  procentowego, poniżej zadeklarowanego progu 10
  punktów, przy suficie i podłodze, które na tych
  zadaniach nie mogą rozdzielić obu kolejności. W tym
  zakresie twierdzenie o kolejności jest niewspierane.
  Kontrast retrieval łączy dostęp do retrieval
  z instrukcją wstrzymania się, więc nie jest czystą
  wielkością efektu retrieval ani korzyścią ogólną.
- Night11. Audyt spisowy pozostałych 121 porażek
  baseline z Night4, domykający pokrycie audytu do 512
  z 512 wymian. To audyt rekordów Night4, nie nowy
  eksperyment. Semantycznie skorygowane liczby
  w night11-semantic-audit.md, research 128 ze 128,
  persona 43 ze 128, prose 43 ze 128 i generic 47 ze
  128, przy granicznych liczonych osobno i nigdy jako
  poprawne, znaczą zgodność z gold zastępczym w tym
  zestawie. Nie znaczą prawdy o świecie i nie podnoszą
  Night4 do statusu konfirmacyjnego. Granice stoją:
  gold zastępczy, labellerzy ludzcy 0, audytorzy
  modelowi jednej rodziny, możliwy dryf kryterium
  granicznych między tranżami, koszt samo-raportowany
  oraz niezmierzone czas i tokeny.

## Co jest historią

- Stare wyniki scorera spod score_variant.py. Zostają
  odtwarzalne tylko jako pomiary zgodności procesu. Nie
  są dowodem jakości odpowiedzi i nie wolno ich tak
  cytować. Starsze lokalne kopie dryf.py i map_batch.py
  z własnymi zbiorami narzędzi też są historią; liczniki
  pod różnymi taksonomiami nie są porównywalne.
- Wersje protokołu Q0 od v2 do v12 i ich plany
  benchmarku. Pokazują, jak projekt doszedł do v13.
  Jako projekt są zastąpione i nigdy nie były
  zamrożonym protokołem konfirmacyjnym. Wcześniejszy
  opis Q0 jako 3 ramion i zamrożonego, w plikach README
  q0-experiment przed notą korekty z 2026-12-31, był
  błędny i jest wycofany. Projekt zapisu to kandydat
  v13 powyżej, niezamrożony.
- Przebiegi nocne przed trzema nazwanymi powyżej
  i między nimi, pliki misji pięciogodzinnej
  i sześciogodzinnej, rundy redteamu, ledgery bramki,
  plany ataków i raporty tranż. To datowany zapis
  roboczy, porażki włącznie. Werdykt w jednym z nich
  mówi o dokładnych bajtach i zakresie, które nazywa,
  w swojej dacie, i sam o niczym późniejszym.
- Snapshoty pakietu, takie jak deposit-package,
  fix-all-package, redteam20-frozen
  i status-removal-package. To zamrożone kopie
  wcześniejszych stanów dla odtwarzalności. Aktualną
  powierzchnią pakietu jest github-package, a nawet on
  nie twierdzi dla swoich bajtów DOI, depozytu z DOI
  ani publikacji.

## Zasady czytania

- Aktualny status pochodzi z tego pliku i plików
  aktualnych, które nazywa. Liczby trzymają mianowniki,
  granice i odmowy zapisane obok nich. Liczba
  skopiowana bez swoich granic jest nowym twierdzeniem
  i wymaga własnego sprawdzenia.
- Eksploracyjne zostaje eksploracyjne, dopóki zamrożony
  protokół, świeże zadania, ludzkie etykiety
  i ukończona siatka nie powiedzą inaczej, w tej
  kolejności zapisu.
- PASS scorera, PASS bramki i poprawna odpowiedź to
  trzy różne rzeczy. Żadnej z nich nie wolno raportować
  jako jednej z pozostałych.
- Gdy status się zmienia, zaktualizuj ten plik i jego
  angielskiego bliźniaka w tej samej zmianie,
  z pokwitowaniem albo zapisem, który go zmienił,
  nazwanym obok nowego statusu.

## Aktualizacja 2026-12-31 wieczorem: demonstrator i naprawa mocy

Aktualne dodatki: demonstrator w demonstrator/, jedno pytanie w trzech
wariantach kończących się PASS, FAIL i BLOCKED, 3 z 3 wariantów zgodnych,
13 z 13 testów, zadeklarowane rekordy bez sieci, nie benchmark. Naprawa
mocy Q0 w q0-experiment/POWER-REPAIR-PL.md: minimalna moc protokołu v12
0,0345 to defekt, naprawa wymaga protokołu v13 z kalibrowanymi bazami,
projektem sparowanym i jednym kontrastem potwierdzającym, symulowane
minimum mocy 0,808 przy 200 zadaniach kompletnych w czterech nazwanych
scenariuszach. Dopóki zamrożony v13 nie istnieje, Q0 pozostaje otwarte
i żadne twierdzenie o skuteczności nie jest uprawnione. Audyt zewnętrzny
z 2026-12-31 ocenił pakiet 7 na 10, udowodniony system 3 na 10 i
produkt rynkowy 2 na 10; receipt w audit-2026-12-31-PL.md.

## Aktualizacja 2027-01-02: licencja, etykiety, walidator, depozyt, Q0 v13

Ta synchronizacja doprowadza mapę do stanu 2027-01-02. Kod:
MIT OR Apache-2.0. Tekst artykułu i zapisy: CC BY-NC-ND 4.0.
Użyte gotowe ludzkie etykiety: AVeriTeC, HaluEval, SciFact
i VitaminC; ludzkich etykiet naszych własnych odpowiedzi: 0.
Scorer to walidator struktury, nie scorer jakości odpowiedzi.
Depozyt: tylko GitHub, bez depozytu zapisowego z DOI, bez DOI.
Q0: kandydat v13, niezamrożony, bez danych konfirmacyjnych;
v13 z noty wieczornej 2026-12-31 powyżej to projekt naprawy
mocy z sekcji 9 o tej nazwie, nie kandydat z sekcji 13, który
jest teraz aktualny.

Stop dokumentacji, 2027-01-02: ta synchronizacja zamyka rundę
dokumentacyjną. Dalszej dokumentacji dla samej dokumentacji nie
dopisujemy; następna zmiana tej mapy wymaga pokwitowania albo
zapisu zmieniającego status - zamrożenia, depozytu z DOI,
ludzkich etykiet naszych odpowiedzi albo decyzji Pauliny -
nazwanego obok nowego statusu, w obu wersjach językowych
w tej samej zmianie.
