# Naprawa mocy Q0, transza B

Autorki: Paulina Janowska i Gniewka (agentka AI, współautorka).
Status: projekt naprawy, nie protokół i nic zamrożonego. Nie
zmienia nic w PROTOCOL-v12-EN.md, README.md ani
benchmark-plan-v12.json. Przyjęcie tego projektu wymaga protokołu
i planu v13 napisanych przed danymi potwierdzającymi, bo zmienia
populację zadań, zestaw ramion, liczbę powtórzeń, zestaw kontrastów
potwierdzających i projekt etykietowania. Kod: power-repair.py.
Wyjście: power-repair-results.json. Każda liczba poniżej jest
przepisana z tego wyjścia albo z komórek planu v12 nazwanych
obok niej.

## Diagnoza: komórka minimalnej mocy to nie efekt 10 pp

Podłoga planowania v12 stoi na 6 nazwanych komórkach decyzyjnych
BCa, 4000 prób na komórkę. Ich moce to 0,0357, 0,0345, 0,0915,
0,0820, 0,2735 i 0,2410. Minimum to 0,0345, a podłoga to to
minimum minus dodatek 0,010, czyli 0,024. Cztery najniższe
komórki mają wspólną konstrukcję: nominalna delta 40, 0, 0, 0 pp
na 4 kategorie, nominalna średnia 10 pp skupiona w 1 kategorii.
W 2 analitycznie najgorszych komórkach ta kategoria ma średnią
bazową 0,90, więc przycięcie na 1,0 niszczy przesunięcie przed
jakimkolwiek szumem próbkowania: średnie oszacowania w planie to
1,493 pp i 1,398 pp, nie 10 pp. Dwie wewnętrzne komórki skupione
realizują 2,947 pp i 2,705 pp. Żadne wykonalne n nie naprawia
zrealizowanego efektu 1,4 pp: w symulacji naprawy, która używa
niezależnych przebiegów i jest przez to górnym ograniczeniem
wobec komórki v12 z korelacją przebiegów 1,0, moc w starej
najgorszej komórce to 0,0704 przy 120 zadaniach i 0,1731 przy
480 zadaniach, po 20000 prób, zrealizowane przesunięcie latentne
1,49 pp. Poczwórna siatka kupuje 0,10 mocy. Wada to populacja
estymandu, nasycona kategoria niosąca cały nominalny efekt, a
dopiero potem wielkość próby. Naprawa, która tylko podnosi n
wewnątrz starego pudełka, to droższy sposób na pozostanie bez
mocy, a naprawa zawężająca populację musi to powiedzieć wprost i
nie wolno jej cytować mocy nad starym pudełkiem.

Druga wada to kształt kosztu. Siatka v12 to 120 zadań, 4 ramiona,
3 powtórzenia, 1440 przebiegów, każdy przebieg etykietowany
podwójnie: 2880 etykiet siatki plus 240 etykiet za 120 przebiegów
pretestu kappa etykietowanych podwójnie, razem 3120 etykiet przed
rozstrzyganiem sporów, etykietowaniem szkiców, etykietowaniem
kalibracji i autorstwem zadań. Suma audytowa podana dla tej
transzy to 13056 minut ludzkich. Jej rozkład nie jest podany w
PROTOCOL-v12-EN.md, README.md ani benchmark-plan-v12.json, więc
ten plik jej nie przelicza od nowa. Jedną tożsamość arytmetyczną
warto nazwać bez twierdzenia o pochodzeniu: 3264 etykiety po
4 minuty to dokładnie 13056 minut, a 3264 to powyższa liczba
etykiet v12 plus rozstrzyganie 10 procent z 1440 podwójnie
etykietowanych przebiegów. Czy suma audytowa powstała w ten
sposób, nie wynika z plików czytanych w tej transzy.

## Projekt naprawy

1. Populacja kalibrowana, nazwana zmianą populacji. Średnia
   bazowa każdej kategorii w ramieniu B jest kalibrowana do
   przedziału 0,45 do 0,75, cel 0,50 do 0,70, zweryfikowana na
   rozłącznych zadaniach kalibracyjnych przed zamrożeniem.
   Kategoria na poziomie 0,90 jest poza naprawioną populacją z
   projektu. Twierdzenie po naprawie dotyczy zadań o
   kalibrowanej trudności, nigdy pudełka v12.
2. Projekt sparowany zostaje i pracuje. Te same zadania biegną w
   każdym ramieniu, estymand to średnia o równych wagach kategorii
   z sparowanych różnic na zadanie w 4 kategoriach, a symulowana
   decyzja to dolna granica dwustronnego przedziału 95 procent
   powyżej 0.
3. Jeden kontrast potwierdzający. A minus B przy alfa 0,05 to
   jedyne twierdzenie potwierdzające. A minus D, konsekwencja
   bramki, jest szacowane na tych samych zadaniach i raportowane
   z przedziałem jako eksploracyjne, bez etykiety przewagi,
   równoważności ani szkody. Ramię C wypada z tego etapu, więc
   pytanie o prose-first jest odroczone, nie rozstrzygnięte. Cena
   odmowy tego cięcia jest zmierzona poniżej: 3 kontrasty
   potwierdzające pod Holmem potrzebują 232 zadań tam, gdzie
   1 kontrast potrzebuje 176 w scenariuszu robust przy nominalnych
   10 pp i 2 powtórzeniach, a scenariusze wiążące potrzebowałyby
   więcej niż 232, czego nie symulowano.
4. Więcej zadań, mniej powtórzeń. 200 zadań, 50 na kategorię,
   2 powtórzenia na zadanie i ramię, ramiona A, B i D: 1200
   przebiegów wobec 1440 w v12, na 200 zadaniach wobec 120.
   Liczba 200 to zadania kompletne; zobowiązana pula musi ją
   przekraczać, bo zadania niekompletne nie liczą się do 200.
5. Mniejsza próba etykiet z audytem, nie ślepe zaufanie. Każdy
   przebieg dostaje 1 zamaskowaną etykietę. Warstwowe losowe
   30 procent przebiegów, 360 z 1200, dostaje drugą zamaskowaną
   etykietę, spory wewnątrz audytu są rozstrzygane, a pretest
   kappa 120 przebiegów zostaje etykietowany podwójnie. Osoby
   etykietujące są losowane i bilansowane między ramionami i
   kategoriami, zamaskowane jak w v12. Zabezpieczenie jest
   zamrożone przed odmaskowaniem: jeśli bramka zgodności albo
   kappa audytu padnie, pozostałe przebiegi są etykietowane
   podwójnie przed odsłonięciem ramion, po koszcie podwójnego
   etykietowania z tabeli poniżej. Pojedyncze etykietowanie jest
   wliczone w symulację mocy jako niezależne odwrócenia etykiet z
   prawdopodobieństwem 0,02 na przebieg, scenariusz label_error,
   i ten scenariusz jest wiążący dla n.

## Metoda symulacji i mianowniki

Poprawność bazowa zadania w ramieniu B ma rozkład Beta o średniej
i sd kategorii ze scenariusza. Prawdopodobieństwo ramienia A to
baza plus delta scenariusza, plus niezależny szum ramienia tam,
gdzie nazwany, przycięte do przedziału 0 do 1. Liczby poprawnych
przebiegów są dwumianowe na powtórzeniach. Błąd standardowy
decyzji budują 4 wariancje sparowanych różnic wewnątrz kategorii.
Szukanie: 4000 prób na kandydujące n, start w pobliżu nawiasu z
momentów pilotażowych. Weryfikacja: 20000 prób na świeżym
strumieniu przy raportowanym n, podbijane o 2 zadania na kategorię,
aż weryfikacja też osiągnie 0,80. Ziarna 20261231 dla szukania,
20270101 dla weryfikacji, 20270102 dla sprawdzenia bootstrap.
Błąd Monte Carlo przy mocy 0,80 i 20000 prób to około 0,0028,
wypisany przy każdym wierszu w JSON. Delta jest nominalna przed
przycięciem; zrealizowane przesunięcie latentne stoi obok każdej
mocy, żeby przycięty efekt nigdy nie był cytowany w rozmiarze
nominalnym.

Scenariusze. Base: średnie 0,65 w 4 z 4 kategorii, sd 0,18, szum
ramienia 0, delta jednorodna. Robust: średnie 0,55, 0,65, 0,60,
0,70, sd 0,215, szum ramienia sd 0,10 na ramię, delta jednorodna.
Heterogeneous calibrated: średnie 0,65, sd 0,18, szum ramienia
0,10, delta dzielona 2,5, 0,5, 0,5, 0,5 razy docelowa średnia,
skupiona, ale bez nasyconej kategorii. Label error: scenariusz
robust plus odwrócenia etykiet 0,02 na przebieg w każdym ramieniu.

## Wymagane n dla mocy co najmniej 0,80

Zadania łącznie, równo na kategorię, 1 kontrast potwierdzający,
wykrycie różnicy powyżej 0. Moc to moc weryfikacyjna przy tym n,
20000 prób.

| Scenariusz | Delta nominalna | Zrealizowane przesunięcie | Powtórzenia 1: n, moc | Powtórzenia 2: n, moc |
| --- | --- | --- | --- | --- |
| base | 10 pp | 9,78 pp | 296, 0,806 | 152, 0,811 |
| base | 15 pp | 14,27 pp | 136, 0,820 | 72, 0,846 |
| robust | 10 pp | 9,13 pp | 336, 0,808 | 176, 0,815 |
| robust | 15 pp | 13,31 pp | 152, 0,812 | 80, 0,815 |
| heterogeneous calibrated | 10 pp | 8,86 pp | 368, 0,811 | 192, 0,806 |
| heterogeneous calibrated | 15 pp | 12,31 pp | 184, 0,818 | 96, 0,811 |
| label error | 10 pp | 9,13 pp latentnie, 8,77 pp średnie oszacowanie | 376, 0,808 | 200, 0,814 |
| label error | 15 pp | 13,31 pp latentnie, 12,80 pp średnie oszacowanie | 176, 0,822 | 88, 0,804 |

Powtórzenia 3, dla odniesienia: robust 10 pp potrzebuje 128 zadań
przy mocy 0,817, base 10 pp potrzebuje 104 zadań przy 0,824,
robust 15 pp potrzebuje 56 zadań przy 0,812, base 15 pp
potrzebuje 48 zadań przy 0,843. Powtórzenia odkupują zadania po
gorszym kursie etykiet: przejście z 2 na 3 powtórzenia w przypadku
robust 10 pp ścina zadania ze 176 do 128 i podnosi etykietowane
przebiegi na parę ramion z 704 do 768. Przejście z 2 powtórzeń na
1 ścina etykietowane przebiegi nieznacznie i niemal podwaja
obciążenie autorstwem zadań, 336 zadań wobec 176 w przypadku
robust i 376 wobec 200 w przypadku wiążącym. Dwa powtórzenia to
punkt równowagi przy nieznanym koszcie autorstwa zadań i ten sąd
jest nazwany sądem, nie wynikiem.

Dla skali, rozmiar v12, 120 zadań i 3 powtórzenia, w naprawionych
scenariuszach przy nominalnych 10 pp ma moc 0,874 base, 0,801
robust i 0,764 heterogeneous calibrated, po 20000 prób. Siatka v12
nigdy nie była bez mocy dla jednorodnego kalibrowanego efektu
10 pp. Była bez mocy dla skupionych nasyconych komórek, na których
zbudowano jej własną podłogę planowania. Obie połowy tego zdania
mają znaczenie.

## Rekomendowany projekt i jego moc

200 zadań, 50 na kategorię, ramiona A, B, D, 2 powtórzenia,
1 kontrast potwierdzający A minus B. Liczba n to największe
wymagane n spośród 4 naprawionych scenariuszy przy nominalnych
10 pp i 2 powtórzeniach, scenariusz wiążący label error. Przy
nominalnych 15 pp ta sama reguła potrzebuje 96 zadań, scenariusz
wiążący heterogeneous calibrated, więc siatka 200 zadań jest
wymiarowana celem 10 pp.

Moc przy 200 zadaniach, 2 powtórzeniach, 20000 prób
weryfikacyjnych: base 0,908 przy nominalnych 10 pp i 0,999 przy
15 pp; robust 0,855 i 0,995; heterogeneous calibrated 0,821 i
0,983; label error 0,808 i 0,987. Minimum spośród 4 scenariuszy
przy 10 pp to 0,808, wobec minimum v12 0,0345 spośród jej 6
komórek. Oba minima są nad innymi populacjami i porównanie jest
ważne tylko z tym zdaniem doczepionym.

Sprawdzenie bootstrap, bo decyzja v12 to BCa, a decyzja szukania
to aproksymacja normalna: warstwowy bootstrap percentylowy,
4000 prób, 1000 replik bootstrap na próbę, przy 200 zadaniach i
nominalnych 10 pp daje moc 0,858 robust i 0,819 label error,
wobec 0,857 i 0,816 dla aproksymacji normalnej na tych samych
próbach. Percentylowy to nie BCa. Sprawdzenie pokazuje, że
aproksymacja normalna nie schlebia projektowi o więcej niż błąd
Monte Carlo w tych scenariuszach; nie zastępuje symulacji BCa
zamrożonej decyzji v13 przed zamrożeniem.

## Koszt ludzki przy mniejszej próbie etykiet

Liczone etykiety: 1 na przebieg, druga etykieta na udziale audytu,
rozstrzyganie sporów wewnątrz audytu przy 5 i 10 procentach
audytu oraz pretest kappa 120 przebiegów etykietowany podwójnie,
240 etykiet, w każdym projekcie łącznie z v12. Wykluczone z nazwy
w każdym wierszu: etykietowanie szkiców, autorstwo zadań,
etykietowanie kalibracji trudności, etykietowanie skanu
wzbogacania kappa i rozstrzyganie sporów poza audytem. Minuty są
pokazane przy 4 minutach na etykietę; JSON niesie 2 i 6 minut na
etykietę dla każdego wiersza. Kolumna skalowana mnoży podane
13056 minut przez stosunek etykiet wobec mianownika v12 3120
etykiet przed rozstrzyganiem. To scenariusz, który trzyma się
tylko, jeśli minuty na etykietę i wykluczone składniki skalują się
tak samo.

| Projekt | Zadania | Przebiegi | Przebiegi audytu | Etykiety przy 5 proc. sporów | Minuty przy 4 na etykietę | Skalowane z 13056 | Etykiety przy 10 proc. | Skalowane z 13056 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Siatka v12, podwójnie wszystko | 120 | 1440 | 1440 | 3192 | 12768 | 13357 | 3264 | 13659 |
| Rekomendowane A, B, D, powtórzenia 2, audyt 30 proc. | 200 | 1200 | 360 | 1818 | 7272 | 7608 | 1836 | 7683 |
| Rekomendowane tylko A, B, powtórzenia 2, audyt 30 proc. | 200 | 800 | 240 | 1292 | 5168 | 5407 | 1304 | 5457 |
| Rekomendowane A, B, D, powtórzenia 2, podwójnie wszystko | 200 | 1200 | 1200 | 2700 | 10800 | 11298 | 2760 | 11550 |
| Wariant A, B, D, powtórzenia 1, audyt 30 proc. | 376 | 1128 | 339 | 1724 | 6896 | 7214 | 1741 | 7285 |
| Wariant A, B, D, powtórzenia 1, podwójnie wszystko | 376 | 1128 | 1128 | 2553 | 10212 | 10683 | 2609 | 10918 |

Czytając tabelę uczciwie: rekomendowany projekt etykietuje 1818
do 1836 razy wobec 3192 do 3264 w v12, cięcie o około 43 procent
etykiet, oraz 7272 do 7344 minut przy 4 minutach na etykietę wobec
podanych 13056, albo 7608 do 7683 minut w scenariuszu skalowanym.
Odcięcie także ramienia D, tylko A i B, ścina do 1292 do 1304
etykiet i 5168 do 5216 minut przy 4 na etykietę, za cenę
całkowitego odroczenia pytania o bramkę. Zachowanie reguły v12
podwójnego etykietowania wszystkiego wewnątrz naprawionego
projektu kosztuje 2700 do 2760 etykiet, więc większość oszczędności
pochodzi z projektu audytu oraz odciętego ramienia i powtórzenia,
nie z samej naprawy mocy. Autorstwo zadań idzie w drugą stronę:
200 zadań wobec 120, plus zadania kalibracyjne i rezerwowe, nic z
tego w minutach powyżej. Jeśli autorstwo zadań jest wiążącym
kosztem ludzkim, właściwą granicą są wiersze z 3 powtórzeniami i
ta rekomendacja jest błędna dla tego budżetu; liczby do ponownej
decyzji są w tabeli wymaganego n.

## Granice

- Wykrycie powyżej 0 jest zasilone mocą. Udowodnienie efektu
  powyżej progu praktycznego 10 pp nie jest: przy prawdziwych
  nominalnych 10 pp dolna granica przedziału przekracza 10 pp z
  prawdopodobieństwem bliskim 0, a równoważność w granicach 5 pp
  też nie jest zasilona przy 200 zadaniach. Naprawa kupuje
  twierdzenie o znaku przy 10 pp, nie twierdzenie o rozmiarze i
  nie twierdzenie o równoważności.
- Moc jest nad 4 nazwanymi naprawionymi scenariuszami, nie nad
  pudełkiem analitycznym v12 i nie nad starymi najgorszymi
  komórkami. Skupiony efekt w nasyconej kategorii zostaje
  niewykrywalny przy każdym wykonalnym n, z arytmetyki w
  diagnozie.
- Kalibracja do 0,45 do 0,75 na kategorię to założenie nośne.
  Jeśli kalibracja nie utrzyma tych pasm na rozłącznych zadaniach,
  tabela mocy nie stosuje się do siatki, która pobiegnie, dokładnie
  jak już mówi reguła trudności siatki v12.
- Odwrócenia etykiet są modelowane jako niezależne i równe w obu
  ramionach. Różnicowy błąd etykiet, osoba etykietująca zgadująca
  ramię z werdyktu BLOCKED i etykietująca go twardziej, nie jest
  ograniczony tą symulacją. Maskowanie, losowanie i bilansowanie
  łagodzą go; audyt mierzy zgodność, nie błąd różnicowy.
  Zamrożone zabezpieczenie podwójnego etykietowania jest ochroną,
  a jego koszt jest w tabeli.
- A minus D jest eksploracyjne przy tym n. Jego przedział będzie
  raportowany i żaden projekt nie licencjonuje twierdzenia o
  bramce żadnego znaku. Potwierdzający etap bramki potrzebuje
  własnej symulacji mocy na rozkładzie różnic A minus D, który nie
  jest rozkładem A minus B symulowanym tutaj.
- Braki danych nie są symulowane. Liczba 200 to zadania kompletne.
  Braki zależne od ramienia i ich ograniczenia zostają maszynerią
  v12, którą v13 musi przenieść albo zastąpić z nazwy.
- Korelacja przebiegów wchodzi tylko przez szum ramienia. Zmiana
  dostawcy albo dekodowania korelująca powtórzenia poza szumem
  ramienia poszerza wariancję różnic wobec tej symulacji.
- Nic tutaj nie jest zamrożone i nie istnieją dane potwierdzające
  w tym projekcie. Zamrożenie wymaga protokołu v13, planu, pasm
  kalibracji, reguł audytu i zabezpieczenia, bramek etykietowania
  oraz symulacji decyzji BCa, zahaszowanych i pokwitowanych poza
  folderem przed pierwszym przebiegiem potwierdzającym, pod tą
  samą dyscypliną, którą v12 już nazywa.

Nota o strumieniach seedów: komórka label error przy 200 zadaniach i 2 powtórzeniach występuje jako 0,814 w tabeli szukania, 0,808 w weryfikacji rekomendacji i 0,816 w sprawdzeniu aproksymacji normalnej. To niezależne strumienie seedów i estymatory tej samej wielkości, nie trzy różne projekty. Manuskrypt cytuje najniższą, 0,808.
