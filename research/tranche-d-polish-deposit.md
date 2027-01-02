> Nakładka depozytu, 2026-12-30: ten plik jest historycznym zapisem roboczym z datą, a jego twierdzenia i statusy zastępuje [spis twierdzeń manuskryptu w sekcji 8](../paper/manuscript-pl.md#8-ograniczenia-spis-twierdzeń-i-decyzje-otwarte). Czytaj go jako dowód przebiegu pracy, nie jako twierdzenie artykułu.

> Wersja angielska: [tranche-d-polish-deposit-en.md](tranche-d-polish-deposit-en.md). Polski oryginał jest źródłem; przy rozjeździe wygrywa wersja polska.

# Tranża D: wersja polska i pakiet depozytu bez depozytu

Data: 2026-12-29 19:07 CET. Zero depozytu, zero zgłoszenia, zero publikacji.

Nota korekty 2026-12-30, runda 20. Linie placeholderów
autorstwa i licencji poniżej są datowaną migawką tego zapisu.
Nie rządzą teraz. Paulina Janowska ustaliła autorstwo
artykułu 2026-12-29 o 19:06 CET, słowami „Paulina i Gniewka
razem”, tylko dla artykułu. Licencja pakietu to były wtedy wszystkie
prawa zastrzeżone, bez udzielonej otwartej licencji, jak
podawał wtedy ../LICENSE.md. Dnia 2027-01-02 licencja zmieniła się
na podział z bieżącego ../LICENSE.md: tekst i zapisy CC BY-NC-ND 4.0,
kod MIT OR Apache-2.0, logo i znaki ANTYDIZAJN zastrzeżone.

## Wynik

- paper/manuscript-pl.md, wersja polska: polskie tłumaczenie manuskryptu źródłowego
  paper/manuscript.md, wersja angielska, historyczny sha256 źródła
  15e7c525eb38382c6bac6a74cee4865f211bf947c82fbd4551dde574c6f33287,
  historyczny sha256 tłumaczenia polskiego
  f15db40bb6843aca3aad55853df19ba8d1f4d37ae2ab3785a3537d179f85d8c8.
  Nota tłumaczenia w pliku nazywa hash źródła wprost i stoi poza
  tłumaczoną treścią.
- deposit-package/: przygotowany pakiet bez depozytu, status BLOCKED,
  manifest sha256 b671c8cbae3ff9784bac80a74da32d9e3aa7399e38578937ffd6bfedd1920a67.

## Mianowniki tłumaczenia

- Tokeny liczbowe: 231/231 zgodnych, 105/105 unikalnych, zero brakujących,
  zero nadmiarowych, po wyłączeniu noty tłumaczenia z hashem źródła.
  Metoda: multizbiór tokenów liczbowych z regex, porównanie EN na PL.
- Nagłówki: 11/11. Referencje arXiv: 14/14 wystąpień, identyfikatory
  w tej samej kolejności. Hashe sha256 w referencjach: zgodne.
- Statusy bez zmian: PASS 6/6, FAIL 8/8, BLOCKED 7/7, Holm 6/6.
- Rozmiar: źródło 411 linii, 3811 słów, 24172 B; tłumaczenie 412 linii,
  3420 słów, 25981 B. Różnica linii to nota tłumaczenia.
- Emdash: 0 w tłumaczeniu i pakiecie, 9 plików sprawdzonych.

## Pakiet depozytu, mianowniki

- Pliki pakietu: 8/8, w tym MANIFEST.sha256.
  paper/manuscript.md, paper/manuscript-pl.md, .zenodo.json,
  CITATION.cff, README.md, LICENSE, AUTHORSHIP-BLOCKED.md,
  MANIFEST.sha256.
- Manifest: 7/7 plików poza manifestem, sha256sum -c raportuje OK 7/7.
  Kopie w paper/ mają hashe identyczne z plikami w folderze artykułu.
- Metadane placeholder: 2/2 pliki, .zenodo.json i CITATION.cff.
  Autorstwo w obu wyłącznie
  PLACEHOLDER-BLOCKED-authorship-decision-per-work, bez nazwisk,
  afiliacji i ORCID. JSON zweryfikowany parserem.
- Licencja placeholder: LICENSE oraz pole license w .zenodo.json,
  PLACEHOLDER-BLOCKED-license-decision. Żadna licencja nie została
  wybrana ani udzielona, w szczególności nie podstawiono CC-BY-4.0
  z szablonu skilla.
- Język pakietu: dokumentacja pakietu po angielsku, paper/manuscript-pl.md
  po polsku na jawne polecenie tranży o wersji polskiej. Pakiet nie jest
  publiczny i jest BLOCKED, więc reguła jednego języka depozytu
  publicznego nie jest tu twierdzona jako spełniona dla depozytu.

## Blokady, bez zmian

1. Autorstwo i ujawnienie AI per dzieło: BLOCKED do decyzji z Pauliną
   Janowską dla tego dzieła, zapisanej w ledgerze obok manuskryptu.
   Bez domyślnego ustawienia z innego dzieła.
2. Licencja: BLOCKED, placeholder.
3. Bramka redteam na dokładnym hashu artefaktu do depozytu: wymagana
   przed depozytem, kanon 1.2.0, sha256 ciała kanonu
   e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96.
   Ten pakiet nie twierdzi PASS i ta tranża nie wykonywała ataków
   bramki, mianownik ataków tej tranży 0/0, bo zakresem było
   tłumaczenie i pakiet bez depozytu.

## Skille, pokrycie odczytu nazwane wprost

- anti-hallucination-protocol: 225/225 linii.
- brutal-truth-anti-sycophancy: 178/178 linii.
- gniewka-work-model: 654/654 linii.
- research-deposit-and-review: 573/573 linii.
- kanon bramki 1.2.0: 212/212 linii.
- research-paper-writing: 220/2514 linii, część bramkowa na górze pliku.
  Luka nazwana wprost: reszta to pipeline konferencji ML z szablonami,
  nieużyta w tej tranży tłumaczeniowej. Nie twierdzę odczytu w całości
  tego jednego skilla.

## Co dalej

Decyzja Pauliny per dzieło o autorstwie i ujawnieniu, decyzja o licencji,
potem bramka redteam na dokładnym hashu pakietu i dopiero wtedy ewentualny
depozyt. Do tego czasu BLOCKED.

---

[Powrót do indeksu badań](README.md#polski)
