# Redteam night10, 2026-12-31 09:38 CET

Werdykt: PASS, zero FAIL na dokładnych bajtach tranży night10.
Niezależna sesja, weryfikacja narzędziami, bez edycji sprawdzanych
plików. Liczba sprawdzeń: 25.

Sprawdzone: hashe sha256 trzech plików night10 zgodne z listą
źródeł w obu manuskryptach, 3/3 w EN i 3/3 w PL, każdy dokładnie
raz; próbka 98 rekordów, komórki research_pass 47, persona_pass
16, prose_pass 16, generic_pass 19, duplikaty par (cell, id) 0,
nakładka z night5 0 i z night7 0; tabela audytu 98 wierszy,
research 47 POPRAWNA, persona 15 POPRAWNA i 1 GRANICZNA, prose
16 POPRAWNA, generic 19 POPRAWNA, razem 97 POPRAWNA, 1 GRANICZNA,
0 BŁĘDNA, zbiór i kolejność tabeli zgodne z próbką 98/98;
manuskrypty EN i PL mają zdanie o piątym audycie spisowym,
pokrycie 391 z 512, research 111 ze 111 z 0 fałszywych sukcesów,
baseline 119 ze 119 ze 115 prawdziwymi, 4 granicznymi i 0
błędnych, porażki baseline 144 z 265 z 10 fałszywymi porażkami,
11 granicznymi i 123 błędnymi, 121 nieaudytowanych porażek
baseline i brak skorygowanego wyniku pełnego zestawu, parytet
liczb EN i PL w tym akapicie pełny, stare 293 występuje 0 razy
w obu manuskryptach, emdash 0 w obu manuskryptach i w trzech
plikach night10; arytmetyka skumulowana domyka się, 293 plus 98
to 391, 512 minus 391 to 121, 265 minus 144 to 121, 115 plus 4
to 119, a baseline 115/4/0 wynika z 65/3/0 po night7 plus
50/1/0 z night10; MANIFEST 58/58 OK, exit 0; OPSEC w zakresie
night10 i manuskryptów czysty, ścieżki /Users/ i <home>
0 trafień, tokeny i klucze prywatne 0 trafień; siła twierdzeń
nie przekracza dowodów, gold zastępczy nazwany, labellerzy
ludzcy 0, jeden audytor modelowy, brak ekstrapolacji na
nieaudytowane porażki i brak skorygowanego wyniku.

Lista FAIL: brak. Znane granice nazwane w tekście, gold zastępczy,
0 labellerów ludzkich, jeden audytor modelowy i nieaudytowane
121 z 512 wymian, nie blokują PASS.
