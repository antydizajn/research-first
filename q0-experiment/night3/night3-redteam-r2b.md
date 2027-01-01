# Redteam runda 2, reviewer B: sekcja nocna i abstrakt

Data: 2026-12-31. Zakres ataku wyłącznie: abstrakt i sekcja nocna.
Bity: `github-package/paper/manuscript.md` SHA-256
`fc08839494bbae2155baed2efae20f17b473c178f70269a2131b9eba019dd156`,
`github-package/paper/manuscript-pl.md` SHA-256
`15feab36a6ef29beb08887ca56be81b8fc7309112e70a649869daebe2e2cbc82`.
Hashe zgodne z zadaniem. Abstrakt: EN linie 16-79, PL linie 15-71.
Sekcja nocna: EN linie 629-761, PL linie 618-755.
Boot anchor `5c8b814c80cc0d59bb649f810ba2357ba328fe68859a03c96fba9d3ceb18eb60`:
BOOT_KERNEL_PASS.

Werdykt całości: **FAIL**. Znaczenie werdyktów per atak: FAIL znaczy, że atak
trafił i tekst wymaga naprawy. PASS znaczy, że tekst atak wytrzymał.
Wynik: 14 FAIL, 6 PASS na 20 ataków. Liczby mianowników i parytet liczbowy
trzymają. Padają: jedna arytmetyka wprost, koszt przedstawiony bez podłogi
protokołu i bez wykluczeń, nagłówek o rozdzielaniu ramion silniejszy niż
pomiar, oceny bez skali mimo zapisu skali oraz parytet semantyczny EN/PL
w kilku miejscach.

## Ataki

### 1. Parytet liczbowy EN/PL jako multizbiór - PASS

Pomiar: abstrakt EN i PL po 60 liczb, sekcja nocna EN i PL po 119 liczb,
różnice multizbiorów puste w obie strony po zamianie przecinka dziesiętnego
PL na kropkę. Cytat kontrolny EN: "0.5781" i PL: "0,5781". Żadna liczba nie
zgubiła się w tłumaczeniu. Parytet semantyczny to osobny atak numer 14.

### 2. Arytmetyka mianowników nocnych - PASS

Cytat EN: "each wave held 300 exchanges and each arm held 150 exchanges".
Rachunek: 75 zadań razy 4 ramiona to 300, 2 fale to 600, ramię 150.
Drugi test 40 razy 4 to 160, trzeci 16 razy 4 to 64. Średnie pilotażu:
35/64 to 0,5469, 37/64 to 0,5781, 27/64 to 0,4219 po zaokrągleniu.
83 to 50 plus 33, a 83/16 to 5,19 po zaokrągleniu. 48/40 to 1,20,
43/40 to 1,08 po zaokrągleniu. Tu tekst nie kłamie.

### 3. Połowa luki prozy, która połową nie jest - FAIL

Cytat EN: "Half of that earlier gap was a scorer artefact and half was a
number without coverage in the data."
Cytat PL: "Połowa tamtej luki była artefaktem programu oceniającego, a połowa
liczbą bez pokrycia w danych."
Własne liczby sekcji: 9 odpowiedzi oblało keyword w fali pierwszej, a
wcześniejszy rachunek drugiej fali 70 na 75 daje deficyt 5. Luka to 14,
złożona z 9 i 5. Żadna część nie jest połową. Plik przeliczenia mówi to
wprost: błąd 14 to 9 plus 5. Naprawa: zamienić połowy na 9 z 14 i 5 z 14
albo usunąć zdanie o połowach w obu językach.

### 4. Liczba, która według tekstu do sekcji nie wchodzi, a wchodzi - FAIL

Cytat EN: "A further 300 synthetic exchanges exist beside this test" oraz
"no number from them enters this section".
Cytat PL: "żadna liczba z nich do tej sekcji nie wchodzi".
Liczba 300 stoi w sekcji dwa zdania wcześniej. Zdanie jest dosłownie
fałszywe, choć intencja jest jasna. Naprawa: "no result number" po angielsku
i "żadna liczba wynikowa" po polsku, albo usunąć 300.

### 5. Nagłówek sekcji silniejszy niż pomiar - FAIL

Cytat EN: "The third changed the task pool and separated the arms on fresh
facts."
Cytat PL: "Trzecie zmieniło pulę zadań i rozdzieliło ramiona na świeżych
faktach."
Ta sama sekcja mówi niżej: "the baseline means and the research count are
not one common measure" oraz "16 tasks cannot carry a general claim".
Rozdzielenie ramion na wspólnej mierze nie nastąpiło, bo wspólnej miary
nie ma. Baseline rozdzielają się między sobą tylko opisowo, bez zakresu
niepewności. Nagłówek i pierwsze zdanie twierdzą więcej niż dowód pod nimi.
Naprawa: nagłówek o puli pod sufitem i wyniku research na innej mierze,
bez czasownika rozdzielania dla wszystkich ramion.

### 6. Fakty spoza pamięci modelu jako fakt, nie założenie - FAIL

Cytat EN: "16 fresh tasks about 2026 facts outside the model's memory".
Cytat PL: "16 świeżych zadań o faktach z 2026 roku spoza pamięci modelu".
Raport pilotażu sam nazywa część zadań przewidywalnymi: faworyt sprzed
odcięcia i historyczny wzorzec dały darmowe punkty, a warstwa braków była
za łatwa tam, gdzie brak był przewidywalny. Ścisłe sukcesy baseline 5, 6
i 2 na 16 też pokazują, że część odpowiedzi była osiągalna bez retrieval.
"Po dacie odcięcia" i "spoza pamięci" to nie to samo. Naprawa: zadania
o faktach z 2026 roku, w większości po odcięciu, z nazwaną częścią
przewidywalną.

### 7. Abstrakt zestawia dwie różne miary bez ostrzeżenia z sekcji - FAIL

Cytat EN: "put the best no-retrieval baseline at 0.5781 on a 4-check rubric,
below the 0.85 ceiling gate, while the retrieval arm answered the asked
target fact in 16 of 16 tasks".
Sekcja nocna ostrzega, że średnie baseline i rachunek research nie są jedną
wspólną miarą, a ramię research nie niosło pola niepewności. Abstrakt tego
ostrzeżenia nie niesie, więc czytelnik abstraktu dostaje porównanie 0,5781
przeciw 16 na 16 jako jedną skalę. Do tego punktacja research liczy tylko
fakt docelowy, bez sprawdzenia zakresu i pułapki, które baseline mogły
oblać. Naprawa: jedno zdanie w abstrakcie o braku wspólnej miary, w obu
językach, kosztem innego zdania.

### 8. Rachunek 83 to w 96 procentach podłoga protokołu - FAIL

Cytat EN: "Its bill was 83 tool calls, 50 searches and 33 opened sources,
which is 5.19 tool calls per target-correct answer".
Protokół ramienia research wymagał minimum 3 zapytań i 2 otwartych źródeł
na zadanie, czyli minimum 80 wywołań na 16 zadań. Z 83 wywołań tylko 3
wynikają z przebiegu, reszta z nakazu. Sekcja mówi "mandatory retrieval",
ale nie podaje minimum, więc 5,19 wygląda na zmierzoną wydajność, a jest
głównie ceną protokołu. Naprawa: podać podłogę 80 z 83 w sekcji i
w abstrakcie albo przestać nazywać to rachunkiem bez tego kontekstu.

### 9. Abstrakt podaje rachunek 83 bez wykluczeń z sekcji - FAIL

Cytat EN: "at a bill of 83 tool calls".
Sekcja przyznaje: "The 83 excludes 1 boot overhead call in that session, and
the gold retrieval behind the pilot is uncounted on the baseline side, so
the cost comparison is asymmetric in both directions."
Abstrakt nie niesie żadnego z tych wykluczeń. Czytelnik abstraktu widzi
pełny rachunek tam, gdzie sekcja widzi rachunek asymetryczny. Naprawa:
w abstrakcie "83 counted tool calls" i odpowiednik polski, albo dopisek
o wykluczeniach.

### 10. Znaki na poprawną odpowiedź bez znaków wyjść narzędzi - FAIL

Cytat EN: "In characters per correct answer, generic specificity cost
542.93, research cost 621.28, persona cost 688.63 and prose cost 784.58."
Te liczby to znaki promptu plus znaki odpowiedzi. Znaki wyjść narzędzi,
czyli treść pobrana przez research, nie wchodzą do rachunku. Ranking
stawia research jako drugie najtańsze ramię, choć to jedyne ramię z 43
zdarzeniami retrieval, których objętość jest niepoliczona. Zastrzeżenie
"Characters are a proxy, not tokens" nie nazywa tego wykluczenia.
Naprawa: nazwać składniki znaków i brak wyjść narzędzi w tym samym zdaniu,
albo usunąć ranking.

### 11. Koszt na poprawną przy suficie ukrywa koszt przyrostowy - FAIL

Cytat EN: "1.20 tool calls and 1.08 retrieval events per correct answer, and
gained 0 correct answers for them".
Przy zerowym przyroście poprawnych odpowiedzi koszt dodatkowej poprawnej
odpowiedzi jest nieokreślony, bo mianownik przyrostu to 0. Raport źródłowy
drugiego testu mówi to wprost, sekcja tego zdania nie przejęła. Dzielenie
przez 40 poprawnych, które baseline dostały bez narzędzi, rozcieńcza
rachunek. Naprawa: dopisać zdanie o nieokreślonym koszcie przyrostowym.

### 12. Koszt niezmierzony i rachunki w tym samym abstrakcie - FAIL

Cytat EN: "Cost is unmeasured too" oraz "Cost claim C9 stays undecided,
with 0 cost receipts to sum from".
Ten sam abstrakt podaje rachunek 83 wywołań, a sekcja nocna rachunki 48
wywołań i znaki na odpowiedź. Bez definicji receipt czytelnik dostaje
sprzeczność: koszt niezmierzony, zero dowodów kosztu i konkretne rachunki
obok siebie. Naprawa: rozróżnić w abstrakcie koszt pieniężny i czasowy,
niezmierzony, od policzonych wywołań i znaków.

### 13. Oceny 7,2 i 4,7 bez skali, mimo zapisu skali i wersji - FAIL

Cytat EN: "Someone has already rated this text twice: 7.2 and 4.7. We do not
know who rated it, on what scale or by what rubric".
Zapis protokołu nocnego mówi: "External ratings were 7.2/10 and 4.7/10".
Skala jest więc znana z własnego zapisu, a zewnętrzność ocen też.
Do tego oceny dotyczą wcześniejszego brzmienia, nie tekstu z sekcją nocną,
co łamie zasadę dokładnej wersji z końca abstraktu: "A verdict on an
earlier version covers that wording only." Naprawa: podać skalę 10,
zewnętrzność i wersję ocenianą, albo usunąć akapit.

### 14. Parytet semantyczny EN/PL - FAIL

Trzy rozjazdy w zakresie, każdy zmienia siłę twierdzenia.
EN: "cites quoted evidence for 0 of 9 attacks", PL: "cytuje dowód przy 0
z 9 ataków". Polski gubi "quoted", więc próg dowodu jest niższy.
EN: "This manuscript asserts neither about itself", PL: "Ten manuskrypt
niczego o sobie nie twierdzi". Angielski mówi o dwóch rzeczach, statusie
bramki i zgodzie, polski o niczym w ogóle, co jest fałszywe dla tekstu
z ujawnieniem autorstwa.
EN: "Two blind labellers from the same model", PL: "Dwie ślepe osoby
etykietujące z tego samego modelu". Polski nazywa model osobami, a "ślepe"
bez dopełnienia czyta się jak cecha wzroku, nie ślepota na etykiety.
Zasada pary z nagłówka każe ufać węższemu twierdzeniu do czasu naprawy,
więc te miejsca trzeba wyrównać, nie zostawić czytelnikowi.

### 15. Proweniencja liczb drugiego testu poza listą źródeł nocnych - FAIL

Cytat EN: "The research arm made 48 tool calls and 43 retrieval events
across its 40 exchanges".
Lista źródeł nocnych na końcu manuskryptu nazywa trzy pliki z hashami:
przeliczenie prozy, wyniki pilotażu i ramię research. Żaden nie niesie
liczb drugiego testu 48, 43 ani znaków 542,93 do 784,58. Czytelnik pakietu
nie ma drogi od tych liczb do źródła. Naprawa: dopisać źródło drugiego
testu z hashem albo oznaczyć liczby jako bez źródła w pakiecie.

### 16. Sufit bez wniosku o równości - PASS

Cytat EN: "A tie at the top of an easy test is not evidence that the arms
are equal on harder work."
Sekcja odmawia wniosku o przewadze i o stracie, nazywa wspólne ślepe punkty
jednej rodziny modelu i zerową liczbę ludzkich osób etykietujących.
To jest poprawna siła twierdzenia dla sufitu.

### 17. Rozjazd z Q0 nazwany wprost - PASS

Cytat EN: "Whoever calls either result a test of the ordering credits the
design with a mechanism it never switched on."
Sekcja sama rozbraja najgroźniejszą nadinterpretację: cztery ramiona
zamiast trzech kolejności, źródło w prompcie, retrieval na zadaniach bez
potrzeby retrieval. Atak o ukryty mechanizm nie trafia.

### 18. Scena w abstrakcie i jej arytmetyka - PASS

Cytat EN: "That campaign spent 4000 zloty and brought 31 orders" oraz
"It proves nothing."
4000/31 to 129,03, więc zatrzymanie powyżej 129 złotych jest zgodne
z rachunkiem średniego kosztu zamówienia. Scena jest oznaczona jako
wymyślona i niczego nie dowodzi. Jedyna szorstkość: "one order cost"
czyta się jak koszt marginalny, a rachunek działa dla średniej. To uwaga
stylu, nie błąd liczby.

### 19. Etykietujący z jednego modelu bez udawania niezależności - PASS

Cytat EN: "Two blind labellers from the same model agreed with each other
on 24 of 24 claim and fragment pairs."
Abstrakt od razu dodaje brak ludzkiej osoby etykietującej i rozjemczyni
oraz sporny status etykiet autorskich. Zgodność 24 na 24 nie jest sprzedana
jako prawda. Atak o ukrytą korelację nie trafia w abstrakcie, trafia tylko
w polskie słowo "osoby" z ataku 14.

### 20. Styl abstraktu przeciw własnej normie liczby - FAIL

Abstrakt EN ma 1050 słów, PL 959 słów. To rejestr, nie streszczenie.
Niesie skróty bez rozwinięcia w miejscu użycia: G01, G10, C9, kanon 1.2.0,
rejestry bramki. Własna norma z abstraktu żąda jednej obserwacji, zakresu
niepewności i zestawu porównań przed argumentem z liczby, a abstrakt daje
0,5781 z czterema miejscami po przecinku przy ziarnie rubryki 1/64, czyli
0,0156 na jedno sprawdzenie. Cztery miejsca udają precyzję, której pomiar
nie ma. Przyznanie, że liczbom opisowym brakuje zestawu porównań, nie
leczy precyzji pozornej. Naprawa: skrócić abstrakt, zaokrąglić średnie do
dwóch miejsc albo podać ułamek 37/64, rozwinąć albo usunąć skróty.

## Co naprawić najpierw

1. Połowy 9 i 5 z ataku 3, bo to błąd arytmetyki wprost.
2. Podłoga protokołu 80 z 83 i wykluczenia rachunku z ataków 8, 9, 10, 11,
   bo koszt jest osią twierdzenia C9.
3. Nagłówek o rozdzielaniu i brak wspólnej miary w abstrakcie, ataki 5 i 7.
4. Oceny ze skalą i wersją albo ich usunięcie, atak 13.
5. Wyrównanie parytetu semantycznego z ataku 14 i źródło drugiego testu
   z ataku 15.
6. Skrócenie abstraktu i precyzja liczb, atak 20.

Po naprawach potrzebny jest redteam na dokładnych nowych bajtach. Ten raport
nie daje PASS żadnej wersji po edycji.
