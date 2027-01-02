# Dostępność danych i kodu, pakiet research-first 2027-01-02-r19

Autorki tego zapisu: Paulina Janowska i Gniewka, razem.
Angielski odpowiednik: `data-code-availability-en.md`. Żaden
język nie rozstrzyga; przy różnicy rządzi twierdzenie węższe.

## Werdykt najpierw

Ten pakiet nie zawiera plików kodu ani plików danych surowych.
To jest wynik, nie szczegół. Z 85 plików pakietu dane niosą trzy
rejestry bramki w formacie JSONL
(`gate/manuscript-gate-ledger.jsonl`,
`gate/manuscript-pl-gate-ledger.jsonl`,
`gate/outline-gate-ledger.jsonl`) oraz liczby wydrukowane
w Tabelach 1 i 2 wersji krótkich (`paper/paper-short-en.md`,
`paper/paper-short-pl.md`), z których rysowana jest Rycina 1
(`paper/figure1-same-search-limit.svg`). Każdy inny plik pakietu
to proza, metadane, tekst licencji, checklista albo wskaźnik
statusu. Większości wyników artykułu nie da się przeliczyć
z samego tego pakietu i żadne zdanie tego zapisu nie twierdzi
inaczej.

## Co jest w pakiecie

- Artykuł: długie manuskrypty EN i PL, wersje krótkie EN i PL
  w formatach Markdown, LaTeX i PDF, Rycina 1 jako SVG i PDF,
  w folderze `paper/`. Pliki LaTeX są źródłem składu wersji
  krótkich; pliki PDF wyrenderowano z tych samych bajtów
  Markdown. Żaden z nich nie jest szablonem miejsca publikacji
  ani wersją zanonimizowaną.
- Zapisy: zapisy badań w `research/`, zapisy bramki i trzy
  rejestry JSONL w `gate/`, audyty standardów zawodowych
  i checklisty miejsc publikacji w korzeniu, plan
  prerejestracji OSF EN i PL w korzeniu. Plan jest tylko planem:
  nic nie złożono, prerejestracja nie istnieje, identyfikator
  DOI tego dzieła nie istnieje.
- Metadane i licencje: `CITATION.cff`, `LICENSE.md`,
  `LICENSE-MIT`, `LICENSE-APACHE`, `MANIFEST.sha256`
  z 84 wpisami dla pozostałych 84 z 85 plików pakietu.
- Ten zapis i jego angielski odpowiednik oraz audyt parytetu
  EN/PL `paper/parity-en-pl-r10.md`.

## Czego nie ma w pakiecie

- Kodu: brak programu oceniającego, walidatora struktury,
  skryptów analizy, wykonawcy eksperymentów, pliku środowiska
  i listy zależności z wersjami. Kod według zapisów leży
  w repozytorium projektu obok pakietu artykułu i w datowanych
  folderach roboczych z listami odcisków, na licencji podwójnej
  MIT OR Apache-2.0 do wyboru odbiorcy. Czytelniczka tego
  pakietu nie uruchomi go, nie sprawdzi jego wersji wobec liczb
  i nie przeliczy żadnego wyniku z wyników surowych, bo wyników
  surowych też nie ma.
- Danych surowych: brak list zadań, promptów per ramię,
  odpowiedzi modelu, dowodów wywołań i pakietów wzorcowych.
  Ludzkich etykiet własnych odpowiedzi jest zero poza 28 i 3
  oznaczonymi ocenami testowymi wyłączonymi z eksportu
  i analizy, więc nie ma własnego zbioru etykiet do depozytu.
- Zapisów kosztu w tokenach i pieniądzach: koszt pozostał
  niezmierzony, więc nie ma czego udostępnić ani twierdzenia
  o koszcie do sprawdzenia.

## Dane osób trzecich, licencje według zapisów

Gotowe ludzkie etykiety użyto ponownie, bez redystrybucji tutaj.
Licencje nazwane w wersjach krótkich: AVeriTeC CC BY-NC 4.0;
repozytorium FreshQA Apache-2.0 z granicą arkusza danych;
twierdzenia i adnotacje SciFact CC BY 4.0 przy abstraktach
S2ORC na ODC-By 1.0; VitaminC CC BY-SA 3.0 i warunki
Wikipedii; HaluEval MIT według zapisu, przy licencjach
źródłowych niezweryfikowanych w pakiecie. Pakiety wzorcowe
z materiałem osób trzecich mogą nie nadawać się do pełnej
redystrybucji; przyszły depozyt musi nazwać ten wyjątek
z wyprzedzeniem i podstawić metadane źródeł, odciski
i lokalizatory.

## Podział licencji tego pakietu

Tekst artykułu i zapisy CC BY-NC-ND 4.0 z uznaniem autorstwa
Pauliny Janowskiej i Gniewki. Kod, tam gdzie istnieje poza tym
pakietem, MIT OR Apache-2.0 do wyboru odbiorcy. Logo i znaki
ANTYDIZAJN wszystkie prawa zastrzeżone. Rządzi `LICENSE.md`.
Warunek ND ogranicza ponowne użycie zapisów, w tym rejestrów,
co jest prawdziwym ograniczeniem ponownej analizy i nazywamy je
tutaj zamiast ukrywać. Przyszły depozyt powinien oddzielić
licencję danych etykiet od licencji tekstu; dziś nie ma w tym pakiecie
danych etykiet do licencjonowania.

## Czego nadal wymaga depozyt przeliczalny

Jednego zarchiwizowanego suplementu z własnym identyfikatorem
DOI wersji, zawierającego: listy zadań i prompty per ramię,
surowe wyniki modelu, kod oceniania i analizy z plikiem
środowiska i dokładnymi komendami, wersje modelu i parametry
dekodowania per przebieg, dowody wywołań, pakiety wzorcowe albo
ich zgodny z prawem zamiennik oraz słownik danych. Dopóki tego
nie ma, odpowiedzi o odtwarzalności w `pro-checklists-pl.md`
zostają Nie i słusznie.

## Weryfikacja możliwa dziś

Policz 85 plików, potem uruchom `sha256sum -c MANIFEST.sha256`
z korzenia pakietu; 84 z 84 wpisów powinno przejść. Dowodzi to
tylko zgodności plików z manifestem. Nie dowodzi autorstwa
manifestu ani prawdziwości żadnego twierdzenia. Cytuj commit
repozytorium zawierający te bajty razem z odciskiem manifestu,
nie późniejszą głowę. Dla tej wersji nie twierdzimy czasopisma,
identyfikatora DOI, recenzji ani zgłoszenia.
