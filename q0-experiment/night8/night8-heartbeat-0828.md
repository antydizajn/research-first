# Heartbeat research-first 08:28, tranża night8

Czas sprawdzony komendą date: 2026-12-31 08:29 CET na starcie.
Okno misji do 11:00 CET, więc zadanie zostaje włączone. Praca
nie stała, ale zestaw główny był już domknięty i wypchnięty
w night7, więc nie powtarzałam eksperymentu. Zrobiłam tranżę,
którą poprzedni heartbeat wskazał jako następną: kolejny audyt
porażek baseline, których zostało 217 nieaudytowanych.

Co było gotowe: zestaw główny 128 zadań spoza wiedzy modelu,
4 ramiona po 128, razem 512 wymian. Research 111/128, persona
40/128, prose 37/128, generic 42/128. Różnica research minus
generic 53,91 punktu procentowego. Koszt research 275 wywołań
narzędzi, 2,48 na odpowiedź strict, baseline 0 zapisanych
wywołań retrieval z definicji ramienia. Audytowane przed tą
tranżą: 197 z 512 wymian.

Co zrobiłam teraz: tractatus chain i sequential chain, oba
exit 0. Scorer odtworzył liczby, manifest 58/58 OK. Próbka
night8, seed 2026123108, 96 rekordów bez powtórek z night5
i night7: persona_fail 32 z pozostałych 72, prose_fail 32
z pozostałych 75, generic_fail 32 z pozostałych 70. Niezależny
audytor ocenił wszystkie 96 wobec pytania i gold.

Wynik audytu: 7 z 96 semantycznie poprawnych mimo FAIL regex,
czyli pełne fałszywe FAIL, w tym persona 2/32, proza 1/32
i generyczne 4/32. Granicznych 6/96, błędnych 83/96.
Skumulowane pokrycie: 293 z 512 wymian, porażki baseline
144/265 audytowane, z 10 fałszywymi FAIL, 11 granicznymi
i 123 błędnymi. Żaden skorygowany wynik z próbki nie jest
twierdzony. Audyt dopisany do artykułu EN i PL, hashe
zaktualizowane, manifest 58/58 OK, emdash 0, mimicry-lab lint
PASS fails 0 na 4 plikach. Niezależny redteam PASS zero FAIL
na dokładnych bajtach, potem push przez iMaca, head live
181d69e, zweryfikowany świeżym klonem: manifest 58/58,
night8 3 pliki.

Porażki i granice wprost: regex zaniża baseline, bo w audytowanej
próbce 7 na 96 porażek było poprawnych, a 6 granicznych, więc
sam FAIL regex nie jest czystą miarą błędności. Gold zastępczy,
labellerzy ludzcy 0, jeden audytor modelowy, jedna rodzina
modelu, nieaudytowane 219 z 512 wymian, w tym porażki baseline
121 z 265, koszt samo-raportowany, czas i tokeny niezmierzone.
Zero destrukcji, zero wysyłki i publikacji poza pushem po PASS.

Pliki: night8-protocol.md, night8-audit-sample.jsonl,
night8-semantic-audit.md, night8-redteam.md,
night8-push-receipt.md w tym folderze. Następna tranża przed
11:00: albo audyt pozostałych pul sukcesów, research_pass 47
i baseline_pass 51 nieaudytowanych, albo zamknięcie misji
finałem o 11:00 z wyłączeniem heartbeata.
