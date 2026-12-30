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
  polskiego mówi o cytatach dosłownych 9/9 dla obecnego hasha.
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
  nienazwana w liniach 2 do 7, nazwana w linii 8 i zmieniona
  w linii 9. Podsumowanie liczące jedną rundę angielską bez
  pliku planu zaniża listę: planów rund 1 do 21 nie ma,
  a rundy 23 i 24 nie mają osobnego pliku planu. Historii
  JSONL nie przepisano.
- Nota korekty 2026-12-29, tłumaczenie wartości: wartości pól
  niecytatowych przetłumaczono w tej stronie na polski, w tym
  wpis 12 w całości poza cytatami z artefaktów i pole koryguje
  wpisu 11. Cytaty zostają w języku artefaktu i są oznaczone
  jako cytat. Przy rozjeździe wygrywa JSONL.
- Wpisy 10, 11 i 12 to samokontrole pisarki rund 4, 5 i 6,
  recenzentki niezależne 0/9, werdykt BLOCKED. Nie są PASS
  obecnego manuskryptu polskiego. Osobnego pliku planu nie ma,
  definicje ataków zamrożono w samym wpisie werdyktu, o tym
  samym czasie co werdykt, nota korekty 2026-12-29. Podstawa
  łańcucha hashów jest nienazwana w liniach 4 do 8. Cytaty
  wpisu 12 dotyczą wersji na hashu dba10489, zastąpionym
  naprawą, 8/9 z manuskryptu i 1/9 z README.pl.md, 5/9 nadal
  dosłownie w obecnych plikach przy przeliczeniu 2026-12-29.
- Przeliczenie dokładne 2026-12-30 na obecnych plikach pakietu,
  manuskrypcie polskim i README.pl.md, daje 3/9 cytatów wpisu 12
  nadal dosłownie, cytaty a1, b1, c1, c2, d1 i e2 nieobecne
  dosłownie. Zapis 5/9 wyżej jest stanem przeliczenia
  2026-12-29, nie stanem bieżącym. Historii JSONL nie
  przepisano.
- Łańcuch hashów przelicza się bez rozjazdu w podstawie sha256
  poprzedniej linii bez końca linii, tam gdzie pole występuje.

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
| 10 | cytowany dowód per atak (`per_attack_quoted_evidence`) | a1: PASS, sprawdzenie pisarki; cytat: # Research-first: dowód przed twierdzeniem; CITATION title: Research-first: evidence before claims / Research-first: dowód przed twierdzeniem; a2: PASS, sprawdzenie pisarki; cytat: Status lektury, jedyna tabela dla tego manuskryptu:; ogony antytez policzone: 2 w manuscript-pl.md; b1: PASS, sprawdzenie pisarki; cytat: Dało 104 wyniki. Obejrzeliśmy 15 z tych wyników we wstępnej selekcji. Pozostałych 89 wyników nie obejrzeliśmy.; b2: PASS, sprawdzenie pisarki; cytat: Wersja angielska: [manuscript.md](../paper/manuscript.md).; polskie pliki ledgerów niosą pełną polską treść każdego wpisu, polskie pliki badań linkują do par angielskich, angielskie plany ataku linkują do par polskich; c1: PASS, sprawdzenie pisarki; cytat: Złożenie w repozytorium, zgłoszenie i publikacja tej wersji są BLOCKED.; c2: PASS, sprawdzenie pisarki; cytat: Zbadaliśmy celową próbę. Częstość rynkowa zostaje nieoszacowana.; d1: PASS, sprawdzenie pisarki; cytat: Koszt research-first jest niezmierzony dla tego artykułu.; e1: PASS, sprawdzenie pisarki; cytat: gate/: 2 indeksy (README.md, README.pl.md), 6 oryginałów angielskich, 6 plików polskich z -pl.md \| 14; e2: PASS, sprawdzenie pisarki; cytat: Wcześniejsze werdykty bramki dotyczyły wcześniejszych hashów. Nie obejmują tego tekstu. |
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
| 11 | cytowany dowód per atak (`per_attack_quoted_evidence`) | a1: PASS, sprawdzenie pisarki; cytat: # Research-first: dowód przed twierdzeniem; CITATION title: Research-first: evidence before claims / Research-first: dowód przed twierdzeniem; a2: PASS, sprawdzenie pisarki; cytat: Status lektury, jedyna tabela dla tego manuskryptu:; ogony antytez policzone: 2 w manuscript-pl.md; b1: PASS, sprawdzenie pisarki; cytat: Dało 104 wyniki. Obejrzeliśmy 15 z tych wyników we wstępnej selekcji. Pozostałych 89 wyników nie obejrzeliśmy.; b2: PASS, sprawdzenie pisarki; cytat: Wersja angielska: [manuscript.md](../paper/manuscript.md).; polskie pliki ledgerów niosą pełną polską treść każdego wpisu, polskie pliki badań linkują do par angielskich, angielskie plany ataku linkują do par polskich; c1: PASS, sprawdzenie pisarki; cytat: Złożenie w repozytorium, zgłoszenie i publikacja tej wersji są BLOCKED.; c2: PASS, sprawdzenie pisarki; cytat: Zbadaliśmy celową próbę. Częstość rynkowa zostaje nieoszacowana.; d1: PASS, sprawdzenie pisarki; cytat: Koszt research-first jest niezmierzony dla tego artykułu.; e1: PASS, sprawdzenie pisarki; cytat: gate/: 2 indeksy (README.md, README.pl.md), 6 oryginałów angielskich, 6 plików polskich z -pl.md \| 14; e2: PASS, sprawdzenie pisarki; cytat: Wcześniejsze werdykty bramki dotyczyły wcześniejszych hashów. Nie obejmują tego tekstu. |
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
