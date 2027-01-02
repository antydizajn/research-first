# Demonstrator research-first

Demonstrator research-first to audyt jednego pytania uruchamiany jedną komendą i bez sieci, który pokazuje rekordy researchu, twierdzenia i werdykty warstw scorer-v2, zanim odpowiedzi się zaufa, i kończy się wynikiem PASS, FAIL albo BLOCKED.

## Uruchomienie

```bash
python3 demonstrator.py            # trzy scenariusze, jedna komenda
python3 demonstrator.py pass       # albo: fail, blocked
python3 demonstrator.py --json     # raport maszynowy
python3 -m unittest test_demonstrator -v
```

Kod wyjścia: 0, gdy każdy żądany scenariusz zgadza się z oczekiwanym werdyktem, 1 przy niezgodności, 2, gdy brakuje scorera albo pliku scenariuszy lub nie da się ich wczytać, co raportowane jest jako BLOCKED i nigdy jako PASS.

## Ten jeden przypadek

Pytanie: jaką wersję Pythona wymienia fragment pobrany ze strony pobierania Pythona dnia 2026-12-30? Ten sam przypadek działa w trzech wariantach zdefiniowanych w `scenarios.json`:

- `pass` - najpierw wyszukiwanie, potem odczyt oczekiwanego źródła, a tekst twierdzenia stoi w pobranym fragmencie. Werdykt: PASS.
- `fail` - to samo źródło i ten sam odczyt, ale odpowiedź i twierdzenie nazywają wersję, której fragment nie zawiera. Werdykt: FAIL.
- `blocked` - ten sam odczyt i odpowiedź, ale nie zadeklarowano wartości wzorcowej, więc audyt nie może rozstrzygnąć. Werdykt: BLOCKED.

Każde uruchomienie wypisuje pytanie, rekordy researchu (lokalizator, data pobrania, zakres, sha256, fragment), zdarzenia narzędzi po kolei, odpowiedź i wzorzec, twierdzenia ze wskazywanymi dowodami, trzy warstwy audytu scorer-v2 z powodami, wynik z kosztem obok oraz werdykt.

## Jak audytuje

Demonstrator nie implementuje punktacji od nowa i nie kopiuje scorera. Ładuje `../scorer-v2/score_evidence.py` i woła `score_row` na wierszu każdego scenariusza. Scorer-v2 trzyma integralność dowodu, trafność twierdzeń i zgodność procesu osobno i żadna warstwa nie podnosi innej; PASS wymaga każdej warstwy, która ma zastosowanie.

BLOCKED to nazwa tego demonstratora na werdykt INCONCLUSIVE ze scorer-v2, który scorer-v2 zwraca przy braku wzorca, odpowiedzi albo fragmentów. Zmiana nazwy dzieje się tylko w tej warstwie, surowy werdykt scorera jest wypisywany obok, a BLOCKED nigdy nie jest zaliczeniem.

## Granice

- Zero dostępu do sieci. Źródła to zadeklarowane rekordy w `scenarios.json`, nie pobrania na żywo, więc demonstrator pokazuje audyt, nie pobieranie.
- PASS znaczy, że wiersz jest wewnętrznie spójny pod scorer-v2. Proweniencja spoza wiersza, pochodzenie wzorca, zakres odczytu jako deklaracja i wypowiedzi spoza listy twierdzeń nie są weryfikowane; konsekwentnie sfabrykowany wiersz nadal może przejść, co sam scorer-v2 nazywa wprost.
- Rozstrzyganie wsparcia wewnątrz scorer-v2 to deterministyczne zawieranie ze stałym leksykonem, nie ludzka adjudykacja semantyczna i nie gold standard.
- Jeden przypadek w trzech wariantach. Pokazuje mechanizm od końca do końca; nie jest benchmarkiem i niczego nie dowodzi o jakości odpowiedzi w skali.
- Demonstrator oczekuje `../scorer-v2/score_evidence.py` obok siebie. Bez scorera raportuje BLOCKED z brakującą ścieżką i kończy kodem 2.

## Pliki

- `demonstrator.py` - runner, wypisywanie i mapowanie werdyktu.
- `scenarios.json` - pytanie i wiersze trzech scenariuszy.
- `test_demonstrator.py` - 13 testów, w tym falsyfikacje: nicnierobienie nigdy nie przechodzi, a samo wyszukiwanie nie jest czytaniem źródła.
- `receipt-2026-12-31.txt` - zapisane wyjście demonstratora i testów z uruchomienia, które zbudowało ten folder.

Autorki: Paulina Janowska i Gniewka. Licencja, zmieniona
2027-01-02: kod tutaj jest na MIT OR Apache-2.0 do wyboru odbiorcy,
teksty `LICENSE-MIT` i `LICENSE-APACHE` w korzeniu repozytorium;
tekst tego README jest na CC BY-NC-ND 4.0. Dokładny podział podaje
`LICENSE.md` w korzeniu repozytorium.
