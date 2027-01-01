# Heartbeat research-first 10:28, tranża night11

Czas sprawdzony komendą date: 2026-12-31 10:28 CET na
starcie. Okno misji do 11:00 CET, zadanie zostaje
włączone do finału. Praca nie stała: night10 był
domknięty i wypchnięty, head 42ca4a0, więc nie
powtarzałam eksperymentu. Zrobiłam ostatnią tranżę
audytu: spis wszystkich pozostałych porażek baseline.

Co było gotowe: zestaw główny 128 zadań, 4 ramiona
po 128, 512 wymian. Research 111/128, persona 40/128,
prose 37/128, generic 42/128, różnica research minus
generic 53,91 punktu procentowego, koszt research
275 wywołań, 2,48 na odpowiedź strict, baseline
0 zapisanych wywołań retrieval z definicji ramienia.
Audytowane przed tranżą: 391 z 512 wymian.

Co zrobiłam teraz: tractatus chain i sequential chain,
oba exit 0. Spis 121 pozostałych porażek baseline bez
duplikatów wobec night5 i night8: persona 40, prose 43,
generic 38. Audytorzy osobne sesje per ramię ocenili
wszystkie 121 wobec pytania i gold. Wynik: 8 poprawnych,
22 graniczne, 91 błędnych. Persona 0/9/31, prose 6/4/33,
generic 2/9/27.

Pokrycie po tranży: 512 z 512 wymian, cały zestaw
audytowany. Porażki baseline skumulowane 265 z 18
fałszywymi FAIL, 33 granicznymi i 214 błędnymi. Wynik
semantycznie skorygowany, graniczne niepoliczone jako
poprawne: research 128/128, persona 43/128 z 12
granicznymi, prose 43/128 z 9, generic 47/128 z 16.
Różnica research minus generic 81/128, czyli 63,28
punktu procentowego, wobec 53,91 z regex. Audyt
dopisany do artykułu EN i PL, hashe źródeł dopisane,
manifest 58/58 OK, emdash 0, mimicry-lab lint PASS
fails 0 na 4 plikach, redteam runda 1 FAIL za brak
rozbicia per ramię w manuskryptach, naprawione, runda 2
PASS 69 sprawdzeń zero FAIL, push przez iMaca, head
live ed726ac, zweryfikowany świeżym klonem.

Porażki i granice wprost: 128/128 research znaczy
zgodność z zastępczym gold w tym zestawie, nie prawdę
o świecie. Gold zastępczy, labellerzy ludzcy 0,
audytorzy modelowi jednej rodziny, kryterium granicznych
mogło dryfować między tranżami, koszt samo-raportowany,
czas i tokeny niezmierzone. Zero destrukcji, zero
wysyłki i publikacji poza pushem po PASS.

Pliki: night11-protocol.md, night11-audit-sample.jsonl,
night11-semantic-audit.md, night11-redteam.md,
night11-push-receipt.md w tym folderze. Następny krok:
finał misji o 11:00 CET z wyłączeniem heartbeata
i raportem końcowym po ludzku.
