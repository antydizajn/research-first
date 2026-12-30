> Wersja angielska: [priming-audit-en.md](priming-audit-en.md). Polski oryginał jest źródłem; przy rozjeździe wygrywa wersja polska.

# F6: realny audyt priming-pilot przed depozytem

Data: 2026-12-29. Artefakt: PAPER.md z GitHub antydizajn/priming-pilot,
pobrany konektorem GitHub w tej sesji, 24752 B, SHA-1 pliku, 40 znaków szesnastkowych,
91d9be373444e8d1e3cc0317c712a3df40cf3fa4. Zgodny co do bajta
z notatkami notatki-priming.md z tego samego dnia. Nie przeliczano
statystyki z danych surowych, audyt dotyczy manuskryptu i zgodności
dokumentów pakietu według notatek.

## Werdykt bramki

**FAIL. Depozyt wstrzymany** do naprawy ataków blokujących i ponownego
ataku na poprawioną wersję. Bramkę uchylić może tylko Paulina, jawnie,
na nazwany zakres.

Nota korekty 2026-12-29: 51 to liczba ataków raportowanych
w tym audycie, nie liczba ataków FAIL. Liczby ataków FAIL per atak
w pakiecie nie ma. Planu zamrożonego, ledgera i listy 51 ataków
z cytowanym dowodem w pakiecie nie ma. Wersji kanonu w miejscu
werdyktu ten raport nie nazywa. Drugiej bramki po naprawie ten
raport nie dokumentuje hashem ani mianownikiem.

Mianownik bramki: 3/3 subagentki redteam wykonane, 51/51 ataków
wykonanych (statystyka 22, identyfikacja i pomiar 11, depozyt
i redakcja 18). Pięć klas obowiązkowych ze skilla
weight-activation-priming pokrytych: jednostka wnioskowania, selekcja,
kalibracja sędziego, język nulla, wyjaśnienie alternatywne. Ataki
częściowo się pokrywają między soczewkami, więc 51 to liczba ataków,
nie liczba niezależnych wad. Subagentki to ten sam model co audytorka:
niezależność transkryptu, nie modelu. Zgodność soczewek ustala
kolejność sprawdzania, nie prawdę.

## Claim ledger (przestrzeń nazw primingu PC1 do PC15; twierdzenia artykułu C1 do C12 to inny rejestr, PC9 ślepota sędziów to nie C9 koszt)

| # | Claim | Status | Dowód i granica |
|---|---|---|---|
| PC1 | ACTIVATION bije LABEL, exp5 +1,19 CI [+0,90, +1,50], exp6 +0,92 CI [+0,58, +1,25], Holm p<0,001, wartość po korekcie wycofana, nie cytować jako wyniku | MEASURED, SUPPORTED_WITH_SCOPE | Ten generator, 24 briefy, sędziowie LLM. Najmocniejszy claim pakietu, bez wartości po korekcie. |
| PC2 | METHOD_ONLY bije LABEL, +0,98 i +0,75, twierdzenie o istotności po korekcie wycofane | MEASURED, SUPPORTED_WITH_SCOPE | Jak PC1, bez twierdzenia po korekcie. Nie rozdziela metody od konkretności. |
| PC3 | Nazwisko na wierzch metody nie dodaje wykrywalnie, +0,21 i +0,17, TOST przy plus minus 0,5 w exp6 | MEASURED, PARTIAL | Bounded non-detection. Margines 0,5 to ponad połowa efektu PC1 w exp6, brak dowodu ustalenia marginesu przed danymi. |
| PC4 | NAME_ONLY nie bije LABEL, +0,25 i +0,40 n.s., CI do +0,69 i +0,71 | MEASURED, PARTIAL | Niewykrycie przy N=24. Dane zgodne z umiarkowanym efektem dodatnim. „Does nothing” niezarobione. |
| PC5 | Metoda nie bije GENERIC_SPECIFIC, +0,29 CI [-0,19, +0,75] | MEASURED, PARTIAL | Bounded non-detection, brak równoważności przy 0,5, moc tylko na duże efekty, MDE około 0,67 bez korekty według przybliżenia redteamu. |
| PC6 | Generyczna konkretność łapie większość albo prawie cały zysk | ASSUMED, CONTRADICTED w formie „essentially all” | Punktowo 0,46/0,92 przy pełnej aktywacji. GENERIC_SPECIFIC kontra LABEL samo n.s., Holm 0,309, wartość po korekcie i udział w zysku wycofane, nie cytować jako wyniku. Brak kontrastu ACTIVATION kontra GENERIC_SPECIFIC. |
| PC7 | Tytuł: pomaga przez konkretność, nie przez nazwiska | ASSUMED, PARTIAL | Mediacji nie testowano. Tytuł mocniejszy niż abstrakt i CI. |
| PC8 | Efekt odporny we wszystkich trzech dziedzinach | MEASURED, CONFLICT | Wyniki mówią odporność, ograniczenia mówią eksploracyjne przy 8 briefach. Dwa rejestry. |
| PC9 | Sędziowie ślepi, zakaz nazw 0/48 w obu eksperymentach | MEASURED, CONTRADICTED co do mianownika | Rachunkowo 96 generacji z nazwiskiem. Ślepota na etykietę, nie na zachowanie. Audyt tylko nazwiska, nie frameworka i techniki. |
| PC10 | Długość wyjścia płaska, 692 do 736 znaków | MEASURED, CONFLICT | STATISTICS.md podaje inne liczby exp6. Jedna wersja błędna albo liczona inaczej bez wyjaśnienia. |
| PC11 | Holm na sześciu ustalonych z góry kontrastach | ASSUMED, CONFLICT | STATISTICS.md pokazuje osiem dla exp6. Brak publicznej prerejestracji, „pre-specified” to deklaracja autorek. |
| PC12 | Dwa eksperymenty ustalone z góry, exp6 rozstrzyga | ASSUMED, PARTIAL | Te same briefy, kontrola po wynikach exp5 i krytyce. Adaptacyjny pilotaż, nie niezależna replikacja. |
| PC13 | Nazwisko to mnemonik dla człowieka, nie klucz aktywacji modelu | ASSUMED, UNKNOWN_SCOPE | Zero danych o ludziach, zero pomiaru aktywacji. Hipoteza interpretacyjna podana za mocno. |
| PC14 | Materiały zarchiwizowane, statystyka regenerowalna | ASSUMED, CONFLICT | Tekst mówi naraz „to be archived with a Zenodo DOI” i „Materials are archived”. Brak DOI, wersji, manifestu, ścieżki WORKSPACE niesamodzielne. |
| PC15 | Wcześniejsze nulle to artefakt sufitu | ASSUMED, PARTIAL | Zgodne z danymi, nieudowodnione. Tekst w sekcji 3.6 mówi to uczciwie, wstęp mocniej. |

## Najcięższe ataki, blokujące depozyt

1. **Tytuł i dyskusja mocniejsze niż CI** (PC6, PC7). „Through
   Instruction Specificity, Not Expert Names”, „helps no more than”,
   „essentially all” przy CI do +0,75 i braku równoważności przy 0,5.
2. **Brak kontrastu ACTIVATION kontra GENERIC_SPECIFIC.** Różnica
   średnich +0,46 bez CI, p i TOST. Nieistotność nie jest przechodnia,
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
   non-detection, efekt do +0,75 zgodny z danymi, bez „essentially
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
  wnioskowania brief, nie wywołania, bounded non-detection, MDE,
  rodzina korekty nazwana przed analizą. Bez niej audyt skończyłby
  się na „małe N”.
- **Claim ledger** rozdzielił MEASURED od ASSUMED i pokazał, że
  najmocniejsze zdania tekstu, PC6, PC7, PC13, nie mają statusu pomiaru.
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
- **Bramka nie ma egzekucji.** FAIL wstrzymuje depozyt tylko, jeśli
  Paulina i kolejna sesja uszanują wpis. Ledger obok manuskryptu
  jeszcze nie istnieje, ten raport jest materiałem do niego.
