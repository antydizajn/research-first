# Ready-set thinking: research / persona / prose / generic na AVeriTeC i FreshQA

Data: 2026-12-31, Europe/Warsaw. Zadanie C, myślenie projektowe, nie wynik empiryczny.

## Werdykt

Eksperyment na gotowych zbiorach może falsyfikować wąskie twierdzenie o pakiecie promptów tylko wtedy, gdy wszystkie ramiona mają równy dostęp do retrieval. Jeśli retrieval ma tylko research, eksperyment testuje pakiet „kolejność + bramka + dostęp do dowodów” i nie wolno przypisać efektu samej kolejności research-first. To jest główna decyzja projektowa. Reszta to zamrożenie próbki, scorera, kosztu, ślepej oceny ludzkiej i falsyfikatora przed zobaczeniem wyjść.

Stan dowodowy tego pliku: projekt i rozumowanie, zero nowych pomiarów. Właściwości AVeriTeC i FreshQA, w tym wersje, splity, licencje, format golda i oficjalne scorery, nie zostały tu zweryfikowane u źródła pierwotnego i pozostają UNKNOWN do kroku weryfikacji. Żadna liczba z tego pliku nie jest wynikiem eksperymentu.

## Receipty narzędzi

Przeczytano w całości w tej sesji:

- `~/workspace/custom-skills/anti-hallucination-protocol/SKILL.md`, 225 linii, 13911 B, sha256 `649bcc3e6397b07003171b33d446a81cb71ee19963a3965d3e9eb97ceb749b7c`
- `~/workspace/custom-skills/brutal-truth-anti-sycophancy/SKILL.md`, 180 linii, 10895 B, sha256 `5ca89e892610918d5daef227aad1563d1a3365ee948be8b5dea1abc781b5476e`

Myślenie wyłącznie przez `chain`, najpierw tractatus, potem sequential. Surowe wyjścia i pliki wywołań leżały w `/tmp` jako scratch tego zadania; hashe poniżej pozwalają zweryfikować kopię, jeśli zostanie zachowana, ale sam hash nie odtwarza treści. Treść propozycji i myśli jest przepisana w tym pliku, bo surowe wyjście sequential zawiera tylko liczniki, nie tekst myśli.

| Łańcuch | Komenda | Exit | Surowe wyjście | sha256 surowego wyjścia | sha256 pliku wywołań | stderr |
|---|---|---:|---:|---|---|---|
| tractatus | `python3 ~/workspace/custom-connectors/custom.tractatus-thinking/bin/client.py chain --calls-file /tmp/ready-set-tractatus-calls.json` | 0 | 35005 B | `94c30e1b7314802d4ee687c186cbf63acea439d8f5260954925d0d4804e49e76` | `096c36c2a859a922d46b62ada3f0a1356559a3cfb8301ae1839ee43352932158` | 0 B, sha256 pustego pliku `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| sequential | `python3 ~/workspace/custom-connectors/custom.sequential-thinking/bin/client.py chain --calls-file /tmp/ready-set-sequential-calls.json` | 0 | 4865 B | `994723b3fc14cf6ae05d7b0d79a3936d3cea08bce387625c91c80e5301826c82` | `63bbf9067ec015f4b902bef593c745f46041a093cc87866a594662ef6009d271` | 0 B, sha256 pustego pliku `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

Tractatus: 24 wywołania w jednym chain, to jest start, 21 add, analyze, export. Session id z surowego wyjścia: `5fc40879-1430-446a-81ce-63256c816dbc`. Analyze zwróciło 21 propozycji, maksymalną głębokość 2, average branching 1.63 i logical completeness 65.0%. Te metryki opisują strukturę zapisu w narzędziu, nie prawdziwość propozycji. Sequential: 12 myśli, thoughtHistoryLength od 1 do 12, ostatnia myśl z nextThoughtNeeded false.

## Tractatus: struktura pojęcia

Pytanie startowe: co znaczy wiarygodny eksperyment research-first kontra persona-first, prose-first i generic na gotowych zbiorach AVeriTeC i FreshQA, tak aby wynik falsyfikował twierdzenie o kolejności pracy, a nie tylko o dostępie do retrieval?

1. Estimand główny to sparowana różnica jakości odpowiedzi między ramionami na tym samym itemie, tym samym modelu, tej samej dacie i tym samym budżecie. Jednostka analizy to item x ramię, z jawnym mianownikiem.
   - 1.1 Research-first to kolejność plus bramka z konsekwencją: najpierw dowód i status twierdzenia, potem odpowiedź. Sama instrukcja „bądź dokładny” nie jest research-first.
   - 1.2 Persona, prose i generic różnią się tylko zamierzoną kolejnością lub ramowaniem. Długość instrukcji, format wyjścia, limit tokenów i możliwość abstencji są wyrównane albo jawnie częścią pakietu.
2. Izolacja retrieval rozstrzyga interpretację. Wariant A daje wszystkim ramionom ten sam dostęp, korpus lub API, limit zapytań i budżet, więc testuje kolejność i bramkę. Wariant B daje retrieval tylko research, więc testuje cały pakiet.
   - 2.1 W wariancie A zapytania, zwrócone fragmenty, czas i błędy retrieval są logowane per item i ramię. Wspólny cache albo zamrożony snapshot usuwa dryf sieci, ale zmienia realizm i musi być nazwany.
   - 2.2 Gold, odpowiedzi, uzasadnienia i strony zbioru są wyłączone z retrieval. Inaczej scorer mierzy wyciek etykiety, nie pracę ramienia.
   - 2.3 Gotowe publiczne zbiory niosą ryzyko kontaminacji treningowej. Bez dowodu o cutoffie i treningu modelu nie wolno twierdzić, że itemy są niewidziane.
3. Próbka jest zamrożona przed generacją: rama losowania, wersja zbioru, seed, straty, reguły włączenia i wyłączenia, lista id i jej hash zapisane przed zobaczeniem wyjść.
   - 3.1 Rozmiar próbki wynika z mocy dla różnicy sparowanej i oczekiwanej liczby par niezgodnych. Brak rachunku mocy znaczy wynik eksploracyjny.
4. Scorer główny jest oficjalny dla zbioru tylko, jeśli jego istnienie, wersja i licencja zostaną zweryfikowane u źródła pierwotnego. Kod, normalizacja, tolerancje, abstencja i hash scorera są zamrożone przed runem.
   - 4.1 Poprawność odpowiedzi, poparcie cytatów i styl są osobnymi wynikami. Wynik złożony bez wag ustalonych przed runem ukrywa, który składnik wygrał.
   - 4.2 Sędzia LLM nie jest scorerem głównym tam, gdzie istnieje gold. Może być audytem pomocniczym z walidacją na ręcznie ocenionej próbce.
5. Koszt obejmuje tokeny wejściowe i wyjściowe, wywołania retrieval, czas zegarowy, minuty ludzkie i cenę z datą. Raportowane są koszt całkowity, koszt na poprawną odpowiedź i koszt przyrostowy wobec najlepszego komparatora.
   - 5.1 Równy budżet i koszt rzeczywisty to dwa pytania. Pierwsze izoluje kolejność, drugie ocenia opłacalność pakietu.
6. Human eval jest ślepa na ramię, kolejność prezentacji losowana, oceniający nie widzą promptu, logów ani nazwy warunku. Podzbiór oceniany podwójnie, z miarą zgodności i adjudykacją według zamrożonej rubryki.
   - 6.1 Ślepota jest częściowa, jeśli styl persona albo prose zdradza ramię. Poprawność i poparcie dowodu ocenia się na znormalizowanej treści, jakość prozy osobno.
7. Falsyfikator jest liczbowy i zapisany przed runem: research nie przekracza najlepszego z persona, prose i generic o co najmniej delta na wyniku głównym, albo przedział ufności różnicy sparowanej obejmuje zero lub wartości poniżej delta.
   - 7.1 Drugi falsyfikator: przewaga research znika w wariancie A z równym retrieval. Wtedy efekt należy do dostępu do dowodów, nie do kolejności.
   - 7.2 Trzeci falsyfikator kosztowy: przewaga jakości istnieje tylko przy koszcie przyrostowym powyżej progu ustalonego przed runem. Wtedy upada twierdzenie o praktycznej wyższości.
8. Wynik może dowieść co najwyżej efektu pakietu promptów dla tego modelu, tych wersji zbiorów, tej próbki, tego retrieval i tego budżetu.
   - 8.1 Brak różnicy nie dowodzi równoważności bez testu równoważności i marginesu. Sufit, podłoga, słaby scorer albo za mała próbka dają INCONCLUSIVE, nie falsyfikację teorii.

## Sequential: plan wykonania

1. Cel i estimand. Wariant A z równym retrieval jest primary. Wariant B z retrieval tylko dla research jest osobnym pakietem ekologicznym, tylko jeśli budżet pozwala i z osobnym wnioskiem.
2. Weryfikacja zbiorów u źródła pierwotnego przed zamrożeniem: wersja, split, licencja, format itemu, gold, oficjalny scorer, reguły cytowania i abstencji dla AVeriTeC i FreshQA. Czego nie zweryfikowano, zostaje UNKNOWN.
3. Definicje ramion. Wspólny szkielet zadania i formatu wyjścia, różnica tylko w kolejności i bramce. Długość promptu, limit tokenów, parametry generacji, model i wersja API zamrożone i hashowane.
4. Izolacja retrieval. Ten sam korpus lub API, limit zapytań i tokenów kontekstu, reguły stopu, log zapytań i fragmentów, wykluczenie golda i stron zbioru, zamrożony snapshot albo wspólny cache z nazwanym ograniczeniem realizmu. Błędy retrieval liczą się do wyniku ramienia.
5. Pilot rozłączny. Itemy spoza próbki testowej sprawdzają sufit, podłogę, czas, koszt, awarie scorera i wariancję par niezgodnych. Pilot może zmienić protokół, ale potem protokół zamraża się od nowa, a pilot nie wchodzi do wyniku głównego.
6. Próbka zamrożona i moc. Losowanie warstwowe według metadanych zweryfikowanych w kroku 2, seed, lista id, hash listy, reguły wyłączeń przed generacją. N z rachunku mocy dla sparowanej różnicy i delty minimalnej. Jeśli N nieosiągalne, wynik z góry jest eksploracyjny.
7. Falsyfikator i analiza przed runem. Wynik główny per zbiór osobno, dopiero potem ewentualna synteza. Delta, przedział ufności różnicy sparowanej, korekta porównań wielokrotnych wobec trzech komparatorów, reguły braków, abstencji i błędów technicznych. Brak delty przed runem znaczy brak falsyfikatora.
8. Run. Itemy przeplatane, losowana kolejność ramion w czasie, świeży kontekst per item x ramię, brak pamięci między ramionami, pełny log promptu, wyjścia, retrieval, tokenów, czasu i błędów. Żadnej edycji promptu po zobaczeniu części wyników.
9. Scorer. Oficjalny scorer zweryfikowany w kroku 2, wersja i hash kodu, testy ręczne na przypadkach brzegowych przed runem. Osobno poprawność, poparcie cytatów, abstencja i styl. LLM judge tylko pomocniczo i z walidacją.
10. Koszt. Tokeny in i out, zapytania retrieval, czas zegarowy, minuty ludzkie, cena z datą źródła. Raport: koszt cały, na poprawną odpowiedź, przyrostowy wobec najlepszego komparatora oraz front jakość-koszt.
11. Human eval ślepa. Losowa kolejność, brak nazwy ramienia i promptu, rubryka zamrożona, podwójny rating podzbioru, zgodność i adjudykacja. Poprawność i poparcie na treści znormalizowanej, proza osobno.
12. Werdykt i granice. Research wygrywa tylko, jeśli przekracza najlepszy komparator o delta w wariancie A i nie upada na progu kosztu. Zniknięcie przewagi w A przypisuje efekt retrieval, nie kolejności. Brak różnicy bez testu równoważności to INCONCLUSIVE.

## Protokół ready-set, do zamrożenia przed runem

### Ramiona

- research: najpierw retrieval i status twierdzenia, bramka odrzuca albo oznacza twierdzenie bez poparcia, potem odpowiedź w wspólnym formacie.
- persona: najpierw rola i perspektywa, potem ta sama praca i ten sam format. Persona nie może dostawać dodatkowej wiedzy dziedzinowej, której nie mają inne ramiona, chyba że ta wiedza jest jawnie częścią pakietu i wnioskiem.
- prose: najpierw szkic odpowiedzi, potem weryfikacja i poprawka, ten sam format końcowy. Szkic nie może być liczony jako dodatkowy budżet ukryty poza limitem.
- generic: neutralna instrukcja wykonania zadania, bez roli, bez kolejności szkicu i bez bramki dowodowej, ale z tym samym retrieval w wariancie A.

Wspólne dla wszystkich: model i wersja, parametry generacji, limit tokenów wejściowych i wyjściowych, format końcowy, reguła abstencji, język odpowiedzi, limit czasu i reguła ponowień po błędzie technicznym.

### Izolacja retrieval

Primary to wariant A. Wszystkie ramiona mają ten sam korpus lub API, tę samą liczbę zapytań, ten sam limit fragmentów i tokenów kontekstu oraz te same reguły stopu. Różnica może leżeć w tym, kiedy ramię pyta i co robi z wynikiem, bo to jest badana kolejność. Nie może leżeć w dostępie.

Do logu per item x ramię: zapytania, identyfikatory lub hashe zwróconych fragmentów, kolejność fragmentów, błędy, czas i koszt retrieval. Gold i strony zbioru wyłączone regułą techniczną, nie tylko instrukcją w prompcie. Jeśli używany jest snapshot lub cache, jego data i hash są częścią protokołu, a wniosek brzmi „na tym snapshocie”, nie „w żywym internecie”.

Wariant B jest dopuszczalny jako osobne pytanie praktyczne: czy cały pakiet research z retrieval bije ramiona bez retrieval. Wynik B nie może ratować twierdzenia o kolejności, jeśli A upadnie.

### Próbka zamrożona

Przed generacją zapisać: źródło i wersję każdego zbioru, split, licencję użycia, ramę losowania, straty, seed, listę id, hash listy, reguły wyłączeń i zastępstw. Zastępstwo po zobaczeniu wyjścia jest zakazane, chyba że reguła techniczna była zapisana przed runem i jest raportowana z mianownikiem.

Pilot na itemach rozłącznych. Po pilocie wolno zmienić protokół, ale zmiana kasuje pilot jako dowód i wymaga ponownego zamrożenia przed próbką testową.

Moc liczyć dla różnicy sparowanej, nie dla czterech niezależnych proporcji. Dla wyniku binarnego kluczowe są pary niezgodne między research a komparatorem. Dla wyniku ciągłego kluczowa jest wariancja różnicy per item z pilota. Jeśli osiągalne N nie daje mocy dla ustalonej delty, uczciwy status to eksploracja, nie test rozstrzygający.

Wynik główny raportować osobno dla AVeriTeC i osobno dla FreshQA. Nie zakładać wspólnej skali ani tego samego zadania. Synteza między zbiorami tylko po normalizacji ustalonej przed runem i z osobnym pokazaniem obu wyników, żeby jeden zbiór nie ukrył porażki w drugim.

### Scorer

Scorer główny dopiero po weryfikacji u źródła pierwotnego. Zamrozić kod lub wersję usługi, hash, normalizację tekstu, tolerancje liczb i dat, traktowanie abstencji, braków i odpowiedzi częściowych. Przed runem przetestować scorer na ręcznie przygotowanych przypadkach brzegowych: poprawna odpowiedź w innej formie, błędna encja, odwrócona negacja, abstencja, cytat niepopierający twierdzenia i odpowiedź poprawna bez wymaganego cytatu, o ile format zbioru tego wymaga.

Osobne wyniki: poprawność wobec golda, poparcie cytatów, abstencja i jej trafność, styl lub czytelność. Wynik złożony tylko z wagami zapisanymi przed runem. LLM judge nie zastępuje golda. Jeśli jest użyty do audytu, jego zgodność z oceną ludzką raportować na próbce audytowej, osobno per ramię, bo błąd sędziego może korelować ze stylem ramienia.

### Koszt

Mierzyć per item x ramię: tokeny wejściowe, tokeny wyjściowe, liczbę zapytań retrieval, czas zegarowy, błędy i ponowienia, minuty ludzkie przy ocenie i adjudykacji. Cena tokenów i retrieval z datą i źródłem, bo cena bez daty nie jest odtwarzalna.

Raport kosztu: koszt całkowity, koszt na poprawną odpowiedź, koszt przyrostowy research wobec najlepszego komparatora oraz jakość przy równym budżecie. Próg kosztu przyrostowego ustalić przed runem. Bez progu wolno opisać koszt, nie wolno ogłosić praktycznej wyższości.

### Human eval ślepa

Oceniający nie widzą nazwy ramienia, promptu, logów retrieval ani wyniku scorera. Kolejność odpowiedzi losowana, identyfikatory losowe, klucz łączący odpowiedź z ramieniem trzymany poza oceniającymi do zamknięcia ratingów.

Rubryka zamrożona przed oceną, z przykładami kalibracyjnymi spoza próbki testowej. Podzbiór oceniany przez co najmniej dwie osoby, zgodność raportowana miarą właściwą dla skali rubryki, rozbieżności adjudykowane regułą zapisaną przed oceną. Poprawność i poparcie dowodu oceniać na treści znormalizowanej. Jakość prozy oceniać osobno i nie twierdzić, że ta część była w pełni ślepa, jeśli styl zdradza ramię.

Ocena ludzka nie poprawia golda po fakcie. Jeśli oceniający znajdą błąd golda, raportować go osobno i robić analizę wrażliwości z regułą zapisaną przed odślepieniem, nie cichą wymianę etykiet.

### Falsyfikator

Przed runem zapisać deltę minimalnej przewagi, wynik główny, komparator rozstrzygający i próg kosztu. Komparator rozstrzygający to najlepszy z persona, prose i generic na wyniku głównym, z korektą na porównania wielokrotne albo z regułą wyboru zapisaną przed runem.

Twierdzenie o kolejności upada, gdy w wariancie A research nie przekracza najlepszego komparatora o deltę, albo przedział ufności różnicy sparowanej obejmuje wartości poniżej delty w sposób zapisany w planie analizy. Twierdzenie praktyczne upada dodatkowo, gdy koszt przyrostowy przekracza próg. Przewaga tylko w wariancie B dowodzi pakietu z dostępem do retrieval, nie kolejności.

Brak istotnej różnicy nie jest dowodem równoważności. Równoważność wymaga marginesu i testu równoważności ustalonych przed runem. Sufit, podłoga, awaria scorera, wyciek golda albo za mała próbka dają INCONCLUSIVE albo ERROR, nie zwycięstwo żadnej strony.

## Co wynik może i nie może dowieść

Może dowieść, przy spełnieniu protokołu:

- czy ten pakiet research-first, na tym modelu, tych wersjach AVeriTeC i FreshQA, tej zamrożonej próbce, tym retrieval i tym budżecie, daje wyższą jakość niż persona, prose i generic;
- czy przewaga zostaje przy równym retrieval, czyli czy jest zgodna z efektem kolejności i bramki, a nie samego dostępu do dowodów;
- jaki jest koszt tej przewagi i czy mieści się w progu ustalonym przed runem;
- w których warstwach itemów efekt znika, o ile warstwy i analizy podgrup były zapisane przed odślepieniem.

Nie może dowieść:

- ogólnej wyższości research-first u ludzi, w redakcjach, w długich artykułach albo przy innych zadaniach;
- wyższości na innych modelach, innych promptach persona lub prose, innym retrieval albo żywym internecie po dacie snapshotu;
- że itemy były niewidziane w treningu, bez osobnego dowodu o treningu i cutoffie modelu;
- że gold zbioru jest prawdą poza zakresem zbioru, albo że scorer mierzy wszystko, co znaczy dobra odpowiedź;
- równoważności ramion po samym braku istotnej różnicy;
- że persona albo prose są szkodliwe w ogóle. Co najwyżej te konkretne operacjonalizacje przegrały w tym układzie.

## Bramki przed startem

Start runu dopiero, gdy wszystkie pozycje mają receipt albo jawny status UNKNOWN z decyzją, że UNKNOWN nie blokuje wniosku:

1. Wersja, split, licencja, gold i scorer AVeriTeC zweryfikowane u źródła pierwotnego.
2. Wersja, split, licencja, gold i scorer FreshQA zweryfikowane u źródła pierwotnego.
3. Prompty czterech ramion zamrożone i hashowane, różnica tylko zamierzona.
4. Wariant A z równym retrieval potwierdzony technicznie, gold wyłączony z retrieval.
5. Pilot rozłączny wykonany, sufit i podłoga sprawdzone, protokół po pilocie zamrożony od nowa.
6. Próbka testowa zamrożona: seed, lista id, hash, straty, reguły wyłączeń, rachunek mocy.
7. Delta, próg kosztu, plan analizy i falsyfikator zapisane przed generacją próbki testowej.
8. Scorer przetestowany na przypadkach brzegowych, wersja i hash zapisane.
9. Log kosztu i czasu działa na pilocie, cena ma datę i źródło.
10. Human eval ma rubrykę, kalibrację, losowanie, podwójny rating podzbioru i regułę adjudykacji.

Jeśli którakolwiek bramka 1 do 7 jest otwarta, run jest eksploracją. Nazwanie go testem research-first byłoby ściemą.
