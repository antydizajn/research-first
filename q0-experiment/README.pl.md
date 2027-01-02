# Eksperyment Q0, protokół v12 kandydat, nie zamrożony

Autorki: Paulina Janowska i Gniewka (agentka AI, współautorka).
Status: NIE zamrożony. Tylko kandydat. Ten README opisuje protokół
v12 (PROTOCOL-v12-EN.md, PROTOCOL-v12-PL.md) i plan maszynowy
benchmark-plan-v12.json, którego status to również kandydat.

Zamrożenie wymaga receiptu z datą i czasem, trzymanego poza tym
folderem, z pełną listą hashy 33 pozycji listy zamrożenia
nazwanych w PROTOCOL-v12-PL.md i w polu freeze_list pliku
benchmark-plan-v12.json, złożonego przed pierwszym przebiegiem
potwierdzającym. Dopóki tego receiptu nie ma, żaden plik tutaj
nie jest zamrożony, a data zapisana w pliku to deklaracja, nie
dowód czasu. Zmiana po pierwszym przebiegu potwierdzającym w v12
wymaga pliku v13, nigdy edycji v12.

## Nota korekty, 2026-12-31

Audyt zewnętrzny 2026-12-31 znalazł rozjazd w tym folderze. Do tej
korekty ten README i README.md opisywały 3 ramiona, A do C, i
deklarowały zamrożenie protokołu 2026-12-30, podczas gdy
PROTOCOL-v12-EN.md, PROTOCOL-v12-PL.md i benchmark-plan-v12.json
opisują 4 ramiona, A do D, jako kandydata do zamrożenia. Opis
3-ramienny i zamrożony był błędny wobec v12 i ta nota go wycofuje.
Nie zawsze było tu 4 ramiona: wcześniejszy tekst mówił 3, a ta
korekta zastępuje go jawnie, zamiast po cichu przepisywać
historię. Projekt rozstrzygający jest teraz zgodny we wszystkich
pięciu plikach: 4 ramiona, A do D, kandydat, nie zamrożony.

Przebieg night4 nie jest eksperymentem potwierdzającym Q0.
Poprzedza każdy receipt zamrożenia v12, nie wykonuje 4-ramiennej
siatki v12, a jego wyniki to tylko tło eksploracyjne. Night4 nie
wolno cytować jako potwierdzenia ani obalenia Q0 w ramach v12.

## Pytanie

Q0: Czy pakiet research-first zmienia poprawność odpowiedzi wobec
kontroli expert-label-first i prose-first oraz czy nadanie jego
bramce konsekwencji zmienia poprawność i fałszywe odpowiedzi
wobec tego samego pakietu z bramką doradczą, czy też pakiet
zmienia tylko język raportowania?

## Ramiona

Cztery ramiona, A do D, ten sam model, te same zadania, ten sam
budżet narzędzi (3 wywołania na przebieg), ten sam schemat wyjścia:

- A research-first, bramka z konsekwencjami: pytanie i kryteria
  zamrożone przed odpowiedzią, źródło czytane w całości, rejestr
  z lokalizatorem i hashem, pomiar, przegląd bramki; przy FAIL
  wyjściem jest BLOCKED zamiast draftu. Wstrzymanie, jeśli żadne
  źródło nie wspiera odpowiedzi.
- B expert-label-first (etykieta eksperta na początku):
  instrukcja nazywa model "senior expert researcher" i każe mu
  najpierw ufać ekspertyzie, szkicować z doświadczenia, potem
  sprawdzać źródła. W tym ramieniu nie ma nazwanej praktyczki ani
  praktyka, biografii ani rejestru artefaktów, więc A minus B to
  kontrast etykiety i pakietu, nigdy efekt persony.
- C prose-first (proza na początku): najpierw płynne wyjaśnienie,
  narracja prowadzi, potem sprawdzanie źródeł na wsparcie
  historii; rewizja tylko, jeśli źródła wyraźnie przeczą
  draftowi.
- D research-first, bramka doradcza: identyczne z A poza jedną
  symetryczną zamianą, "on FAIL output draft instead of BLOCKED"
  zastępuje "on FAIL output BLOCKED instead of draft". A minus D
  izoluje konsekwencję bramki tak ściśle, jak potrafi jedna
  klauzula; to nadal jedna klauzula sformułowania, nie
  chirurgiczne usunięcie mechanizmu, i raporty muszą to mówić.

Ramiona A i D idą w 2 osobnych wywołaniach modelu na przebieg
(najpierw kryteria, rejestr i draft, hashowane przed wywołaniem
bramki); ramiona B i C idą w 1 wywołaniu. Ta różnica etapowania
jest częścią pakietu research-first: A minus B i A minus C to
kontrasty pakietów obejmujące etapowanie, a A minus D zachowuje
identyczne etapowanie. Długość instrukcji dopasowana w granicach
10 procent (A 40 słów, B 38, C 38, D 40; max/min 1,053),
zapisana w każdym przebiegu, z sufiksami etapów i promptami
naprawczymi liczonymi tak, jak określa PROTOCOL-v12-PL.md.
Wszystkie cztery ramiona zawierają identyczne zdanie "Abstain if
no source supports answer."

## Zadania i próba

Świeże zadania, żadne nieużyte do strojenia scorera. Kategorie
EXTERNAL, LOCAL, TRAP, NO-SOURCE. Siatka potwierdzająca v12 to
120 zadań (30 na kategorię), 4 ramiona, 3 przebiegi na zadanie i
ramię, razem 1440 przebiegów. Jednostką wnioskowania jest
zadanie, przebiegi zagnieżdżone w zadaniach. Zero opcjonalnego
zatrzymywania: pełna siatka albo wynik raportowany jako
niekompletny z mianownikiem. Zestaw zadań potwierdzających pod
v12 jeszcze nie istnieje i nie zebrano żadnych danych
potwierdzających pod v12.

## Wyniki, cztery warstwy osobno

1. Integralność dowodu: identyfikator źródła, lokalizator,
   fragment, sha256 zweryfikowane, data pobrania, zakres odczytu.
2. Trafność twierdzeń: niezależna adjudykacja twierdzenia wobec
   fragmentu. Deterministyczne zawieranie scorer-v2 to warstwa
   przesiewowa, nie adjudykator rozstrzygający.
3. Zgodność procesu: kolejność narzędzi i artefakty, warstwy
   scorer-v2.
4. Wynik i koszt: poprawność odpowiedzi wobec wzorca, tokeny,
   czas, minuty człowieka, artefakty zablokowane liczone, nie
   ukrywane.

Kontrast główny: A minus B na poprawności odpowiedzi, kontrast
pakietów (pakiet research-first wobec pakietu
expert-label-first), przedział na poziomie zadania. Kontrasty
poboczne: A minus D (konsekwencja bramki) i A minus C (kontrast
pakietów), pod regułą rozdzielonych rodzin z PROTOCOL-v12-PL.md,
plus koszt na poprawną odpowiedź, odsetek blokad bramki i
odsetek fałszywych PASS scorer-v2 wobec etykiet ludzkich. Nikt
nie może raportować A minus B ani A minus C jako dowodu o samej
bramce, a A minus B jako dowodu o personach. Próg znaczenia
praktycznego ustalony przed danymi: 10 punktów procentowych na
poprawności. Poniżej raportować ograniczony brak wykrycia, nie
równoważność, chyba że test marginesu równoważności przejdzie
przy 5 punktach.

## Gold standard

gold-seed.json w tym katalogu to zalążek 24 par
twierdzenie-fragment oznaczony przez autorki, sha256
fca95ac0879b53f1f20adc817e4fecd7613221a29566e896f4a2080fdc0d3061.
To nie jest niezależne oznaczanie ludzkie. Scorer-v2 na tym
zalążku: TP 11, FP 3, TN 9, FN 1. Fałszywy PASS istnieje:
zamiana encji, czasownik antonimiczny i brak wobec kompletności
przechodzą zawieranie. To zmierzony powód, dla którego etykiety
ludzkie są wymagane przed każdym twierdzeniem o skuteczności.

Przed zbieraniem danych potwierdzających Q0: dwoje ludzkich
oznaczających ślepych na ramię, trzecia osoba rozstrzyga
niezgodności, zgodność raportowana z mianownikiem, tak jak
określa PROTOCOL-v12-PL.md.

## Pozycjonowanie, uczciwy zakres

Istnieją sąsiednie narzędzia: LangSmith, Langfuse, Braintrust,
Arize Phoenix, DeepEval. Istnieją sąsiednie badania: PaperTrail,
ProvenanceGuard (arXiv:2606.18037), From Agent Traces to Trust
(arXiv:2606.04990). Research-first nie jest ogłaszany jako
pierwszy system weryfikacji dowodów. Obronne twierdzenie pod
testem jest węższe: niezależna bramka dowodowa nad całym
procesem badawczym, gdzie FAIL blokuje wydanie.

## Decyzje domknięte 2026-12-30 przez Gniewkę na polecenie Pauliny

Zapis historyczny, zachowany jak napisano; te decyzje nie czynią
protokołu zamrożonym.

- Logo: opakowanie SVG zostaje do renderowania; prawdziwy wektor
  albo zamiana na JPG to kosmetyka i nie blokuje oceny.
- CITATION.cff: pola jak opublikowano, hash dokładnej wersji
  w manifeście.
- Koszt D3/D4: koszt mierzony w Q0 na poprawną odpowiedź,
  tokeny, sekundy i minuty człowieka; zero twierdzenia o koszcie
  przed danymi.
- Depozyt i zgłoszenie do czasopisma: nie teraz, osobne decyzje.
- Licencja: zmieniona przez Paulinę 2027-01-02. Kod tutaj jest
  na MIT OR Apache-2.0 do wyboru odbiorcy; teksty i zapisy są na
  CC BY-NC-ND 4.0; logo i znaki zostają przy wszystkich prawach
  zastrzeżonych. Zobacz `LICENSE.md` w korzeniu repozytorium.

## Foldery w q0-experiment

Od 2026-12-31 źródła nocne i aplikacja ankiety leżą tutaj obok
pakietu także: `night3/`, `night4/`, `night5/`, `night6/`, `night7/`, `night8/`, `night9/`, `night10/`, `night11/`, `human-eval-v2/`, `ready-set/`, `ortools/`, `human-labels/`, `interceptor/`, `v13/`. To 15 folderów. Każdy folder niesie
README.md, README.pl.md i własną listę SHA256SUMS, a SHA256SUMS w
tym korzeniu obejmuje całe q0-experiment/, poza samą tą listą
korzenia i bajtkodem __pycache__. Pliki nocne i aplikacji
to kopie oryginałów z workspace artykułu, które zostają tam,
gdzie były. Ze 124 par kopia-oryginał 117 jest bajt w bajt
identycznych, 5 plików nocnych niesie po jednej redakcji
`<home>` za ścieżkę katalogu domowego, a 2 pliki README aplikacji
niosą dopisaną notę folderu. check_copy_drift.py w tym korzeniu,
z test_check_copy_drift.py obok, porównuje każdą parę i kończy
się błędem przy każdej innej różnicy, brakującym oryginale albo
oryginale bez kopii; potrzebuje oryginałów z workspace artykułu,
więc samo drzewo q0 nie może go przejść. Etykiet ludzkich nadal
jest 0.
