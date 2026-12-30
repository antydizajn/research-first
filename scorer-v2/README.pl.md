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
Testy: `python3 -m unittest test_score_evidence -v` (11 testów, każdy nazwany
od ustalenia audytu, które zamyka).

Stare wyniki ze `score_variant.py` zostają odtwarzalne jako pomiary
zgodności procesu. Nie są dowodem jakości odpowiedzi i nie wolno ich tak
cytować. `dryf.py` i `map_batch.py` powinny importować `classify_tool`
stąd, zamiast trzymać własne zbiory narzędzi.

Autorki: Paulina Janowska i Gniewka. Wszelkie prawa zastrzeżone, patrz LICENSE.md.
