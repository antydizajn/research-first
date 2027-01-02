> Nakładka depozytu, 2026-12-30: ten plik jest historycznym zapisem roboczym z datą, a jego twierdzenia i statusy zastępuje [spis twierdzeń manuskryptu w sekcji 8](../paper/manuscript-pl.md#8-ograniczenia-spis-twierdzeń-i-decyzje-otwarte). Czytaj go jako dowód przebiegu pracy, nie jako twierdzenie artykułu.

# Ledger bramki manuskryptu angielskiego, pełna treść polska

Wersja angielska, zapis maszynowy źródłowy: [manuscript-gate-ledger.jsonl](manuscript-gate-ledger.jsonl)

sha256 pliku źródłowego: `5693f9f6ded3ca980063057d5a3519c9ad4b6091eda6ae4b0ea841d0d3480c20`

Ta strona jest pełną polską treścią każdego wpisu tego ledgera,
każde pole każdego wpisu, w tej samej kolejności co JSONL,
w tabeli pole po polu z dowodami. To nie jest streszczenie.
Cytaty z artefaktów i dowody cytowane zostają w języku artefaktu,
bo są dowodem, reszta pól jest po polsku. Przy rozjeździe tej
strony z JSONL wygrywa JSONL. Historii JSONL nie przepisano.

## Luki historii nazwane, nota korekty 2026-12-29

- Kompletność tego ledgera: BLOCKED. Ten ledger ma dwa
  zapisane PASS: wpis 24, runda 13, na hashu 15e7c525,
  z cytowanym dowodem 9/9, oraz finalny wpis 41, runda 22,
  na hashu edb0c6b1, z gołymi PASS per atak i cytowanym
  dowodem 0/9, nota korekty 2026-12-29, runda 6. Wpis 42
  koryguje kompletność i część dyspozycji o autorstwie.
- Werdykty korygujące po fakcie rund 14 do 21, wpisy 26, 27, 29,
  31, 33, 35, 37 i 39, razem 8/8: mianownik 9/9, ale bez planu,
  hasha planu, czasu zamrożenia, klas, recenzentek, dowodu per atak
  i dyspozycji we wpisie werdyktu. Ataki PASS są gołą liczbą,
  ataki FAIL listą w polu podsumowania. Rundy 16 do 21 bez pola
  hasha ciała kanonu we wpisie werdyktu. Kompletność tych 8
  werdyktów: BLOCKED, nazwana tutaj, historii nie przepisano.
- Plany rund 1 do 21 nie leżą w pakiecie, w gate jest tylko plan
  rundy 22. Plan rundy 17 z definicjami ataków a1 do e2 nie leży
  w pakiecie, definicje cytuje wpis 42 z zapisu roboczego.
- Łańcuch hashów: wpisy 1 do 7, 9 i 11 bez pola hasha poprzedniego
  wpisu. Wpisy 8, 10 i 12 mają hash poprzedniej linii z końcem
  linii i podstawę nienazwaną we wpisie. Od wpisu 13 łańcuch
  przelicza się bez rozjazdu do wpisu 44, nota korekty 2026-12-29
  runda 10: wpisy 13 do 24 i 42 do 44 nazywają podstawę sha256
  poprzedniej linii bez końca linii, a wpisy 25 do 41, razem 17
  wpisów, nazywają ją tylko sha256 bajtów poprzedniej linii
  ledgera, bez rozstrzygnięcia końca linii w samym wpisie.
  Dopiero przeliczenie z bajtów linii rozstrzyga wpisy 25 do 41
  na wariant bez końca linii. Dawne brzmienie tego nagłówka
  twierdziło o zakresie 13 do 44 więcej, niż wpisy 25 do 41
  nazywają, i jest zastąpione tą notą, historii JSONL nie
  przepisano. Nota korekty 2026-12-29 runda 8:
  dawny koniec zakresu na wpisie 43 zaniżał zweryfikowany łańcuch
  o jeden wpis, wpis 44 też weryfikuje się tą podstawą jako sha256
  linii 43 bez końca linii, przeliczone z bajtów linii 13 do 44,
  32 na 32. Łańcucha w podstawie nazwanej od
  wpisu 13 nie ma do wpisu 12 włącznie, to nie są trzy pęknięcia.
- Wpisy planów rund 15 do 22 bez czasu zapisu wpisu, tylko czas
  zamrożenia planu, więc z ledgera nie da się sprawdzić, czy hash
  planu był w ledgerze przed wykonaniem ataków.
- Wpisy 43 i 44 to samokontrole pisarki rund 23 i 24,
  recenzentki niezależne 0/9, werdykt BLOCKED. Nie są
  werdyktem PASS dla manuskryptu. Osobnego pliku planu nie ma,
  definicje ataków zamrożono w samym wpisie werdyktu, o tym
  samym czasie co werdykt, nota korekty 2026-12-29. Cytaty
  wpisu 44 dotyczą wersji na hashu e67147e7, zastąpionym
  naprawą, 8/9 z manuskryptu i 1/9 z README. Nota korekty
  2026-12-30, naprawa 41C: dawne przeliczenie obecności tych
  cytatów w późniejszych plikach usunięto z tej preambuły.
  Liczono je 2026-12-29, runda 17, na manuskrypcie EN sha256
  3967ecee3992469dbe283ad952dba2e074f5e09fc515feae3f2de57a6f1b32e1
  i README EN sha256
  2b9cc19b80d34a26ef3216222af78fba69273e0ff2f05427c0058116c84945f3.
  Ta preambuła nie podaje liczby cytatów obecnych w bajtach
  o innym hashu i nie obiecuje przeliczenia przed zamrożeniem
  kolejnego hasha pakietu. Zapis 9/9 we wpisie 44 stoi jako
  historia wersji o hashu nazwanym w tym wpisie.
- Nota korekty 2026-12-29, cytaty wpisu 44: pole podsumowania
  polskiego mówi o cytatach dosłownych 9/9 dla hasha nazwanego
  we wpisie.
  Rozbicie mianownika: 8/9 cytatów z manuskryptu angielskiego
  i 1/9 z README, cytat e1 o mapie gate. Zapis 9/9 w JSONL stoi
  jako historia, ta nota go koryguje, historii nie przepisano.
- Luki pozostałych ledgerów, nota korekty 2026-12-29: ledger
  manuskryptu polskiego nie ma w gate planu rundy 2, werdykty
  rund 1 i 2 są gołymi PASS per atak poza e2, kompletność
  BLOCKED. Werdykty korygujące rund 14 do 21 tego ledgera mają
  kompletność BLOCKED 8/8, jak wyżej. Pełne wyliczenie luk stoi
  w sekcjach luk trzech polskich stron ledgerów.
- Nota korekty 2026-12-29, runda 4, lista luk kompletna:
  pola hasha ciała kanonu brakuje w 18 wpisach tego
  ledgera, liniach 1 do 12 oraz 29, 31, 33, 35, 37 i 39,
  więc także w werdyktach korygujących rund 16 do 21.
  Dyspozycji brakuje we wpisach werdyktów w liniach 1, 2,
  3 i 5 oraz w każdym werdykcie korygującym rund 14 do
  21, liniach 26, 27, 29, 31, 33, 35, 37 i 39,
  a recenzentek brakuje w tych samych werdyktach
  korygujących. W ledgerze konspektu podstawa łańcucha
  jest nienazwana w liniach 1 do 7, nazwana w linii 8
  i zmieniona w linii 9 na sha256 bajtów poprzedniej
  linii bez końca linii. Podsumowanie liczące jedną rundę
  angielską bez pliku planu zaniża listę: planów rund 1 do
  21 nie ma, a rundy 23 i 24 nie mają osobnego pliku
  planu. Historii JSONL nie przepisano.
- Nota korekty 2026-12-29, runda 5, lista luk na poziomie
  pól: werdyktom korygującym rund 14 do 21 brakuje klas
  8/8 i pól plan, plan_sha256 i plan_frozen_time 8/8,
  obok luk nazwanych wyżej, a ich zapis per atak to pole
  podsumowania, nie cytowany dowód. Wpisom planów rund
  15 do 22 brakuje klas, recenzentek, mianownika
  zaplanowanych, uchylenia i pola czasu zapisu albo
  werdyktu. Wpisowi korekty 42 brakuje klas, recenzentek,
  mianownika i dyspozycji. Pełna lista znanych luk na
  poziomie pól dla trzech rejestrów stoi w indeksach
  gate, kompletność BLOCKED, historii JSONL nie
  przepisano.
- Nota korekty 2026-12-29, runda 6, przeliczenie pól tego
  rejestru w uniwersum z indeksów gate: plan w 1, 16, 26,
  27, 29, 31, 33, 35, 37, 39; plan_sha256 w 2, 3, 5, 7, 9,
  11, 16, 26, 27, 29, 31, 33, 35, 37, 39; plan_frozen_time
  w 1 do 12, 16, 26, 27, 29, 31, 33, 35, 37, 39; klasy
  w 1 do 6, 16, w liniach planów i korekt 25 do 40
  wymienionych w nocie rundy 5 oraz w 42; mianownik w 4, 6,
  8, 10, 12, 16, 25, 28, 30, 32, 34, 36, 38, 40, 42;
  recenzentki w 1 do 7, 9, 16, w liniach planów i korekt
  25 do 40 oraz w 42; dowód per atak w 1, 2, 3, 5, 26, 27,
  29, 31, 33, 35, 37, 39; dyspozycja w 1, 2, 3, 5, 26, 27,
  29, 31, 33, 35, 37, 39 oraz w 42, nota korekty
  2026-12-29, runda 7, linia 42 ma disposition_correction,
  które nie liczy się jako pole dyspozycji w uniwersum
  indeksów gate; kanon w 5, 7, 9; hash
  ciała kanonu w 1 do 12, 29, 31, 33, 35, 37, 39; czas
  zapisu albo werdyktu w 25, 28, 30, 32, 34, 36, 38, 40;
  uchylenie w 1 do 12, 25, 28, 30, 32, 34, 36, 38, 40; hash
  poprzedniego wpisu w 1 do 7, 9, 11; podstawa hasha w 1 do
  12. Artefakt i sha256 artefaktu są w każdym wpisie.
  Werdykty wpisów 7 i 9 zapadły przed kompletnym
  mianownikiem, 3/9 raportowanych i 6 oczekujących we
  wpisie 7 oraz 3/9 raportowanych we wpisie 9, zapisy per
  atak długości 3. Kompletność BLOCKED, historii JSONL nie
  przepisano.
- Nota korekty 2026-12-30, naprawa 35C: lista dowodu per atak
  w nocie rundy 6 wyżej jest za krótka. Zastępuje ją lista
  z [indeksu gate](README.pl.md). Cytowanego dowodu per atak
  brakuje w 17 z 24 wpisów werdyktu: 1, 2, 3, 5, 7, 9, 11,
  13, 26, 27, 29, 31, 33, 35, 37, 39 i 41. Werdyktów per atak
  brakuje w 14 z 24 wpisów werdyktu: 1, 2, 3, 5, 7, 9, 26, 27,
  29, 31, 33, 35, 37 i 39. Noty rundy 6 nie przepisano.
- Nota korekty 2026-12-30, naprawa 35C, tłumaczenie: pole
  korekta wpisu 5 w tabeli niżej jest teraz w całości
  po polsku. JSONL bez zmian.
- Nota korekty 2026-12-29, tłumaczenie wartości: wartości pól
  niecytatowych przetłumaczono w tej stronie na polski, w tym
  wpis 44 w całości poza cytatami z artefaktów. Cytaty zostają
  w języku artefaktu i są oznaczone jako cytat. Przy rozjeździe
  wygrywa JSONL.

- Nota korekty 2026-12-30, naprawa 40C: pełna lista luk
  tego rejestru zgodna z [indeksem gate](README.pl.md),
  pozycje 1 do 19 w kolejności indeksu, zastępuje listy
  luk z not wyżej tam, gdzie się różnią, w tym listy
  braku linku i podstawy hasha, które obejmują wpis 1.
  Rejestr ma 44 wpisy, 44 z 44 w tej liście. Braki:
  1 artefakt i sha256 w 0 z 44 wpisów; 2 plan w 10 z 44,
  wpisy 1, 16, 26, 27, 29, 31, 33, 35, 37 i 39,
  tożsamość rejestru w 44 z 44; 3 plan_sha256 w 15 z 44,
  wpisy 2, 3, 5, 7, 9, 11, 16, 26, 27, 29, 31, 33, 35,
  37 i 39, zewnętrzna kotwica planu w 44 z 44;
  4 plan_frozen_time w 21 z 44, wpisy 1 do 12, 16, 26,
  27, 29, 31, 33, 35, 37 i 39; 5 classes w 24 z 44,
  wpisy 1 do 6, 16, 25 do 40 i 42; 6 denominator
  w 15 z 44, wpisy 4, 6, 8, 10, 12, 16, 25, 28, 30, 32,
  34, 36, 38, 40 i 42; 7 reviewers w 26 z 44, wpisy
  1 do 7, 9, 16, 25 do 40 i 42, poświadczenie w 44 z 44;
  8 ataki przypisane każdej recenzentce w 29 z 44,
  wpisy 1 do 7, 9, 11, 16, 25 do 40 i 42 do 44;
  9 werdykty per atak w 14 z 24 wpisów werdyktu, wpisy
  1, 2, 3, 5, 7, 9, 26, 27, 29, 31, 33, 35, 37 i 39;
  10 cytowany dowód per atak w 17 z 24 wpisów werdyktu,
  wpisy 1, 2, 3, 5, 7, 9, 11, 13, 26, 27, 29, 31, 33,
  35, 37, 39 i 41; 11 disposition w 13 z 26 ocenianych
  wpisów, wpisy 1, 2, 3, 5, 26, 27, 29, 31, 33, 35, 37,
  39 i 42, dyspozycji per atak zapisano w 0 z 26;
  12 mianownik pokrycia z inwentarzem zakresu w 44 z 44,
  wpisy 1 do 44; 13 pole aneksu w 44 z 44, wpisy 1 do 44,
  jawne null stoi w 0 z 44; 14 canon w 3 z 44, wpisy 5, 7
  i 9, hash ciała kanonu w 18 z 44, wpisy 1 do 12, 29,
  31, 33, 35, 37 i 39; 15 czas wpisu albo werdyktu
  ze strefą czasową w 8 z 44, wpisy 25, 28, 30, 32, 34,
  36, 38 i 40; 16 waiver w 20 z 44, wpisy 1 do 12, 25,
  28, 30, 32, 34, 36, 38 i 40, jawne null stoi w 24 z 44,
  uchyleń ze słowami jest 0 z 44; 17 link do poprzedniego
  wpisu albo jawne null w 9 z 44, wpisy 1, 2, 3, 4, 5, 6,
  7, 9 i 11; 18 podstawa hasha albo jawne null w 12 z 44,
  wpisy 1 do 12; 19 zewnętrzna kotwica głowy w 44 z 44.
  We wszystkich 65 wpisach trzech rejestrów pola aneksu
  brakuje w 65 z 65 wpisów, mianownika pokrycia
  z inwentarzem zakresu brakuje w 65 z 65 wpisów,
  poświadczenia recenzentek brakuje w 65 z 65 wpisów,
  tożsamości rejestru brakuje w 65 z 65 wpisów
  i zewnętrznej kotwicy brakuje w 65 z 65 wpisów,
  według [indeksu gate](README.pl.md). Kompletność
  BLOCKED, historii JSONL ani tabel poniżej nie
  przepisano.

- Nota korekty 2026-12-30, naprawa 41C, wiązanie przeliczeń:
  liczby pól, łańcuchów hashów i luk w tej preambule policzono
  na bajtach rejestrów JSONL o sha256
  manuscript-gate-ledger.jsonl
  5693f9f6ded3ca980063057d5a3519c9ad4b6091eda6ae4b0ea841d0d3480c20,
  manuscript-pl-gate-ledger.jsonl
  9c8f00450526cf1e27d0c2de08ff6787748ac5e4d0840a031f629e93f6c3ca35
  i outline-gate-ledger.jsonl
  c0efad625329fdcc8dd2f18716d7eb74c56529765e1c2f352195950226b0c3ab.
  Przy innych bajtach tych rejestrów liczby tej preambuły ich
  nie opisują. Historii JSONL ani tabel poniżej nie przepisano.

- Nota korekty 2026-12-30, runda 5, mianowniki bieżące:
  rejestry mają razem 68 wpisów, angielski 45, polski 13
  i konspektu 10, przy 38 wpisach z werdyktem z 68 i 4
  zapisanych PASS. Szczegółowa lista luk przeliczona na
  68 wpisach stoi w [indeksie gate](README.pl.md) i zastępuje
  liczby not 40C i 41C powyżej tam, gdzie się różnią.
  Podsumowanie bieżące: pola aneksu brakuje w 65 z 68
  wpisów, a jawne null aneksu stoi w 3 z 68; mianownika
  pokrycia, poświadczenia recenzentek, tożsamości rejestru
  i zewnętrznej kotwicy brakuje każdorazowo w 68 z 68
  wpisów; odcisku wpisu brakuje w 57 z 68, a stoi
  i przelicza się w 11 z 68; kompletność BLOCKED zapisano
  w 7 z 68 wpisów, a samokontrole autorek są w 6 z 68.
  Not powyżej, historii JSONL ani tabel poniżej nie
  przepisano.

## Wpis 1

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 1 | artefakt (`artefact`) | manuscript.md |
| 1 | sha256 (`sha256`) | 45c26f130bddd07b37dceb357949e714e42ab983843fffdb820ee3dc71fcab29 |
| 1 | sha256 planu (`plan_sha256`) | 6c85b57dd07d334fd7fe92e70b20b5bd7881b85953c8a88f09db90154e4193df |
| 1 | kanon (`canon`) | bramka-redteam 1.2.0 e7b28fa7 |
| 1 | mianownik (`denominator`) | 9/9 |
| 1 | werdykt (`verdict`) | FAIL |
| 1 | PASS (liczba) (`pass`) | 4 |
| 1 | FAIL (liczba) (`fail`) | 5 |
| 1 | czas (`time`) | 2026-12-29T18:15:00+01:00 |

## Wpis 2

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 2 | artefakt (`artefact`) | manuscript.md |
| 2 | sha256 (`sha256`) | 5db8583aec2e0d2cc7308008ea3c4f26042c6c96643fe8367298b326671d604b |
| 2 | plan (`plan`) | manuscript-attack-plan-round2.md 97e284b9 |
| 2 | kanon (`canon`) | bramka-redteam 1.2.0 e7b28fa7 |
| 2 | mianownik (`denominator`) | 9/9 |
| 2 | werdykt (`verdict`) | FAIL |
| 2 | PASS (liczba) (`pass`) | 7 |
| 2 | FAIL (liczba) (`fail`) | 2 |
| 2 | ataki FAIL (`fails`) | a2; c2 |
| 2 | czas (`time`) | 2026-12-29T18:19:00+01:00 |

## Wpis 3

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 3 | artefakt (`artefact`) | manuscript.md |
| 3 | sha256 (`sha256`) | 3980dce8d57f58210328568f7f0e7b8a5bcfac0ac8030200c88d47f8a02be05f |
| 3 | plan (`plan`) | runda 3 niekompletna wobec kanonu |
| 3 | kanon (`canon`) | bramka-redteam 1.2.0 e7b28fa7 |
| 3 | mianownik (`denominator`) | 9/9 |
| 3 | werdykt (`verdict`) | FAIL |
| 3 | PASS (liczba) (`pass`) | 7 |
| 3 | FAIL (liczba) (`fail`) | 2 |
| 3 | ataki FAIL (`fails`) | a1; e1-process |
| 3 | czas (`time`) | 2026-12-29T18:22:00+01:00 |

## Wpis 4

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 4 | artefakt (`artefact`) | manuscript.md |
| 4 | sha256 (`sha256`) | 9906d25e35afa0f9774d2125b73c0018eac1a98c2615c368942207e886719c8f |
| 4 | plan (`plan`) | manuscript-attack-plan-round4.md |
| 4 | sha256 planu (`plan_sha256`) | 66c676e30af1925d56a79c69a78ca567d9a6a22885369e4a67e8d85931fa4b80 |
| 4 | kanon (`canon`) | bramka-redteam 1.2.0 e7b28fa7 |
| 4 | zdarzenie (`event`) | zamrożenie planu |
| 4 | czas (`time`) | 2026-12-29T18:23:00+01:00 |

## Wpis 5

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 5 | artefakt (`artefact`) | manuscript.md |
| 5 | sha256 (`sha256`) | 9906d25e35afa0f9774d2125b73c0018eac1a98c2615c368942207e886719c8f |
| 5 | plan (`plan`) | round4 |
| 5 | mianownik (`denominator`) | 9/9 |
| 5 | werdykt (`verdict`) | FAIL |
| 5 | PASS (liczba) (`pass`) | 8 |
| 5 | FAIL (liczba) (`fail`) | 1 |
| 5 | ataki FAIL (`fails`) | e1-freeze-time |
| 5 | korekta (`correction`) | czas zamrożenia planu zadeklarowany przed znacznikiem czasu briefu, kolejność nieudowodniona |
| 5 | czas (`time`) | 2026-12-29T18:24:00+01:00 |

## Wpis 6

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 6 | artefakt (`artefact`) | manuscript.md |
| 6 | sha256 (`sha256`) | 9906d25e35afa0f9774d2125b73c0018eac1a98c2615c368942207e886719c8f |
| 6 | plan (`plan`) | manuscript-attack-plan-round5.md |
| 6 | sha256 planu (`plan_sha256`) | 6339b607e50542e815cf3a10dc008077e01d7f5025c30497cfe53852c0f1f6b0 |
| 6 | kanon (`canon`) | bramka-redteam 1.2.0 e7b28fa7 |
| 6 | zdarzenie (`event`) | zamrożenie planu |
| 6 | czas (`time`) | 2026-12-29T18:24:00+01:00 |

## Wpis 7

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 7 | artefakt (`artefact`) | manuscript.md |
| 7 | sha256 (`sha256`) | 9906d25e35afa0f9774d2125b73c0018eac1a98c2615c368942207e886719c8f |
| 7 | plan (`plan`) | round5 |
| 7 | klasy (`classes`) | a; b; c; d; e |
| 7 | mianownik (`denominator`) | 3/9 raportowane, 6 oczekujących przy werdykcie |
| 7 | werdykt (`verdict`) | FAIL |
| 7 | werdykty per atak (`per_attack`) | a2: PASS; c1: PASS; e1: FAIL wcześniejszy FAIL na tym samym hashu i pola ledgera |
| 7 | dyspozycja (`disposition`) | edytuj artefakt, nowy hash, uzupełnij plan i ledger |
| 7 | czas (`time`) | 2026-12-29T18:34:00+01:00 |

## Wpis 8

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 8 | artefakt (`artefact`) | manuscript.md |
| 8 | sha256 (`sha256`) | 584336f3dfa8927ea218fc85ea22d93c13487a502876ef571222a3b06703fbc4 |
| 8 | plan (`plan`) | manuscript-attack-plan-round6.md |
| 8 | sha256 planu (`plan_sha256`) | b344e01800c415eaf876ab104fe03698f0ac11ea73ac382ac0d8944f655c8d9f |
| 8 | kanon (`canon`) | bramka-redteam 1.2.0 e7b28fa7 |
| 8 | klasy (`classes`) | a; b; c; d; e |
| 8 | recenzentki (`reviewers`) | soczewka1 a1 b1 d1; soczewka2 a2 c1 e1; soczewka3 b2 c2 e2 |
| 8 | zdarzenie (`event`) | zamrożenie planu |
| 8 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | 6ecd75f5b8832e7ca4db88977f37518ff073afed0fba0ec49d07d4a8a3653f02 |
| 8 | czas (`time`) | 2026-12-29T18:34:00+01:00 |

## Wpis 9

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 9 | artefakt (`artefact`) | manuscript.md |
| 9 | sha256 (`sha256`) | 584336f3dfa8927ea218fc85ea22d93c13487a502876ef571222a3b06703fbc4 |
| 9 | plan (`plan`) | round6 |
| 9 | klasy (`classes`) | a; b; c; d; e |
| 9 | mianownik (`denominator`) | 3/9 zgłoszone przy werdykcie |
| 9 | werdykt (`verdict`) | FAIL |
| 9 | werdykty per atak (`per_attack`) | b2: FAIL bibliografia niekompletna; c2: PASS; e2: FAIL zakres ledgera |
| 9 | dyspozycja (`disposition`) | pełne metadane, zakres ledgera, hashe artefaktów |
| 9 | czas (`time`) | 2026-12-29T18:38:00+01:00 |

## Wpis 10

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 10 | artefakt (`artefact`) | manuscript.md |
| 10 | sha256 (`sha256`) | 96f93751fd4606809c344df805d2295779735b9927ad47cda2a6e802dbc02428 |
| 10 | plan (`plan`) | manuscript-attack-plan-round7.md |
| 10 | sha256 planu (`plan_sha256`) | b3a46ef25feb460c9e041230827aaf33e96789c9dc61203396c0fe6712e42d3e |
| 10 | kanon (`canon`) | bramka-redteam 1.2.0 e7b28fa7 |
| 10 | klasy (`classes`) | a; b; c; d; e |
| 10 | recenzentki (`reviewers`) | soczewka1 a1 b1 d1; soczewka2 a2 c1 e1; soczewka3 b2 c2 e2 |
| 10 | zdarzenie (`event`) | zamrożenie planu |
| 10 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | 8b30f79746667f98debae356d65dc8581b6cb262b1066a9aca677e2cf5e3c45a |
| 10 | czas (`time`) | 2026-12-29T18:38:00+01:00 |

## Wpis 11

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 11 | artefakt (`artefact`) | manuscript.md |
| 11 | sha256 (`sha256`) | 96f93751fd4606809c344df805d2295779735b9927ad47cda2a6e802dbc02428 |
| 11 | plan (`plan`) | round7 |
| 11 | klasy (`classes`) | a; b; c; d; e |
| 11 | recenzentki (`reviewers`) | soczewka1; soczewka2; soczewka3 |
| 11 | mianownik (`denominator`) | 9/9 |
| 11 | werdykt (`verdict`) | FAIL |
| 11 | werdykty per atak (`per_attack`) | a1: PASS; a2: FAIL zakres streszczenia; b1: FAIL skala proweniencji; b2: FAIL identyfikatory własnych artefaktów; c1: PASS; c2: PASS; d1: PASS; e1: FAIL plan brief historia czas; e2: FAIL status runda |
| 11 | dyspozycja (`disposition`) | napraw wszystko, nowy hash, plan rundy 8 |
| 11 | kanon (`canon`) | bramka-redteam 1.2.0 e7b28fa7 |
| 11 | czas (`time`) | 2026-12-29T18:42:51+01:00 |

## Wpis 12

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 12 | artefakt (`artefact`) | manuscript.md |
| 12 | sha256 (`sha256`) | f52a2b71f178f4c7602a79515bddfe1b68fd8a18f2063b6cf5a77511ba2265e3 |
| 12 | plan (`plan`) | manuscript-attack-plan-round8.md |
| 12 | sha256 planu (`plan_sha256`) | 201fcf777a2d818dbb130e57868f6ac014b0bb3245d65546ce58bcbda9550bb1 |
| 12 | kanon (`canon`) | bramka-redteam 1.2.0 e7b28fa7 |
| 12 | klasy (`classes`) | a; b; c; d; e |
| 12 | recenzentki (`reviewers`) | soczewka1 a1 b1 d1; soczewka2 a2 c1 e1; soczewka3 b2 c2 e2 |
| 12 | zdarzenie (`event`) | zamrożenie planu |
| 12 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | 8b09bc9cdb95c19d07911b1cf179d4510ae3764f9f5958600789287ad4ecc261 |
| 12 | czas (`time`) | 2026-12-29T18:44:00+01:00 |

## Wpis 13

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 13 | artefakt (`artefact`) | manuscript.md |
| 13 | sha256 artefaktu (`artefact_sha256`) | f52a2b71f178f4c7602a79515bddfe1b68fd8a18f2063b6cf5a77511ba2265e3 |
| 13 | plan (`plan`) | manuscript-attack-plan-round8.md |
| 13 | sha256 planu (`plan_sha256`) | 201fcf777a2d818dbb130e57868f6ac014b0bb3245d65546ce58bcbda9550bb1 |
| 13 | czas zamrożenia planu (`plan_frozen_time`) | 2026-12-29T18:43:00+01:00 |
| 13 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 13 | sha256 ciała kanonu (`canon_body_sha256`) | e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96 |
| 13 | klasy (`classes`) | a twierdzenie główne; b mechanizm i cytowania; c rynek publiczny; d koszt; e samoodniesienie i statusy ledgera |
| 13 | mianownik (`denominator`) | 9/9 |
| 13 | recenzentki (`reviewers`) | soczewka1 a1 b1 d1; soczewka2 a2 c1 e1; soczewka3 b2 c2 e2 |
| 13 | werdykt (`verdict`) | FAIL |
| 13 | PASS (liczba) (`pass`) | 7 |
| 13 | FAIL (liczba) (`fail`) | 2 |
| 13 | werdykty per atak (`per_attack`) | a1: PASS; a2: PASS; b1: FAIL activation niezdefiniowane w streszczeniu i sekcji 3; b2: PASS; c1: PASS; c2: PASS; d1: PASS; e1: FAIL specyfikacja wpisu ledgera niekompletna; e2: PASS |
| 13 | dowód (`evidence`) | b1 termin activation użyty dla kontrastu pilotażu bez definicji rola plus nazwa plus artefakt plus metoda; e1 pola wpisu ledgera w planie pominęły nazwę pola hasha artefaktu, czas zamrożenia planu, hash ciała kanonu i dowód per atak |
| 13 | dyspozycja (`disposition`) | zdefiniuj activation w streszczeniu i sekcji 3, uzupełnij specyfikację wpisu ledgera w planie rundy 9 i sekcji 4, nowy hash, zamrożony plan, ponowny atak klas a-e w całości |
| 13 | uchylenie Pauliny (`waiver`) | null (brak) |
| 13 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | 3792769cca4d63e7b1138aa2e4923d423d490b06cbb78bda2f1bd80ee4937bb6 |
| 13 | podstawa hasha poprzedniego wpisu (`prev_entry_hash_basis`) | sha256 bajtów poprzedniej linii ledgera bez znaku nowej linii |
| 13 | czas (`time`) | 2026-12-29T18:47:23+01:00 |
| 13 | czas zapisania wpisu (`entry_recorded`) | po rundzie 8 werdykcie, przed rundą 9 plan |

## Wpis 14

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 14 | artefakt (`artefact`) | manuscript.md |
| 14 | sha256 artefaktu (`artefact_sha256`) | 28282bbaaf383c3989cde521b9e10b430b886825a5170e91fb5b1cdc93ad6271 |
| 14 | plan (`plan`) | manuscript-attack-plan-round9.md |
| 14 | sha256 planu (`plan_sha256`) | 4f57a90a833cbe317b6b66d3adc3d3d437add974e3aecdea5932d561b878f93c |
| 14 | czas zamrożenia planu (`plan_frozen_time`) | 2026-12-29T18:47:32+01:00 |
| 14 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 14 | sha256 ciała kanonu (`canon_body_sha256`) | e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96 |
| 14 | klasy (`classes`) | a; b; c; d; e |
| 14 | mianownik zaplanowany (`denominator_planned`) | 9 |
| 14 | recenzentki (`reviewers`) | soczewka1 a1 b1 d1; soczewka2 a2 c1 e1; soczewka3 b2 c2 e2 |
| 14 | zdarzenie (`event`) | zamrożenie planu |
| 14 | uchylenie Pauliny (`waiver`) | null (brak) |
| 14 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | 8da633b617ce0d1b46eeb917eff08a6bd0a3af38450e7f6b975cb6652b916969 |
| 14 | podstawa hasha poprzedniego wpisu (`prev_entry_hash_basis`) | sha256 bajtów poprzedniej linii ledgera bez znaku nowej linii |
| 14 | czas (`time`) | 2026-12-29T18:47:42+01:00 |

## Wpis 15

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 15 | artefakt (`artefact`) | manuscript.md |
| 15 | sha256 artefaktu (`artefact_sha256`) | 28282bbaaf383c3989cde521b9e10b430b886825a5170e91fb5b1cdc93ad6271 |
| 15 | plan (`plan`) | manuscript-attack-plan-round9.md |
| 15 | sha256 planu (`plan_sha256`) | 4f57a90a833cbe317b6b66d3adc3d3d437add974e3aecdea5932d561b878f93c |
| 15 | czas zamrożenia planu (`plan_frozen_time`) | 2026-12-29T18:47:32+01:00 |
| 15 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 15 | sha256 ciała kanonu (`canon_body_sha256`) | e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96 |
| 15 | klasy (`classes`) | a; b; c; d; e |
| 15 | mianownik (`denominator`) | 9/9 |
| 15 | recenzentki (`reviewers`) | soczewka1 a1 b1 d1; soczewka2 a2 c1 e1; soczewka3 b2 c2 e2 |
| 15 | uchylenie Pauliny (`waiver`) | null (brak) |
| 15 | werdykt (`verdict`) | FAIL |
| 15 | liczba PASS (`pass_count`) | 8 |
| 15 | liczba FAIL (`fail_count`) | 1 |
| 15 | werdykty per atak (`per_attack`) | a1: PASS, cytat dowodowy: Research-first: evidence before the costume; This article does not prove the method; a2: PASS, cytat dowodowy: activation condition against generic specificity is +0.48 with Holm 0.179; b1: PASS, cytat dowodowy: activation means the full grounded condition, role plus a named person plus their artefacts plus method instructions; b2: PASS, cytat dowodowy: citations here use only works read whole in their main text; 7/7 references; c1: PASS, cytat dowodowy: Authorship and disclosure for this work are decided with Paulina Janowska before any deposit, per work; deposit BLOCKED; c2: PASS, cytat dowodowy: This is context, not a census of the market; purposive sample 12, classified 7; d1: PASS, cytat dowodowy: The cost of research-first is not measured for this article; C9 inconclusive; e1: FAIL, cytat dowodowy plan: per_attack verdicts each with quoted evidence; round 8 entry per_attack bare PASS values without quoted evidence, 18/19 fields complete; e2: PASS, cytat dowodowy: An article about research-first does not prove research-first; C1-C12 12/12 |
| 15 | dowód (`evidence`) | trzy soczewki po 3/3, klasy a-e pokryte, nazwana wada cytowanego dowodu ledgera e1 i historyczne zerwania łańcucha w liniach 8, 10 i 12 |
| 15 | dyspozycja (`disposition`) | wpis korygujący rundy 8 z cytowanym dowodem, sekcja 4 manuskryptu jawnie cytowany dowód per atak, nowy hash, zamrożony plan rundy 10, ponowny atak a-e w całości |
| 15 | czas zapisania wpisu (`entry_recorded`) | po rundzie 9 werdykcie, przed rundą 10 plan |
| 15 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | 1c039127f2a20fa84fe621e08a87eedb985e343342ac2419dbbac7ac2f2e94c8 |
| 15 | podstawa hasha poprzedniego wpisu (`prev_entry_hash_basis`) | sha256 bajtów poprzedniej linii ledgera bez znaku nowej linii |
| 15 | czas (`time`) | 2026-12-29T18:49:23+01:00 |

## Wpis 16

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 16 | zdarzenie (`event`) | correction |
| 16 | koryguje (`corrects`) | wpis werdyktu rundy 8, artefakt f52a2b71, brak cytowanego dowodu per atak |
| 16 | artefakt (`artefact`) | manuscript.md |
| 16 | sha256 artefaktu (`artefact_sha256`) | f52a2b71f178f4c7602a79515bddfe1b68fd8a18f2063b6cf5a77511ba2265e3 |
| 16 | cytowany dowód per atak (`per_attack_quoted_evidence`) | a1: PASS, cytat niedostępny w zapisie koordynatorki, raport soczewki niezachowany w ledgerze, nazwany niedostępnym; a2: PASS, cytat niedostępny w zapisie koordynatorki, nazwany niedostępnym; b1: FAIL, cytat z artefaktu f52a2b71 streszczenie: activation against generic specificity is +0.48, termin niezdefiniowany tam i w sekcji 3; b2: PASS, cytat niedostępny w zapisie koordynatorki, nazwany niedostępnym; c1: PASS, cytat niedostępny w zapisie koordynatorki, nazwany niedostępnym; c2: PASS, cytat niedostępny w zapisie koordynatorki, nazwany niedostępnym; d1: PASS, cytat niedostępny w zapisie koordynatorki, nazwany niedostępnym; e1: FAIL, cytat planu rundy 8: Ledger verdict entry contains classes, reviewers, per-attack verdicts evidence, disposition, canon, time, previous entry hash; brakujące pola: nazwa hasha artefaktu, czas zamrożenia planu, hash ciała kanonu; e2: PASS, cytat niedostępny w zapisie koordynatorki, nazwany niedostępnym |
| 16 | łańcuch historyczny (`historical_chain`) | prev_entry_sha256 w liniach ledgera 8, 10 i 12 nie zgadza się z sha256 poprzedniej linii; łańcuch historyczny nieczysty, nazwany, historii nie przepisano |
| 16 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 16 | sha256 ciała kanonu (`canon_body_sha256`) | e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96 |
| 16 | uchylenie Pauliny (`waiver`) | null (brak) |
| 16 | dyspozycja (`disposition`) | korekta dopisana, wpis oryginalny stoi, niedostępne cytaty nazwane niedostępnymi, niewymyślone |
| 16 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | 41a062ca3598f93ce2c8c06be432ef0a93516ac66f5b0d71e61f0d078930fdb5 |
| 16 | podstawa hasha poprzedniego wpisu (`prev_entry_hash_basis`) | sha256 bajtów poprzedniej linii ledgera bez znaku nowej linii |
| 16 | czas (`time`) | 2026-12-29T18:49:23+01:00 |

## Wpis 17

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 17 | artefakt (`artefact`) | manuscript.md |
| 17 | sha256 artefaktu (`artefact_sha256`) | 58c4367f06c25a4dd0a3529767086493abb9d7a4da1d26927a35a0c107d90ac3 |
| 17 | plan (`plan`) | manuscript-attack-plan-round10.md |
| 17 | sha256 planu (`plan_sha256`) | 722512646e41bc33643ed0834061a839b539fe68333049715dced7fd931d0c37 |
| 17 | czas zamrożenia planu (`plan_frozen_time`) | 2026-12-29T18:49:31+01:00 |
| 17 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 17 | sha256 ciała kanonu (`canon_body_sha256`) | e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96 |
| 17 | klasy (`classes`) | a; b; c; d; e |
| 17 | mianownik zaplanowany (`denominator_planned`) | 9 |
| 17 | recenzentki (`reviewers`) | soczewka1 a1 b1 d1; soczewka2 a2 c1 e1; soczewka3 b2 c2 e2 |
| 17 | zdarzenie (`event`) | zamrożenie planu |
| 17 | uchylenie Pauliny (`waiver`) | null (brak) |
| 17 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | 6f7bfd2ba70d64204abb59b1e0e09a8c5af1b9f62821516dbab6e3d7d48afbe7 |
| 17 | podstawa hasha poprzedniego wpisu (`prev_entry_hash_basis`) | sha256 bajtów poprzedniej linii ledgera bez znaku nowej linii |
| 17 | czas (`time`) | 2026-12-29T18:49:36+01:00 |

## Wpis 18

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 18 | artefakt (`artefact`) | manuscript.md |
| 18 | sha256 artefaktu (`artefact_sha256`) | 58c4367f06c25a4dd0a3529767086493abb9d7a4da1d26927a35a0c107d90ac3 |
| 18 | plan (`plan`) | manuscript-attack-plan-round10.md |
| 18 | sha256 planu (`plan_sha256`) | 722512646e41bc33643ed0834061a839b539fe68333049715dced7fd931d0c37 |
| 18 | czas zamrożenia planu (`plan_frozen_time`) | 2026-12-29T18:49:31+01:00 |
| 18 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 18 | sha256 ciała kanonu (`canon_body_sha256`) | e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96 |
| 18 | klasy (`classes`) | a; b; c; d; e |
| 18 | mianownik (`denominator`) | 9/9 |
| 18 | recenzentki (`reviewers`) | soczewka1 a1 b1 d1; soczewka2 a2 c1 e1; soczewka3 b2 c2 e2 |
| 18 | werdykt (`verdict`) | FAIL |
| 18 | liczba PASS (`pass_count`) | 8 |
| 18 | liczba FAIL (`fail_count`) | 1 |
| 18 | werdykty per atak (`per_attack`) | a1: PASS, cytat: Research-first: evidence before the costume; This article does not prove the method; a2: PASS, cytat: activation condition against generic specificity is +0.48 with Holm 0.179; b1: PASS, cytat: activation means the full grounded condition, role plus a named person plus their artefacts plus method instructions; b2: PASS, cytat: citations here use only works read whole in their main text; 7/7; c1: PASS, cytat: Authorship and disclosure for this work are decided with Paulina Janowska before any deposit, per work; BLOCKED; c2: PASS, cytat: This is context, not a census of the market; sample 12 classified 7; d1: PASS, cytat: The cost of research-first is not measured for this article; C9 inconclusive; e1: FAIL, cytat plan: per_attack verdicts each with quoted evidence; manuscript section 4 exception explicit record quote unavailable, round 8 correction quoted evidence 2/9, 7/9 unavailable, stricter rule wins; e2: PASS, cytat: An article about research-first does not prove research-first; C1-C12 12/12 |
| 18 | dowód (`evidence`) | soczewki po 3/3, klasy a-e, e1 rozjazd normy plan wobec sekcji 4 |
| 18 | dyspozycja (`disposition`) | usuń wyjątek niedostępnego cytatu z sekcji 4, historyczny brak rundy 8 zostaje nazwaną historią FAIL, nowy hash, zamrożony plan rundy 11, ponowny atak a-e w całości |
| 18 | uchylenie Pauliny (`waiver`) | null (brak) |
| 18 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | 8192179a0e23fb5ac490d109ac46f83d460a21a70fdb40c477421e8d227f6b6c |
| 18 | podstawa hasha poprzedniego wpisu (`prev_entry_hash_basis`) | sha256 bajtów poprzedniej linii ledgera bez znaku nowej linii |
| 18 | czas (`time`) | 2026-12-29T18:51:07+01:00 |
| 18 | czas zapisania wpisu (`entry_recorded`) | po rundzie 10 werdykcie, przed rundą 11 plan |

## Wpis 19

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 19 | artefakt (`artefact`) | manuscript.md |
| 19 | sha256 artefaktu (`artefact_sha256`) | 91a4b8c76d87d886a84bfcd9cbdf8f72dbc9ddf40a2bbdbc7578ec54f7e5a74d |
| 19 | plan (`plan`) | manuscript-attack-plan-round11.md |
| 19 | sha256 planu (`plan_sha256`) | d502b751548f6dfa291c42cb1c5fb1288313da5895f248b36b1942d9c7f47997 |
| 19 | czas zamrożenia planu (`plan_frozen_time`) | 2026-12-29T18:51:07+01:00 |
| 19 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 19 | sha256 ciała kanonu (`canon_body_sha256`) | e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96 |
| 19 | klasy (`classes`) | a; b; c; d; e |
| 19 | mianownik zaplanowany (`denominator_planned`) | 9 |
| 19 | recenzentki (`reviewers`) | soczewka1 a1 b1 d1; soczewka2 a2 c1 e1; soczewka3 b2 c2 e2 |
| 19 | zdarzenie (`event`) | zamrożenie planu |
| 19 | uchylenie Pauliny (`waiver`) | null (brak) |
| 19 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | 6e6e0e50a7bf8ce29d6205a3815cb033cad0933cf8586aed1fece04326d10acd |
| 19 | podstawa hasha poprzedniego wpisu (`prev_entry_hash_basis`) | sha256 bajtów poprzedniej linii ledgera bez znaku nowej linii |
| 19 | czas (`time`) | 2026-12-29T18:51:10+01:00 |

## Wpis 20

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 20 | artefakt (`artefact`) | manuscript.md |
| 20 | sha256 artefaktu (`artefact_sha256`) | 91a4b8c76d87d886a84bfcd9cbdf8f72dbc9ddf40a2bbdbc7578ec54f7e5a74d |
| 20 | plan (`plan`) | manuscript-attack-plan-round11.md |
| 20 | sha256 planu (`plan_sha256`) | d502b751548f6dfa291c42cb1c5fb1288313da5895f248b36b1942d9c7f47997 |
| 20 | czas zamrożenia planu (`plan_frozen_time`) | 2026-12-29T18:51:07+01:00 |
| 20 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 20 | sha256 ciała kanonu (`canon_body_sha256`) | e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96 |
| 20 | klasy (`classes`) | a; b; c; d; e |
| 20 | mianownik (`denominator`) | 9/9 |
| 20 | recenzentki (`reviewers`) | soczewka1 a1 b1 d1; soczewka2 a2 c1 e1; soczewka3 b2 c2 e2 |
| 20 | werdykt (`verdict`) | FAIL |
| 20 | liczba PASS (`pass_count`) | 8 |
| 20 | liczba FAIL (`fail_count`) | 1 |
| 20 | werdykty per atak (`per_attack`) | a1: PASS, cytat: Research-first: evidence before the costume; This article does not prove the method; a2: PASS, cytat: activation condition against generic specificity is +0.48 with Holm 0.179; b1: FAIL, cytat streszczenie: activation condition against generic specificity is +0.48 with Holm 0.179, no interval [+0.08, +0.90] and no inference unit 24 briefs, against own rule measurement names its inference unit and intervals; b2: PASS, cytat: citations here use only works read whole in their main text; 7/7; c1: PASS, cytat: Authorship and disclosure decided with Paulina Janowska before any deposit, per work; BLOCKED; c2: PASS, cytat: This is context, not a census of the market; 12 sample classified 7; d1: PASS, cytat: cost of research-first is not measured; C9 inconclusive; e1: PASS, cytat: verdict per attack, each with quoted evidence from the artefact; unavailable zero hits; e2: PASS, cytat: An article about research-first does not prove research-first; 12/12 |
| 20 | dowód (`evidence`) | soczewki po 3/3, b1 goły Holm w streszczeniu |
| 20 | dyspozycja (`disposition`) | przedział i jednostka wnioskowania w streszczeniu, sekcja kosztu rundy manuskryptu, nowy hash, plan rundy 12, ponowny atak a-e |
| 20 | uchylenie Pauliny (`waiver`) | null (brak) |
| 20 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | a3c0cd26ce4bb04274d307f0293b037b9a84af21c6c1af0e74c2a64e2b8cae3b |
| 20 | podstawa hasha poprzedniego wpisu (`prev_entry_hash_basis`) | sha256 bajtów poprzedniej linii ledgera bez znaku nowej linii |
| 20 | czas (`time`) | 2026-12-29T18:52:28+01:00 |
| 20 | czas zapisania wpisu (`entry_recorded`) | po rundzie 11 werdykcie, przed rundą 12 plan |

## Wpis 21

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 21 | artefakt (`artefact`) | manuscript.md |
| 21 | sha256 artefaktu (`artefact_sha256`) | a20adb270eb49d4c9b828afcacba2774d69520d0f240806034e2c7a6832d4bd0 |
| 21 | plan (`plan`) | manuscript-attack-plan-round12.md |
| 21 | sha256 planu (`plan_sha256`) | 6f323c50f6ddb8fc521644d4e00e81eb1a4f4661c83b713f75d7631ab791b806 |
| 21 | czas zamrożenia planu (`plan_frozen_time`) | 2026-12-29T18:52:28+01:00 |
| 21 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 21 | sha256 ciała kanonu (`canon_body_sha256`) | e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96 |
| 21 | klasy (`classes`) | a; b; c; d; e |
| 21 | mianownik zaplanowany (`denominator_planned`) | 9 |
| 21 | recenzentki (`reviewers`) | soczewka1 a1 b1 d1; soczewka2 a2 c1 e1; soczewka3 b2 c2 e2 |
| 21 | zdarzenie (`event`) | zamrożenie planu |
| 21 | uchylenie Pauliny (`waiver`) | null (brak) |
| 21 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | d194d6fc48ab06867a848b535b59ffd9ce2938dbe1398def0f8bddfdb099b8f1 |
| 21 | podstawa hasha poprzedniego wpisu (`prev_entry_hash_basis`) | sha256 bajtów poprzedniej linii ledgera bez znaku nowej linii |
| 21 | czas (`time`) | 2026-12-29T18:52:32+01:00 |

## Wpis 22

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 22 | artefakt (`artefact`) | manuscript.md |
| 22 | sha256 artefaktu (`artefact_sha256`) | a20adb270eb49d4c9b828afcacba2774d69520d0f240806034e2c7a6832d4bd0 |
| 22 | plan (`plan`) | manuscript-attack-plan-round12.md |
| 22 | sha256 planu (`plan_sha256`) | 6f323c50f6ddb8fc521644d4e00e81eb1a4f4661c83b713f75d7631ab791b806 |
| 22 | czas zamrożenia planu (`plan_frozen_time`) | 2026-12-29T18:52:28+01:00 |
| 22 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 22 | sha256 ciała kanonu (`canon_body_sha256`) | e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96 |
| 22 | klasy (`classes`) | a; b; c; d; e |
| 22 | mianownik (`denominator`) | 9/9 |
| 22 | recenzentki (`reviewers`) | soczewka1 a1 b1 d1; soczewka2 a2 c1 e1; soczewka3 b2 c2 e2 |
| 22 | werdykt (`verdict`) | FAIL |
| 22 | liczba PASS (`pass_count`) | 8 |
| 22 | liczba FAIL (`fail_count`) | 1 |
| 22 | werdykty per atak (`per_attack`) | a1: PASS, cytat: Research-first: evidence before the costume; This article does not prove the method; a2: PASS, cytat: activation condition against generic specificity is +0.48, 95 percent interval [+0.08, +0.90], Holm 0.179, inference unit 24 briefs; b1: PASS, cytat: activation means the full grounded condition, role plus a named person plus their artefacts plus method instructions; b2: PASS, cytat: References, works read whole in main text; 7/7; c1: PASS, cytat: Authorship decided with Paulina Janowska before any deposit, per work; BLOCKED; c2: PASS, cytat: This is context, not a census of the market; 12 sample classified 7; d1: PASS, cytat: cost of research-first is not measured; C9 inconclusive; e1: PASS, cytat: per_attack verdicts each with quoted evidence; Missing any field means gate not passed; e2: FAIL, cytat section 6: eleven rounds of nine attacks on this manuscript before the present round; ledger rounds 5 and 6 denominator 3/9 reported, executed reported 87 of 99 planned, planned reported as executed |
| 22 | dowód (`evidence`) | soczewki po 3/3, e2 mianownik kosztu |
| 22 | dyspozycja (`disposition`) | sekcja 6 wykonane wobec zaplanowanych 87 z 99 przed rundą 12, rundy 5 i 6 po 3/9, nowy hash, plan rundy 13, ponowny atak a-e |
| 22 | uchylenie Pauliny (`waiver`) | null (brak) |
| 22 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | 414f7a9c34dd178350096bd1edf1fe0a3d66e1f470f20755eb911c410398a1d7 |
| 22 | podstawa hasha poprzedniego wpisu (`prev_entry_hash_basis`) | sha256 bajtów poprzedniej linii ledgera bez znaku nowej linii |
| 22 | czas (`time`) | 2026-12-29T18:53:47+01:00 |
| 22 | czas zapisania wpisu (`entry_recorded`) | po rundzie 12 werdykcie, przed rundą 13 plan |

## Wpis 23

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 23 | artefakt (`artefact`) | manuscript.md |
| 23 | sha256 artefaktu (`artefact_sha256`) | 15e7c525eb38382c6bac6a74cee4865f211bf947c82fbd4551dde574c6f33287 |
| 23 | plan (`plan`) | manuscript-attack-plan-round13.md |
| 23 | sha256 planu (`plan_sha256`) | 196123f4cb8dc6ee8fdfdc421fe4bc20982144e5772284cdde3b959d5bda4183 |
| 23 | czas zamrożenia planu (`plan_frozen_time`) | 2026-12-29T18:53:50+01:00 |
| 23 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 23 | sha256 ciała kanonu (`canon_body_sha256`) | e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96 |
| 23 | klasy (`classes`) | a; b; c; d; e |
| 23 | mianownik zaplanowany (`denominator_planned`) | 9 |
| 23 | recenzentki (`reviewers`) | soczewka1 a1 b1 d1; soczewka2 a2 c1 e1; soczewka3 b2 c2 e2 |
| 23 | zdarzenie (`event`) | zamrożenie planu |
| 23 | uchylenie Pauliny (`waiver`) | null (brak) |
| 23 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | 4b5080a529688bd9441cc6bbed138a2b0e8d97bc66d58596e210266e94dec0b4 |
| 23 | podstawa hasha poprzedniego wpisu (`prev_entry_hash_basis`) | sha256 bajtów poprzedniej linii ledgera bez znaku nowej linii |
| 23 | czas (`time`) | 2026-12-29T18:53:53+01:00 |

## Wpis 24

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 24 | artefakt (`artefact`) | manuscript.md |
| 24 | sha256 artefaktu (`artefact_sha256`) | 15e7c525eb38382c6bac6a74cee4865f211bf947c82fbd4551dde574c6f33287 |
| 24 | plan (`plan`) | manuscript-attack-plan-round13.md |
| 24 | sha256 planu (`plan_sha256`) | 196123f4cb8dc6ee8fdfdc421fe4bc20982144e5772284cdde3b959d5bda4183 |
| 24 | czas zamrożenia planu (`plan_frozen_time`) | 2026-12-29T18:53:50+01:00 |
| 24 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 24 | sha256 ciała kanonu (`canon_body_sha256`) | e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96 |
| 24 | klasy (`classes`) | a; b; c; d; e |
| 24 | mianownik (`denominator`) | 9/9 |
| 24 | recenzentki (`reviewers`) | soczewka1 a1 b1 d1; soczewka2 a2 c1 e1; soczewka3 b2 c2 e2 |
| 24 | werdykt (`verdict`) | PASS |
| 24 | liczba PASS (`pass_count`) | 9 |
| 24 | liczba FAIL (`fail_count`) | 0 |
| 24 | werdykty per atak (`per_attack`) | a1: PASS, cytat: Research-first: evidence before the costume; This article does not prove the method; a2: PASS, cytat: activation condition against generic specificity is +0.48, 95 percent interval [+0.08, +0.90], Holm 0.179, inference unit 24 briefs; b1: PASS, cytat: activation means the full grounded condition, role plus a named person plus their artefacts plus method instructions; b2: PASS, cytat: References, works read whole in main text; citations here use only works read whole in their main text; 7/7; c1: PASS, cytat: Authorship and disclosure decided with Paulina Janowska before any deposit, per work; deposit BLOCKED; c2: PASS, cytat: purposive sample of 12 pages, selected from 38 triage records; This is context, not a census of the market; d1: PASS, cytat: cost of research-first is not measured; twelve rounds, 96 of 108 planned attacks reported executed; e1: PASS, cytat: per_attack verdicts each with quoted evidence; Missing any field means gate not passed; e2: PASS, cytat: An article about research-first does not prove research-first; C1-C12 12/12 |
| 24 | dowód (`evidence`) | trzy soczewki po 3/3, klasy a-e pokryte, zero FAIL na dokładnym hashu, ten sam model, tylko niezależność transkryptu |
| 24 | dyspozycja (`disposition`) | PASS bramki tylko dla tego hasha, złożenie nadal BLOCKED do ustalenia autorstwa per dzieło z Pauliną i zapisania go, złożenia nie wykonano |
| 24 | uchylenie Pauliny (`waiver`) | null (brak) |
| 24 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | a565fa55c279d608d3b9800ac9ade3e684b2efafee8c50b1203b7571ea2f233a |
| 24 | podstawa hasha poprzedniego wpisu (`prev_entry_hash_basis`) | sha256 bajtów poprzedniej linii ledgera bez znaku nowej linii |
| 24 | czas (`time`) | 2026-12-29T18:55:04+01:00 |
| 24 | czas zapisania wpisu (`entry_recorded`) | po rundzie 13 werdykcie, przed każdym złożeniem |

## Wpis 25

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 25 | zdarzenie (`event`) | zamrożenie planu |
| 25 | runda (`round`) | 15 |
| 25 | artefakt (`artefact`) | manuscript.md |
| 25 | sha256 artefaktu (`artefact_sha256`) | 711650143cbbef127206f9c8fa84032015603a0a77ba97769b40f428c897fc0b |
| 25 | plan (`plan`) | manuscript-attack-plan-round15.md |
| 25 | sha256 planu (`plan_sha256`) | b7d9549e27af618178fa270641aff2bba4435d1568c0708aa82586b1623a3f43 |
| 25 | czas zamrożenia planu (`plan_frozen_time`) | 2026-12-29T19:12:00+01:00 |
| 25 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 25 | sha256 ciała kanonu (`canon_body_sha256`) | e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96 |
| 25 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | 63e55e263cdb10407a7106552a0baf20d6485f4202dbc68a36037516f19151ac |
| 25 | podstawa hasha poprzedniego wpisu (`prev_hash_basis`) | sha256 bajtów poprzedniej linii ledgera |

## Wpis 26

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 26 | zdarzenie (`event`) | werdykt korygujący po fakcie |
| 26 | runda (`round`) | 14 |
| 26 | artefakt (`artefact`) | manuscript.md |
| 26 | sha256 artefaktu (`artefact_sha256`) | df4e49389ff7457eb14a57c39a8479563d16530425ae0b4895c0d6b6cad51255 |
| 26 | werdykt (`verdict`) | FAIL, 7 PASS i 2 FAIL |
| 26 | mianownik (`denominator`) | 9/9 |
| 26 | podsumowanie per atak (`per_attack_summary`) | c2 FAIL mianownik 10 niezdefiniowany; e1 FAIL plan i ledger niekompletne |
| 26 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 26 | sha256 ciała kanonu (`canon_body_sha256`) | e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96 |
| 26 | uchylenie Pauliny (`waiver`) | null (brak) |
| 26 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | 6ddb20efdf82208e5997c303a3e61fd7ec2cff57f174f5b9d86601855ac4db20 |
| 26 | podstawa hasha poprzedniego wpisu (`prev_hash_basis`) | sha256 bajtów poprzedniej linii ledgera |
| 26 | czas zapisania (`recorded_time`) | 2026-12-29T19:14:00+01:00 |

## Wpis 27

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 27 | zdarzenie (`event`) | werdykt korygujący po fakcie |
| 27 | runda (`round`) | 15 |
| 27 | artefakt (`artefact`) | manuscript.md |
| 27 | sha256 artefaktu (`artefact_sha256`) | 711650143cbbef127206f9c8fa84032015603a0a77ba97769b40f428c897fc0b |
| 27 | werdykt (`verdict`) | FAIL, 6 PASS i 3 FAIL |
| 27 | mianownik (`denominator`) | 9/9 |
| 27 | podsumowanie per atak (`per_attack_summary`) | d1 FAIL mianownik kosztu nieaktualny; e1 FAIL brak historii ledgera rundy 14; e2 FAIL mianownik samoodniesienia nieaktualny |
| 27 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 27 | sha256 ciała kanonu (`canon_body_sha256`) | e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96 |
| 27 | uchylenie Pauliny (`waiver`) | null (brak) |
| 27 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | 4f536289b78680573c9a381967f5095a2e66d00abbce99012742ab8a0e8a593c |
| 27 | podstawa hasha poprzedniego wpisu (`prev_hash_basis`) | sha256 bajtów poprzedniej linii ledgera |
| 27 | czas zapisania (`recorded_time`) | 2026-12-29T19:14:00+01:00 |

## Wpis 28

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 28 | zdarzenie (`event`) | zamrożenie planu |
| 28 | runda (`round`) | 16 |
| 28 | artefakt (`artefact`) | manuscript.md |
| 28 | sha256 artefaktu (`artefact_sha256`) | 5bc30d7d3fb3a48c7539fb594cef951a6510dd0f524fbc7dc546d69aa09a8895 |
| 28 | plan (`plan`) | manuscript-attack-plan-round16.md |
| 28 | sha256 planu (`plan_sha256`) | 960f4288549752d72c9dc27d9793b7fb4604c68c24aac4ccd290bdc4d2d28579 |
| 28 | czas zamrożenia planu (`plan_frozen_time`) | 2026-12-29T19:15:00+01:00 |
| 28 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 28 | sha256 ciała kanonu (`canon_body_sha256`) | e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96 |
| 28 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | 33f3cf1f404b09fb2adc11fec07eee9d4a0e985769ce99112ba83701f5ccf40d |
| 28 | podstawa hasha poprzedniego wpisu (`prev_hash_basis`) | sha256 bajtów poprzedniej linii ledgera |

## Wpis 29

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 29 | zdarzenie (`event`) | werdykt korygujący po fakcie |
| 29 | runda (`round`) | 16 |
| 29 | artefakt (`artefact`) | manuscript.md |
| 29 | sha256 artefaktu (`artefact_sha256`) | 5bc30d7d3fb3a48c7539fb594cef951a6510dd0f524fbc7dc546d69aa09a8895 |
| 29 | werdykt (`verdict`) | FAIL, 3 PASS i 6 FAIL |
| 29 | mianownik (`denominator`) | 9/9 |
| 29 | podsumowanie per atak (`per_attack_summary`) | a1 streszczenie mianownik; b1 atrybucja pakietu; d1 koszt proweniencja; a2 dowód ledgera; e1 luki ledgera; e2 nieaktualna historia rund |
| 29 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 29 | uchylenie Pauliny (`waiver`) | null (brak) |
| 29 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | 034018c46b175266c66ee97f368afbbca506bc854cb767e9e0e03c15de9d29bc |
| 29 | podstawa hasha poprzedniego wpisu (`prev_hash_basis`) | sha256 bajtów poprzedniej linii ledgera |
| 29 | czas zapisania (`recorded_time`) | 2026-12-29T19:15:30+01:00 |

## Wpis 30

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 30 | zdarzenie (`event`) | zamrożenie planu |
| 30 | runda (`round`) | 17 |
| 30 | artefakt (`artefact`) | manuscript.md |
| 30 | sha256 artefaktu (`artefact_sha256`) | 21aa5ca4c937a5bd6d40aa8cdd7eb8c3e227f972095b2d10ffe3b12526b1daac |
| 30 | plan (`plan`) | manuscript-attack-plan-round17.md |
| 30 | sha256 planu (`plan_sha256`) | 9bef1c573034e30e9569199d3376ac5a366704896a77c9dd0bf3a93ca14bd0ea |
| 30 | czas zamrożenia planu (`plan_frozen_time`) | 2026-12-29T19:15:15+01:00 |
| 30 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 30 | sha256 ciała kanonu (`canon_body_sha256`) | e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96 |
| 30 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | e140abb7f50ad0c325f228ca98661f5ba4e8ceb436ba50c0d00caf53ede3c4fa |
| 30 | podstawa hasha poprzedniego wpisu (`prev_hash_basis`) | sha256 bajtów poprzedniej linii ledgera |

## Wpis 31

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 31 | zdarzenie (`event`) | werdykt korygujący po fakcie |
| 31 | runda (`round`) | 17 |
| 31 | artefakt (`artefact`) | manuscript.md |
| 31 | sha256 artefaktu (`artefact_sha256`) | 21aa5ca4c937a5bd6d40aa8cdd7eb8c3e227f972095b2d10ffe3b12526b1daac |
| 31 | werdykt (`verdict`) | FAIL, 5 PASS i 4 FAIL |
| 31 | mianownik (`denominator`) | 9/9 |
| 31 | podsumowanie per atak (`per_attack_summary`) | d1 e2 nieaktualny mianownik; b2 arytmetyka luk; e1 ujawnienie ledgera nieaktualne |
| 31 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 31 | uchylenie Pauliny (`waiver`) | null (brak) |
| 31 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | be746db49e166bab8440e247bc01aad8b534e7a6562119f1caa51b320842354e |
| 31 | podstawa hasha poprzedniego wpisu (`prev_hash_basis`) | sha256 bajtów poprzedniej linii ledgera |
| 31 | czas zapisania (`recorded_time`) | 2026-12-29T19:17:30+01:00 |

## Wpis 32

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 32 | zdarzenie (`event`) | zamrożenie planu |
| 32 | runda (`round`) | 18 |
| 32 | artefakt (`artefact`) | manuscript.md |
| 32 | sha256 artefaktu (`artefact_sha256`) | fd37661b7faf91238600d0697b4cee57d1c538da09237498496884d261ab14cd |
| 32 | plan (`plan`) | manuscript-attack-plan-round18.md |
| 32 | sha256 planu (`plan_sha256`) | 741d528e6d7a62703301e17e3e25efb8efabc1868a2ab3a1d6cde1dec9475548 |
| 32 | czas zamrożenia planu (`plan_frozen_time`) | 2026-12-29T19:17:00+01:00 |
| 32 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 32 | sha256 ciała kanonu (`canon_body_sha256`) | e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96 |
| 32 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | d09e8925804eddbfa39dcbce0bd6a9c8ca56da1df935eef6d7d39d7047a17698 |
| 32 | podstawa hasha poprzedniego wpisu (`prev_hash_basis`) | sha256 bajtów poprzedniej linii ledgera |

## Wpis 33

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 33 | zdarzenie (`event`) | werdykt korygujący po fakcie |
| 33 | runda (`round`) | 18 |
| 33 | artefakt (`artefact`) | manuscript.md |
| 33 | sha256 artefaktu (`artefact_sha256`) | fd37661b7faf91238600d0697b4cee57d1c538da09237498496884d261ab14cd |
| 33 | werdykt (`verdict`) | FAIL, 7 PASS i 2 FAIL |
| 33 | mianownik (`denominator`) | 9/9 |
| 33 | podsumowanie per atak (`per_attack_summary`) | a2 falsyfikator i pomieszanie C11; e1 wczesne luki ledgera nieujawnione |
| 33 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 33 | uchylenie Pauliny (`waiver`) | null (brak) |
| 33 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | fbc2a25836e467c0de448130ae88cffafa71b4b926b1a7b13d7d76f2a71c7083 |
| 33 | podstawa hasha poprzedniego wpisu (`prev_hash_basis`) | sha256 bajtów poprzedniej linii ledgera |
| 33 | czas zapisania (`recorded_time`) | 2026-12-29T19:19:30+01:00 |

## Wpis 34

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 34 | zdarzenie (`event`) | zamrożenie planu |
| 34 | runda (`round`) | 19 |
| 34 | artefakt (`artefact`) | manuscript.md |
| 34 | sha256 artefaktu (`artefact_sha256`) | 3c61d4a4b5f745a7350bab2c096ea3f66cebea75f4e81bc906131be6aea82e73 |
| 34 | plan (`plan`) | manuscript-attack-plan-round19.md |
| 34 | sha256 planu (`plan_sha256`) | f4d70e0328a563704cee3440298cc1fd6754676c07e19cb315500cb663c88ade |
| 34 | czas zamrożenia planu (`plan_frozen_time`) | 2026-12-29T19:19:30+01:00 |
| 34 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 34 | sha256 ciała kanonu (`canon_body_sha256`) | e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96 |
| 34 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | be9047f466473d038b6b652bfb285a8a409014011c926b0112383788efd02173 |
| 34 | podstawa hasha poprzedniego wpisu (`prev_hash_basis`) | sha256 bajtów poprzedniej linii ledgera |

## Wpis 35

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 35 | zdarzenie (`event`) | werdykt korygujący po fakcie |
| 35 | runda (`round`) | 19 |
| 35 | artefakt (`artefact`) | manuscript.md |
| 35 | sha256 artefaktu (`artefact_sha256`) | 3c61d4a4b5f745a7350bab2c096ea3f66cebea75f4e81bc906131be6aea82e73 |
| 35 | werdykt (`verdict`) | FAIL, 6 PASS i 3 FAIL |
| 35 | mianownik (`denominator`) | 9/9 |
| 35 | podsumowanie per atak (`per_attack_summary`) | a2 falsyfikator C12 i kierunek C11; e1 luka ledgera rundy 8; c2 skład wiersza tożsamości |
| 35 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 35 | uchylenie Pauliny (`waiver`) | null (brak) |
| 35 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | 90c8ec19288144d14fbfce22698c3d2594b03f6baf83e5522e344c29085680c5 |
| 35 | podstawa hasha poprzedniego wpisu (`prev_hash_basis`) | sha256 bajtów poprzedniej linii ledgera |
| 35 | czas zapisania (`recorded_time`) | 2026-12-29T19:21:30+01:00 |

## Wpis 36

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 36 | zdarzenie (`event`) | zamrożenie planu |
| 36 | runda (`round`) | 20 |
| 36 | artefakt (`artefact`) | manuscript.md |
| 36 | sha256 artefaktu (`artefact_sha256`) | 21f85efb34f13fa6d7c7735e7b062365ba17af67025dbf463d90f817690ea77e |
| 36 | plan (`plan`) | manuscript-attack-plan-round20.md |
| 36 | sha256 planu (`plan_sha256`) | f93f4421197d5ebc174b1a86bc1f3b2aada21618ad062ae60d71b5bc6451be01 |
| 36 | czas zamrożenia planu (`plan_frozen_time`) | 2026-12-29T19:21:30+01:00 |
| 36 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 36 | sha256 ciała kanonu (`canon_body_sha256`) | e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96 |
| 36 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | d8a7ea56852018ea1fd16cd87cd1bd18d2915e1d153575ba14491b1baf5c3414 |
| 36 | podstawa hasha poprzedniego wpisu (`prev_hash_basis`) | sha256 bajtów poprzedniej linii ledgera |

## Wpis 37

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 37 | zdarzenie (`event`) | werdykt korygujący po fakcie |
| 37 | runda (`round`) | 20 |
| 37 | artefakt (`artefact`) | manuscript.md |
| 37 | sha256 artefaktu (`artefact_sha256`) | 21f85efb34f13fa6d7c7735e7b062365ba17af67025dbf463d90f817690ea77e |
| 37 | werdykt (`verdict`) | FAIL, 8 PASS i 1 FAIL |
| 37 | mianownik (`denominator`) | 9/9 |
| 37 | podsumowanie per atak (`per_attack_summary`) | e1 zerwany łańcuch hashów nieujawniony |
| 37 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 37 | uchylenie Pauliny (`waiver`) | null (brak) |
| 37 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | 6fc1c05de65ec70e5ce22e700dd8995bca9cd3fdcf9d30f463c39180ac93fc5b |
| 37 | podstawa hasha poprzedniego wpisu (`prev_hash_basis`) | sha256 bajtów poprzedniej linii ledgera |
| 37 | czas zapisania (`recorded_time`) | 2026-12-29T19:34:30+01:00 |

## Wpis 38

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 38 | zdarzenie (`event`) | zamrożenie planu |
| 38 | runda (`round`) | 21 |
| 38 | artefakt (`artefact`) | manuscript.md |
| 38 | sha256 artefaktu (`artefact_sha256`) | 6bd4a310f877fb6c9768dff4e6530bd8eb26220f60aad33e593675c9a2a0334f |
| 38 | plan (`plan`) | manuscript-attack-plan-round21.md |
| 38 | sha256 planu (`plan_sha256`) | af941b5298737cad83d89b076e96f711c13eb48f94bae977ad33325bed9d7d11 |
| 38 | czas zamrożenia planu (`plan_frozen_time`) | 2026-12-29T19:34:30+01:00 |
| 38 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 38 | sha256 ciała kanonu (`canon_body_sha256`) | e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96 |
| 38 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | d5595523671577fb97e8ea26150cd332945b1d1f4b6b2ffbd6cfce88c7da17ad |
| 38 | podstawa hasha poprzedniego wpisu (`prev_hash_basis`) | sha256 bajtów poprzedniej linii ledgera |

## Wpis 39

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 39 | zdarzenie (`event`) | werdykt korygujący po fakcie |
| 39 | runda (`round`) | 21 |
| 39 | artefakt (`artefact`) | manuscript.md |
| 39 | sha256 artefaktu (`artefact_sha256`) | 6bd4a310f877fb6c9768dff4e6530bd8eb26220f60aad33e593675c9a2a0334f |
| 39 | werdykt (`verdict`) | FAIL, 6 PASS i 3 FAIL |
| 39 | mianownik (`denominator`) | 9/9 |
| 39 | podsumowanie per atak (`per_attack_summary`) | a2 falsyfikatory C6 C11; b2 zakres lektury w całości; e2 wyjątek linii statusu |
| 39 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 39 | uchylenie Pauliny (`waiver`) | null (brak) |
| 39 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | d533ce41aa3e8a662c75d05d7855ece9a072194846d36d0782df9fa33f7762c3 |
| 39 | podstawa hasha poprzedniego wpisu (`prev_hash_basis`) | sha256 bajtów poprzedniej linii ledgera |
| 39 | czas zapisania (`recorded_time`) | 2026-12-29T19:51:30+01:00 |

## Wpis 40

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 40 | zdarzenie (`event`) | zamrożenie planu |
| 40 | runda (`round`) | 22 |
| 40 | artefakt (`artefact`) | manuscript.md |
| 40 | sha256 artefaktu (`artefact_sha256`) | edb0c6b1f6e733eab97646b856723fec91878bedbdfd2e11c28d6f80f92018d1 |
| 40 | plan (`plan`) | manuscript-attack-plan-round22.md |
| 40 | sha256 planu (`plan_sha256`) | 1f1fd552d32c12f200adf19c87dadc3c5514c00786b2ca00e2f1ae00ee683502 |
| 40 | czas zamrożenia planu (`plan_frozen_time`) | 2026-12-29T19:51:30+01:00 |
| 40 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 40 | sha256 ciała kanonu (`canon_body_sha256`) | e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96 |
| 40 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | 6ec469e4457247780523ef769a7aecdff1e310fa654b722961ac20053c4882cd |
| 40 | podstawa hasha poprzedniego wpisu (`prev_hash_basis`) | sha256 bajtów poprzedniej linii ledgera |

## Wpis 41

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 41 | zdarzenie (`event`) | werdykt |
| 41 | runda (`round`) | 22 |
| 41 | artefakt (`artefact`) | manuscript.md |
| 41 | sha256 artefaktu (`artefact_sha256`) | edb0c6b1f6e733eab97646b856723fec91878bedbdfd2e11c28d6f80f92018d1 |
| 41 | plan (`plan`) | manuscript-attack-plan-round22.md |
| 41 | sha256 planu (`plan_sha256`) | 1f1fd552d32c12f200adf19c87dadc3c5514c00786b2ca00e2f1ae00ee683502 |
| 41 | czas zamrożenia planu (`plan_frozen_time`) | 2026-12-29T19:51:30+01:00 |
| 41 | klasy (`classes`) | a; b; c; d; e |
| 41 | mianownik (`denominator`) | 9/9 |
| 41 | recenzentki (`reviewers`) | soczewka1 a1 b1 d1; soczewka2 a2 c1 e1; soczewka3 b2 c2 e2 |
| 41 | werdykty per atak (`per_attack`) | a1: PASS; a2: PASS; b1: PASS; b2: PASS; c1: PASS; c2: PASS; d1: PASS; e1: PASS; e2: PASS |
| 41 | werdykt (`verdict`) | PASS |
| 41 | dyspozycja (`disposition`) | złożenie nadal BLOCKED, autorstwo per dzieło |
| 41 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 41 | sha256 ciała kanonu (`canon_body_sha256`) | e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96 |
| 41 | czas werdyktu (`verdict_time`) | 2026-12-29T19:52:30+01:00 |
| 41 | uchylenie Pauliny (`waiver`) | null (brak) |
| 41 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | 1b7a4267c63bb4f53a0c231e96f6b4c3497dee5f986dec67cd536e49085628cd |
| 41 | podstawa hasha poprzedniego wpisu (`prev_hash_basis`) | sha256 bajtów poprzedniej linii ledgera |

## Wpis 42

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 42 | zdarzenie (`event`) | korekta: kompletność BLOCKED |
| 42 | koryguje (`corrects`) | wpis werdyktu rundy 22, linia ledgera 41 przed tą korektą, gołe PASS 9/9 per atak bez cytowanego dowodu, dyspozycja autorstwa nieaktualna |
| 42 | artefakt (`artefact`) | manuscript.md |
| 42 | sha256 artefaktu (`artefact_sha256`) | edb0c6b1f6e733eab97646b856723fec91878bedbdfd2e11c28d6f80f92018d1 |
| 42 | plan (`plan`) | manuscript-attack-plan-round22.md |
| 42 | sha256 planu (`plan_sha256`) | 1f1fd552d32c12f200adf19c87dadc3c5514c00786b2ca00e2f1ae00ee683502 |
| 42 | czas zamrożenia planu (`plan_frozen_time`) | 2026-12-29T19:51:30+01:00 |
| 42 | definicje ataków (`attack_definitions`) | tłumaczenie cytatu planu rundy 22: ataki a1 a2 b1 b2 c1 c2 d1 e1 e2 według definicji planu rundy 17; planu rundy 17 nie ma w gate/, definicje cytowane w korekcie z zapisu roboczego, sha256 planu 9bef1c573034e30e9569199d3376ac5a366704896a77c9dd0bf3a93ca14bd0ea: a1 tytuł streszczenie mianownik, a2 dowód ledgera statusy falsyfikatorów, b1 atrybucja pakietu primingu, b2 cytowania lektura, c1 autorstwo BLOCKED sekrety, c2 mianownik rynku, d1 koszt proweniencja mianownik, e1 ujawnione luki kompletności ledgera, e2 samoodniesienie rundy do 15 |
| 42 | cytowany dowód per atak (`per_attack_quoted_evidence`) | a1: PASS zapisany; cytowany dowód niedostępny w zapisie bramki, nazwany niedostępnym, niewymyślony; a2: PASS zapisany; cytowany dowód niedostępny w zapisie bramki, nazwany niedostępnym, niewymyślony; b1: PASS zapisany; cytowany dowód niedostępny w zapisie bramki, nazwany niedostępnym, niewymyślony; b2: PASS zapisany; cytowany dowód niedostępny w zapisie bramki, nazwany niedostępnym, niewymyślony; c1: PASS zapisany; cytowany dowód niedostępny w zapisie bramki, nazwany niedostępnym, niewymyślony; c2: PASS zapisany; cytowany dowód niedostępny w zapisie bramki, nazwany niedostępnym, niewymyślony; d1: PASS zapisany; cytowany dowód niedostępny w zapisie bramki, nazwany niedostępnym, niewymyślony; e1: PASS zapisany; cytowany dowód niedostępny w zapisie bramki, nazwany niedostępnym, niewymyślony; e2: PASS zapisany; cytowany dowód niedostępny w zapisie bramki, nazwany niedostępnym, niewymyślony |
| 42 | kompletność (`completeness`) | BLOCKED |
| 42 | mianownik cytowanego dowodu (`quoted_evidence_denominator`) | 0/9 |
| 42 | mianownik zapisanego werdyktu (`recorded_verdict_denominator`) | 9/9 |
| 42 | korekta dyspozycji (`disposition_correction`) | tłumaczenie cytatu oryginalnej dyspozycji: złożenie nadal BLOCKED, autorstwo per dzieło; cytat decyzji o autorstwie z wpisu 1 manuscript-pl-gate-ledger.jsonl: Paulina i Gniewka razem, decision_time 2026-12-29T19:06:00+01:00, recorded 2026-12-29T19:55:30+01:00; wpis oryginalny stoi jako historia, ten wpis zastępuje tylko część dyspozycji o autorstwie, żadna decyzja o złożeniu ani publikacji nie zapada tutaj |
| 42 | podsumowanie polskie (`summary_pl`) | Wpis korygujacy po fakcie: werdykt rundy 22 ma gole PASS 9/9 bez cytowanego dowodu per atak, cytowany dowod 0/9, kompletnosc BLOCKED, historii nie przepisano, decyzja o autorstwie Paulina i Gniewka razem zapisana w ledgerze polskim wpis 1. |
| 42 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 42 | sha256 ciała kanonu (`canon_body_sha256`) | e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96 |
| 42 | uchylenie Pauliny (`waiver`) | null (brak) |
| 42 | historia przepisana (`history_rewritten`) | nie |
| 42 | czas (`time`) | 2026-12-29T21:13:31+01:00 |
| 42 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | 573f61e8f4094f05059abc8173d8c91ff46a6ca4d15613128e852806e2092544 |
| 42 | podstawa hasha poprzedniego wpisu (`prev_hash_basis`) | sha256 bajtów poprzedniej linii ledgera bez znaku nowej linii |

## Wpis 43

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 43 | zdarzenie (`event`) | wpis bramki: samokontrola pisarki, BLOCKED |
| 43 | runda (`round`) | 23 |
| 43 | artefakt (`artefact`) | manuscript.md |
| 43 | sha256 artefaktu (`artefact_sha256`) | e760683dff3df5ce550ed28417830031839c19dbc13096e38e7869ececddab17 |
| 43 | plan (`plan`) | brak osobnego pliku planu w gate/; definicje ataków zamrożone w tym wpisie do niezależnego ponownego ataku |
| 43 | sha256 planu (`plan_sha256`) | 2b754b450761edd8419dcaefef9c328852f0be63b17971dfebdedfd1b1f797bf |
| 43 | czas zamrożenia planu (`plan_frozen_time`) | 2026-12-29T21:22:02+01:00 |
| 43 | definicje ataków (`attack_definitions`) | a1 tytuł CITATION streszczenie; a2 liczba antytez tabela statusu lektury; b1 zakres nazwy 104 15 89; b2 pełna polska treść ledgerów linki krzyżowe; c1 autorstwo BLOCKED sekrety; c2 mianownik rynku; d1 koszt niezmierzony; e1 mapa gate README.pl.md opis 14; e2 samoodniesienie wcześniejsze hashe |
| 43 | klasy (`classes`) | a; b; c; d; e |
| 43 | mianownik (`denominator`) | sprawdzenia pisarki 9/9, recenzentki niezależne 0/9 |
| 43 | recenzentki (`reviewers`) | tylko samokontrola pisarki, niezależność brak |
| 43 | cytowany dowód per atak (`per_attack_quoted_evidence`) | a1: PASS, sprawdzenie pisarki; cytat: # Research-first: evidence before claims; CITATION title: Research-first: evidence before claims / Research-first: dowód przed twierdzeniem; a2: PASS, sprawdzenie pisarki; cytat: Reading status, single table for this manuscript:; ogony antytez policzone: 2 w manuscript.md; b1: PASS, sprawdzenie pisarki; cytat: It returned 104 results. We inspected 15 of those results in triage. The remaining 89 results were not inspected.; b2: PASS, sprawdzenie pisarki; cytat: Polish version: `[manuscript-pl.md](../paper/manuscript-pl.md)`.; polskie pliki ledgerów niosą pełną polską treść każdego wpisu, polskie pliki badań linkują do par angielskich, angielskie plany ataku linkują do par polskich; c1: PASS, sprawdzenie pisarki; cytat: Deposit, submission and publication stay BLOCKED for this version.; c2: PASS, sprawdzenie pisarki; cytat: We examined a purposive sample. Market frequency stays unestimated.; d1: PASS, sprawdzenie pisarki; cytat: The cost of research-first is unmeasured for this article.; e1: PASS, sprawdzenie pisarki; cytat: gate/: 2 indeksy (README.md, README.pl.md), 6 oryginałów angielskich, 6 plików polskich z -pl.md \| 14; e2: PASS, sprawdzenie pisarki; cytat: Earlier gate verdicts covered earlier hashes and do not cover this text. |
| 43 | werdykt (`verdict`) | BLOCKED |
| 43 | dyspozycja (`disposition`) | tylko samokontrola pisarki; kanon wymaga co najmniej dwóch niezależnych recenzentek, które nie pisały artefaktu, żadna nie wykonała ataku na ten hash, więc bramka niezaliczona; złożenie, zgłoszenie i publikacja pozostają BLOCKED do niezależnego ponownego ataku na ten hash i zgody Pauliny na dokładny tekst i zakres |
| 43 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 43 | sha256 ciała kanonu (`canon_body_sha256`) | e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96 |
| 43 | czas werdyktu (`verdict_time`) | 2026-12-29T21:22:02+01:00 |
| 43 | uchylenie Pauliny (`waiver`) | null (brak) |
| 43 | podsumowanie polskie (`summary_pl`) | Wpis bramki po naprawie finalnej: samokontrola pisarki 9/9 z cytowanym dowodem per atak dla obecnego hasha, recenzentki niezalezne 0/9, werdykt BLOCKED, zlozenie zgloszenie i publikacja wstrzymane. |
| 43 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | 209871d81b7324dccdd12cdb47a71dd1f8d6092aabeea3f7728064704d2f0fcd |
| 43 | podstawa hasha poprzedniego wpisu (`prev_hash_basis`) | sha256 bajtów poprzedniej linii ledgera bez znaku nowej linii |


## Wpis 44

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 44 | zdarzenie (`event`) | wpis bramki: samokontrola pisarki, BLOCKED |
| 44 | runda (`round`) | 24 |
| 44 | artefakt (`artefact`) | manuscript.md |
| 44 | sha256 artefaktu (`artefact_sha256`) | e67147e726e1587cdaab751e0329626a39424b734c5c4f7471de691fb72832ae |
| 44 | plan (`plan`) | brak osobnego pliku planu w gate/; definicje ataków zamrożone w tym wpisie do niezależnego ponownego ataku; plan_sha256 to sha256 ciągu attack_definitions w tym wpisie |
| 44 | sha256 planu (`plan_sha256`) | f2f6262bbefaea8eb5a3d6d6b191c954174b1cfa3643ef75d68d9d8284b80497 |
| 44 | czas zamrożenia planu (`plan_frozen_time`) | 2026-12-29T21:29:50+01:00 |
| 44 | definicje ataków (`attack_definitions`) | a1 tytuł status; a2 luki lektury 12 2 3 suma 19; b1 zakres nazwy 104 15 89; b2 link pary polskiej; c1 BLOCKED do PASS i zgody; c2 rynek 5 płatnych z 7 sklasyfikowanych, co najmniej 6 z 12; d1 koszt niezmierzony C9; e1 mapa gate 14; e2 wcześniejsze hashe |
| 44 | klasy (`classes`) | a; b; c; d; e |
| 44 | mianownik (`denominator`) | sprawdzenia pisarki 9/9, recenzentki niezależne 0/9 |
| 44 | recenzentki (`reviewers`) | tylko samokontrola pisarki, niezależność brak |
| 44 | cytowany dowód per atak (`per_attack_quoted_evidence`) | a1: PASS, sprawdzenie pisarki; cytat dosłowny: # Research-first: evidence before claims; a2: PASS, sprawdzenie pisarki; cytat dosłowny: \| Wider selected set, gaps \| Appendix or supplement gaps for 12, partial bibliography for 2, figures as captions for 3 \|; b1: PASS, sprawdzenie pisarki; cytat dosłowny: 104 results, of which we inspected 15 in triage and left 89; b2: PASS, sprawdzenie pisarki; cytat dosłowny: Polish version: `[manuscript-pl.md](../paper/manuscript-pl.md)`.; c1: PASS, sprawdzenie pisarki; cytat dosłowny: Status: BLOCKED. This working version has no gate PASS on the exact; c2: PASS, sprawdzenie pisarki; cytat dosłowny: with paid offers at least 6 of the 12 sampled pages: 5 paid among; d1: PASS, sprawdzenie pisarki; cytat dosłowny: The cost of research-first is unmeasured for this article, and the; e1: PASS, sprawdzenie pisarki; cytat dosłowny: \| `gate/`: 2 indexes (`README.md`, `README.pl.md`), 6 English originals, 6 Polish files with `-pl.md` \| 14 \| EN original, PL pair \|; e2: PASS, sprawdzenie pisarki; cytat dosłowny: Earlier gate verdicts covered earlier hashes, not the wording below. |
| 44 | werdykt (`verdict`) | BLOCKED |
| 44 | dyspozycja (`disposition`) | tylko samokontrola pisarki; kanon wymaga co najmniej dwóch niezależnych recenzentek, które nie pisały artefaktu, żadna nie wykonała ataku na ten hash, więc bramka niezaliczona; złożenie, zgłoszenie i publikacja pozostają BLOCKED do niezależnego ponownego ataku na ten hash i zgody Pauliny na dokładny tekst i zakres |
| 44 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 44 | sha256 ciała kanonu (`canon_body_sha256`) | e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96 |
| 44 | czas werdyktu (`verdict_time`) | 2026-12-29T21:29:50+01:00 |
| 44 | uchylenie Pauliny (`waiver`) | null (brak) |
| 44 | podsumowanie polskie (`summary_pl`) | Wpis korygujacy samokontrole pisarki: cytaty doslowne 9/9 dla obecnego hasha, recenzentki niezalezne 0/9, werdykt BLOCKED do PASS i zgody Pauliny. |
| 44 | koryguje (`corrects`) | wpis samokontroli pisarki rundy 23: cytaty b1 c1 c2 e2 były parafrazami, nie cytatami dosłownymi, a hash artefaktu zastąpiła naprawa; ten wpis zastępuje tamtą samokontrolę cytatami dosłownymi na obecnym hashu, historii nie przepisano |
| 44 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | a62c9c768a040ae12561b20b49e26c1d374d4297c0685841864dd103654e45c5 |
| 44 | podstawa hasha poprzedniego wpisu (`prev_hash_basis`) | sha256 bajtów poprzedniej linii ledgera bez znaku nowej linii |

---

[Powrót do indeksu bramki](README.pl.md)


## Wpis 45, korekta append-only 2026-12-30

Ten dodatek dopisano na końcu pliku 2026-12-30. Historii powyżej
nie przepisano i starych werdyktów nie zmieniono. Hash pliku
źródłowego na górze tej strony jest hashem sprzed tej korekty:
`5693f9f6ded3ca980063057d5a3519c9ad4b6091eda6ae4b0ea841d0d3480c20`. Po dopisaniu wpisu 45 hash JSONL to
`6182d038d9b5fad52ead294bc0142bac6f36eebad8a3c28d4f4d1a454575b7ab`. Przy rozjeździe wygrywa JSONL.
Kompletność: BLOCKED. W tym wpisie nie twierdzimy PASS.

| Linia JSONL | Pole | Treść |
|---:|---|---|
| 45 | `type` | correction_inventory_append_only |
| 45 | `recorded_at` | 2026-12-30T15:20:05+01:00 |
| 45 | `correction_date` | 2026-12-30 |
| 45 | `tranche` | A, five-hour research-first mission 2026-12-30 15:17-20:17 CET, gate registers only |
| 45 | `artefact` | manuscript.md |
| 45 | `completeness` | BLOCKED |
| 45 | `verdict_claim` | none; no PASS claimed in this entry |
| 45 | `old_verdicts_changed` | 0 |
| 45 | `history_rewritten` | false |
| 45 | `inventory_scope` | gate/ files only; manuscripts, the main README, q0-experiment and scorer-v2 were not edited in this tranche and artefact currency was not checked here |
| 45 | `quoted_evidence_definition` | a per-attack value contains a quote with quoted text; quote unavailable and quoted evidence unavailable count as 0; a summary without quoted text counts as 0 |
| 45 | `inventory_before_this_entry` | {"entries_before_this_entry": "44", "verdict_entries_before_this_entry": "24/44", "verdict_counts_before_this_entry": "exact FAIL 12, composite FAIL 8, PASS 2, BLOCKED 2, no verdict field 20", "plan_files_in_gate_english_originals": "1: manuscript-attack-plan-round22.md", "plan_files_in_gate_polish_pairs": "1: manuscript-attack-plan-round22-pl.md", "rounds_named_in_ledger": "2-24, entry 1 has no round or plan label", "plan_sha256": "29/44 entries, 10/24 verdict entries, 21 distinct values", "quoted_evidence_in_verdict_entries": "63/216 attacks, full 9/9 in 7/24 verdict entries (15, 18, 20, 22, 24, 43, 44), 0/9 in 17/24 verdict entries", "last_recorded_pass": "entry 41, round 22, quoted evidence 0/9", "earlier_recorded_pass": "entry 24, round 13, quoted evidence 9/9, not the last PASS", "field_coverage_verdict_entries": "plan 15/24, plan_sha256 10/24, plan_frozen_time 9/24, classes 12/24, denominator 24/24, reviewers 10/24, per_attack 10/24, per_attack_quoted_evidence 2/24, per_attack_summary 8/24, disposition 12/24, canon 21/24, canon_body_sha256 11/24, waiver 17/24, prev_entry_sha256 17/24, entry_sha256 0/24", "hash_chain": "prev_entry_sha256 present 35/44, missing in entries 1, 2, 3, 4, 5, 6, 7, 9, 11; entries 8, 10, 12 link to sha256 of the previous line with newline and name no basis; entries 13-44 link to sha256 of the previous line without newline, 32/32 links; entry_sha256 present 0/44 before this entry", "independent_reviewers": "reviewers field in 10/24 verdict entries, lens labels in 8/24, writer self-check in 2/24 (entries 43, 44, independent reviewers 0/9 attacks in each), no reviewers field in 14/24; attestation 0/44 entries, session identifiers 0/44, entry 24 says same model, transcript independence only"} |
| 45 | `gaps_still_true` | ["last recorded PASS entry 41 round 22 quoted evidence 0/9, still true", "plan files for rounds 1-21 are not in gate/, only round 22 is in gate/", "completeness BLOCKED, no register completeness claimed", "independent reviewers executed 0/9 attacks in each of entries 43 and 44"] |
| 45 | `disposition` | completeness stays BLOCKED; a future PASS needs a frozen plan in gate/, at least two independent reviewers, quoted evidence 9/9 on the exact artefact hash, and Paulina approval where the canon requires it |
| 45 | `canon_reference` | bramka-redteam 1.2.0 |
| 45 | `canon_body_sha256` | e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96 |
| 45 | `waiver` | null |
| 45 | `annex` | null |
| 45 | `summary_pl` | Korekta append-only 2026-12-30: inwentaryzacja mianownikow rejestru angielskiego, ostatni PASS wpis 41 runda 22 cytowany dowod 0/9, kompletnosc BLOCKED, stare werdykty bez zmian, PASS w tym wpisie nie twierdzony. |
| 45 | `prev_entry_sha256` | 9a7589261058f6001e55bba80d7259254446d68150a61bd56632250349d7737a |
| 45 | `prev_hash_basis` | sha256 of previous ledger line bytes without newline |
| 45 | `entry_hash_basis` | sha256 of canonical JSON of the other fields with sorted keys, ensure_ascii false, default separators |
| 45 | `entry_sha256` | 7aad174d6aca5be36b5f4143f9de660ab0c4f7f3f5bdb680fc1ab70b369453b0 |
