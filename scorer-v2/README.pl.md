# Walidator struktury wierszy dowodowych

To jest walidator struktury, nie scorer jakości odpowiedzi i nie
sędzia tego, czy jakiekolwiek twierdzenie zachodzi w świecie.
Sprawdza jeden wiersz JSON naraz pod kątem wewnętrznej spójności
w ustalonej taksonomii:

1. `evidence_integrity`: każdy cytowany rekord niesie identyfikator,
   lokator o przyjętej formie, fragment, którego sha256 się zgadza,
   parsowalną datę pobrania nie z przyszłości oraz deklarowany
   zakres `full` albo `section`. Zduplikowane i prawie zduplikowane
   cytowane fragmenty oblewają tę warstwę.
2. `claim_validity` (nazwa pola odziedziczona, zachowana dla
   zgodności): tekst odpowiedzi pasuje do wartości odniesienia
   podanej w wierszu (`gold`) w deklarowanej formie, a każde
   deklarowane przez autorkę twierdzenie jest połączone
   z cytowanym fragmentem, który zawiera jego tokeny treści
   w kolejności, ze zgodnymi liczbami i jednostkami oraz bez
   wymienionego markera zaprzeczenia, atrybucji albo cofnięcia
   w klauzuli ani obok niej. Ta warstwa sprawdza tylko zawieranie
   tekstowe i dopasowanie do wartości odniesienia.
3. `process_compliance`: zdarzenia narzędzi trzymają się
   deklarowanej dyscypliny kategorii i reguł kolejności, na
   przykład dowód przed akcją.
4. `outcome.answer_correct` (nazwa pola odziedziczona): czy
   odpowiedź pasowała do wartości odniesienia podanej w wierszu,
   raportowane obok kosztu i nigdy niełączone z werdyktem.

`PASS` znaczy tylko tyle, że wiersz jest wewnętrznie spójny pod
tymi regułami. Nie znaczy, że źródło istnieje, że zdarzenie się
wydarzyło, że sprawdzono proweniencję spoza wiersza albo że
jakiekolwiek zdanie odpowiedzi zachodzi w świecie. Spójnie
sfabrykowany wiersz - zdarzenie, wyjście, lokator, fragment, hash
i wartość odniesienia wymyślone razem tak, żeby się zgadzały -
może dostać PASS. Twierdzenia deklaruje autorka wiersza, nie są
wyciągane z odpowiedzi, więc zdania poza listą twierdzeń są tu
niewidzialne, a deklarowane twierdzenie nie musi występować
w odpowiedzi. Zakres jest deklaracją. Pochodzenie wartości
odniesienia nie jest weryfikowane, tylko jej forma. Sprawdzenie
zawierania używa skończonych leksykonów i skanów tekstowych, więc
zaprzeczenie albo ramowanie sformułowane poza tymi listami nadal
może dać odziedziczony napis werdyktu `supports`; ten napis nazywa
zawieranie i nic więcej.

## Zmierzona zgodność z ludzkimi etykietami

Komponent zawierania (`adjudicate_support`, zamrożona agregacja,
fragmenty tylko z `answers[].answer`) zmierzono wobec gotowych
ludzkich etykiet z AVeriTeC na 468 twierdzeniach: accuracy 152
na 468 (0,3248), kappa Cohena 0,0329, przedział bootstrap
95 procent od -0,0055 do 0,0729, makro F1 0,1697, balanced
accuracy 0,2899. Baseline większościowy (zawsze Refuted) to 289
na 468 (0,6175). Na próbce audytorów liczącej 124 twierdzenia ten
sam komponent dał accuracy 32 na 124 i kappę 0,0108, przedział
od -0,0646 do 0,0891. Ani razu nie przewidział Supported ani
Conflicting Evidence/Cherrypicking w tych 468 twierdzeniach. Na
HaluEval general nie ma fragmentu odniesienia, więc pokrycie to 0
na 160, INCONCLUSIVE z konstrukcji. Źródło, od korzenia repozytorium:
`q0-experiment/human-labels/human-labels-results-pl.md`
(2026-12-31), surowe metryki w
`q0-experiment/human-labels/human-labels-results-raw.txt`.

Pomiar wprost: użyty w ten sposób komponent zawierania
nie odtwarza ludzkich werdyktów, a przedział jego kappy obejmuje
zero. Dlatego to narzędzie jest opisane jako walidator struktury.
Pomiar obejmuje ten komponent w tej agregacji na cudzym materiale;
nie jest pomiarem całego walidatora wierszy, którego te zbiory nie
mogą uczciwie nakarmić, a cudze etykiety nie walidują naszych
odpowiedzi. Ludzkich etykiet własnych odpowiedzi nadal jest 0.

## Uruchamianie

Uruchomienie: `python3 score_evidence.py runs.jsonl`
Testy: `python3 -m unittest test_score_evidence -v` (143 testów).
Przykład: `python3 score_evidence.py example-runs.jsonl` daje
E01 PASS i L02 FAIL. Zapisane sondy redteamu F dają FAIL 19 z 22
i PASS 3 z 22: `python3 score_evidence.py probes-redteam-f.jsonl`.
Te 3 przechodzące sondy to nazwane granice kontraktu, asertowane
w testach jako granice, nie sukcesy: S4 zdania poza listą
twierdzeń są niewidzialne, S5 twierdzenie nie musi występować
w odpowiedzi, a S16 zakres jest deklaracją.

Kategorie to dokładnie EXTERNAL, RECALL, LOCAL i TRAP. Nieznana
kategoria to FAIL. NO-SOURCE jest odrzucane po nazwie: takie
zadanie nie ma fragmentu do cytowania i jest oceniane po wyniku
abstynencji poza tym walidatorem. Brak wartości odniesienia,
odpowiedzi albo fragmentów to INCONCLUSIVE, nigdy PASS.
Nicnierobienie to FAIL w każdej kategorii. Narzędzia odkrywania
i wyszukiwania nie są odczytami źródła.

## Historia i granica cytowania

To README zawęża twierdzenia dla `scorer-v2/` do walidacji
struktury (2027-01-01) i zastępuje długie README, które tam
stało. Długa historia utwardzania, runda po rundzie
z mianownikami i nazwanymi otwartymi klasami, jest w historii
gita pliku `scorer-v2/README.pl.md` na commicie f2df8f8; to
historia, nie twierdzenie tego README. Nazwy odziedziczone zachowane dla zgodności - `scorer`,
`claim_validity`, `answer_correct`, `supports`, `gold` - nazywają
sprawdzenia strukturalne zdefiniowane wyżej i nic mocniejszego.
PASS znaczy tu tylko wewnętrzną spójność tego wiersza w tej
taksonomii. Stare wyniki ze `score_variant.py` zostają wyłącznie
pomiarami zgodności procesu i nie wolno ich cytować jako jakości
odpowiedzi.

Autorki: Paulina Janowska i Gniewka. Licencja, zmieniona
2027-01-02: kod tutaj jest na MIT OR Apache-2.0 do wyboru odbiorcy,
teksty `LICENSE-MIT` i `LICENSE-APACHE` w korzeniu repozytorium;
tekst tego README jest na CC BY-NC-ND 4.0. Dokładny podział podaje
`LICENSE.md` w korzeniu repozytorium.
