# Night3 redteam 2 - reviewer niezależny

Data: 2026-12-31, po 02:57 CET. Zakres: dokładne bajty, bez edycji pakietu.

- `github-package/paper/manuscript.md`
  sha256 `97b814521207d6c0b7feeee77a5b7a80140750aaa92136267ef901f9e2cc2273`
- `github-package/paper/manuscript-pl.md`
  sha256 `3aa0ec248aaf6814fdb619d99fdc73fd5e29f69dd786524fe18d5dd53b973c76`

Hashe zweryfikowane narzędziem przed lekturą i zgodne z briefem.
Werdykt per atak: PASS znaczy obrona w bajtach trzyma i atak nie ląduje.
FAIL znaczy atak ląduje na tych bajtach. Cytaty z numerami linii wersji EN,
chyba że zaznaczono PL.

## 1. Styl AI slop - FAIL

Tekst nie ma em dasha ani generycznych przejść, ale ma inny podpis maszynowy:
litanię zaprzeczeń i zastrzeżeń w krótkim, równym rytmie. Mediana zdania to
12 słów EN i 11 słów PL, a abstrakt EN ma 996 słów, PL 904 słowa. Abstrakt
o długości artykułu nie jest streszczeniem, jest drugim manuskryptem.

> "Descriptive counts in this article lack that set, and analogy numbers in
> section 5 lack it too." (EN 32-33)

> "Gate effectiveness is unmeasured. Cost is unmeasured too." (EN 65)

> "History is what they are." (EN 974)

Każde twierdzenie dostaje tę samą klatkę: brak, luka, mianownik, status,
niezmierzone. Po kilkunastu stronach zastrzeżenie przestaje nieść informację
i staje się rytuałem. Największy akapit ma około 889 słów EN. Czytelnik nie
dostaje hierarchii: scena wymyślona, pilotaż bez danych, sąsiedzi rynkowi
i rejestr twierdzeń ważą w prozie prawie tyle samo. To jest forma bez
mechanizmu zastosowana do własnego tekstu, dokładnie ryzyko z sekcji 5.

Obrona częściowa: liczby są konkretne, a zdania nie są coachingowym
manifestem. Nie ratuje to czytelności. Artykuł o dyscyplinie dowodu nie może
mieć 996 słów abstraktu i nazywać tego dyscypliną.

## 2. Mimicry-lab na końcu - FAIL

W bajtach obu manuskryptów słowo mimicry występuje 0 razy. Nie ma receiptu,
trybu ani wyniku lintu. Sam skill nie ma trybu artykułu akademickiego:
router kończy się na postach, scenach i sprzedaży, a korpusy Walaszka,
Larry'ego i Włatców są wprost zakazane dla rejestru akademickiego
i formalnego. Przepuszczenie tego tekstu przez mimicry-lab na końcu może
więc dać tylko dwie rzeczy: lint anty-slopowy albo zepsucie rejestru
ludzkimi literówkami i rytmem sceny. Pierwsze nie jest certyfikatem,
drugie jest szkodą.

Pomiar wykonany w tym redteamie, tryb POST jako neutralny pomiar, nie tryb
publikacji: lint PL zwraca PASS bez FAIL, ale z ostrzeżeniami
`abstract_value_cluster` (11 rdzeni), `sentence_window_risk` 4,1724 przy
progu 0,8444, `sentence_window2_risk` 6,2626 przy progu 1,308,
`crisis_semantic_meta`, pięcioma ostrzeżeniami o kwotach i `long_for_mode`
przy 120553 znakach. Lint EN zwraca PASS z `abstain_non_polish`, czyli
wstrzymuje ocenę. Według samego skilla wynik ma zakres REGISTER_RISK_ONLY
i publish_authority NONE.

> "AI disclosure: Gniewka is an AI agent and a co-author of this work."
> (EN 11)

Ujawnienie jest poprawne i to jest jedyna część transakcji mimicry-lab,
która tu pasuje. Twierdzenie, że mimicry-lab na końcu domknął ten artykuł,
byłoby fałszywe na tych bajtach: brak trybu, brak receiptu, ostrzeżenia
w lincie i abstencja dla EN.

## 3. Polski rejestr - FAIL

Polszczyzna jest w większości czysta, z feminatywami i przecinkiem
dziesiętnym, ale rejestr pęka na kalkach i niespójności terminów.
Najgorszy przykład jest w jednym akapicie, obok poprawnych form z abstraktu:

> "Odpowiedzi gold to etykiety zastępcze z 1 sesji, labellerzy
> ludzcy liczyli 0, 3 ramiona baseline napisano w 1 sesji przed
> pobraniem gold, a zadania mierzą pakiet dostępu do retrieval plus
> instrukcji research na świeżych faktach." (PL 732-735)

W abstrakcie te same osoby to "osoby etykietujące" (PL 63), tu nagle
"labellerzy", "baseline", "gold" i "retrieval" bez odmiany i bez wyjaśnienia.
Do tego: "nocne tranże" (PL 703) to kalka z angielskiego tranche,
"siedzi przed szkicem" (PL 1127) to kalka z sits before the draft,
"przyjechało w prompcie" (PL 688), "uderzyły w sufit" (PL 63),
"kompletność rejestrów stoi na BLOCKED" (PL 957) i "tekst główny" jako
main text w całym tekście. Liczby 4000, 6000 i 1000 stoją bez separatora
tysięcy, wbrew polskiej typografii.

> "retrieval nie kupiło nic i nadal wystawiło rachunek." (PL 678)

To zdanie jest żywe, ale podmiotem jest angielski rzeczownik. Tekst, który
uczy nazywania osób i artefaktów, nie może sam zostawiać połowy aparatu
po angielsku i liczyć na to, że czytelnik zgadnie rejestr. Albo terminy są
nazwane i odmieniane po polsku, albo artykuł przyznaje, że polska wersja
jest przekładem roboczym. Obecnie twierdzi równość wersji (PL 7-9).

## 4. Slogan w pozycji twierdzenia - FAIL

Tekst broni się w jednym miejscu i przegrywa w trzech innych. Obrona:

> "The form and content slogan is a metaphor here. This article gives no
> common scale for form and content." (EN 272-273)

To jest poprawne. Ale tytuł i definicja stawiają slogan tam, gdzie czytelnik
bierze go za wynik:

> "# Research-first: evidence before claims" (EN 1)

> "Evidence precedes the claim." (EN 97-98)

> "## 5. When the method itself can become form without mechanism" (EN 976)

A rejestr twierdzeń nazywa to samo C6 inaczej:

> "- C6, form without consequences: given as a design risk" (EN 1178)

Mechanism i consequences to nie synonimy. Sekcja 5 mówi o formie bez
mechanizmu, rejestr o formie bez konsekwencji, PL powtarza rozjazd:
"formą bez mechanizmu" (PL 959) kontra "forma bez konsekwencji" (PL 1166).
Slogan dryfuje między sekcją a rejestrem, który ma go trzymać. Do tego
"false theatre" (EN 86-87) i "a discipline we can describe, not an advantage
we have measured" (EN 726) pracują jako hasła marki, zanim jakikolwiek
pomiar je udźwignie. Artykuł sam przyznaje, że przewaga jest niezmierzona,
więc tytuł nie może brzmieć jak ustalenie. Może brzmieć jak norma, ale
wtedy ma to powiedzieć w tytule albo w pierwszym akapicie, nie w sekcji 8.

## 5. Koszt C9 - FAIL

C9 jest uczciwie nazwane niezmierzonym, ale zakres zera jest węższy, niż
czytelnik ma prawo zrozumieć, a tekst drukuje liczby kosztowe obok.

> "So C9 stays undecided. The count of cost receipts we can sum from is 0,
> and a sum built on 0 receipts would be invention, so we print no total."
> (EN 1063)

Zakres tego zera to tylko trzy rejestry bramki w JSONL (EN 1057-1061).
Tymczasem ten sam artykuł podaje rachunek testu nocnego:

> "Its bill was 83 tool calls, 50 searches and 33 opened sources, which is
> 5.19 tool calls per correct answer against 0 for every baseline arm."
> (EN 736-738)

i koszt w znakach z dwoma miejscami po przecinku:

> "generic specificity cost 542.93, research cost 621.28, persona cost
> 688.63 and prose cost 784.58." (EN 680-682)

Wywołania narzędzi są dowodem kosztu w zwykłym języku. Twierdzenie o zerze
dowodów kosztu trzyma tylko po cichym zawężeniu zakresu do rejestrów
bramki, a zdanie z zerem tego zawężenia nie niesie. Do tego fałszywa
precyzja: 542,93 znaku na poprawną odpowiedź przy suficie, gdzie zysk
wynosił zero, wygląda jak pomiar, a jest arytmetyką proxy. Reguła
blokująca dokłada własne ryzyko:

> "A BLOCKED account yields zero total and zero cost decision." (EN 1067)

Zero sumy czyta się jak koszt zero. Brak sumy i suma zerowa to różne
rzeczy, a tekst, który wszędzie indziej pilnuje mianowników, tu je miesza
w jednym zdaniu. C9 jako status trzyma. C9 jako komunikat dla czytelnika
nie trzyma.

## 6. Bramka BLOCKED - PASS

Atak: BLOCKED jest używane jako tarcza wiarygodności, a manuskrypt
w pakiecie github omija własną bramkę. Obrona w bajtach trzyma, bo tekst
rozdziela trzy rzeczy, które czytelnik mógłby zlać: kompletność rejestrów,
status tego manuskryptu i decyzję o depozycie.

> "Completeness of the gate registers stands at BLOCKED for 3 of 3
> registers, and the latest PASS in each register cites quoted evidence
> for 0 of 9 attacks, so no PASS is claimed from them for this text
> either." (EN 717-720)

> "This manuscript asserts neither about itself." (EN 74-75)

> "BLOCKED stops deposit, submission, publication and promotion" (EN 967)

> "A PASS label without quoted evidence proves nothing here, and we claim
> no PASS from these registers." (EN 974)

To jest spójne: rejestry są niekompletne, PASS nie jest twierdzony,
manuskrypt nie podejmuje decyzji o depozycie i nazywa spór o słabsze
rozumienie BLOCKED po imieniu (EN 962-970). Resztkowe ryzyko jest
komunikacyjne, nie logiczne: słowo BLOCKED znaczy też werdykt rachunku
kosztu w sekcji 6, więc jedno słowo niesie trzy werdykty. Czytelnik spoza
projektu zleje je w jedno. To jest koszt nazewnictwa, nie dziura w bramce.
Na tych bajtach atak nie ląduje.

## 7. Oceny 7,2 i 4,7 - FAIL

Akapit jest uczciwy w intencji i wadliwy w wykonaniu:

> "Someone has already rated this text twice: 7.2 and 4.7. We do not know
> who rated it, on what scale or by what rubric, because the material we
> can cite does not say." (EN 702-704)

> "We print both numbers because hiding the lower one would flatter the
> text, and we argue from neither." (EN 705-707)

Trzy problemy. Po pierwsze, "someone rated twice" sugeruje jedną osobę
oceniającą dwa razy, a tekst nie wie nawet tego. Po drugie, liczby bez
skali, rubryki i mianownika ocen łamią własną normę artykułu: liczba bez
zestawu porównań nie ma wchodzić do argumentu, a tu wchodzi do tekstu
i kotwiczy czytelnika, choćby deklaratywnie bez argumentu. Po trzecie,
nie wiadomo, ile ocen w ogóle istniało i dlaczego te dwie. Dwie liczby
wybrane z nieznanego zbioru to selekcja, a artykuł w innych miejscach
odrzuca wyniki właśnie za nieznaną selekcję. Uczciwość performatywna nie
zastępuje proweniencji. Albo oceny dostają źródło, skalę i mianownik,
albo wypadają. W obecnej formie są wewnętrzną notatką misji wklejoną
w artykuł.

## 8. 1000 stron - FAIL

> "We did not read 1000 pages cover to cover. Full texts were opened
> across the night tranches, and the viewed fraction of each text was
> partial, counted in lines viewed against lines extracted in each
> tranche record." (EN 710-713)

> "A page count built from that material would invent a denominator, so
> no page total is claimed here." (EN 713-714)

Drugie zdanie jest poprawne i to jest cała obrona. Pierwsze nie trzyma.
Czytelnik nie wie, skąd wzięło się 1000, bo cel misji nie jest w artykule
nazwany. Zaprzeczenie bez agregatu zaprasza do wniosku o skali: nie
1000, ale pewnie dużo. Tekst ma liczniki linii per tranża i nie podaje
żadnej sumy obejrzanej części, więc jedyna liczba w akapicie to ta
zaprzeczona. To jest dokładnie mechanizm, który artykuł krytykuje
u innych: liczba bez mianownika robi wrażenie, a zastrzeżenie robi
alibi. Albo akapit podaje policzalną sumę linii obejrzanych wobec
wyciągniętych, albo 1000 wypada i zostaje samo przyznanie luk z Aneksu A,
które już istnieje i wystarcza.

## Werdykt łączny

7 FAIL, 1 PASS na 8 ataków. Epistemiczna obrona trzyma tam, gdzie tekst
rozdziela statusy i odmawia twierdzenia: bramka BLOCKED. Nie trzyma tam,
gdzie tekst robi to, co krytykuje: slogan w tytule, liczby bez mianownika
w ocenach i stronach, zero kosztu o cichym zakresie, slogan dryfujący
między sekcją a rejestrem C6, polszczyzna z kalkami i abstrakt na 996 słów.
Mimicry-lab nie może tego domknąć, bo nie ma trybu dla tego rejestru,
a jego lint daje ostrzeżenia i abstencję, nie certyfikat.

Najtańsze naprawy, w kolejności: wyciąć oceny 7,2 i 4,7 albo dać im
proweniencję; wyciąć 1000 albo dać sumę linii; ujednolicić C6 do jednej
formy sloganu; zawęzić zdanie o zerze dowodów kosztu do rejestrów bramki
w samym zdaniu; poprawić PL 732-735 i kalki; skrócić abstrakt do jednej
trzeciej. Żadna z tych napraw nie wymaga nowego pomiaru. Wszystkie są
edycją, a edycja zmienia hash i wymaga nowej rundy bramki, co artykuł sam
stwierdza w EN 73-78.
