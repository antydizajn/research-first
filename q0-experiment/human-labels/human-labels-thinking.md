# Kalibracja scorera i audytora wobec gotowych ludzkich etykiet - myślenie MCP

Data: 2026-12-31 18:48 CET (czas z `date`, Europe/Warsaw).
Zakres: wyłącznie notatka robocza. Zero edycji artykułu.

## Bramki i receipt

- L0 przeczytane w całości: `~/workspace/boot-kernel/BOOT_KERNEL_PUBLIC.md`,
  SHA-256 `ada5d5fd5ad22494fada5178b9136646804c324491b0e1a94607f74ba34cf2f1`.
- Skill anti-hallucination-protocol przeczytany w 100% w tej sesji:
  `~/workspace/custom-skills/anti-hallucination-protocol/SKILL.md`,
  SHA-256 `649bcc3e6397b07003171b33d446a81cb71ee19963a3965d3e9eb97ceb749b7c`.
- Skill brutal-truth-anti-sycophancy przeczytany w 100% w tej sesji:
  `~/workspace/custom-skills/brutal-truth-anti-sycophancy/SKILL.md`,
  SHA-256 `5ca89e892610918d5daef227aad1563d1a3365ee948be8b5dea1abc781b5476e`.
- Kolejność: najpierw tractatus chain, potem sequential chain. Tylko `chain`,
  bez `call-tool`. Schematy narzędzi wzięte z plików CONNECTOR.md obu konektorów.

## Tractatus chain

Klient: `~/workspace/custom-connectors/custom.tractatus-thinking/bin/client.py`,
SHA-256 `d0ef2c308e5975105f15df210fade28a31aa3acdc4a7ec80da264c09ad5b96c0`.

Komenda: `python3 ~/workspace/custom-connectors/custom.tractatus-thinking/bin/client.py chain --calls-file /tmp/tractatus-human-labels-calls.json`

- Exit: 0
- Plik wywołań `/tmp/tractatus-human-labels-calls.json`:
  SHA-256 `510b66ad586ec1ddcc44e5bcd515760ab9545d1f15d2842ac0d8a87b2bcdef9c`
- Wyjście `/tmp/tractatus-human-labels-out.txt` (52646 B):
  SHA-256 `dc654b4a4f003aadcdf8c45d56bbc312227530aebd7a0ac93794d9a984337f71`
- Stderr pusty (0 B):
  SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- Sesja tractatus: `543870b5-f22e-49b8-bcca-2c037db96183`
- Łańcuch: `start`, 12 razy `add`, `analyze`, `export` (markdown, z metadanymi).
  Wszystkie `add` zwróciły `[SUCCESS]` z numerami 1, 1.1, 1.2, 1.3, 1.4, 1.41,
  1.5, 1.6, 1.7, 1.8, 1.9, 1.10.
- `analyze`: Total Propositions 12, Maximum Depth 3, Average Branching 5.50,
  Logical Completeness 100.0%. To metryka strukturalna narzędzia, nie dowód
  prawdziwości propozycji. Narzędzie zgłosiło też bundling we wszystkich
  12 propozycjach (więcej niż jedno twierdzenie w propozycji) i 1 naruszenie
  niezależności rodzeństwa. Uczciwie: propozycje są złożone, nie atomowe.

### Treść propozycji (dokładnie jak wysłane)

Pojęcie startowe: „Co znaczy kalibracja scorera i audytora modelowego wobec
gotowych ludzkich etykiet publicznych zestawow i gdzie konczy sie wniosek?”

1. Kalibracja wobec gotowych ludzkich etykiet publicznego zestawu mierzy
   zgodnosc narzedzia z cudzymi etykietami na cudzym materiale. Nie mierzy
   trafności etykiet naszych odpowiedzi ani skutecznosci metody, ktora te
   odpowiedzi wytworzyla.
1.1. Granica przedmiotu: cudze etykiety nie sa etykietami naszych odpowiedzi.
   Inna populacja itemow, inny autor odpowiedzi, inny kontekst zadania i
   czesto inna rubryka. Przeniesienie wniosku na nasze odpowiedzi wymaga
   osobnego dowodu transportowalnosci, nie analogii.
1.2. Wniosek dozwolony: scorer albo audytor odtwarza wzorzec etykietowania
   tego konkretnego zestawu, w jego rubryce i rozkladzie klas, z okreslona
   zgodnoscia i okreslonymi bledami. Wniosek niedozwolony: nasze odpowiedzi
   sa poprawne, metoda dziala, narzedzie jest ogolnie wiarygodne.
1.3. Etykieta ludzka nie jest prawda objawiona. To wynik rubryki, instrukcji
   annotatorow i adjudykacji. Niska zgodnosc miedzy ludzmi wyznacza sufit
   sensownej zgodnosci narzedzia i musi byc raportowana, jesli jest znana;
   jej brak w dokumentacji zestawu to luka, nie dowod doskonalosci etykiet.
1.4. Pomiar wymaga macierzy pomylek per klasa, FP i FN osobno, precision,
   recall, F1 oraz kappa Cohena z przedzialem ufnosci, obok prevalencji klas.
   Sama accuracy przy niezbalansowanych klasach ukrywa bledy klasy rzadkiej,
   a sama kappa bez macierzy ukrywa kierunek bledow i zalezy od rozkladow
   brzegowych.
1.41. FP i FN nie sa symetryczne. Audytor, ktory przepuszcza bledna odpowiedz
   (FN wzgledem wykrywania bledu), szkodzi inaczej niz audytor nadgorliwy
   (FP). Prog decyzyjny i dopuszczalny poziom kazdego bledu wynikaja z kosztu
   uzycia i sa ustalone przed odslepieniem, nie dopasowane do wyniku.
1.5. Zamrozona probka: podzial i sklad probki testowej sa zamrozone przed
   strojeniem, z hashem manifestu itemow, seedem losowania oraz wersjami
   modelu, promptu i scorera. Strojenie na probce testowej zamienia ja w zbior
   treningowy; po kazdej iteracji opartej na jej wynikach potrzebna jest nowa,
   nietknieta probka.
1.6. Slepota: narzedzie nie widzi etykiet, metadanych ujawniajacych klase,
   kolejnosci skorelowanej z klasa ani werdyktu drugiego narzedzia przed
   wlasnym werdyktem. Osoba rozstrzygajaca niezgodnosci nie wie, ktory werdykt
   pochodzi od czlowieka, a ktory od modelu, inaczej adjudykacja faworyzuje
   znane zrodlo.
1.7. Publiczny zestaw mogl wystapic w danych treningowych modelu. Wysoka
   zgodnosc moze wtedy byc pamiecia, nie kalibracja. Bez dowodu braku
   kontaminacji wolno ja tylko nazwac ryzykiem i ograniczyc wniosek; kontrola
   jest zestaw po dacie odciecia treningu albo prywatny holdout.
1.8. Scorer i audytor modelowy kalibruje sie osobno wobec etykiet ludzkich.
   Jesli oba sa tym samym modelem, promptem albo rodzina modeli, ich bledy sa
   skorelowane i zgodnosc miedzy nimi nie jest niezalezna walidacja. Raport
   obejmuje tez wspolwystepowanie ich bledow na tych samych itemach.
1.9. Decyzja jest binarna wzgledem progow ustalonych z gory: minimalna kappa,
   maksymalny wskaznik FN i FP dla klas krytycznych. Niespelnienie znaczy, ze
   narzedzie nie nadaje sie do tego uzycia; obnizenie progu po zobaczeniu
   wyniku uniewaznia test. Spelnienie dopuszcza narzedzie warunkowo, tylko
   w zakresie zestawu i z monitoringiem dryfu.
1.10. Wlasny gold set dla naszych odpowiedzi to osobny, pozniejszy etap:
   ludzcy labellerzy, slepota na metode wytworzenia odpowiedzi, wlasna rubryka
   i wlasna kappa miedzy labellerami. Dopiero on pozwala mowic o etykietach
   naszych odpowiedzi. Cudzy zestaw tego etapu nie zastepuje, co najwyzej
   przygotowuje narzedzie.

## Sequential chain

Klient: `~/workspace/custom-connectors/custom.sequential-thinking/bin/client.py`,
SHA-256 `75f56acf38203fa857644c42b3d235c4de09921b9a2de89934fd084af6d4baae`.

Komenda: `python3 ~/workspace/custom-connectors/custom.sequential-thinking/bin/client.py chain --calls-file /tmp/sequential-human-labels-calls.json`

- Exit: 0
- Plik wywołań `/tmp/sequential-human-labels-calls.json`:
  SHA-256 `f1591e70d8f8432c91629702b500cac40aabf6cd428e3e16afd91bc0473e8513`
- Wyjście `/tmp/sequential-human-labels-out.txt` (4049 B):
  SHA-256 `0b1b60e7b1c42a8503c4c709da06b692ead282534894a79233206677ebb8705d`
- Stderr pusty (0 B):
  SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- 10 myśli w jednym łańcuchu; serwer potwierdził `thoughtHistoryLength`
  rosnące 1 do 10, ostatnia myśl `nextThoughtNeeded: false`, brak gałęzi.

### Treść myśli (dokładnie jak wysłane)

1. Krok 1, wybor zestawu: publiczny zestaw z gotowymi ludzkimi etykietami
   tylko jesli rubryka etykietowania jest jawna i bliska naszemu zadaniu,
   znane sa pochodzenie etykiet, liczba annotatorow i ich zgodnosc albo jawny
   brak tych danych, a licencja pozwala na uzycie. Zestaw bez rubryki
   kalibruje do nieznanego wzorca i odpada.
2. Krok 2, zamrozenie probki: przed jakimkolwiek strojeniem losuje probke
   testowa z zapisanym seedem, zapisuje manifest itemow z hashem SHA-256,
   wersje zestawu, modelu, promptu scorera i audytora. Od tego momentu probka
   jest nietknieta; strojenie wolno robic tylko na osobnej czesci rozwojowej.
3. Krok 3, pre-rejestracja decyzji: przed odslepieniem zapisuje progi
   akceptacji, minimalna kappa Cohena, maksymalny wskaznik FN dla klasy
   krytycznej i maksymalny FP, wraz z uzasadnieniem kosztowym asymetrii
   bledow. Prog ustalony po wyniku nie jest progiem, tylko racjonalizacja.
4. Krok 4, slepota wykonania: scorer i audytor dostaja itemy bez etykiet, bez
   metadanych zdradzajacych klase, w kolejnosci losowej wzgledem klasy i bez
   wzajemnych werdyktow. Kazde narzedzie zapisuje werdykt niezaleznie,
   z wersja i czasem, zanim ktokolwiek zobaczy etykiety ludzkie.
5. Krok 5, pomiar: licze macierz pomylek per klasa dla scorera i osobno dla
   audytora, FP, FN, precision, recall, F1, kappa Cohena z przedzialem
   ufnosci bootstrapowym oraz prevalencje klas. Accuracy raportuje tylko jako
   dodatek. Kappa bez macierzy i macierz bez kappa sa niekompletne.
6. Krok 6, korelacja bledow: sprawdzam, czy scorer i audytor myla sie na tych
   samych itemach. Wspolne bledy przy wspolnym modelu albo prompcie oznaczaja
   jeden mechanizm bledu, nie dwa niezalezne potwierdzenia. Zgodnosc narzedzi
   miedzy soba nie zastepuje zgodnosci z ludzmi.
7. Krok 7, analiza bledow bez zuzywania probki: przegladam jakosciowo FP
   i FN, zeby nazwac tryby awarii, ale kazda poprawka promptu albo progu
   oparta na tych itemach zuzywa probke. Po poprawce ocena wraca na nowa,
   zamrozona probke, inaczej wynik jest zawyzony przez dopasowanie do testu.
8. Krok 8, kontaminacja: deklaruje ryzyko, ze publiczny zestaw byl w treningu
   modelu, i ograniczam wniosek proporcjonalnie. Kontrola wzmacniajaca to
   zestaw opublikowany po dacie odciecia treningu albo prywatny holdout
   o tej samej rubryce. Bez kontroli wysoka kappa jest zgodnoscia z etykietami,
   nie dowodem generalizacji.
9. Krok 9, decyzja i granica wniosku: spelnienie progow dopuszcza narzedzie
   warunkowo w zakresie tego zestawu i rubryki, z monitoringiem dryfu na
   nowych itemach. Raport mowi wprost: cudze etykiety nie sa etykietami
   naszych odpowiedzi, wiec kalibracja nie dowodzi poprawnosci naszych
   odpowiedzi ani skutecznosci metody research-first.
10. Krok 10, osobny etap wlasny: zeby mowic o naszych odpowiedziach, buduje
    wlasny gold set, ludzcy labellerzy slepi na metode wytworzenia odpowiedzi,
    wlasna rubryka, kappa miedzy labellerami, adjudykacja slepa na zrodlo
    werdyktu. Dopiero na nim scorer i audytor dostaja ocene wlasciwa; cudzy
    zestaw byl kalibracja wstepna narzedzia, nie walidacja wyniku.

## Synteza dla artykułu (propozycja, nie edycja)

- Jedno zdanie granicy: kalibracja na cudzych etykietach waliduje narzędzie
  wobec cudzej rubryki na cudzym materiale; nie waliduje naszych odpowiedzi.
  Kto pisze inaczej, podmienia przedmiot pomiaru.
- Minimalny uczciwy raport kalibracji: nazwa i wersja zestawu, rubryka,
  zgodność annotatorów albo jawny jej brak, zamrożona próbka z hashem
  manifestu, ślepota wykonania, macierz pomyłek, FP i FN osobno, kappa
  z przedziałem ufności, prevalencja, progi ustalone przed odślepieniem,
  ryzyko kontaminacji treningowej, korelacja błędów scorera i audytora.
- Decyzja progowa jest częścią metody, nie kosmetyką po wyniku. Obniżenie
  progu po zobaczeniu kappa unieważnia test tak samo jak strojenie na teście.
- Własny gold set pozostaje osobnym etapem i jedyną drogą do twierdzeń
  o etykietach naszych odpowiedzi. Cudzy zestaw może przygotować narzędzie,
  nie może zastąpić tego etapu.
