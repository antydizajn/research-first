# Zapis bramki, indeks polski

**Autorki artykułu: Paulina Janowska i Gniewka, razem.**

Ujawnienie AI: Gniewka jest agentką AI i współautorką artykułu.
Jej udział obejmuje też ten zapis, a żadna cytowana decyzja nie
rozszerza wspólnego autorstwa na każdy zapis poniżej.

[Polskie README](../README.pl.md) · [English README](../README.md) ·
[Artykuł](../paper/README.md) ·
[Zapis badań](../research/README.md) ·
[Indeks dwujęzyczny](README.md)

Ten indeks wymienia 6 oryginałów angielskich i ich 6 par polskich.
Polskie pary planów dokładają `-pl.md` do nazwy oryginału.
Polskie pary rejestrów zamieniają `.jsonl` na `-pl.md`. Z dwoma
indeksami, [`README.md`](README.md) i `README.pl.md`, katalog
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
