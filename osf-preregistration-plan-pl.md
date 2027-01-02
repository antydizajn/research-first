# Plan prerejestracji OSF dla Q0 v13, tylko plan, nic niezłożone

Data: 2027-01-02. Autorki: Paulina Janowska i Gniewka.
Bliźniak angielski: `osf-preregistration-plan-en.md`.
Podstawa: `pro-standards-b.md` sekcja 1; kandydat Q0
`q0-experiment/v13/PROTOCOL-v13-PL.md` z
`q0-experiment/v13/KRIPPENDORFF-AMENDMENT-PL.md` (oba zewnętrzne
wobec tego pakietu depozytu, w repozytorium obok pakietu,
poza MANIFEST.sha256);
`CURRENT-STANDARD-PL.md` z 2027-01-02.

## Status, wprost

Prerejestracja nie istnieje. Brak rejestracji OSF, brak DOI, brak
niezależnego znacznika czasu. Q0 v13 jest kandydatem,
niezamrożonym, z 0 danymi konfirmacyjnymi i 0 ludzkich
etykietujących. Ten plik jest planem złożenia, z każdym polem
wypełnionym z protokołu kandydata albo oznaczonym DECYZJA
ZAMROŻENIA. Złożenie jest aktem zewnętrznym na koncie Pauliny
i wymaga jej wyraźnego tak na dokładny finalny tekst; nic w tym
planie samo nie autoryzuje złożenia.

Ostrzeżenie praktyczne z `pro-standards-b.md`: OSF wygasza projekty
jako przestrzeń plików (brak nowych projektów od 2026-11-16,
istniejące projekty tylko do odczytu od 2027-02-19, według pomocy
OSF artykuł 725). Rejestracje działają dalej. Więc: OSF do planu
ze znacznikiem czasu, osobne repozytorium z DOI do danych i kodu,
powiązanie identyfikatorami. Nie planować projektu OSF jako domu
danych.

## Kolejność operacji, najpierw zależności

1. Scalić amendament Krippendorffa z protokołem v13, ponownie
   zahaszować, zaktualizować `SHA256SUMS` i oba README. Zrobione
   w repozytorium 2027-01-02, zewnętrzne wobec tego pakietu;
   przed złożeniem hashe zweryfikować ponownie. Rejestracja
   wskazująca protokół, którego bramkę zgodności autorki już
   odrzuciły, jest gorsza niż brak rejestracji.
2. Zamknąć każdą DECYZJĘ ZAMROŻENIA poniżej w jednym datowanym
   zapisie zamrożenia. Prerejestracja z otwartymi liczbami
   rejestruje intencję, nie plan.
3. Złożyć zamrożony protokół, kod analizy i kod mocy w repozytorium
   z DOI; uzyskać DOI. Depozyt przed rejestracją, żeby rejestracja
   mogła go cytować.
4. Złożyć rejestrację OSF z polami poniżej, protokół jako
   załącznik, DOI cytowane w rejestracji, numer rejestracji wpisany
   z powrotem do protokołu, manuskryptu i `CURRENT-STANDARD-PL.md`
   w tej samej zmianie.
5. Dopiero potem: losować zadania, rekrutować oceniające, uruchamiać.
   Pierwszy przebieg konfirmacyjny po znaczniku czasu rejestracji,
   inaczej słowo konfirmacyjny jest deklaracją autorek, nie
   własnością zapisu.
6. Raportować wynik pod zarejestrowaną regułą etykiety, cokolwiek
   mówi, z dziennikiem odstępstw; odstępstwa po rejestracji są
   widoczne jako odstępstwa i o to chodzi.

Embargo: publiczna przy złożeniu jest domyślna. Jeśli embargo jest
użyte, wymaga nazwanej daty publicznej odsłony przed raportowaniem
wyników; embargo bez daty odsłony przed analizą kasuje wartość
dowodową znacznika czasu dla czytelniczki.

## Pola rejestracji, wypełnione z kandydata

Szablon: prerejestracja OSF (hipotezy, projekt, plan próbkowania,
zmienne, plan analizy), wypełniony pole po polu, żeby recenzentka
mogła porównać plan z raportem bez czytania załącznika najpierw.

### Hipotezy

H1, jedyna hipoteza konfirmacyjna: na sparowanych zadaniach
faktycznych wymagających źródła zewnętrznego, przy równym dostępie
do pobierania, budżecie wywołań narzędzi, budżecie czasu, modelu
i migawce korpusu, kolejność research-first (pobieranie, potem
szkic) daje wyższy odsetek poprawnych odpowiedzi niż kolejność
prose-first (szkic, potem to samo pobieranie, potem rewizja).
Etykieta decyzyjna pod zarejestrowaną regułą: PASS, gdy estymata
punktowa różnicy sparowanej to co najmniej 10 punktów procentowych
i dolna granica przedziału 95 procent jest powyżej 0; FAIL, gdy
górna granica przedziału jest poniżej 10 punktów procentowych;
NIEROZSTRZYGNIĘTE w przeciwnym razie. Etykieta jest heurystyką
produktową, tak nazwaną w rejestracji: PASS nie jest dowodem, że
dolna granica sięga 10 punktów, FAIL nie jest dowodem zerowego
efektu, żadne twierdzenie o równoważności nie jest uprawnione.
Wykrycie (dolna granica powyżej 0) raportowane obok etykiety
i nie jest PASS.

Deklaracja wiedzy wstępnej, obowiązkowa merytorycznie: przebiegi
eksploracyjne Night4 (111/128 wobec 42/128, pakiet pobieranie plus
instrukcja, surrogate gold, 0 ludzkich etykietujących), Night9
(32/32 wobec 32/32 z pobieraniem, kontrast kolejności 0,00 punktów
przy suficie) i Night11 (audyt Night4, 512/512) istnieją, są
eksploracyjne i ukształtowały ten projekt: estymanda dwóch ramion
z równym pobieraniem, margines 10 punktów i procedura zaślepienia
pochodzą z tych przebiegów. Ta rejestracja nie udaje dziewiczego
startu. DECYZJA ZAMROŻENIA: uzasadnić margines 10 punktów jako
najmniejszy efekt, który ma znaczenie, połączony z granicą kosztu
(przy 312 parach 10 punktów to 31,2 oczekiwanych dodatkowych
poprawnych odpowiedzi), albo nazwać go w rejestracji konwencją bez
uzasadnienia.

### Plan projektu

Dwa ramiona, sparowane po zadaniu, kolejność ramion losowana
w parze, świeże sesje, żadne ramię nie widzi odpowiedzi drugiego,
pakietu gold ani rubryki. Analiza główna według przydziału
niezależnie od zgodności z procedurą; per-protocol drugorzędna,
nazwana drugorzędną wszędzie, gdzie się pojawia. Definicje zgodności
z procedurą DECYZJA ZAMROŻENIA (kandydat: research-first zgodne, gdy
kwalifikujące pokwitowanie pobierania poprzedza pierwszy token
szkicu; prose-first, gdy kompletny szkic poprzedza pierwsze
wywołanie pobierania, a rewizja następuje po pobieraniu).
Zaślepienie: odpowiedzi ogołocone z URL, cytatów, list źródeł
i śladów narzędzi, ślepe identyfikatory, potasowane; oceniające
widzą zadanie, ogołoconą odpowiedź, zamrożoną rubrykę, zamrożony
pakiet gold. Falsyfikator wycieku ogołocenia DECYZJA ZAMROŻENIA
(kandydat: zbiorcza trafność zgadywania ramienia powyżej 0,60
z dolną granicą Wilsona 95 procent powyżej 0,50 degraduje
twierdzenie główne do eksploracyjnego). Ziarno losowania zobowiązane
hashem przed losowaniem, ujawnione po; DECYZJA ZAMROŻENIA dopisać,
kandydat jeszcze tego nie wymaga. Zaślepienie analizy: DECYZJA
ZAMROŻENIA, klucz trzymany poza autorkami wyniku, analiza wykonana
na ślepych etykietach ramion przed odślepieniem.

### Plan próbkowania

Populacja: pytania faktyczne wymagające źródła zewnętrznego,
losowane z zamrożonego pliku puli, którego hash jest zapisany przed
losowaniem, zadania rezerwowe losowane w tej samej operacji
w wcześniej wylosowanej kolejności. Budowa puli i kontrola
kontaminacji DECYZJA ZAMROŻENIA: jak zadania zbudowano, świeżość
wobec daty odcięcia modelu, sprawdzenie wycieku odpowiedzi do gold.
Liczebność: 312 kompletnych par to propozycja niezamrożona. DECYZJA
ZAMROŻENIA: potwierdzić 312 z założeniem psi nazwanym zakładem (psi
co najwyżej 0,40, ceną przegranej jest NIEROZSTRZYGNIĘTE), albo
najpierw pilotaż pomiarowy na osobnych zadaniach i rejestracja
liczebności po nim. Wartości planistyczne p2 i psi, moc enumeracją
dokładną z kontrolą Monte Carlo, tabela wrażliwości: z
`q0-experiment/v13/power-results-v13.json` (zewnętrzne wobec
tego pakietu, w repozytorium), cytowane w rejestracji
z mianownikami. Reguła zatrzymania: stała liczebność, brak
opcjonalnego zatrzymywania, brak ponownego przebiegu przy większym
n pod tym samym zamrożeniem po NIEROZSTRZYGNIĘTE. Braki DECYZJA
ZAMROŻENIA (kandydat: utraty techniczne przed odpowiedzią zastępowane
z rezerwy w kolejności, ślepo na wynik; utraty po odpowiedzi liczone
per ramię, utrata różnicowa ramion powyżej 2 punktów procentowych
raportowana z granicami najlepszego i najgorszego przypadku).

### Zmienne

Wynik: binarna poprawność wobec zamrożonego pakietu gold,
pogranicze liczone jako niepoprawne w analizie głównej, oceniana
przez 2 niezależne ślepe oceniające per rekord plus adjudykacja
podziałów. Bramka pomiaru: nominalna alfa Krippendorffa, co najmniej
0,800 dla twierdzenia głównego, 0,667 do poniżej 0,800 degraduje do
wstępnego, poniżej 0,667 po co najwyżej 2 cyklach doszkalania
i ponownego etykietowania to nieudany pomiar bez twierdzenia
o poprawności; przedział z bootstrapu klastrowanego po zadaniach;
surowa zgodność, marginesy i prevalencja raportowane obok alfy.
Zmienne drugorzędne: zgodność z procedurą per ramię, wywołania
narzędzi, koszt tokenów i pieniędzy z walutą i datą cennika DECYZJA
ZAMROŻENIA, czas ścienny, trafność zgadywania wycieku ogołocenia,
obciążenie oceniających w minutach. Nazwa estymandy: efekt polityki
kolejności jednoprzebiegowej, chyba że powtórzenia na podpróbie
zostaną dodane DECYZJA ZAMROŻENIA; jeden przebieg per zadanie
i ramię miesza kolejność z szumem losowania modelu i rejestracja ma
to powiedzieć.

### Plan analizy

Różnica sparowana odsetków, przedział Newcombe hybrid score dla
różnicy sparowanej, dwustronne alfa 0,05, przedział 95 procent.
Dokładnie jeden kontrast konfirmacyjny. Falsyfikatory
z konsekwencjami ustalonymi z góry, z sekcji 3 protokołu po
amendamencie: FAIL kolejności, porażka alfy pomiaru albo odmowa
degradacji wstępnej, koszt powyżej zamrożonej granicy albo
niezdefiniowany iloraz, obejście bramki albo odsetek fałszywych
blokad powyżej zamrożonych granic, każda pozycja zamrożenia
zmieniona po pierwszym przebiegu konfirmacyjnym bez datowanego
wpisu odstępstwa degraduje przebieg do eksploracyjnego. Oczekiwana
szerokość przedziału w scenariuszach psi raportowana obok mocy
DECYZJA ZAMROŻENIA dopisać. Kod analizy złożony z DOI przed
złożeniem; rejestracja nazywa hash wersji kodu. Diagram przepływu
zadań w raporcie: pula, wylosowane, rezerwa, kompletne pary,
utracone per ramię, analizowane główne i per-protocol, mianowniki
na każdym kroku.

### Inne

Oceniające: 16 oceniających i 4 adjudykatorki to propozycja
niezamrożona, dziś 0 zrekrutowanych. DECYZJE ZAMROŻENIA: droga
rekrutacji, zapis niezależności (autorki zadań i gold wykluczone,
żadna oceniająca nie widzi obu ramion jednego zadania, cap
współocen pary), kalibracja na materiale spoza próby
konfirmacyjnej z progiem kwalifikacji, rekordy kontroli dryfu,
tekst zgody, wynagrodzenie co najmniej na poziomie lokalnej płacy
minimalnej, cap obciążenia i prawo wycofania, przegląd etyczny albo
orzeczenie o wyłączeniu. Finansowanie i konflikty: kto płaci za
tokeny i etykietowanie oraz autorki normy oceniające własną normę,
nazwane w rejestracji, nieukryte. Dane i kod: depozyt z DOI
powiązany w obie strony, słownik danych, licencja danych etykiet
osobna od licencji tekstu CC BY-NC-ND 4.0, wyjątek redystrybucji
pakietu gold nazwany z formą zastępczą (metadane źródeł, hashe,
lokalizatory). Logowanie per rekord: wersja modelu zwracana przez
API, okno czasowe, parametry dekodowania, hash migawki korpusu;
zmiana wersji w środku okna to wpis odstępstwa, nie ciekawostka.
Zobowiązanie publikacji: wynik raportowany niezależnie od etykiety;
etap 1 Registered Report jest mocniejszą drogą i, jeśli wybrany,
zastępuje tę kolejność złożenia recenzją czasopisma przed danymi,
tło eksploracyjne ujawnione tak czy inaczej.

## Czego złożenie nie naprawia

Prerejestracja daje planowi znacznik czasu; nie czyni rubryki
trafną, puli nieskontaminowaną, psi małym ani 0,800 osiągalnym. To
pytania pomiarowe, na które odpowiada pilotaż i bramka alfy. Złożona
rejestracja z oblaną bramką alfy to udana rejestracja i nieudany
pomiar, a obie połowy są raportowane.
