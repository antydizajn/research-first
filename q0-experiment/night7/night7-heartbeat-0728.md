# Heartbeat research-first 07:28, tranża night7

Czas sprawdzony komendą date: 2026-12-31 07:28 CET na starcie.
Okno misji do 11:00 CET, więc zadanie zostaje włączone. Praca
nie stała, ale zestaw główny był już domknięty i wypchnięty
w night6, więc nie powtarzałam eksperymentu. Zrobiłam tranżę,
którą poprzedni heartbeat wskazał jako następną: audyt komórek
jeszcze nieaudytowanych, tym razem pul sukcesów, bo fałszywy
PASS to jedyne, co może zawyżyć wynik główny.

Co było gotowe: zestaw główny 128 zadań spoza wiedzy modelu,
4 ramiona po 128, razem 512 wymian. Research 111/128, persona
40/128, prose 37/128, generic 42/128. Różnica research minus
generic 53,91 punktu procentowego. Koszt research 275 wywołań
narzędzi, 2,48 na odpowiedź strict, baseline 0 zapisanych
wywołań retrieval z definicji ramienia. Audytowane przed tą
tranżą: 117 z 512 wymian.

Co zrobiłam teraz: tractatus chain i sequential chain, oba
exit 0. Scorer odtworzył liczby, manifest 58/58 OK. Próbka
night7, seed 2026123107, 80 rekordów bez powtórek z night4
i night5: research_pass 32 z pozostałych 79, persona_pass 16,
prose_pass 16 i generic_pass 16 z pozostałych pul. Niezależny
audytor ocenił wszystkie 80 wobec pytania i gold.

Wynik audytu: research_pass 32/32 poprawne, 0 fałszywych PASS.
Baseline_pass 46/48 poprawne, 2 graniczne, 0 błędnych, w tym
persona 16/16, proza 15/16 z 1 graniczną i generyczne 15/16
z 1 graniczną. Skumulowane pokrycie: 197 z 512 wymian,
research_pass 64/111 audytowanych i wszystkie poprawne,
baseline_pass 68/119 z 65 prawdziwymi i 3 granicznymi.
Żaden skorygowany wynik z próbki nie jest twierdzony. Audyt
dopisany do artykułu EN i PL, hashe zaktualizowane, manifest
58/58 OK, emdash 0, mimicry-lab lint PASS fails 0 na 4 plikach.
Niezależny redteam PASS zero FAIL na dokładnych bajtach, potem
push przez iMaca, head live 75e0047, zweryfikowany świeżym
klonem: manifest 58/58, night7 3 pliki.

Porażki i granice wprost: gold zastępczy, labellerzy ludzcy 0,
jeden audytor modelowy, jedna rodzina modelu, nieaudytowane
315 z 512 wymian, w tym porażki baseline 217 z 265, koszt
samo-raportowany, czas i tokeny niezmierzone. Zero destrukcji,
zero wysyłki i publikacji poza pushem po PASS.

Pliki: night7-protocol.md, night7-audit-sample.jsonl,
night7-semantic-audit.md, night7-redteam.md,
night7-push-receipt.md w tym folderze. Następna tranża przed
11:00: albo kolejny audyt porażek baseline, których zostało
217 nieaudytowanych, albo zamknięcie misji finałem o 11:00
z wyłączeniem heartbeata.
