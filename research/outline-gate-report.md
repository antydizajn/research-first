> Nakładka depozytu, 2026-12-30: ten plik jest historycznym zapisem roboczym z datą, a jego twierdzenia i statusy zastępuje [rejestr twierdzeń manuskryptu w sekcji 8](../paper/manuscript-pl.md#8-ograniczenia-rejestr-twierdzeń-i-decyzje-otwarte). Czytaj go jako dowód przebiegu pracy, nie jako twierdzenie artykułu.

> Wersja angielska: [outline-gate-report-en.md](outline-gate-report-en.md). Polski oryginał jest źródłem; przy rozjeździe wygrywa wersja polska.

# Bramka konspektu artykułu research-first, werdykt

Werdykt zapisany: PASS 9/9 bez FAIL, runda 7, 2026-12-29 16:22 CET.
Nota korekty 2026-12-29: cytowany dowód per atak 0/9, kompletność
BLOCKED, planu rundy 7 w pakiecie nie ma, wpis korygujący w ledgerze
konspektu nazywa lukę. Zapisany PASS nie jest podbijany do bramki
zaliczonej na obecnym hashu konspektu.
Artefakt research/article-outline.md, oryginał polski, sha256
178bbb46cb6bc96bca6a5bc327321fcd396f63dc9e74f143fe68b87fa7293605.
Plan rundy 7 sha256
03f780df300f17204e6e04f0f8eb0a0c9fe44aa8040d2c4f2503ecc7fc410d5a.
Kanon bramka-redteam 1.1.0, sha256 ciała
0d1c8e0b43e717f02a49348b120b4bcdabf198e501c01b777df252fce9385441.
Ledger przy artefakcie article-outline-gate-ledger.jsonl,
łańcuch hashy 7 wpisów, głowa
47cd7c03b6132df91c9844595756617448625c0352cbcdc61e34b52ef5c4439f.
Nota korekty 2026-12-29: to stan historyczny z chwili werdyktu.
Ledger w pakiecie leży jako gate/outline-gate-ledger.jsonl i ma
obecnie 9 wpisów, głowa łańcucha zmieniła się wpisami korygującymi
8 i 9. Hash artefaktu 178bbb46 nie jest hashem obecnego konspektu
po nagłówku z linkiem krzyżowym, co nazywa wpis 9 ledgera.
Nota korekty 2026-12-29 runda 12: hash konspektu w chwili
tej noty, 2026-12-29 23:08 CET, to
db5d6a0a34727e598b14041bd9d17e129d9862ca40b1d437c2408637a7308966,
ani hash PASS rundy 7 178bbb46, ani hash korekty wpisu 9
e1c187a983c9a368a599afbf2a98a0162ca33615ffae985511db98bbd2774e5d,
bo konspekt zmieniał się też po wpisie 9 w późniejszych
naprawach. Późniejsza zmiana konspektu unieważnia tę liczbę
i wymaga przeliczenia przed zamrożeniem każdego nowego
hasha pakietu.
Historycznego werdyktu nie przepisano.
Nota korekty 2026-12-30, runda 5: rejestr konspektu ma
obecnie 10 wpisów, a trzy rejestry razem 68 wpisów, angielski
45, polski 13 i konspektu 10, według indeksu gate. Liczba
9 wpisów powyżej była stanem z 2026-12-29 przed wpisem
korygującym 10. Historycznego werdyktu nie przepisano.
Zero prozy manuskryptu. PASS bramki konspektu nie otwiera prozy:
decyzje Pauliny 1-3 z receiptem, doczytanie PARTIAL i luk,
wykonanie drogi priming i weryfikacja tożsamości osób rynku
stoją w warunku startu prozy w konspekcie.

## Przebieg rund, mianownik 9 każda

- Runda 1, hash 94bee3a1: FAIL, 4 PASS i 5 FAIL. Klasyfikacja
  FULL niespójna, procenty bez zakresu, rynek jako dowód,
  samoodniesienie C12 bez granicy, decyzje bez reguły
  przejściowej, liczby priming bez FAIL przy liczbach.
- Runda 2, hash c8427e9e: FAIL, 4 PASS i 5 FAIL. Wiersz 5
  unia jako FULL, zakres C11 nienazwany, alternatywa luk
  appendix omijała akceptację Pauliny.
- Runda 3, hash 9c321fca: FAIL, 4 PASS i 5 FAIL. Shah
  i Van Buren w podstawie C2, nakładka PARTIAL i luk,
  wiersze 16 i 27, rynek kategorie i metadane, haszy born
  i Ramsey brak w raporcie f7.
- Runda 4, hash dd796784: FAIL, 4 PASS i 5 FAIL. Nagłówek
  ugruntowania ponad ablację, decyzja priming bez wykonania,
  mianownik rynku 13 wobec 12, luka bibliografii wiersza 8,
  promocja Ramsey poza wstrzymaniem.
- Runda 5, hash 18cdb953: FAIL, 3 PASS i 6 FAIL. Shah
  w C8, połowa zysku bez liczb, sekcja 8 bez claimu, rho bez
  definicji, luki wierszy 5 i 13, nazwa oferty z metadanych,
  nagłówki teatr i dekoracja ponad claimy.
- Runda 6, hash 6410c640: FAIL, 8 PASS i 1 FAIL. Warunek
  weryfikacji tożsamości i homonimów osób rynku oraz próbka
  celowa zgubione z raportu rynku.
- Runda 7, hash 178bbb46: PASS, 9 PASS i 0 FAIL, klasy a-e,
  trzy soczewki read-only bez transkryptu autorki, briefy ze
  skillami w całości.

Każda naprawa: backup hashy w folderze misji, nowy hash, nowy
zamrożony plan, ponowny atak klas obowiązkowych w całości.
Plany: article-outline-attack-plan.md oraz rundy 2-7
article-outline-attack-plan-roundN.md.

## Granice nazwane wprost

Ten sam model soczewek, niezależność transkryptu, nie modelu.
PASS dotyczy konspektu o tym hashu i spójności wewnętrznej
oraz proweniencji w nim, nie prawdziwości prac arXiv ani
skuteczności metody research-first. Zmiana konspektu unieważnia
PASS dla nowej wersji. Koszt bramki, 7 rund po 9 ataków, nie jest
policzony jako rachunek artykułu, C9 dalej INCONCLUSIVE w zapisie datowanym, nota korekty 2026-12-29: status rządzący to niezmierzone, bez testu kosztu.

## Decyzje Pauliny otwarte po PASS

1. BLOCKED w cronie kontra kanon 1.1.0, do decyzji obowiązuje
   kanon.
2. Autorstwo AI i disclosure per dzieło przed depozytem.
3. Droga priming: przeliczenie i replikacja z wykonaniem albo
   pilot jako pilot z werdyktem FAIL w tekście.
4. Archiwum Hermesa poza artykułem, prozy nie blokuje.

---

[Powrót do indeksu badań](README.md#polski)
