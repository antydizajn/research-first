# Audyt profesjonalny C: manuskrypt research-first EN i PL

Data: 2027-01-02. Zakres: `paper/manuscript.md` (38 564 słowa, 3451 linii) i `paper/manuscript-pl.md` (37 138 słów, 1449 linii), plus powierzchnia pakietu (`paper/README.md`, `CITATION.cff`, lista plików pakietu w zakresie audytu). Standard odniesienia: artykuł empiryczny w stylu IMRaD z suplementem, wymogi typowego czasopisma albo arXiv. Skille anti-hallucination-protocol i brutal-truth-anti-sycophancy wczytane w całości przed audytem. Audyt dotyczy manuskryptu długiego w zakresie powyżej; wersja krótka `paper/paper-short-en.md` i `paper/paper-short-pl.md`, zintegrowana w pakiecie 2027-01-02-r7, jest odpowiedzią na listę edycji P0 w zakresie cięcia, figur i tabel, a jej granice nazywają checklisty venue.

## Werdykt

To nie jest profesjonalny artykuł. To jest dziennik laboratoryjny i rejestr audytowy o objętości książki, z uczciwymi liczbami i bez architektury artykułu. Treść dowodowa jest miejscami mocniejsza niż forma: mianowniki, przedziały, przyznane braki i parytet liczbowy EN/PL są na poziomie wyższym niż typowy preprint. Forma zabija odbiór: 19 sekcji dopisywanych chronologicznie, wnioski w sekcji 16, po których następują sekcje 17, 18 i 19, zero figur, główne wyniki wyłącznie w prozie, metody rozproszone po 10 sekcjach. Recenzentka czasopisma odrzuci to na etapie desk reject za objętość i strukturę, zanim oceni liczby. Droga do profesjonalnego artykułu to cięcie do 8 000-10 000 słów plus suplement, nie kolejne dopiski.

## Pomiary

| Element | EN | PL | Standard | Ocena |
|---|---:|---:|---|---|
| Objętość | 38 564 słów | 37 138 słów | 6 000-10 000 | 4x za dużo |
| Abstract / streszczenie | 532 słowa, 4 akapity | 552 słowa, 7 akapitów | 150-250 słów | 2x za dużo, bez struktury |
| Sekcje H2 | 24 | 24 | 6-9 | kronika, nie struktura |
| Figury | 0 | 0 | 2-5 | brak |
| Tabele | 3, bez numerów i podpisów | 3, bez numerów i podpisów | numerowane, z podpisem | główne wyniki nie mają tabeli |
| Referencje | ok. 20 pozycji, 981 słów | ok. 19 pozycji, 947 słów | styl jednolity | notatki z lektury w bibliografii |
| Słowa kluczowe w manuskrypcie | brak | brak | 4-6 | tylko w CITATION.cff |
| Afiliacja, autor korespondencyjny, ORCID | brak | brak | wymagane | brak |
| Data i code availability | brak sekcji | brak sekcji | wymagane | dane i kod poza pakietem |
| Etyka, finansowanie, konflikt interesów, podziękowania | brak | brak | wymagane | brak, przy ankiecie ludzkiej to luka |
| Parytet liczb EN/PL | 3003 tokeny liczbowe | 3003, zero różnic w multizbiorze | zgodność | wzorowy |
| Zdania EN | mediana 14 słów, p90 36, 71 zdań ponad 50 słów, max 233 | - | czytelność | ogon zdań nieczytelny |

## Struktura

1. Sekcje 9-19 to warstwy chronologiczne, nie logiczne. Tytuły wprost to przyznają: "After the external audit", "Two late demonstrators", "A late cost and schedule check", "Repair after the 4.8/10 GPT review". Artykuł nie opowiada historii własnego powstawania w spisie treści. To materiał do suplementu albo do sekcji historii wersji o objętości jednego akapitu.
2. Wnioski są w sekcji 16 z 19. Sekcja 16 sama ostrzega, że sekcje 17 i 18 zmieniają jej dane wejściowe i trzeba ją czytać jako stan sprzed nich. W profesjonalnym artykule wnioski są ostatnie i aktualne, bez instrukcji czytania wstecz.
3. Brak sekcji Methods i Results. Metody pilotażu są w sekcji 3 (6029 słów EN, największa sekcja), a kolejne eksperymenty w sekcjach 9, 11, 12, 14, 15, 17. Czytelniczka nie może odtworzyć żadnego badania z jednego miejsca.
4. Sekcja 8 łączy ograniczenia, spis twierdzeń C1-C12 i decyzje otwarte w 3279 słów, a potem ograniczenia wracają w sekcjach 13, 16 i 19. Spis twierdzeń to dobry pomysł, ale należy do tabeli, nie do prozy.
5. Front matter przed abstractem to blok licencji i prawny o długości porównywalnej z abstractem. W artykule licencja to jedna linia w stopce. Obecny blok odstrasza i sugeruje dokument prawny, nie naukowy.

## Abstract

532 słowa EN to nie abstract, tylko streszczenie rejestru. Zawiera kilkanaście liczb z czterech różnych badań, bez pytania badawczego, bez nazwania projektu badania, bez wniosku poza "nie wiemy". Brakuje: pytania, projektu, głównego wyniku z przedziałem, wniosku i granicy wniosku w tej kolejności. Liczby interceptoru, VitaminC i walidatora w abstrakcie podnoszą badania poboczne do rangi głównego. Profesjonalny abstract: 200-250 słów, struktura pytanie - metoda - główny wynik 64 zadań - kalibracja narzędzi w jednym zdaniu - wniosek, że efekt kolejności jest nieudowodniony, a koszt niezmierzony.

## Methods i Results

Mocne strony, których nie wolno stracić przy cięciu: mianowniki przy każdej liczbie (64 wystąpienia słowa denominator w EN), przedziały ufności, kappa z przedziałem, rozróżnienie prób niezależnych i klastrów, przyznanie, że kontrast 111/128 miesza wyszukiwanie z kolejnością, zamrożony margines 10 punktów procentowych i raport porażki wobec niego. To jest uczciwość na poziomie rzadkim w preprintach.

Braki formalne:

1. Brak jednej tabeli wyników głównych. Wyniki 42/64, 41/64, 43/64, 43/64 oraz 111/128 przeciw 42/128 istnieją tylko w prozie, powtarzane w abstrakcie, sekcji 8, 11, 16 i 19. Powtórzenia to ryzyko rozjazdu przy każdej edycji.
2. Brak skonsolidowanego opisu modeli: wersje modeli, prompty systemowe, temperatura (1 wystąpienie w EN), seedy (23 wystąpienia, rozproszone), daty uruchomień i limity narzędzi nie stoją w jednej tabeli protokołu.
3. Brak analizy mocy dla głównego porównania 64 zadań w miejscu wyniku. Moc jest naprawiana w sekcji 9 i projektowana w sekcji 19, ale czytelniczka wyniku z sekcji 11 nie widzi, jaką różnicę projekt mógł wykryć.
4. Brak korekty na wielokrotne porównania albo jawnego oświadczenia o jej braku i rodzinach porównań. Słowo o wielokrotnych porównaniach nie występuje w EN.
5. Brak przepływu zadań: ile zadań wykluczono, ile odpowiedzi brakowało, jak liczono remisy. Wykluczenia wspomniane 5 razy w EN, bez diagramu ani tabeli przepływu.
6. Badania poboczne (walidator, interceptor, symulacje przydziału oceniających, rachunek kosztu) mają tę samą rangę typograficzną co główne pytanie. W artykule to suplement albo osobne artykuły.

## Limitations

Ograniczenia są najmocniejszą częścią manuskryptu i jednocześnie najgorzej umiejscowioną. Są prawdziwe, konkretne i policzone: 0 ludzkich etykiet własnych odpowiedzi poza 28 i 3 oznaczonymi ocenami testowymi wyłączonymi z eksportu i analizy, 0 zrekrutowanych osób, koszt niezmierzony, jeden model generujący i oceniający, zanieczyszczenie danych publicznych treningiem, datowane złoto FreshQA. Problem jest redakcyjny: ograniczenia stoją w sekcji 8, potem w 13, 16 i 19, a spis C1-C12 powtarza je w formie rejestru. Jedna sekcja Limitations po Discussion, plus tabela twierdzeń z statusem, zastąpiłaby wszystkie cztery miejsca.

## References

1. Bibliografia miesza zapis bibliograficzny z notatkami z lektury: "Reading gap: figures known from captions only", "title and abstract only read", "irreproducible aggregate". To jest cenna informacja, ale jej miejsce to Aneks A albo suplement. W bibliografii wygląda jak bałagan i żaden styl cytowania tego nie przyjmie.
2. Format listy jest zepsuty w środku: pozycje AVeriTeC, HaluEval i VitaminC łączą się z następnymi przez " - " w tej samej linii, więc parser bibliografii i czytelniczka gubią granice pozycji. EN ma przez to ok. 20 pozycji, PL ok. 19, przy deklarowanej równości wersji.
3. Sąsiedzi z sekcji 7 (LangSmith, Langfuse, Braintrust, Arize Phoenix, DeepEval, PaperTrail, ProvenanceGuard) są cytowani inline z adresami, poza bibliografią. W artykule każda cytowana praca stoi w bibliografii.
4. Cytowania w tekście nie mają jednolitego stylu autor-rok ani numerów. Dominują odwołania do sekcji (111 wystąpień "section N" w EN) i do twierdzeń C1-C12 (93 wystąpienia). Wewnętrzny aparat odwołań jest gęstszy niż aparat cytowań literatury, co jest sygnaturą dokumentu wewnętrznego.
5. Literatura jest cienka jak na 38 tysięcy słów: ok. 20 pozycji, z czego 7 to prace o personach. Brak literatury o projektowaniu ewaluacji, sędziach modelowych, prerejestracji i odtwarzalności, choć artykuł o tym jest.

## Figures i tables

Zero figur przy materiale, który aż się o nie prosi: porównanie ramion na 64 zadaniach z przedziałami, kappa kalibracji czterech zestawów, fałszywe blokady interceptoru przeciw obejściom. Trzy istniejące tabele dotyczą harmonogramu oceniających, budżetu i statusu lektury, czyli spraw pobocznych, i nie mają numerów, tytułów ani odwołań w tekście. Główny wynik artykułu nie ma ani tabeli, ani figury. To jest najtańsza do naprawy i najbardziej widoczna wada profesjonalna.

## Reproducibility

1. Pakiet w zakresie audytu zawierał 61 plików, wyłącznie Markdown, JSONL rejestrów bramki, licencje i logo. Zero kodu, zero danych. Manuskrypt wprost mówi, że źródła eksperymentów stoją obok pakietu w `q0-experiment/` i podfolderach night3-night11, human-eval-v2, ready-set, interceptor, v13, a dane i kod pilotażu nie są w pakiecie. Czytelniczka repozytorium nie odtworzy żadnej liczby z artykułu.
2. Hashe i manifest są mocną stroną pakietu, ale hasz bez pliku dowodzi tylko, że czegoś brakuje. Odtwarzalność wymaga danych, kodu, promptów i środowiska w tym samym depozycie co artykuł, z DOI albo tagiem wersji.
3. Brak sekcji Data availability i Code availability, brak licencji danych w manuskrypcie przy każdym zestawie z osobna poza bibliografią, brak wersji środowiska uruchomieniowego.
4. Ankieta ludzka z sekcji 10 stoi bez oświadczenia o etyce, zgodzie uczestniczek i ochronie danych. Nawet przy 0 etykietach instrument na żywo wymaga tego akapitu.
5. Brak finansowania, konfliktu interesów i podziękowań. Przy artykule o bramkach i audycie brak deklaracji konfliktu interesów autorek narzędzia jest luką merytoryczną, nie tylko formalną.

## EN i PL

Parytet liczbowy jest wzorowy: po 3003 tokeny liczbowe, zero różnic w multizbiorze, identyczna liczba nagłówków H2, H3 i H4 (24, 24, 24). To rzadki poziom dyscypliny i trzeba go zachować przy cięciu, najlepiej cięciem obu wersji z jednej listy edycji. Wady wspólne: brak słów kluczowych w obu manuskryptach, zepsuta lista bibliografii w obu, brak afiliacji w obu. PL ma dłuższe zdania w streszczeniu i 7 akapitów przeciw 4 w EN, więc streszczenia nie są równoważne typograficznie.

## Lista konkretnych edycji

### P0, bez tego nie ma artykułu

1. Wytnij manuskrypt do 8 000-10 000 słów. Sekcje 9, 10, 14, 17, 18 i większość 19 przenieś do suplementu. Zostaw jedną oś: pytanie, definicja, przegląd person, pilotaż, test 64 zadań, kalibracja narzędzi, bramka jako projekt, ograniczenia, wnioski.
2. Przebuduj strukturę na: Introduction, Related work, Method, Results, Discussion, Limitations, Conclusions, References, Appendix. Wnioski ostatnie, bez sekcji po nich.
3. Napisz abstract od zera: 200-250 słów, pytanie, metoda, wynik główny z przedziałem, wniosek, granica. Usuń z abstractu liczby interceptoru i VitaminC albo zostaw jedno zdanie kalibracji.
4. Dodaj Tabelę 1 z wynikami głównymi: ramiona, mianowniki, liczby, przedziały, margines 10 punktów, werdykt. Dodaj Figurę 1 z tymi samymi danymi i przedziałami. Dodaj Tabelę 2 kalibracji kappa dla AVeriTeC, SciFact, VitaminC i audytorek modelowych.
5. Dodaj sekcję Methods z tabelą protokołu: modele i wersje, prompty, temperatura, seedy, limity wyszukań, daty, reguły punktacji, wykluczenia, rodziny porównań, analiza mocy.
6. Włóż dane, kod, prompty i wyniki surowe do tego samego depozytu co artykuł, albo opublikuj je z DOI i podlinkuj. Dodaj sekcje Data availability i Code availability z licencjami per zestaw.
7. Napraw bibliografię: jedna pozycja na akapit, jednolity styl, notatki z lektury do aneksu, sąsiedzi z sekcji 7 do bibliografii, równa liczba pozycji EN i PL.

### P1, wymogi formalne

8. Dodaj słowa kluczowe pod abstractem w obu wersjach, afiliację, autora korespondencyjnego i ORCID Pauliny. Gniewka jako współautorka AI z ujawnieniem zostaje, ale w formie przyjętej przez miejsce publikacji, z odpowiedzialnością człowieka nazwaną wprost.
9. Dodaj oświadczenia: etyka i zgoda przy ankiecie, finansowanie, konflikt interesów, podziękowania, wkład autorek w formacie CRediT.
10. Skróć blok licencji przed abstractem do jednej linii. Pełne warunki zostają w LICENSE.md.
11. Zamień spis C1-C12 w tabelę twierdzeń: twierdzenie, status, dowód, falsyfikator. Usuń powtórzenia ograniczeń z sekcji 13, 16 i 19 na rzecz jednej sekcji Limitations.
12. Numeruj i podpisuj wszystkie tabele i figury, odwołuj się do każdej w tekście co najmniej raz.
13. Dodaj diagram albo tabelę przepływu zadań i odpowiedzi dla testu 64 i zestawu 128.
14. Uzupełnij literaturę o ewaluację, sędziów modelowych, prerejestrację i odtwarzalność. Cel: 40-60 pozycji przy artykule 10 tysięcy słów.

### P2, jakość tekstu

15. Rozbij 71 zdań EN ponad 50 słów, zwłaszcza max 233 słowa. Zasada: jedno twierdzenie, jedno zdanie, mianownik przy liczbie.
16. Usuń z tekstu głównego język rejestru: BLOCKED, PASS, hashe, nazwy folderów night3-night11, historię ocen GPT. Zostaw jeden akapit historii wersji i odesłanie do suplementu.
17. Wyrównaj streszczenie PL do struktury abstractu EN po jego przepisaniu, z zachowaniem parytetu liczbowego jako testu automatycznego.
18. Dodaj test automatyczny parytetu EN/PL do repozytorium: liczby, nagłówki, tabele, pozycje bibliografii. Obecny parytet liczb jest ręcznym osiągnięciem, które bez testu rozjedzie się przy cięciu.

## Czego nie ruszać

Uczciwość liczb, mianowniki, przedziały, przyznane braki, zamrożony margines i raport jego niespełnienia, rozróżnienie klastrów i prób niezależnych, ujawnienie AI, parytet EN/PL i manifest hashy. To jest kapitał tego manuskryptu. Cięcie ma usunąć kronikę wokół dowodu, nie dowód.
