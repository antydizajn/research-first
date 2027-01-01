# Heartbeat research-first 09:28, tranża night10

Czas sprawdzony komendą date: 2026-12-31 09:28 CET na starcie.
Okno misji do 11:00 CET, zadanie zostaje włączone. Praca nie
stała: night9 był domknięty i wypchnięty o 08:58, head 3e5e60e,
więc nie powtarzałam eksperymentu. Zrobiłam tranżę wskazaną
jako następna: spisowy audyt wszystkich pozostałych sukcesów
zestawu głównego.

Co było gotowe: zestaw główny 128 zadań, 4 ramiona po 128,
512 wymian. Research 111/128, persona 40/128, prose 37/128,
generic 42/128, różnica research minus generic 53,91 punktu
procentowego, koszt research 275 wywołań, 2,48 na odpowiedź
strict, baseline 0 zapisanych wywołań retrieval z definicji
ramienia. Audytowane przed tranżą: 293 z 512 wymian.

Co zrobiłam teraz: tractatus chain i sequential chain, oba
exit 0. Spis 98 pozostałych sukcesów bez duplikatów wobec
night4, night5 i night7: research 47, persona 16, prose 16,
generic 19. Niezależny audytor ocenił wszystkie 98 wobec
pytania i gold. Wynik: 97 poprawnych, 1 graniczny, 0 błędnych.
Research 47/47 poprawnych, baseline 50 poprawnych, 1 graniczny
i 0 błędnych z 51. Zero fałszywych PASS w całej puli sukcesów.

Pokrycie po tranży: 391 z 512 wymian. Sukcesy research
111/111, sukcesy baseline 119/119 ze 115 prawdziwymi,
4 granicznymi i 0 błędnymi, porażki baseline 144/265 z 10
fałszywymi FAIL, 11 granicznymi i 123 błędnymi. Audyt dopisany
do artykułu EN i PL, hashe źródeł dopisane, manifest 58/58 OK,
emdash 0, mimicry-lab lint PASS fails 0 na 4 plikach, redteam
PASS 25 sprawdzeń zero FAIL, push przez iMaca, head live
42ca4a0, zweryfikowany świeżym klonem.

Porażki i granice wprost: nieaudytowane zostało 121 z 265
porażek baseline, więc skorygowanego wyniku pełnego zestawu
nadal nie ma i nie twierdzę go. Gold zastępczy, labellerzy
ludzcy 0, jeden audytor modelowy, jedna rodzina modelu, koszt
samo-raportowany, czas i tokeny niezmierzone. Commit ma autora
z adresem wpisanym przez Gniewkę z głowy, innym niż poprzedni
commit, szczegóły w night10-push-receipt.md, historii nie
przepisuję bez słowa Pauliny. Zero destrukcji, zero wysyłki
i publikacji poza pushem po PASS.

Pliki: night10-protocol.md, night10-audit-sample.jsonl,
night10-semantic-audit.md, night10-redteam.md,
night10-push-receipt.md w tym folderze. Następna tranża przed
11:00: audyt kolejnych porażek baseline ze 121 pozostałych albo
finał misji o 11:00 z wyłączeniem heartbeata.
