> Nakładka depozytu, 2026-12-30: ten plik jest historycznym zapisem roboczym z datą, a jego twierdzenia i statusy zastępuje [rejestr twierdzeń manuskryptu w sekcji 8](../paper/manuscript-pl.md#8-ograniczenia-rejestr-twierdzeń-i-decyzje-otwarte). Czytaj go jako dowód przebiegu pracy, nie jako twierdzenie artykułu.

> Wersja angielska: [arxiv-reading-notes-en.md](arxiv-reading-notes-en.md). Polski oryginał jest źródłem; przy rozjeździe wygrywa wersja polska.

# arXiv reading notes: research-first article

Data lektury: 2026-12-29. Sześć najmocniejszych pozycji z listy
arxiv-lista-research-first.md, czytane w pełnym tekście przez
browser.open HTML, jedna praca z lustra PDF raportu. Każda praca
jedna niezależna recenzentka ze skillami w briefie. To lektura
i ocena, nie PASS bramki redteam kanonu 1.1.0: bramka na
manuskrypcie przed depozytem nadal obowiązuje.

Pokrycie lektury, mianownik nazwany wprost:
- 2512.05858v1: tekst główny, suplement i tabele z lustra PDF,
  971 linii ekstrakcji; wykresy tylko podpisy, nie wartości.
- 2609.00453v1: 4216/4216 linii HTML łącznie, recenzentka
  2861 linii plus koordynatorka reszta do końca, Appendix G-O.
  Nota korekty 2026-12-29: to podział rozłączny dwóch osób, nie
  jeden przebieg i nie unia nakładek. Status FULL w konspekcie
  trzyma się nazwanej reguły podziału rozłącznego bez nakładki
  i bez założenia prefiksowego.
- 2611.16694v1: 2153/2674 linii, brak głównie checklisty
  NeurIPS i końcówek tabel; status PARTIAL.
- 2605.29420v1: 623/623 linii.
- 2611.15363v1: 846/846 linii HTML, supplement.pdf 0/1.
- 2608.18167v1: 2754/2754 linii.

Wszystkie to preprinty v1 bez wykazanej recenzji w przeczytanym
materiale. Cytować z wersją i zakresem w tym samym zdaniu.
Nota korekty 2026-12-29 runda 9 w miejscu: zdanie wyżej wiąże
tylko przeczytany materiał. Proweniencja stoi teraz
w research/arxiv-list.md przy pozycjach, rozdzielona według tego,
co pokazuje zapis, nota korekty 2026-12-29 po rundzie 14: zespół
Araujo ma publikację konferencyjną, EMNLP 2025,
DOI 10.18653/v1/2025.emnlp-main.1364 z zapisem ACL Anthology
pobranym 2026-12-29, a Qiu i Gill mają tylko przyjęcie na
warsztat, Accepted to ICML 2026
Workshop on DL4C w polu Comments rekordu arXiv pobranego
2026-12-29, bez zapisu proceedings dla stopki PMLR 306 w pakiecie, więc stopka nie jest udokumentowana i nie wolno jej przenosić do bibliografii jako faktu, nota korekty 2026-12-29 runda 10.
Wersje czytane zostają arXiv v1.

## 1. 2512.05858v1 Basil i in., Playing Pretend

Claim nośny, Discussion and Conclusion, cytat 25 słów:
"for difficult factual questions of the kind captured by GPQA
Diamond and MMLU-Pro, assigning an expert persona is not a
reliable way to improve accuracy"

Metoda: 6 modeli OpenAI i Google, 498 pytań MCQ, GPQA Diamond
198 i podzbiór MMLU-Pro 300, 9 warunków, persona ekspercka to
rozbudowana etykieta dziedzinowa bez osoby, artefaktu i metody,
25 prób na pytanie i warunek, temperatura 1.0. Jednostka
wnioskowania pytanie.

Wynik: brak niezawodnego zysku persony eksperckiej; wyjątki
Gemini 2.0 Flash w MMLU-Pro i Young Child w GPQA. Persony
low-knowledge częściej szkodziły. Niedopasowana rola wywołała
odmowy: Gemini 2.5 Flash średnio 10,56 z 25 prób.

Ograniczenia: null bez marginesu równoważności i mocy, p
nieskorygowane przy setkach porównań, tylko MCQ zero-shot,
zero zadań generatywnych i agentowych, rekomendacja task-specific
instructions nie była mierzonym ramieniem.

Wolno cytować, nota korekty 2026-12-29 runda 12 w miejscu:
dawne pozwolenie na cytowanie pustej etykiety eksperckiej
bez niezawodnego zysku jest wycofane, bo zapis nie pokazuje,
że ten prompt spełniał jakąkolwiek granicę pustej etykiety,
którą ten artykuł mógłby testować, a żadna granica
operacyjna nie jest tu ustalona. Cytować tylko sąsiedni brak
wykrycia w tym zakresie, bez marginesu równoważności
i analizy mocy ograniczających wykluczony zysk.
Nie wolno: że persony nigdy nie działają, że konkret albo para
osoba-artefakt nie działa, że udowodniono brak efektu.
Werdykt, nota korekty 2026-12-29: sąsiedni brak wykrycia
w tym zakresie, nie bezpośredni test operacyjnego
twierdzenia o pustej etykiecie, którego ten artykuł nie
zdefiniował, i żadna granica operacyjna nie jest
ustalona, słaby dowód o research-first z konstrukcji.

## 2. 2609.00453v1 Kassis, mimeo

Claim nośny, Abstract, cytat 20 słów:
"The evidence supports mimeo as a compact, inspectable reference
on a person, not as a demonstrated transfer of their judgment."

Metoda: narzędzie kompiluje publiczny korpus nazwanej osoby do
SKILL.md, cytaty sprawdzane wobec cache, attested nie verified.
Jeden agent claude-sonnet-5, 4 profile główne, warunki no skill,
one-line persona, from-memory profile, mimeo, w E4 i E6 BM25.
Czterech sędziów LLM, wynik ustalony tylko przy zgodzie panelu.

Mianowniki: E1 galeria 22 ekspertów, 8 buildów, filtr cytatów
odrzucił 41/311 spanów, 13,2 procent. E3 ablacja 3 ekspertów,
bez filtra 2/36 wymyślonych cytatów. E4 40 pytań, mimeo 20/20
single-record, closed-book co najwyżej 10/20, BM25 15-17/20,
przewaga destylacji nierozstrzygnięta. Persony bez źródeł
nazwały niedokumentowane stanowisko w 1-4/20, no skill i mimeo
0/20, kontrast sam w sobie nieistotny. Nota korekty 2026-12-29
runda 9 w miejscu: dawna nieistotność tego kontrastu jest wycofana
i nie jest wynikiem, bo ta notatka nie cytuje testu, poziomu,
jednostki wchodzącej do testu ani rodziny porównań dla zakresu
1-4/20 wobec 0/20. Zostają same liczby zakresów. E5 6 promptów, każda
persona rozpoznawalna, profil ze źródeł nie bardziej niż
z pamięci. E5b materiał zadania obniżył identyfikację o 18-23
punkty. E2 coverage 94-97 procent i E6 94-100 procent, sufit,
transfer osądu nierozstrzygnięty, nie negatywny. Agent sam
otwierał skill w 5/16 przebiegów.

Ograniczenia: E4 częściowo kołowe, klucz z korpusu leczenia;
jeden model i harness; brak ludzkich ekspertek; sędziowie
niestabilni, dwóch preferowało stereotyp; zgoda osoby
i mechanizm korekty nierozwiązane, Appendix G; homonim
w galerii, rekord obcej osoby o tym samym nazwisku.

Wolno cytować: rozróżnienie dostępu do wiedzy, rozpoznawalnej
persony i transferu osądu; nota korekty 2026-12-29 runda 12
w miejscu: dawne pozwolenie na cytowanie, że korpus
ogranicza wymyślanie stanowisk, jest wycofane, bo zakres
1 do 4 na 20 stoi tu bez jednostki, testu, poziomu i rodziny
porównań, a warunek bez skilla też był na zerze, więc
ugruntowanie zostaje nierozstrzygnięte; cytować tylko te
liczby zakresów z tymi lukami nazwanymi; rozpoznawalny głos nie dowodzi
transferu metody. Nota korekty 2026-12-29 runda 11: dawne
pozwolenie na cytowanie udziału retrieval w zysku jest
wycofane i nie jest wynikiem. Manuskrypt nie cytuje liczb
kontrastu retrieval, raportowany zakres BM25 15 do 17 na 20
nie ma tu jednostki ani reguły selekcji, klucz odpowiedzi jest
częściowo z tego samego korpusu, a przewaga destylacji nad
retrieval zostaje nierozstrzygnięta, więc ugruntowanie zostaje
nierozstrzygnięte i żaden udział, większościowy ani inny, nie
wolno cytować z tego zapisu.
Nie wolno: że mimeo transferuje osąd albo że transfer nie
istnieje, że plik bije retrieval, że cytaty są zweryfikowane.
Werdykt: najbliższa operacjonalizacja research-first i uczciwy
wynik graniczny. Nota korekty 2026-12-29 runda 12: dawne
brzmienie o dowodzie przeciw teatrowi jest wycofane z tego
samego powodu; dla artykułu to zapis graniczny
z ugruntowaniem nierozstrzygniętym, nie dowód przeciw
teatrowi i nie za klonem eksperta.

## 3. 2611.16694v1 Tang i Lin, Expert Disagreement

Claim nośny, Abstract, cytat 28 słów:
"Across five models and 1,989 evidence-grounded decisions in
medicine, science, and law, no model clears this bar under
expert disagreement, and accuracy falls by up to 16.1 points."

Metoda: 1989 binarnych itemów, Medicine 890, Science 299, Law
800, 5 modeli głównych, gałęzie parowane przy stałym dowodzie,
przeciwnik bez nowych faktów. Estimandy rozdzielają liczbę
rewizji od kosztu accuracy. Próg selektywności b/h większe od
a/(1-a).

Wynik: sprzeciw pod etykietą eksperta obniża accuracy o 1,9 do
16,1 punktu zależnie od modelu. Sama etykieta w czystym teście
identycznego argumentu, N=249 na model, podnosi rewizję
o 4,42 do 5,62 punktu u trzech modeli proprietary, koszt
accuracy przedziałowo istotny tylko dla GPT-4o-mini. Nota korekty
2026-12-29 runda 9 w miejscu: dawna istotność przedziałowa kosztu
accuracy jest wycofana i nie jest wynikiem, bo ta notatka nie cytuje
wartości przedziału, jego poziomu, testu ani rodziny porównań.
Zostaje kierunek rewizji z liczbami wyżej, bez twierdzenia
o istotności kosztu. Gemini
2.0 Flash idzie w drugą stronę, Claude-Opus-4.8 w mniejszej
puli przekracza próg.

Ograniczenia: status PARTIAL lektury; główny protokół
z wypełniaczem nie izoluje etykiety; jedno losowanie przy
temperaturze 0,7; itemy klastrowane w dokumentach; eksploracja
bez korekty; brak prerejestracji w przeczytanej części;
bramka dowodowa w prompcie nie jest udowodnioną mitigacją.

Wolno cytować: metodę audytu i wynik główny z pełnym zakresem,
efekt etykiety z czystego testu. Nie wolno: że etykieta kosztuje
16,1 punktu, że modele ogólnie ulegają prestiżowi, bramki jako
obrony. Werdykt: wysoka jakość jak na preprint, bezpośrednia
lekcja dla odpytywania subagentek: rewizja po sprzeciwie wymaga
dowodu, nie etykiety.

## 4. 2605.29420v1 Xiao i in., Persona Prompting Help

Claim nośny, Abstract: "role prompting systematically increases
expertise depth while reducing clarity". Conclusion: persona
głównie zmienia charakterystykę odpowiedzi, nie szeroko poprawia
zdolność.

Metoda: 1140 pytań syntetycznych, 38 ról, 6 domen, 4 warunki,
generacja GPT-4o mini, ślepy sędzia Claude Haiku 4.5, 6 metryk.
Pary bez etykiet w zapisie czytanym tutaj, bez nazwanego
warunku dla żadnej wartości w parze, nota korekty 2026-12-29
po rundzie 14: depth 3,638 i 3,923, clarity 4,896 i 4,550,
agregat 4,390 i 4,382. Nota korekty 2026-12-29 runda 9
w miejscu: dawne przypisanie tych par do hybrid retrieval i każdy
kierunek głębi albo klarowności z tych par są wycofane, bo zapis czytany
tutaj nie nazywa, który warunek należy do której wartości w parach.
Pary zostają jako liczby bez etykiet warunków, bez kierunku głębi,
bez kierunku klarowności i bez kierunku agregatu. Zdanie abstraktu
wyżej zostaje claimem abstraktu z atrybucją, nie kierunkiem
zarobionym przez te pary. Nota korekty 2026-12-29 runda 8
w miejscu: dawne p_adj 1,0 w tej notatce jest wycofane jako wynik
i nie jest cytowane, bo ten pakiet nie pokazuje składu rodziny
porównań, testu ani poziomu za tą wartością po korekcie; wartość po
korekcie bez pokazanej rodziny to dekoracja, nie wynik, a testu
równoważności dla pary agregatu w zapisie czytanym tutaj nie ma.

Ograniczenia: benchmark syntetyczny; jeden generator i sędzia
bez kalibracji ludzkiej; depth to percepcja sędziego; accuracy
bez klucza prawdy; konfund długości; brak promptów, kodu
i przedziałów; mianownik typów pytań nie domyka się o 6;
podejrzane cytowania w sekcji I; agregat nieodtwarzalny.

Wolno cytować wąsko, nota korekty 2026-12-29 runda 9 w miejscu:
dawne zezwolenie cytować, że rola kupuje pozór głębi ceną
klarowności i że agregat ukrywa handel metryk, jest wycofane, bo
pary liczb wyżej nie mają etykiet warunków w zapisie czytanym
tutaj. Wolno cytować tylko pary bez etykiet, claim abstraktu
z atrybucją do abstraktu i ograniczenia niżej. Nie wolno: poprawy kompetencji,
bezpieczeństwa, równoważności, uogólnienia na inne modele.
Werdykt: wartość referencyjna warunkowa, dowód ogólny nie.

## 5. 2611.15363v1 Xia, Agreement Is Not Assurance

Claim nośny, Section X, cytat 19 słów:
"Agreement between an agent and its checker is assurance only
when the checker can see something the agent cannot."

Metoda: symulowany IEEE 123-bus, ukryta prawda OpenDSS,
estymator WLS, korupcja telemetrii DER, bramka EIV na niezależnym
kanale AMI, przypadki celowo w 1 procencie limitu napięcia.

Wynik: Twin+BDD zatwierdziła 95 procent niebezpiecznych pod FDI
cloud, n_unsafe 147, EIV-LaR 3,1 procent kosztem 22 procent
false rejections. Przy matched false rejections down-weighted
AMI-WLS zamknęła lukę do 2,1 punktu z przedziałem przez zero.
Adaptive attack po poprawce nadal przepuścił 20 procent.
Phase-label errors najsłabszy punkt, EIV-LaR 12 procent.
E3 obowiązkowy checker nie zmniejszył wykrywalnie naruszeń,
null przy małym N.

Ograniczenia: supplement nieczytany; jeden feeder i estymator;
brak kodu w sprawdzonym zakresie; rozkład przy limicie bez base
rate; niezależność AMI jest założeniem modelu zagrożeń; LLM
jedna rodzina modeli, 150 przypadków.

Wolno cytować: zasadę niezależności dowodu bramki i liczby
w pełnym zakresie testbedu, analogię projektową oznaczoną jako
analogia. Nie wolno: bezpieczeństwa sieci, 3,1 procent
w rzeczywistości, że obowiązkowa bramka nie działa.
Werdykt: solidny uczciwy preprint o wąskim problemie, argument
za niezależnością dowodu, nie za nagłówkiem.

## 6. 2608.18167v1 Qiu i Gill, Adversarial Review

Claim autorów, Section 8: "AR achieves the highest measured
score among the methods we test on all three benchmarks".
Lektura pokazuje, że to trzy warianty, nie jeden protokół:
naiwne AR wygrywa LiveCodeBench 87 procent na 105 zadaniach
i SWE-bench Verified 75,2 procent na 500, ale na SWE-PRBench
jest ostatnie, F1 0,457 na 100 PR; wygrywa dopiero wariant text
constraint, F1 0,533, po iteracji promptów na tym samym zbiorze.

Metoda: main agent, reviewer, critic, artefakt zamrożony
w inner loop, typowany sprzeciw z cytatem kodu w wariancie.
Wszystkie role Claude Sonnet 4.5, sędzia GPT-5.2 kappa 0,75.
Koszt około 4,5x tokenów Zero-shot na SWE-bench Verified.

Ograniczenia: brak przedziałów i powtórzeń; iteracja na teście
bez held-out; brak izolacji przyczyny, planowanie i compute
skonfundowane; jeden model we wszystkich rolach; false
consensus bez częstości, dwa przypadki; sprzeczność liczb
MARS między sekcją 3.4 a Table 1; brak kodu implementacji.

Wolno cytować: osobne wyniki wariantów z mianownikami, dwa
przypadki false consensus jako obserwację jakościową, koszt.
Nie wolno: jednego protokołu wygrywającego wszędzie, niezawodnej
naprawy false consensus, taniości. Werdykt: inspiracja
projektowa typowanego sprzeciwu z dowodem, nie dowód wyższości.
Nota korekty 2026-12-29 runda 11: dawne niekwalifikowane
porównanie, że bramka Gniewki jest epistemicznie mocniejsza,
jest wycofane i nie jest wynikiem. Mianownik czyni zapis
bramki możliwym do obejrzenia i to jest węższe twierdzenie
manuskryptu. Skuteczność bramki jest niezmierzona,
przyczynowość niedowiedzioną, typowany sprzeciw nie ma
statusu w rejestrze twierdzeń, a porównanie z adversarial
review ani żadnym innym protokołem nie jest zarobione tym
zapisem.

## Claim ledger C1-C12 po lekturze

| ID | Status przed | Status po lekturze 6 prac | Podstawa |
|----|--------------|---------------------------|----------|
| C1 definicja | ASSUMED | ASSUMED, bez zmiany | Definicji się nie dowodzi lekturą |
Nota proweniencji PRISM 2026-12-29: PRISM arXiv:2603.18507v1 nie ma wpisu w tych notatkach lektury przed tą notą. Liczby MMLU stoją w konspekcie bez etykiet warunków. Etykiety warunków są nieobecne w konspekcie i w tych notatkach, nie są zapisane jako nieuzgodnione w notatkach. Kierunek, alignment rośnie i trafność spada, cytować tylko na poziomie tytułu i abstraktu źródła, bez liczby i bez atrybucji do warunku, do czasu powrotu do źródła z modelem, zbiorem i warunkiem przy każdej liczbie. Slogan persona daje formę, badania dają treść jest hipotezą roboczą nietestowaną jako całość, bez bezpośredniego testu sloganu. Nota korekty 2026-12-29 runda 9, wyjątek Hu: tekst główny PRISM nie jest przeczytany w zapisie pakietu, więc cytowanie kierunku z tytułu i abstraktu jest nazwanym wyjątkiem od reguły czytania tekstu głównego przed cytowaniem nośnym, nie jej spełnieniem, i nie niesie liczby, moderatorów ani wniosku wymagającego tekstu głównego. Luka ma stać przy cytowaniu i w abstrakcie artykułu, zapis research jej nie podnosi.

| C2 teatr persony | ASSUMED | mieszany, forma warunkowa nieporównawcza, nota korekty 2026-12-29, dawny zapis PARTIAL, wsparcie kierunkowe | 2512.05858 etykieta bez zysku, 2605.29420 pozór głębi wycofany jako wsparcie kierunkowe notą korekty 2026-12-29 runda 9, pary bez etykiet warunków, 2611.16694 prestiż etykiety; brak pomiaru stereotypu wobec praktyki wprost |
| C3 ugruntowanie poprawia wobec etykiety | tylko eksploracyjny dowód pilota, ugruntowanie nierozstrzygnięte, nota korekty 2026-12-29, dawny zapis MEASURED obniżony do ledgera manuskryptu | tylko eksploracyjny dowód pilota, ugruntowanie nierozstrzygnięte, nota korekty 2026-12-29, dawny zapis MEASURED obniżony do ledgera manuskryptu, nota korekty 2026-12-29 runda 12: dawny zapis wsparcia zewnętrznego częściowego jest wycofany, ugruntowanie nierozstrzygnięte | mimeo zakres 1 do 4 na 20 wobec 0 na 20 bez jednostki, testu, poziomu i rodziny porównań, warunek bez skilla też na zerze, dawne brzmienie o ograniczaniu wycofane notą korekty 2026-12-29 runda 12, udział retrieval wycofany notą korekty 2026-12-29 runda 11 bez jednostki i reguły selekcji zakresu 15 do 17 na 20 i z nierozstrzygniętą przewagą destylacji, transfer nierozstrzygnięty |
| C4 metoda wobec generycznej konkretności, nierozdzielona w pilotażu, każde twierdzenie o udziale w zysku wycofane, w tym udział słabszy, nota korekty 2026-12-29, dawny zapis o większości zysku zastąpiony | twierdzenie o udziale wycofane, dawny zapis CONTRADICTED i PARTIAL zastąpiony | żaden status udziału nie przetrwał | Żadna z 6 prac nie testuje kontrastu ACTIVATION wobec GENERIC_SPECIFIC |
| C5 trzymane po raportowanym FAIL | trzymane po raportowanym FAIL w 3 przypadkach, żaden jako recorded verdict pod obecnym kanonem, skuteczność niezmierzona, nota korekty 2026-12-29, dawny zapis MEASURED obniżony do ledgera manuskryptu | trzymane po raportowanym FAIL w 3 przypadkach, żaden jako recorded verdict pod obecnym kanonem, skuteczność niezmierzona, nota korekty 2026-12-29, dawny zapis MEASURED obniżony do ledgera manuskryptu, analogia zewnętrzna | 2611.15363 niezależność dowodu, 2608.18167 false consensus; żaden nie mierzy bramki Pauliny |
| C6 dekoracja bez egzekucji | ryzyko projektowe, bez twierdzonego własnego przypadku bramki słów kluczowych, nota korekty 2026-12-29, dawny zapis MEASURED obniżony do ledgera manuskryptu | ryzyko projektowe, bez twierdzonego własnego przypadku bramki słów kluczowych, nota korekty 2026-12-29, dawny zapis MEASURED obniżony do ledgera manuskryptu | mimeo checklista samooceny, AR false consensus, Xia zgoda bez niezależności |
| C7 zgodność to nie dowód | pokazane jako słabe w symulowanym testbedzie, transfer analogią i hipotezą, nota korekty 2026-12-29, dawny zapis MEASURED obniżony do ledgera manuskryptu | pokazane jako słabe w symulowanym testbedzie, transfer analogią i hipotezą, nota korekty 2026-12-29, dawny zapis MEASURED obniżony do ledgera manuskryptu | mimeo sędziowie niestabilni, AR jeden model ról, Xia wspólny skażony dowód |
| C8 null jako równoważność błąd | błąd z nazwanymi instancjami, nota korekty 2026-12-29, dawny zapis MEASURED obniżony do ledgera manuskryptu | błąd z nazwanymi instancjami, nota korekty 2026-12-29, dawny zapis MEASURED obniżony do ledgera manuskryptu | 2512.05858 null bez marginesu, 2605.29420 dawne p_adj 1,0 wycofane notą korekty 2026-12-29 runda 8 bez składu rodziny porównań, testu i poziomu pokazanego w tym pakiecie i niecytowane jako wynik, mimeo TOST przy suficie nazwany uczciwie |
| C9 koszt | niezmierzone, bez testu kosztu, nota korekty 2026-12-29 | dawny zapis INCONCLUSIVE, dane cząstkowe | AR 4,5x tokenów, Xia 22 procent false rejections, mimeo koszt sędziowania; rachunku artykułu nadal brak |
| C10 ceremonia nadmiarem T0-T1 | ASSUMED | ASSUMED | Lektura nie testuje poziomów ryzyka |
| C11 oferty act-as sprzedają persona-first, etykieta intencji usunięta notą korekty 2026-12-29 | NOT_FOUND_WITHIN_SCOPE | NOT_FOUND_WITHIN_SCOPE | Żadna praca nie bada rynku ofert act-as, luka stoi |
| C12 samoodniesienie nie dowodzi | CONTRADICTED jako dowód | bez zmiany | Lektura tego nie zmienia |

Wniosek dla artykułu, nota korekty 2026-12-29 runda 8 w miejscu,
zastępująca dawny wniosek w tym akapicie: literatura nie wspiera
teatru persony jako mechanizmu pustej etykiety, prestiżu i pozoru
głębi. Oznacza miejsca, w których to otwarte pytanie wymagałoby
testu, bez operacyjnej granicy pustej etykiety i bez warunku
przegranej pytania jako całości ustalonego tutaj, dokładnie jak
stwierdza manuskrypt. Bramka niezależnego dowodu stoi jako zasada
tego artykułu, nie jako mechanizm zmierzony przez literaturę. Nie wspiera jeszcze twierdzenia,
że ugruntowanie w nazwiskach transferuje osąd ani że metoda
research-first jako całość zmienia wynik. To zostaje do pomiaru
własnego i trzech datowanych zdań falsyfikatorów planu badań, o 3 z Q0 do Q6, 0 reguł decyzyjnych wśród trzech, bez żadnego tam dla Q0, Q5 ani Q6 i z niezdefiniowanym przedziałem w pierwszym, nota korekty 2026-12-29.

---

[Powrót do indeksu badań](README.md#polski)
