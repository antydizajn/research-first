<div align="center">

<img src="assets/logo-antydizajn.svg" alt="ANTYDIZAJN - Paulina Janowska" width="160">

# Research-first

**Paulina Janowska i Gniewka (agentka AI), razem.**

**Status: manuskrypt roboczy, 2026-12-30. Bez zgłoszenia do czasopisma i bez twierdzonego złożenia.**

Artykuł roboczy po polsku i po angielsku, z badaniami
i bramką wymienionymi poniżej.

[Wersja 2026-12-30](#status)
[Licencja: wszystkie prawa zastrzeżone](#licencja)

Research-first to reguła kolejności pracy agentki: najpierw
nazwij, kto robi tę pracę, co te osoby wytworzyły, co pomyliły
i jakie liczby ich praca wytworzyła, potem pisz. Etykieta
persony, na przykład „specjalistka od marketingu”, nie
dostarcza żadnej z tych rzeczy. Ten pakiet zawiera artykuł po
polsku i po angielsku. Zawiera zapis badań. Zawiera zapis bramki
też, z pytaniami otwartymi postawionymi przed dowodami.

[English](README.md) · **Polski** ·
[Artykuł PL](paper/manuscript-pl.md) · [Artykuł EN](paper/manuscript.md) ·
[Problem](#problem) · [Jak to działa](#jak-to-działa) ·
[Dowody](#dowody-z-mianownikami) · [Status](#status)

</div>

---

## Status

Status na 2026-12-30, dla wersji spakowanej tutaj: manuskrypt roboczy,
bez zgłoszenia do czasopisma i bez twierdzonego złożenia dla tej wersji. Autorkami artykułu są Paulina Janowska i Gniewka, razem,
w obu językach.

Zapis bramki leży w `gate/`; [`MANIFEST.sha256`](MANIFEST.sha256)
wymienia hash każdego pozostałego pliku tak, jak jest spakowany.
Werdykty historyczne obejmują dokładne hashe zapisane w rejestrach.

---

## Problem

O 23:40 założycielka prosi o plan wejścia
na rynek: „jesteś specjalistką od marketingu”.
Wracają płynne kanały. Klientka zostaje poza planem. Nieudana
premiera zostaje poza nim. Liczby z jej sklepu zostają poza nim też. Scena
wymyślona, wariant otwarcia manuskryptu.
Brakujące części to praca, którą etykieta
miała dostarczyć.

Paulina Janowska nazwała ten wzorzec teatrem persony: w jej
definicji etykieta jest kostiumem bez aktorki w środku. Próba
rynku poniżej daje wzorcowi mianownik. Z 12 stron próby 11
otwarto w całości, a 1 oddała tylko metadane, klasyfikacja zaś
objęła 7 stron otwartych w całości, wśród nich 5 ofert płatnych
i 2 strony porad. Strona tylko z metadanymi niosła cenę
w metadanych i została poza klasyfikacją, więc liczy się osobno,
zamiast wchodzić do sklasyfikowanych ofert.

Research-first odwraca kolejność pracy. Agentka najpierw nazywa,
kto robi tę pracę. Nazywa, co te osoby wytworzyły. Nazywa, co
pomyliły, potem zapisuje liczby, które ich praca wytworzyła. Pisanie idzie po
tym, a jego zadaniem jest raportować badania, łącznie z miejscami,
gdzie dowód się kończy.

Dowód stoi więc przed twierdzeniem i musi móc zatrzymać
twierdzenie przed złożeniem. To jest reguła, którą artykuł
proponuje, postawiona jako reguła. Zmierzonej gwarancji
tu nie ma, bo nasza własna praca zawiera tę porażkę.
Twierdzenia weszły do prozy mocniejsze, niż pozwalał dowód.
W przypadku pilotażu podsumowanie audytu raportuje 51 z 51 zaplanowanych ataków wykonanych [Dowód](paper/manuscript-pl.md#L445)
i werdykt FAIL przy wstrzymanym złożeniu. Zamrożonego planu
i rejestru bramki tego audytu w tym pakiecie brakuje, więc
przypadek pokazuje mechanizm zatrzymania jako zdarzenie
podane tak mocno, jak pozwalają dowody.

---

## Teatr persony

Artykuł zostawia słabsze twierdzenie warunkowe i nazywa jego
status wprost: slogan „persona daje formę, badania dają treść”
jest hipotezą roboczą, nietestowaną jako całość. Promptowanie
persony może wymieniać jedną ocenianą cechę powierzchni na inną,
a przeczytane tu badania przemawiają tylko słabo przeciw
twierdzeniu, że jest puste w każdym przypadku. Trzy odmowy stoją wprost.
Sloganu nikt nie testował bezpośrednio. Badania wprost na trafności treści
nie ma w cytowanej literaturze, części testowane osobno niżej. Zmierzonego
kontrprzykładu też nie ma, jest kierunek i nierozstrzygnięta tożsamość promptu.

Pytanie główne, Q0, jest szersze niż slogan. Porównuje całe
kolejności: czy research-first, z bramką, która ma konsekwencje,
zmienia wyniki pracy w porównaniu z kolejnością persona-first
i proza-first, czy zmienia tylko język sprawozdania? Pytanie otwarte Q0a pyta o pakiet aktywacji kontra generyczna
specyficzność oraz o osadzenie kontra sama metoda. Generyczna
specyficzność znaczy równie szczegółowe instrukcje bez nazwanej
osoby, artefaktu ani metody; aktywacja znaczy pełny warunek
osadzony: rolę i nazwaną osobę razem z artefaktami i metodą; sama
metoda znaczy instrukcje metody bez osoby i artefaktów. Propozycja
zostaje otwarta, z limitami pod Co zostaje
otwarte. Żaden
kontrast w Q0a nie izoluje lektury źródeł od reszty pakietu.
Odpowiedź na samo Q0a zostawiłaby Q0 otwarte.

| Porażka | Co pokazują dowody |
|---|---|
| Etykiety persony eksperckiej, test sąsiedni, wynik | W teście 498 pytań brak niezawodnego zysku trafności faktycznej na trudnych pytaniach faktycznych tego rodzaju, a artykuł nie ustala granicy pustej etykiety, którą ten prompt miałby spełniać [dowód](paper/manuscript-pl.md#L214) |
| Etykiety persony eksperckiej, test sąsiedni, projekt | Sześć modeli, 498 pytań wielokrotnego wyboru, 198 z GPQA Diamond i 300 z podzbioru MMLU-Pro, dwanaście warunków łącznie, dziewięć promptów na benchmark, 25 prób na pytanie i warunek, pytanie jako jednostka wnioskowania [dowód](paper/manuscript-pl.md#L215) |
| Promptowanie roli, wynik | Od warunku bazowego do wyszukiwania hybrydowego: ocenianą głębię podano z 3,638 do 3,923, ocenianą jasność z 4,896 do 4,550, wynik zbiorczy z 4,390 do 4,382 [dowód](paper/manuscript-pl.md#L240) |
| Promptowanie roli, projekt | 1140 syntetycznych pytań, 38 ról, sześć dziedzin, cztery warunki, sześć metryk, jeden generator i jeden model oceniający bez kalibracji ludzkiej [dowód](paper/manuscript-pl.md#L238) |
| Przekłamane udokumentowane stanowiska | Persony z pamięci modelu przekłamywały udokumentowane stanowisko w podanym zakresie od 1 do 4 z 20 odpowiedzi pod każdym sędzią [dowód](paper/manuscript-pl.md#L313) |
| Przekłamane udokumentowane stanowiska, porównanie | Warunek bez pliku umiejętności oraz mimeo, narzędzie składające publiczny korpus nazwanej osoby w umiejętności agentki, były na poziomie 0 z 20, kontrast nieistotny, a ile odzyskało wyszukiwanie, pakiet nie liczy [dowód](paper/manuscript-pl.md#L315) |
| Produkty act-as, próba | 11 z 12 stron otwartych w całości, 1 strona tylko metadane.<br>Klasyfikacja obejmuje 7 stron otwartych w całości według podanej reguły: persona-first wprost, gdy główny mechanizm jest sprzedawany albo zalecany; graniczne, gdy persona jest jednym elementem szerszego kursu, frameworka albo przykładu składni [dowód](paper/manuscript-pl.md#L276) |
| Produkty act-as, liczby | Persona-first wprost od 3/7 do 4/7 zależnie od klasyfikatora, graniczne od 4/7 do 3/7, druga klasyfikacja nieślepa, zgodność 6/7, twierdzenie eksperckie bez pomiaru persony 5/7, pomiar wyniku persony pokazany na stronie 0/7; wśród tych 7 jest 5 ofert płatnych i 2 strony porad; policzenie kursu kontrprzykładu jako ósmej strony daje wprost od 3/8 do 4/8, graniczne od 4/8 do 3/8 i kontrprzykład 1/8 [dowód](paper/manuscript-pl.md#L276) |
| Wolumen jako dowód | Liczba źródeł, liczba adresów URL i zgoda agentów podnoszą twierdzenie tylko z niezależnością i jakością za sobą |

12 stron próby pochodzi z 38 rekordów wstępnej selekcji
z 8 zapytań [Dowód](paper/manuscript-pl.md#L254), a próba jest
celowa, więc mówi o istnieniu wewnątrz próby. Rozmiaru
rynku nie mierzy.
Artykuł mapuje jednostki stojące za tymi mianownikami. Tabela
10 wierszy zawiera 7 sklasyfikowanych stron ofert i porad plus
stronę tylko z metadanymi. Profil GitHub i artykuł obnażający schemat
domykają tabelę. Strona uniwersytecka i kurs kontrprzykładu stoją poza
tabelą. Tak składają się 12 stron próby i 10 wierszy tabeli.
Siedem stron sklasyfikowano w całości, z 5 ofertami płatnymi wśród
nich. Późniejsze sprawdzenie tożsamości objęło 10 wierszy
tabeli. Niezależnie zweryfikowało tożsamość prawną dla 0 z nich [Dowód](paper/manuscript-pl.md#L288), więc jednostką cytowania
zostaje marka i twierdzenie strony, z adresem URL i datą pobrania.

Nazwiska sprzedających i marki zostają tylko wewnątrz zapisów
badań, jako etykiety deklarowane na samych stronach ofert. Taka
jest proweniencja: twierdzenie strony plus adres URL plus data
pobrania, przy tożsamości prawnej zweryfikowanej niezależnie dla 0 z 10 wierszy; 5
wierszy nazywa osobę, a wśród tych 5 jest 1 twardy homonim. Nazwa w tych zapisach nie twierdzi
tożsamości prawnej, afiliacji, dorobku ani intencji, a artykuł
nikogo ze sprzedających nie nazywa. Usunięcie etykiet zerwałoby
jednostkę cytowania i uczyniło próbę niesprawdzalną; zostawienie
ich w tym zakresie jest decyzją o ujawnieniu zapisaną tutaj.

Intencje sprzedających zostają poza tym, co ta próba może
rozstrzygnąć. Skala rynku zostaje poza tym. Czy promptowanie
persony czasem pomaga treści, zostaje poza tym też.

---

## Jak to działa

Research-first jest regułą kolejności o pięciu krokach, a proza
znajduje się wewnątrz tej kolejności. Po niej proza nie stoi. Rejestr twierdzeń
i plan pomiaru idą przed pisaniem, napisany szkic jest artefaktem,
który bramka potem atakuje, a decyzja o złożeniu idzie osobno,
po werdykcie bramki.

```text
1 PYTANIE, KRYTERIA, NIEKOMPLETNE PYTANIA OTWARTE
  -> 2 ŹRÓDŁA PIERWOTNE PRZED TWIERDZENIEM GŁÓWNYM, STATUS PER ŹRÓDŁO
  -> 3 REJESTR TWIERDZEŃ PRZED PROZĄ
  -> 4 POMIAR: JEDNOSTKA WNIOSKOWANIA, PRZEDZIAŁY, RODZINA PORÓWNAŃ
  -> SZKIC PROZY, artefakt do zaatakowania
  -> 5 BRAMKA ATAKU: ZAMROŻONY PLAN, MIANOWNIK, WERDYKT
potem DECYZJA O ZŁOŻENIU, osobno, po bramce
```

Krok 5 atakuje dokładny szkic. Recenzentki go nie pisały, plan
zamrożono przed atakami, a ataki wykonane podano na tle
zaplanowanych. Werdykt FAIL wstrzymuje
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
jednego modelu liczy się jako jedna linia dowodu. Kilku linii tu nie ma.

Q0, pytanie o całą kolejność z sekcji o teatrze persony, stoi
przed dowodami jako pytanie otwarte, z czterema niekompletnymi podpytaniami [Dowód](paper/manuscript-pl.md#L112).
Nie stwierdzają one progów operacyjnych,
marginesów, liczebności prób ani stref decyzyjnych, więc nie są
falsyfikatorami z regułami decyzyjnymi. Odpowiedź negatywna
w przyszłym kompletnym projekcie, zamrożonym przed danymi,
liczyłaby się jako wynik badania. Porażką w wytworzeniu
wyniku by nie była.

---

## Dowody z mianownikami

Ile metoda jest warta, ma wynikać z dowodów niżej, tam, gdzie
liczby podają swoje mianowniki. Liczby poniżej pochodzą z plików w `research/` i `gate/`.
Każdy wiersz linkuje do akapitu, który zawiera jego liczby,
w linii zawierającej co najmniej jedną z nich. Każda liczba obowiązuje w swoim akapicie; brakujące mianowniki są
nazwane.

| Dowód | Mianownik i wynik |
|---|---|
| Selekcja arXiv | Przeszukanie tematyczne: 10 zapytań, 136 rekordów wstępnej selekcji, 30 wybranych, 30 z 30 identyfikatorów zweryfikowanych [dowód](research/arxiv-list.md#L23) |
| Zapytanie o nazwę w arXiv | 1 zapytanie spośród 10 zapytań tematycznych, 104 wyniki, 15 obejrzanych we wstępnej selekcji wewnątrz 136, 89 nieobejrzanych, żaden z 15 nie nazywał tej metody [dowód](paper/manuscript-pl.md#L695) |
| Lektura | Tekst główny w całości 26 z 30, częściowo 4 z 30.<br>Luki dodatku albo suplementu dla 12 z 30, częściowa bibliografia dla 2 z 30, figury jako podpisy dla 3 z 30, suma zbiorów jakiejkolwiek nazwanej luki 19 z 30 w tej tabeli [dowód](paper/manuscript-pl.md#L885) [dowód](paper/manuscript-pl.md#L886) [dowód](paper/manuscript-pl.md#L889) |
| Cytowane w artykule, lektura | 7 cytowanych prac: tekst główny przeczytany w całości dla 6.<br>Pokryty w rozłącznym przebiegu dzielonym przez dwie czytelniczki dla Kassis, Hu przeczytany w całości i cytowany tylko na poziomie tytułu i abstraktu za brak etykiet warunków [dowód](paper/manuscript-pl.md#L890) |
| Cytowane w artykule, luki i status recenzji | 5 cytowanych pozycji z lukami lektury albo zakresu cytowania, razem 6 wystąpień luk; status recenzji sprawdzony 2026-12-30: 2 z 7 prac w materiałach EMNLP, 1 z 7 przyjęcie warsztatowe, 1 z 7 zgłoszona do recenzji naukowej bez pokazanego przyjęcia, 3 z 7 bez zapisu przyjęcia w sprawdzonym materiale [dowód](paper/manuscript-pl.md#L893) [dowód](paper/manuscript-pl.md#L728) |
| Próba rynku act-as, ofert sprzedających rolę eksperta | 8 zapytań, 38 rekordów wstępnej selekcji, 12 stron w próbie, 11 otwartych w całości, 1 tylko metadane, klasyfikacja 7 stron otwartych w całości: persona-first wprost od 3/7 do 4/7 zależnie od klasyfikatora, graniczne od 4/7 do 3/7, zgodność 6/7 nieślepa [dowód](paper/manuscript-pl.md#L276) |
| Własny pilotaż primingu, wartości | Wartości audytu eksperymentu 6: aktywacja kontra generyczna specyficzność +0,46 punktu jako różnica średnich, bez przedziału i testu w audycie; sama metoda kontra generyczna specyficzność +0,29, przedział [-0,19, +0,75] [dowód](paper/manuscript-pl.md#L402) [dowód](paper/manuscript-pl.md#L397) |
| Własny pilotaż primingu, status, eksploracyjny, FAIL | Jednostka 24 briefy; wcześniejsze +0,48 i wartości Holm wycofane, wartości po korekcie niepodane [dowód](paper/manuscript-pl.md#L343) |
| Własny artefakt, pilotaż primingu | 51 z 51 zaplanowanych ataków podanych jako wykonane w audycie, podany werdykt FAIL, zamrożonego planu i rejestru bramki nie ma w pakiecie, wersja kanonu przy werdykcie nienazwana, złożenie wstrzymane [dowód](paper/manuscript-pl.md#L445) |
| Własny artefakt, selektory born-rule | Artefakt nazywany born selectors: 44 podane ataki, werdykt FAIL, mianownika zaplanowanego, zamrożonego planu i hasha artefaktu brak, zgłoszenie, publikacja i promocja wstrzymane [dowód](paper/manuscript-pl.md#L503) |
| Własny artefakt, granice Ramseya | Artefakt nazywany Ramsey v2: 32 podane ataki, werdykt FAIL, ten sam brak mianownika, nowe złożenie, publikacja i promocja wstrzymane [dowód](paper/manuscript-pl.md#L507) |
| Bramka manuskryptów | Rejestr bramki z planami ataków, mianownikami i werdyktami per runda, werdykty historyczne obejmują dokładne hashe tam podane [indeks bramki](gate/README.pl.md) |
| Koszt, niezmierzony | Twierdzenie C9, że kolejność jest warta kosztu, jest niezmierzone, bez wykonanego testu kosztu [dowód](research/tranche-b-market-cost.md#L91) |
| Koszt, migawka pokwitowań | Migawka 2026-12-29 19:08 CET: 0/43 policzonych wpisów rejestrów z pokwitowaniami pieniężnymi, tokenowymi albo wywołań narzędzi, przy mieszanych typach zdarzeń, podzbiór uprawniony spośród 43 niezapisany, więc bez mianownika uprawnionych i bez częstości [dowód](research/tranche-b-market-cost.md#L84) |
| Koszt, licznik zastępczy ataków, liczby | Zamrożony na rundzie 15 manuskryptu w dniu 2026-12-29, rundy 14 i 15 odnotowane o 19:14 CET: konspekt 7 rund, 63/63 podanych jako wykonane; wcześniejszy manuskrypt 15 rund, 123/135 podanych jako wykonane [dowód](paper/manuscript-pl.md#L630) |
| Koszt, licznik zastępczy ataków, szerszy licznik | Szerszy licznik procedury 494 instancji ataku udokumentowanych liczbowo, rozszerzony z migawki kosztu z 19:08 CET, w której składnik manuskryptu stał na 105 do rundy 13, o 18 ataków rund 14 i 15, przy 196 pod bezpośrednim pokryciem rejestrów, 63 plus 123 plus 10 [dowód](paper/manuscript-pl.md#L635) |
| Koszt, wniosek | Zastępczy licznik 494 instancji nie jest ceną [dowód](paper/manuscript-pl.md#L635) |

Przedziały pilotażu powyżej są przedziałami z audytu tak, jak je
podano. Wartości po korekcie dla pilotażu nie podajemy.
Wcześniejsze dokumenty niosły rodziny Holm sześciu i ośmiu
kontrastów. Przeliczenie po zobaczeniu wyników niosło dziewięć.
Składu i surowych wartości żadnej z tych rodzin nie podano,
więc wartości po korekcie z tych rodzin są wycofane,
zamiast używane. Autorytatywna wersja danych eksperymentu 6 jest
tak samo nierozstrzygnięta, a estymatora i agregacji modeli
oceniających za przedziałami audytu w pakiecie nie złożono.

Aktywacja znaczy w pilotażu pełny warunek osadzony: rolę i nazwaną
osobę razem z jej artefaktami i instrukcjami metody. Generyczna
specyficzność jest równie szczegółową instrukcją bez nazwanej
osoby, artefaktu ani metody. Aktywacja kontra generyczna
specyficzność testuje więc cały pakiet, z metodą włącznie.
Kontrast, który izoluje osadzenie, to aktywacja kontra sama
metoda, tych samych instrukcji metody bez nazwanej osoby
i artefaktów.

Recenzentki liczymy jako jedną linię dowodu, bo pakiet nie
zawiera spisu recenzentek z identyfikatorami modeli. Zgodność
traktujemy więc jako niezależność transkryptu. Niezależność modelu
nie jest stwierdzona, a skład modeli ostrożnością zamiast faktu.

Z tych oszacowań punktowych eksperymentu 6 [Dowód](paper/manuscript-pl.md#L402)
artykuł nie wyprowadza żadnego twierdzenia o udziale w zysku,
a manuskrypt nie raportuje przedziału dla takiego udziału.
Werdykt FAIL pilotażu zostaje w tekście, obok jego liczb.

---

## Weryfikacja pakietu

Plik [`MANIFEST.sha256`](MANIFEST.sha256) w tym pakiecie wymienia
każdy plik poza samym manifestem. Pakiet zawiera
`.gitattributes`, który przypina końce linii LF, a w eksporcie
bez tego pliku końce LF są tymi do użycia, bo CRLF zmienia bajty
plików i sprawdzenie pada wtedy na końcach linii. Treści
to nie dotyczy. Z kopii roboczej na GNU/Linux:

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

Rejestry bramki w `gate/` zawierają plany ataków z mianownikami.
Werdykty per runda stoją tam też, a historyczne werdykty obejmują dokładne
hashe podane w tych rejestrach. Indeks bramki nazywa luki
rejestrów w jednym miejscu, w tym niekompletne zapisy kompletności dla
wszystkich 3 rejestrów. Brakujące pola zamrożonego planu i gołe
werdykty per atak stoją tam też. Zobacz
[`gate/README.pl.md`](gate/README.pl.md). Rejestry są dowodem
z lukami i artykuł tak je traktuje.

---

## Zakres pakietu

Ten pakiet zawiera włączone badania, wymienione dokładnie
poniżej i w mapie repozytorium, a włączony znaczy te pliki i nic
więcej. Wcześniejsze plany ataków poza wymienionymi i backupy
manuskryptów zostają poza pakietem. Inne pliki robocze też, razem
z plikami sprzed pakietu z 2026-12-29 w tym repozytorium. Twierdzenia
pakietu ich nie obejmują.

Zakres dwujęzyczności, dokładnie: para artykułu i para README,
plus cztery pliki indeksów w trzech katalogach. Pary badań
i pary bramki są w tabeli. Polskie pary rejestrów bramki zawierają
każde pole każdego wpisu w tej samej kolejności, z polskimi
nazwami pól, a cytowany dowód zostaje w języku artefaktu, który
cytuje. Plik logo jest opakowaniem SVG z osadzonym rastrem JPEG,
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

Czy research-first działa, jako cała kolejność w porównaniu z alternatywami
persona-first i proza-first, jest pytaniem otwartym. Czy
kolejność poprawia wyniki, zostaje pytaniem
otwartym, a pytanie o koszt zostaje
otwarte razem z nim. Pytania te zostają
propozycjami niekompletnymi, z limitami
podanymi wyżej. To samo dotyczy
części:
czy
osadzenie roli w nazwanych osobach przenosi ich osąd, czy
bramka zatrzymuje błędy, które autorki i tak by przeoczyły,
i czy kolejność jest warta kosztu przy nazwanym poziomie ryzyka.
Siedem cytowanych prac, w tym 2 w materiałach EMNLP i 1 przyjęta
na warsztat, nadal zostawia literaturę o personie w dużej mierze
nierozstrzygniętą w pytaniach, które stawia ten artykuł, bo
przyjęcie to nie rozstrzygnięcie, a cytowane wyniki zostają
warunkowe i częściowo w napięciu, celowa próba rynku zostawia
rynek niezmierzony, a zgoda recenzentek liczonych jako jedna
linia zostaje jedną linią dowodu, przy składzie modeli niepodanym
w tym pakiecie. Werdykt bramki na hashu manuskryptu
poświadcza wreszcie rejestr ataków na te bajty, a twierdzenia
w środku nadal stoją albo padają na własnych dowodach.

Zamknięcie tych pytań wymaga pomiaru na świeżych zadaniach kontra
generyczna specyficzność, audytu w użyciu z mianownikiem okazji
i pokwitowań kosztu. W migawce z 19:08 CET nazwanej wyżej
0/43 policzonych wpisów miało takie pokwitowania [Dowód](research/tranche-b-market-cost.md#L84)
w którejkolwiek kategorii, na tle mieszanych typów zdarzeń przy niezapisanym podzbiorze uprawnionym, więc liczba ta nie jest
częstością. Migawka liczyła 7 wpisów konspektu. Liczyła 12 wpisów
pilotażu. Liczyła 24 wpisy manuskryptu, a rejestr pilotażu stoi
poza tym pakietem.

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

Hermes, druga osobno działająca instancja agentki, wniosła
recenzje. Hermes wniósł liczniki inwentarza też. Wkłady te są nazwane wkładami; autorstwo artykułu
zostaje: Paulina Janowska i Gniewka, razem.

„Research-first” nazywa regułę kolejności zdefiniowaną w zapisie
badań. Przeszukano jedno zapytanie o nazwę w arXiv, w zakresie
z tabeli dowodów powyżej, a wcześniejsza praca poza tym
przeszukanym zakresem zostaje nietwierdzona w żadną stronę.

---

## Licencja

Wszystkie prawa zastrzeżone. Artykuł to Paulina Janowska
i Gniewka, razem, a żadna otwarta licencja na ten pakiet nie jest
udzielona. Zakres zastrzeżenia jest w [`LICENSE.md`](LICENSE.md).
Zapisy siedzą w tym zakresie. Logo siedzi w nim też.
