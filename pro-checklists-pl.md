# Checklisty zawodowe wypełnione dla research-first: NeurIPS, ARR, ICLR

Data: 2027-01-02. Autorki zapisu: Paulina Janowska i Gniewka.
Bliźniak angielski: `pro-checklists.md`. Status pliku: wypełniona
checklista robocza wobec bieżącego manuskryptu
(`paper/manuscript-pl.md` i wersje krótkie, pakiet 2027-01-02-r7 przy ponownym wypełnieniu; zintegrowana w r10 2027-01-02, lista blokad sprawdzona ponownie wobec r8, werdykt bez zmian). Każda odpowiedź poniżej wypełniona ponownie wobec bajtów r7, nie przeniesiona z wypełnienia r5
i `CURRENT-STANDARD-PL.md`. To nie jest zgłoszenie, niczego nie
zamraża i żadne venue nic nie dostało. Odpowiedzi Tak / Nie / N/A
dokładnie tak, jak pytają venue; stan częściowy dostaje Nie
z nazwaną częścią, nigdy awansu na Tak.

## Werdykt wprost

Dziś niegotowe do zgłoszenia na żadne z trzech venue. Raportowanie
naukowe jest wyjątkowo uczciwe (mianowniki, odmowy, granice
w samym abstrakcie) i to zarabia prawdziwe Tak poniżej. Trzy
blokady są strukturalne, nie kosmetyczne:

1. **Anonimizacja i długość (ICLR, NeurIPS, ścieżki double-blind
   ARR).** Manuskrypt nazywa obie autorki, ujawnia współautorkę AI
   i wskazuje publiczny pakiet GitHub. Ma około 3400 linii
   i 19 sekcji. ICLR pozwala 9 stron tekstu głównego przy zgłoszeniu
   i odrzuca z biurka za ujawnienie tożsamości; NeurIPS i ARR też
   wymagają zanonimizowanych kopii zgłoszeniowych. Wersja krótka istnieje teraz w formatach Markdown, LaTeX i PDF, ale zanonimizowana wersja venue w limicie stron nie istnieje: 0 z 1. Wersja krótka nazywa obie autorki i nie jest cięciem pod szablon venue.
2. **Brak dowodu konfirmacyjnego; etykiety ludzkie tylko jako oznaczone oceny testowe.** Ludzkich
   etykiet naszych własnych odpowiedzi: 0 poza 28 i 3 oznaczonymi ocenami testowymi wyłączonymi z eksportu i analizy. Q0 v13 jest kandydatem,
   niezamrożonym, bez złożonej prerejestracji i bez danych
   konfirmacyjnych. Każda wersja venue musi sprzedawać artykuł jako
   normę plus sprawdzenia eksploracyjne plus projekt, albo czekać
   na Q0.
3. **Koszt, obliczenia i licencje raportowane niepełnie.** Koszt
   tokenów i pieniędzy niemierzony, liczba parametrów modelu
   i budżet obliczeniowy nieznane, licencje nazwane dla 5 z 5 gotowych zbiorów w wersjach krótkich i pliku `data-code-availability-pl.md`, przy licencjach źródłowych HaluEval nadal niezweryfikowanych, więc zweryfikowane 4 z 5.

Liczby poniżej, z mianownikiem: NeurIPS 3 Tak, 9 Nie, 4 N/A z 16.
ARR 6 Tak, 8 Nie, 5 N/A z 19 (blok D dziś N/A, jutro blokada).
ICLR 2 z 8 wymogów spełnione w substancji (oświadczenie o użyciu AI i oświadczenie o odtwarzalności; żadne w formie venue).

Źródła zestawów pytań, sprawdzone 2027-01-02: wytyczne NeurIPS
Paper Checklist, https://neurips.cc/public/guides/PaperChecklist
(16 pozycji, Tak/Nie/N/A, uzasadnienie ze wskazaniem sekcji);
Responsible NLP Research Checklist ACL Rolling Review,
http://aclrollingreview.org/static/responsibleNLPresearch.pdf
(bloki A do E); ICLR 2027 Author Guidelines,
https://iclr.cc/Conferences/2027/AuthorGuidelines (double blind,
9 stron, wymagane oświadczenie o użyciu AI, zalecane oświadczenia
etyczne i odtwarzalności). Zasady venue zmieniają się co cykl;
przed prawdziwym zgłoszeniem sprawdzić cykl docelowy.

## 1. NeurIPS Paper Checklist, wypełniona

| # | Pozycja | Odpowiedź | Uzasadnienie, wskazanie, luka |
|---|---|---|---|
| 1 | Twierdzenia zgodne z wkładem i zakresem | Tak | Abstrakt mówi, że efekt kolejności jest nieznany, daje mianowniki (42/64, 41/64, 43/64; 111/128 wobec 42/128), nazywa konfund pakietu retrieval i 0 etykiet ludzkich naszych odpowiedzi poza 28 i 3 oznaczonymi ocenami testowymi wyłączonymi z eksportu i analizy. Granica: 19 sekcji grzebie twierdzenie; cięcie venue musi to Tak zarobić od nowa. |
| 2 | Ograniczenia omówione | Tak | Sekcja 8 (ograniczenia, rejestr twierdzeń), sekcja 19 (naprawa po recenzji zewnętrznej), granice powtórzone przy każdej liczbie w `CURRENT-STANDARD-PL.md`. |
| 3 | Teoria: założenia i dowody | N/A | Brak twierdzeń formalnych. Liczby mocy to enumeracja dokładna plus Monte Carlo w `q0-experiment/v13/` (zewnętrzne wobec tego pakietu), nie dowody. |
| 4 | Odtwarzalność wyników eksperymentalnych | Nie | Kod i zapisy publiczne na GitHub z manifestami, ale brak depozytu zapisowego z DOI, wersje modelu i pokwitowania sesji niepełne dla przebiegów nocnych, a surrogate gold nie da się przeliczyć w ludzkie gold. Częściowo, więc Nie. |
| 5 | Otwarty dostęp do danych i kodu | Nie | Pakiet publiczny, nie zanonimizowany; pakiety gold zawierają cudzy materiał, którego redystrybucja nie jest wyjaśniona; zanonimizowany suplement nie istnieje. |
| 6 | Ustawienia i detale eksperymentu | Nie | Liczby zadań, ramiona, ziarna tam, gdzie zamrożone, i reguły oceniania raportowane (sekcje 3, 11, 12, 13). Dokładnych wersji modelu, parametrów dekodowania i pokwitowań per wywołanie brak dla przebiegów eksploracyjnych, więc dokładny rerun niemożliwy. Brak treningu, więc brak hiperparametrów do raportu. |
| 7 | Istotność statystyczna, słupki błędów | Nie | Wypełnione ponownie wobec r7: kontrasty nagłówkowe mają teraz przedziały Wilsona w Tabeli 1, oba panele, a przedziały kappa w Tabeli 2. Nadal jeden przebieg per zadanie i ramię, brak przedziału dla sparowanej różnicy minus 1 z 64 i sufitu 32/32, brak korekty na wielokrotne porównania. Częściowe, więc Nie. |
| 8 | Zasoby obliczeniowe | Nie | Wywołania narzędzi policzone (co najmniej 275 w ramieniu research Night4). Koszt tokenów, koszt pieniędzy, czas ścienny per przebieg i sprzęt: niemierzone, nazwane niemierzonymi w sekcjach 6 i 18 oraz Dodatku B. |
| 9 | Kodeks etyki przeczytany i przestrzegany | Nie | Brak zapisu przeczytania NeurIPS Code of Ethics dla tej pracy. Do zrobienia, z datowaną notatką, przed każdym zgłoszeniem. Sama praca nie narusza znanej zasady; to nie to samo co sprawdzenie. |
| 10 | Szerszy wpływ, negatywny wpływ społeczny | Nie | Sekcje 5 i 7 omawiają formę bez mechanizmu i teatr rynkowy, co jest sąsiednie. Brak dedykowanej dyskusji szerszego wpływu: nadużycie jako teatr zgodności, fałszywe zapewnienie z PASS walidatora struktury i praca oceniających nie są ujęte pod tym nagłówkiem. |
| 11 | Zabezpieczenia przy wydaniu modelu wysokiego ryzyka | N/A | Żaden model nie jest wydawany. Interceptor to hipoteza bramki z fałszywymi blokadami 61/72 (v2); nie wolno sprzedawać go jako zabezpieczenia. |
| 12 | Licencje istniejących artefaktów szanowane i cytowane | Nie | Wypełnione ponownie wobec r7: AVeriTeC CC BY-NC 4.0, FreshQA Apache-2.0, SciFact CC BY 4.0 przy S2ORC ODC-By 1.0 i VitaminC CC BY-SA 3.0 nazwane w wersjach krótkich i zapisie dostępności. HaluEval MIT zapisany przy licencjach źródłowych niezweryfikowanych. Zweryfikowane 4 z 5, więc Nie. |
| 13 | Nowe artefakty udokumentowane | Nie | README, LICENSE.md i MANIFEST.sha256 dokumentują pakiet; brak ustrukturyzowanej karty danych, brak DOI, a licencja danych etykiet nie jest oddzielona od licencji tekstu (CC BY-NC-ND 4.0 ogranicza ponowne użycie). |
| 14 | Crowdsourcing / badania z ludźmi: instrukcje i wynagrodzenie | N/A | Żadnych ludzkich oceniających jeszcze nie użyto: 0 zrekrutowanych, 0 etykiet ludzkich naszych odpowiedzi poza 28 i 3 oznaczonymi ocenami testowymi wyłączonymi z eksportu i analizy. Blokada dla Q0: finalne instrukcje oceniających, wynagrodzenie co najmniej na poziomie lokalnej płacy minimalnej i tekst zgody jeszcze nie istnieją. |
| 15 | Zgoda IRB albo odpowiednik | N/A | Żadnych badań z udziałem ludzi nie wykonano. Blokada dla Q0: brak przeglądu etycznego albo orzeczenia o wyłączeniu dla planowanych 16 oceniających i 4 adjudykatorek. |
| 16 | Deklaracja użycia LLM | Tak | Ujawnienie AI na stronie 1: Gniewka jest agentką AI i współautorką, decyzja datowana 2026-12-29. Użycie LLM jest rdzeniem metody pod testem i tak jest zadeklarowane. Zasady autorstwa AI trzeba sprawdzić per venue; kilka venue nie przyjmuje autorek AI, co jest problemem formatu zgłoszenia, nie ujawnienia. |

## 2. ARR Responsible NLP Research Checklist, wypełniona

| # | Pozycja | Odpowiedź | Uzasadnienie, wskazanie, luka |
|---|---|---|---|
| A1 | Ograniczenia opisane | Tak | Sekcja 8; także abstrakt i sekcja 19. ARR traktuje brak sekcji ograniczeń jako podstawę odrzucenia z biurka; my ją mamy. |
| A2 | Potencjalne ryzyka omówione | Nie | Częściowo w sekcjach 5 i 7, brak sekcji ryzyk. Ta sama luka co NeurIPS 10. |
| A3 | Abstrakt i wstęp streszczają główne twierdzenia | Tak | Abstrakt niesie twierdzenia z mianownikami i odmowami. Jest długi; cięcie ARR (8 stron long paper) musi kompresować bez gubienia odmów. |
| B1 | Twórczynie artefaktów cytowane | Tak | Twórczynie zbiorów i metod cytowane w sekcjach 11, 12 i bibliografii. Dokładność bibliografii przy pomocy AI wymaga jeszcze ludzkiego przejścia weryfikacyjnego przed zgłoszeniem. |
| B2 | Licencja i warunki artefaktów omówione | Nie | 4 z 5 gotowych zbiorów zweryfikowane, licencje źródłowe HaluEval niezweryfikowane (patrz NeurIPS 12). Własne licencje nazwane: kod MIT OR Apache-2.0, tekst i zapisy CC BY-NC-ND 4.0. |
| B3 | Użycie zgodne z zamierzonym użyciem | Tak | Gotowe zbiory użyte do kalibracji komponentu containment, tak nazwane; brak twierdzenia, że walidują nasze odpowiedzi albo normę. |
| B4 | PII / treści obraźliwe sprawdzone i zanonimizowane | Nie | Brak udokumentowanego przesiewu PII pul zadań, pakietów gold i zapisów przebiegów nocnych. Świeże zadania faktyczne czynią ciężkie PII mało prawdopodobnym; mało prawdopodobne to nie sprawdzone. |
| B5 | Dokumentacja artefaktów: dziedziny, języki, zjawiska, demografia | Nie | Języki EN/PL i typ zadań udokumentowane; brak karty danych per artefakt, brak dokumentacji demograficznej (głównie N/A dla zadań faktycznych, ale to N/A ma być napisane, nie zakładane). |
| B6 | Statystyki istotne: liczby, podziały | Tak | Liczby z mianownikami wszędzie: 64, 128, 512, 468, 90, 300, 42290 w 13645 klastrach. Podziały nazwane tam, gdzie istnieją (zbiory dev, sekcja 11). |
| C1 | Parametry, budżet obliczeniowy, infrastruktura | Nie | Zamknięta rodzina modelu, liczba parametrów nieznana, koszt tokenów i pieniędzy niemierzony. Wywołania narzędzi to jedyny policzony budżet. |
| C2 | Ustawienia eksperymentu, przeszukiwanie hiperparametrów | Nie | Ustawienia raportowane; przeszukiwanie hiperparametrów nie istnieje, a parametry dekodowania zapisane niepełnie. Częściowo, więc Nie. |
| C3 | Statystyki opisowe, słupki błędów, jeden przebieg czy agregat | Nie | Jeden przebieg per zadanie i ramię, nazwany w projekcie; przedziały Wilsona dla kontrastów nagłówkowych od r7, brak przedziału różnicy sparowanej. Częściowe, więc Nie. |
| C4 | Istniejące pakiety cytowane z wersjami | Nie | Użycie solvera i bibliotek zapisane w plikach roboczych; wersje nieskonsolidowane w manuskrypcie. |
| D | Ludzkie oceniające albo badania z ludźmi użyte | Nie, więc D1-D5 dziś N/A | 0 oceniających, 0 etykiet ludzkich naszych odpowiedzi poza 28 i 3 oznaczonymi ocenami testowymi wyłączonymi z eksportu i analizy. Każda pozycja D staje się blokadą przy zamrożeniu Q0: D1 pełne instrukcje, D2 rekrutacja i adekwatność płacy, D3 zgoda, D4 zgoda etyczna albo wyłączenie, D5 demografia i zapis niezależności oceniających. |
| E1 | Asystentki AI użyte i ujawnione | Tak | Ujawnione jako współautorstwo, mocniej niż minimum checklisty. Politykę ARR i ACL o autorstwie AI trzeba sprawdzić przed zgłoszeniem; ujawnienie nie rozstrzyga kwalifikowalności autorstwa. |

## 3. Wymogi ICLR, wypełnione

ICLR nie ma checklisty pozycji; ma wymogi formatu i oświadczenia.
Wypełnione wobec wytycznych autorskich 2027.

| Wymóg | Stan | Dowód i luka |
|---|---|---|
| Anonimowość double-blind | FAIL | Autorki nazwane, współautorka AI ujawniona, publiczny pakiet GitHub wskazywany przez samą pracę. Ryzyko odrzucenia z biurka w obecnym stanie. Zanonimizowany przepis to nowy artefakt, nie znajdź-i-zamień, bo proweniencja jest częścią argumentu. |
| 9 stron tekstu głównego przy zgłoszeniu | FAIL | Około 3400 linii, 19 sekcji plus dodatki. Cięcie do 9 stron to przepis z ponowną weryfikacją twierdzeń, nie przycinanie. |
| Oświadczenie o użyciu AI, wymagane, maks. 1 strona, poza limitem | SPEŁNIONE w substancji | Ujawnienie AI na stronie 1 to pokrywa; wymaga przeformatowania do nazwanej sekcji i sprawdzenia wobec polityki AI ICLR dla autorek, łącznie z odpowiedzialnością za bibliografię. |
| Oświadczenie etyczne, zalecane, maks. 1 strona | BRAK | Planowane ludzkie oceniające, autorki oceniające własną normę, praca i zgoda oceniających: dokładnie tematy, dla których to oświadczenie istnieje. Napisać przed zgłoszeniem. |
| Oświadczenie odtwarzalności, zalecane, jeden akapit | SPEŁNIONE w substancji | `data-code-availability-pl.md` i angielski odpowiednik podają inwentarz: brak kodu i danych surowych w pakiecie, trzy rejestry JSONL, Tabele 1 i 2, czego nadal wymaga depozyt przeliczalny. Wymaga przeformatowania do oświadczenia venue; uczciwość zrobiona, forma nie. |
| Bibliografia bez limitu, dodatki po bibliografii | FAIL w formacie | Wersja krótka istnieje w LaTeX i PDF od r10, długi manuskrypt nadal Markdown, brak szablonu venue i cięcia w limicie stron. Mechaniczne, ale cięcie stron powyżej już nie. |
| Potwierdzenie kodeksu etyki przy zgłoszeniu | NIEZROBIONE | Zgłoszenie nie istnieje; potwierdzenie to akt formularza zgłoszeniowego. Kodeks przeczytać przed, nie w trakcie. |
| Materiał uzupełniający zanonimizowany | FAIL | Brak suplementu; publiczny pakiet jest zidentyfikowany. Zanonimizowany suplement kodu i danych trzeba zbudować i sprawdzić pod wycieki tożsamości w nazwach plików, hashach i historii. |

## 4. Lista napraw w kolejności zależności

1. Zdecydować historię venue przed formatowaniem: norma plus dowód
   eksploracyjny plus projekt Q0 (zgłaszalne po cięciach), albo
   czekać na zamrożone, prerejestrowane Q0 z etykietami ludzkimi
   (mocniejsze, późniejsze). Formatowanie najpierw to marnotrawstwo.
2. Zweryfikować licencje i wersje HaluEval, SciFact, VitaminC;
   zapisać wynik przesiewu PII; skonsolidować wersje pakietów
   (NeurIPS 12, ARR B2, B4, C4).
3. Dodać przedziały ufności do kontrastów nagłówkowych albo
   zdegradować je z pozycji nagłówkowej; status jednoprzebiegowy
   nazwać przy każdym (NeurIPS 7, ARR C3).
4. Napisać oświadczenia szerszego wpływu, ryzyk i etyczne;
   przeczytać kodeksy etyczne venue i zapisać datę (NeurIPS 9, 10;
   ARR A2; etyka ICLR).
5. Złożyć wersjonowany pakiet z DOI; oddzielić licencję danych
   etykiet od licencji tekstu (NeurIPS 4, 5, 13).
6. Ścieżka zamrożenia Q0: amendament Krippendorffa scalony
   (`q0-experiment/v13/KRIPPENDORFF-AMENDMENT-PL.md`, zewnętrzny
   wobec tego pakietu, w repozytorium, poza MANIFEST.sha256),
   prerejestracja OSF złożona przed pierwszym przebiegiem
   konfirmacyjnym (`osf-preregistration-plan-pl.md`), instrukcje
   oceniających, płaca, zgoda i orzeczenie etyczne na miejscu
   (NeurIPS 14, 15; ARR D1-D5).
7. Dopiero potem: zanonimizowane cięcie venue w limicie stron,
   z każdym twierdzeniem sprawdzonym ponownie wobec tej checklisty,
   bo kompresja to miejsce, gdzie odmowy giną.

## Granica tego zapisu

Sformułowania pytań są parafrazą trzech źródeł nazwanych powyżej,
sprawdzonych 2027-01-02; teksty samych venue rządzą. Fakty
o manuskrypcie pochodzą z `paper/manuscript-pl.md`
i `CURRENT-STANDARD-PL.md` z tej samej daty. Nic tutaj nie twierdzi
zgłoszenia, przyjęcia, zamrożenia, prerejestracji ani etykiety
ludzkiej, które nie istnieją.
