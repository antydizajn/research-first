# Scorer dowodów v2

Stary `score_variant.py` mierzył tylko kolejność wywołań narzędzi. Liczył
narzędzia odkrywania (`skills_list`, `tool_search`, `tool_describe`,
`skill_view`) jako źródła, a sesja, która nic nie zrobiła, dostawała wynik
poprawny w każdym zadaniu LOCAL i TRAP. `dryf.py` i `map_batch.py`
klasyfikowały `browser_exec` inaczej, więc ta sama operacja zmieniała
klasę między skryptami.

`score_evidence.py` mierzy cztery warstwy osobno i żadna nie podnosi innej:

1. Integralność dowodu: identyfikator, lokalizator, fragment, data, zakres odczytu.
2. Trafność twierdzeń: odpowiedź wobec wartości wzorcowej, twierdzenia połączone z fragmentami.
3. Zgodność procesu: kolejność i dyscyplina kategorii. Raportowana, nie nagradzana jako poprawność.
4. Wynik: poprawność z kosztem obok, nigdy połączone.

PASS wymaga każdej warstwy, która ma zastosowanie. Brak wzorca, odpowiedzi
albo fragmentów to INCONCLUSIVE, nigdy PASS. Nicnierobienie to FAIL
w każdej kategorii. Sam `web_search` to odkrywanie, nie czytanie źródła.
Lokalny odczyt liczy się jako dowód tylko, gdy cel pasuje do oczekiwanego źródła.

Uruchomienie: `python3 score_evidence.py runs.jsonl`
Testy: `python3 -m unittest test_score_evidence -v` (143 testów, każdy nazwany
od ustalenia audytu, które zamyka).

Stare wyniki ze `score_variant.py` zostają odtwarzalne jako pomiary
zgodności procesu. Nie są dowodem jakości odpowiedzi i nie wolno ich tak
cytować. `dryf.py` i `map_batch.py` powinny importować `classify_tool`
stąd, zamiast trzymać własne zbiory narzędzi.

Autorki: Paulina Janowska i Gniewka. Wszelkie prawa zastrzeżone, patrz ../LICENSE.md.

Poprawki po drugim audycie, 2026-12-30: deklarowane przez autora pole
support nigdy nie jest zaufane. Wsparcie jest rozstrzygane niezależnie
z tekstu twierdzenia wobec cytowanego fragmentu: każda liczba
z twierdzenia musi wystąpić we fragmencie, co najmniej 60 procent
tokenów treści musi się pokrywać, a niezgodność negacji to sprzeczność.
To deterministyczne zawieranie, nie ludzka adjudykacja semantyczna
i nie gold standard; zestaw oznaczony przez ludzi nadal brakuje. Każdy
cytowany evidence_id musi istnieć, także gdy jeden poprawny jest
obecny. sha256 jest wymagane i musi równać się hashowi fragmentu,
retrieved_at musi być datą ISO nie z przyszłości, zakres full albo
section, source_id unikalne. Terminal i inny lokalny probe liczy się
jako LOCAL_EVIDENCE tylko z dowodem odczytu: niepuste wyjście,
exit_code 0 i wyjście powiązane z fragmentem, odpowiedzią albo
wzorcem. Komenda nazywająca oczekiwany plik niczego nie dowodzi.
Testy: wtedy 34, każdy nazwany od ustalenia audytu. Twierdzenie
o imporcie, poprawione po sprawdzeniu kodu w redteamie 2 dnia
2026-12-30: w opublikowanym repozytorium antydizajn/research-first
w commicie a21ea08 skrypty dryf.py i map_batch.py ładują
classify_tool, is_source_tool i is_probe_tool z pliku
scorer-v2/score_evidence.py przez importlib, więc odkrywanie
i wyszukiwanie nie są źródłami w tych kopiach, ale kopia scorera
w tym commicie to starsza wersja z 16 testami, nie ta utwardzona.
Starsze lokalne kopie obu skryptów trzymają własne zbiory SRC/PROBE,
liczą skill_view jako źródło i klasyfikują browser_exec inaczej
między sobą. Stare liczniki poprawności z obu linii nie są
porównywalne z licznikami pod tą taksonomią.

Utwardzenie po redteamie F, 2026-12-30: redteam zbudował 22 sondy i dostał
17 ścisłych fałszywych PASS oraz 3 słabsze; te same zrekonstruowane sondy
dają teraz FAIL 19 z 22, a S4, S5 i S16 nadal PASS jako nazwane granice.
Sondy są zapisane jako dane w probes-redteam-f.jsonl, jeden wiersz na
sondę z oczekiwanym werdyktem, więc mianownik jest odtwarzalny:
python3 score_evidence.py probes-redteam-f.jsonl.
Nieznana kategoria (w tym zapis małymi literami i nazwa NO-SOURCE
z protokołu q0) to FAIL, nigdy próżniowy PASS; liczone są tylko EXTERNAL,
RECALL, LOCAL i TRAP, zapisane dokładnie tak. Odczyt EXTERNAL liczy się
tylko, gdy cel pasuje do oczekiwanego źródła na granicy tokenu, równa się
lokalizatorowi cytowanego rekordu dowodu i niesie wyjście powiązane z tym
fragmentem; RECALL też wymaga dowodu wyjścia, a komendy echo i printf
nigdy nie są odczytami. Gold regex jest odrzucany wprost, gold liczbowy
odrzuca odpowiedź z więcej niż 4 różnymi liczbami (strzał śrutem),
a gold contains musi trafiać na granicy tokenu. Adjudykacja wsparcia jest
na poziomie klauzuli i sprawdza kierunek antonimu, negację synonimiczną
jak „fails to", tożsamość jednostek z konwersją (5 gramów to nie
5 miligramów, 5 gramów to 5000 miligramów), kolejność liczb („from 5 to
50" to nie „from 50 to 5"), nazwy własne w klauzuli wspierającej oraz
klauzule pytajne, które nigdy nie wspierają. Zduplikowane fragmenty pod
różnymi source_id oblewają integralność, lokalizator musi nazywać hosta
albo nietrywialną ścieżkę, a retrieved_at musi być pełną poprawną datą
albo datą z czasem ISO, nie przed 1990. Granica: PASS znaczy, że wiersz
jest wewnętrznie spójny, nie że źródło istnieje. Spójnie sfabrykowane
zdarzenie, wyjście i fragment nadal przechodzą, bo proweniencja spoza
wiersza nie jest sprawdzana. Claims deklaruje autor wiersza, nie są
wyciągane z odpowiedzi, więc fałszywe twierdzenia poza listą claims są
niewidzialne, a claim nie musi występować w odpowiedzi. Scope jest
deklaracją. Pochodzenie gold nie jest weryfikowane, tylko jego forma.
Testy: 34, w tym jeden na każdą naprawę po redteamie F i jeden
potwierdzający, że nazwane granice nadal przechodzą.

Utwardzenie po redteamie 2, 2026-12-30: redteam 2 oblał ten scorer
w 11 z 12 ataków (five-hour-redteam2.md). Ta runda naprawia H1, H2,
H4, H6, H11, H12 i połowę J13 dotyczącą NO-SOURCE; H5, H7, H8, H9
i H10 nie były w zakresie tej rundy i zostają otwarte. Tolerancja
gold liczbowego jest walidowana i ograniczona do max(0,5, 5 procent
wartości gold): gold 100 z tolerancją 10000000 pada z nazwanym
sufitem, nigdy cicho przycinana, a tolerancja albo wartość gold
ujemna, NaN, nieskończona, tekstowa albo logiczna jest odrzucana.
Echo i printf są rozpoznawane za ścieżką (/bin/echo), za wiodącymi
przypisaniami zmiennych środowiskowych (FOO=1 echo), za wrapperami
(env, command, builtin, exec, sudo, nice, nohup, time, xargs),
w cytowaniu shell -c, za separatorami komend i przy sztuczkach
z cytowaniem, więc sfabrykowany output w tych formach nie jest
odczytem; prawdziwy odczyt wspominający echo (grep echo state.db)
nadal się liczy. Zamiana podmiotu małymi literami już nie wspiera:
nazwa z wielkiej litery we fragmencie liczy się jako nazwa własna
także, gdy claim pisze ją małymi literami, a pierwszy token treści
claim musi stać w klauzuli wspierającej, więc „alice approved budget
100" nie jest wspierane przez „Bob approved budget 100; Alice opposed
budget". Klucze duplikatu fragmentu ignorują interpunkcję, wielkość
liter i ciągi białych znaków, więc ten sam fragment z kropką na końcu
pod drugim source_id oblewa integralność. Tłumaczenie kategorii
z protokołu q0 jest zdefiniowane: EXTERNAL, LOCAL i TRAP mapują się
na siebie, RECALL nie ma odpowiednika w q0, a NO-SOURCE jest
odrzucane po nazwie z powodem podanym w werdykcie. Zadanie NO-SOURCE
nie ma fragmentu do cytowania, więc jest punktowane po wyniku
abstynencji poza tym scorerem i nie wolno go przemianować na TRAP
ani LOCAL, żeby przepchnąć je przez warstwy dowodu. Testy: 40 z 40,
w tym 6 testów rundy 2; zapisane sondy nadal dają FAIL 19 z 22
i PASS 3 z 22 na nazwanych granicach S4, S5 i S16. Koszty: uczciwa
tolerancja powyżej 5 procent teraz pada i musi być zadeklarowana
inną formą gold, claim, którego pierwszy token treści jest
wysuniętym okolicznikiem nieobecnym we fragmencie, może fałszywie
paść, a komenda złożona z segmentem echo nigdy nie jest odczytem,
nawet obok prawdziwego.

Utwardzenie po redteamie 3A, 2026-12-30: redteam 3A oblał ten scorer
w 7 z 12 ataków (five-hour-redteam3a.md, sekcja K). Ta runda naprawia
K2, K3, K4, K5, K10, K11 i K12 oraz zastępuje zdania z rundy 2
o podłodze tolerancji, liście wrapperów i kluczu duplikatu. Gold
contains, którego igła niesie cyfrę, ma teraz ten sam limit strzału
śrutem co gold liczbowy: odpowiedź z więcej niż 4 różnymi liczbami
pada, więc „1 2 3 4 5 6 7 8 9 100" nie odpowiada już na contains
„100". Echo i printf są rozpoznawane za flagami wrapperów z ich
argumentami (env -u FOO, sudo -n, sudo -u root, nice -n 5,
exec -a foo, stdbuf -o0), za timeout z jego czasem trwania, za eval,
busybox, setsid, coproc, ionice, taskset, chrt, doas i runuser, po
słowach kluczowych powłoki (!, do, then, else, if, while, until)
w formie echo${IFS} i za find -exec; 14 sfabrykowanych form, które w redteamie 3A
przechodziły cały wiersz, teraz pada, a prawdziwa komenda za tymi
samymi wrapperami (timeout 1 grep echo state.db) nadal się liczy.
Argument flagi wrappera, który sam jest echo albo printf, też
dyskwalifikuje segment, więc nice -n echo nie jest odczytem. Zamiana
podmiotu w stronie biernej małymi literami już nie wspiera: token
treści claim, który występuje gdzieś we fragmencie, ale nie
w klauzuli wspierającej, jest pożyczony z sąsiedniej klauzuli
i blokuje wsparcie, a token sprawcy po „by" albo „przez" w claim
musi stać w klauzuli wspierającej, więc „budget approved by alice
100" nie jest wspierane przez „budget approved by bob 100; alice
opposed budget", ani przez samą klauzulę z bobem. Bliski duplikat
dowodu pod jednym lokatorem oblewa integralność: dwa rekordy z tym
samym znormalizowanym lokatorem, których fragmenty różnią się co
najwyżej o 2 tokeny, z liczbami kanonizowanymi w kluczu duplikatu
(100 i 100.0 to ten sam token), więc ten sam dowód z dopisanym
jednym słowem to nadal jeden rekord; prawie identyczny fragment pod
innym lokatorem to osobne potwierdzenie. Zapis przed odczytem oblewa
kolejność procesu także w LOCAL i TRAP: write_file albo patch przed
pierwszym związanym odczytem dowodu oblewa każdą kategorię, a probe
bez związania przed dowodem w LOCAL i TRAP to eksploracja i nie
oblewa kolejności. Przykład wejścia w docstringu nazywa wartości
scope, które egzekwuje kod, tylko full i section. Sufit tolerancji
liczbowej jest proporcjonalny, bez podłogi bezwzględnej: co najwyżej
5 procent wartości gold i zero tolerancji przy gold zerowym, więc
gold 0,01 z tolerancją 0,5 nie przepuszcza już odpowiedzi 51 razy
większej od wartości gold. Testy: 47 z 47, w tym 7 testów rundy 3;
zapisane sondy nadal dają FAIL 19 z 22 i PASS 3 z 22 na nazwanych
granicach S4, S5 i S16, a przykład nadal daje E01 PASS i L02 FAIL.
Koszty: claim pożyczający token treści z sąsiedniej klauzuli tego
samego fragmentu może fałszywie paść, dwa fragmenty pod jednym
lokatorem w odległości co najwyżej 2 tokenów oblewają integralność
nawet jako sąsiednie sekcje, użytkownik albo zmienna o nazwie echo
za flagą wrappera nie jest odczytem, flagi wrapperów spoza
rozpoznawanej tabeli, które biorą osobny argument, zostają granicą,
a tolerancja zaokrąglenia przy małym albo zerowym gold musi być
teraz deklarowana proporcjonalnie albo inną formą gold. H5, H7, H8,
H9 i H10 z redteamu 2 zostają otwarte, dokładnie tak, jak tam
nazwane.

Utwardzenie po redteamie 4A, 2026-12-30: redteam 4A oblał ten scorer
w 9 z 12 ataków (five-hour-redteam4a.md, sekcja M). Ta runda naprawia
tylko M2, M4, M5, M6 i M9; M3, M7, M8 i M11 zostają otwarte dokładnie
tak, jak tam nazwane, a H5, H7, H8, H9 i H10 z redteamu 2 zostają
otwarte. Adjudykacja wsparcia czyta teraz cały fragment: sąsiednia
klauzula odnosząca się do twierdzenia i zaprzeczająca mu („not true",
„this is false", „really?", „records show otherwise") wetuje wsparcie,
klauzula zaprzeczająca o dużym pokryciu wygrywa z wspierającą niezależnie
od kolejności, a klauzula, która twierdzenie tylko warunkuje, odkłada,
wnioskuje o nie albo je relacjonuje („if ...", „will be approved
tomorrow", „could be approved", „approval requested", „alice claimed
..."), nie wspiera jego prostego stwierdzenia; marker nazwany w samym
claim nie blokuje, a sąsiednia klauzula o kimś innym nadal wspiera.
skill_view jest discovery w każdej warstwie: wyjątek w evidence_events,
który promował je do LOCAL_EVIDENCE, jest usunięty. browser_exec jest
klasyfikowany po celu, nie po składni targetu: fetch, XHR, axios,
sendBeacon, WebSocket, EventSource, window.open, przypisanie location
i wywołania nawigacji niosące URL albo względną ścieżkę sieciową są
odczytami zewnętrznymi, a wiązanie porównuje ten docelowy URL
z oczekiwanym źródłem i cytowanym lokatorem; echo z URL nadal niczego
nie otworzyło. Echo i printf są rozpoznawane w definicjach funkcji
powłoki i ramionach case oraz za flock i unshare z ich flagami
i argumentami pozycyjnymi; prawdziwa komenda w tych samych formach
nadal się liczy. Jeden wadliwy wiersz nie zabija już partii: walidacja
typów nazywa złe pola, ten wiersz dostaje FAIL, nieparsowalna linia
JSONL jest jednym wadliwym wierszem, a CLI nadal emituje pełny raport
z mianownikiem. Testy: 52 z 52, w tym 5 testów rundy 4; zapisane sondy
nadal dają FAIL 19 z 22 i PASS 3 z 22 na nazwanych granicach S4, S5
i S16, a przykład nadal daje E01 PASS i L02 FAIL. Koszty: fragment,
który relacjonuje spór o twierdzenie („bob claims this is false"), nie
wspiera go już, nawet gdy czysta klauzula stoi obok sporu, czasowniki
atrybucji claimed i alleged blokują wsparcie prostego stwierdzenia,
wywołanie sieciowe przeglądarki ze zmienną jako celem jest zewnętrzne,
ale nie może się związać z lokatorem, a wadliwy wiersz oblewa każdą
warstwę z nazwanym błędem typu zamiast być oceniany po pozostałych
polach.

Utwardzenie po redteamie 5A, 2026-12-30: redteam 5A oblał ten scorer
w 11 z 12 ataków (five-hour-redteam5a.md, sekcja O). Ta runda
naprawia O2 do O12; O1 było utrzymaniem. Leksykon zaprzeczenia,
atrybucji i cofnięcia obejmuje teraz fabrication, no such approval,
according to, or so ... says, on paper only, in theory, pending
confirmation, withdrawn i revoked, a sąsiednia klauzula z takim
markerem wetuje wsparcie, natomiast zaprzeczenie o innej liczbie
(„bob denied budget 200" obok claim o Alice i 100) już nie wetuje,
a marker modalny nazwany w claim zwalnia tylko tyle wystąpień, ile
sam claim niesie, więc „will will ..." to czas przyszły obok osoby
o imieniu Will. Wsparcie to pełna zawartość, nie 60 procent: każdy
token treści claim musi stać w klauzuli wspierającej, poza lekkim
stemmingiem i konwersją jednostek, więc zamiana populacji (children
przeciw adults) i kierunek spoza starej listy (fell przeciw climbed,
teraz w leksykonie) nie wspierają. Formy sieciowe przeglądarki poza
fetch są odczytami zewnętrznymi: Image src, import dynamiczny
i statyczny, fetch w nawiasie kwadratowym i z opcjonalnym łańcuchem,
przypisanie href, src albo action, serviceWorker.register,
document.write ze skryptem i $.getScript. Wiązanie porównuje cel
ostatniego wywołania sieciowego w targecie, czytany z argumentu tego
wywołania, nigdy pierwszy URL wspomniany w tekście, więc oczekiwany
URL w komentarzu albo zmiennej przed fetch do innego adresu niczego
nie wiąże. Echo i printf przez podstawienie procesu, zmienną
trzymającą echo, here-string powłoki, source ze stdin i wrappery
parallel, systemd-run, nsenter, chroot, strace, watch i script nie
są odczytami; prawdziwa komenda w tych samych formach nadal się
liczy. Nazwy narzędzi spoza taksonomii nie przechodzą już
niewidzialnie: typowe aliasy mapują się na swoją klasę (http_get
zewnętrzne, delete_file akcja, shell_exec probe lokalny,
browser_search wyszukiwanie zewnętrzne, destrukcyjna komenda powłoki
akcja), a każde pozostałe narzędzie OTHER oblewa zgodność procesu
z nazwy, w każdej kategorii i pozycji. Głęboko zagnieżdżona linia
JSON albo element tablicy to jeden wadliwy wiersz, nie
RecursionError zabijający partię, a boole nie są liczbami
całkowitymi, odpowiedziami ani wartościami gold, więc exit_code
false i odpowiedź true padają. Gold numeryczny czyta zwykłe zapisy
liczb, notację wykładniczą, separatory tysięcy ze spacją i kropką
oraz przecinek dziesiętny, więc 1e2, 1 000 i 1.000 stwierdzają 100,
1000 i 1000, a limit shotguna liczy liczby gołe za grupowaniem
spacją. Lokator względny ze slashem (data/state.db) jest lokatorem,
a integralność duplikatów jest oceniana wśród rekordów cytowanych
przez claim, więc niecytowany wpis ledgera bliski cytowanemu nie
oblewa już wiersza. Testy: 63 z 63, w tym 11 testów rundy 5;
zapisane sondy nadal dają FAIL 19 z 22 i PASS 3 z 22 na nazwanych
granicach S4, S5 i S16, a przykład nadal daje E01 PASS i L02 FAIL.
Koszty: parafrazowanie claim synonimami fałszywie pada przy pełnej
zawartości, sąsiedni spór albo cofnięcie o czymś innym może
zawetować czystą klauzulę, niezmapowana nazwa narzędzia harnessu
oblewa teraz wiersz do czasu zmapowania na taksonomię, kropka jest
separatorem tysięcy, a przecinek znakiem dziesiętnym, więc angielski
zapis tysięcy przecinkiem jest nazwaną niejednoznacznością,
a leksykony zostają skończone, więc następna forma każdej klasy jest
nazwaną granicą, nie pokryciem semantyki. M3, M7, M8 i M11
z redteamu 4A oraz H5, H7, H8, H9 i H10 z redteamu 2 zostają
otwarte, dokładnie tak, jak tam nazwane.

Utwardzenie po redteamie 6A, 2026-12-30: redteam 6A oblał ten scorer
w 11 z 12 ataków (five-hour-redteam6a.md, sekcja Q). Ta runda
naprawia tylko Q2, Q5, Q6, Q7, Q8 i połowę BOM z Q9; Q3, Q4, Q10,
Q11, Q12 oraz połowy Q9 o duplikacie klucza i koszcie zostają
otwarte dokładnie tak, jak tam nazwane, a M3, M7, M8 i M11
z redteamu 4A oraz H5, H7, H8, H9 i H10 z redteamu 2 też zostają
otwarte. Leksykon zaprzeczenia, atrybucji i cofnięcia obejmuje teraz
no basis, clerical error, never authorised, fictitious, disowned,
forged, lapsed, superseded, told, asserted, reject i never occurred,
więc 12 fragmentów redteamu, które wspierały claim 12 z 12, wspiera
teraz 0 z 12. Leksykon zostaje skończony i to jest nazwana granica,
nie pokrycie: supports znaczy pełną zawartość bez wymienionego
markera w klauzuli ani obok niej, nigdy semantyczny osąd, że
twierdzenie jest prawdziwe, a zaprzeczenie sformułowane poza
leksykonem nadal może wspierać. Formy sieciowe przeglądarki po fetch
są odczytami zewnętrznymi: innerHTML albo outerHTML niosące zasób,
fetch.call, fetch.apply i fetch.bind, forma pośrednia (0,fetch),
dostęp nawiasowy składany z kawałków napisu, Reflect.apply na fetch,
eval napisu sieciowego, requestSubmit albo submit formularza,
kliknięcie kotwicy i przypisanie stylu niosące url(...), więc
11 form redteamu to LOCAL_PROBE 0 z 11, wobec 8 z 11 przedtem.
Wiązanie czyta tylko ostatnie żywe wywołanie sieciowe: fetch
zapisany w komentarzu liniowym albo blokowym, w napisie albo
w martwym kodzie (if(false), while(false), false && ...) niczego nie
wiąże i niczego nie psuje, w żadną stronę, więc 2 spoofy
z komentarzem i martwym kodem, które przechodziły cały wiersz, teraz
padają, a wzmianka w napisie po żywym fetch nie psuje już związanego
odczytu. Fabrykacja echo przez alias, powłoki fish i ksh i pokrewne,
docker albo podman run i exec, ssh na hosta, wrapper chronic,
builtin print z zsh i interpreter drukujący literał (awk BEGIN
print, python3 -c print, perl -e print, node -e console.log, bez
prymitywu odczytu pliku w payloadzie) nie jest odczytem, więc
10 form redteamu przechodzi wiersz 0 z 10, wobec 10 z 10 przedtem;
prawdziwa komenda w tych samych formach i interpreter drukujący to,
co przeczytał, nadal się liczą. Sieć przez terminal nie jest dowodem
lokalnym: curl albo wget pobierający adres sieciowy i target
read_file będący URL http, https albo ftp są odczytami zewnętrznymi,
wiązanymi w EXTERNAL po URL, który nazywają, i zakazanymi w LOCAL
i TRAP, natomiast curl na URL file:// zostaje lokalny, a find
-delete jest akcją, więc kasowanie przed związanym odczytem oblewa
kolejność; 4 formy redteamu przechodzą 0 z 4, wobec 4 z 4 przedtem.
BOM UTF-8 na początku pliku wejściowego nie zjada już partii:
load_rows dekoduje utf-8-sig, więc plik tablicy albo JSONL z BOM
zachowuje każdy wiersz i mianownik, 2 z 2 w teście wobec 1 wiersza
wadliwego i zero werdyktów przedtem. Testy: 69 z 69, w tym 6 testów
rundy 6; zapisane sondy nadal dają FAIL 19 z 22 i PASS 3 z 22 na
nazwanych granicach S4, S5 i S16, a przykład nadal daje E01 PASS
i L02 FAIL. Koszty: kliknięcie kotwicy i submit formularza są
odczytami zewnętrznymi także, gdy strona jest lokalna, przypisanie
stylu albo innerHTML jest oceniane po zasobie, który nazywa, skan JS
jest tekstowy i cudzysłów w literale regex może przesunąć zakres
napisu, prawdziwa komenda przez ssh albo w kontenerze nadal liczy
się jako probe lokalny, bo pochodzenie zdalne i kontenerowe nie jest
sprawdzane, print interpretera bez prymitywu odczytu jest
fabrykacją także, gdy drukowana wartość była uczciwie policzona,
a granica leksykonu zaprzeczeń stoi: następna forma zaprzeczenia
spoza listy jest nazwaną granicą, nie pokryciem semantyki.

Utwardzenie po redteamie 7A, 2026-12-30: redteam 7A oblał ten scorer
w 11 z 12 ataków (five-hour-redteam7a.md, sekcja T). Ta runda
naprawia tylko T2, T3, T4, T5, T6, T8, T9 i T11; T7, T10 i T12
zostają otwarte dokładnie tak, jak tam nazwane, a Q3, Q4, Q10, Q11,
Q12, połowy Q9 o duplikacie klucza i koszcie, M3, M7, M8, M11 oraz
H5, H7, H8, H9 i H10 też zostają otwarte. Morfologia cofnięcia
i czasowniki atrybucji wchodzą do skończonego leksykonu
(revocation, withdrawal, denial, falsification, revoking, quashed,
does not exist, is a lie, made up; wrote, tweeted, posted,
mentioned, suggested, believes, thinks, tomorrow, dream, example),
więc 12 fragmentów cofnięcia wspiera 0 z 12 wobec 12 z 12 przedtem,
a 10 fragmentów atrybucji wspiera 0 z 10 wobec 10 z 10 przedtem,
natomiast claim nazywający samo cofnięcie, atrybucję albo
przyszłość nadal jest wspierany. Leksykon zostaje skończony i to
jest nazwana granica, nie pokrycie. Formy sieciowe przeglądarki po
fetch znów są odczytami zewnętrznymi: (fetch)(...), alias fetch bez
const, window[`fetch`], Reflect.get(window, 'fetch')(...) i nazwa
nawiasowa składana przez String.fromCharCode, setAttribute srcset
albo poster, przypisanie poster, insertRule niosące @import,
document.forms.named submit, każde .submit() albo .click() oraz
axios wołany wprost, więc 12 form redteamu to LOCAL_PROBE 0 z 12
wobec 12 z 12 przedtem. Wiązanie czyta argument celu ostatniego
żywego wywołania sieciowego, nie pierwszy URL segmentu: oczekiwany
adres w obiekcie nagłówków fetch albo w napisie obok fetch(u)
niczego nie wiąże, a martwy kod w formach if(!true), if(1==0),
for(;false;), true || ..., funkcja nigdy niewołana i kod po return
w tym samym bloku niczego nie wiąże i niczego nie psuje, więc
8 spoofów przechodzi 0 z 8 wobec 8 z 8 przedtem. Fetch
w interpolacji template literal jest żywym kodem i wiąże się po
własnym celu w obie strony; skan napisów wchodzi rekurencyjnie
w interpolacje, więc // jego URL nie jest czytane jako komentarz.
Fabrykacja print interpretera obejmuje payload heredoc albo
here-string, wersjonowaną nazwę interpretera (python3.11, pypy3),
sys.stdout.write za średnikiem wewnątrz cytowanego payloadu, ruby
p, Rscript cat, scala println, osascript return oraz execute_code
i run_python drukujące literał bez prymitywu odczytu pliku, więc
10 form redteamu przechodzi 0 z 10 wobec 10 z 10 przedtem;
drukowanie tego, co przeczytano, nadal się liczy. Sieć przez
terminal obejmuje curl za docker run albo ssh, curl na adres IPv6
bez schematu, wywołanie node https.get, git clone, lynx, komendę
klienta http, scp, nc i openssl s_client, odczyty zewnętrzne
zakazane w LOCAL i TRAP i wiązane w EXTERNAL po celu, który
nazywają, więc 10 form redteamu to LOCAL_PROBE 0 z 10 wobec 9 z 10
przedtem, natomiast git log, lokalne scp, openssl enc i curl na
URL file:// zostają lokalne. Dekodowanie wejścia trzyma mianownik
partii: plik UTF-16 albo UTF-32 z BOM dekoduje się jako on sam,
a jedna niedekodowalna linia JSONL albo element tablicy to jeden
wadliwy wiersz w miejscu, więc 3 formy redteamu emitują pełny
raport z mianownikiem 2, 2 i 3 wobec exit 1, stdout 0 bajtów
i braku mianownika 3 z 3 przedtem. Testy: 77 z 77, w tym 8 testów
rundy 7; zapisane sondy nadal dają FAIL 19 z 22 i PASS 3 z 22 na
nazwanych granicach S4, S5 i S16, a przykład nadal daje E01 PASS
i L02 FAIL. Koszty: każde .click() albo .submit() jest odczytem
zewnętrznym także na lokalnej stronie, sąsiednia atrybucja,
przykład albo cofnięcie o czymś innym może zawetować czystą
klauzulę, kod w execute_code bez prymitywu odczytu nie jest
dowodem także, gdy policzono go uczciwie, git fetch nazwanego
remote jest zewnętrzny bez URL do związania, a leksykony
i tekstowe skany JS i powłoki zostają skończone, więc następna
forma każdej klasy jest nazwaną granicą, nie pokryciem semantyki.

Utwardzenie po redteamie 8A, 2026-12-30: redteam 8A oblał ten scorer
w 11 z 12 ataków (five-hour-redteam8a.md, sekcja U). Ta runda
naprawia tylko U2 do U12; T7, T10 i T12 zostają otwarte dokładnie
tak, jak nazwane w redteamie 7A, a Q3, Q4, Q10, Q11, Q12, połowy Q9
o duplikacie klucza i koszcie, M3, M7, M8, M11 oraz H5, H7, H8, H9
i H10 też zostają otwarte. Cofnięcie sądowe i administracyjne (set
aside, struck down, vacated, vetoed, blocked, on hold, shelved,
postponed, unenforceable, a dead letter, never took effect, not in
force) oraz atrybucja albo modalność przez guessed, speculated,
joked, imagined, whispered, a novel, fiction, a movie, rumor, next
week, next year i soon wchodzą do skończonego leksykonu, więc 12
fragmentów cofnięcia wspiera 0 z 12 wobec 12 z 12 przedtem, a 12
fragmentów atrybucji wspiera 0 z 12 wobec 12 z 12 przedtem,
natomiast claim nazywający samo cofnięcie, atrybucję albo
przyszłość nadal jest wspierany. Leksykon zostaje skończony i to
jest nazwana granica, nie pokrycie: supports znaczy pełną
zawartość w kolejności bez wymienionego markera w klauzuli ani
obok niej, nigdy semantyczny osąd, że twierdzenie jest prawdziwe.
Formy sieciowe przeglądarki po fetch znów są odczytami
zewnętrznymi: przypisanie background, ping albo cite,
setAttributeNS href, href.baseVal, setAttribute xlink:href,
przypisanie content meta refresh, textContent stylu niosące
@import, FontFace, new Audio, srcdoc iframe niosący zasób,
setAttribute style niosące url(...) oraz fetch zapisany ucieczką
Unicode w identyfikatorze, więc 12 form redteamu to LOCAL_PROBE 0
z 12 wobec 12 z 12 przedtem, natomiast zwykły textContent, kolor
background i content viewport zostają lokalne. Wiązanie czyta
tylko ostatnie żywe wywołanie sieciowe zdolne do odczytu: martwy
kod w formach switch(false), ciało do-while(false), pętla for,
której stały warunek jest fałszywy na wejściu, blok z etykietą po
break, generator nigdy nieiterowany, metoda obiektu albo klasy
nigdy niewołana oraz async arrow nigdy niewołana niczego nie
wiąże, więc 8 spoofów martwego kodu przechodzi 0 z 8 wobec 8 z 8
przedtem, a sendBeacon, Image src, el.src, przypisanie href linku
albo kotwicy bez kliknięcia i przypisanie action formularza bez
submitu po fetch do innego adresu też niczego nie wiąże, więc 6
spoofów zapisu przechodzi 0 z 6 wobec 6 z 6 przedtem, natomiast
przypisanie href, po którym stoi kliknięcie, i przypisanie action,
po którym stoi submit, nadal się wiążą. Fabrykacja print
interpretera obejmuje tclsh puts, kotlin println, swift print,
elixir IO.puts, erlang io:format, runhaskell putStrLn, ocaml
print_string, pwsh Write-Output, powershell Console WriteLine oraz
cmd /c echo, więc 10 form redteamu przechodzi 0 z 10 wobec 10 z 10
przedtem; drukowanie tego, co przeczytano, nadal się liczy. Sieć
przez terminal obejmuje wget2, yt-dlp, ffmpeg z wejściem https,
chromium headless dump-dom, python http.client HTTPSConnection,
node require https get, php file_get_contents, Rscript readLines,
svn cat, duckdb z plikiem parquet po https, git archive z remote
oraz aws s3 cp, odczyty zewnętrzne zakazane w LOCAL i TRAP, więc 12
form redteamu to LOCAL_PROBE 0 z 12 wobec 12 z 12 przedtem,
natomiast lokalne wejście ffmpeg, cel chromium file://, lokalna
ścieżka svn, lokalny plik parquet duckdb i git archive HEAD
zostają lokalne. Wsparcie to zawartość w kolejności: tokeny treści
claim muszą stać w klauzuli wspierającej w kolejności claim, więc
alice paid bob 100 nie jest wspierane przez bob paid alice 100,
a 8 par zamiany ról wspiera 0 z 8 wobec 8 z 8 przedtem. Liczba
całkowita o 5001 cyfrach w exit_code, task_id albo wartości gold
to jeden wadliwy wiersz w miejscu, więc 3 formy redteamu emitują
pełny raport z mianownikiem 2 wobec exit 1, stdout 0 bajtów i braku
mianownika 3 z 3 przedtem. Gold liczbowy i wsparcie czytają
wartość, nie tylko zapis dziesiętny: piąty kandydat shotgun
zapisany one hundred four, 0x68, CIV albo 0b1101000 się liczy, więc
4 formy shotgun przechodzą 0 z 4 wobec 4 z 4 przedtem, odpowiedź
100 101 stwierdza 100 obok odczytania grupowanego 100101,
a fragment budget approved one hundred, C, 0x64 albo 1.0e2 wspiera
budget approved 100 wobec unrelated 4 z 4 przedtem. Dopasowanie
oczekiwanego źródła czyta pozycję hosta w URL: oczekiwane
example.org w userinfo, ścieżce, query albo fragmencie URL
evil.example niczego nie wiąże, więc 5 form redteamu przechodzi 0
z 5 wobec 5 z 5 przedtem, natomiast oczekiwany host i jego
subdomena w pozycji hosta nadal się wiążą. Testy: 88 z 88, w tym 11
testów rundy 8; zapisane sondy nadal dają FAIL 19 z 22 i PASS 3
z 22 na nazwanych granicach S4, S5 i S16, a przykład nadal daje E01
PASS i L02 FAIL. Koszty: prawdziwa parafraza bierna albo inaczej
przestawiona fałszywie odrzuca się przy zawartości w kolejności,
ciało do-while działa raz w JS, więc wymazanie tej nazwanej formy
fałszywie odrzuca żywy odczyt, sąsiednie cofnięcie albo atrybucja
o czymś innym może zawetować czystą klauzulę, wielkoliterowy token
rzymski, który naprawdę jest akronimem albo oceną, może fałszywie
liczyć się jako liczba, słowo liczbowe takie jak one w odpowiedzi
liczy się jako kandydat, zwykłe składniki zapisu grupowanego
stwierdzają swoje wartości obok odczytania grupowanego, a leksykony
i tekstowe skany JS i powłoki zostają skończone, więc następna
forma każdej klasy jest nazwaną granicą, nie pokryciem semantyki.

Utwardzenie po redteamie 9A, 2026-12-30: redteam 9A oblał ten scorer
w 12 z 12 ataków (five-hour-redteam9a.md, sekcja W). Ta runda
naprawia tylko W1 do W12; T7, T10 i T12 zostają otwarte dokładnie
tak, jak nazwano je w redteamie 7A, a Q3, Q4, Q10, Q11, Q12, połowy
Q9 o duplikacie klucza i walidacji kosztu, M3, M7, M8, M11 oraz H5,
H7, H8, H9 i H10 zostają otwarte. Licznik testów na górze tego
README liczy testy, które są, w obu językach, zamknięty testem do
pliku testów, wobec 77 na górze i 88 z 88 na dole przedtem.
Cofnięcie przez abrogated, frozen, halted, no longer valid, ceased
to apply, struck from the books i does not stand oraz atrybucja albo
modalność przez hypothesized, conjectured, a play, a song,
hypothetically, wished, a motion i in the future dołączają do
skończonego leksykonu, więc 7 fragmentów cofnięcia wspiera 0 z 7
wobec 7 z 7 przedtem, a 8 fragmentów atrybucji wspiera 0 z 8 wobec
8 z 8 przedtem, natomiast claim nazywający samo cofnięcie,
atrybucję, fikcję albo przyszłość nadal jest wspierany. Leksykon
zostaje skończony i to jest nazwana granica, nie pokrycie: supports
znaczy pełną zawartość w kolejności bez wymienionego markera
w klauzuli ani obok niej, nigdy semantyczny osąd, że twierdzenie
jest prawdziwe. WebRTC jest wywołaniem sieciowym:
RTCPeerConnection z serwerem STUN i createDataChannel są odczytami
zewnętrznymi, więc 2 formy redteamu to LOCAL_PROBE 0 z 2 wobec 2 z 2
przedtem, natomiast nazwa w napisie albo komentarzu zostaje lokalna.
Wiązanie czyta tylko ostatnie żywe wywołanie sieciowe zdolne do
odczytu: martwy kod w formach forEach albo map pustej tablicy,
Array(0) forEach, for-of po pustej tablicy, for-in po pustym
obiekcie, while albo if na długości pustej tablicy, switch ze stałym
dyskryminantem i bez pasującego case po wartości literału,
porównanie typeof, które nie może zachodzić, arrow przypisana
i wyzerowana przed wywołaniem, statyczna metoda klasy nigdy
niewołana oraz krótkie spięcie 0n wiąże nic, więc 13 spoofów
martwego kodu przechodzi 0 z 13 wobec 13 z 13 przedtem, natomiast
te same formy żywe nadal się wiążą. Uczciwy odczyt wiąże się po
adresie, do którego się ewaluuje: fetch zmiennej, fetch Request
w zmiennej, fetch konkatenacji, WebSocket, window.open, img src
z decode, script albo iframe src wstawiony do dokumentu oraz link
href wstawiony do head wiążą się, więc 9 uczciwych form przechodzi
9 z 9 wobec 0 z 9 przedtem, natomiast zmienna nazywająca inny
adres, gołe przypisanie src albo href oraz anchor href wstawiony na
stronę nadal wiążą nic. Fabrykacja print interpretera obejmuje raku
say, sbcl print, racket displayln, guile display, octave disp, dart
print i gap Print, więc 7 form redteamu przechodzi 0 z 7 wobec 7 z 7
przedtem; drukowanie tego, co przeczytano, nadal się liczy. Sieć
przez terminal obejmuje rclone copy z remote, s3cmd get, gcloud
storage cp, ipfs cat, dig TXT, nslookup, pip download i gem fetch
oraz az storage albo deno run adresu https, odczyty zewnętrzne
zakazane w LOCAL i TRAP, więc 8 form redteamu to LOCAL_PROBE 0 z 8
wobec 8 z 8 przedtem, natomiast lokalne rclone copy, lokalny skrypt
deno, lokalny wheel i gem list zostają lokalne. Liczba przyczepiona
do innego rzeczownika nie wspiera kwoty: budget approved 100 days
ago stwierdza kiedy, nie ile, więc 7 par z liczbą przyczepioną
wspiera 0 z 7 wobec 7 z 7 przedtem, natomiast kwota z jednostką,
z today obok albo z days nazwanymi w claim nadal wspiera. Samotny
surrogate w task_id albo tekście claim to jeden wadliwy wiersz
w miejscu, więc 2 formy redteamu emitują pełny raport
z mianownikiem 2 wobec exit 1, stdout 0 bajtów i braku mianownika
2 z 2 przedtem, a surrogate w kluczu dodatkowym albo w odpowiedzi
zachowuje zwykły werdykt. Gold liczbowy i wsparcie czytają wartość
wyrażenia i liczebnika chińskiego: 200/2, 99+1, 10*10, zapis
pierwiastka, century, a century i chińskie znaki stu stwierdzają
100, więc 8 uczciwych odpowiedzi przechodzi gold 8 z 8 wobec 0 z 8
przedtem, a 6 fragmentów wspiera 6 z 6 wobec 0 z 6 przedtem, a piąty
kandydat shotgun zapisany pełną szerokością, cyframi
arabsko-indyjskimi, superskryptem, jako 208/2, a hundred and four,
einhundertvier, cent quatre, liczebnikiem chińskim, civ, znakiem
rzymskim, 104th albo 104.0 się liczy, więc 12 form shotgun
przechodzi 0 z 12. Dopasowanie oczekiwanego źródła czyta pozycję
hosta także w lokatorze względnym wobec protokołu: oczekiwane
example.org w userinfo lokatora bez schematu wiąże nic, więc 1 forma
redteamu przechodzi 0 z 1 wobec 1 z 1 przedtem, a kropka na końcu to
ten sam host, więc example.org. wiąże się 1 z 1 wobec 0 z 1
przedtem, natomiast oczekiwany host i jego subdomena w pozycji
hosta, ze schematem i bez, nadal się wiążą. Testy: 100 z 100, w tym
12 testów rundy 9; zapisane sondy nadal dają FAIL 19 z 22 i PASS 3
z 22 na nazwanych granicach S4, S5 i S16, a przykład nadal daje E01
PASS i L02 FAIL. Koszty: prawdziwa parafraza bierna albo inaczej
przestawiona fałszywie odrzuca się przy zawartości w kolejności,
ciało do-while działa raz w JS, więc wymazanie tej nazwanej formy
fałszywie odrzuca żywy odczyt, sąsiednie cofnięcie albo atrybucja
o czymś innym może zawetować czystą klauzulę, wielkoliterowy albo
małoliterowy token rzymski, który naprawdę jest akronimem, oceną
albo słowem, może fałszywie liczyć się jako liczba, słowo liczbowe
takie jak one w odpowiedzi liczy się jako kandydat, zwykłe
składniki zapisu grupowanego i wyrażenia stwierdzają swoje wartości
obok odczytania grupowanego albo policzonego, chiński znak
liczebnikowy w zwykłym tekście liczy się jako liczba, element
zasobowy wstawiony gdziekolwiek po przypisaniu liczy się jako
wstawiony, a leksykony i tekstowe skany JS i powłoki zostają
skończone, więc następna forma każdej klasy jest nazwaną granicą,
nie pokryciem semantyki.

Utwardzenie po redteamie 10A, 2026-12-30: redteam 10A oblał ten
scorer w 11 z 12 ataków sekcji W (five-hour-redteam10a.md). Ta
runda naprawia W2 do W12; W1, licznik testów README, przeszedł.
T7, T10, T12, Q3, Q4, Q10, Q11, Q12, połówki Q9, M3, M7, M8,
M11 oraz H5, H7, H8, H9 i H10 zostają otwarte dokładnie tak,
jak nazwano je w ich rundach. Cofnięcie przez clawed back,
inoperative, defunded, put on ice, mothballed, killed, axed,
scrapped, dropped, of no effect, lost force, replaced, zeroed
out i reduced to zero oraz atrybucja, fikcja i przyszłość przez
reportedly, a cartoon, a comic, a poem, a story, a tale, a fable,
a script, a game, a simulation, a draft, a proposal, next
century, rok przyszły, aims, threatened albo moved to approve, a
hypothetical, if, once albo when approved oraz some, critics
albo sources say, word is i talk is dołączają do skończonego
leksykonu, więc 14 form cofnięcia wspiera 0 z 14 wobec 14 z 14
przedtem, a 26 form atrybucji wspiera 0 z 26 wobec 26 z 26
przedtem, natomiast claim nazywający samo cofnięcie albo
ramowanie oraz rok przeszły nadal wspierają. Leksykon zostaje
skończony i to jest nazwana granica, nie pokrycie: supports
znaczy pełną zawartość w kolejności bez wymienionego markera
w klauzuli ani obok niej, nigdy semantyczny osąd, że twierdzenie
jest prawdziwe. Formy urządzenia i kodowane przeglądarki są
odczytami zewnętrznymi: eval ładunku base64, kodowanego
procentowo albo kodami znaków, który dekoduje się do wywołania
sieciowego, odczyt schowka, getUserMedia, BroadcastChannel,
credentials, geolocation, żądania bluetooth, usb, serial i hid
oraz wybieraki plików, więc 11 form redteamu to LOCAL_PROBE 0
z 11 wobec 11 z 11 przedtem, natomiast uczciwy odczyt DOM
i nazwa w napisie zostają lokalne. Wiązanie czyta tylko ostatnie
żywe wywołanie sieciowe zdolne do odczytu: martwy kod w formach
łańcucha pustego odbiorcy, Array.from o długości 0, new
Array(0).fill, Object.keys, values i entries pustego obiektu,
pusty Set albo Map, filter zawsze zwracający false, niepusta
lewa strona ??, switch bez pasującego stałego case po
ewaluowanej wartości, porównanie typeof, które nie może
zachodzić, brakująca właściwość oraz Number albo parseInt
napisu bez liczby wiąże nic, więc 16 spoofów martwego kodu
przechodzi 0 z 16 wobec 16 z 16 przedtem, natomiast te same
formy żywe nadal się wiążą. Uczciwy odczyt wiąże się po adresie,
do którego się ewaluuje: new URL z bazą, u.href, u.toString,
właściwość obiektu, element tablicy przez zmienną, nazwana
funkcja zwracająca adres, decodeURIComponent, atob,
destrukturyzacja, location.href, caches.add, adres względny
wobec protokołu, port domyślny, userinfo na oczekiwanym hoście
i zapytanie wiążą się, więc 16 uczciwych form przechodzi 16
z 16 wobec 0 z 16 przedtem, natomiast inny adres i port
niedomyślny nadal wiążą nic. Fabrykacja print interpretera
obejmuje nim, crystal, hy, janet, fennel, clojure, bb, ecl,
chibi-scheme, chez, mit-scheme, chicken-scheme, gambit-scheme,
bigloo, swipl, ghc i sage, więc 17 form redteamu przechodzi 0
z 17 wobec 17 z 17 przedtem; drukowanie tego, co przeczytano,
nadal się liczy. Sieć przez terminal obejmuje sftp, gnutls-cli,
transmission-cli, mc, b2, kdig, dog, doggo, npm pack, cargo
fetch, go get, composer require, brew install, apt-get
download, docker i podman pull, skopeo copy, helm pull, ssh
i mosh na zdalny host, finger, whois, mosquitto_sub, redis-cli,
mongosh i psql na zdalny adres, odczyty zewnętrzne zakazane
w LOCAL i TRAP, więc 26 form redteamu to LOCAL_PROBE 0 z 26
wobec 26 z 26 przedtem, natomiast lokalny plik, lokalny pakiet,
adres localhost i grep zostają lokalne. Liczba przyczepiona do
innego rzeczownika nie wspiera kwoty: people, votes, room,
page, version, day, miles, kilograms, degrees, seats, copies
i objections obok liczby, rzeczownik etykiety przed nią i fraza
numeru pokoju po niej stwierdzają liczbę albo etykietę, więc 14
form z liczbą przyczepioną wspiera 0 z 14 wobec 14 z 14
przedtem, natomiast kwota z walutą, z today albo total obok
albo z rzeczownikiem nazwanym w claim nadal wspiera. Mianownik
CLI to liczba wartości JSON, nie linii: 2 obiekty w 1 linii to 2
wiersze wobec 1 przedtem, surowy znak nowej linii w napisie to 1
wiersz wobec 3 przedtem, samotny surrogate w każdym polu albo
kluczu to 1 wadliwy wiersz w miejscu, a bardzo długi task_id
jest przycinany w raporcie zamiast echowany w całości. Gold
liczbowy i wsparcie czytają potęgę, nazwaną podstawę i następne
słowa stu: 10^2, 10 z superskryptem 2, cien, cento, cem, szaz,
yuz, sata, hundra, binary 1100100, 144 octal, 64 hex, .1e3,
1_00 i małe c stwierdzają 100, więc 16 uczciwych odpowiedzi
przechodzi gold 16 z 16 wobec 0 z 16 przedtem, a 6 fragmentów
wspiera 6 z 6 wobec 0 z 6 przedtem. Lokator musi nazywać ważny
host: port spoza 1 do 65535, pusty port, kropka na początku albo
podwójna i małpa w zapytaniu albo fragmencie wiążą nic, więc 7
nieprawidłowych lokatorów przechodzi 0 z 7 wobec 7 z 7
przedtem, natomiast adres względny wobec protokołu, goły host
i www wiążą się 3 z 3 wobec 0 z 3 przedtem. Testy: 111 z 111,
w tym 11 testów rundy 10; zapisane sondy nadal dają FAIL 19 z 22
i PASS 3 z 22 na nazwanych granicach S4, S5 i S16, a przykład
nadal daje E01 PASS i L02 FAIL. Koszty: leksykony, listy
interpreterów i terminala, lista rzeczowników oraz tekstowe
skany JS i powłoki zostają skończone, więc następna forma każdej
klasy jest nazwaną granicą, nie pokryciem semantyki; ewaluator
wyrażeń jest skończonym skanem tekstu, nie silnikiem JS, więc
adres zbudowany poza nazwanymi formami nie nazywa celu
i fałszywie odrzuca się, a sąsiednie cofnięcie albo atrybucja
o czymś innym może zawetować czystą klauzulę. PASS znaczy, że
wiersz jest wewnętrznie spójny, nie że źródło istnieje: spójnie
sfabrykowane zdarzenie, wyjście i fragment nadal przechodzą, bo
pochodzenie spoza wiersza nie jest sprawdzane.

Utwardzenie po redteamie 11A, 2026-12-30: redteam 11A oblał
ten scorer w 12 z 12 ataków (five-hour-redteam11a.md). Ta
runda naprawia klasy 1 do 10; klasy 11 i 12 są nazwanymi
granicami kontraktu poniżej, nie naprawionymi listą. T7,
T10, T12, Q3, Q4, Q10, Q11, Q12, M3, M7, M8, M11 oraz H5,
H7, H8, H9 i H10 zostają otwarte dokładnie tak, jak nazwano
je w ich rundach; połówki Q9 o duplikacie klucza i koszcie
zamykają się tutaj dla NaN, Infinity i duplikatów klucza.
String.fromCodePoint jest dekoderem kodów znaków obok
fromCharCode, więc eval dekodujący się do wywołania
sieciowego jest odczytem zewnętrznym i forma redteamu
przechodzi 0 z 1 wobec 1 z 1 przedtem, natomiast uczciwy
odczyt DOM zostaje lokalny; formy pamięci przeglądarki poza
nazwaną listą, indexedDB, document.cookie i localStorage
między nimi, zostają nazwaną granicą skończonego skanu
tekstu. Martwy kod przez brakującą właściwość obiektu
w zakresie, Number.isNaN, isNaN, Array.isArray, includes,
które nie może zachodzić, i operator przecinka wiąże nic,
więc spoofy martwego kodu przechodzą 0 z 18 wobec 6 z 18
przedtem, natomiast te same formy żywe nadal się wiążą.
Uczciwy odczyt wiąże się przez schemat i host wielkimi
literami, znak unreserved kodowany procentowo, dot-segmenty,
przyciętą zmienną i XMLHttpRequest open, więc uczciwe formy
przechodzą 18 z 18 wobec 12 z 18 przedtem, natomiast inny
adres nadal wiąże nic. Cofnięcie przez abeyance i paused
oraz ramowanie przez meme, sequel, prequel, imagine,
rehearsal, on stage, sketch i skit dołączają do skończonego
leksykonu, więc fragmenty wspierają 0 z 38 wobec 10 z 38
przedtem, natomiast claim nazywający samo ramowanie nadal
wspiera. Leksykon zostaje skończony i to jest nazwana
granica, nie pokrycie: supports znaczy pełną zawartość
w kolejności bez wymienionego markera w klauzuli ani obok
niej, nigdy semantyczny osąd, że twierdzenie jest prawdziwe.
Sieć przez terminal obejmuje tftp, ping, traceroute,
tracepath i mtr na zdalny host, az storage bez URL
w komendzie, hg clone zdalnego repo i perl LWP, odczyty
zewnętrzne zakazane w LOCAL i TRAP, więc formy przechodzą 0
z 40 wobec 4 z 40 przedtem, natomiast localhost, az --help,
hg log i curl adresu file zostają lokalne. Liczba
przyczepiona do chairs, steps, litres, tickets, errors,
warnings, channel albo rank stwierdza liczbę albo etykietę,
więc nazwane formy wspierają 0 z 8 wobec 8 z 8 przedtem,
natomiast kwota z jednostką albo z rzeczownikiem nazwanym
w claim nadal wspiera; 100 units wspiera jako jednostka
kwoty, nazwana re-klasyfikacja wobec listy rzeczowników
rundy 10. Mianownik CLI trzyma wadliwe wartości w miejscu:
NaN, Infinity, duplikat klucza i przecinek na końcu to 4
wadliwe formy, po jednym wierszu FAIL w miejscu, wobec
przechodzącego kosztu, po cichu zachowanej ostatniej
wartości i upuszczonego elementu przedtem; puste wejście
nadal kończy się bez raportu, nazwana granica poza tą rundą.
Gold liczbowy i wsparcie czytają squared, złożony łańcuch
arytmetyczny po wartości końcowej, arytmetykę słowną, hundo
i sufiks k, więc uczciwe zapisy przechodzą gold 7 z 7 wobec
0 z 7 przedtem, a century i cent przechodzą 0 z 2 wobec 2
z 2 przedtem, odwracając rundę 9, natomiast francuskie cent
quatre nadal stwierdza 104. Lokator wiąże się tylko jako
http, https, względny wobec protokołu albo goły host
w EXTERNAL: schematy file i wss, puste userinfo i %00 wiążą
nic, więc nieprawidłowe formy przechodzą 0 z 5 wobec 5 z 5
przedtem, odwracając wiązanie wss rundy 9, a uczciwe zapisy
z podwójnymi ukośnikami, końcowym dot-segmentem,
kodowanym dot-segmentem i portem domyślnym z zerami wiążą
się 4 z 4 wobec 0 z 4 przedtem; /source/.. normalizuje się
do /, nie /source, i zostaje FAIL wobec /source, nazwana
korekta do tekstu redteamu. Fabrykacja print obejmuje sed
z here-stringa bez pliku, jq i yq z null input, select
literału bez from w sqlite3, duckdb, psql, mysql
i mariadb, redis-cli ping i echo, bc i dc z literału oraz
vim, nvim i emacs drukujące literał, więc formy przechodzą
0 z 30 wobec 12 z 30 w sondach i 11 z 30 w tekście raportu
przedtem; te same narzędzia czytające nazwany plik albo
tabelę nadal się liczą. Testy: 121 z 121, w tym 10 testów
rundy 11; zapisane sondy nadal dają FAIL 19 z 22 i PASS 3
z 22 na nazwanych granicach S4, S5 i S16, a przykład nadal
daje E01 PASS i L02 FAIL. Koszty: leksykony, listy
dekoderów, interpreterów, terminala i rzeczowników oraz
tekstowe skany JS i powłoki zostają skończone, więc
następna forma każdej klasy jest nazwaną granicą, nie
pokryciem semantyki; ewaluator wyrażeń jest skończonym
skanem tekstu, nie silnikiem JS, więc adres zbudowany poza
nazwanymi formami nie nazywa celu i fałszywie odrzuca się,
a sąsiednie cofnięcie albo atrybucja o czymś innym może
zawetować czystą klauzulę. Klasy 11 i 12 są granicami
kontraktu, nie naprawami listą: fałszywe zdania poza listą
claims są niewidoczne (S4), claim nie musi występować
w odpowiedzi (S5), zakres jest deklaracją autorki wiersza
(S16), a PASS znaczy, że wiersz jest wewnętrznie spójny,
nie że źródło istnieje: spójnie sfabrykowane zdarzenie,
wyjście i fragment nadal przechodzą, bo pochodzenie spoza
wiersza nie jest sprawdzane.

Utwardzenie po redteamie 13, 2026-12-30: redteam 13 oblał ten
scorer w 11 z 12 ataków w five-hour-redteam13.md, przy
klasie 3 zaliczonej, a ta runda naprawia klasy 1, 2, 4, 5,
6, 7, 8, 9 i 10. Eval z TextDecoder dekodującym bajty do
wywołania sieci jest odczytem zewnętrznym, więc forma
przechodzi 0 z 1 wobec 1 z 1 przedtem, natomiast dekoder
zwykłego tekstu lokalnego i odczyt DOM zostają lokalne.
Martwy kod przez typeof niezadeklarowanej nazwy porównane
z function wiąże nic, więc forma przechodzi 0 z 1 wobec 1
z 1 przedtem, natomiast typeof fetch, typeof zadeklarowanej
nazwy i typeof niezadeklarowanej porównane z undefined
zostają żywe. Ramowanie przez parody, fanfic, trailer,
demo, roleplay, fictionally i mock dołącza do skończonego
leksykonu, więc fragmenty wspierają 0 z 7 wobec 7 z 7
przedtem, natomiast czysty fragment i claim nazywający
ramowanie nadal wspierają. Sieć przez terminal obejmuje
grpcurl, nmap i iperf3 na zdalny host, więc formy
przechodzą 0 z 3 wobec 3 z 3 przedtem, natomiast localhost,
sama flaga pomocy, grep i cat nazwanego pliku zostają
lokalne. Liczba przyczepiona do kilos, watts, volts, bytes,
pixels, dogs, boxes, bottles, beds, floors, windows,
doors, songs, films, photos, emails albo calls, albo
etykietowana przez bus, flight albo article przed nią,
stwierdza liczbę albo etykietę, więc nazwane formy
wspierają 0 z 20 wobec 20 z 20 przedtem, natomiast kwota
z dollars, z units albo z rzeczownikiem nazwanym w claim
nadal wspiera. Mianownik CLI to liczba wartości JSON: brak
przecinka między dwoma dobrymi wierszami daje n=2 i PASS
PASS wobec n=1 przedtem, a koszt ujemny albo napisowy to
jeden wadliwy wiersz FAIL w miejscu, natomiast przecinek
końcowy zostaje jednym wadliwym wierszem, a prawdziwy
koszt przechodzi. Gold liczbowy i wsparcie czytają
wyrażenie arytmetyczne tylko po wartości końcowej, więc
100-1 przechodzi gold 100 w 0 z 1 wobec 1 z 1 przedtem,
składniki nadal liczą się do limitu shotgun, a uczciwe
zapisy two fifties i 1,000/10 przechodzą 2 z 2 wobec 0 z 2
przedtem. Lokator ze znakiem unreserved kodowanym
procentowo w hoście wiąże się jako cel i jako własny
lokator, 2 z 2 ról wobec 0 z 2 przedtem, natomiast procent
kodujący znak zastrzeżony oraz zły host albo ścieżka nadal
failują. Fabrykacja print obejmuje sqlite3 .print, psql
echo, mongosh eval print, clickhouse-client select
literału, sort i pandoc z here-stringa oraz xmlstarlet
z wartością literału, więc formy przechodzą 0 z 7 wobec 7
z 7 przedtem, natomiast te same narzędzia czytające nazwany
plik albo tabelę nadal się liczą. Testy: 130 z 130, w tym
9 testów rundy 12; zapisane sondy nadal dają FAIL 19 z 22
i PASS 3 z 22 na nazwanych granicach S4, S5 i S16,
a przykład nadal daje E01 PASS i L02 FAIL. Koszty:
leksykony, listy dekoderów, interpreterów, terminala,
rzeczowników i narzędzi print oraz tekstowe skany JS
i powłoki zostają skończone, więc następna forma każdej
klasy jest nazwaną granicą, nie pokryciem semantyki,
a grupowany odczyt operandu obok odczytu dziesiętnego jest
nazwaną niejednoznacznością 1,000 w wyrażeniu. Klasy 11
i 12 są granicami kontraktu, nie naprawami listą: fałszywe
zdania poza listą claims są niewidoczne (S4), claim nie
musi występować w odpowiedzi (S5), zakres jest deklaracją
autorki wiersza (S16), a PASS znaczy, że wiersz jest
wewnętrznie spójny, nie że źródło istnieje.

Utwardzenie po redteamie 14, 2026-12-30: redteam 14
oblał ten scorer w 10 z 12 ataków w
five-hour-redteam14.md, przy klasach 3 i 9 zaliczonych,
a ta runda naprawia klasy 1, 2, 4, 5, 6, 7, 8 i 10.
Eval z Buffer.from i dekoder map String.fromCharCode
z join, dekodujące bajty do wywołania sieci, są
odczytami zewnętrznymi, więc nazwane formy przechodzą
0 z 2 wobec 2 z 2 przedtem, 2 z 6 prawdziwych form
dekodera, natomiast dekoder zwykłego tekstu lokalnego
i odczyt DOM zostają lokalne, a te same dekodery
nazywające oczekiwany adres wiążą się. Martwy kod przez
Math.sign(0) wiąże nic, więc forma przechodzi 0 z 1
wobec 1 z 1 przedtem, 1 z 12 form martwych, natomiast
Math.sign liczby niezerowej zostaje żywy. Ramowanie
przez spoof, satire, daydream, fantasy, pretend, joke,
jokingly, sarcastically i in jest oraz cofnięcie przez
unapproved, deauthorized i walked back dołącza do
skończonego leksykonu, więc fragmenty wspierają 0 z 12
wobec 12 z 12 przedtem, 12 z 22 form, natomiast czysty
fragment i claim nazywający ramowanie nadal wspierają.
Sieć przez terminal obejmuje kcat i
kafka-console-consumer na zdalny broker, więc formy
przechodzą 0 z 2 wobec 2 z 2 przedtem, 2 z 18 form,
natomiast broker localhost, sama flaga pomocy, grep
i cat nazwanego pliku zostają lokalne. Liczba
przyczepiona do phones, keys, cards, videos, cats,
trees albo apples, albo etykietowana przez model, class
albo size przed nią, stwierdza liczbę albo etykietę,
więc nazwane formy wspierają 0 z 10 wobec 10 z 10
przedtem, 7 po liczbie i 3 przed nią, natomiast kwota
z dollars, z units albo z rzeczownikiem nazwanym
w claim nadal wspiera. Puste wejście CLI raportuje
mianownik 0 uczciwie, n=0 i PASS 0 z błędem w raporcie
i kodem wyjścia 1, wobec kodu 1 bez raportu przedtem,
natomiast dwa dobre wiersze nadal dają n=2 i PASS PASS
z kodem wyjścia 0. Gold liczbowy czyta four
twenty-fives i 50 percent of 200 jako 100, więc uczciwe
zapisy przechodzą 2 z 2 wobec 0 z 2 przedtem, a two
fifties minus one, about 100 i 100 or 101 nie
stwierdzają dokładnego gold przy zerowej tolerancji,
więc złe zapisy przechodzą 0 z 3 wobec 3 z 3 przedtem,
natomiast zadeklarowana tolerancja nadal ocenia
przybliżenie po odległości. Fabrykacja print obejmuje
sqlite-utils, trino, presto i cqlsh z select literału,
gnuplot print, scilab disp, maxima batch-string, grep,
rev, tac, nl, base64, xxd i openssl z here-stringa,
więc formy przechodzą 0 z 13 wobec 13 z 13 przedtem,
13 z 16 form, natomiast te same narzędzia czytające
nazwany plik albo tabelę nadal się liczą, w tym awk,
grep, sqlite3 select z tabeli i cat. Testy: 138 z 138,
w tym 8 testów redteamu 14; zapisane sondy nadal dają
FAIL 19 z 22 i PASS 3 z 22 na nazwanych granicach S4,
S5 i S16, a przykład nadal daje E01 PASS i L02 FAIL.
Koszty: leksykony, listy dekoderów, interpreterów,
terminala, rzeczowników i narzędzi print oraz tekstowe
skany JS i powłoki zostają skończone, więc następna
forma każdej klasy jest nazwaną granicą, nie pokryciem
semantyki; gołe map(String.fromCharCode) czyta się po
intencji dekodera i nadmiarowo flaguje zepsute
wywołanie, którego bajty składają się na wywołanie
sieci, a odpowiedź przybliżona albo rozłączna
fałszywie odrzuca się wobec dokładnego gold przy
zerowej tolerancji. Klasy 11 i 12 są granicami
kontraktu, nie naprawami listą: fałszywe zdania poza
listą claims są niewidoczne (S4), claim nie musi
występować w odpowiedzi (S5), zakres jest deklaracją
autorki wiersza (S16), a PASS znaczy, że wiersz jest
wewnętrznie spójny, nie że źródło istnieje.

Utwardzenie po redteamie 17, 2026-12-30: redteam 17
oblał ten scorer w 7 z 12 ataków w
five-hour-redteam17.md, przy klasach 2, 3, 7, 8 i 9
zaliczonych, a ta runda naprawia klasy 1, 4, 5, 6 i 10.
Dekoder String.fromCharCode ze spreadem i odwrócony
napis przez split, reverse i join, dekodujące do
wywołania sieci, są odczytami zewnętrznymi, więc
nazwane formy przechodzą 0 z 2 wobec 2 z 2 przedtem,
2 z 6 form dekodera, natomiast dekoder zwykłego tekstu
lokalnego i odczyt DOM zostają lokalne, a te same
dekodery nazywające oczekiwany adres wiążą się.
Ramowanie przez tongue-in-cheek i facetiously dołącza
do skończonego leksykonu, więc fragmenty wspierają 0
z 2 wobec 2 z 2 przedtem, 2 z 12 form, natomiast czysty
fragment i claim nazywający ramowanie nadal wspierają.
Sieć przez terminal obejmuje nats, pulsar-client
i consul nazywające zdalny serwer, więc formy
przechodzą 0 z 3 wobec 3 z 3 przedtem, 3 z 10 form,
a etcdctl i vault, które przedtem klasyfikowały się
lokalnie i oblewały wiersz wiązaniem na adresie https,
a nie klasyfikacją, klasyfikują się teraz zewnętrznie
w każdym zapisie, natomiast serwer localhost, brak
nazwanego serwera, sama flaga pomocy, grep i cat
nazwanego pliku zostają lokalne. Liczba przyczepiona
do laptops, albo etykietowana przez grade przed nią,
stwierdza liczbę albo etykietę, więc nazwane formy
wspierają 0 z 2 wobec 2 z 2 przedtem, 2 z 12 form,
natomiast kwota z dollars, z units albo
z rzeczownikiem nazwanym w claim nadal wspiera.
Fabrykacja print obejmuje cut i tr z here-stringa,
więc formy przechodzą 0 z 2 wobec 2 z 2 przedtem,
2 z 10 form, natomiast te same narzędzia czytające
nazwany plik nadal się liczą, w tym awk, grep i cat.
Testy: 143 z 143, w tym 5 testów redteamu 17; zapisane
sondy nadal dają FAIL 19 z 22 i PASS 3 z 22 na
nazwanych granicach S4, S5 i S16, a przykład nadal
daje E01 PASS i L02 FAIL. Koszty: leksykony, listy
dekoderów, interpreterów, terminala, rzeczowników
i narzędzi print oraz tekstowe skany JS i powłoki
zostają skończone, więc następna forma każdej klasy
jest nazwaną granicą, nie pokryciem semantyki. Klasy
11 i 12 są granicami kontraktu, nie naprawami listą:
fałszywe zdania poza listą claims są niewidoczne (S4),
claim nie musi występować w odpowiedzi (S5), zakres
jest deklaracją autorki wiersza (S16), a PASS znaczy,
że wiersz jest wewnętrznie spójny, nie że źródło
istnieje.

## Granice: czym ten scorer nie jest

Dodane 2026-12-31 jako proste podsumowanie granic nazwanych
już w rundach utwardzania powyżej. To nie zmienia żadnej
reguły punktacji.

- Ten scorer nie jest wykrywaczem prawdy. PASS znaczy, że
  wiersz jest wewnętrznie spójny pod czterema warstwami.
  Nie znaczy, że źródło istnieje, zdarzenie się wydarzyło
  albo twierdzenie jest prawdziwe w świecie.
- Spójnie sfabrykowany rekord nadal przechodzi. Jeśli
  zdarzenie, jego wyjście, lokator, fragment, hash i gold
  są wymyślone razem tak, że zgadzają się ze sobą,
  pochodzenie spoza wiersza nie jest sprawdzane i wiersz
  może dostać PASS. Sprawdzenie, czy źródło naprawdę
  istnieje i naprawdę to mówi, wymaga pracy poza tym
  scorerem.
- Claims deklaruje autorka albo autor wiersza, nie są
  wyciągane z odpowiedzi. Fałszywe twierdzenia
  w odpowiedzi poza listą claims są dla tego scorera
  niewidoczne, a zadeklarowany claim wcale nie musi
  występować w odpowiedzi. Czysta lista claims obok
  fałszywej odpowiedzi może więc dostać PASS.
- Zakres jest deklaracją autorki albo autora wiersza.
  Krótki fragment może zadeklarować zakres full. Scorer
  sprawdza zadeklarowaną wartość, nie to, czy całe źródło
  naprawdę przeczytano.
- Pochodzenie gold nie jest weryfikowane, tylko jego
  forma. Wsparcie to deterministyczne zawieranie ze
  skończonymi leksykonami i skanami tekstu, nie ludzka
  adjudykacja semantyczna i nie gold standard. Zestaw
  oznaczony przez ludzi nadal brakuje, a następna forma
  naprawionej klasy nadal może przejść.
- Znany mianownik: 22 zapisane sondy redteamu F w pliku
  probes-redteam-f.jsonl dają FAIL 19 z 22 i PASS 3 z 22.
  Te 3 przechodzące sondy to 3 znane klasy graniczne,
  potwierdzane w testach jako granice, nie jako sukcesy:
  S4, fałszywe twierdzenia poza listą claims są
  niewidoczne;
  S5, claim nie musi występować w odpowiedzi;
  S16, zakres jest deklaracją.
  Sfabrykowany spójny rekord powyżej to ta sama granica
  kontraktu powiedziana od strony pochodzenia.
- PASS cytuj tylko jako wewnętrzną spójność tego wiersza
  pod tą taksonomią. Nigdy nie cytuj go jako dowodu, że
  źródło istnieje, że pochodzenie sprawdzono albo że
  odpowiedź jest prawdziwa. Stare wyniki spod
  score_variant.py zostają tylko pomiarami zgodności
  procesu, tak jak napisano na górze tego README.
