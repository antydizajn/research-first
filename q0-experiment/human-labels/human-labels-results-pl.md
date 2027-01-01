# Gotowe ludzkie etykiety: kalibracja scorera i audytora, 2026-12-31

Protokół zamrożony przed predykcjami: human-labels-protocol.md. Źródła
i licencje: human-labels-sources.md. Surowe metryki:
human-labels-results-raw.txt, odtwarzane przez human-labels-score.py.
Granica: cudze ludzkie etykiety nie są etykietami naszych odpowiedzi.
To kalibruje narzędzia na cudzym materiale. Nie waliduje odpowiedzi
ramion ani kolejności.

## Deterministyczny komponent scorera, ludzkie etykiety AVeriTeC

adjudicate_support z zamrożoną regułą agregacji, fragmenty tylko
answers[].answer, na puli 468 twierdzeń (dev minus 32 ready-set):
accuracy 152 na 468, 0,3248, kappa Cohena 0,0329, przedział bootstrap
95 procent od -0,0055 do 0,0729, makro F1 0,1697, balanced accuracy
0,2899. Baseline większościowy, zawsze Refuted, to 289 na 468, 0,6175,
więc scorer jest daleko poniżej stałej predykcji w accuracy, a przedział
kappy obejmuje zero. Ani razu w 468 twierdzeniach nie przewidział
Supported ani Conflicting Evidence/Cherrypicking: Supported TP 0, FP 0,
FN 114; Conflicting TP 0, FP 0, FN 34; Refuted TP 130, FP 70, FN 159;
Not Enough Evidence TP 22, FP 246, FN 9. Na próbce audytorów 124:
accuracy 32 na 124, kappa 0,0108, przedział od -0,0646 do 0,0891.
Komponent zawierania leksykalnego, użyty w ten sposób, nie odtwarza
ludzkich werdyktów. To pomiar tego komponentu pod tą agregacją, nie
score_row jako całości, którego zbiory nie mogą uczciwie nakarmić.
Na HaluEval general nie ma fragmentu odniesienia, więc pokrycie scorera
to 0 na 160, INCONCLUSIVE z konstrukcji.

## Ślepi audytorzy modelowi, ludzkie etykiety AVeriTeC, próbka 124

Dwie sesje, tylko niezależność transkryptu, twierdzenie plus ludzkie pytania i odpowiedzi
dowodowe, bez etykiet, bez URL-i, bez retrieval. Audytor A1: accuracy
96 na 124, 0,7742, kappa 0,6989, przedział od 0,5920 do 0,7944, makro
F1 0,7663. FP/FN per klasa: Supported 7/1, Refuted 11/4, Conflicting
5/14, Not Enough Evidence 5/9. Audytor A2: accuracy 90 na 124, 0,7258,
kappa 0,6344, przedział od 0,5226 do 0,7325, makro F1 0,7230. FP/FN:
Supported 5/2, Refuted 13/7, Conflicting 12/14, Not Enough Evidence
4/11. Zgodność między audytorami 108 na 124, kappa 0,8264. Audytorzy
zgadzają się ze sobą bardziej niż z ludzkimi etykietami, a Conflicting
to najsłabsza klasa obu, recall 17 na 31 każdy.

## Ślepi audytorzy modelowi, ludzkie etykiety HaluEval general, próbka 160

Próbka zbalansowana, 80 yes i 80 no, wobec prevalencji puli 815 yes na
4507. Audytor H1: balanced accuracy 0,6562, kappa 0,3125, przedział od
0,1787 do 0,4393; halucynacja yes TP 32, FP 7, FN 48, recall 0,400,
precyzja 0,821. Audytor H2: balanced accuracy 0,6625, kappa 0,3250,
przedział od 0,1846 do 0,4576; yes TP 38, FP 12, FN 42, recall 0,475,
precyzja 0,760. Zgodność między audytorami 143 na 160, kappa 0,7369.
Accuracy ważone prevalencją to 0,8198 i 0,7822, co głównie odzwierciedla
klasę większościową i nie jest nagłówkiem. Obaj audytorzy gubią ponad
połowę ludzkich halucynacji, zgadzając się mocno ze sobą: zgodne ze wspólnymi nawykami czytania, szumem etykiet albo niezgodnością rubryki, nierozdzielone tutaj.

## Granice

Jedna rodzina modelu dla audytorów i runnerów ramion, tylko niezależność
transkryptu. Publiczne zbiory mogą być w danych treningowych. Dowody
AVeriTeC napisał ten sam proces anotacji, który dał etykiety, więc
zadanie audytora jest łatwiejsze niż adjudykacja naszych odpowiedzi wobec
sieci. HaluEval general w pobranym pliku ma 4507 rekordów wobec 5000
w paperze, bez wyjaśnienia w sprawdzonym zakresie. Pary HaluEval QA
i summarization to etykiety z konstrukcji, nie ludzkie, wyłączone. FEVER
zinwentaryzowany, nieuruchomiony. Ludzkich etykiet naszych odpowiedzi
nadal zero; ślepa ankieta nadal potrzebuje niezależnych oceniających.

## Naprawy po redteamie runda 1, nazwane wprost

Żaden próg sukcesu nie był zamrożony, więc słaby wynik wyżej jest opisowy
wobec dwóch nazwanych miar, accuracy większościowej i przedziału kappy
obejmującego zero, nie werdyktem bramki. Like-for-like na próbce
audytorów scorer dał 32 na 124, kappa 0,0108, wobec baseline
większościowego próbki 31 na 124. Przedziały kappy audytorów: A1 od
0,5920 do 0,7944, A2 od 0,5226 do 0,7325, H1 od 0,1787 do 0,4393, H2 od
0,1846 do 0,4576. Bootstrap to resampling wierszy, 2000 losowań, seed
20261231, przedział percentylowy; bootstrap klastrowy po tekście
twierdzenia daje materialnie identyczny przedział scorera. Precyzja
0,000 w surowym wyjściu dla klas nigdy nieprzewidzianych to 0 na 0,
liczone jako 0 w makro F1 z konwencji. Warstwa
required_reannotation=true w surowym wyjściu, 115 na 468, accuracy
0,4087, kappa 0,0188, była w pliku projektu, nie w protokole; jej
dopełnienie to 353 twierdzenia przy accuracy 105 na 353, 0,2975. Precyzja
HaluEval 0,821 i 0,760 to precyzja próbki zbalansowanej; przy prevalencji
puli 815 na 4507 wartość predykcyjna pozytywna to około 0,502 i 0,411.
Próbka AVeriTeC bierze 31 na 31 Not Enough Evidence i 31 na 34
Conflicting z puli, ale 31 na 289 Refuted, więc accuracy próbki nie
transportuje się na prevalencję puli; accuracy audytorów ważone
prevalencją puli to 0,8604 i 0,7885 według recall per klasa. Jeden tekst
twierdzenia jest zduplikowany w próbce, HL-A001 i HL-A043, ta sama klasa
ludzka. Ślepota była proceduralna: zapieczętowane gold leżało w tym samym
katalogu, seed i kwoty były w protokole i żaden receipt sesji nie
dowodzi, że audytorzy nie zajrzeli; treść promptów audytorów, hashe i granice są
w human-labels-auditor-receipt.md. Artefakty dowodowe przeciekają sygnał:
18 odpowiedzi „No answer could be found." i 67 Boolean Yes/No siedzi
w ślepym pliku AVeriTeC. Wspólne nawyki czytania to hipoteza; szum
etykiet i niezgodność rubryki nie są wykluczone. Licencja repozytorium
HaluEval to MIT przy niezweryfikowanych licencjach seedów, nazwane
w pliku źródeł, a AVeriTeC CC BY-NC 4.0 znaczy, że to użycie w pakiecie
jest niekomercyjne z atrybucją Schlichtkrull, Guo i Vlachos 2023. FEVER
zinwentaryzowany, nieuruchomiony. Po publikacji pliku gold ta próbka jest
spalona do ślepego ponownego użycia.

Naprawy rundy 2: score.py asertuje teraz dokładne zestawy id predykcji
per zbiór, gold bez duplikatów i liczone mianowniki. Ślepy plik HaluEval
jest wyłączony z publikowanego pakietu, bo licencje seedów są
niezweryfikowane; predykcje i ludzkie etykiety są publikowane, ślepe
odpowiedzi nie są redystrybuowane. required_reannotation to flaga zbioru
oznaczająca twierdzenia wskazane przez anotatorów do ponownej anotacji;
warstwa dopełnienia to 353 twierdzenia. Przedział bootstrapu klastrowego
cytowany w rundzie 1, od -0,0073 do 0,0726 dla kappy scorera, to
przeliczenie redteamu, nie przebieg publikowanego skryptu, który używa
resamplingu wierszy. Odstępstwa od pliku projektu: bootstrap wierszowy
2000 zamiast klastrowego 10000, brak warstwy claim_types, brak przebiegu wrażliwości pytanie plus odpowiedź z projektu.
