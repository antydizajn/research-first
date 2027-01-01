# fix48, tranża H: myślenie MCP, rozkład uwag GPT 4,8/10 i plan

Data: 2027-01-01, łańcuchy uruchomione 03:35 CET (czas z `date`,
Europe/Warsaw). Zakres wyłącznie pliki `fix48-thinking*` i
`fix48-ortools*` w folderze artykułu. Kolejność: najpierw tractatus
chain, potem sequential chain, tylko `chain`, bez `call-tool`.

## Wejście i jego granica, wprost

Pełnego tekstu oceny GPT w folderze artykułu nie ma. Sprawdzone
2027-01-01: jedyny zapis uwag to `fix48-SPEC.md` z 8 kryteriami
przyjęcia, a `push-bridge-receipt-2027-01-01.md` potwierdza commit
f2df8f8 i bridge PR3, bez treści oceny. Rozkład poniżej dotyczy więc
8 kryteriów SPEC jako destylatu uwag, nie dosłownego tekstu GPT.
Jeśli rodzic ma pełny tekst oceny, atomy trzeba zweryfikować przeciw
niemu przed integracją.

## Tractatus chain, receipt

Klient `custom.tractatus-thinking/bin/client.py`, sha256
`d0ef2c308e5975105f15df210fade28a31aa3acdc4a7ec80da264c09ad5b96c0`.
Komenda przez runner `fix48-thinking-run.py`, plik wywołań
`fix48-thinking-calls-tractatus.json`, sha256
`2cd6eb72fd2a47a3d115c17e0cdb8664582e7d0a32a3dc80ad957efc5425253f`,
29 wywołań: start, 26 razy add, analyze, export. Receipt
`fix48-thinking-receipt-tractatus.json`, 38159 B, sha256
`9049eb1e847afb86bbec0e9f4e5dee427f43a3dd001324a3aa62e0af7b62af39`,
exit 0, stderr 0 B. Sesja `43721ab4-fa1e-4d39-941e-805542915e7b`.
Analyze: 26 propozycji, głębokość maks. 3, średnie rozgałęzienie
2,78, kompletność logiczna 100,0 procent. To metryka strukturalna
narzędzia, nie dowód prawdziwości propozycji.

Próba 1 o 03:35 CET: 24 z 26 propozycji przyjętych, 2 atomy
kryterium 7 odrzucone za bundling (LOGICAL_DEPENDENCE). Po uproszczeniu
brzmienia próba 2 przyjęła 26 z 26, zero odpowiedzi Error. Porażka
próby 1 nazwana, nie ukryta.

## Rozkład atomowy, 8 kryteriów

Propozycja 1: ocena 4,8/10 nie jest jedną uwagą; misja zamknięta
tylko, gdy każde z 8 kryteriów jest spełnione z receiptem albo
nazwane otwarte z mianownikiem.

| Kryterium | Atom spełnienia | Atom zamykalności |
|---|---|---|
| 1. Projekt potwierdzający | jeden protokół, hashe, kotwica poza repo z receiptem live, falsyfikator, moc, przydział OR-Tools, zero edycji po hashu | zamykalne dziś; zamraża projekt, nie tworzy dowodu skuteczności |
| 2. Ludzkie etykiety | gotowe zestawy dalej, kalibracja narzędzi, granica: cudze etykiety nie walidują naszych odpowiedzi | część ludzka otwarta, mianownik 0; bez rekrutacji nie do zamknięcia |
| 3. Bramka i rejestry | cited evidence per atak w nowych rundach, kotwice zewnętrzne, braki historyczne nazwane | braków historycznych nie wolno dopisać wstecz |
| 4. Scorer | walidator struktury, twierdzenia zgodne z kappa, testy z receiptem | zamykalne dziś, naprawa twierdzeń i kodu |
| 5. Interceptor | test na danych niezależnych od strojenia, błędy z mianownikiem | gorszy wynik też zamyka uwagę; liczy się pomiar |
| 6. Koszt i popyt | czas, wywołania, znaki lub tokeny z receiptem; sygnały rynkowe ze źródeł | zero wymyślonego popytu; brak sygnału to wynik |
| 7. Powierzchnia publiczna | jedna droga wejścia w README; liczby zgodne z manuskryptem po integracji | zależy od integracji, nie zamykać przed liczbami finałowymi |
| 8. Artykuł EN/PL | sekcja naprawcza, parytet liczb, mimicry-lab na końcu, redteam PASS przy zero FAIL na dokładny hash | push i ponowna ocena GPT dopiero po PASS |

Propozycja 1.9, granica całości: żaden wynik solvera, redteamu ani
ponownej oceny GPT nie podnosi statusu dowodowego twierdzenia o
skuteczności. Podnosi go tylko zamrożony projekt potwierdzający
wykonany na ludziach. Wynik rozkładu: 7 z 8 kryteriów zamykalnych
dziś bez ludzi, kryterium 2 zamykalne częściowo, z ludzką częścią
otwartą przy mianowniku 0.

## Sequential chain, receipt i plan

Klient `custom.sequential-thinking/bin/client.py`, sha256
`75f56acf38203fa857644c42b3d235c4de09921b9a2de89934fd084af6d4baae`.
Plik wywołań `fix48-thinking-calls-sequential.json`, sha256
`1fa0d0caf24d929bf76d80777f959f8042286472a301e04ac89a319f45fa6ef9`,
12 myśli. Receipt `fix48-thinking-receipt-sequential.json`, 4865 B,
sha256
`994723b3fc14cf6ae05d7b0d79a3936d3cea08bce387625c91c80e5301826c82`,
exit 0, stderr 0 B, historia myśli rośnie 1 do 12 bez przerw.

Plan w 12 krokach, skrót wierny myślom z pliku wywołań:

1. Inwentaryzacja wejść: SPEC jedynym zapisem uwag, brak pełnego
   tekstu nazwany wprost.
2. Rozkład tractatus przed planem: kryterium 2 dzieli się na część
   zamykalną i ludzką otwartą.
3. Tranże równoległe, jeden pisarz na zakres plików; myślenie i
   OR-Tools pierwsze, bo przydział zasila protokół.
4. OR-Tools harmonogram do 11:00 CET, OPTIMAL względem założeń,
   porównanie z zachłannym.
5. OR-Tools przydział oceniających jako szablon z założeniami
   planistycznymi do podmiany liczbami protokołu.
6. Zamrożenie protokołu: hashe i kotwica przed edycjami; edycja po
   hashu unieważnia zamrożenie.
7. Naprawy twierdzeń przed integracją: scorer, interceptor, koszt
   dostarczają liczby do sekcji naprawczej.
8. Integracja jedną ręką: sekcja EN/PL, parytet, README, mimicry-lab
   na końcu.
9. Redteam na dokładny hash: PASS przy zero FAIL bramką pusha; FAIL
   zmienia hash i powtarza redteam.
10. Push po PASS, potem bridge PR i ponowna ocena GPT na nowy commit;
    ocena to sygnał, nie dowód skuteczności.
11. Raport zamknięcia z mianownikami: 8 kryteriów, każde spełnione z
    receiptem albo otwarte z powodem; ludzkie etykiety nadal 0.
12. Falsyfikator planu: przekroczenie 11:00 albo FAIL bez czasu na
    naprawę znaczy raport częściowy z liczbą zamkniętych na 8,
    zamiast ścinania bramek.

## Granice

Łańcuchy MCP porządkują strukturę i kolejność. Nie są dowodem, że
kryteria zostaną spełnione, ani że ocena GPT wzrośnie. Czasy i
parametry przydziału są w raporcie OR-Tools jako założenia.
