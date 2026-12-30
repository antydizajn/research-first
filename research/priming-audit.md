> Nakładka depozytu, 2026-12-30: ten plik jest historycznym zapisem roboczym z datą, a jego twierdzenia i statusy zastępuje [rejestr twierdzeń manuskryptu w sekcji 8](../paper/manuscript-pl.md#8-ograniczenia-rejestr-twierdzeń-i-decyzje-otwarte). Czytaj go jako dowód przebiegu pracy, nie jako twierdzenie artykułu. Ostrzeżenie o oznaczeniach: C3 i C4 oznaczają różne kontrasty w różnych plikach, więc bezpośredni link do tego audytu nie rozstrzyga żadnego z tych oznaczeń. W tym audycie C3 to pakiet aktywacji wobec samej metody, a C4 to NAME_ONLY wobec LABEL. W sekcji 8 manuskryptu C3 to twierdzenie o pakiecie aktywacji, a C4 to metoda wobec generycznej specyficzności. W rejestrze bocznym C3 to ugruntowanie roli wobec samej etykiety. Samo oznaczenie C3 albo C4 z tego pakietu jest dwuznaczne i wymaga nazwy pliku.

> Wersja angielska: [priming-audit-en.md](priming-audit-en.md). Polski oryginał jest źródłem; przy rozjeździe wygrywa wersja polska.

# F6: realny audyt priming-pilot przed depozytem

Data: 2026-12-29. Artefakt: PAPER.md z GitHub antydizajn/priming-pilot,
pobrany konektorem GitHub w tej sesji, 24752 B, SHA-1 pliku, 40 znaków szesnastkowych,
91d9be373444e8d1e3cc0317c712a3df40cf3fa4. Zgodny co do bajta
z notatkami notatki-priming.md z tego samego dnia. Nie przeliczano
statystyki z danych surowych, audyt dotyczy manuskryptu i zgodności
dokumentów pakietu według notatek.

## Werdykt bramki

**FAIL. Depozyt, zgłoszenie, publikacja i promocja wstrzymane**
do naprawy ataków blokujących i ponownego ataku na poprawioną
wersję. Bramkę uchylić może tylko Paulina, jawnie, na nazwany
zakres.

Nota korekty 2026-12-29, runda 16: dawny zakres samego
depozytu w tym werdykcie jest wycofany. Kanon bramka-redteam
1.2.0 nazywa depozyt, zgłoszenie, publikację i promocję,
a wszystkie cztery czekają na naprawę, nowy hash, nowy
zamrożony plan i ponowny atak na poprawioną wersję.

Nota korekty 2026-12-29: 51 to liczba ataków raportowanych
w tym audycie, nie liczba ataków FAIL. Liczby ataków FAIL per atak
w pakiecie nie ma. Planu zamrożonego, ledgera i listy 51 ataków
z cytowanym dowodem w pakiecie nie ma. Wersji kanonu w miejscu
werdyktu ten raport nie nazywa. Drugiej bramki po naprawie ten
raport nie dokumentuje hashem ani mianownikiem.

Mianownik bramki, nota korekty 2026-12-29: 3/3 subagentki
redteam wykonane, 51 ataków raportowanych w tym audycie
(statystyka 22, identyfikacja i pomiar 11, depozyt
i redakcja 18), nie 51 z 51 zaplanowanych. Zamrożonego
planu, rejestru ani listy per atak z cytowanym dowodem
w tym pakiecie nie ma, więc mianownik zaplanowanych nie
jest tu weryfikowalny. Pięć klas obowiązkowych ze skilla
weight-activation-priming pokrytych: jednostka wnioskowania, selekcja,
kalibracja sędziego, język nulla, wyjaśnienie alternatywne. Ataki
częściowo się pokrywają między soczewkami, więc 51 to liczba ataków,
nie liczba niezależnych wad. Subagentki to ten sam model co audytorka:
niezależność transkryptu, nie modelu. Zgodność soczewek ustala
kolejność sprawdzania, nie prawdę.

## Claim ledger

| # | Claim | Status | Dowód i granica |
|---|---|---|---|
| C1 | ACTIVATION wobec LABEL, oszacowania raportowane exp5 +1,19 CI [+0,90, +1,50], exp6 +0,92 CI [+0,58, +1,25], przedziały bez zapisanego poziomu | MEASURED, PARTIAL tylko dla oszacowań raportowanych, nota korekty 2026-12-29 runda 10: dawny status SUPPORTED_WITH_SCOPE i zapis bije wycofane, bo przedziały nie mają poziomu, modelu ani rodziny w pakiecie, więc wiersz nie niesie wniosku inferencyjnego ani cytowania konfirmacyjnego | Ten generator, 24 briefy w trzech dziedzinach po 8, sędziowie LLM. Limit przy jednostce, nota korekty 2026-12-29 runda 8: składowa nazwanej osoby ma trzy realizacje, po jednej na dziedzinę, więc przedziały na 24 briefach nie uogólniają się między nazwanymi osobami; efektywna próba dla osoby to 3, nie 24. Nota korekty 2026-12-29 w miejscu: dawna wartość Holm p<0,001 w tym wierszu jest wycofana i nie jest wynikiem, bo pakiet nie umie pokazać składu rodziny, dokumenty niosły rodziny sześciu i ośmiu kontrastów, a przeliczenie po zobaczeniu wyników niosło dziewięć. Nie cytować wartości po korekcie z tego audytu. Poziom przedziałów, nota korekty 2026-12-29: przedziały w tym wierszu C1 i pozostałe przedziały audytu poza C5 nie mają poziomu w zapisie czytanym w pakiecie; jedyny zapisany poziom to 95 procent dla przedziału C5 od -0,19 do +0,75, zapisany w ledgerze badań, nie w tym audycie. |
| C2 | METHOD_ONLY wobec LABEL, oszacowania raportowane +0,98 i +0,75, bez przedziału i bez testu w pakiecie | MEASURED, PARTIAL tylko dla oszacowań raportowanych, nota korekty 2026-12-29 runda 10: dawny status SUPPORTED_WITH_SCOPE i zapis bije wycofane, bo bez przedziału, testu, poziomu i rodziny nie ma wniosku inferencyjnego | Jak C1. Nota korekty 2026-12-29 w miejscu: dawny zapis istotne po korekcie w tym wierszu jest wycofany z tego samego powodu co w C1, bez pokazanej rodziny Holma nie ma twierdzenia po korekcie. Nie rozdziela metody od konkretności. |
| C3 | Pakiet aktywacji, rola, nazwana osoba, artefakty i metoda razem, wobec samej metody, +0,21 i +0,17, nota korekty 2026-12-29 runda 11: dawna etykieta nazwiska na wierzch metody jest wycofana, bo ten kontrast zawiera rolę, nazwaną osobę i artefakty razem, nie samo nazwisko, TOST przy plus minus 0,5 nazwany w exp6 bez wyniku zapisanego w tym pakiecie | MEASURED, PARTIAL tylko dla oszacowań | Nota korekty 2026-12-29 runda 8 w miejscu: dawny zapis bounded non-detection w tym wierszu jest wycofany, bo wynik tej procedury TOST, jej statystyka, jej przedział równoważności i jej decyzja nie są zapisane w tym pakiecie, więc równoważność i ograniczoność tego kontrastu są tu nieustalone. Margines 0,5 jest w tym zapisie post hoc, ponad połowa efektu C1 w exp6, bez dowodu ustalenia marginesu przed danymi. Składowa nazwanej osoby ma trzy realizacje, po jednej na dziedzinę, więc przedziały na 24 briefach nie uogólniają się między nazwanymi osobami. |
| C4 | NAME_ONLY wobec LABEL, +0,25 i +0,40, przedziały sięgające +0,69 i +0,71 bez zapisanego poziomu | MEASURED, PARTIAL tylko dla oszacowań | Nota korekty 2026-12-29 runda 8 w miejscu: dawne n.s. w tym wierszu jest wycofane, bo żaden test, poziom, dolna granica przedziału ani rodzina porównań nie są cytowane w tym pakiecie dla żadnej z tych wartości, więc nieistotność nie jest tu sprawdzalna i nie jest wynikiem. Nota korekty 2026-12-29 runda 11: dawne brzmienie o niewykryciu i o umiarkowanym efekcie dodatnim w tym wierszu są wycofane, bo bez testu, poziomu i dolnej granicy powtarzają wycofany wniosek, a próg umiarkowanego nie jest zdefiniowany w tym pakiecie. Zostają raportowane oszacowania +0,25 i +0,40 z przedziałami sięgającymi +0,69 i +0,71 oraz brakami nazwanymi wyżej, przy 24 briefach w trzech dziedzinach po 8, ze składową nazwanej osoby o trzech realizacjach, po jednej na dziedzinę, więc przedziały na 24 briefach nie uogólniają się między nazwanymi osobami. „Does nothing” niezarobione. |
| C5 | Sama metoda wobec GENERIC_SPECIFIC, raportowane oszacowanie +0,29 CI [-0,19, +0,75] na zapisanym poziomie 95 procent, nierozdzielone w pilotażu, nota korekty 2026-12-29 runda 11: dawne brzmienie o niebijaniu jest wycofane, bo przedział dopuszcza zysk do +0,75, a równoważność przy 0,5 nie jest pokazana | MEASURED, PARTIAL tylko dla oszacowań | Nota korekty 2026-12-29 runda 9 w miejscu: dawny status bounded non-detection w tym wierszu jest wycofany i nie jest wynikiem, bo bounded nie ma tu definicji ani granicy, przy której byłoby zarobione, a przedział [-0,19, +0,75] sięga poza margines 0,5, więc równoważność przy 0,5 nie jest pokazana i ograniczoność przy tym marginesie jest nieustalona. Zostaje oszacowanie +0,29 z przedziałem i brak równoważności przy 0,5, bez statusu bounded. Poziom 95 procent tego przedziału jest zapisany w ledgerze badań; pozostałe przedziały audytu nie mają poziomu w zapisie, nota korekty 2026-12-29. Dawna liczba MDE około 0,67 w tym wierszu jest wycofana tą notą i nie jest granicą mocy: bez poziomu alfa, mocy docelowej, miary zmienności i wzoru nie da się jej sprawdzić w pakiecie. Brak analizy mocy przed danymi zostaje limitem bez liczby. |
| C6 | Generyczna konkretność a zysk, nota korekty 2026-12-29 runda 12 w miejscu: dawna etykieta większość albo prawie cały zysk jest wycofana w każdej formie, także w słabszej formie większości, bo każde twierdzenie o udziale w zysku jest wycofane w manuskrypcie i ledgerze badań, iloraz bez przedziału dla ilorazu nie jest twierdzeniem o udziale, a oszacowania punktowe, generyczna konkretność wobec etykiety +0,46 przy aktywacji wobec etykiety +0,92, większości też nie niosą | twierdzenie o udziale wycofane, żaden status udziału nie przetrwał, nota korekty 2026-12-29 runda 12 | Nota korekty 2026-12-29 w miejscu: dawny iloraz punktowy z tego wiersza i dawna wartość Holm 0,309 są wycofane, iloraz bez przedziału dla ilorazu nie jest twierdzeniem o udziale w zysku, a wartość po korekcie bez pokazanej rodziny nie jest wynikiem. Różnica średnich ACTIVATION kontra GENERIC_SPECIFIC to +0,46 bez przedziału w pakiecie i bez wniosku inferencyjnego z tego kontrastu. Forma większości jest wycofana notą rundy 12, nie tylko forma essentially all. |
| C7 | Tytuł: pomaga przez konkretność, nie przez nazwiska | ASSUMED, PARTIAL | Mediacji nie testowano. Tytuł mocniejszy niż abstrakt i CI. |
| C8 | Efekt odporny we wszystkich trzech dziedzinach | MEASURED, CONFLICT | Wyniki mówią odporność, ograniczenia mówią eksploracyjne przy 8 briefach. Dwa rejestry. |
| C9 | Sędziowie ślepi, zakaz nazw 0/48 w obu eksperymentach | MEASURED, CONTRADICTED co do mianownika | Rachunkowo 96 generacji z nazwiskiem. Ślepota na etykietę, nie na zachowanie. Audyt tylko nazwiska, nie frameworka i techniki. |
| C10 | Długość wyjścia płaska, 692 do 736 znaków | MEASURED, CONFLICT | STATISTICS.md podaje inne liczby exp6. Jedna wersja błędna albo liczona inaczej bez wyjaśnienia. |
| C11 | Holm na sześciu ustalonych z góry kontrastach | ASSUMED, CONFLICT | STATISTICS.md pokazuje osiem dla exp6. Brak publicznej prerejestracji, „pre-specified” to deklaracja autorek. |
| C12 | Dwa eksperymenty ustalone z góry, exp6 rozstrzyga | ASSUMED, PARTIAL | Te same briefy, kontrola po wynikach exp5 i krytyce. Adaptacyjny pilotaż, nie niezależna replikacja. |
| C13 | Nazwisko to mnemonik dla człowieka, nie klucz aktywacji modelu | ASSUMED, UNKNOWN_SCOPE | Zero danych o ludziach, zero pomiaru aktywacji. Hipoteza interpretacyjna podana za mocno. |
| C14 | Materiały zarchiwizowane, statystyka regenerowalna | ASSUMED, CONFLICT | Tekst mówi naraz „to be archived with a Zenodo DOI” i „Materials are archived”. Brak DOI, wersji, manifestu, ścieżki WORKSPACE niesamodzielne. |
| C15 | Wcześniejsze nulle to artefakt sufitu | ASSUMED, PARTIAL | Zgodne z danymi, nieudowodnione. Tekst w sekcji 3.6 mówi to uczciwie, wstęp mocniej. |

## Najcięższe ataki, blokujące depozyt

1. **Tytuł i dyskusja mocniejsze niż CI** (C6, C7). „Through
   Instruction Specificity, Not Expert Names”, „helps no more than”,
   „essentially all” przy CI do +0,75 i braku równoważności przy 0,5.
2. **Różnica średnich ACTIVATION kontra GENERIC_SPECIFIC bez
   przedziału, testu i procedury równoważności,** nota korekty
   2026-12-29 runda 11: dawny nagłówek twierdził brak
   kontrastu, co było błędne. Różnica średnich +0,46 bez CI,
   p i TOST. Nieistotność nie jest przechodnia,
   a nagłówek potrzebuje właśnie tego porównania.
3. **Rodzina Holma sześć kontra osiem.** P po korekcie nieodtwarzalne
   z manuskryptu, wybór sześciu wygląda na selekcję po wyniku.
4. **TOST i „pre-specified” bez dokumentu.** Marginesy tylko
   w sekcji dostępności, sekcja statystyczna ich nie wymienia.
   Bez datowanego dokumentu równoważność to analiza post hoc.
5. **Liczby sprzeczne między dokumentami.** Długość wyjścia,
   mianownik zakazu 48 kontra 96, wzór 6x24x2=432, drobne rozjazdy
   CI i p. Podważa claim o regenerowalnej statystyce.
6. **Pakiet depozytowy niesamodzielny.** Trzy statusy archiwizacji,
   brak DOI i wersji, ścieżki WORKSPACE, brak manifestu z hashami,
   .zenodo.json, CITATION.cff i LICENSE w inwentarzu z notatek.
7. **README sprzeczne z papierem** w dwóch miejscach nośnych,
   wersja polska mocniejsza kalibracyjnie i zepsuta redakcyjnie,
   decyzja o języku depozytu i autorstwie AI niezapisana w ledgerze.

## Lista napraw przed depozytem, posortowana

Bez nowych danych, poza przeliczeniem z istniejących:

1. Przeliczyć jedną rodzinę Holma z kontrastem ACTIVATION kontra
   GENERIC_SPECIFIC, CI, p i TOST, pokazać pełną tabelę.
2. Pogodzić wszystkie liczby ze skryptem analizy: długość wyjścia,
   mianownik zakazu, wzór wywołań, CI i p exp5. Jedna wersja prawdy.
3. Tytuł i dyskusję sprowadzić do kalibracji abstraktu: bounded
   non-detection tylko z nazwaną granicą i przedziałem wewnątrz niej,
   nota korekty 2026-12-29 runda 9, przy przedziale do +0,75
   i marginesie 0,5 status bounded wycofany w wierszu C5, efekt do +0,75 zgodny z danymi, bez „essentially
   all” i bez przyczynowego „through”.
4. TOST oznaczyć jako post hoc albo dołączyć datowany dokument
   marginesów. „Pre-specified” i „pre-registered” tylko z rejestrem,
   inaczej język deklaracji wewnętrznej.
5. Dodać MDE albo moc dla efektów 0,3 i 0,5, tabelę per sędzia
   i per dziedzina dla exp6, jeden rejestr per dziedzina.
6. Dokładne prompty z liczbą słów i tokenów per warunek i dziedzina,
   albo usunąć twierdzenia o dopasowaniu i czystych kontrastach.
   NAME_ONLY przemianować na osobę i dzieło.
7. Pakiet: ścieżki względne, MANIFEST z hashami, metadane Zenodo,
   wersja, DOI albo jawny placeholder, jeden status archiwizacji,
   przepisane README, decyzja o wersji polskiej i języku depozytu.
8. Zapisana decyzja Pauliny o autorstwie AI w ledgerze wkładu,
   spójna w manuskrypcie, depozycie i metadanych.
9. Ponowny atak redteam na poprawioną wersję, świeże subagentki,
   wpis werdyktu w ledgerze obok manuskryptu przed depozytem.

Do twierdzenia rozstrzygniętego, poza depozytem pilotażu: prerejestrowana
replikacja, świeże briefy, większe N, publiczne ID modeli, ludzcy
sędziowie na task_quality.

## Gdzie skill pomógł, a gdzie był dekoracją

Pomógł realnie:

- **Bramka redteam z mianownikiem** wymusiła trzy soczewki i werdykt
  FAIL z konsekwencją, zamiast ogólnego „warto poprawić”. Ataki
  o proporcji 0,46/0,92 i o wzorze 6x24x2 wyszły z odpytywania,
  nie z mojej lektury.
- **Warstwa statystyczna** dała język i kryteria: jednostka
  wnioskowania brief, nie wywołania, bounded non-detection tylko
  z nazwaną granicą, nota korekty 2026-12-29 runda 9, MDE,
  rodzina korekty nazwana przed analizą. Bez niej audyt skończyłby
  się na „małe N”.
- **Claim ledger** rozdzielił MEASURED od ASSUMED i pokazał, że
  najmocniejsze zdania tekstu, C6, C7, C13, nie mają statusu pomiaru.
- **Bramka autorstwa AI i depozytu jako kontraktu** złapała formalne
  braki pakietu, których lektura merytoryczna nie widzi.

Dekoracja albo słabość:

- **Zgodność subagentek** nie jest niezależnym dowodem, ten sam model,
  te same notatki wejściowe. Bramka liczy ataki, nie niezależność,
  i mianownik 51 zawyża wrażenie, bo soczewki się pokrywają.
- **Skill nie przeliczył niczego.** Bez danych surowych i skryptów
  audyt nie rozstrzyga, która wersja liczb jest prawdziwa. Bramka
  wykrywa rozjazd, nie naprawia go.
- **Część ataków była już w notatkach** z lektury rano. Redteam
  potwierdził i wyostrzył, ale nie odkrył większości wad od zera.
  Wartość dodana to werdykt, mianownik i nowe ataki arytmetyczne,
  nie samo wykrycie.
- **Bramka nie ma egzekucji.** FAIL wstrzymuje depozyt,
  zgłoszenie, publikację i promocję tylko, jeśli Paulina
  i kolejna sesja uszanują wpis, nota korekty 2026-12-29,
  runda 17: dawne brzmienie o samym depozycie w tej linii
  jest wycofane, kanon bramka-redteam 1.2.0 nazywa
  wszystkie cztery. Ledger obok manuskryptu
  jeszcze nie istnieje, ten raport jest materiałem do niego.

---

[Powrót do indeksu badań](README.md#polski)
