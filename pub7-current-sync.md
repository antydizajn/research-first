# pub7: synchronizacja CURRENT-STANDARD EN/PL do stanu 2027-01-02

Data: 2027-01-02. Zakres: tylko CURRENT-STANDARD-EN.md,
CURRENT-STANDARD-PL.md i ten raport. Bez pushu.

## Co zmieniono w obu wersjach

- Data statusu: 2026-12-31 na 2027-01-02. Pakiet nazwany
  wersją 2027-01-02-r5, zgodnie z github-package/README.md.
- Licencja (zapis: licencja-decyzja-2027-01-02.md): kod
  MIT OR Apache-2.0 do wyboru odbiorcy; tekst artykułu oraz
  zapisy badań i bramki CC BY-NC-ND 4.0, dosłownie,
  niekomercyjnie, z autorstwem obu autorek, bez utworów
  zależnych; logo i znaki ANTYDIZAJN wszystkie prawa
  zastrzeżone. Zakres rozstrzyga github-package/LICENSE.md.
- Gotowe ludzkie etykiety: nowy punkt 4. AVeriTeC i HaluEval
  2026-12-31, SciFact 2027-01-01, VitaminC z Hugging Face
  2027-01-02 (receipt hf-human-labels-receipt.md). Sprawdziły
  komponent zawierania i zaślepione audytorki modelowe, nie
  walidator jako całość, pokrycie na HaluEval 0 ze 160.
  Ludzkich etykiet własnych odpowiedzi: 0. Gotowe etykiety nie
  potwierdzają trafności odpowiedzi ani kolejności.
- Scorer nazwany poprawnie: walidator struktury wierszy
  dowodowych (structure validator), nie scorer jakości
  odpowiedzi. claim_validity oznaczone jako nazwa
  odziedziczona. Liczby bez zmian: testy 143 z 143, sondy
  redteamu F FAIL 19 z 22, PASS 3 z 22 na granicach S4, S5, S16.
- Depozyt: bajty publicznie w repozytorium GitHub, to tylko
  depozyt u hosta kodu. Depozytu zapisowego z DOI nie
  wykonano, DOI nie ma, czasopismo, zgłoszenie, recenzja
  i publikacja nietwierdzone. Stare sformułowanie o braku
  depozytu w ogóle usunięte jako nieaktualne wobec GitHuba.
- Q0: kandydat v13 z sekcji 13
  (q0-experiment/v13/PROTOCOL-v13-EN.md i -PL.md, README EN/PL),
  niezamrożony, każda otwarta granica liczbowa propozycją
  niezamrożoną, proponowane 312 kompletnych par też, danych
  konfirmacyjnych brak, labellerzy ludzcy 0. Rozróżnienie:
  ten v13 to nie projekt naprawy mocy z sekcji 9 o tej samej
  nazwie z noty wieczornej 2026-12-31. Wersje v2 do v12
  przeniesione do historii jako zastąpione. Night4, Night9
  i Night11 nadal eksploracyjne, nie cytować wobec Q0 v13.
- Stop dokumentacji, 2027-01-02: sekcja aktualizacji na końcu
  obu plików zamyka rundę dokumentacyjną. Następna zmiana mapy
  wymaga pokwitowania albo zapisu zmieniającego status
  (zamrożenie, depozyt z DOI, ludzkie etykiety własnych
  odpowiedzi, decyzja Pauliny), w obu wersjach w tej samej
  zmianie. Interpretacja do potwierdzenia przez rodzica: stop
  zapisany jako reguła zamykająca rundę, nie jako zamrożenie
  plików.

## Weryfikacja

- grep: MIT OR Apache-2.0 i CC BY-NC-ND po 2 wystąpienia
  w każdym pliku; AVeriTeC, VitaminC, walidator struktury /
  structure validator, brak DOI / no DOI, kandydat v13 /
  v13 candidate, Stop dokumentacji / Documentation stop obecne
  w obu.
- Brak starych twierdzeń: kandydat v12, scorer dowodów /
  evidence scorer, data statusu 2026-12-31 - zero trafień.
- Bez emdashy i endashy. Numeracja punktów 1 do 6 spójna
  w obu wersjach.
- sha256: CURRENT-STANDARD-EN.md
  1d8d94626735aa568caa3f4e9e10e670593011c0b478bff3edd0d22353ad086b
  (11084 B), CURRENT-STANDARD-PL.md
  1efd926851243178648ebf3447347b1906ff11cd104ba723c84dc00d7a02b193
  (11694 B).
- Źródła: licencja-decyzja-2027-01-02.md,
  hf-human-labels-receipt.md, github-package/README.md
  i README.pl.md, scorer-v2/README.md,
  q0-experiment/v13/README.md i README.pl.md. Nic nie
  pushowano, innych plików nie ruszano.
