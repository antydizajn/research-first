# fix48 scorer: zawężenie do walidatora struktury


## Addendum rundy naprawczej r9, 2027-01-01

Testy 143 przechodzą po 3 odrębnych edycjach testów, nie po
jednej edycji opisanej dwa razy. Pierwsza: w teście atrybucji
wygasły stały przyszły rok liczy się dynamicznie jako bieżący
plus 5. Druga: W1 przepisano na sprawdzanie kappa i nazwy
walidatora w README walidatora, przy zachowanym sprawdzeniu
licznika 143 testów. Trzecia: w tym samym teście atrybucji
pozostałe 4 fragmenty z twardym 2030 zamieniono na tę regułę
dynamiczną. Zero push. Zero własnego werdyktu.

Data: 2027-01-01. Zakres: tylko `fix48-scorer*` oraz kopia
`scorer-v2/` do `fix48-scorer/`. Zero edycji pakietu, manuskryptu
i push. Oryginał `scorer-v2/` bez zmian (sha256
`score_evidence.py` nadal
d37755e6ea8112cc745e5d66532a1388701ac7452466aa6ffb1849838a33ee08).

## Werdykt

Scorer w kopii `fix48-scorer/` jest teraz opisany i oznaczony
w wyjściu wyłącznie jako walidator struktury wiersza: wewnętrzna
spójność, zawieranie tekstowe, dopasowanie do wartości odniesienia
podanej w wierszu, dyscyplina procesu. Zero twierdzeń o prawdzie
w nowym README EN/PL, w nagłówku docstringa kodu i w notach
wyjściowych CLI. Nazwy odziedziczone `scorer`, `claim_validity`,
`answer_correct`, `supports`, `gold` zostały dla zgodności
i są wprost zdefiniowane jako nazwy sprawdzeń strukturalnych,
nic mocniejszego. Zmiana nazw pól JSON byłaby zmianą łamiącą
konsumentów i nie należy do tej tranży; integratorka decyduje.

## Pomiar kappa przywołany w README i kodzie

Komponent zawierania `adjudicate_support`, zamrożona agregacja,
fragmenty tylko z `answers[].answer`, wobec gotowych ludzkich
etykiet AVeriTeC, 468 twierdzeń: accuracy 152 na 468 (0,3248),
kappa Cohena 0,0329, przedział bootstrap 95 procent od -0,0055
do 0,0729, makro F1 0,1697, balanced accuracy 0,2899. Baseline
większościowy 289 na 468 (0,6175). Próbka audytorów 124:
accuracy 32 na 124, kappa 0,0108, przedział od -0,0646 do 0,0891.
HaluEval general: pokrycie 0 na 160, INCONCLUSIVE z konstrukcji.
Źródło: `human-labels-results.md` i `human-labels-results-pl.md`
z 2026-12-31. Granica nazwana w README: pomiar komponentu
w tej agregacji na cudzym materiale, nie całego walidatora;
cudze etykiety nie walidują naszych odpowiedzi; ludzkich etykiet
własnych odpowiedzi nadal 0.

## Audyt twierdzeń: zdania do zmiany i ich status

README EN oryginału (`scorer-v2/README.md`, 947 linii):

1. Tytuł „Evidence scorer v2" - zmieniony w kopii na
   „Structural validator for evidence rows (fix48)".
2. „Claim validity: answer against a gold value, claims linked
   to fragments" - zmienione na dopasowanie do wartości
   odniesienia z wiersza i zawieranie tokenów, z nazwą pola
   oznaczoną jako odziedziczona.
3. „Outcome: correctness with cost beside it" - zmienione na
   dopasowanie do wartości odniesienia obok kosztu.
4. „not rewarded as correctness" - zmienione na „not a scorer
   of answer quality" w definicji narzędzia.
5. Sekcja „Limits: what this scorer is not" z 2026-12-31 była
   już poprawna co do granic; nowy README niesie jej treść
   na górze zamiast na dole po historii rund.
6. Cała historia utwardzania rund (około 900 linii) usunięta
   z kopii README i wskazana jako historia w oryginale, nie
   twierdzenie bieżące. Zdania historyczne typu „supports
   0 of 12" zostają tylko tam.

README PL oryginału (`scorer-v2/README.pl.md`, 983 linie):
odpowiedniki punktów 1-6, w tym „Trafność twierdzeń" i „Wynik:
poprawność z kosztem obok" - zmienione analogicznie w kopii.

Kod (`score_evidence.py`, 9127 linii oryginału):

1. Docstring „Evidence-quality scorer v2" - zmieniony na
   walidator struktury z pomiarem kappa w nagłówku.
2. Warstwa 2 „every material claim is linked to a fragment
   that supports it" - zmieniona na zawieranie tokenów
   w kolejności, dopasowanie i zawieranie tylko.
3. Warstwa 4 „correct answer ... quality verdict" - zmieniona
   na dopasowanie do wartości odniesienia.
4. Wyjście: „no gold value: correctness cannot be scored",
   „doing nothing is not correct", „scorer raised", nota
   podsumowania i `adjudication_note` - zmienione na język
   struktury, nota i adjudykacja niosą kappę 0,0329 na 468.
5. Zostają bez zmian, świadomie: identyfikatory i napisy
   werdyktów `supports`/`contradicts`, `claim_validity`,
   `answer_correct`, `gold`, `adjudicate_support`,
   `check_gold`, `score_row` oraz historyczne rundy
   w docstringu poniżej nagłówka. To kontrakt i historia;
   nagłówek i README definiują ich znaczenie strukturalne.
   Jeśli integratorka chce zero historycznego „supports"
   w kodzie, trzeba wyciąć rundy z docstringa osobną decyzją,
   bo to usuwa zapis mianowników rund.

## Testy: pomiar

Oryginał `scorer-v2/` uruchomiony 2027-01-01: 143 testy,
1 porażka - `test_w3_attribution_beyond_round9_lexicon`,
fragment „budget approved 100 in 2027" przestał być rokiem
przyszłym po zmianie roku; test był datowo kruchy, nie kod.
W kopii: rok liczony dynamicznie jako bieżący plus 5, a test
W1 sprawdza zamiast historycznych liczników rund obecność
kappy i nazwy walidatora w obu README, przy zachowanym
sprawdzeniu licznika testów 143 w obu językach.

Kopia `fix48-scorer/`: `python3 -m unittest test_score_evidence`
- 143 testy, OK. Przykład: E01 PASS, L02 FAIL, n=2. Sondy
redteamu F: FAIL 19 z 22, PASS 3 z 22 na nazwanych granicach
S4, S5, S16. Grep emdashy w nowych README i kodzie: 0 trafień.
Grep języka prawdy w nowych README: tylko zaprzeczenia
i nazwy odziedziczone z definicją strukturalną.

## Pliki

- `fix48-scorer/README.md` - nowy README EN walidatora.
- `fix48-scorer/README.pl.md` - nowy README PL walidatora.
- `fix48-scorer/score_evidence.py` - kopia z zawężonym
  nagłówkiem i notami wyjściowymi, logika bez zmian.
- `fix48-scorer/test_score_evidence.py` - kopia z naprawą
  datową i kontraktem README fix48.
- `fix48-scorer/example-runs.jsonl`,
  `fix48-scorer/probes-redteam-f.jsonl`, `.gitignore` - kopie
  bez zmian treści.

## Otwarte dla integratorki

1. Czy kopia `fix48-scorer/` zastępuje `scorer-v2/` w pakiecie,
   czy zostaje obok jako wariant zawężony - decyzja integracji,
   ta tranża pakietu nie ruszała.
2. Zdania manuskryptu i pakietu nazywające scorer oceną jakości,
   trafności albo poprawności trzeba przy integracji sprowadzić
   do języka struktury i kappy powyżej; ta tranża ich nie
   audytowała, bo zakres był tylko `fix48-scorer*`.
3. Ludzkie etykiety własnych odpowiedzi: nadal 0, otwarte
   zgodnie ze SPEC fix48 punkt 2.
