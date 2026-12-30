# Gate record / Zapis bramki

**Article authors: Paulina Janowska and Gniewka, together. /
Autorki artykułu: Paulina Janowska i Gniewka, razem.**

AI disclosure: Gniewka is an AI agent and a co-author of the
article. Her involvement covers this record too, and no cited
decision extends joint authorship to every record below.
Ujawnienie AI: Gniewka jest agentką AI i współautorką artykułu.
Jej udział obejmuje też ten zapis, a żadna cytowana decyzja nie
rozszerza wspólnego autorstwa na każdy zapis poniżej.

[English README](../README.md) · [Polskie README](../README.pl.md) ·
[Paper / Artykuł](../paper/README.md) ·
[Research record / Zapis badań](../research/README.md) ·
[Polish gate index / Polski indeks bramki](README.pl.md)

## English

This index lists 6 English originals and their 6 Polish pairs.
Polish plan pairs add `-pl.md` to the original name.
Polish ledger pairs replace `.jsonl` with `-pl.md`. With the two
indexes, `README.md` and [`README.pl.md`](README.pl.md), the
directory has 14 files.

The 3 attack plans have Polish translations marked as translations,
each with the sha256 of its English source in the file header.
The 3 ledgers keep English keys in JSONL, which is the machine
record. Their Polish pairs carry every field of every ledger
entry, in the same order, with Polish field names and the source
file sha256. They are not summaries. Quoted evidence stays in
the language of the artefact it quotes, and this index claims
no more Polish coverage than that. If a Polish pair and its
JSONL disagree, the JSONL wins.

None of the three ledgers retains quoted evidence for every attack: the
count is 0/9 in each final round, so each recorded PASS 9/9 is stronger
than the evidence kept here, and this index does not upgrade it. Each
final recorded PASS has bare per-attack verdicts: 0/9 quoted in the
English manuscript ledger, round 22, 0/9 in the Polish manuscript
ledger, round 3, and 0/9 in the outline ledger, round 7, which has no
per-attack field at all. Corrective entries appended on 2026-12-29 name
this gap per attack. History was not rewritten and no quote was
invented. Verdicts recorded as BLOCKED in the tables below stay as
recorded, because rewriting them would falsify the record; the sentences
above are what they mean in plain words.

The known ledger gaps, in one place. Plans for rounds 1 to 21
are not in this package, and the round 22 plan points to attack
definitions in a round 17 plan that is not in this directory.
The outline plan file is also absent, with only its sha256 in
the ledger. The Polish manuscript ledger lacks a round 2 plan.
Early manuscript rounds lack frozen-plan entries. Verdict
entries for rounds 1 to 7 lack required fields, with bare
verdicts in the Polish rounds 1 and 2 among them. Corrective
verdicts for rounds 14 to 21 were written after the fact. They
lack per-attack fields in the verdict entry. Plan entries for
rounds 15 to 22 carry no entry recording time, only the plan
freeze time. The self-check plans were frozen in the same entry
and at the same time as their verdicts. The English hash chain
is absent through line 12. It verifies from line 13 onward under
the basis named there, and the Polish chain basis is unnamed in
lines 4 to 8 of its ledger. All 7 outline verdicts carry one
collective recording time. They lack disposition and waiver
fields. The corrective entries name these gaps per ledger, and
the manuscript Appendix A summarises them. Correction note
2026-12-29: completeness of the corrective verdicts for
rounds 14 to 21 is BLOCKED 8/8. The self-checks with no
separate plan file are English lines 43 and 44, rounds 23
and 24, and Polish lines 10, 11 and 12, rounds 4, 5 and 6,
with attack definitions frozen in the verdict entry itself.
The outline collective record time is
2026-12-29T16:22:46+01:00, and those verdicts also lack a
per-attack field. A summary counting one English round
without a plan file undercounts this list: rounds 1 to 21
plans are absent and rounds 23 and 24 have no separate
plan file.
Correction note 2026-12-29, round 4, completing this list
against the ledger fields themselves. In the English
manuscript ledger the canon body hash field is absent in
18 entries, lines 1 to 12 and 29, 31, 33, 35, 37 and 39,
so also in the corrective verdicts of rounds 16 to 21.
Disposition is absent in the verdict entries at lines 1,
2, 3 and 5 and in every corrective verdict of rounds 14
to 21, lines 26, 27, 29, 31, 33, 35, 37 and 39, and
reviewers are absent in those same corrective verdicts.
The earlier wording naming only missing per-attack fields
for rounds 14 to 21 undercounts them. In the outline
ledger, lines 2 to 7 link by a previous-entry hash equal
to the previous entry's own entry hash with no basis named
in those entries. Line 8 names that basis, and line 9
changes the basis to the sha256 of the previous ledger
line bytes without newline, so the outline chain basis is
unnamed in lines 2 to 7 and changes at line 9. With these
additions the list above is the known-gaps list; a summary
in Appendix A counting one English round without a plan
file, or naming only per-attack gaps for rounds 14 to 21,
is superseded by this list and does not govern.

Historical verdicts cover the exact hashes recorded in the ledgers.
Reviewers are counted as one line of evidence, because the package
record carries no roster of reviewers with model identifiers, so
their agreement is treated as independence of transcript rather than
independence of model, as a caution rather than a recorded fact
about their composition. Whether reviews contributed by Hermes, a
separately running agent instance whose research contribution
the record cites as a session on a free runtime model rather
than the different configured model, with provider and model
names removed from this package surface, sit inside the gate
record is likewise unresolved here.

| English original | Polish pair | What it is |
|---|---|---|
| [`manuscript-attack-plan-round22.md`](manuscript-attack-plan-round22.md) | [`manuscript-attack-plan-round22-pl.md`](manuscript-attack-plan-round22-pl.md) | Frozen attack plan, English manuscript, round 22, Polish translation with source hash |
| [`manuscript-gate-ledger.jsonl`](manuscript-gate-ledger.jsonl) | [`manuscript-gate-ledger-pl.md`](manuscript-gate-ledger-pl.md) | Gate ledger, English manuscript, 44 entries, recorded PASS 9/9 round 22 on hash `edb0c6b1`, quoted evidence 0/9, completeness BLOCKED. Correction at line 42. Authors' self-checks at lines 43 and 44, line 44 correcting paraphrased quotes in line 43 with verbatim quotes for the version then current on hash `e67147e7`, superseded by repair, 8 of 9 from the manuscript and 1 of 9 from the README, 5 of 9 still verbatim in the current manuscript or README at the 2026-12-29 recount, quotes b1, c1, c2 and e2 absent verbatim there, index correction 2026-12-30; exact substring recount 2026-12-30 on the current package manuscript and README gives 4 of 9, quotes b1, c1, c2, d1 and e2 absent verbatim. Independent reviewers 0/9. Verdict BLOCKED |
| [`manuscript-pl-attack-plan-round1.md`](manuscript-pl-attack-plan-round1.md) | [`manuscript-pl-attack-plan-round1-pl.md`](manuscript-pl-attack-plan-round1-pl.md) | Frozen attack plan, Polish manuscript, round 1, ledger entries include an authors' self-check with verdict BLOCKED quoting 9 attacks and a later verdict FAIL, Polish translation with source hash |
| [`manuscript-pl-attack-plan-round3.md`](manuscript-pl-attack-plan-round3.md) | [`manuscript-pl-attack-plan-round3-pl.md`](manuscript-pl-attack-plan-round3-pl.md) | Frozen attack plan, Polish manuscript, round 3, Polish translation with source hash |
| [`manuscript-pl-gate-ledger.jsonl`](manuscript-pl-gate-ledger.jsonl) | [`manuscript-pl-gate-ledger-pl.md`](manuscript-pl-gate-ledger-pl.md) | Gate ledger, Polish manuscript, 12 entries, recorded PASS 9/9 round 3 on hash `ba197575`, quoted evidence 0/9, completeness BLOCKED. Correction at line 9. Authors' self-checks at lines 10, 11 and 12, line 12 correcting paraphrased quotes in line 11 with verbatim quotes for the version then current on hash `dba10489`, superseded by repair, 8 of 9 from the manuscript and 1 of 9 from the README, 5 of 9 still verbatim in the current Polish manuscript or README.pl.md at the 2026-12-29 recount; exact substring recount 2026-12-30 on the current package Polish manuscript and README.pl.md gives 3 of 9, quotes a1, b1, c1, c2, d1 and e2 absent verbatim. Independent reviewers 0/9. Verdict BLOCKED |
| [`outline-gate-ledger.jsonl`](outline-gate-ledger.jsonl) | [`outline-gate-ledger-pl.md`](outline-gate-ledger-pl.md) | Gate ledger, outline, 9 entries, recorded PASS 9/9 round 7 on hash `178bbb46`, quoted evidence 0/9, completeness BLOCKED, corrections at lines 8 and 9, current outline hash changed by cross-link header |

Note: plan files carry an added Polish-version link line. Their frozen hashes in the ledgers were computed without that line.

## Polski

Ten indeks wymienia 6 oryginałów angielskich i ich 6 par polskich.
Polskie pary planów dokładają `-pl.md` do nazwy oryginału.
Polskie pary rejestrów zamieniają `.jsonl` na `-pl.md`. Z dwoma
indeksami, `README.md` i [`README.pl.md`](README.pl.md), katalog
ma 14 plików.

3 plany ataku mają polskie tłumaczenia oznaczone jako tłumaczenie,
każde z sha256 źródła angielskiego w nagłówku pliku. 3 rejestry
mają angielskie klucze w JSONL, który jest zapisem maszynowym.
Ich pary polskie niosą każde pole każdego wpisu rejestru, w tej
samej kolejności, z polskimi nazwami pól i sha256 pliku
źródłowego. To nie są streszczenia. Cytowany dowód zostaje
w języku artefaktu, który cytuje, a ten indeks nie twierdzi
szerszego pokrycia polszczyzną niż to. Przy rozjeździe pary
polskiej z JSONL wygrywa JSONL.

Żaden z trzech rejestrów nie zachowuje cytowanego dowodu dla każdego
ataku: liczba to 0/9 w każdej rundzie finalnej, więc każdy zapisany PASS
9/9 jest mocniejszy niż dowód zachowany tutaj, a ten indeks go nie
podnosi. Każdy finalny zapisany PASS ma gołe werdykty per atak: cytowane
0/9 w rejestrze manuskryptu angielskiego, runda 22, 0/9 w rejestrze
manuskryptu polskiego, runda 3, i 0/9 w rejestrze konspektu, runda 7,
który nie ma w ogóle pola per atak. Wpisy korygujące dopisane 2026-12-29
nazywają tę lukę per atak. Historii nie przepisano i nie wymyślono
żadnego cytatu. Werdykty zapisane jako BLOCKED w tabelach poniżej
zostają tak, jak je zapisano, bo ich przepisanie fałszowałoby zapis;
zdania powyżej mówią po ludzku, co znaczą.

Znane luki rejestrów, w jednym miejscu. Planów rund 1 do 21 nie
ma w tym pakiecie, a plan rundy 22 odsyła do definicji ataków
z planu rundy 17, którego nie ma w tym katalogu. Pliku planu
konspektu też nie ma, jest tylko jego sha256 w rejestrze.
Rejestr manuskryptu polskiego nie ma planu rundy 2. Wczesnym
rundom manuskryptów brakuje wpisów zamrożonego planu. Wpisom
werdyktów rund 1 do 7 brakuje wymaganych pól, w tym gołych
werdyktów w polskich rundach 1 i 2. Werdykty korygujące rund 14
do 21 napisano po fakcie. Brakuje im pól per atak we wpisie
werdyktu. Wpisy planów rund 15 do 22 nie mają czasu zapisu
wpisu, tylko czas zamrożenia planu. Plany samokontroli zamrożono
w tym samym wpisie i o tym samym czasie co ich werdykty.
Angielskiego łańcucha hashów brakuje do linii 12. Weryfikuje się
od linii 13 w podstawie tam nazwanej, a podstawa łańcucha
polskiego jest nienazwana w liniach 4 do 8 jego rejestru.
Wszystkie 7 werdyktów konspektu ma jeden zbiorczy czas zapisu.
Brakuje im pól dyspozycji i uchylenia. Wpisy korygujące nazywają
te luki per rejestr, a Aneks A manuskryptu je podsumowuje.
Nota korekty 2026-12-29: kompletność werdyktów korygujących
rund 14 do 21 jest BLOCKED 8/8. Samokontrole bez osobnego
pliku planu to linie angielskie 43 i 44, rundy 23 i 24, oraz
linie polskie 10, 11 i 12, rundy 4, 5 i 6, z definicjami
ataków zamrożonymi w samym wpisie werdyktu. Zbiorczy czas
zapisu konspektu to 2026-12-29T16:22:46+01:00, a tym
werdyktom brakuje też pola per atak. Podsumowanie liczące
jedną rundę angielską bez pliku planu zaniża to wyliczenie:
planów rund 1 do 21 nie ma, a rundy 23 i 24 nie mają
osobnego pliku planu.
Nota korekty 2026-12-29, runda 4, uzupełniająca tę listę
o same pola rejestrów. W rejestrze manuskryptu angielskiego
pola hasha ciała kanonu brakuje w 18 wpisach, liniach 1 do
12 oraz 29, 31, 33, 35, 37 i 39, więc także
w werdyktach korygujących rund 16 do 21. Dyspozycji
brakuje we wpisach werdyktów w liniach 1, 2, 3 i 5 oraz
w każdym werdykcie korygującym rund 14 do 21, liniach 26,
27, 29, 31, 33, 35, 37 i 39, a recenzentek brakuje
w tych samych werdyktach korygujących. Wcześniejsze
brzmienie nazywające przy rundach 14 do 21 tylko brak pól
per atak zaniża je. W rejestrze konspektu linie 2 do 7
łączą się hashem poprzedniego wpisu równym hashowi wpisu
poprzedniego, bez podstawy nazwanej w tych wpisach. Linia
8 tę podstawę nazywa, a linia 9 zmienia podstawę na
sha256 bajtów poprzedniej linii rejestru bez końca linii,
więc podstawa łańcucha konspektu jest nienazwana
w liniach 2 do 7 i zmienia się w linii 9. Z tymi
uzupełnieniami lista wyżej jest listą znanych luk;
podsumowanie w Aneksie A liczące jedną rundę angielską bez
pliku planu albo nazywające przy rundach 14 do 21 tylko
luki per atak jest zastąpione tą listą i nie rządzi.

Historyczne werdykty obejmują dokładne hashe zapisane w rejestrach.
Recenzentki liczymy jako jedną linię dowodu, bo zapis pakietu nie
zawiera spisu recenzentek z identyfikatorami modeli, więc ich
zgodność traktujemy jako niezależność transkryptu, a nie
niezależność modelu, jako ostrożność, a nie jako zapisany fakt
o ich składzie. Czy recenzje wniesione przez Hermesa, osobno
działającą instancję agentki, której wkład badawczy zapis
cytuje jako sesję na darmowym modelu runtime zamiast innego
modelu z konfiguracji, przy nazwach dostawców i modeli
usuniętych z powierzchni pakietu, znajdują się wewnątrz zapisu
bramki, tutaj też jest nierozstrzygnięte.

| Oryginał angielski | Para polska | Co to jest |
|---|---|---|
| [`manuscript-attack-plan-round22.md`](manuscript-attack-plan-round22.md) | [`manuscript-attack-plan-round22-pl.md`](manuscript-attack-plan-round22-pl.md) | Zamrożony plan ataku, manuskrypt angielski, runda 22, tłumaczenie polskie z hashem źródła |
| [`manuscript-gate-ledger.jsonl`](manuscript-gate-ledger.jsonl) | [`manuscript-gate-ledger-pl.md`](manuscript-gate-ledger-pl.md) | Rejestr bramki, manuskrypt angielski, 44 wpisy, zapisany PASS 9/9 runda 22 na hashu `edb0c6b1`, cytowany dowód 0/9, kompletność BLOCKED. Korekta w linii 42. Samokontrole autorek w liniach 43 i 44, linia 44 koryguje parafrazy cytatów z linii 43 cytatami dosłownymi dla ówczesnej wersji na hashu `e67147e7`, zastąpionym naprawą, 8 z 9 z manuskryptu i 1 z 9 z README, 5 z 9 nadal dosłownie w obecnym manuskrypcie albo README przy przeliczeniu 2026-12-29, cytaty b1, c1, c2 i e2 nieobecne tam dosłownie, korekta indeksu 2026-12-30; przeliczenie dokładne 2026-12-30 na obecnych plikach pakietu, manuskrypcie i README, daje 4 z 9, cytaty b1, c1, c2, d1 i e2 nieobecne dosłownie. Recenzentki niezależne 0/9. Werdykt BLOCKED |
| [`manuscript-pl-attack-plan-round1.md`](manuscript-pl-attack-plan-round1.md) | [`manuscript-pl-attack-plan-round1-pl.md`](manuscript-pl-attack-plan-round1-pl.md) | Zamrożony plan ataku, manuskrypt polski, runda 1, wpisy rejestru obejmują samokontrolę autorek z werdyktem BLOCKED cytującą 9 ataków i późniejszy werdykt FAIL, tłumaczenie polskie z hashem źródła |
| [`manuscript-pl-attack-plan-round3.md`](manuscript-pl-attack-plan-round3.md) | [`manuscript-pl-attack-plan-round3-pl.md`](manuscript-pl-attack-plan-round3-pl.md) | Zamrożony plan ataku, manuskrypt polski, runda 3, tłumaczenie polskie z hashem źródła |
| [`manuscript-pl-gate-ledger.jsonl`](manuscript-pl-gate-ledger.jsonl) | [`manuscript-pl-gate-ledger-pl.md`](manuscript-pl-gate-ledger-pl.md) | Rejestr bramki, manuskrypt polski, 12 wpisów, zapisany PASS 9/9 runda 3 na hashu `ba197575`, cytowany dowód 0/9, kompletność BLOCKED. Korekta w linii 9. Samokontrole autorek w liniach 10, 11 i 12, linia 12 koryguje parafrazy cytatów z linii 11 cytatami dosłownymi dla ówczesnej wersji na hashu `dba10489`, zastąpionym naprawą, 8 z 9 z manuskryptu i 1 z 9 z README, 5 z 9 nadal dosłownie w obecnym manuskrypcie polskim albo README.pl.md przy przeliczeniu 2026-12-29; przeliczenie dokładne 2026-12-30 na obecnych plikach pakietu, manuskrypcie polskim i README.pl.md, daje 3 z 9, cytaty a1, b1, c1, c2, d1 i e2 nieobecne dosłownie. Recenzentki niezależne 0/9. Werdykt BLOCKED |
| [`outline-gate-ledger.jsonl`](outline-gate-ledger.jsonl) | [`outline-gate-ledger-pl.md`](outline-gate-ledger-pl.md) | Rejestr bramki konspektu, 9 wpisów, zapisany PASS 9/9 runda 7 na hashu `178bbb46`, cytowany dowód 0/9, kompletność BLOCKED, korekty w liniach 8 i 9, obecny hash konspektu zmieniony nagłówkiem z linkiem krzyżowym |

Uwaga: pliki planów niosą dodaną linię linku do wersji polskiej. Ich zamrożone hashe w rejestrach policzono bez tej linii.
