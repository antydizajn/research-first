> Nakładka depozytu, 2026-12-30: ten plik jest historycznym zapisem roboczym z datą, a jego twierdzenia i statusy zastępuje [spis twierdzeń manuskryptu w sekcji 8](../paper/manuscript-pl.md#8-ograniczenia-spis-twierdzeń-i-decyzje-otwarte). Czytaj go jako dowód przebiegu pracy, nie jako twierdzenie artykułu.

# Ledger bramki manuskryptu polskiego, pełna treść polska

Wersja angielska, zapis maszynowy źródłowy: [manuscript-pl-gate-ledger.jsonl](manuscript-pl-gate-ledger.jsonl)

sha256 pliku źródłowego: `9c8f00450526cf1e27d0c2de08ff6787748ac5e4d0840a031f629e93f6c3ca35`

Ta strona jest pełną polską treścią każdego wpisu tego ledgera,
każde pole każdego wpisu, w tej samej kolejności co JSONL,
w tabeli pole po polu z dowodami. To nie jest streszczenie.
Cytaty z artefaktów i dowody cytowane zostają w języku artefaktu,
bo są dowodem, reszta pól jest po polsku. Przy rozjeździe tej
strony z JSONL wygrywa JSONL. Historii JSONL nie przepisano.

## Luki historii nazwane, nota korekty 2026-12-29

- Kompletność tego ledgera: BLOCKED. Zapisany PASS rundy 3,
  wpis 8, ma gołe PASS per atak, cytowany dowód 0/9, wpis 9
  koryguje kompletność i nazywa brak czasu zamrożenia planu
  we wpisie werdyktu.
- Plan rundy 2 nazwany we wpisie 5 hashem nie leży w gate.
  W pakiecie są plany rund 1 i 3 manuskryptu polskiego.
- Werdykty niezależne rund 1 i 2, wpisy 4 i 6: gołe PASS
  per atak poza atakiem e2, bez klas, recenzentek, dyspozycji,
  planu, czasu zamrożenia i hasha ciała kanonu we wpisie.
  Wpis 6 bez pola artefaktu. Kompletność tych werdyktów:
  BLOCKED, nazwana tutaj, historii nie przepisano.
- Wpis 1 to decyzja o autorstwie: Paulina i Gniewka razem, czas
  decyzji 2026-12-29T19:06:00+01:00, czas zapisu
  2026-12-29T19:55:30+01:00, pełna treść w tabeli niżej.
- Wpis 3, BLOCKED przy PASS 9 i FAIL 0: powód w tabeli, samokontrola
  pisarki w trzech soczewkach, recenzentki nie były niezależne,
  więc BLOCKED mimo liczb. Nota korekty 2026-12-29 przywraca
  negację zgubioną we wcześniejszym brzmieniu tej noty.
- Nota korekty 2026-12-29, cytaty wpisu 12: pole podsumowania
  polskiego mówi o cytatach dosłownych 9/9 dla hasha nazwanego
  we wpisie.
  Rozbicie mianownika: 8/9 cytatów z manuskryptu polskiego
  i 1/9 z README.pl.md, cytat e1 o mapie gate. Zapis 9/9
  w JSONL stoi jako historia, ta nota go koryguje, historii
  nie przepisano.
- Luki pozostałych ledgerów, nota korekty 2026-12-29: werdykty
  korygujące rund 14 do 21 ledgera manuskryptu angielskiego mają
  kompletność BLOCKED 8/8, plany rund 1 do 21 poza pakietem.
  Pełne wyliczenie luk stoi w sekcjach luk trzech polskich stron
  ledgerów.
- Nota korekty 2026-12-29, runda 4, lista luk kompletna:
  w ledgerze manuskryptu angielskiego pola hasha ciała
  kanonu brakuje w 18 wpisach, liniach 1 do 12 oraz 29, 31,
  33, 35, 37 i 39, dyspozycji brakuje we wpisach werdyktów
  w liniach 1, 2, 3 i 5 oraz w werdyktach korygujących rund
  14 do 21, a recenzentek brakuje w tych samych werdyktach
  korygujących. W ledgerze konspektu podstawa łańcucha jest
  nienazwana w liniach 1 do 7, nazwana w linii 8 i zmieniona
  w linii 9. Podsumowanie liczące jedną rundę angielską bez
  pliku planu zaniża listę: planów rund 1 do 21 nie ma,
  a rundy 23 i 24 nie mają osobnego pliku planu. Historii
  JSONL nie przepisano.
- Nota korekty 2026-12-29, runda 5, lista luk na poziomie
  pól, poprawiona w miejscu rundą 6: wpisom werdyktów 4 i 6
  brakuje hasha ciała kanonu, dyspozycji i pola recenzentek,
  a także klas, plan, plan_sha256 i plan_frozen_time. Wpis 8
  ma hash ciała kanonu i recenzentki, brakuje mu dyspozycji
  i plan_frozen_time. Dawne zdanie tej noty nazywające wpis 8
  wśród braków hasha kanonu i recenzentek było fałszywe.
  Podstawa hasha jest nienazwana w liniach 4 do 8. Wpisowi
  korekty 9 brakuje klas, recenzentek, mianownika
  i dyspozycji. Pełna lista znanych luk na poziomie pól dla
  trzech rejestrów stoi w indeksach gate, kompletność
  BLOCKED, historii JSONL nie przepisano.
- Nota korekty 2026-12-29, runda 6, przeliczenie pól tego
  rejestru w uniwersum z indeksów gate, wpisy 2 do 12, wpis 1
  autorstwa poza uniwersum: artefakt w 6, 7; plan
  i plan_sha256 w 4, 6; plan_frozen_time w 4, 6, 8; klasy
  w 4, 6, 9; mianownik w 9; recenzentki w 4, 5, 6, 7, 9;
  dyspozycja w 4, 6, 8, 9; hash ciała kanonu w 4, 6, 7,
  więc także we wpisie planu rundy 3 w linii 7, któremu
  brakuje też artefaktu, recenzentek i podstawy hasha;
  podstawa hasha w 4 do 8. Kompletność BLOCKED, historii
  JSONL nie przepisano.
- Nota korekty 2026-12-30, naprawa 35C: nota rundy 6 wyżej
  nie nazywa luki dowodu per atak. Brakująca pozycja,
  z [indeksu gate](README.pl.md): cytowanego dowodu per atak
  brakuje w 3 z 7 wpisów werdyktu, wpisy 4, 6 i 8. Tamtej
  noty nie przepisano.
  Dopisek 2026-12-30, naprawa 38C: zdanie zamykające listę
  luk w nocie rundy 6 wyżej jest zastąpione tym dopiskiem.
  Ataków przypisanych każdej recenzentce brakuje w 8 z 11
  wpisów z listy, wpisy 4 do 7 i 9 do 12, a kotwicy końca
  łańcucha poza rejestrem brakuje w 11 z 11 wpisów z listy,
  według [indeksu gate](README.pl.md). Statusami dalej
  rządzi rejestr twierdzeń manuskryptu w sekcji 8. Noty
  rundy 6 nie przepisano.
- Nota korekty 2026-12-29, tłumaczenie wartości: wartości pól
  niecytatowych przetłumaczono w tej stronie na polski, w tym
  wpis 12 w całości poza cytatami z artefaktów i pole koryguje
  wpisu 11. Cytaty zostają w języku artefaktu i są oznaczone
  jako cytat. Przy rozjeździe wygrywa JSONL.
- Wpisy 10, 11 i 12 to samokontrole pisarki rund 4, 5 i 6,
  recenzentki niezależne 0/9, werdykt BLOCKED. Nie są
  werdyktem PASS dla manuskryptu polskiego. Osobnego pliku
  planu nie ma, definicje ataków zamrożono w samym wpisie
  werdyktu, o tym samym czasie co werdykt, nota korekty
  2026-12-29. Podstawa łańcucha hashów jest nienazwana
  w liniach 4 do 8. Cytaty wpisu 12 dotyczą wersji na hashu
  dba10489, zastąpionym naprawą, 8/9 z manuskryptu i 1/9
  z README.pl.md. Nota korekty 2026-12-30, naprawa 41C: dawne
  przeliczenie obecności tych cytatów w późniejszych plikach
  usunięto z tej preambuły. Liczono je 2026-12-29, runda 17,
  na manuskrypcie PL sha256
  fd9025c3bcdbf55d1b7f62ec7bcdcccacec66cf9c83a0176b5d7d2ddcf3e8ac1
  i README PL sha256
  0d942882105d38c982a6ff3c40cc150d7b24d98af986514c29a4950c6ccc9a4d.
  Ta preambuła nie podaje liczby cytatów obecnych w bajtach
  o innym hashu i nie obiecuje przeliczenia przed zamrożeniem
  kolejnego hasha pakietu. Zapis 9/9 we wpisie 12 stoi jako
  historia wersji o hashu nazwanym w tym wpisie.
- Łańcuch hashów przelicza się bez rozjazdu w podstawie sha256
  poprzedniej linii bez końca linii, tam gdzie pole występuje.

- Nota korekty 2026-12-30, naprawa 40C: pełna lista luk
  tego rejestru zgodna z [indeksem gate](README.pl.md),
  pozycje 1 do 19 w kolejności indeksu, zastępuje listy
  luk z not wyżej tam, gdzie się różnią. Wpisy 2 do 12
  są w tej liście, 11 z 12 wpisów, wpis 1 to decyzja
  autorstwa poza zestawem pól wymaganych, a jego pola
  linku i podstawy wchodzą do pozycji 17 i 18. Zdanie
  zamykające notę rundy 6 o obecności reszty pól
  z uniwersum usunięto z preambuły. Braki: 1 artefakt
  w 2 z 11 wpisów z listy, wpisy 6 i 7, sha256
  artefaktu w 0 z 11; 2 plan w 2 z 11, wpisy 4 i 6,
  tożsamość rejestru w 12 z 12 wpisów rejestru;
  3 plan_sha256 w 2 z 11, wpisy 4 i 6, zewnętrzna
  kotwica planu w 12 z 12; 4 plan_frozen_time w 3 z 11,
  wpisy 4, 6 i 8; 5 classes w 3 z 11, wpisy 4, 6 i 9;
  6 denominator w 1 z 11, wpis 9; 7 reviewers w 5 z 11,
  wpisy 4, 5, 6, 7 i 9, poświadczenie w 12 z 12;
  8 ataki przypisane każdej recenzentce w 8 z 11,
  wpisy 4 do 7 i 9 do 12; 9 werdykty per atak w 0 z 7
  wpisów werdyktu; 10 cytowany dowód per atak w 3 z 7
  wpisów werdyktu, wpisy 4, 6 i 8; 11 disposition
  w 4 z 8 ocenianych wpisów, wpisy 4, 6, 8 i 9,
  dyspozycji per atak zapisano w 0 z 8; 12 mianownik
  pokrycia z inwentarzem zakresu w 11 z 11 wpisów
  z listy i w 12 z 12 wpisów rejestru; 13 pole aneksu
  w 11 z 11 wpisów z listy i w 12 z 12 wpisów rejestru,
  jawne null stoi w 0 z 12; 14 canon w 0 z 11, hash
  ciała kanonu w 3 z 11, wpisy 4, 6 i 7; 15 czas wpisu
  albo werdyktu ze strefą czasową w 0 z 11; 16 waiver
  w 0 z 11, jawne null stoi w 12 z 12 wpisów rejestru,
  uchyleń ze słowami jest 0 z 12; 17 link do
  poprzedniego wpisu albo jawne null w 0 z 12 wpisów
  rejestru, wpis 1 niesie jawne null; 18 podstawa
  hasha albo jawne null w 5 z 12 wpisów rejestru,
  wpisy 4 do 8, wpis 1 niesie wartość podstawy;
  19 zewnętrzna kotwica głowy w 11 z 11 wpisów z listy
  i w 12 z 12 wpisów rejestru.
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
| 1 | zdarzenie (`event`) | decyzja o autorstwie |
| 1 | artefakt (`artefact`) | manuscript-pl.md |
| 1 | sha256 artefaktu (`artefact_sha256`) | 3cd7d727d8ad4af2571910d6d3701c33f5d390c9dbff9ffa6da75489bfb470e8 |
| 1 | decyzja (`decision`) | Paulina i Gniewka razem |
| 1 | czas decyzji (`decision_time`) | 2026-12-29T19:06:00+01:00 |
| 1 | źródło (`source`) | definicja-research-first-paulina.md, Autorstwo artykulu research-first |
| 1 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 1 | sha256 ciała kanonu (`canon_body_sha256`) | e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96 |
| 1 | uchylenie Pauliny (`waiver`) | null (brak) |
| 1 | czas (`time`) | 2026-12-29T19:55:30+01:00 |
| 1 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | null (brak) |
| 1 | podstawa hasha poprzedniego wpisu (`prev_hash_basis`) | sha256 bajtów poprzedniej linii ledgera bez znaku nowej linii, null dla pierwszego wpisu |

## Wpis 2

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 2 | zdarzenie (`event`) | zamrożenie planu |
| 2 | runda (`round`) | 1 |
| 2 | artefakt (`artefact`) | manuscript-pl.md |
| 2 | sha256 artefaktu (`artefact_sha256`) | 3cd7d727d8ad4af2571910d6d3701c33f5d390c9dbff9ffa6da75489bfb470e8 |
| 2 | sha256 manuskryptu źródłowego (`source_manuscript_sha256`) | edb0c6b1f6e733eab97646b856723fec91878bedbdfd2e11c28d6f80f92018d1 |
| 2 | plan (`plan`) | manuscript-pl-attack-plan-round1.md |
| 2 | sha256 planu (`plan_sha256`) | 562a339452dbaffe650c129457fe32428a187474fd8653f91b0a9bf9b9bec9ee |
| 2 | czas zamrożenia planu (`plan_frozen_time`) | 2026-12-29T19:55:16+01:00 |
| 2 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 2 | sha256 ciała kanonu (`canon_body_sha256`) | e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96 |
| 2 | klasy (`classes`) | a twierdzenie główne; b mechanizm i liczby; c zgoda publiczna i OPSEC; d koszt; e samoodniesienie ledgera |
| 2 | mianownik zaplanowany (`denominator_planned`) | 9 |
| 2 | recenzentki wymagane (`reviewers_required`) | soczewka1 a1 b1 d1; soczewka2 a2 c1 e1; soczewka3 b2 c2 e2 |
| 2 | uchylenie Pauliny (`waiver`) | null (brak) |
| 2 | czas (`time`) | 2026-12-29T19:55:30+01:00 |
| 2 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | fa09d0f14d86fc426dd166885168cf93f949bd601447b9e623a7a478697bc072 |
| 2 | podstawa hasha poprzedniego wpisu (`prev_hash_basis`) | sha256 bajtów poprzedniej linii ledgera bez znaku nowej linii, null dla pierwszego wpisu |

## Wpis 3

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 3 | zdarzenie (`event`) | werdykt |
| 3 | runda (`round`) | 1 |
| 3 | artefakt (`artefact`) | manuscript-pl.md |
| 3 | sha256 artefaktu (`artefact_sha256`) | 3cd7d727d8ad4af2571910d6d3701c33f5d390c9dbff9ffa6da75489bfb470e8 |
| 3 | plan (`plan`) | manuscript-pl-attack-plan-round1.md |
| 3 | sha256 planu (`plan_sha256`) | 562a339452dbaffe650c129457fe32428a187474fd8653f91b0a9bf9b9bec9ee |
| 3 | czas zamrożenia planu (`plan_frozen_time`) | 2026-12-29T19:55:16+01:00 |
| 3 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 3 | sha256 ciała kanonu (`canon_body_sha256`) | e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96 |
| 3 | klasy (`classes`) | a; b; c; d; e |
| 3 | mianownik (`denominator`) | 9/9 |
| 3 | recenzentki wymagane (`reviewers_required`) | soczewka1 a1 b1 d1; soczewka2 a2 c1 e1; soczewka3 b2 c2 e2 |
| 3 | recenzentki wykonane (`reviewers_executed`) | samokontrola pisarki w trzech soczewkach, niezależność brak, głębokość 2 nie może spawnować |
| 3 | werdykty per atak (`per_attack`) | a1: PASS, cytat samokontroli: Ten artykul nie dowodzi metody; runda bramki 22 oczekujaca; a2: PASS, cytat samokontroli: C6 zabijane przez pokazanie, ze harness egzekwowal norme i zatrzymal skill oparty tylko na slowach kluczowych; C11 zabijane przez reklasyfikacje, spis ograniczajacy tylko czestosc; b1: PASS, cytat samokontroli: activation wobec generic specificity +0.48, przedzial 95 procent [+0.08, +0.90], Holm 0.179, jednostka wnioskowania 24 briefy; b2: PASS, cytat samokontroli: tekst glowny przeczytany w calosci przy Basil, Xiao, mimeo, Qiu i Gill; zakres main text 18/18 wobec EN; c1: PASS, cytat samokontroli: Autorki: Paulina Janowska i Gniewka razem; depozyt, zgloszenie i publikacja pozostaja BLOCKED; sekretow brak w grep; c2: PASS, cytat samokontroli: celowa proba 12 stron, klasyfikacja obejmuje tylko 7 ofert albo stron otwartych w calosci, kontekst nie spis rynku; d1: PASS, cytat samokontroli: mianownik kosztu zamrozony na rundzie 15, 123 z 135, poza linia statusu nazywajaca oczekujaca runde; e1: PASS, cytat samokontroli: luki ledgera nazwane, zamrożenie planu rund 1 do 3 i 14 brak, lancuch linii 8, 10 i 12 zerwany, kompletnosc nie twierdzona; e2: PASS, cytat samokontroli: Artykul o research-first nie dowodzi research-first; ujawnienie zamrozone do rundy 15 poza linia statusu |
| 3 | werdykt (`verdict`) | BLOCKED |
| 3 | liczba PASS (`pass_count`) | 9 |
| 3 | liczba FAIL (`fail_count`) | 0 |
| 3 | dowód (`evidence`) | ataki treści 9/9 PASS w samokontroli pisarki; kanon wymaga co najmniej dwóch niezależnych recenzentek, które nie pisały artefaktu, żadna nie wykonała, więc bramka niezaliczona |
| 3 | dyspozycja (`disposition`) | rodzic spawnuje trzy subagentki soczewki tylko do odczytu, ze skillami, na ten dokładny hash i zamrożony plan; złożenie, zgłoszenie, publikacja BLOCKED; każdy FAIL znaczy naprawę, nowy hash, nowy plan i ponowny atak a-e w całości |
| 3 | uchylenie Pauliny (`waiver`) | null (brak) |
| 3 | czas werdyktu (`verdict_time`) | 2026-12-29T19:55:30+01:00 |
| 3 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | f5dc399cf87fc956605f2bccd8babd3ac411b5327bd918232ddf066425b36c53 |
| 3 | podstawa hasha poprzedniego wpisu (`prev_hash_basis`) | sha256 bajtów poprzedniej linii ledgera bez znaku nowej linii, null dla pierwszego wpisu |

## Wpis 4

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 4 | zdarzenie (`event`) | werdykt niezależny |
| 4 | runda (`round`) | 1 |
| 4 | artefakt (`artefact`) | manuscript-pl.md |
| 4 | sha256 artefaktu (`artefact_sha256`) | 3cd7d727d8ad4af2571910d6d3701c33f5d390c9dbff9ffa6da75489bfb470e8 |
| 4 | mianownik (`denominator`) | 9/9 |
| 4 | werdykty per atak (`per_attack`) | a1: PASS; a2: PASS; b1: PASS; b2: PASS; c1: PASS; c2: PASS; d1: PASS; e1: PASS; e2: FAIL rundy źródła EN przypisane artefaktowi PL |
| 4 | werdykt (`verdict`) | FAIL |
| 4 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 4 | uchylenie Pauliny (`waiver`) | null (brak) |
| 4 | czas (`time`) | 2026-12-29T20:01:49+01:00 |
| 4 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | 43b5cd3df066d4dae75b7537a15c2f7d841bda76f073085ede59f3eb94cca06e |

## Wpis 5

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 5 | zdarzenie (`event`) | zamrożenie planu |
| 5 | runda (`round`) | 2 |
| 5 | artefakt (`artefact`) | manuscript-pl.md |
| 5 | sha256 artefaktu (`artefact_sha256`) | 834d842e169a3f64c75d658acb6e02ab4b01036ed13adc1687536bb693e72f38 |
| 5 | plan (`plan`) | manuscript-pl-attack-plan-round2.md |
| 5 | sha256 planu (`plan_sha256`) | 89b73bb044783017e9ddcf4d3568f7d7a4be83cba5027491690fc48906772758 |
| 5 | czas zamrożenia planu (`plan_frozen_time`) | 2026-12-29T20:01:49+01:00 |
| 5 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 5 | sha256 ciała kanonu (`canon_body_sha256`) | e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96 |
| 5 | klasy (`classes`) | a; b; c; d; e |
| 5 | mianownik zaplanowany (`denominator_planned`) | 9 |
| 5 | uchylenie Pauliny (`waiver`) | null (brak) |
| 5 | czas (`time`) | 2026-12-29T20:01:49+01:00 |
| 5 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | 4e1c2bb0414c4fb3c04549843a8b1f1579dc5464f421693a635dd0465fe3b11e |

## Wpis 6

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 6 | zdarzenie (`event`) | werdykt niezależny |
| 6 | runda (`round`) | 2 |
| 6 | sha256 artefaktu (`artefact_sha256`) | 834d842e169a3f64c75d658acb6e02ab4b01036ed13adc1687536bb693e72f38 |
| 6 | mianownik (`denominator`) | 9/9 |
| 6 | werdykty per atak (`per_attack`) | a1: PASS; a2: PASS; b1: PASS; b2: PASS; c1: PASS; c2: PASS; d1: PASS; e1: PASS; e2: FAIL wyjątki noty tłumaczenia niekompletne |
| 6 | werdykt (`verdict`) | FAIL |
| 6 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 6 | uchylenie Pauliny (`waiver`) | null (brak) |
| 6 | czas (`time`) | 2026-12-29T20:24:55+01:00 |
| 6 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | 6175d8202c260ea8fb1d77f575858e362dbbad860b087f2845dc9b063db489b1 |

## Wpis 7

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 7 | zdarzenie (`event`) | zamrożenie planu |
| 7 | runda (`round`) | 3 |
| 7 | sha256 artefaktu (`artefact_sha256`) | ba197575ff6fb85b19c3c3fff36c59f316940de5fe1cd7f5a1595b40e919f178 |
| 7 | plan (`plan`) | manuscript-pl-attack-plan-round3.md |
| 7 | sha256 planu (`plan_sha256`) | d7b3938a081c34372131651d65bc082a13fa00f9128612f3b46cab22db5c9dac |
| 7 | czas zamrożenia planu (`plan_frozen_time`) | 2026-12-29T20:24:55+01:00 |
| 7 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 7 | klasy (`classes`) | a; b; c; d; e |
| 7 | mianownik zaplanowany (`denominator_planned`) | 9 |
| 7 | uchylenie Pauliny (`waiver`) | null (brak) |
| 7 | czas (`time`) | 2026-12-29T20:24:55+01:00 |
| 7 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | d469e8517cf860788e9ccbfdcbfab4d3854c36a85fed059ccfd4c20f5409decd |

## Wpis 8

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 8 | zdarzenie (`event`) | werdykt niezależny |
| 8 | runda (`round`) | 3 |
| 8 | artefakt (`artefact`) | manuscript-pl.md |
| 8 | sha256 artefaktu (`artefact_sha256`) | ba197575ff6fb85b19c3c3fff36c59f316940de5fe1cd7f5a1595b40e919f178 |
| 8 | plan (`plan`) | manuscript-pl-attack-plan-round3.md |
| 8 | sha256 planu (`plan_sha256`) | d7b3938a081c34372131651d65bc082a13fa00f9128612f3b46cab22db5c9dac |
| 8 | klasy (`classes`) | a; b; c; d; e |
| 8 | mianownik (`denominator`) | 9/9 |
| 8 | recenzentki (`reviewers`) | soczewka1 a1 b1 d1; soczewka2 a2 c1 e1; soczewka3 b2 c2 e2 |
| 8 | werdykty per atak (`per_attack`) | a1: PASS; a2: PASS; b1: PASS; b2: PASS; c1: PASS; c2: PASS; d1: PASS; e1: PASS; e2: PASS |
| 8 | werdykt (`verdict`) | PASS |
| 8 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 8 | sha256 ciała kanonu (`canon_body_sha256`) | e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96 |
| 8 | uchylenie Pauliny (`waiver`) | null (brak) |
| 8 | czas (`time`) | 2026-12-29T20:26:48+01:00 |
| 8 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | 67cd30cdffea0fb200119593fcc562ee5060a59dc92d8824d85ae0d374a0fb6a |

## Wpis 9

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 9 | zdarzenie (`event`) | korekta: kompletność BLOCKED |
| 9 | koryguje (`corrects`) | wpis werdyktu niezależnego rundy 3, linia ledgera 8 przed tą korektą, gołe PASS 9/9 per atak bez cytowanego dowodu, brak czasu zamrożenia planu we wpisie werdyktu |
| 9 | artefakt (`artefact`) | manuscript-pl.md |
| 9 | sha256 artefaktu (`artefact_sha256`) | ba197575ff6fb85b19c3c3fff36c59f316940de5fe1cd7f5a1595b40e919f178 |
| 9 | plan (`plan`) | manuscript-pl-attack-plan-round3.md |
| 9 | sha256 planu (`plan_sha256`) | d7b3938a081c34372131651d65bc082a13fa00f9128612f3b46cab22db5c9dac |
| 9 | czas zamrożenia planu (`plan_frozen_time`) | 2026-12-29T20:24:55+01:00 |
| 9 | źródło czasu zamrożenia planu (`plan_frozen_time_source`) | cytat z wpisu zamrożenia planu, linia 7, i z pliku planu: zamrożono 2026-12-29T20:24:55+01:00 Europe/Warsaw |
| 9 | definicje ataków (`attack_definitions`) | tłumaczenie cytatu planu rundy 3: ataki a1 a2 b1 b2 c1 c2 d1 e1 e2 według definicji rundy 1; plan rundy 1 w gate/ definiuje a1 tytuł streszczenie mianownik, a2 dowód ledgera i statusy falsyfikatorów C6 C11, b1 atrybucja pakietu primingu, b2 cytowania i zakres lektury w całości, c1 autorstwo BLOCKED sekrety, c2 mianownik rynku, d1 koszt proweniencja mianownik i wyjątek linii statusu, e1 ujawnione luki kompletności ledgera, e2 samoodniesienie rund do 15 i wyjątek linii statusu |
| 9 | cytowany dowód per atak (`per_attack_quoted_evidence`) | a1: PASS zapisany; cytowany dowód niedostępny w zapisie bramki, nazwany niedostępnym, niewymyślony; a2: PASS zapisany; cytowany dowód niedostępny w zapisie bramki, nazwany niedostępnym, niewymyślony; b1: PASS zapisany; cytowany dowód niedostępny w zapisie bramki, nazwany niedostępnym, niewymyślony; b2: PASS zapisany; cytowany dowód niedostępny w zapisie bramki, nazwany niedostępnym, niewymyślony; c1: PASS zapisany; cytowany dowód niedostępny w zapisie bramki, nazwany niedostępnym, niewymyślony; c2: PASS zapisany; cytowany dowód niedostępny w zapisie bramki, nazwany niedostępnym, niewymyślony; d1: PASS zapisany; cytowany dowód niedostępny w zapisie bramki, nazwany niedostępnym, niewymyślony; e1: PASS zapisany; cytowany dowód niedostępny w zapisie bramki, nazwany niedostępnym, niewymyślony; e2: PASS zapisany; cytowany dowód niedostępny w zapisie bramki, nazwany niedostępnym, niewymyślony |
| 9 | kompletność (`completeness`) | BLOCKED |
| 9 | mianownik cytowanego dowodu (`quoted_evidence_denominator`) | 0/9 |
| 9 | mianownik zapisanego werdyktu (`recorded_verdict_denominator`) | 9/9 |
| 9 | nota o recenzentkach (`reviewers_note`) | recenzentki zapisane tylko jako etykiety soczewek soczewka1 a1 b1 d1, soczewka2 a2 c1 e1, soczewka3 b2 c2 e2; żadnego raportu recenzentki z cytowanym dowodem nie ma w gate/ |
| 9 | podsumowanie polskie (`summary_pl`) | Wpis korygujacy po fakcie: werdykt rundy 3 ma gole PASS 9/9 bez cytowanego dowodu per atak, cytowany dowod 0/9, kompletnosc BLOCKED, czas zamrozenia planu 2026-12-29T20:24:55+01:00 z wpisu zamrożenie planu, historii nie przepisano. |
| 9 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 9 | sha256 ciała kanonu (`canon_body_sha256`) | e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96 |
| 9 | uchylenie Pauliny (`waiver`) | null (brak) |
| 9 | historia przepisana (`history_rewritten`) | nie |
| 9 | czas (`time`) | 2026-12-29T21:13:31+01:00 |
| 9 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | b2aeef276e0b023c5215599f17b54e7ebd819c96dceeeeffffaf112b9b862568 |
| 9 | podstawa hasha poprzedniego wpisu (`prev_hash_basis`) | sha256 bajtów poprzedniej linii ledgera bez znaku nowej linii |

## Wpis 10

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 10 | zdarzenie (`event`) | wpis bramki: samokontrola pisarki, BLOCKED |
| 10 | runda (`round`) | 4 |
| 10 | artefakt (`artefact`) | manuscript-pl.md |
| 10 | sha256 artefaktu (`artefact_sha256`) | 39bcb22643e95d5c1396392de306a7ba13bf9de0b41188d0ac852665ac9068af |
| 10 | plan (`plan`) | brak osobnego pliku planu w gate/; definicje ataków zamrożone w tym wpisie do niezależnego ponownego ataku |
| 10 | sha256 planu (`plan_sha256`) | 117648a83eee7663914a782071486d10e414907df54506e4921f7339b8de2399 |
| 10 | czas zamrożenia planu (`plan_frozen_time`) | 2026-12-29T21:22:02+01:00 |
| 10 | definicje ataków (`attack_definitions`) | a1 tytul CITATION streszczenie; a2 liczba antytez tabela statusu lektury; b1 zakres nazwy 104 15 89; b2 pelna polska tresc ledgerow linki krzyzowe; c1 autorstwo BLOCKED sekrety; c2 mianownik rynku; d1 koszt niezmierzony; e1 mapa gate README.pl.md opis 14; e2 samoodniesienie wczesniejsze hashe |
| 10 | klasy (`classes`) | a; b; c; d; e |
| 10 | mianownik (`denominator`) | sprawdzenia pisarki 9/9, recenzentki niezależne 0/9 |
| 10 | recenzentki (`reviewers`) | tylko samokontrola pisarki, niezależność brak |
| 10 | cytowany dowód per atak (`per_attack_quoted_evidence`) | a1: PASS, sprawdzenie pisarki; cytat: # Research-first: dowód przed twierdzeniem; CITATION title: Research-first: evidence before claims / Research-first: dowód przed twierdzeniem; a2: PASS, sprawdzenie pisarki; cytat: Status lektury, jedyna tabela dla tego manuskryptu:; ogony antytez policzone: 2 w manuscript-pl.md; b1: PASS, sprawdzenie pisarki; cytat: Dało 104 wyniki. Obejrzeliśmy 15 z tych wyników we wstępnej selekcji. Pozostałych 89 wyników nie obejrzeliśmy.; b2: PASS, sprawdzenie pisarki; cytat: Wersja angielska: `[manuscript.md](../paper/manuscript.md)`.; polskie pliki ledgerów niosą pełną polską treść każdego wpisu, polskie pliki badań linkują do par angielskich, angielskie plany ataku linkują do par polskich; c1: PASS, sprawdzenie pisarki; cytat: Złożenie w repozytorium, zgłoszenie i publikacja tej wersji są BLOCKED.; c2: PASS, sprawdzenie pisarki; cytat: Zbadaliśmy celową próbę. Częstość rynkowa zostaje nieoszacowana.; d1: PASS, sprawdzenie pisarki; cytat: Koszt research-first jest niezmierzony dla tego artykułu.; e1: PASS, sprawdzenie pisarki; cytat: gate/: 2 indeksy (README.md, README.pl.md), 6 oryginałów angielskich, 6 plików polskich z -pl.md \| 14; e2: PASS, sprawdzenie pisarki; cytat: Wcześniejsze werdykty bramki dotyczyły wcześniejszych hashów. Nie obejmują tego tekstu. |
| 10 | werdykt (`verdict`) | BLOCKED |
| 10 | dyspozycja (`disposition`) | tylko samokontrola pisarki; kanon wymaga co najmniej dwóch niezależnych recenzentek, które nie pisały artefaktu, żadna nie wykonała ataku na ten hash, więc bramka niezaliczona; złożenie, zgłoszenie i publikacja pozostają BLOCKED do niezależnego ponownego ataku na ten hash i zgody Pauliny na dokładny tekst i zakres |
| 10 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 10 | sha256 ciała kanonu (`canon_body_sha256`) | e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96 |
| 10 | czas werdyktu (`verdict_time`) | 2026-12-29T21:22:02+01:00 |
| 10 | uchylenie Pauliny (`waiver`) | null (brak) |
| 10 | podsumowanie polskie (`summary_pl`) | Wpis bramki po naprawie finalnej: samokontrola pisarki 9/9 z cytowanym dowodem per atak dla obecnego hasha, recenzentki niezalezne 0/9, werdykt BLOCKED, zlozenie zgloszenie i publikacja wstrzymane. |
| 10 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | 2119807c6b0b7dbcd4f68354b2c3a73ccd0d795a345409061463e941e76971fe |
| 10 | podstawa hasha poprzedniego wpisu (`prev_hash_basis`) | sha256 bajtów poprzedniej linii ledgera bez znaku nowej linii |

## Wpis 11

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 11 | zdarzenie (`event`) | wpis bramki: samokontrola pisarki, BLOCKED |
| 11 | runda (`round`) | 5 |
| 11 | artefakt (`artefact`) | manuscript-pl.md |
| 11 | sha256 artefaktu (`artefact_sha256`) | 190080c09e39fdc34ac2bf646bdeb2b3cb8e6c647f54ad99e5e462e995203332 |
| 11 | plan (`plan`) | brak osobnego pliku planu w gate/; definicje ataków zamrożone w tym wpisie do niezależnego ponownego ataku |
| 11 | sha256 planu (`plan_sha256`) | 117648a83eee7663914a782071486d10e414907df54506e4921f7339b8de2399 |
| 11 | czas zamrożenia planu (`plan_frozen_time`) | 2026-12-29T21:23:39+01:00 |
| 11 | definicje ataków (`attack_definitions`) | a1 tytul CITATION streszczenie; a2 liczba antytez tabela statusu lektury; b1 zakres nazwy 104 15 89; b2 pelna polska tresc ledgerow linki krzyzowe; c1 autorstwo BLOCKED sekrety; c2 mianownik rynku; d1 koszt niezmierzony; e1 mapa gate README.pl.md opis 14; e2 samoodniesienie wczesniejsze hashe |
| 11 | klasy (`classes`) | a; b; c; d; e |
| 11 | mianownik (`denominator`) | sprawdzenia pisarki 9/9, recenzentki niezależne 0/9 |
| 11 | recenzentki (`reviewers`) | tylko samokontrola pisarki, niezależność brak |
| 11 | cytowany dowód per atak (`per_attack_quoted_evidence`) | a1: PASS, sprawdzenie pisarki; cytat: # Research-first: dowód przed twierdzeniem; CITATION title: Research-first: evidence before claims / Research-first: dowód przed twierdzeniem; a2: PASS, sprawdzenie pisarki; cytat: Status lektury, jedyna tabela dla tego manuskryptu:; ogony antytez policzone: 2 w manuscript-pl.md; b1: PASS, sprawdzenie pisarki; cytat: Dało 104 wyniki. Obejrzeliśmy 15 z tych wyników we wstępnej selekcji. Pozostałych 89 wyników nie obejrzeliśmy.; b2: PASS, sprawdzenie pisarki; cytat: Wersja angielska: `[manuscript.md](../paper/manuscript.md)`.; polskie pliki ledgerów niosą pełną polską treść każdego wpisu, polskie pliki badań linkują do par angielskich, angielskie plany ataku linkują do par polskich; c1: PASS, sprawdzenie pisarki; cytat: Złożenie w repozytorium, zgłoszenie i publikacja tej wersji są BLOCKED.; c2: PASS, sprawdzenie pisarki; cytat: Zbadaliśmy celową próbę. Częstość rynkowa zostaje nieoszacowana.; d1: PASS, sprawdzenie pisarki; cytat: Koszt research-first jest niezmierzony dla tego artykułu.; e1: PASS, sprawdzenie pisarki; cytat: gate/: 2 indeksy (README.md, README.pl.md), 6 oryginałów angielskich, 6 plików polskich z -pl.md \| 14; e2: PASS, sprawdzenie pisarki; cytat: Wcześniejsze werdykty bramki dotyczyły wcześniejszych hashów. Nie obejmują tego tekstu. |
| 11 | werdykt (`verdict`) | BLOCKED |
| 11 | dyspozycja (`disposition`) | tylko samokontrola pisarki; kanon wymaga co najmniej dwóch niezależnych recenzentek, które nie pisały artefaktu, żadna nie wykonała ataku na ten hash, więc bramka niezaliczona; złożenie, zgłoszenie i publikacja pozostają BLOCKED do niezależnego ponownego ataku na ten hash i zgody Pauliny na dokładny tekst i zakres |
| 11 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 11 | sha256 ciała kanonu (`canon_body_sha256`) | e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96 |
| 11 | czas werdyktu (`verdict_time`) | 2026-12-29T21:23:39+01:00 |
| 11 | uchylenie Pauliny (`waiver`) | null (brak) |
| 11 | podsumowanie polskie (`summary_pl`) | Wpis bramki po naprawie finalnej: samokontrola pisarki 9/9 z cytowanym dowodem per atak dla obecnego hasha, recenzentki niezalezne 0/9, werdykt BLOCKED, zlozenie zgloszenie i publikacja wstrzymane. |
| 11 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | 995789b0ffb7c844d318942835f7ef0ee72d518ff0498acbf792ae92efafe2e3 |
| 11 | podstawa hasha poprzedniego wpisu (`prev_hash_basis`) | sha256 bajtów poprzedniej linii ledgera bez znaku nowej linii |
| 11 | koryguje (`corrects`) | wpis samokontroli pisarki rundy 4 o hashu 39bcb22643e95d5c1396392de306a7ba13bf9de0b41188d0ac852665ac9068af zastąpiony po naprawie jednego zdania usuwającej ogon trzeciej antytezy; obecny hash w tym wpisie |


## Wpis 12

| Linia JSONL | Pole | Treść polska z dowodem |
|---:|---|---|
| 12 | zdarzenie (`event`) | wpis bramki: samokontrola pisarki, BLOCKED |
| 12 | runda (`round`) | 6 |
| 12 | artefakt (`artefact`) | manuscript-pl.md |
| 12 | sha256 artefaktu (`artefact_sha256`) | dba10489ac33036a1490ecb8059aad673cb61ec04cc505017b4ab039bfeead64 |
| 12 | plan (`plan`) | brak osobnego pliku planu w gate/; definicje ataków zamrożone w tym wpisie do niezależnego ponownego ataku; plan_sha256 to sha256 ciągu attack_definitions w tym wpisie |
| 12 | sha256 planu (`plan_sha256`) | aa24184c490600bf28501f5a3c038bae7f8c21b56bc2ba187fe803db64da55f0 |
| 12 | czas zamrożenia planu (`plan_frozen_time`) | 2026-12-29T21:29:50+01:00 |
| 12 | definicje ataków (`attack_definitions`) | a1 tytul status; a2 luki lektury 12 2 3 suma 19; b1 zakres nazwy 104 15 89; b2 link pary angielskiej; c1 BLOCKED do PASS i zgody; c2 rynek 5 platnych z 7 sklasyfikowanych, co najmniej 6 z 12; d1 koszt niezmierzony C9; e1 mapa gate 14; e2 wczesniejsze hashe |
| 12 | klasy (`classes`) | a; b; c; d; e |
| 12 | mianownik (`denominator`) | sprawdzenia pisarki 9/9, recenzentki niezależne 0/9 |
| 12 | recenzentki (`reviewers`) | tylko samokontrola pisarki, niezależność brak |
| 12 | cytowany dowód per atak (`per_attack_quoted_evidence`) | a1: PASS, sprawdzenie pisarki; cytat dosłowny: # Research-first: dowód przed twierdzeniem; a2: PASS, sprawdzenie pisarki; cytat dosłowny: \| Szerszy wybrany zbiór, luki \| Luki w dodatku albo suplemencie dla 12, częściowa bibliografia dla 2, figury jako podpisy dla 3 \|; b1: PASS, sprawdzenie pisarki; cytat dosłowny: 104 wyniki, z których obejrzeliśmy 15 we wstępnej selekcji; b2: PASS, sprawdzenie pisarki; cytat dosłowny: Wersja angielska: `[manuscript.md](../paper/manuscript.md)`.; c1: PASS, sprawdzenie pisarki; cytat dosłowny: Status: BLOCKED. Ta wersja robocza nie ma PASS bramki dla dokładnego; c2: PASS, sprawdzenie pisarki; cytat dosłowny: istnieją w tej próbie, przy ofertach płatnych co najmniej 6 z 12 stron; d1: PASS, sprawdzenie pisarki; cytat dosłowny: Koszt research-first jest niezmierzony dla tego artykułu, a rozliczenie; e1: PASS, sprawdzenie pisarki; cytat dosłowny: \| `gate/`: 2 indeksy (`README.md`, `README.pl.md`), 6 oryginałów angielskich, 6 plików polskich z `-pl.md` \| 14 \| oryginał EN, para PL \|; e2: PASS, sprawdzenie pisarki; cytat dosłowny: bramki dotyczyły wcześniejszych hashów, nie brzmienia poniżej. |
| 12 | werdykt (`verdict`) | BLOCKED |
| 12 | dyspozycja (`disposition`) | tylko samokontrola pisarki; kanon wymaga co najmniej dwóch niezależnych recenzentek, które nie pisały artefaktu, żadna nie wykonała ataku na ten hash, więc bramka niezaliczona; złożenie, zgłoszenie i publikacja pozostają BLOCKED do niezależnego ponownego ataku na ten hash i zgody Pauliny na dokładny tekst i zakres |
| 12 | kanon (`canon`) | bramka-redteam 1.2.0 |
| 12 | sha256 ciała kanonu (`canon_body_sha256`) | e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96 |
| 12 | czas werdyktu (`verdict_time`) | 2026-12-29T21:29:50+01:00 |
| 12 | uchylenie Pauliny (`waiver`) | null (brak) |
| 12 | podsumowanie polskie (`summary_pl`) | Wpis korygujacy samokontrole pisarki: cytaty doslowne 9/9 dla obecnego hasha, recenzentki niezalezne 0/9, werdykt BLOCKED do PASS i zgody Pauliny. |
| 12 | koryguje (`corrects`) | wpis samokontroli pisarki rundy 5: cytaty b1 c1 c2 e2 były parafrazami, nie cytatami dosłownymi, a hash artefaktu zastąpiła naprawa; ten wpis zastępuje tamtą samokontrolę cytatami dosłownymi na obecnym hashu, historii nie przepisano |
| 12 | sha256 poprzedniego wpisu (`prev_entry_sha256`) | 213328d3a7f123ad2f93ef3cb0a3b26544664364e48e722485c53d47d4a52f86 |
| 12 | podstawa hasha poprzedniego wpisu (`prev_hash_basis`) | sha256 bajtów poprzedniej linii ledgera bez znaku nowej linii |

---

[Powrót do indeksu bramki](README.pl.md)


## Wpis 13, korekta append-only 2026-12-30

Ten dodatek dopisano na końcu pliku 2026-12-30. Historii powyżej
nie przepisano i starych werdyktów nie zmieniono. Hash pliku
źródłowego na górze tej strony jest hashem sprzed tej korekty:
`9c8f00450526cf1e27d0c2de08ff6787748ac5e4d0840a031f629e93f6c3ca35`. Po dopisaniu wpisu 13 hash JSONL to
`db642beacfd71456e95db0fa5f858e634faf60c0575538de37267b391caec5ad`. Przy rozjeździe wygrywa JSONL.
Kompletność: BLOCKED. W tym wpisie nie twierdzimy PASS.

| Linia JSONL | Pole | Treść |
|---:|---|---|
| 13 | `type` | correction_inventory_append_only |
| 13 | `recorded_at` | 2026-12-30T15:20:05+01:00 |
| 13 | `correction_date` | 2026-12-30 |
| 13 | `tranche` | A, five-hour research-first mission 2026-12-30 15:17-20:17 CET, gate registers only |
| 13 | `artefact` | manuscript-pl.md |
| 13 | `completeness` | BLOCKED |
| 13 | `verdict_claim` | none; no PASS claimed in this entry |
| 13 | `old_verdicts_changed` | 0 |
| 13 | `history_rewritten` | false |
| 13 | `inventory_scope` | gate/ files only; manuscripts, the main README, q0-experiment and scorer-v2 were not edited in this tranche and artefact currency was not checked here |
| 13 | `quoted_evidence_definition` | a per-attack value contains a quote with quoted text; quote unavailable and quoted evidence unavailable count as 0; a summary without quoted text counts as 0 |
| 13 | `inventory_before_this_entry` | {"entries_before_this_entry": "12", "verdict_entries_before_this_entry": "7/12", "verdict_counts_before_this_entry": "BLOCKED 4, FAIL 2, PASS 1, no verdict field 5", "plan_files_in_gate_english_originals": "2: manuscript-pl-attack-plan-round1.md, manuscript-pl-attack-plan-round3.md", "plan_files_in_gate_polish_pairs": "2: manuscript-pl-attack-plan-round1-pl.md, manuscript-pl-attack-plan-round3-pl.md", "rounds_named_in_ledger": "1-6, entry 1 is an authorship decision", "plan_sha256": "9/12 entries, 5/7 verdict entries, 5 distinct values", "quoted_evidence_in_verdict_entries": "36/63 attacks by quote form, full 9/9 in 4/7 verdict entries (3, 10, 11, 12, all writer self-checks), 0/9 in 3/7 verdict entries (4, 6, 8); entries 10 and 11 had paraphrases corrected by entry 12, so quote form is not verbatim proof", "last_recorded_pass": "entry 8, round 3, quoted evidence 0/9", "independent_labelled_verdicts": "entries 4, 6, 8, quoted evidence 0/9 in each", "field_coverage_verdict_entries": "plan 5/7, plan_sha256 5/7, plan_frozen_time 4/7, classes 5/7, denominator 7/7, reviewers 4/7, per_attack 4/7, per_attack_quoted_evidence 3/7, disposition 4/7, canon 7/7, canon_body_sha256 5/7, waiver 7/7, prev_entry_sha256 7/7, entry_sha256 0/7", "hash_chain": "prev_entry_sha256 present 12/12 with explicit null in entry 1, links 11/11 to sha256 of the previous line without newline; prev_hash_basis present 7/12, missing in entries 4-8; entry_sha256 present 0/12 before this entry", "independent_reviewers": "reviewers field in 4/7 verdict entries, writer self-check verdicts 4/7 (entries 3, 10, 11, 12), independent reviewers 0/9 attacks in entries 10, 11, 12 and entry 3 reviewers_executed says writer self-check, not independent; attestation 0/12 entries, session identifiers 0/12"} |
| 13 | `gaps_still_true` | ["recorded PASS entry 8 round 3 quoted evidence 0/9, still true", "round 2 plan file is not in gate/, rounds 4-6 self-checks have no separate plan file in gate/, 0/3", "completeness BLOCKED, no register completeness claimed", "independent reviewers executed 0/9 attacks in each of entries 10, 11, 12"] |
| 13 | `disposition` | completeness stays BLOCKED; a future PASS needs a frozen plan in gate/, at least two independent reviewers, quoted evidence 9/9 on the exact artefact hash, and Paulina approval where the canon requires it |
| 13 | `canon_reference` | bramka-redteam 1.2.0 |
| 13 | `canon_body_sha256` | e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96 |
| 13 | `waiver` | null |
| 13 | `annex` | null |
| 13 | `summary_pl` | Korekta append-only 2026-12-30: inwentaryzacja mianownikow rejestru polskiego, PASS wpis 8 runda 3 cytowany dowod 0/9, kompletnosc BLOCKED, stare werdykty bez zmian, PASS w tym wpisie nie twierdzony. |
| 13 | `prev_entry_sha256` | e66f332c5a81e4f6f9f879112341827d039f1e26ae1ba751015362d9c3bf7f86 |
| 13 | `prev_hash_basis` | sha256 of previous ledger line bytes without newline |
| 13 | `entry_hash_basis` | sha256 of canonical JSON of the other fields with sorted keys, ensure_ascii false, default separators |
| 13 | `entry_sha256` | 6b5cb31c39fac54ff5579d6944a8fe30a98fe18dd1ed4285a9f39f2660950995 |
