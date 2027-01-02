> Nakładka depozytu, 2026-12-30: ten plik jest historycznym zapisem roboczym z datą, a jego twierdzenia i statusy zastępuje [spis twierdzeń manuskryptu w sekcji 8](../paper/manuscript-pl.md#8-ograniczenia-spis-twierdzeń-i-decyzje-otwarte). Czytaj go jako dowód przebiegu pracy, nie jako twierdzenie artykułu.

# Ledger bramki konspektu, pełna treść polska

Wersja angielska, zapis maszynowy źródłowy: [outline-gate-ledger.jsonl](outline-gate-ledger.jsonl)

sha256 pliku źródłowego: `c0efad625329fdcc8dd2f18716d7eb74c56529765e1c2f352195950226b0c3ab`

Ta strona jest pełną polską treścią każdego wpisu tego ledgera,
każde pole każdego wpisu, w tej samej kolejności co JSONL,
w tabeli pole po polu z dowodami. To nie jest streszczenie.
Cytaty z artefaktów i dowody cytowane zostają w języku artefaktu,
bo są dowodem, reszta pól jest po polsku. Przy rozjeździe tej
strony z JSONL wygrywa JSONL. Historii JSONL nie przepisano.

## Luki historii nazwane, nota korekty 2026-12-29

- Kompletność tego ledgera: BLOCKED. Zapisany PASS rundy 7,
  wpis 7, ma pass 9 i fail 0 bez werdyktów per atak i bez
  cytowanego dowodu, cytowany dowód 0/9, wpis 8 koryguje
  kompletność.
- Pliku planu konspektu w pakiecie nie ma, jest tylko hash planu
  we wpisach. Klasy zapisane tylko jako a, b, c, d, e.
- Wszystkie 7 werdyktów ma ten sam czas zapisu
  2026-12-29T16:22:46+01:00, ledger jest zapisem zbiorczym po
  fakcie i nie pokazuje kolejności rund w czasie.
- Werdykty bez pola per atak, dyspozycji, uchylenia, pliku planu
  i czasu zamrożenia planu. Kanon rund 1 do 7 to 1.1.0.
- Łańcuch hashów: podstawa to hash wpisu poprzedniego, nazwana
  dopiero we wpisie 8. Wpis 9 nazywa zmianę hasha konspektu po
  nagłówku linku krzyżowego, historyczny PASS nie obejmuje
  obecnego pliku.
- Nota korekty 2026-12-29, runda 4, podstawa łańcucha
  kompletna: linie 2 do 7 łączą się hashem poprzedniego
  wpisu równym polu entry_sha256 wpisu poprzedniego, bez
  podstawy nazwanej w tych wpisach, linia 8 tę podstawę
  nazywa, a linia 9 zmienia podstawę na sha256 bajtów
  poprzedniej linii ledgera bez końca linii. Podstawa jest
  więc nienazwana w liniach 1 do 7 i zmienia się w linii 9.
  W ledgerze manuskryptu angielskiego pola hasha ciała
  kanonu brakuje w 18 wpisach, dyspozycji i recenzentek
  brakuje w werdyktach korygujących rund 14 do 21, pełna
  lista w indeksach gate. Historii JSONL nie przepisano.
- Nota korekty 2026-12-29, runda 5, lista luk na poziomie
  pól: werdyktom w liniach 1 do 7 brakuje nazwy pliku
  planu i czasu zamrożenia planu obok hasha planu, który
  niosą, a wpisom korekty 8 i 9 brakuje klas,
  recenzentek, mianownika i dyspozycji, wpisowi 9 brakuje
  też plan_sha256. Pełna lista znanych luk na poziomie
  pól dla trzech rejestrów stoi w indeksach gate,
  kompletność BLOCKED, historii JSONL nie przepisano.
- Nota korekty 2026-12-29, runda 6, przeliczenie pól tego
  rejestru w uniwersum z indeksów gate: nazwa planu
  i plan_frozen_time w 1 do 9; plan_sha256 w 9; klasy,
  mianownik i recenzentki w 8, 9; dowód per atak w 1 do 7;
  dyspozycja w 1 do 9; uchylenie w 1 do 7; podstawa hasha
  w 1 do 7; entry_sha256 w 9, obecne w 1 do 8. Kompletność
  BLOCKED, historii JSONL nie przepisano.
- Nota korekty 2026-12-30, naprawa 38C: zdanie zamykające
  listę luk w nocie rundy 6 wyżej jest zastąpione tą notą.
  Ataków przypisanych każdej recenzentce brakuje w 9 z 9
  wpisów, wpisy 1 do 9, a kotwicy końca łańcucha poza
  rejestrem brakuje w 9 z 9 wpisów, według
  [indeksu gate](README.pl.md). Statusami dalej rządzi
  rejestr twierdzeń manuskryptu w sekcji 8. Noty rundy 6
  nie przepisano.

- Nota korekty 2026-12-30, naprawa 40C: pełna lista luk
  tego rejestru zgodna z [indeksem gate](README.pl.md),
  pozycje 1 do 19 w kolejności indeksu, zastępuje listy
  luk z not wyżej tam, gdzie się różnią, w tym listę
  podstawy hasha, która obejmuje wpis 1. Zdanie
  zamykające notę rundy 6 o obecności reszty pól
  z uniwersum usunięto z preambuły. Braki: 1 artefakt
  i sha256 w 0 z 9 wpisów; 2 nazwa planu w 9 z 9,
  wpisy 1 do 9, tożsamość rejestru w 9 z 9;
  3 plan_sha256 w 1 z 9, wpis 9, zewnętrzna kotwica
  planu w 9 z 9; 4 plan_frozen_time w 9 z 9, wpisy
  1 do 9; 5 classes w 2 z 9, wpisy 8 i 9;
  6 denominator w 2 z 9, wpisy 8 i 9; 7 reviewers
  w 2 z 9, wpisy 8 i 9, poświadczenie w 9 z 9;
  8 ataki przypisane każdej recenzentce w 9 z 9,
  wpisy 1 do 9; 9 werdykty per atak w 7 z 7 wpisów
  werdyktu, wpisy 1 do 7; 10 cytowany dowód per atak
  w 7 z 7 wpisów werdyktu, wpisy 1 do 7;
  11 disposition w 9 z 9 ocenianych wpisów, wpisy
  1 do 9, dyspozycji per atak zapisano w 0 z 9;
  12 mianownik pokrycia z inwentarzem zakresu w 9 z 9,
  wpisy 1 do 9; 13 pole aneksu w 9 z 9, wpisy 1 do 9,
  jawne null stoi w 0 z 9; 14 canon w 0 z 9, hash
  ciała kanonu w 0 z 9; 15 czas wpisu albo werdyktu
  ze strefą czasową w 0 z 9; 16 waiver w 7 z 9, wpisy
  1 do 7, jawne null stoi w 2 z 9, uchyleń ze słowami
  jest 0 z 9; 17 link do poprzedniego wpisu albo jawne
  null w 0 z 9, wpis 1 niesie jawne null; 18 podstawa
  hasha albo jawne null w 7 z 9, wpisy 1 do 7;
  19 zewnętrzna kotwica głowy w 9 z 9. Pole dodatkowe
  entry_sha256, poza pozycjami 1 do 19: brakuje
  w 1 z 9 wpisów, wpis 9, a stoi we wpisach 1 do 8.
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
| 1 | typ (`type`) | werdykt bramki |
| 1 | runda (`round`) | 1 |
| 1 | artefakt (`artifact`) | article-outline.md |
| 1 | sha256 artefaktu (`artifact_sha256`) | 94bee3a1008c592c220d7d38198b4abfa6d0ffe8d8db6e62269243ff287c1e13 |
| 1 | sha256 planu (`plan_sha256`) | f442703044fb928cb83cbd04e374a7a4b2e032804392450be2dadba93acbd2e0 |
| 1 | kanon (`canon`) | bramka-redteam 1.1.0 |
| 1 | sha256 ciała kanonu (`canon_body_sha256`) | 0d1c8e0b43e717f02a49348b120b4bcdabf198e501c01b777df252fce9385441 |
| 1 | klasy (`classes`) | a; b; c; d; e |
| 1 | mianownik (`denominator`) | 9/9 |
| 1 | PASS (liczba) (`pass`) | 4 |
| 1 | FAIL (liczba) (`fail`) | 5 |
| 1 | werdykt (`verdict`) | FAIL |
| 1 | recenzentki (`reviewers`) | 3 soczewki, ten sam model, tylko niezależność transkryptu |
| 1 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | null (brak) |
| 1 | czas zapisania (`recorded_at`) | 2026-12-29T16:22:46+01:00 |
| 1 | sha256 wpisu (`entry_sha256`) | 70dac4f31e9b0ff8a0faf893d8361a2ad1c3c19f51d80ae98d83184d8f64a35a |

## Wpis 2

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 2 | typ (`type`) | werdykt bramki |
| 2 | runda (`round`) | 2 |
| 2 | artefakt (`artifact`) | article-outline.md |
| 2 | sha256 artefaktu (`artifact_sha256`) | c8427e9ed5283db672ff607704f7e3515c67ea6cef9bd85ba42ff6b3afad96b1 |
| 2 | sha256 planu (`plan_sha256`) | c2084f4930033f891f6bd35af0cc12c61e4e6ccb91f4428c2b5a043cc930c21d |
| 2 | kanon (`canon`) | bramka-redteam 1.1.0 |
| 2 | sha256 ciała kanonu (`canon_body_sha256`) | 0d1c8e0b43e717f02a49348b120b4bcdabf198e501c01b777df252fce9385441 |
| 2 | klasy (`classes`) | a; b; c; d; e |
| 2 | mianownik (`denominator`) | 9/9 |
| 2 | PASS (liczba) (`pass`) | 4 |
| 2 | FAIL (liczba) (`fail`) | 5 |
| 2 | werdykt (`verdict`) | FAIL |
| 2 | recenzentki (`reviewers`) | 3 soczewki, ten sam model, tylko niezależność transkryptu |
| 2 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | 70dac4f31e9b0ff8a0faf893d8361a2ad1c3c19f51d80ae98d83184d8f64a35a |
| 2 | czas zapisania (`recorded_at`) | 2026-12-29T16:22:46+01:00 |
| 2 | sha256 wpisu (`entry_sha256`) | ea350ea0f1555191667317696c7be69a720e99f6ce475989c5937f532de74c8f |

## Wpis 3

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 3 | typ (`type`) | werdykt bramki |
| 3 | runda (`round`) | 3 |
| 3 | artefakt (`artifact`) | article-outline.md |
| 3 | sha256 artefaktu (`artifact_sha256`) | 9c321fca0b03798de83cbc9fef46f7bae496305f3a71b7647af8d5acd78c34dc |
| 3 | sha256 planu (`plan_sha256`) | 881416da3573b8cfaf9859aa20a02585036fc3de4df9858c53ed08f1778b7b71 |
| 3 | kanon (`canon`) | bramka-redteam 1.1.0 |
| 3 | sha256 ciała kanonu (`canon_body_sha256`) | 0d1c8e0b43e717f02a49348b120b4bcdabf198e501c01b777df252fce9385441 |
| 3 | klasy (`classes`) | a; b; c; d; e |
| 3 | mianownik (`denominator`) | 9/9 |
| 3 | PASS (liczba) (`pass`) | 4 |
| 3 | FAIL (liczba) (`fail`) | 5 |
| 3 | werdykt (`verdict`) | FAIL |
| 3 | recenzentki (`reviewers`) | 3 soczewki, ten sam model, tylko niezależność transkryptu |
| 3 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | ea350ea0f1555191667317696c7be69a720e99f6ce475989c5937f532de74c8f |
| 3 | czas zapisania (`recorded_at`) | 2026-12-29T16:22:46+01:00 |
| 3 | sha256 wpisu (`entry_sha256`) | 91bed05c84f9e141b74ace1151b23290b57d35716ec7045322dc49387f502c87 |

## Wpis 4

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 4 | typ (`type`) | werdykt bramki |
| 4 | runda (`round`) | 4 |
| 4 | artefakt (`artifact`) | article-outline.md |
| 4 | sha256 artefaktu (`artifact_sha256`) | dd7967841de634bf17745351eca6e68387fe8dbe425edb995da905543689e3b6 |
| 4 | sha256 planu (`plan_sha256`) | 1e2da0ec43b9fbafb15dc9a8ca13a56e7a86d1fe8d097ccbf99ab341fe036e2e |
| 4 | kanon (`canon`) | bramka-redteam 1.1.0 |
| 4 | sha256 ciała kanonu (`canon_body_sha256`) | 0d1c8e0b43e717f02a49348b120b4bcdabf198e501c01b777df252fce9385441 |
| 4 | klasy (`classes`) | a; b; c; d; e |
| 4 | mianownik (`denominator`) | 9/9 |
| 4 | PASS (liczba) (`pass`) | 4 |
| 4 | FAIL (liczba) (`fail`) | 5 |
| 4 | werdykt (`verdict`) | FAIL |
| 4 | recenzentki (`reviewers`) | 3 soczewki, ten sam model, tylko niezależność transkryptu |
| 4 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | 91bed05c84f9e141b74ace1151b23290b57d35716ec7045322dc49387f502c87 |
| 4 | czas zapisania (`recorded_at`) | 2026-12-29T16:22:46+01:00 |
| 4 | sha256 wpisu (`entry_sha256`) | 7f577e615a6727332c867a3ae00300685bf66a51312f45cde29b3a770ec9f1be |

## Wpis 5

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 5 | typ (`type`) | werdykt bramki |
| 5 | runda (`round`) | 5 |
| 5 | artefakt (`artifact`) | article-outline.md |
| 5 | sha256 artefaktu (`artifact_sha256`) | 18cdb95305a12a101ba096292f651505e66ee93711d1161f8fc1de161d88870a |
| 5 | sha256 planu (`plan_sha256`) | 4de96aeb44ac5669fb4aa5a8d5135db41ce642fd5166b256ef1653ad85e15edd |
| 5 | kanon (`canon`) | bramka-redteam 1.1.0 |
| 5 | sha256 ciała kanonu (`canon_body_sha256`) | 0d1c8e0b43e717f02a49348b120b4bcdabf198e501c01b777df252fce9385441 |
| 5 | klasy (`classes`) | a; b; c; d; e |
| 5 | mianownik (`denominator`) | 9/9 |
| 5 | PASS (liczba) (`pass`) | 3 |
| 5 | FAIL (liczba) (`fail`) | 6 |
| 5 | werdykt (`verdict`) | FAIL |
| 5 | recenzentki (`reviewers`) | 3 soczewki, ten sam model, tylko niezależność transkryptu |
| 5 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | 7f577e615a6727332c867a3ae00300685bf66a51312f45cde29b3a770ec9f1be |
| 5 | czas zapisania (`recorded_at`) | 2026-12-29T16:22:46+01:00 |
| 5 | sha256 wpisu (`entry_sha256`) | de7097e240fae477d0020262cc7f5282159f6e1a02207c9569074b6756148176 |

## Wpis 6

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 6 | typ (`type`) | werdykt bramki |
| 6 | runda (`round`) | 6 |
| 6 | artefakt (`artifact`) | article-outline.md |
| 6 | sha256 artefaktu (`artifact_sha256`) | 6410c6403e2a927fb8a06bb2baa1750adc87c3ef86bad98d509593cd1dd288f8 |
| 6 | sha256 planu (`plan_sha256`) | f029de9182c62c966696deb2e75284449a792c317c321122eea9f31ff7aa0f02 |
| 6 | kanon (`canon`) | bramka-redteam 1.1.0 |
| 6 | sha256 ciała kanonu (`canon_body_sha256`) | 0d1c8e0b43e717f02a49348b120b4bcdabf198e501c01b777df252fce9385441 |
| 6 | klasy (`classes`) | a; b; c; d; e |
| 6 | mianownik (`denominator`) | 9/9 |
| 6 | PASS (liczba) (`pass`) | 8 |
| 6 | FAIL (liczba) (`fail`) | 1 |
| 6 | werdykt (`verdict`) | FAIL |
| 6 | recenzentki (`reviewers`) | 3 soczewki, ten sam model, tylko niezależność transkryptu |
| 6 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | de7097e240fae477d0020262cc7f5282159f6e1a02207c9569074b6756148176 |
| 6 | czas zapisania (`recorded_at`) | 2026-12-29T16:22:46+01:00 |
| 6 | sha256 wpisu (`entry_sha256`) | 040246c9ba95c1078c3cf8b9cd91e5106b5744ba55548836e4664a7fc4973bd9 |

## Wpis 7

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 7 | typ (`type`) | werdykt bramki |
| 7 | runda (`round`) | 7 |
| 7 | artefakt (`artifact`) | article-outline.md |
| 7 | sha256 artefaktu (`artifact_sha256`) | 178bbb46cb6bc96bca6a5bc327321fcd396f63dc9e74f143fe68b87fa7293605 |
| 7 | sha256 planu (`plan_sha256`) | 03f780df300f17204e6e04f0f8eb0a0c9fe44aa8040d2c4f2503ecc7fc410d5a |
| 7 | kanon (`canon`) | bramka-redteam 1.1.0 |
| 7 | sha256 ciała kanonu (`canon_body_sha256`) | 0d1c8e0b43e717f02a49348b120b4bcdabf198e501c01b777df252fce9385441 |
| 7 | klasy (`classes`) | a; b; c; d; e |
| 7 | mianownik (`denominator`) | 9/9 |
| 7 | PASS (liczba) (`pass`) | 9 |
| 7 | FAIL (liczba) (`fail`) | 0 |
| 7 | werdykt (`verdict`) | PASS |
| 7 | recenzentki (`reviewers`) | 3 soczewki, ten sam model, tylko niezależność transkryptu |
| 7 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | 040246c9ba95c1078c3cf8b9cd91e5106b5744ba55548836e4664a7fc4973bd9 |
| 7 | czas zapisania (`recorded_at`) | 2026-12-29T16:22:46+01:00 |
| 7 | sha256 wpisu (`entry_sha256`) | 47cd7c03b6132df91c9844595756617448625c0352cbcdc61e34b52ef5c4439f |

## Wpis 8

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 8 | typ (`type`) | korekta: kompletność BLOCKED |
| 8 | runda (`round`) | 7 |
| 8 | koryguje (`corrects`) | wpis werdyktu bramki rundy 7, linia ledgera 7 przed tą korektą, PASS 9 FAIL 0 bez werdyktów per atak i bez cytowanego dowodu, pliku planu nie ma w gate/ |
| 8 | artefakt (`artifact`) | article-outline.md |
| 8 | sha256 artefaktu (`artifact_sha256`) | 178bbb46cb6bc96bca6a5bc327321fcd396f63dc9e74f143fe68b87fa7293605 |
| 8 | sha256 planu (`plan_sha256`) | 03f780df300f17204e6e04f0f8eb0a0c9fe44aa8040d2c4f2503ecc7fc410d5a |
| 8 | cytowany dowód per atak (`per_attack_quoted_evidence`) | a1: PASS zapisany; cytowany dowód niedostępny w zapisie bramki, nazwany niedostępnym, niewymyślony; a2: PASS zapisany; cytowany dowód niedostępny w zapisie bramki, nazwany niedostępnym, niewymyślony; b1: PASS zapisany; cytowany dowód niedostępny w zapisie bramki, nazwany niedostępnym, niewymyślony; b2: PASS zapisany; cytowany dowód niedostępny w zapisie bramki, nazwany niedostępnym, niewymyślony; c1: PASS zapisany; cytowany dowód niedostępny w zapisie bramki, nazwany niedostępnym, niewymyślony; c2: PASS zapisany; cytowany dowód niedostępny w zapisie bramki, nazwany niedostępnym, niewymyślony; d1: PASS zapisany; cytowany dowód niedostępny w zapisie bramki, nazwany niedostępnym, niewymyślony; e1: PASS zapisany; cytowany dowód niedostępny w zapisie bramki, nazwany niedostępnym, niewymyślony; e2: PASS zapisany; cytowany dowód niedostępny w zapisie bramki, nazwany niedostępnym, niewymyślony |
| 8 | kompletność (`completeness`) | BLOCKED |
| 8 | mianownik cytowanego dowodu (`quoted_evidence_denominator`) | 0/9 |
| 8 | mianownik zapisanego werdyktu (`recorded_verdict_denominator`) | 9/9 |
| 8 | podsumowanie polskie (`summary_pl`) | Wpis korygujacy po fakcie: werdykt rundy 7 konspektu ma pass 9 fail 0 bez werdyktow per atak i bez cytowanego dowodu, cytowany dowod 0/9, kompletnosc BLOCKED, planu nie ma w gate/, historii nie przepisano. |
| 8 | kanon (`canon`) | bramka-redteam 1.1.0 |
| 8 | sha256 ciała kanonu (`canon_body_sha256`) | 0d1c8e0b43e717f02a49348b120b4bcdabf198e501c01b777df252fce9385441 |
| 8 | uchylenie Pauliny (`waiver`) | null (brak) |
| 8 | historia przepisana (`history_rewritten`) | nie |
| 8 | czas zapisania (`recorded_at`) | 2026-12-29T21:13:31+01:00 |
| 8 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | 47cd7c03b6132df91c9844595756617448625c0352cbcdc61e34b52ef5c4439f |
| 8 | podstawa hasha poprzedniego wpisu (`prev_hash_basis`) | entry_sha256 poprzedniego wpisu ledgera |
| 8 | sha256 wpisu (`entry_sha256`) | 3415f6791698403ab4fb7c027ca0217622414591dfb2c40808e26c26346eed85 |

## Wpis 9

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 9 | typ (`type`) | korekta: hash zmieniony linkiem krzyżowym |
| 9 | runda (`round`) | 7 |
| 9 | koryguje (`corrects`) | round 7 werdykt bramki hash 178bbb46cb6bc96bca6a5bc327321fcd396f63dc9e74f143fe68b87fa7293605 nie zgadza się już z research/article-outline.md po dodaniu nagłówka z linkiem krzyżowym z polskiego do angielskiego w naprawie finalnej |
| 9 | artefakt (`artifact`) | article-outline.md |
| 9 | sha256 artefaktu (`artifact_sha256`) | e1c187a983c9a368a599afbf2a98a0162ca33615ffae985511db98bbd2774e5d |
| 9 | cytowany dowód per atak (`per_attack_quoted_evidence`) | b2: cytat: Wersja angielska: `[article-outline-en.md](../research/article-outline-en.md)`. Polski oryginał jest źródłem; przy rozjeździe wygrywa wersja polska. |
| 9 | kompletność (`completeness`) | BLOCKED |
| 9 | mianownik cytowanego dowodu (`quoted_evidence_denominator`) | 1/1 dla tej korekty, 0/9 dla werdyktu rundy 7 |
| 9 | mianownik zapisanego werdyktu (`recorded_verdict_denominator`) | 9/9 historyczne, nieobejmujące obecnego hasha |
| 9 | podsumowanie polskie (`summary_pl`) | Korekta po naprawie finalnej: naglowek z linkiem krzyzowym zmienil hash konspektu, historyczny PASS rundy 7 nie obejmuje obecnego pliku, kompletnosc BLOCKED, historii nie przepisano. |
| 9 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 9 | sha256 ciała kanonu (`canon_body_sha256`) | e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96 |
| 9 | uchylenie Pauliny (`waiver`) | null (brak) |
| 9 | historia przepisana (`history_rewritten`) | nie |
| 9 | czas zapisania (`recorded_at`) | 2026-12-29T21:22:02+01:00 |
| 9 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | 36f244c13b828ee750600534a73d3d7162171605f73b3209a5dcf0e683231324 |
| 9 | podstawa hasha poprzedniego wpisu (`prev_hash_basis`) | sha256 bajtów poprzedniej linii ledgera bez znaku nowej linii |


---

[Powrót do indeksu bramki](README.pl.md)


## Wpis 10, korekta append-only 2026-12-30

Ten dodatek dopisano na końcu pliku 2026-12-30. Historii powyżej
nie przepisano i starych werdyktów nie zmieniono. Hash pliku
źródłowego na górze tej strony jest hashem sprzed tej korekty:
`c0efad625329fdcc8dd2f18716d7eb74c56529765e1c2f352195950226b0c3ab`. Po dopisaniu wpisu 10 hash JSONL to
`abf20b991f8631f887b1a7b3298d6ca28c8cedf5bf2fc3225715e1d12f32fbf2`. Przy rozjeździe wygrywa JSONL.
Kompletność: BLOCKED. W tym wpisie nie twierdzimy PASS.

| Linia JSONL | Pole | Treść |
|---:|---|---|
| 10 | `type` | correction_inventory_append_only |
| 10 | `recorded_at` | 2026-12-30T15:20:05+01:00 |
| 10 | `correction_date` | 2026-12-30 |
| 10 | `tranche` | A, five-hour research-first mission 2026-12-30 15:17-20:17 CET, gate registers only |
| 10 | `artefact` | article-outline.md |
| 10 | `completeness` | BLOCKED |
| 10 | `verdict_claim` | none; no PASS claimed in this entry |
| 10 | `old_verdicts_changed` | 0 |
| 10 | `history_rewritten` | false |
| 10 | `inventory_scope` | gate/ files only; manuscripts, the main README, q0-experiment and scorer-v2 were not edited in this tranche and artefact currency was not checked here |
| 10 | `quoted_evidence_definition` | a per-attack value contains a quote with quoted text; quote unavailable and quoted evidence unavailable count as 0; a summary without quoted text counts as 0 |
| 10 | `inventory_before_this_entry` | {"entries_before_this_entry": "9", "verdict_entries_before_this_entry": "7/9", "verdict_counts_before_this_entry": "FAIL 6, PASS 1, no verdict field 2", "plan_files_in_gate": "0", "rounds_named_in_ledger": "1-7", "plan_sha256": "8/9 entries, 7/7 verdict entries, 7 distinct values, plan name 0/9, plan_frozen_time 0/9", "quoted_evidence_in_verdict_entries": "0/63 attacks, full 9/9 in 0/7 verdict entries, 0/9 in 7/7 verdict entries", "last_recorded_pass": "entry 7, round 7, quoted evidence 0/9 and per-attack verdicts 0/9", "correction_quotes": "entry 8 quoted evidence 0/9 for round 7, entry 9 quote 1/1 for that correction and 0/9 for the round 7 verdict", "field_coverage_verdict_entries": "plan 0/7, plan_sha256 7/7, plan_frozen_time 0/7, classes 7/7, denominator 7/7, reviewers 7/7, per_attack 0/7, per_attack_quoted_evidence 0/7, disposition 0/7, canon 7/7, canon_body_sha256 7/7, waiver 0/7, prev_entry_sha256 7/7, entry_sha256 7/7", "hash_chain": "prev_entry_sha256 present 9/9 with explicit null in entry 1; entries 2-8 link to the previous entry_sha256, 7/7 links; entry 9 links to sha256 of the previous line without newline; prev_hash_basis named 2/9 (entries 8, 9); entry_sha256 present 8/9 and recomputes as sha256 of canonical JSON of the other fields with sorted keys in 8/8, missing in entry 9", "independent_reviewers": "reviewers in 7/7 verdict entries read 3 lenses, same model, transcript independence only; attacks assigned per reviewer 0/7 entries, attestation 0/9 entries, session, model and transcript identifiers 0/9"} |
| 10 | `gaps_still_true` | ["recorded PASS entry 7 round 7 quoted evidence 0/9, still true", "no outline plan file in gate/, 0 plan files", "completeness BLOCKED, no register completeness claimed", "per-attack verdicts in verdict entries 0/63 attacks"] |
| 10 | `disposition` | completeness stays BLOCKED; a future PASS needs a frozen plan in gate/, at least two independent reviewers, quoted evidence 9/9 on the exact artefact hash, and Paulina approval where the canon requires it |
| 10 | `canon_reference` | bramka-redteam 1.2.0 |
| 10 | `canon_body_sha256` | e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96 |
| 10 | `waiver` | null |
| 10 | `annex` | null |
| 10 | `summary_pl` | Korekta append-only 2026-12-30: inwentaryzacja mianownikow rejestru konspektu, PASS wpis 7 runda 7 cytowany dowod 0/9, kompletnosc BLOCKED, stare werdykty bez zmian, PASS w tym wpisie nie twierdzony. |
| 10 | `prev_entry_sha256` | b5fe7cfada4552b46416ce593301396b03d6ee01231cdd0b5db5bc27987a59ce |
| 10 | `prev_hash_basis` | sha256 of previous ledger line bytes without newline |
| 10 | `entry_hash_basis` | sha256 of canonical JSON of the other fields with sorted keys, ensure_ascii false, default separators |
| 10 | `entry_sha256` | 55c24777a4389b82fec4e9490f4ff3519b7d693e07193be7b2988db76976cf30 |
