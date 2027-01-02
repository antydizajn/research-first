# Amendament Krippendorffa do protokołu Q0 v13, SCALONY do protokołu 2027-01-02, protokół nadal niezamrożony

Data: 2027-01-02. Autorki: Paulina Janowska i Gniewka.
Bliźniak angielski: `KRIPPENDORFF-AMENDMENT-EN.md`.
Podstawa: `pro-standards-b.md` sekcja 5 w folderze artykułu;
Hayes i Krippendorff 2007, doi:10.1080/19312450709336664;
Krippendorff 2004, doi:10.1111/j.1468-2958.2004.tb00738.x.

## Status i konflikt, nazwane wprost

`PROTOCOL-v13-PL.md` sekcja 2 nadal mówi: bramka zgodności to kappa
Cohena co najmniej 0,60, surowa zgodność obok. Ten tekst jest zły
dla tego projektu i ten amendament zastępuje go w intencji. Bajty
protokołu nie są edytowane tym plikiem, bo `SHA256SUMS` w tym
folderze je haszuje, a cicha edycja zerwałaby łańcuch pokwitowań.
Dopóki amendament nie zostanie scalony z protokołem, ponownie
zahaszowany, a checklista zamrożenia domknięta, Q0 v13 nie jest
zamrożone i bramki kappa 0,60 nie wolno używać. Zamrożenie jest
zablokowane na tym scaleniu.

Dlaczego kappa tu pada, w jednym akapicie: 16 oceniających rotuje
w parach, każdy rekord dostaje dokładnie 2 oceniające, każda para
współocenia co najwyżej 8 rekordów (liczby propozycji niezamrożonych
z sekcji 6 protokołu). Nie istnieje jedna para oceniających, której
kappę Cohena projekt definiuje. Kappa zlepiona ze 120 różnych par
jest liczbą o nienazwanej populacji, a 0,60 stoi poniżej podłogi
Krippendorffa 0,667 dla nawet wstępnych wniosków. Nominalna alfa
Krippendorffa obsługuje dowolną liczbę oceniających i braki danych
z konstrukcji, a to jest ten projekt.

## Tekst zamienny do sekcji 2 protokołu, bramka zgodności

Scalić dosłownie, liczby oznaczone jako propozycja zostają
propozycją do zamrożenia:

> Każdy rekord dostaje dokładnie 2 niezależne oceniające. Bramką
> zgodności jest nominalna alfa Krippendorffa po wszystkich ocenach,
> raportowana z 95-procentowym przedziałem ufności z bootstrapu
> klastrowanego po zadaniach, bo rekordy obu ramion jednego zadania
> nie są niezależne. Surowa zgodność, marginesy klas i prevalencja
> ocen poprawnych są raportowane obok alfy; bez marginesów słabej
> rubryki nie da się odróżnić od paradoksu prevalencji. Kappa Cohena
> może być raportowana tylko opisowo, z nazwaną populacją par,
> i nigdy jako bramka.
>
> Konsekwencje per przedział, ustalone przed danymi: alfa co
> najmniej 0,800 przechodzi bramkę dla twierdzenia głównego. Alfa
> od 0,667 do poniżej 0,800 degraduje twierdzenie główne do
> wstępnego, nazwanego wstępnym w tytule raportu, abstrakcie
> i zdaniu etykiety, a etykieta PASS, FAIL albo NIEROZSTRZYGNIĘTE
> niesie tę degradację wszędzie, gdzie się pojawia. Alfa poniżej
> 0,667 oblewa pomiar: etykietowanie staje, oceniające przechodzą
> doszkalanie i wszystkie rekordy są etykietowane ponownie, żaden
> rekord nie jest usuwany za niezgodność. Co najwyżej 2 cykle
> doszkalania i ponownego etykietowania; jeśli alfa nadal jest
> poniżej 0,667 po drugim cyklu, przebieg jest raportowany jako
> nieudany pomiar i żadne twierdzenie o poprawności z niego nie
> powstaje. Rekord jest poprawny, gdy obie oceniające oznaczą go
> jako poprawny, albo gdy trzecia adjudykatorka, widząc tę samą
> ogołoconą odpowiedź i pakiet, rozstrzygnie podział jako poprawny
> po poznaniu wyniku bramki. Adjudykacja nigdy nie wraca do alfy:
> alfa jest liczona tylko na dwóch niezależnych ocenach.
>
> Progi 0,800 i 0,667 są konwencją Krippendorffa, nie prawem
> natury. Przyjmujemy je, bo kosztem fałszywego twierdzenia
> o poprawności jest tu opublikowane twierdzenie o własnej normie
> autorek. Jeśli pilotaż pomiarowy na osobnych zadaniach pokaże, że
> 0,800 jest nieosiągalne dla tej rubryki, to jest informacja
> o rubryce; progu nie obniża się po cichu. Obniżenie wymaga
> datowanego amendamentu przed zamrożeniem, z wypisanym brzmieniem
> zdegradowanego twierdzenia.

## Edycje konsekwentne w reszcie protokołu

1. Sekcja 3, falsyfikator 2: zastąpić "kappa poniżej 0,60 po
   drugim cyklu ponownego etykietowania" przez "alfa poniżej 0,667
   po drugim cyklu ponownego etykietowania, albo alfa 0,667 do
   poniżej 0,800 przy odmowie degradacji wstępnej". Konsekwencja bez
   zmian: nieudany pomiar albo zdegradowane twierdzenie, zero
   cichego przejścia.
2. Sekcja 6, harmonogram: krok `kappa_analysis` staje się
   `alpha_analysis`, to samo okno, właścicielka koordynatorka;
   bootstrap klastrowany po zadaniach jest częścią tego kroku, kod
   złożony z kodem analizy.
3. Sekcja 6, raportowanie przydziału: bilans ramion per oceniająca
   raportowany obok alfy, nie obok kappy.
4. Sekcja 10, checklista zamrożenia: zastąpić pozycję bramki kappa
   przez "bramka alfy 0,800 / 0,667 z degradacją wstępną, przedział
   z bootstrapu klastrowanego, raportowanie marginesów
   i prevalencji, cap cykli ponownego etykietowania 2, reguła
   adjudykacji, kod alfy zahaszowany".
5. Sekcje 13 i 19 manuskryptu oraz oba README w tym folderze: każde
   zdanie "kappa co najmniej 0,60" o pomiarze Q0 staje się bramką
   alfy powyżej. Wartości kappa o komponencie containment w sekcji
   12 to inny pomiar i zostają.

## Czego ten amendament nie robi

Nie zamraża v13, nie rekrutuje oceniających, nie tworzy etykiet
i nie zmienia estymandy, 312 proponowanych kompletnych par, reguły
etykiety decyzyjnej ani arytmetyki mocy. Ludzkich etykietujących
nadal jest 0. Nie rozstrzyga też kalibracji przed ocenianiem głównym
(zbiór treningowy spoza próby konfirmacyjnej, próg kwalifikacji,
rekordy kontroli dryfu), której `pro-standards-b.md` sekcja 4
wymaga przed zamrożeniem; to osobny amendament albo pozycja
checklisty zamrożenia o tej samej sile blokującej.
