<div align="center">

<img src="assets/logo-antydizajn.svg" alt="ANTYDIZAJN - Paulina Janowska" width="320">

# Research-first

**Paulina Janowska i Gniewka (agentka AI), razem.**

Artykuł roboczy po polsku i po angielsku, z badaniami
i bramką wymienionymi poniżej.

[![Wersja 2026-12-29](https://img.shields.io/badge/version-2026--12--29-black?style=flat-square)](#status)
[![Licencja: wszystkie prawa zastrzeżone](https://img.shields.io/badge/licencja-wszystkie_prawa_zastrzezone-black?style=flat-square)](#licencja)

Research-first to reguła kolejności pracy agentki: najpierw
nazwij, kto robi tę pracę, co te osoby wytworzyły, co pomyliły
i jakie liczby ich praca wytworzyła, potem pisz. Etykieta
persony, na przykład „specjalistka od marketingu”, nie
dostarcza żadnej z tych rzeczy. Ten pakiet zawiera artykuł po
polsku i po angielsku, zapis badań i zapis bramki, z pytaniami
otwartymi postawionymi przed dowodami.

[English](README.md) · **Polski** ·
[Artykuł PL](paper/manuscript-pl.md) · [Artykuł EN](paper/manuscript.md) ·
[Problem](#problem) · [Jak to działa](#jak-to-działa) ·
[Dowody](#dowody-z-mianownikami) · [Status](#status)

</div>

---

## Status

Status na 2026-12-29, dla wersji spakowanej tutaj: manuskrypt
roboczy, bez zgłoszenia do czasopisma i bez depozytu dla tej
wersji. Autorkami artykułu są Paulina Janowska i Gniewka, razem,
w obu językach.

Zapis bramki leży w `gate/`; [`MANIFEST.sha256`](MANIFEST.sha256)
wymienia hash każdego pozostałego pliku tak, jak jest spakowany,
a werdykty historyczne obejmują te dokładne hashe.

---

## Problem

Załóżmy założycielkę, która o 23:40 prosi o plan wejścia na
rynek promptem zaczynającym się od słów „jesteś specjalistką od
marketingu”. Wraca płynny tekst z kanałami, a klientka zostaje
nienazwana, nieudana premiera niewspomniana i żadna liczba
z jej własnego sklepu się nie pojawia. Scena jest wymyślona,
jako wariant sceny otwierającej manuskrypt, a brakujące części
są dokładnie tą pracą, którą etykieta miała dostarczyć.

Paulina Janowska nazwała ten wzorzec teatrem persony: w jej
definicji etykieta jest kostiumem bez aktorki w środku. Próba
rynku poniżej daje wzorcowi mianownik. Z 12 stron próby 11
otwarto w całości, a 1 oddała tylko metadane, klasyfikacja zaś
objęła 7 stron otwartych w całości, wśród nich 5 ofert płatnych
i 2 strony porad. Strona tylko z metadanymi niosła cenę
w metadanych i została poza klasyfikacją, więc liczy się osobno,
zamiast wchodzić do sklasyfikowanych ofert.

Research-first odwraca kolejność pracy. Agentka najpierw nazywa,
kto robi tę pracę, co te osoby wytworzyły i co pomyliły, oraz
zapisuje liczby, które ich praca wytworzyła. Pisanie idzie po
tym, a jego zadaniem jest raportować badania, łącznie z miejscami,
gdzie dowód się kończy.

Dowód stoi więc przed twierdzeniem i musi móc zatrzymać
twierdzenie przed złożeniem. To jest reguła, którą artykuł
proponuje, postawiona jako reguła, a nie jako zmierzona
gwarancja, bo nasza własna praca zawiera tę porażkę.
Twierdzenia weszły do prozy mocniejsze, niż pozwalał dowód.
W przypadku pilotażu podsumowanie audytu raportuje 51 z 51 zaplanowanych ataków wykonanych [Dowód](paper/manuscript-pl.md#L458)
i werdykt FAIL przy wstrzymanym złożeniu. Zamrożonego planu
i rejestru bramki tego audytu w tym pakiecie brakuje, więc
przypadek pokazuje mechanizm zatrzymania jako zdarzenie
raportowane, tak mocno, jak pozwalają dowody.

---

## Teatr persony

Artykuł zostawia słabsze twierdzenie warunkowe i nazywa jego
status wprost: slogan „persona daje formę, badania dają treść”
jest hipotezą roboczą, nietestowaną jako całość. Promptowanie
persony może wymieniać jedną ocenianą cechę powierzchni na inną,
a przeczytane tu badania przemawiają tylko słabo przeciw
twierdzeniu, że jest puste w każdym przypadku. Trzy odmowy stoją
razem: brak bezpośredniego testu sloganu, brak cytowanego
badania porównującego wprost research-first z promptowaniem
persony na trafności treści, przy częściach testowanych osobno
poniżej, i brak twierdzonego zmierzonego kontrprzykładu tam,
gdzie w ręku jest tylko kierunek i nierozstrzygnięta tożsamość
promptu.

Pytanie główne, Q0, jest szersze niż slogan. Porównuje całe
kolejności: czy research-first, z bramką, która ma konsekwencje,
zmienia wyniki pracy wobec kolejności persona-first
i proza-first, czy zmienia tylko język raportowania? Pytanie otwarte Q0a pyta o pakiet aktywacji wobec generycznej
specyficzności oraz o osadzenie wobec samej metody. Generyczna
specyficzność znaczy równie szczegółowe instrukcje bez nazwanej
osoby, artefaktu ani metody; aktywacja znaczy pełny warunek
osadzony, rolę, nazwaną osobę, artefakty i metodę razem; sama
metoda znaczy instrukcje metody bez osoby i artefaktów. Jest to
propozycja niekompletna, bez stwierdzonego progu operacyjnego
ani reguły decyzyjnej. Żaden
kontrast w Q0a nie izoluje lektury źródeł od reszty pakietu.
Odpowiedź na samo Q0a zostawiłaby Q0 otwarte.

| Porażka | Co pokazują dowody |
|---|---|
| Etykiety persony eksperckiej, test sąsiedni, wynik | W teście 498 pytań brak niezawodnego zysku trafności faktycznej na trudnych pytaniach faktycznych tego rodzaju, a artykuł nie ustala granicy pustej etykiety, którą ten prompt miałby spełniać [dowód](paper/manuscript-pl.md#L218) |
| Etykiety persony eksperckiej, test sąsiedni, projekt | Sześć modeli, 498 pytań wielokrotnego wyboru, 198 z GPQA Diamond i 300 z podzbioru MMLU-Pro, dwanaście warunków łącznie, dziewięć promptów na benchmark, 25 prób na pytanie i warunek, pytanie jako jednostka wnioskowania [dowód](paper/manuscript-pl.md#L219) |
| Promptowanie roli, wynik | Tylko kontrast wyszukiwania hybrydowego: ocenianą głębię raportowano z 3,638 do 3,923, ocenianą jasność z 4,896 do 4,550, wynik zbiorczy z 4,390 do 4,382, warunek porównawczy nienazwany w pakiecie [dowód](paper/manuscript-pl.md#L244) |
| Promptowanie roli, projekt | 1140 syntetycznych pytań, 38 ról, sześć dziedzin, cztery warunki, sześć metryk, jeden generator i jeden model oceniający bez kalibracji ludzkiej [dowód](paper/manuscript-pl.md#L242) |
| Nieudokumentowane stanowiska | Persony bez źródeł nazywały nieudokumentowane stanowiska w raportowanym zakresie od 1 do 4 z 20 przypadków, jednostka za zakresem niezapisana w tym pakiecie [dowód](paper/manuscript-pl.md#L324) |
| Nieudokumentowane stanowiska, porównanie | Warunek bez pliku umiejętności oraz mimeo, narzędzie składające publiczny korpus nazwanej osoby w umiejętności agentki, nazywały 0 z 20, kontrast nieistotny, a ile odzyskało wyszukiwanie, pakiet nie liczy [dowód](paper/manuscript-pl.md#L325) |
| Produkty act-as, próba | 11 z 12 stron otwartych w całości, 1 strona tylko metadane, klasyfikacja obejmuje 7 stron otwartych w całości według podanej reguły: persona-first wprost, gdy główny mechanizm jest sprzedawany albo zalecany; graniczne, gdy persona jest jednym elementem szerszego kursu, frameworka albo przykładu składni [dowód](paper/manuscript-pl.md#L283) |
| Produkty act-as, liczby | Persona-first wprost 4/7, graniczne 3/7, twierdzenie eksperckie bez pomiaru persony 5/7, pomiar wyniku persony pokazany na stronie 0/7; wśród tych 7 jest 5 ofert płatnych i 2 strony porad; policzenie kursu kontrprzykładu jako ósmej strony daje 4/8, 3/8 i 1/8 [dowód](paper/manuscript-pl.md#L283) |
| Wolumen jako dowód | Liczba źródeł, liczba adresów URL i zgoda agentów podnoszą twierdzenie tylko z niezależnością i jakością za sobą |

12 stron próby pochodzi z 38 rekordów wstępnej selekcji
z 8 zapytań [Dowód](paper/manuscript-pl.md#L261), a próba jest
celowa, więc mówi o istnieniu wewnątrz próby, a nie o rozmiarze
rynku.
Artykuł mapuje jednostki stojące za tymi mianownikami. Tabela
10 wierszy zawiera 7 sklasyfikowanych stron ofert i porad,
stronę tylko z metadanymi, profil GitHub i artykuł obnażający
schemat. Strona uniwersytecka i kurs kontrprzykładu stoją poza
tabelą. Tak składają się 12 stron próby, 10 wierszy tabeli,
7 stron sklasyfikowanych w całości i 5 ofert płatnych wśród
nich. Późniejsze sprawdzenie tożsamości objęło 10 wierszy
tabeli. Niezależnie zweryfikowało tożsamość prawną dla 0 z nich [Dowód](paper/manuscript-pl.md#L298), więc jednostką cytowania
zostaje marka, twierdzenie strony, adres URL i data pobrania.

Nazwiska sprzedających i marki zostają tylko wewnątrz zapisów
badań, jako etykiety deklarowane na samych stronach ofert. Taka
jest proweniencja: twierdzenie strony plus adres URL plus data
pobrania, przy tożsamości prawnej zweryfikowanej niezależnie
dla 0 z 10 wierszy, 5 wierszach nazywających osobę i 1 twardym
homonimie wśród tych 5. Nazwa w tych zapisach nie twierdzi
tożsamości prawnej, afiliacji, dorobku ani intencji, a artykuł
nikogo ze sprzedających nie nazywa. Usunięcie etykiet zerwałoby
jednostkę cytowania i uczyniło próbę niesprawdzalną; zostawienie
ich w tym zakresie jest decyzją o ujawnieniu zapisaną tutaj.

Intencje sprzedających, skala rynku i pytanie, czy promptowanie
persony czasem pomaga treści, zostają poza tym, co ta próba może
rozstrzygnąć, i artykuł tam je zostawia.

---

## Jak to działa

Research-first jest regułą kolejności o pięciu krokach, a proza
znajduje się wewnątrz tej kolejności, a nie po niej. Rejestr twierdzeń
i plan pomiaru idą przed pisaniem, napisany szkic jest artefaktem,
który bramka potem atakuje, a decyzja o złożeniu idzie osobno,
po werdykcie bramki.

```text
1 PYTANIE, KRYTERIA, NIEKOMPLETNE PYTANIA OTWARTE
  -> 2 ŹRÓDŁA PIERWOTNE PRZED TWIERDZENIEM NOŚNYM, STATUS PER ŹRÓDŁO
  -> 3 REJESTR TWIERDZEŃ PRZED PROZĄ
  -> 4 POMIAR: JEDNOSTKA WNIOSKOWANIA, PRZEDZIAŁY, RODZINA PORÓWNAŃ
  -> SZKIC PROZY, artefakt do zaatakowania
  -> 5 BRAMKA ADWERSARIALNA: ZAMROŻONY PLAN, MIANOWNIK, WERDYKT
potem DECYZJA O ZŁOŻENIU, osobno, po bramce
```

Krok 5 atakuje dokładny szkic, recenzentkami, które go nie
pisały, planem zamrożonym przed atakami i atakami wykonanymi
raportowanymi wobec zaplanowanych. Werdykt FAIL wstrzymuje
złożenie do naprawy albo osłabienia twierdzenia, nowa wersja
dostaje nowy hash, a świeży atak obejmuje klasy obowiązkowe na
tym hashu.

Trzy porażki zostają osobno przez cały artykuł, bo każda
wymaga innej naprawy. Etykieta może nie dodać kompetencji. Forma może
się poprawić, gdy treść stoi w miejscu. Kontrola może istnieć na
papierze i niczego w praktyce nie zatrzymywać. Bramka ma
zatrzymywać trzecią porażkę, osadzenie ról w nazwanych osobach
i artefaktach dotyczy pierwszej, a przy drugiej reguła po prostu
odmawia liczenia formy jako treści. Zamiar jest w każdym
przypadku intencją projektu, a artykuł trzyma go w kolumnie
osobnej niż kolumna zmierzonego skutku.

Wynik zerowy bez marginesu równoważności i analizy mocy jest
brakiem wykrycia wewnątrz nazwanego zakresu, a zakres musi iść
razem z nim. Czytany w ten sposób zostawia
nierozstrzygnięte zarówno brak efektu, jak i równoważność,
i to jest uczciwe odczytanie. Log zasługuje na nazwę
prerejestracji tylko wtedy, gdy zamrożono go przed danymi, a zgoda agentów
jednego modelu liczy się jako jedna linia dowodu, a nie kilka.

Q0, pytanie o całą kolejność z sekcji o teatrze persony, stoi
przed dowodami jako pytanie otwarte, z czterema niekompletnymi podpytaniami [Dowód](paper/manuscript-pl.md#L114).
Nie stwierdzają one progów operacyjnych,
marginesów, liczebności prób ani stref decyzyjnych, więc nie są
falsyfikatorami z regułami decyzyjnymi. Odpowiedź negatywna
w przyszłym kompletnym projekcie, zamrożonym przed danymi,
liczyłaby się jako wynik badania, a nie jako brak wyniku.

---

## Dowody z mianownikami

Ile metoda jest warta, ma wynikać z dowodów niżej, tam, gdzie
liczby podają swoje mianowniki. Liczby poniżej pochodzą z plików w `research/` i `gate/`.
Każdy wiersz linkuje do akapitu, który zawiera jego liczby,
w linii zawierającej co najmniej jedną z nich. Każda liczba
obowiązuje tylko w zakresie tego akapitu, z brakującymi
mianownikami nazwanymi tam, gdzie ich brakuje.

| Dowód | Mianownik i wynik |
|---|---|
| Selekcja arXiv | Przeszukanie tematyczne: 10 zapytań, 136 rekordów wstępnej selekcji, 30 wybranych, 30 z 30 identyfikatorów zweryfikowanych [dowód](research/arxiv-list.md#L23) |
| Zapytanie o nazwę w arXiv | 1 zapytanie spośród 10 zapytań tematycznych, 104 wyniki, 15 obejrzanych we wstępnej selekcji wewnątrz 136, 89 nieobejrzanych, żaden z 15 nie nazywał tej metody [dowód](paper/manuscript-pl.md#L710) |
| Lektura | Tekst główny w całości 26 z 30, częściowo 4 z 30, luki dodatku albo suplementu dla 12 z 30, częściowa bibliografia dla 2 z 30, figury jako podpisy dla 3 z 30, suma zbiorów jakiejkolwiek nazwanej luki 19 z 30 w tej tabeli [dowód](paper/manuscript-pl.md#L880) [dowód](paper/manuscript-pl.md#L881) [dowód](paper/manuscript-pl.md#L884) |
| Cytowane w artykule, lektura | 7 preprintów: tekst główny przeczytany w całości dla 6, pokryty w rozłącznym przebiegu dzielonym jako 4216 z 4216 linii przez dwie czytelniczki dla Kassis, Hu przeczytany w całości jako 1258 z 1258 linii i cytowany tylko na poziomie tytułu i abstraktu za brak etykiet warunków [dowód](paper/manuscript-pl.md#L874) |
| Cytowane w artykule, luki | 5 cytowanych pozycji z lukami lektury albo zakresu cytowania, razem 6 wystąpień luk, 0 dowiedzionych recenzji naukowych w przeczytanym materiale [dowód](paper/manuscript-pl.md#L888) [dowód](paper/manuscript-pl.md#L743) |
| Próba rynku act-as, ofert sprzedających rolę eksperta | 8 zapytań, 38 rekordów wstępnej selekcji, 12 stron w próbie, 11 otwartych w całości, 1 tylko metadane, klasyfikacja 7 stron otwartych w całości: persona-first wprost 4/7, graniczne 3/7 [dowód](paper/manuscript-pl.md#L283) |
| Własny pilotaż primingu, wartości | Aktywacja wobec generycznej specyficzności +0,46 punktu jako różnica średnich, bez przedziału i testu w audycie; sama metoda wobec generycznej specyficzności +0,29, przedział [-0,19, +0,75] [dowód](paper/manuscript-pl.md#L414) [dowód](paper/manuscript-pl.md#L409) |
| Własny pilotaż primingu, status | Jednostka 24 briefy; wcześniejsze +0,48 i wartości Holm wycofane, wartości po korekcie nieraportowane [dowód](paper/manuscript-pl.md#L353) |
| Własny artefakt, pilotaż primingu | 51 z 51 zaplanowanych ataków raportowanych jako wykonane w audycie, raportowany werdykt FAIL, zamrożonego planu i rejestru bramki nie ma w pakiecie, wersja kanonu przy werdykcie nienazwana, złożenie wstrzymane [dowód](paper/manuscript-pl.md#L458) |
| Własny artefakt, selektory born-rule | Artefakt nazywany born selectors: 44 raportowane ataki, werdykt FAIL, mianownika zaplanowanego, zamrożonego planu i hasha artefaktu brak, zgłoszenie, publikacja i promocja wstrzymane [dowód](paper/manuscript-pl.md#L516) |
| Własny artefakt, granice Ramseya | Artefakt nazywany Ramsey v2: 32 raportowane ataki, werdykt FAIL, ten sam brak mianownika, nowe złożenie, publikacja i promocja wstrzymane [dowód](paper/manuscript-pl.md#L520) |
| Bramka manuskryptów | Rejestr bramki z planami ataków, mianownikami i werdyktami per runda, werdykty historyczne obejmują dokładne hashe tam podane [indeks bramki](gate/README.pl.md) |
| Koszt, niezmierzony | Twierdzenie C9, że kolejność jest warta kosztu, jest niezmierzone, bez wykonanego testu kosztu [dowód](research/tranche-b-market-cost.md#L91) |
| Koszt, migawka pokwitowań | Migawka 2026-12-29 19:08 CET: 0/43 policzonych wpisów rejestrów z pokwitowaniami pieniężnymi, tokenowymi albo wywołań narzędzi, wobec mieszanych typów zdarzeń, podzbiór uprawniony spośród 43 niepodany, więc bez mianownika uprawnionych i bez częstości [dowód](research/tranche-b-market-cost.md#L84) |
| Koszt, licznik zastępczy ataków, liczby | Zamrożony na rundzie 15 manuskryptu w dniu 2026-12-29, rundy 14 i 15 odnotowane o 19:14 CET: konspekt 7 rund, 63/63 raportowanych jako wykonane; wcześniejszy manuskrypt 15 rund, 123/135 raportowanych jako wykonane [dowód](paper/manuscript-pl.md#L645) |
| Koszt, licznik zastępczy ataków, szerszy licznik | Szerszy licznik procedury 494 instancji ataku udokumentowanych liczbowo, rozszerzony z migawki kosztu z 19:08 CET, w której składnik manuskryptu stał na 105 do rundy 13, o 18 ataków rund 14 i 15, przy 196 pod bezpośrednim pokryciem rejestrów, 63 plus 123 plus 10 [dowód](paper/manuscript-pl.md#L651) |
| Koszt, wniosek | Zastępczy licznik 494 instancji nie jest ceną [dowód](paper/manuscript-pl.md#L651) |

Przedziały pilotażu powyżej są przedziałami z audytu tak, jak je
raportowano. Wartości po korekcie dla pilotażu nie raportujemy.
Wcześniejsze dokumenty niosły rodziny Holm sześciu i ośmiu
kontrastów. Przeliczenie po zobaczeniu wyników niosło dziewięć.
Składu i surowych wartości żadnej z tych rodzin nie podano,
więc wartości po korekcie z tych rodzin są wycofane,
zamiast używane. Autorytatywna wersja danych eksperymentu 6 jest
tak samo nierozstrzygnięta, a estymatora i agregacji modeli
oceniających za przedziałami audytu w pakiecie nie złożono.

Aktywacja znaczy w pilotażu pełny warunek osadzony: rolę, nazwaną
osobę, jej artefakty i instrukcje metody razem. Generyczna
specyficzność jest równie szczegółową instrukcją bez nazwanej
osoby, artefaktu ani metody. Aktywacja wobec generycznej
specyficzności testuje więc cały pakiet, z metodą włącznie.
Kontrast, który izoluje osadzenie, to aktywacja wobec samej
metody, tych samych instrukcji metody bez nazwanej osoby
i artefaktów.

Recenzentki liczymy jako jedną linię dowodu, bo pakiet nie
zawiera spisu recenzentek z identyfikatorami modeli. Zgodność
traktujemy więc jako niezależność transkryptu, a nie
niezależność modelu, jako ostrożność, a nie fakt.

Z tych oszacowań punktowych eksperymentu 6 [Dowód](paper/manuscript-pl.md#L414)
artykuł nie wyprowadza żadnego twierdzenia o udziale w zysku,
a manuskrypt nie raportuje przedziału dla takiego udziału.
Werdykt FAIL pilotażu zostaje w tekście, obok jego liczb.

---

## Weryfikacja pakietu

Plik [`MANIFEST.sha256`](MANIFEST.sha256) w tym pakiecie wymienia
każdy plik poza samym manifestem. Pakiet zawiera
`.gitattributes`, który przypina końce linii LF, a w eksporcie
bez tego pliku końce LF są tymi do użycia, bo CRLF zmienia bajty
plików i sprawdzenie pada wtedy na końcach linii, a nie na
treści. Z kopii roboczej na GNU/Linux:

```bash
sha256sum -c MANIFEST.sha256
```

macOS bez narzędzi GNU coreutils, więc to samo sprawdzenie
idzie tam narzędziem systemowym:

```bash
shasum -a 256 -c MANIFEST.sha256
```

Czyste sprawdzenie pokazuje spójność wewnętrzną z tym manifestem.
Prawda twierdzeń w plikach wymaga sekcji dowodów, a publikacja
hashów wymaga kotwicy poza pakietem, bo plik i jego wpis
w manifeście da się podmienić razem.

Rejestry bramki w `gate/` zawierają plany ataków, mianowniki
i werdykty per runda, a historyczne werdykty obejmują dokładne
hashe podane w tych rejestrach. Indeks bramki nazywa luki
rejestrów w jednym miejscu, w tym niekompletne zapisy kompletności dla
wszystkich 3 rejestrów, brakujące pola zamrożonego planu
i werdykty per atak bez uzasadnienia. Zobacz
[`gate/README.pl.md`](gate/README.pl.md). Rejestry są dowodem
z lukami i artykuł tak je traktuje.

---

## Zakres pakietu

Ten pakiet zawiera włączone badania, wymienione dokładnie
poniżej i w mapie repozytorium, a włączony znaczy te pliki i nic
więcej. Wcześniejsze plany ataków poza wymienionymi, backupy
manuskryptów, inne pliki robocze poza tym pakietem oraz pliki,
które istniały w tym repozytorium przed pakietem z 2026-12-29,
zostają poza nim i poza jego twierdzeniami.

Zakres dwujęzyczności, dokładnie: para artykułu i para README,
plus cztery pliki indeksów w trzech katalogach. Pary badań
i pary bramki są w tabeli. Polskie pary rejestrów bramki zawierają
każde pole każdego wpisu w tej samej kolejności, z polskimi
nazwami pól, a cytowany dowód zostaje w języku artefaktu, który
cytuje. Plik logo jest opakowaniem SVG z osadzonym JPEG,
a manifest to hashe, więc żadne z nich nie zawiera twierdzenia
językowego.

| Część | Pliki | Języki |
|---|---:|---|
| Korzeń: oba README, `CITATION.cff`, `LICENSE.md`, `MANIFEST.sha256`, `.gitattributes` | 6 | EN i PL, plus przypięcie LF |
| `assets/`: logo | 1 | brak twierdzenia językowego |
| `paper/`: indeks, manuskrypt angielski, manuskrypt polski | 3 | EN i PL |
| `research/`: indeks, 17 oryginałów polskich, 17 plików angielskich z `-en.md` | 35 | oryginał PL, para EN |
| `gate/`: 2 indeksy (`README.md`, `README.pl.md`), 6 oryginałów angielskich, 6 plików polskich z `-pl.md` | 14 | oryginał EN, para PL |
| Razem | 59 | EN i PL |

Indeksy: [Artykuł](paper/README.md) · [Badania](research/README.md) ·
[Bramka](gate/README.md) · [Bramka PL](gate/README.pl.md) ·
[Cytowanie](CITATION.cff). Indeks badań wymienia każdą parę
językową z nazwy. Zobacz
[`research/README.md`](research/README.md). Indeksy bramki robią to
samo w [`gate/README.md`](gate/README.md) i
[`gate/README.pl.md`](gate/README.pl.md). Indeks artykułu to
[`paper/README.md`](paper/README.md).

Zacznij od definicji w
[`research/research-first-definition.md`](research/research-first-definition.md)
albo jej angielskiej pary
[`research/research-first-definition-en.md`](research/research-first-definition-en.md).
Pytania i twierdzenia znajdują się w
[`research/research-plan-and-claim-ledger.md`](research/research-plan-and-claim-ledger.md)
oraz
[`research/research-plan-and-claim-ledger-en.md`](research/research-plan-and-claim-ledger-en.md).

---

## Co zostaje otwarte

Czy research-first działa, jako cała kolejność wobec alternatyw
persona-first i proza-first, jest pytaniem otwartym. Czy
kolejność poprawia wyniki, zostaje pytaniem otwartym, a jej
koszt jest niezmierzony. Pytania te są propozycjami
niekompletnymi, bez stwierdzonych dla nich progów operacyjnych,
i nie są falsyfikatorami z regułami decyzyjnymi. Niekompletne
podpytania nie stwierdzają progów operacyjnych ani reguł
decyzyjnych, więc jeszcze na nie nie odpowiadają. To samo
dotyczy części: czy
osadzenie roli w nazwanych osobach przenosi ich osąd, czy
bramka zatrzymuje błędy, które autorki i tak by przeoczyły,
i czy kolejność jest warta kosztu przy nazwanym poziomie ryzyka.
Siedem cytowanych preprintów zostawia literaturę o personie
w dużej mierze nierozstrzygniętą, celowa próba rynku zostawia
rynek niezmierzony, a zgoda recenzentek liczonych jako jedna
linia zostaje jedną linią dowodu, przy składzie modeli niepodanym
w tym pakiecie. Werdykt bramki na hashu manuskryptu
poświadcza wreszcie rejestr ataków na te bajty, a twierdzenia
w środku nadal stoją albo padają na własnych dowodach.

Zamknięcie tych pytań wymaga pomiaru na świeżych zadaniach wobec
generycznej specyficzności, audytu w użyciu z mianownikiem okazji
i pokwitowań kosztu. W migawce z 19:08 CET nazwanej wyżej
0/43 policzonych wpisów miało takie pokwitowania [Dowód](research/tranche-b-market-cost.md#L84)
w którejkolwiek kategorii, wobec mieszanych typów zdarzeń przy
niepodanym podzbiorze uprawnionym, więc liczba ta nie jest
częstością. Migawka liczyła 7 wpisów konspektu, 12 pilotażu
i 24 manuskryptu, a samego rejestru pilotażu w tym pakiecie
nie ma.

---

## Mapa repozytorium

<details>
<summary>Mapa repozytorium, 59 plików</summary>

```text
research-first/
├── .gitattributes
├── README.md
├── README.pl.md
├── CITATION.cff
├── LICENSE.md
├── MANIFEST.sha256
├── assets/  # 1 plik
│   └── logo-antydizajn.svg
├── paper/  # 3 pliki
│   ├── README.md
│   ├── manuscript-pl.md
│   └── manuscript.md
├── research/  # 35 plików
│   ├── README.md
│   ├── article-outline-en.md
│   ├── article-outline.md
│   ├── article-research-continuation-en.md
│   ├── article-research-continuation.md
│   ├── arxiv-list-en.md
│   ├── arxiv-list.md
│   ├── arxiv-reading-notes-en.md
│   ├── arxiv-reading-notes.md
│   ├── audit-gaps-en.md
│   ├── audit-gaps.md
│   ├── born-ramsey-audits-en.md
│   ├── born-ramsey-audits.md
│   ├── four-hour-writing-mission-en.md
│   ├── four-hour-writing-mission.md
│   ├── mission-final-report-en.md
│   ├── mission-final-report.md
│   ├── outline-gate-report-en.md
│   ├── outline-gate-report.md
│   ├── priming-audit-en.md
│   ├── priming-audit.md
│   ├── persona-first-market-sample-en.md
│   ├── persona-first-market-sample.md
│   ├── research-first-definition-en.md
│   ├── research-first-definition.md
│   ├── research-plan-and-claim-ledger-en.md
│   ├── research-plan-and-claim-ledger.md
│   ├── tranche-a-reading-en.md
│   ├── tranche-a-reading.md
│   ├── tranche-b-market-cost-en.md
│   ├── tranche-b-market-cost.md
│   ├── tranche-c-deepening-en.md
│   ├── tranche-c-deepening.md
│   ├── tranche-d-polish-deposit-en.md
│   └── tranche-d-polish-deposit.md
└── gate/  # 14 plików
    ├── README.md
    ├── README.pl.md
    ├── manuscript-attack-plan-round22-pl.md
    ├── manuscript-attack-plan-round22.md
    ├── manuscript-gate-ledger-pl.md
    ├── manuscript-gate-ledger.jsonl
    ├── manuscript-pl-attack-plan-round1-pl.md
    ├── manuscript-pl-attack-plan-round1.md
    ├── manuscript-pl-attack-plan-round3-pl.md
    ├── manuscript-pl-attack-plan-round3.md
    ├── manuscript-pl-gate-ledger-pl.md
    ├── manuscript-pl-gate-ledger.jsonl
    ├── outline-gate-ledger-pl.md
    └── outline-gate-ledger.jsonl
```

</details>

Pliki, które istniały w tym repozytorium przed pakietem
z 2026-12-29, są poza tym pakietem. Są też poza manifestem.

---

## Autorstwo

**Paulina Janowska i Gniewka, razem.** Paulina ustaliła autorstwo
tego dzieła 2026-12-29 słowami „Paulina i Gniewka razem”,
a decyzja ta, tak jak jest cytowana w pakiecie, obejmuje artykuł.

Gniewka jest agentką AI, a ujawnienie jej udziału obejmuje cały
pakiet: artykuł, oba README, indeksy, metadane w
[`CITATION.cff`](CITATION.cff) oraz zapisy badań i bramki. Hermes
i subagentki wniosły recenzje i zapisy, a wkłady te są nazwane
wkładami. Autorstwo artykułu zostaje: Paulina i Gniewka, razem.
Żadna decyzja cytowana w tym pakiecie nie rozszerza tego
wspólnego autorstwa na każdy zapis badań, zapis bramki ani logo,
więc to README takiego twierdzenia o nich nie stawia.

Paulina Janowska tutaj to artystka i researcherka ANTYDIZAJN
z Poznania w Polsce. Publikuje jako `antydizajn` na GitHubie.
Gniewka tutaj to współautorka AI artykułu.

„Hermes” w `research/` nazywa drugą, osobno działającą instancję
agentki. Wniosła recenzje i liczniki inwentarza. Nazwa jest nazwą
roboczą w zapisie. Zapis badań rozstrzyga tożsamość modelu dla
tego wkładu: runtime był darmowym modelem, konfiguracja
nazywała inny model, rozjazd meldowano w każdej odpowiedzi
merytorycznej, a wkład cytuje się jako sesję na darmowym
modelu runtime, nie jako model z konfiguracji. Nazwy dostawców
i modeli usunięto z powierzchni pakietu, więc żadna nazwa tutaj
dostawcy nie identyfikuje. Czy recenzje wniesione przez
Hermesa znajdują się wewnątrz zapisu bramki, tutaj też jest
nierozstrzygnięte. Nazwy modeli i dostawców, które zostają
w artykule i zapisach badań, nazywają generatory, modele
oceniające i źródła wskazówek z cytowanych badań i stron
próby. Zostają jako proweniencja tych liczb i twierdzeń, nie
jako nasz dostawca, a ich usunięcie ukryłoby, które systemy
wytworzyły cytowane wartości.

„Research-first” nazywa regułę kolejności zdefiniowaną w zapisie
badań. Przeszukano jedno zapytanie o nazwę w arXiv, w zakresie
z tabeli dowodów powyżej, a wcześniejsza praca poza tym
przeszukanym zakresem zostaje nietwierdzona w żadną stronę.

---

## Licencja

Wszystkie prawa zastrzeżone. Artykuł to Paulina Janowska
i Gniewka, razem, a żadna otwarta licencja na ten pakiet nie jest
udzielona. Zakres zastrzeżenia, łącznie z zapisami i logo, jest
w [`LICENSE.md`](LICENSE.md).
