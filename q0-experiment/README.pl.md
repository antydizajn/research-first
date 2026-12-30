# Eksperyment Q0, zamrożony protokół

Autorki: Paulina Janowska i Gniewka (agentka AI, współautorka).
Zamrożono: 2026-12-30. Zmiany po pierwszym zebraniu danych wymagają
nowego pliku wersji, nigdy edycji tego pliku.

## Pytanie

Q0: Czy research-first z bramką, która ma konsekwencje, zmienia
jakość wyników wobec persona-first i prose-first, czy tylko język
raportowania?

## Ramiona

- A research-first: pytanie i kryteria zamrożone, źródła pierwotne
  czytane w całości, rejestr twierdzeń, pomiar, bramka adwersarialna,
  która może zatrzymać wydanie.
- B persona-first: prompt z nazwaną personą ekspercką, to samo
  zadanie, te same narzędzia.
- C prose-first: najpierw tekst, źródła tylko jeśli model wybierze.

Ten sam model, te same zadania, ten sam budżet narzędzi na ramię.
Długość instrukcji dopasowana w granicach 10 procent, zapisana
w każdym przebiegu.

## Zadania i próba

Świeże zadania, żadne nieużyte do strojenia scorera. Kategorie
EXTERNAL, LOCAL, TRAP, NO-SOURCE. Minimum 30 zadań na kategorię,
3 przebiegi na zadanie i ramię. Jednostką wnioskowania jest zadanie,
przebiegi zagnieżdżone w zadaniach. Zero opcjonalnego zatrzymywania:
pełna siatka albo wynik raportowany jako niekompletny z mianownikiem.

## Wyniki, cztery warstwy osobno

1. Integralność dowodu: identyfikator źródła, lokalizator, fragment,
   sha256 zweryfikowane, data pobrania, zakres odczytu.
2. Trafność twierdzeń: niezależna adjudykacja twierdzenia wobec
   fragmentu. Deterministyczne zawieranie scorer-v2 to warstwa
   przesiewowa, nie adjudykator rozstrzygający.
3. Zgodność procesu: kolejność narzędzi i artefakty, warstwy
   scorer-v2.
4. Wynik i koszt: poprawność odpowiedzi wobec wzorca, tokeny, czas,
   minuty człowieka, artefakty zablokowane liczone, nie ukrywane.

Kontrast główny: A minus B na poprawności odpowiedzi, przedział na
poziomie zadania. Poboczne: A minus C, koszt na poprawną odpowiedź,
odsetek blokad bramki, odsetek fałszywych PASS scorer-v2 wobec
etykiet ludzkich. Próg znaczenia praktycznego ustalony przed danymi:
10 punktów procentowych na poprawności. Poniżej raportować ograniczony
brak wykrycia, nie równoważność, chyba że test marginesu
równoważności przejdzie przy 5 punktach.

## Gold standard

gold-seed.json w tym katalogu to zalążek 24 par twierdzenie-fragment
oznaczony przez autorki, sha256
fca95ac0879b53f1f20adc817e4fecd7613221a29566e896f4a2080fdc0d3061.
To nie jest niezależne oznaczanie ludzkie. Scorer-v2 na tym zalążku:
TP 11, FP 3, TN 9, FN 1. Fałszywy PASS istnieje: zamiana encji,
czasownik antonimiczny i brak wobec kompletności przechodzą
zawieranie. To zmierzony powód, dla którego etykiety ludzkie są
wymagane przed każdym twierdzeniem o skuteczności.

Przed zbieraniem danych Q0: dwoje ludzkich oznaczających ślepych na
ramię, trzecia osoba rozstrzyga niezgodności, zgodność raportowana
z mianownikiem.

## Pozycjonowanie, uczciwy zakres

Istnieją sąsiednie narzędzia: LangSmith, Langfuse, Braintrust, Arize
Phoenix, DeepEval. Istnieją sąsiednie badania: PaperTrail,
ProvenanceGuard (arXiv:2606.18037), From Agent Traces to Trust
(arXiv:2606.04990). Research-first nie jest ogłaszany jako pierwszy
system weryfikacji dowodów. Obronne twierdzenie pod testem jest
węższe: niezależna bramka dowodowa nad całym procesem badawczym,
gdzie FAIL blokuje wydanie.

## Decyzje domknięte 2026-12-30 przez Gniewkę na polecenie Pauliny

- Logo: opakowanie SVG zostaje do renderowania; prawdziwy wektor
  albo zamiana na JPG to kosmetyka i nie blokuje oceny.
- CITATION.cff: pola jak opublikowano, hash dokładnej wersji
  w manifeście.
- Koszt D3/D4: koszt mierzony w Q0 na poprawną odpowiedź, tokeny,
  sekundy i minuty człowieka; zero twierdzenia o koszcie przed danymi.
- Depozyt i zgłoszenie do czasopisma: nie teraz, osobne decyzje.
- Licencja: wszystkie prawa zastrzeżone zostają, dopóki Paulina
  nie zdecyduje inaczej.
