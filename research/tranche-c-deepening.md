> Nakładka depozytu, 2026-12-30: ten plik jest historycznym zapisem roboczym z datą, a jego twierdzenia i statusy zastępuje [rejestr twierdzeń manuskryptu w sekcji 8](../paper/manuscript-pl.md#8-ograniczenia-rejestr-twierdzeń-i-decyzje-otwarte). Czytaj go jako dowód przebiegu pracy, nie jako twierdzenie artykułu.

> Wersja angielska: [tranche-c-deepening-en.md](tranche-c-deepening-en.md). Polski oryginał jest źródłem; przy rozjeździe wygrywa wersja polska.

# Tranża C: patch-propozycja pogłębienia manuskryptu

Manuskrypt: paper/manuscript.md, wersja angielska, historyczny sha256 z chwili tranży,
15e7c525eb38382c6bac6a74cee4865f211bf947c82fbd4551dde574c6f33287,
przeczytany w całości, 411 linii. Manuskryptu nie edytowano, jedyną
pisarką jest koordynatorka. To jest propozycja patcha, nie patch
zastosowany i nie PASS bramki. Zastosowanie każdej propozycji zmienia
hash i wymaga nowego planu ataków kanonu bramki 1.2.0 na nowy hash.

Mianownik sekcji: 10 jednostek manuskryptu, Abstract, sekcje 1-8,
References. Propozycje: 10/10 jednostek, po jednej głównej propozycji
na jednostkę, z wariantem minimalnym tam, gdzie pełny insert grozi
przeciążeniem. Statusy C1-C12 bez podniesienia: każda propozycja
nazwa claimy, których dotyka, i ich status obecny z sekcji 8
manuskryptu, zachowany bez zmiany. Cytaty tylko z prac przeczytanych
w całości w tekście głównym według manuskryptu i notatek lektury
misji, z zakresem w tym samym zdaniu. Nazwy sekcji i inserty po
angielsku, raport po polsku.

Zasada pogłębienia: dodawać mianowniki, wyjątki, mechanizm i granice,
nie przymiotniki. Każda propozycja, która tylko wzmacnia ton, jest
dekoracją drugiego rzędu z sekcji 5 i ma zostać odrzucona przez
koordynatorkę bez żalu.

## Abstract

Kotwica: "Three gated artefacts, including our own priming pilot,
are reported with their FAIL verdicts in the text."

Propozycja: dopisać jedno zdanie zakresu dowodowego przed zdaniem
"This article does not prove the method", bo abstrakt niesie liczby
pilota, ale nie mówi, ile prac cytowanych stoi za resztą.

Insert EN: "The cited literature is seven preprints read whole in
main text, with appendix and supplement gaps named per work; none
carries demonstrated peer review in the material read."

Claimy: C2 mieszany, forma warunkowa nieporównawcza, nota korekty 2026-12-29, dawny zapis partial, C11 partial, bez zmiany. Ryzyko: abstrakt już
jest długi. Wariant minimalny: zamienić "Three gated artefacts" na
"Seven cited preprints read whole in main text and three gated
artefacts", bez nowego zdania.

## 1. Problem and working definition

Kotwica: "Research that cannot stop the prose is decoration with
citations."

Propozycja: po pięciu krokach operacyjnych dodać rozróżnienie trzech
awarii, które metoda ma rozdzielać, bo teraz definicja miesza
etykietę, treść i zatrzymanie w jeden ruch. To pogłębia C1 jako
definicję, status assumed bez zmiany, i przygotowuje falsyfikatory.

Insert EN: "Three failures are kept apart throughout. A label can
fail to add competence. Form can improve while content does not.
And a check can exist without stopping anything. Research-first
claims to address the third directly, the first by grounding, and
the second only by refusing to count form as content."

Claimy: C1 assumed, C2 mieszany, forma warunkowa nieporównawcza, nota korekty 2026-12-29, dawny zapis partial, C6 measured in narrowed form, bez
zmiany. Ryzyko: powtórka sekcji 2 i 5. Obrona: jedno zdanie na awarię,
mapa czytania, nie dowód.

## 2. Persona, conditionally: the theatre hypothesis

Kotwica: "Exceptions existed, low-knowledge personas more often
harmed, and a mismatched role produced refusals."

Propozycja: nazwać wyjątki i odmowy liczbą, bo "exceptions existed"
to dokładnie gładka pustka, którą artykuł atakuje. Z notatek lektury
Basil i in., arXiv:2512.05858v1, tekst główny przeczytany w całości:
wyjątki Gemini 2.0 Flash w MMLU-Pro i Young Child w GPQA, odmowy
Gemini 2.5 Flash średnio 10,56 z 25 prób przy roli niedopasowanej.

Insert EN: "The exceptions are named in the paper and stay
exceptions: one model on MMLU-Pro and a low-knowledge persona on
GPQA. A mismatched role did worse than fail quietly; in one model
it produced refusals in a mean of 10.56 of 25 trials. The authors'
conclusion, in scope, is that "for difficult factual questions of
the kind captured by GPQA Diamond and MMLU-Pro, assigning an expert
persona is not a reliable way to improve accuracy"."

Claimy: C2 mieszany, forma warunkowa nieporównawcza, nota korekty 2026-12-29, dawny zapis partial, forma silna wycofana jako twierdzenie, które stawiamy, nie odrzucona ani obalona, nota korekty 2026-12-29, bez zmiany. Cytat 25 słów
z Discussion and Conclusion pracy przeczytanej, zakres w zdaniu.
Ryzyko: nazwy modeli starzeją się szybko. Obrona: to mianownik
wyjątku, nie ranking modeli, i tak ma zostać oznaczone.

Druga, mniejsza propozycja do tego samego akapitu Xiao, nota
korekty 2026-12-29 runda 8: nie dopisywać dawnego p_adj 1,0 dla
agregatu 4,390 kontra 4,382, bo ten pakiet nie pokazuje składu
rodziny porównań, testu ani poziomu za tą wartością po korekcie,
więc jest wycofana jako wynik i niecytowana; dopisać tylko, że
testu równoważności dla pary agregatu tu nie cytujemy, więc
"barely moved" nie jest równoważnością. Nota korekty 2026-12-29
runda 9 w miejscu: pary Xiao w notatkach lektury nie mają etykiet
warunków w zapisie czytanym tutaj, więc z par nie wolno cytować
kierunku głębi, klarowności ani agregatu, a cytat niżej zostaje
claimem pracy z atrybucją, nie kierunkiem z par. Claim C8 measured,
bez zmiany. Cytat z pracy: "role prompting systematically increases
expertise depth while reducing clarity", arXiv:2605.29420v1,
przeczytana w całości, 623/623 linii według notatek lektury.

## 3. Grounding the role: person, artefact, and our own pilot

Kotwica, wycofana jako cytowalny udział, nota korekty
2026-12-29 runda 11: dawne brzmienie kotwicy twierdziło
udział retrieval w zysku. Ten udział jest wycofany i nie jest
wynikiem: manuskrypt nie cytuje liczb kontrastu retrieval,
zakres BM25 15 do 17 na 20 nie ma tu jednostki ani reguły
selekcji, klucz jest częściowo z tego samego korpusu,
a przewaga destylacji nad retrieval zostaje nierozstrzygnięta,
więc ugruntowanie zostaje nierozstrzygnięte.

Propozycja: dodać mianowniki mimeo, bo sekcja cytuje wniosek autora,
ale nie pokazuje, jak cienki jest układ. Z notatek lektury Kassis,
arXiv:2609.00453v1, 4216/4216 linii: filtr cytatów odrzucił 41/311
spanów, w E4 mimeo 20/20 single-record przy BM25 15-17/20 i kluczu
częściowo z korpusu, agent sam otwierał skill w 5/16 przebiegów.

Insert EN: "The denominators are small and say so. The quotation
filter rejected 41 of 311 spans. On 40 questions the compiled skill
scored 20 of 20 on single-record items where BM25 retrieval scored
15 to 17 of 20, with the key partly drawn from the same corpus, so
the comparison is partly circular. The agent opened the skill
itself in only 5 of 16 runs, which is the invocation problem in
miniature: a grounded artefact that is not opened grounds nothing.
The author's boundary stands: "The evidence supports mimeo as a
compact, inspectable reference on a person, not as a demonstrated
transfer of their judgment.""

Claimy: C3 measured with limits, pilot not result, C4 pointed
against in strong form, bez zmiany. Ryzyko: liczby E4 mogą brzmieć
jak wsparcie destylacji. Obrona: kołowość klucza w tym samym
zdaniu, wniosek autora jako ostatnie zdanie akapitu.

## 4. The gate against the author

Kotwica: "Effectiveness waits for a registry of opportunities and
validation outside the model family and the author team."

Propozycja: nazwać rejestr konkretnie, polami, bo teraz to życzenie.
Rejestr przed zdarzeniem, nie przegląd po fakcie: bramka, która
zadziałała, jest niewidoczna w przeglądzie wstecznym.

Insert EN: "The registry is specified here so that its absence is
checkable: one row per artefact entering the gate, written before
the verdict, with artefact hash, frozen plan hash, mandatory
classes, denominator executed over planned, verdict per attack
with quoted evidence, disposition, and a later audit field that
stays empty until an audit outside the gate fills it. Effectiveness
is then a rate over registered opportunities, including the PASS
rows a later audit overturns, not a count of remembered stops."

Claimy: C5 measured in three cases, not effectiveness, C7 measured
in simulated testbed as analogy, bez zmiany. Ryzyko: specyfikacja
rejestru brzmi jak wdrożenie. Obrona: "specified here", "absence is
checkable", zero twierdzenia, że rejestr istnieje.

## 5. Decoration of the second order

Kotwica: "The principle transfers as design, labelled as analogy:
agreement is assurance only when the checker can see something the
agent cannot."

Propozycja: dodać granice analogii z tej samej pracy, bo sekcja
cytuje 95 procent i 3,1 procent, ale nie mówi, co się dzieje przy
wyrównanych false rejections ani pod atakiem adaptacyjnym. Z notatek
lektury Xia, arXiv:2611.15363v1, tekst główny 846/846 linii,
supplement nieczytany: przy matched false rejections luka 2,1 punktu
z przedziałem przez zero, atak adaptacyjny po poprawce przepuścił
20 procent, phase-label errors 12 procent dla bramki niezależnej.

Insert EN: "The same paper bounds the analogy. At matched false
rejection rates the gap between the contaminated checker and the
independent gate closed to 2.1 points with an interval through
zero. An adaptive attack after the fix still passed 20 percent of
dangerous states, and phase-label errors were the independent
gate's weakest point at 12 percent. Independence of evidence is
therefore a design requirement with a price and a residual hole,
not a spell. In the author's words, in that testbed: "Agreement
between an agent and its checker is assurance only when the
checker can see something the agent cannot.""

Claimy: C6 measured in narrowed form, C7 measured in simulated
testbed, analogy, bez zmiany. Ryzyko: trzy nowe liczby z jednego
testbedu. Obrona: każda z zakresem testbedu, wniosek słabszy niż
obecny, nie mocniejszy.

## 6. Cost and limits of the ordering

Kotwica: "Claim C9, that the ordering is worth its cost, is
therefore inconclusive."

Propozycja: dodać szablon rachunku kosztu jako pola do wypełnienia,
bez ani jednej wymyślonej liczby, bo "not measured" bez szablonu
nie mówi czytelnikowi, co dokładnie jest niezmierzone. Koszty
cząstkowe z lektury już są w sekcji: Qiu i Gill około 4,5 raza
tokenów zero-shot na jednym benchmarku, Xia 22 procent false
rejections, obie prace przeczytane w całości w tekście głównym.

Insert EN: "A cost account that could settle C9 names, per mission:
coordination tokens and calls, substantive tokens and calls,
attacks planned and executed, false completions caught before
deposit, false rejections of sound artefacts, repair rounds to a
passing hash, and the counterfactual price of the error that would
have shipped. Until those fields exist for comparable missions,
partial multipliers from the literature, about 4.5 times the tokens
for adversarial review on one benchmark in Qiu and Gill,
arXiv:2608.18167v1, read whole, and 22 percent false rejections for
the independent gate in Xia, arXiv:2611.15363v1, main text read
whole, are prices of parts, not of the ordering."

Claimy: C9 niezmierzone, bez testu kosztu, nota korekty 2026-12-29, dawny zapis inconclusive, C10 assumed with design support, bez
zmiany. Ryzyko: szablon pól to ceremonia na papierze i ta obrona
nie przechodzi. Nota korekty 2026-12-29: pola kosztu są tylko
szablonem pól, nie falsyfikatorem C9 i nie raportem z wdrożenia.
Bez cen konwersji, formuły korzyści i progu nie istnieje wynik,
który C9 obala, więc nazwa falsyfikatora dla tych pól jest
wycofana w tym miejscu.

## 7. The market, and this article about itself

Kotwica: "A purposive sample of 12 pages cannot carry those claims,
and this article does not ask it to."

Propozycja: jedna tabela rekonsyliacji próby rynkowej, bo liczby
38, 12, 11, 8, 7, 5 i 2 są rozrzucone po sekcji 2 i 7 i czytelnik
nie może ich zsumować bez pracy, którą artykuł każe robić innym.
Tabela tylko z liczb już w manuskrypcie, zero nowych danych.

Insert EN, tabela: triage records 38 with duplicates; purposive sample 12; opened
whole 11 of 12; offers or sales advice pages 8, of which opened
whole 7, paid offers 5, advice pages 2, metadata only 1; other
pages 4, one GitHub profile, one university page, one counterexample
course, one article arguing against the offers. Podpis: "Counts reconcile
to the sample, not to the market." Nota korekty 2026-12-29 runda 12 poza insertem: dawna etykieta demaskowania schematu w insercie jest wycofana, przypisywała sprzedawcom wspólny zamysł, którego zapis źródła nie niesie, a 38 pozycji triage stoi teraz z kwalifikatorem duplikatów.

Claimy: C11 partial from a purposive sample, C12 contradicted as
proof, bez zmiany. Ryzyko: tabela nadaje próbce pozór cenzusu.
Obrona: podpis tabeli mówi wprost, że rekonsyliacja dotyczy próby.

## 8. Limitations, claim ledger and decisions open

Kotwica: "Claim ledger, status at writing."

Propozycja: ledger jako tabela z kolumnami claim, status, evidence,
what would change it, zamiast akapitu, bo akapit C1-C12 jest
najtrudniejszym miejscem manuskryptu do audytu, a audytowalność
jest tezą artykułu. Statusy przepisane bez zmiany, kolumna zmiany
tylko z warunków wycofania już nazwanych w sekcjach 1, 3, 4 i 6, nota korekty 2026-12-29: Q0a do Q0d są propozycjami niekompletnymi bez stwierdzonych progów, nie falsyfikatorami gotowymi do biegu, a plan badań trzyma trzy datowane zdania falsyfikatorów o 3 z Q0 do Q6, 0 reguł decyzyjnych wśród trzech, żadne tam dla Q0, Q5 ani Q6.

Wiersze, statusy w sile rejestru manuskryptu, nota
korekty 2026-12-29, dawne brzmienie measured i partial
w tej datowanej propozycji zastąpione: C1 assumed jako
definicja, norma zatrzymania stwierdzona jako norma,
gwarancja niezmierzona; C2 jakościowa hipoteza
warunkowa, moderatorzy nazwani, bez granicy operacyjnej
ani marginesu, forma silna wycofana jako twierdzenie,
które stawiamy, nie odrzucona ani obalona; C3 tylko
eksploracyjny dowód pilota, ugruntowanie
nierozstrzygnięte; C4 nierozdzielone w pilotażu, każde
twierdzenie o udziale w zysku wycofane, w tym udział
słabszy; C5 trzymane po raportowanych audytach FAIL
w trzech przypadkach, żaden jako zapisany werdykt pod
obecnym kanonem, skuteczność niezmierzona i przyczynowość
niedowiedziona; C6 ryzyko projektowe, bez twierdzonego
własnego przypadku bramki słów kluczowych; C7 pokazane
jako słabe w symulowanym środowisku testowym, transfer
analogią i hipotezą; C8 błąd z nazwanymi instancjami;
C9 niezmierzone, bez testu kosztu i bez kompletnego
projektu kosztu; C10 assumed, bez falsyfikatora jeszcze
dla żadnego poziomu; C11 obserwowane jako 4 z 7 stron
sklasyfikowanych wprost w próbie celowej; C12 odmówione
jako dowód, dopuszczalne tylko jako studium przypadku. Kolumna "what would change it" przykładowo: C3, authoritative
experiment 6 data version, fresh briefs, judge outside generator
family; C5, registry of opportunities with later audit field;
C9, cost account fields from section 6 on comparable missions.

Claimy: C1-C12 wszystkie, 12/12, bez podniesienia żadnego. Ryzyko:
tabela zamraża statusy w formie, która wygląda na werdykt bramki.
Obrona: nagłówek "status at writing" zostaje, tabela nie dodaje
kolumny PASS.

## References, works read whole in main text

Kotwica: "Own artefacts cited as case study, reported by the author
with ledgers in the mission folder, FAIL verdicts in the text"

Propozycja: ujednolicić adnotacje statusu lektury przy każdej z 7
pozycji, bo teraz część ma "Main text read whole", część nie ma nic,
a sekcja 8 mówi, że cytowane są tylko prace przeczytane w całości
w tekście głównym. Jedna forma: wersja, data, zakres lektury, luka
appendix albo supplementu nazwana albo "no gap named".

Claimy: C8 measured in cited preprints, C11 partial, bez zmiany.
Ryzyko: adnotacja "no gap named" może być fałszywa dla pozycji,
których luk koordynatorka nie sprawdziła w tej tranży. Warunek
zastosowania: koordynatorka weryfikuje każdą adnotację przeciw
notatkom lektury przed wstawieniem, inaczej propozycja upada
w całości, nie częściowo.

## Kolejność zastosowania, rekomendacja

Najpierw sekcja 8, tabela ledgera, bo ona dyscyplinuje resztę.
Potem sekcje 2, 3 i 5, mianowniki z prac przeczytanych, bo to
pogłębienie dowodowe, nie redakcyjne. Potem sekcje 4 i 6,
specyfikacje rejestru i rachunku kosztu. Na końcu Abstract, sekcja 1,
sekcja 7 i References, bo to porządek i rekonsyliacja. Każde
zastosowanie to nowy hash manuskryptu i nowy plan ataków kanonu
1.2.0, klasy a-e w całości, depozyt nadal BLOCKED do decyzji
o autorstwie per dzieło z Pauliną.

## Granice tej tranży

Propozycje 10/10 jednostek, claimy dotknięte C1-C12, podniesień
statusu 0/12. Cytaty z prac przeczytanych: Basil i in.
arXiv:2512.05858v1, Xiao i in. arXiv:2605.29420v1, Kassis
arXiv:2609.00453v1, Xia arXiv:2611.15363v1, każda z zakresem
w zdaniu propozycji. Qiu i Gill arXiv:2608.18167v1 cytowani liczbą
kosztu z manuskryptu i notatek, bez cytatu słownego. PRISM
arXiv:2603.18507v1 i Principled Personas arXiv:2508.19764v1 bez
nowych cytatów w tej tranży, bo notatki lektury w ręku tej tranży
nie niosą ich dokładnych spanów ani etykiet warunków PRISM, etykiety są nieobecne w zapisie pakietu, nie nieuzgodnione w notatkach, kierunek PRISM tylko z tytułu i abstraktu, bez liczby, nota korekty 2026-12-29, a cytat z pamięci byłby dokładnie
awarią, którą artykuł opisuje. Manuskrypt nietknięty, hash do
weryfikacji po zapisie tego pliku.

---

[Powrót do indeksu badań](README.md#polski)
