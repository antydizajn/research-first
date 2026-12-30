> Nakładka depozytu, 2026-12-30: ten plik jest historycznym zapisem roboczym z datą, a jego twierdzenia i statusy zastępuje [rejestr twierdzeń manuskryptu w sekcji 8](../paper/manuscript-pl.md#8-ograniczenia-rejestr-twierdzeń-i-decyzje-otwarte). Czytaj go jako dowód przebiegu pracy, nie jako twierdzenie artykułu.

> Wersja angielska: [audit-gaps-en.md](audit-gaps-en.md). Polski oryginał jest źródłem; przy rozjeździe wygrywa wersja polska.

# F8: luki z realnych audytów naprawione w skillach

Data: 2026-12-29, 13:21-13:23 CET. Wejście: research/born-ramsey-audits.md po polsku
i research/priming-audit.md po polsku, nazwy historyczne f7 i f6, sekcje „gdzie skill był dekoracją”.
Jedyna pisarka, edycje w miejscu wykonania reguły, nie deklaracją
na górze pliku. Cztery skille edytowane, pozostałe 20 bez zmian,
bo audyty nie wykazały w nich tych luk.

## Luka 1: żaden skill nie wymagał ataku na enkoder, monotoniczność
i proweniencję ponad limitem narzędzia

Dowód: Ramsey v2, DRAT dowodzi formuły, nie kodowania; L1/L2 tylko
dla małych n; lista frontów fałszywa dla 4/15 bez domknięcia
monotoniczności; R(5,7)>45 i R(6,6)>52 ponad capem drivera 20M
bez opisanej metody.

- **research-deposit-and-review** (36171 B na 39635 B): nowa sekcja
  „Computational claim attack classes” po honest-completeness flag,
  pięć klas obowiązkowych z mianownikiem i dyspozycją: atak na
  enkoder i łamanie symetrii (niezależny enkoder, liczba klauzul
  wobec formy zamkniętej, albo status CONDITIONAL; zakres
  weryfikacji symetrii nazwany), domknięcie monotoniczności tabel
  rekordów, proweniencja ponad capem narzędzia per artefakt,
  rekonsyliacja arytmetyki (rozkłady sumują się do mianownika,
  luki liczników rozliczane pozycja po pozycji, jedna wersja
  każdej powtarzanej liczby), weryfikacja wykonana, nie deklarowana.
  Soczewka MATH-RIGOR w multi-lens review musi te klasy wykonać,
  recenzja samej prozy nie audytuje obliczeń. Krok REVIEW workflow
  dostał mianownik wykonanej weryfikacji.
- **foundational-math-paper-audit** (22323 B na 24646 B): nowa sekcja
  4H „Computational claim gate” przed adversarial review loop,
  cztery klasy z odesłaniem do pełnego kontraktu w depozycie.
- **mathematical-preprint-hardening** (6537 B na 8104 B): bramka
  wydania w kroku 7 wymaga ataku na enkoder, monotoniczność
  i proweniencję ponad capem dla manuskryptów obliczeniowych.
- **born-rule-reconstruction-paper** (8159 B na 9361 B): briefy
  redteam w Phase 6 muszą atakować te klasy przy twierdzeniach
  obliczeniowych; przy okazji stara terminologia „timeout leaves
  the gate open” zamieniona na bramka niezaliczona (BLOCKED),
  zgodnie z kanonem 1.0.0.

## Luka 2: hardening bez synchronizacji ledgeru po zmianie numeracji

Dowód: born, ledger cytowań twierdzi [1]-[14] przy bibliografii
[15], numeracja twierdzeń w ledgerze stara, pliki poboczne głoszą
statusy cofnięte przez ledger.

- **mathematical-preprint-hardening**, krok 6: synchronizacja
  ledgerów po każdej zmianie numeracji w tej samej zmianie, mapowanie
  stare na nowe dla ledgeru twierdzeń, ledgeru cytowań, apendyksów,
  tabel i plików pobocznych, potem grep na przestarzałe numery
  z zerem niewyjaśnionych trafień, mianownik wpisów zsynchronizowanych
  na całość. Pliki poboczne i wersje krótkie z banerem statusu
  zgodnym z ledgerem albo poza pakietem publicznym.
- **foundational-math-paper-audit**, sekcja 4D punkt 5: ta sama
  synchronizacja rozciągnięta z cytowań na numerację twierdzeń,
  ledger twierdzeń, pliki poboczne i wersje krótkie, grep
  i mianownik jak wyżej. Ledger, którego zakres nie zgadza się
  z bibliografią, blokuje zgłoszenie.

## Luka 3: przeszukanie nowości i weryfikacja obliczeniowa
deklarowane, nie wykonywane

Dowód: born, skryptów verify nie uruchomiono, przeszukania literatury
dla Lematu 3.1 i Propozycji 6.6 nie wykonano; priming, skill nie
przeliczył niczego, liczby sprzeczne między dokumentami.

- **born-rule-reconstruction-paper**: Phase 1, przeszukanie nowości
  wykonane i zalogowane per twierdzenie nośne, zapytania wykonane
  na zaplanowane, trafienia przejrzane na znalezione, daty; status
  cytowania zgodny z tym, co faktycznie przeczytano, abstrakt daje
  co najwyżej METADATA, nigdy SOURCE-LEVEL. Phase 4: weryfikacja
  wykonana, nie deklarowana, skrypty uruchomione na zaplanowane
  z kodami wyjścia, kroki dowodu sprawdzone obliczeniowo na całość
  nośną, nieuruchomiony skrypt nazwany i bez statusu.
- **mathematical-preprint-hardening**: krok 7, wykonana weryfikacja
  z mianownikiem i kodami wyjścia; pitfall nowości: przeszukanie
  wykonane i zalogowane w tej sesji, deklarowane albo zaplanowane
  nie zarabia języka nowości, spójność wewnętrzna to nie przeszukanie
  literatury.
- **foundational-math-paper-audit**: sekcja 4C punkt 9, ta sama reguła
  dla skryptów weryfikacyjnych i przeszukania nowości; checklista
  końcowa nowości dostała punkt o wykonaniu i logu przeszukania.
- **research-deposit-and-review**: klasa 5 nowej sekcji i krok REVIEW,
  weryfikacja tylko z tego sesyjnego uruchomienia, manifest
  środowiska, timing bez środowiska to deklaracja; rekonsyliacja
  liczb z priming jako klasa 4.

## Weryfikacja

- Harness eval_skille.py --backup backup-przed: exit 0, skille bez
  FAIL 24/24, emdash-added PASS 24/24, canon-gate-ref PASS 24/24.
  WARN dead-paths 6/24 zostaje długiem wcześniejszych faz, poza F8.
- Diff przeciw kopiom sprzed F8: deposit +57 -3 linie, foundational
  +28 -1, hardening +18 -2, born +4 -2 (długie linie). Emdashów
  w dodanych liniach 0/4 plików, grep osobno per plik.
- Grep klas ataków i reguły wykonania: trafienia we wszystkich
  czterech edytowanych skillach.

Limit wprost: harness jest leksykalny, PASS dowodzi obecności reguły
w tekście, nie zachowania przy następnym depozycie. Pierwszy realny
test to ponowny atak bramki na poprawione born i Ramsey oraz
przeliczenie priming z danych surowych, czego ta faza nie robiła.

---

[Powrót do indeksu badań](README.md#polski)
