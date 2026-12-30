> Nakładka depozytu, 2026-12-30: ten plik jest historycznym zapisem roboczym z datą, a jego twierdzenia i statusy zastępuje [rejestr twierdzeń manuskryptu w sekcji 8](../paper/manuscript-pl.md#8-ograniczenia-rejestr-twierdzeń-i-decyzje-otwarte). Czytaj go jako dowód przebiegu pracy, nie jako twierdzenie artykułu.

> Wersja angielska: [born-ramsey-audits-en.md](born-ramsey-audits-en.md). Polski oryginał jest źródłem; przy rozjeździe wygrywa wersja polska.

# F7: realne audyty bramką redteam, born-selectors i Ramsey v2

Data: 2026-12-29. Bramka kanoniczna 1.0.0, hash ciała
33fdec9d8e16efe539d8f7cde7df294ab97389bb6dcd62f85dc60aedaf28b713.
Skille zastosowane: born-rule-reconstruction-paper,
mathematical-preprint-hardening, foundational-math-paper-audit
i research-deposit-and-review przez ich bloki bramki, anti-hallucination
i brutal-truth w całości. Teksty pobrane dziś z GitHub antydizajn przez
konektor, rozmiary zgodne co do bajta z notatkami z lektury:
born paper_born.md 47334 B, THEOREM_LEDGER.md 6813 B,
CITATION_EVIDENCE_LEDGER.md 5587 B, README 2833 B, checklist 1405 B;
ramsey paper/main.md 13703 B, README 2116 B, opis Zenodo 4362 B,
.zenodo.json 1693 B, CITATION.cff 1803 B. Kodu, certyfikatów DRAT,
świadków i skryptów weryfikacyjnych nie przeliczano. To ograniczenie
zakresu, nie wynik negatywny.

## Werdykty bramki

Nota korekty 2026-12-29: 44 i 32 to liczby ataków raportowanych,
nie liczby ataków FAIL i nie mianowniki zaplanowanych. Liczby
ataków FAIL per atak, planów zamrożonych, ledgerów i hashów
artefaktów born i Ramsey w pakiecie nie ma, są rozmiary plików.
Kanon tych audytów to 1.0.0, nie 1.2.0.

- **born-selectors: FAIL, mianownik 3/3 soczewki, 44 ataki.**
  Zgłoszenie na arXiv wstrzymane do napraw i ponownego ataku.
  Rdzeń algebraiczny broni się, artefakt nie.
- **ramsey-certified-bounds v2: FAIL, mianownik 3/3 soczewki,
  32 ataki.** Nowy depozyt albo promocja wstrzymane do napraw
  i ponownego ataku. Audyt Machury broni się, nagłówek certyfikacji
  i arytmetyka prezentacji nie.

FAIL znaczy tu: istnieją ataki, które zmieniają nagłówek, decyzję
o depozycie albo status twierdzenia głównego. Nie znaczy, że wyniki
matematyczne są fałszywe. Zgodność subagentek tego samego modelu to
niezależność transkryptu, nie modelu: trzy soczewki Ramseya niezależnie
trafiły ten sam rozkład Phi sumujący się do 384, co ustala kolejność
sprawdzania, nie jest dowodem.

## Born-selectors

### Claim ledger

| Claim | Status | Podstawa i granica |
|---|---|---|
| Klasyfikacja B_a,b, Lemat 5.1 | CONDITIONAL | Standardowy fakt reprezentacyjny założony wprost, nie zweryfikowany u źródła, Fulton i Harris [15] bez twierdzenia i strony |
| Selektory 6.1, 6.3, 6.4 | PROVED w zakresie | Elementarna algebra po klasyfikacji, 6.1 i 6.3 równoważne, ten sam warunek b=0 |
| Dychotomia 6.2 | PROVED w zakresie | Gałąź niewrażliwa na stan jest kontrmodelem, 6.2 samo Borna nie wybiera |
| 6.5 z zastrzeżeniem kubitu | PROVED w zakresie | d co najmniej 3 daje Borna, d=2 dopuszcza anty-Borna a=-1 |
| 6.6 stabilność ancilli | PROVED w zakresie | Klasyfikuje rodziny stabilne, Borna samo nie wybiera |
| 6.7 jeden bit globalnie | CONDITIONAL | Wymaga nieograniczonej stabilności całej rodziny |
| Rusztowanie Grama 3.1, 4.1, 4.2 | PARTIAL | Luki brzegowe ciągłości i kwantyfikatora, logicznie odłączone od selektorów |
| Brak pierwszeństwa selektorów | SUPPORTED_WITH_SCOPE | 11 wzmianek w manuskrypcie, nowość przecieka językiem wkładu |
| Gotowość arXiv | CONTRADICTED | Checklist: 5 z 5 punktów wymaganych otwartych |

### Najcięższe ataki, dyspozycja

1. **Pliki poboczne przeczą ledgerowi publicznie.** QUATERNIONIC
   głosi completes the field trio przy statusie EXPLORATORY/WITHDRAWN
   i zakazie publicznych twierdzeń. REAL_PAIRINGS głosi przeniesienie
   pięciu selektorów dosłownie przy wymogu dowodu linia po linii.
   SHORT pod tym samym tytułem głosi pierwszeństwo i inne twierdzenia.
   Dyspozycja: banery statusu w nagłówkach plików pobocznych albo
   usunięcie z pakietu publicznego, decyzja Pauliny.
2. **Ledger cytowań nie opisuje tego manuskryptu.** Bibliografia ma
   [15], ledger twierdzi [1]-[14], numeracja twierdzeń w ledgerze jest
   stara, status SOURCE-LEVEL w 9 z 12 przypadków oparty tylko na
   abstrakcie. Dyspozycja: synchronizacja ledgeru z wersją 1.0,
   statusy obniżone do tego, co faktycznie przeczytano.
3. **Ucięty akapit.** Sekcja 1.3 kończy się literalnie na
   Massart and Absil [12] treat the ... [truncated], a cytowanie
   przypisuje źródłu o ustalonej randze geometrię wszystkich rang.
   Dyspozycja: dokończyć albo usunąć akapit, zawęzić cytowanie.
4. **Status kontra reguła publikacji.** Ledger pozwala publikować
   tylko PROVED albo CONDITIONAL, sekcja E ma STANDARD-FACT
   DEPENDENT, a manuskrypt nazywa się public preprint 1.0.
   Dyspozycja: przeklasyfikować na CONDITIONAL z warunkami
   w twierdzeniach albo zmienić regułę jawnie.
5. **Punkty abstraktu gubią założenia.** Samodzielne zdanie o 6.6 jest
   fałszywe bez dwuliniowości i niezmienniczości, kontrprzykład
   z pierwiastkiem Tr(E rho). Dyspozycja: dopisać standing assumptions
   do punktów abstraktu.
6. **Artefakt wydania nie istnieje.** Brak kanonicznego LaTeX i PDF,
   legacy TeX rozjechany, brak licencji i DOI, endorsement
   niesprawdzony, decyzja o disclosure AI w metadanych niezapisana,
   trzy polityki autorstwa w jednym repo. Dyspozycja: bramka
   autorstwa per dzieło zapisana przed depozytem, potem artefakt.

Ataki odparte: brak kontrprzykładu na 6.1-6.8 przy założeniach,
przedział dodatniości, kubit wyłączony uczciwie, granica
cyrkularności nazwana wprost, pozycjonowanie wobec Galleya-Masanes
i Nakahiry jako niekonkurencyjne. To jest mocna strona artefaktu
i bramka jej nie kasuje.

### Lista napraw born, kolejność

1. Banery statusu w plikach pobocznych i SHORT, albo ich wycofanie
   z pakietu publicznego.
2. Naprawa akapitu 1.3 i cytowania [12], synchronizacja ledgeru
   cytowań z bibliografią [15] i numeracją 6.x, obniżenie statusów
   opartych na abstraktach.
3. Warunki w punktach abstraktu, status CONDITIONAL w ledgerze,
   kroki naprawcze w dowodach 6.5 i Grama, kwantyfikatory 6.4.
4. Decyzja Pauliny o autorstwie i disclosure dla tego dzieła,
   zapisana i spójna we wszystkich plikach.
5. Kanoniczny LaTeX i PDF obejrzany wizualnie, korekta ludzka,
   licencja, DOI, endorsement. Potem ponowny atak bramki.

## Ramsey v2

### Claim ledger

| Claim | Status | Podstawa i granica |
|---|---|---|
| Cztery liczby dokładne | CONDITIONAL | DRAT i drat-trim dowodzą niespełnialności formuły, poprawność kodowania i łamania symetrii L1/L2 poza certyfikatem |
| 87 granic dolnych cost=0 | MEASURED, częściowo PARTIAL | Świadkowie sprawdzalni przez obcą osobę, licznik zależy od konwencji zapisu, proweniencja dwóch najmocniejszych nieopisana |
| R(3,5)=14 dwiema metodami | PARTIAL | Metody dzielą definicję, podmiot i niezdefiniowane pojęcie grafu krytycznego, stopnie [3,6] arytmetycznie niemożliwe jako własność grafu |
| Audyt Machury, R(5,5)=43 nieudowodnione | PROVED co do argumentu | Minimum po podzbiorze jest górnym ograniczeniem Delta, wniosek trzyma mimo błędów prezentacji |
| Wynik Paleya min Phi=12 | CONDITIONAL | Jednoznaczność Paleya z literatury, nie przeliczona, zdanie z wnioskiem bezwarunkowe |
| Niezależna certyfikacja dwustronna | CONTRADICTED w brzmieniu tytułu | Niezależność narzędziowa tak, podmiotowa i definicyjna nie, 87 granic jednostronnych |
| Odtwarzalność na commodity 8-core | PARTIAL | Brak specyfikacji sprzętu, wersji CaDiCaL i drat-trim, wersji geng i zależności |

### Najcięższe ataki, dyspozycja

1. **Luka kodowania i symetrii.** DRAT potwierdza formułę, nie to,
   że formuła koduje problem Ramseya. L1 i L2 sprawdzone tylko dla
   małych n, bez zakresu i liczby klas, łączna osiągalność obu
   porządków dla jednej reprezentantki nieudowodniona w tekście.
   To ta sama struktura błędu, którą praca zarzuca Machurze.
   Dyspozycja: dowód albo niezależny enkoder, liczby klauzul CNF
   wobec C(n,s)+C(n,t), zakres weryfikacji L1/L2 nazwany.
2. **Arytmetyka prezentacji.** Rozkład Phi Machury 240+120+24=384
   przy 674 grafach, brak 290 bez wyjaśnienia. Lista highest per
   front fałszywa dla 4 z 15 frontów bez domknięcia monotoniczności,
   R(6,6)>52 pociąga R(7,7)>52 przy deklarowanym >36. Luka 91-87=4
   nie mieści czterech świadków plus a few intermediate steps.
   Dyspozycja: przeliczyć i poprawić tekst, domknąć monotoniczność
   albo oznaczyć listę jako bezpośrednie świadki.
3. **Proweniencja flagowych granic.** R(5,7)>45 to 46,6M klauzul
   i R(6,6)>52 to 40,7M, przy capie drivera 20M. Metoda powstania
   dwóch najmocniejszych świadków nieopisana. Dyspozycja: nazwać
   metodę per świadek albo zdjąć roszczenie o driverze.
4. **Wątek 656 niedomknięty.** V2 nie rozlicza własnej liczby 656
   z v1 ani konfliktu Phi: v1 min dokładnie 2 dla 656, v2 rozkład
   z Phi=3 i Phi=5. Dyspozycja: certyfikaty DRAT dla 656 instancji
   albo jawna korekta i wyjaśnienie definicji Phi.
5. **Metadane.** isNewVersionOf wskazuje concept DOI zamiast
   poprzedniej wersji, trzy zapisy autorstwa agentki, afiliacja
   bez identyfikatora, wersje 2.0 kontra 2.0.0, typ dataset.
   Dyspozycja: poprawić metadane w nowej wersji, nie cicho.
6. **Środowisko.** Commodity 8-core bez modelu CPU, RAM i systemu,
   CaDiCaL jako ścieżka, drat-trim bez wersji i hasha. Czasy są
   anegdotą, nie pomiarem. Dyspozycja: manifest środowiska z hashami.

Atak odparty w całości: argument minimum po podzbiorze przeciw
Machurze. Kierunek nierówności poprawny, wniosek o nieudowodnionym
R(5,5)=43 trzyma. Bramka nie kasuje tego wyniku, kasuje nagłówek,
który obiecuje więcej niż certyfikat.

### Lista napraw Ramsey, kolejność

1. Domknięcie luki kodowania: niezależny enkoder albo dowód L1/L2,
   liczby klauzul, zakres małych n.
2. Poprawa arytmetyki: rozkład Phi do 674 albo jawny mianownik
   częściowy, monotoniczność frontów, luka 87/91, stopnie grafu
   (3,5,13), proweniencja świadków ponad capem.
3. Rozliczenie 656 i konfliktu Phi, certyfikaty albo korekta.
4. Tytuł i abstrakt zawężone do niezależności narzędziowej,
   manifest środowiska, metadane wersji i autorstwa.
5. Ponowny atak bramki na poprawioną wersję przed depozytem.

## Gdzie skill był dekoracją

- **Born, faza weryfikacji obliczeniowej.** Skill każe niezależnie
  weryfikować każdy krok numerycznie i symbolicznie. W tym audycie
  skryptów nie uruchomiono, więc bramka złapała artefakt i ledger,
  nie matematykę obliczeniowo. Bez uruchomienia verify skryptów
  i testów skill jest listą życzeń.
- **Born, nowość.** Skill każe przeszukać frazy i cytowania. Audyt
  sprawdził spójność wewnętrzną, nie wykonał przeszukania literatury
  dla Lematu 3.1 i Propozycji 6.6. Brak mianownika przeszukania
  znaczy brak roszczenia, i tak to raportuję.
- **Hardening zadziałał tam, gdzie jest mechaniczny.** Brak LaTeX
  i PDF poprawnie blokuje wydanie, ledger przed abstraktem istniał,
  ale był nieaktualny. Skill nie ma kroku synchronizacji ledgeru
  z manuskryptem po zmianie numeracji. To luka skilla, nie tylko
  artefaktu.
- **Ramsey, żaden skill nie wymagał dowodu kodowania.** Bramka
  redteam złapała lukę soczewką, ale skille depozytu i audytu nie
  mają obowiązkowego ataku na enkoder, łamanie symetrii, domknięcie
  monotoniczności ani proweniencję wyników ponad deklarowanym
  limitem narzędzia. Bez dopisania tych klas ataków do skilli
  następny pakiet obliczeniowy przejdzie z tą samą luką.
- **Niezależność subagentek.** Sześć soczewek, jeden model.
  Powtarzające się trafienia, rozkład Phi trzy razy, pokazują
  korelację. Bramka daje pokrycie i kolejność sprawdzania, nie
  niezależny dowód. Skill, który sprzedaje zgodność subagentów
  jako walidację, jest dekoracją i kanon to wprost odrzuca.
- **Autorstwo AI.** Bramka per dzieło istnieje w skillach od dziś,
  oba artefakty powstały przed nią i oba mają niespójne zapisy.
  Skill działa dopiero, gdy decyzja jest zapisana przed depozytem.
  Dla tych dwóch dzieł decyzja nadal jest otwarta i należy do
  Pauliny.

## Dyspozycja końcowa

Oba artefakty FAIL bramki, oba do naprawy redakcyjno-dowodowej, żaden
do kasacji. Born potrzebuje domknięcia artefaktu i ledgerów, Ramsey
domknięcia kodowania, arytmetyki i wątku 656. Po naprawach ponowny
atak tymi samymi soczewkami, mianownik 3/3 per artefakt, wpis
w ledgerze redteam przy artefakcie przed depozytem albo zgłoszeniem.
Uchylenie bramki tylko Paulina, jawnie, na dokładny zakres.

---

[Powrót do indeksu badań](README.md#polski)
