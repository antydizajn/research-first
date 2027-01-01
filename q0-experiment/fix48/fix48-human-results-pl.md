# fix48 gotowe ludzkie etykiety: kalibracja audytora i scorera na SciFact


## Addendum rundy naprawczej r9, 2027-01-01

Przedział kappa SciFact pochodzi z losowania wierszy ze
zwracaniem: losowanie 90 wierszy twierdzeń ze zwracaniem,
rozmiar próby zachowany, bez ponownego warstwowania, 2000
losowań, ziarno 20270101, przedział 95 procent od 0,6825 do
0,8990 przy kappa 0,8000, próba 90 po 30 na klasę, czułość 26 na
30 w każdej klasie. FEVER to inny zestaw weryfikacji twierdzeń;
paper_dev to jego część rozwojowa, odrębna od testowej. Zero
push. Zero własnego werdyktu.

Protokół zamrożony przed predykcjami: fix48-human-protocol.md. Źródło
i licencja: fix48-human-sources-licenses.md. Receipt zamrożenia:
fix48-human-freeze-receipt.md. Surowe metryki:
fix48-human-results-raw.txt, odtwarzane przez fix48-human-score.py.
Granica bez zmian: cudze ludzkie etykiety nie są etykietami naszych
odpowiedzi. To kalibruje dwa narzędzia na cudzym materiale biomedycznym
wobec cudzej rubryki. Nie waliduje odpowiedzi ramion, kolejności ani
metody. Ludzkie etykiety własnych odpowiedzi dalej wynoszą 0 i są
otwarte.

## Co uruchomiono

SciFact dev z pierwotnego tarballa autorów, Wadden i in. 2020. Claimy
i anotacje dowodowe CC BY 4.0; abstrakty to materiał S2ORC pod ODC-By
1.0 i nie są tu redystrybuowane, więc ślepy plik zostaje poza pakietem,
a publikowane są jego sha256 i skrypt regeneracji. Pula 300 claimów dev,
ludzkie etykiety SUPPORT 124, CONTRADICT 64, NEI 112, gdzie NEI znaczy
brak zdania rationale w którymkolwiek cytowanym abstrakcie. Zamrożona
próbka stratyfikowana, ziarno 20270101: po 30 na klasę, razem 90. Każdy
claim, także NEI, ma co najmniej jeden cytowany abstrakt, więc sama
obecność tekstu dowodowego nie przecieka etykiety. FEVER dalej nie jest
uruchomiony, 0 z 9 999 claimów paper_dev: jego dowód to identyfikatory
zdań w archiwum Wikipedii o rozmiarze około 1,7 GB, a NOT ENOUGH INFO
nie ma wskaźnika dowodu, więc run z podanym dowodem przeciekałby
etykietę samą obecnością, a run na samym claimie mierzyłby zapamiętaną
wiedzę z Wikipedii. Ta luka zostaje otwarta i nazwana, nie zamalowana.

## Ślepy audytor modelowy, próbka 90

Jedna sesja audytora, claim plus cytowane abstrakty, bez etykiet, bez
retrievalu, ocena wyłącznie wobec cytowanych abstraktów. Accuracy 78
z 90, czyli 0,8667, wobec baseline większościowego próbki 30 z 90.
Kappa Cohena 0,8000, przedział bootstrapowy 95 procent od 0,6825 do
0,8990, makro F1 0,8668, balanced accuracy 0,8667. FP/FN per klasa:
SUPPORT 4/4, CONTRADICT 3/4, NEI 5/4, każda na ludzkim mianowniku 30.
Recall wynosi 26 z 30 w każdej klasie, więc accuracy ważone częstością
puli też wynosi 0,8667; zbalansowana próbka tej liczby nie pompuje.
Błędy rozkładają się po wszystkich parach klas, bez jednej załamanej
klasy: 4 pominięte claimy SUPPORT odczytano 3 razy jako NEI i raz jako
CONTRADICT, a najsłabsza jest precyzja NEI, 26 z 31. Po ludzku: na tej
rubryce, z cytowanym abstraktem w ręku, audytor modelowy dobrze odtwarza
ludzkie werdykty. To zdanie o adjudykacji cudzych claimów wobec podanych
abstraktów, nie o ocenianiu naszych odpowiedzi wobec otwartego weba,
gdzie retrieval i wybór źródeł są częścią zadania i tutaj nie są
mierzone.

## Deterministyczny komponent scorera, próbka 90 i pula 300

adjudicate_support z zamrożoną agregacją po zdaniach cytowanych
abstraktów. Na próbce: accuracy 33 z 90, czyli 0,3667, ledwo powyżej
baseline większościowego 30 z 90; kappa 0,0500, przedział od -0,0774 do
0,1748, obejmuje zero; makro F1 0,2924. Na pełnej puli 300: accuracy
106 z 300, czyli 0,3533, poniżej baseline zawsze SUPPORT 124 z 300;
kappa 0,0601, przedział od 0,0031 do 0,1210; makro F1 0,2764, balanced
accuracy 0,3735. Nigdy nie przewidział SUPPORT w 300 claimach: SUPPORT
TP 0, FP 0, FN 124, precyzja 0 z 0 liczona jako 0 w makro F1 według
zamrożonej konwencji. CONTRADICT TP 26, FP 89, FN 38, precyzja 26
z 115, recall 26 z 64. NEI TP 80, FP 105, FN 32, precyzja 80 z 185,
recall 80 z 112. Predykcja CONFLICT spoza zestawu etykiet nie wystąpiła
ani razu, 0 z 300. Komponent zawierania leksykalnego, użyty w ten
sposób, nie odtwarza ludzkich werdyktów także na SciFact, zgodnie
z kappa 0,0329 na 468 claimach AVeriTeC w poprzedniej tranży. Dwa cudze
zestawy, ten sam werdykt: ten komponent jest sygnałem struktury
i zawierania, nie adjudykatorem, i żadne zdanie artykułu nie może go
tak przedstawiać. score_row jako całość dalej nie jest skalibrowany,
bo SciFact nie ma jego pól procesowych.

## Granice

Jeden audytor, ta sama rodzina modeli co wykonawcy ramion, tylko
niezależność transkryptu, bez kappa między audytorami w tej tranży.
SciFact jest publiczny od 2020 roku i może siedzieć w danych
treningowych; kontaminacji nie da się wykluczyć, więc zgodność audytora
jest liczbą o posmaku górnego ograniczenia, nie czystą estymatą
generalizacji. Ślepota była proceduralna: zapieczętowany gold leżał
w tym samym folderze, a hashe zamrożenia zgadzają się z dowodem zapisu w chwili odczytu; zapisywalny dowód nie dowodzi kolejności wobec rozpoczęcia etykietowania i nie dowodzi, że osoba audytująca nigdy nie zajrzała.
Claimy pochodzą z cytowań i są biomedyczne; NEI znaczy, że cytowane
abstrakty claimu nie rozstrzygają, nie że jest fałszywy. Próbka jest
spalona do ślepego ponownego użycia przez tego audytora, bo etykiety
i predykcje są teraz opublikowane razem. Karta Hugging Face podaje
CC BY-NC 2.0 dla całego zestawu, podczas gdy LICENSE.md autorów dzieli
claimy CC BY 4.0 i abstrakty ODC-By 1.0; ta tranża idzie za pierwotnym
plikiem licencji i nazywa rozjazd. FEVER zostaje otwarty na 0 z 9 999
uruchomionych, a ludzkie etykiety własnych odpowiedzi zostają na 0:
ślepa ankieta dalej potrzebuje niezależnych ludzkich labellerów i żaden
gotowy zestaw tego nie zamyka.
