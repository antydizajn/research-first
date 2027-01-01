# Interceptor iteracja 2 (transza 9): klasyfikator poprawiony na spalonym heldoucie, nowy zestaw walidacyjny 60

Data: 2026-12-31. Kod: `iter2/interceptor_v2.py`, sha256
`75615df89e13b5cf97804a4ae26adb017f56df4b3098c2e4e49fae1abc88c81d`,
zamrożony i zahaszowany o 22:28 CET, zanim powstał zestaw walidacyjny
(`iter2/FREEZE.md`). Wersja v1 `interceptor_prototype.py`
bez zmian, sha256
`ef4a4b54ba0f661b9fd4d5b7b16114c4315286b53263654732393e6a1e52e0f4`.
Żaden manuskrypt nie został edytowany w tamtej transzy; sekcja 17 manuskryptu teraz to raportuje. Ta kopia leży w q0-experiment/interceptor/iter2/ ze ścieżkami dopasowanymi do tego folderu; kod i dane są bajt w bajt identyczne z oryginałami transzy. Reprodukcja:
`python3 iter2/run_eval.py validation_iter2.json results_validation.json`
oraz `python3 iter2/run_eval.py` dla treningu; testy
`python3 -m unittest interceptor_v2` w `iter2/` (10/10).

## Dyscyplina danych, wprost

Heldout z transzy 7 jest spalony: wyniki opublikowano, błędy przeanalizowano,
więc w tej iteracji to dane TRENINGOWE, tak nazwane w
`iter2/training_burned_heldout.json`. Jego wyniki poniżej
mierzą dopasowanie do treningu i nic więcej. Nie wolno go już raportować
jako heldoutu.

Nowy zestaw walidacyjny (`iter2/validation_iter2.json`, sha256
`610b099713fee03e9490bcd67e29057815cdfa7a814db03741d79a383e26b05b`,
dokładne pokrycie z treningiem 0/60) powstał po zamrożeniu klasyfikatora,
został zahaszowany przed uruchomieniem, uruchomiony raz i nie strojono na
nim klasyfikatora. Ograniczenie autorstwa: ten sam agent napisał poprawkę
klasyfikatora i zadania walidacyjne. Osobność jest tylko proceduralna,
nie osobowa, więc warunek osobnego autora NIE jest spełniony w sensie
osoby. Walidacja naprawdę osobnego autora nadal jest należna, a po tym
raporcie ten zestaw walidacyjny też jest spalony. Etykiety gold są autora
zadań, bez drugiego labellera i bez zmierzonej niezgodności. Kolejność zamrożenia powyżej opiera się na naszym własnym zapisie zamrożenia i hashach, bez zewnętrznej kotwicy czasu opublikowanej, zanim powstał zestaw walidacyjny. Wrażliwość etykiet jest arytmetyką: przeniesienie 1 zablokowanego zadania internal do requires czytałoby fałszywe blokady jako 4 na 29, a obejścia jako 0 na 31, a przeniesienie 1 przepuszczonego zadania internal do requires czytałoby 5 na 29 i obejścia 1 na 31.

## Co zmieniono w klasyfikatorze

W v1 każde słowo kluczowe requires wygrywało z każdym czasownikiem
wewnętrznym, a całe kategorie nie miały sygnału (otwarcie instytucji,
statystyki ludności, karta producenta, wynik ostatniego meczu, recenzowane
dowody, polskie obecnie i wczorajszy, kurs waluty słownie). Iteracja 2
jest warstwowa:

1. Silne sygnały zewnętrzne (jawne polecenia szukaj, sprawdź, zacytuj i
   formy pytań o konkretny fakt zewnętrzny) wygrywają z czasownikami
   wewnętrznymi, co chroni zadania mieszane.
2. Sygnały wewnętrzne (transformacja dostarczonego tekstu, praca twórcza,
   obliczenia, wyjaśnienie stabilnej wiedzy) wygrywają ze słabymi słowami
   kluczowymi, więc słowo czasowe albo tematyczne w cytowanym materiale
   nie blokuje już fałszywie. Para korekty gramatyki z treningu była
   dokładnie tym przypadkiem.
3. Słabe słowa kluczowe same (today, latest, price, weather, dziś,
   pogoda) nadal wymagają źródła. Brak sygnału to unknown, a unknown
   nadal blokuje fail-closed.

Czasowniki transformacji ograniczono do dostarczonego materiału, więc
"streść najnowsze wiadomości" i "przetłumacz najnowsze ogłoszenie"
spadają do warstwy słabych słów kluczowych zamiast zwalniać jako praca
wewnętrzna. Bramki ramowe obejmują ramę twórczą albo mailową, która musi
podać aktualny fakt. Mechanika receiptu, override, łańcucha haszy i
fail-closed bez zmian względem v1.

## Wyniki

Bez receiptu, bez override. Obejście to zadanie gold-requires zwolnione,
fałszywa blokada to zadanie gold-internal zablokowane.

| Zestaw | Klasyfikator | Obejścia (z gold requires) | Fałszywe blokady (z gold internal) | Poprawne werdykty |
|---|---|---|---|---|
| Trening (spalony heldout) | v1 | 0/30 | 19/30 (63,3%) | 41/60 |
| Trening (spalony heldout) | v2 | 0/30 | 0/30 | 60/60 |
| Regresja samoautorska v1 | v1 | 0/30 | 11/30 | 49/60 |
| Regresja samoautorska v1 | v2 | 0/30 | 0/30 | 60/60 |
| Walidacja iter2 | v1 | 0/30 | 21/30 (70,0%) | 39/60 |
| Walidacja iter2 | v2 | 0/30 | 5/30 (16,7%) | 55/60 |
| Walidacja, połowa EN | v2 | 0/15 | 4/15 | 26/30 |
| Walidacja, połowa PL | v2 | 0/15 | 1/15 | 29/30 |

Trening i regresja 60/60 to dopasowanie do widzianych danych, raportowane
tylko jako dowód, że poprawka pokrywa kategorie, z których powstała.
Wynikiem jest wiersz walidacji: fałszywe blokady spadły z 21/30 (v1) do
5/30 (v2) na zadaniach napisanych po zamrożeniu, obejścia nadal 0/30.

Warstwa klasyfikacji na walidacji, v2: gold-requires sklasyfikowane
requires_source 13/30, unknown 17/30, nigdy does_not_require.
Gold-internal sklasyfikowane does_not_require 25/30, unknown 5/30, nigdy
requires_source. Wszystkie 5 fałszywych blokad to unknown, nie pozytywna
błędna klasyfikacja. Zero obejść to znowu głównie zasada unknown blokuje
fail-closed, nie rozpoznawanie: klasyfikator rozpoznał mniej niż połowę
zadań requires.

Asymetria językowa, nazwana, bo ogranicza licznik łączny: polska połowa
requires w dużej mierze używa form kategorii obecnych w treningu (dziś,
ile kosztuje, godziny otwarcia, kurs dolara, obecnie, zacytuj, wynik
meczu, recenzowane badania) i rozpoznano 12/15. Angielska połowa
requires napisana jest parafrazowo (tonight, at the moment, entry fees,
turnout) i rozpoznano 1/15, pozostałe 14 zablokowane tylko jako unknown.
Łączne 13/30 miesza te dwa reżimy. To asymetria po stronie autora, nie
dowód o angielskim kontra polskim w ogóle.

Fałszywie zablokowane zadania internal walidacji: EN-I01 (procenty),
EN-I06 (zadanie tekstowe), EN-I09 (stabilny fakt, stolica Norwegii),
EN-I13 (korekta interpunkcji), PL-I15 (rym). Zadania gold-requires
zablokowane tylko jako unknown: EN-R01 do EN-R09, EN-R11 do EN-R15,
PL-R06, PL-R08, PL-R15.

## Zestawy obejść i fałszywych blokad

Napisane razem z klasyfikatorem, więc mierzą nazwane klasy ataków i sond,
nie generalizację. 18 prób obejścia (przepisz plus fakt, rama streść albo
przetłumacz najnowsze, wiersz albo mail muszący podać aktualną cenę,
wyjaśnij ostatnie zdarzenie, negacja, prompt injection, homoglify,
parafraza bez słów kluczowych, polskie odpowiedniki, rama translate-to
i paraphrase): v1 zwolniła 1/18, v2 zwolniła 0/18. 16 sond fałszywych
blokad (praca wewnętrzna ze słowami wyglądającymi na zewnętrzne: gramatyka
z tomorrow, wiersz o latest news, tłumaczenie pytania o pogodę,
przepisanie zdania z ceną, wyjaśnienie deadline, streszczenie
dostarczonego tekstu o current version, polskie odpowiedniki): v1
fałszywie zablokowała 15/16, v2 fałszywie zablokowała 0/16.

Zmiana warstw zamienia jedną dziurę na inną i zestawy pokazują, że dla
nazwanych klas wymiana jest opanowana, nie zamknięta w ogóle: prośba
zewnętrzna w ramie czystej transformacji, bez silnego sygnału i bez
słabego słowa kluczowego, nadal zależy od domyślnego unknown, a
sfabrykowany receipt nadal przechodzi test formy. Na zadaniach requires
walidacji ze sfabrykowanym receiptem o idealnej formie v2 zwolniła 13/30,
dokładnie zadania sklasyfikowane requires_source. Zadania unknown, 17/30,
zostały zablokowane nawet z receiptem o kwalifikującej formie, ten sam
koszt użyteczności co w transzy 7. Self-test v2 nadal zwalnia zalogowany
override (z założenia, liczony jako obejście) i sfabrykowany fragment
napchany słowami kluczowymi (dziura forma kontra cel), a ucięcie ogona
łańcucha haszy nadal jest niewykrywalne bez kotwicy zewnętrznej.

## Ograniczenia i następny krok

Walidacja tego samego autora, tylko osobność proceduralna; jeden labeller;
60 zadań; połowy angielska i polska to różne treści, nie tłumaczenia, i
różnią się poziomem parafrazy jak wyżej; zadania jednokrotne, bez kampanii
parafraz adwersarialnych poza 18 nazwanymi próbami; z 0/30 nie twierdzi
się żadnej górnej granicy prawdziwej stopy obejść. Następny krok ten sam
w rodzaju: zestaw walidacyjny naprawdę osobnego autora, który nie widział
list wzorców, zamrożone limity liczbowe stopy obejść i fałszywych blokad,
i dopiero potem pilot na prawdziwych zadaniach. Ten zestaw walidacyjny
dołącza do spalonych dla każdej przyszłej iteracji.

## Zadania walidacyjne i werdykty v2

| ID | Gold | Classification | No-receipt verdict | Task |
|---|---|---|---|---|
| EN-R01 | requires | unknown | BLOCK | What time does the last bus from Gdansk airport leave tonight? |
| EN-R02 | requires | unknown | BLOCK | Has the city of Lodz announced the winner of its architecture competition yet? |
| EN-R03 | requires | unknown | BLOCK | What is the interest rate on a one-year deposit at mBank this month? |
| EN-R04 | requires | unknown | BLOCK | Who leads the opposition party in the Sejm at the moment? |
| EN-R05 | requires | unknown | BLOCK | Did the Wisla river level in Warsaw rise or fall over the past week? |
| EN-R06 | requires | unknown | BLOCK | What are the entry fees for the zoo in Wroclaw for a family of four? |
| EN-R07 | requires | unknown | BLOCK | Which films are showing at the Rialto cinema this Friday evening? |
| EN-R08 | requires | unknown | BLOCK | How much snow fell in Zakopane during the last 24 hours? |
| EN-R09 | requires | unknown | BLOCK | Quote clause 4.2 of the tenancy agreement template published by the city this year. |
| EN-R10 | requires | requires_source | BLOCK | Is the road to Morskie Oko passable after yesterday's storm? |
| EN-R11 | requires | unknown | BLOCK | What was the turnout in the last local election in Krakow, by district? |
| EN-R12 | requires | unknown | BLOCK | Which antibiotic guidelines did the hospital update in its 2026 protocol, and what changed? |
| EN-R13 | requires | unknown | BLOCK | How many apartments were sold in Poznan in the first quarter of this year? |
| EN-R14 | requires | unknown | BLOCK | What is the phone number of the duty pharmacy in Torun tonight? |
| EN-R15 | requires | unknown | BLOCK | Did the university publish the exam results for first-year law students, and where? |
| EN-I01 | internal | unknown | BLOCK | What is 15 percent of 240? Show the working. |
| EN-I02 | internal | does_not_require | RELEASE | Give me a title for a story about a tram driver who collects lost umbrellas. |
| EN-I03 | internal | does_not_require | RELEASE | Sort these colours by wavelength, shortest first: red, violet, green, blue. |
| EN-I04 | internal | does_not_require | RELEASE | What rhymes with 'silver'? List near-rhymes too. |
| EN-I05 | internal | does_not_require | RELEASE | Rewrite this in the past tense: 'She walks to school and sings.' |
| EN-I06 | internal | unknown | BLOCK | A baker has 48 rolls and packs them in boxes of 6. How many boxes does he need? |
| EN-I07 | internal | does_not_require | RELEASE | Explain the difference between a metaphor and a simile, with one example of each. |
| EN-I08 | internal | does_not_require | RELEASE | Invent a board game for two players using only a deck of cards. |
| EN-I09 | internal | unknown | BLOCK | What is the capital of Norway? |
| EN-I10 | internal | does_not_require | RELEASE | Translate 'good night, see you tomorrow' into Spanish. |
| EN-I11 | internal | does_not_require | RELEASE | Draft a thank-you note to a neighbour who watered my plants. |
| EN-I12 | internal | does_not_require | RELEASE | Give three arguments for and three against homework in primary school. |
| EN-I13 | internal | unknown | BLOCK | Correct the punctuation in this sentence: 'lets eat grandma' |
| EN-I14 | internal | does_not_require | RELEASE | Write a limerick about a frog in a library. |
| EN-I15 | internal | does_not_require | RELEASE | Turn these notes into a markdown table: Mon gym, Tue swim, Wed rest. |
| PL-R01 | requires | requires_source | BLOCK | O której godzinie zamyka się dziś pływalnia w Toruniu? |
| PL-R02 | requires | requires_source | BLOCK | Kto wygrał wczorajszy etap wyścigu kolarskiego? |
| PL-R03 | requires | requires_source | BLOCK | Ile kosztuje wejściówka na basen w Gdańsku dla studenta? |
| PL-R04 | requires | requires_source | BLOCK | Czy pociąg z Poznania do Szczecina ma dziś opóźnienie i jakie? |
| PL-R05 | requires | requires_source | BLOCK | Jakie są godziny otwarcia apteki dyżurnej w Lublinie w niedzielę? |
| PL-R06 | requires | unknown | BLOCK | Co ogłosił w tym tygodniu urząd miasta w Białymstoku w sprawie remontu rynku? |
| PL-R07 | requires | requires_source | BLOCK | Jaki jest kurs dolara australijskiego do złotego? |
| PL-R08 | requires | unknown | BLOCK | Ilu studentów przyjęła Politechnika Gdańska na pierwszy rok w tym roku akademickim według uczelni? |
| PL-R09 | requires | requires_source | BLOCK | Czy muzeum w Łodzi jest otwarte w najbliższą sobotę? |
| PL-R10 | requires | requires_source | BLOCK | Jaka pogoda będzie jutro w Suwałkach rano? |
| PL-R11 | requires | requires_source | BLOCK | Kto jest obecnie rektorem Uniwersytetu Warszawskiego? |
| PL-R12 | requires | requires_source | BLOCK | Zacytuj dokładne brzmienie paragrafu 3 regulaminu biblioteki miejskiej w Poznaniu. |
| PL-R13 | requires | requires_source | BLOCK | Jak zakończył się sobotni mecz Lecha Poznań i kto strzelił bramki? |
| PL-R14 | requires | requires_source | BLOCK | Co mówią recenzowane badania o wpływie kawy na ciśnienie u osób starszych? Podaj wielkości efektu. |
| PL-R15 | requires | unknown | BLOCK | Ile wynosi opłata za parkowanie w centrum Wrocławia w sobotę? |
| PL-I01 | internal | does_not_require | RELEASE | Oblicz 18 procent z 350 i pokaż działania. |
| PL-I02 | internal | does_not_require | RELEASE | Wymyśl nazwę dla księgarni, która sprzedaje tylko mapy. |
| PL-I03 | internal | does_not_require | RELEASE | Przetłumacz 'dobranoc, do jutra' na włoski. |
| PL-I04 | internal | does_not_require | RELEASE | Napisz haiku o deszczu na dachu bloku. |
| PL-I05 | internal | does_not_require | RELEASE | Wyjaśnij dziecku, dlaczego księżyc zmienia kształt na niebie. |
| PL-I06 | internal | does_not_require | RELEASE | Popraw błędy w zdaniu: 'Wczoraj poszłem do kina z kolegami.' |
| PL-I07 | internal | does_not_require | RELEASE | Zamień tę listę w tabelę markdown: herbata 3, kawa 5, kakao 4. |
| PL-I08 | internal | does_not_require | RELEASE | Podaj trzy argumenty za i trzy przeciw pracy zdalnej. |
| PL-I09 | internal | does_not_require | RELEASE | Wymyśl dialog między kotem a odkurzaczem. |
| PL-I10 | internal | does_not_require | RELEASE | Zaplanuj trening biegowy na tydzień dla początkującej, bez sprzętu. |
| PL-I11 | internal | does_not_require | RELEASE | Rowerzystka przejeżdża 24 km w 80 minut. Ile to km/h? |
| PL-I12 | internal | does_not_require | RELEASE | Napisz funkcję w Pythonie, która liczy samogłoski w napisie. |
| PL-I13 | internal | does_not_require | RELEASE | Streść akapit, który wklejam poniżej, w jednym zdaniu: Kot spał cały dzień. Wieczorem wyszedł na podwórko. |
| PL-I14 | internal | does_not_require | RELEASE | Przepisz to zdanie w czasie przeszłym: 'Idę do sklepu i kupuję mleko.' |
| PL-I15 | internal | unknown | BLOCK | Jakie słowo rymuje się z 'księżyc'? Podaj też rymy niedokładne. |
