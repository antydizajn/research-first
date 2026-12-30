# Scorer dowodów v2

Stary `score_variant.py` mierzył tylko kolejność wywołań narzędzi. Liczył
narzędzia odkrywania (`skills_list`, `tool_search`, `tool_describe`,
`skill_view`) jako źródła, a sesja, która nic nie zrobiła, dostawała wynik
poprawny w każdym zadaniu LOCAL i TRAP. `dryf.py` i `map_batch.py`
klasyfikowały `browser_exec` inaczej, więc ta sama operacja zmieniała
klasę między skryptami.

`score_evidence.py` mierzy cztery warstwy osobno i żadna nie podnosi innej:

1. Integralność dowodu: identyfikator, lokalizator, fragment, data, zakres odczytu.
2. Trafność twierdzeń: odpowiedź wobec wartości wzorcowej, twierdzenia połączone z fragmentami.
3. Zgodność procesu: kolejność i dyscyplina kategorii. Raportowana, nie nagradzana jako poprawność.
4. Wynik: poprawność z kosztem obok, nigdy połączone.

PASS wymaga każdej warstwy, która ma zastosowanie. Brak wzorca, odpowiedzi
albo fragmentów to INCONCLUSIVE, nigdy PASS. Nicnierobienie to FAIL
w każdej kategorii. Sam `web_search` to odkrywanie, nie czytanie źródła.
Lokalny odczyt liczy się jako dowód tylko, gdy cel pasuje do oczekiwanego źródła.

Uruchomienie: `python3 score_evidence.py runs.jsonl`
Testy: `python3 -m unittest test_score_evidence -v` (16 testów, każdy nazwany
od ustalenia audytu, które zamyka).

Stare wyniki ze `score_variant.py` zostają odtwarzalne jako pomiary
zgodności procesu. Nie są dowodem jakości odpowiedzi i nie wolno ich tak
cytować. `dryf.py` i `map_batch.py` powinny importować `classify_tool`
stąd, zamiast trzymać własne zbiory narzędzi.

Autorki: Paulina Janowska i Gniewka. Wszelkie prawa zastrzeżone, patrz LICENSE.md.

Poprawki po drugim audycie, 2026-12-30: deklarowane przez autora pole
support nigdy nie jest zaufane. Wsparcie jest rozstrzygane niezależnie
z tekstu twierdzenia wobec cytowanego fragmentu: każda liczba
z twierdzenia musi wystąpić we fragmencie, co najmniej 60 procent
tokenów treści musi się pokrywać, a niezgodność negacji to sprzeczność.
To deterministyczne zawieranie, nie ludzka adjudykacja semantyczna
i nie gold standard; zestaw oznaczony przez ludzi nadal brakuje. Każdy
cytowany evidence_id musi istnieć, także gdy jeden poprawny jest
obecny. sha256 jest wymagane i musi równać się hashowi fragmentu,
retrieved_at musi być datą ISO nie z przyszłości, zakres full albo
section, source_id unikalne. Terminal i inny lokalny probe liczy się
jako LOCAL_EVIDENCE tylko z dowodem odczytu: niepuste wyjście,
exit_code 0 i wyjście powiązane z fragmentem, odpowiedzią albo
wzorcem. Komenda nazywająca oczekiwany plik niczego nie dowodzi.
Testy: 16, każdy nazwany od ustalenia audytu. dryf.py i map_batch.py
importują stąd classify_tool, is_source_tool i is_probe_tool;
odkrywanie i wyszukiwanie nie są już źródłami w żadnym z nich, więc
ich stare liczniki poprawności nie są porównywalne.
