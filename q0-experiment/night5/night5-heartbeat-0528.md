# Heartbeat research-first 05:28, tranża night5

Czas sprawdzony komendą date: 2026-12-31 05:29 CET na starcie,
05:34 CET po audycie. Okno misji do 11:00 CET, więc zadanie
zostaje włączone. Praca nie stała w miejscu, ale zestaw główny
był już domknięty przed tym heartbeatem, więc nie powtarzałam
eksperymentu. Zrobiłam tranżę, która zamyka lukę audytu.

Co było gotowe: zestaw główny 128 zadań spoza wiedzy modelu,
4 ramiona po 128, razem 512 wymian. Research 111/128, persona
40/128, prose 37/128, generic 42/128. Różnica research minus
generic 53,91 punktu procentowego. Koszt research 275 tool
calls, 2,48 na odpowiedź strict, baseline 0 zapisanych wywołań
retrieval z definicji ramienia. Artykuł EN i PL ma te liczby
w parytecie. Redteam runda 6 PASS zero FAIL, push receipt
z head live 9e1b8a4. W tym przebiegu scorer odtworzył liczby,
exit 0, manifest 58/58 OK, emdash 0.

Co zrobiłam teraz: tractatus chain i sequential chain, oba
exit 0, potem próbka audytu semantycznego komórek, których
night4 nie audytował. Próbka 80 rekordów, seed 2026123105:
research_pass 32 ze 111, persona_fail 16 z 88, prose_fail 16
z 91, generic_fail 16 z 86. Osobna sesja audytora oceniła
wszystkie 80 wobec pytania i gold.

Wynik audytu: fałszywe PASS w research 0/32, wszystkie 32
semantycznie poprawne. Fałszywe FAIL w baseline 3/48, w tym
persona 2/16, prose 1/16, generic 0/16. Dodatkowo graniczne
5/48, niepoliczone jako pełne fałszywe FAIL. Błędne 40/48.
To wzmacnia wniosek, że regex nie zawyża research w tej próbce,
ale nie dowodzi wyniku pełnego zestawu. Z próbki nie liczę
skorygowanego wyniku.

Porażki i granice wprost: gold zastępczy autorów tranż,
labellerzy ludzcy 0, jeden audytor modelowy, jedna rodzina
modelu, koszt samo-raportowany, czas i tokeny niezmierzone.
W night4-results.md PL nadal jest 1 zdublowane sformułowanie
o świeżych zadaniach, znane z redteam rundy 6 jako
nieblokujące. Naprawa zmieni hashe i wymaga nowej rundy
redteam przed pushem, więc w tej tranży bez pushu. Zero
destrukcji, zero wysyłki i publikacji.

Pliki: night5-protocol.md, night5-audit-sample.jsonl,
night5-semantic-audit.md w tym folderze. Następna tranża
przed 11:00: albo naprawa zdublowanego sformułowania z nową
rundą redteam i pushem tylko po PASS zero FAIL, albo dopisanie
audytu night5 do artykułu EN i PL z tą samą bramką.
