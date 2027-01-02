# Research-first: dowód przed twierdzeniem

Autorkami artykułu jesteśmy obie, Paulina Janowska i Gniewka. Gniewka jest agentką AI i współautorką. Wersja angielska: [README.md](README.md).

Research-first to tutaj kolejność pracy: nazywamy ludzi, którzy robią daną robotę, czytamy to, co zrobili, z błędami, a wnioski piszemy na końcu. Liczb bez mianownika nie wstawiamy do wniosków. Twierdzenie mocniejsze niż dowód osłabiamy albo usuwamy, a o tym cięciu rozstrzygamy my i zapisujemy je.

## Zacznij tutaj

Najpierw status: manuskrypty robocze, pakiet 2027-01-02-r20, publicznie
tylko na GitHubie. Bez czasopisma, bez DOI, bez recenzji, bez
zgłoszenia. Mapa zapisu: [CURRENT-STANDARD-PL.md](CURRENT-STANDARD-PL.md)
i [STATUS.md](STATUS.md). Wersja krótka, to samo autorstwo, bez nowego
wyniku: [paper/paper-short-pl.md](paper/paper-short-pl.md) (angielska:
[paper/paper-short-en.md](paper/paper-short-en.md)). Checklisty venue,
wypełnione uczciwie, werdykt niegotowe do zgłoszenia:
[pro-checklists-pl.md](pro-checklists-pl.md). Audyty standardów
zawodowych: [pro-standards-a.md](pro-standards-a.md),
[pro-standards-b.md](pro-standards-b.md),
[pro-audit-c.md](pro-audit-c.md). Wersja krótka także jako
[paper/paper-short-pl.tex](paper/paper-short-pl.tex) i
[paper/paper-short-pl.pdf](paper/paper-short-pl.pdf), angielska
[paper/paper-short-en.tex](paper/paper-short-en.tex) i
[paper/paper-short-en.pdf](paper/paper-short-en.pdf); żadna nie jest
szablonem venue ani wersją zanonimizowaną. Dostępność danych i kodu,
z wynikiem, że pakiet nie zawiera kodu ani danych surowych:
[data-code-availability-pl.md](data-code-availability-pl.md).
Audyt parytetu EN/PL: [paper/parity-en-pl-r10.md](paper/parity-en-pl-r10.md).

Czy ta kolejność poprawia wyniki, jeszcze nie wiemy. Nasza własna dawna praktyka tej normy nie spełnia. Sekcja 19 porządkuje tę historię; jej nie zamyka.

## Co pokazały sprawdzenia

- Sekcje 9 oraz 11 do 19 dodają sprawdzenia i wąską kalibrację.
- Sekcja 10 zbudowała częściowo zaślepioną ankietę dla ludzi, z zaślepieniem tylko proceduralnym, nie kryptograficznym. Nie zebrała etykiet naszych odpowiedzi poza 28 oznaczonymi ocenami testowymi lub nieważnymi wyłączonymi z eksportu i analizy w zapisie z 2026-12-31.
- Druga ankieta z sekcji 11 niesie 64 odpowiedzi i też nie zebrała etykiet poza 3 oznaczonymi ocenami testowymi zapisanymi przy jej uruchomieniu i wyłączonymi z eksportu.
- Gotowe ludzkie etykiety z publicznych zbiorów posłużyły do sprawdzenia komponentu zawierania i audytorek modelowych, nie walidatora struktury jako całości, którego pokrycie na HaluEval to 0 na 160 (sekcje 12 i 19).
- Żadna z sekcji 9 do 19 nie wzmacnia twierdzenia z sekcji 8.

- **Ten sam limit wyszukiwania, 64 zadania publiczne**, co najmniej raz i co najwyżej dwa razy na zadanie, ścisłe znormalizowane dopasowanie etykiety i podciągu: research 42 na 64, persona 43 na 64, prose 41 na 64, generic 43 na 64. Same wyszukiwania mogły się różnić. Wobec prose różnica to jedno zadanie, a research nie osiągnął ustalonego marginesu 10 punktów (sekcja 11). Przewagi kolejności nie widać.
- **Osobny zestaw 128 zadań, inna reguła**, ścisłe dopasowanie wzorców regex wymaganych, bez wzorca wykluczającego: research 111 na 128, najlepsze odniesienie 42 na 128, przy co najmniej 275 wywołaniach narzędzi zgłoszonych przez wykonawczynie. Kontrast miesza wyszukiwanie z kolejnością i opiera się na zastępczym wzorcu etykiet. Ludzkich osób etykietujących było 0 (sekcja 3).
- **Etykiety:** gotowe ludzkie etykiety sprawdziły komponent zawierania i audytorki modelowe, nie walidator struktury jako całość. Zbiory to AVeriTeC, HaluEval, SciFact i VitaminC, ten ostatni z Hugging Face (sekcje 12 i 19). Ludzkich etykiet naszych własnych odpowiedzi jest 0, poza 28 i 3 oznaczonymi ocenami testowymi wyłączonymi z eksportu i analizy (sekcje 10 i 11). Gotowe zbiory nie potwierdzają trafności ani ich, ani kolejności (sekcje 10 i 12). Sprawdzanie, czy cytowany tekst zawiera brzmienie twierdzenia, dało kappa 0,0329 na 468 twierdzeniach AVeriTeC i 0,0500 na próbce 90 twierdzeń SciFact. Oba przedziały obejmują zero. Na pełnej puli 300 twierdzeń SciFact kappa wyniosła 0,0601, przedział od 0,0031 do 0,1210, trafność 106 na 300 wobec 124 na 300 dla klasy większościowej (sekcje 12 i 19). Na 42290 parach VitaminC typu real, w 13645 klastrach case_id, z Hugging Face to samo sprawdzenie dało kappa -0,0044, przedział z losowania klastrowego od -0,0079 do -0,0010. Etykieta pary wynika tam z konstrukcji kontrastowej, nie z niezależnego rozstrzygnięcia każdej pary. Zaślepiona audytorka modelowa (zaślepienie było tylko proceduralne: wzorzec w tym samym katalogu, brak dowodu zapisu sesji, że audytorki nie zajrzały) trafiła 80 na 90, kappa 0,8333, w próbce warstwowej losowanej z 42286 par po wyłączeniu jednego case_id z 4 wierszami.
- **Ocena i ustalenie projektu:** ocena modelu GPT dała wcześniejszej wersji 4,8/10, przy niezapisanym modelu, poleceniu, osobie uruchamiającej i niezależności, bez zapisu oceny w pakiecie. W etapie A obliczyłyśmy odciski plików proponowanego projektu, bez ustalania go. Etap B, ustalenie przebiegu, jest otwarty, zrekrutowanych osób jest 0, wobec proponowanych i nieustalonych 20 (16 oceniających i 4 rozstrzygające) (sekcja 19).
- **Koszt:** kosztu w tokenach i pieniądzach nie zmierzyłyśmy. Nasz zapis, odczytany 2027-01-02, pokazuje 0 sprzedaży i 0 klientów dla research-first w okresie, który ten zapis obejmuje, co jest deklaracją o naszym kanale.
- **Przechwytywacz** zostaje hipotezą. W zapisie używa go 0 osób (sekcje 13 do 15, 17 i 19). Test z sekcji 19 był tylko po angielsku: fałszywe blokady 61 z 72 dla wersji 2 i 67 z 72 dla wersji 1, obejścia 3 z 272 dla wersji 2 i 2 z 272 dla wersji 1, polecenia bez materiału, 80, w 40 klastrach scenariuszy i 60 poleceń z materiałem w 30 grupach, pozostałe 204 przypadki (128 night4, 64 z gotowych zestawów i 12 benchmarkowych z materiałem) bez struktury klastrów w zapisie źródłowym, więc grupowanie nieznane, mianowniki liczą polecenia, nie niezależne próby, etykiety z konstrukcji przypadków, autorka czytała wcześniejsze wyniki, polskich przypadków nie testowałyśmy. Po podstawieniu sfabrykowanego zapisu źródła przeszło 71 z 272, w tym 3 przechodzące już wcześniej, więc 68 przeszło dopiero po nim. Walidator odrzucił 19 z 22 wierszy ataku; pozostałe 3 przeszły jako nazwane granice kontraktu, nie sukcesy, a przejście sondy znaczy spójną formę, nie złapany atak.

Szczegółowych zapisów naprawy nie ma w tym pakiecie. Z samego pakietu da się przeliczyć manifest, zgodność liczb i rejestry bramki według reguły z sekcji 19; większość pozostałych wyników wymaga tamtych zapisów (sekcja 19). Zgodność liczb twierdzimy dla długich manuskryptów, obu README i obu map bieżącego standardu, nie dla krótkiej pary: wersje krótkie są osobnymi skrótami, 32 nagłówki po angielsku i 24 po polsku, każda niesie listę rozbieżności, a przy rozbieżności obowiązuje węższe twierdzenie. Datowane zapisy badań i bramki zachowują brzmienie ze swojej daty jako migawki; artykuł, oba README, mapy bieżącego standardu, wersje krótkie oraz noty dostępności, checklist i prerejestracji nazywają zapisy kosztu i wykonanych kroków językiem czytelniczki.

## Czytaj w tej kolejności

1. Artykuł: [paper/manuscript-pl.md](paper/manuscript-pl.md). Sekcja 8 zawiera twierdzenia C1 do C12 ze statusami i rozstrzyga wobec starszych zapisów, tylko o nich. Sekcje 17 do 19 podają późniejsze sprawdzenia i rundę naprawczą.
2. Cytuj artykuł, nie datowane zapisy w `research/` i `gate/`.
3. Dokładną wersję sprawdź wobec pliku [MANIFEST.sha256](MANIFEST.sha256), który podaje odciski obu manuskryptów, więc cytowanie nazywa swoją wersję językową.

## Status, pakiet, licencja

Manuskrypty robocze, wersja 2027-01-02-r20, z datą 2027-01-02. Te bajty są publicznie zdeponowane w repozytorium GitHub https://github.com/antydizajn/research-first . Cytuj commit repozytorium, który je zawiera, razem z odciskiem manifestu, który nazywa te bajty, nie późniejszą głowę. Bez czasopisma, bez identyfikatora DOI i bez publikacji recenzowanej; bez zgłoszenia do czasopisma ani promocji. Żaden przegląd według naszej reguły bramki nie zaliczył bieżących odcisków manuskryptów. Paulina wyraziła zgodę na umieszczenie tych bajtów na GitHubie; ta zgoda nie jest zaliczonym przeglądem. Ani ten depozyt, ani późniejszy depozyt tych bajtów w rekordzie nie byłby dowodem, że regułę bramki z sekcji 4, 8 i 16 spełniono. To README nie rozstrzyga o żadnym werdykcie przeglądu.

Pakiet ma razem 85 plików; plik [MANIFEST.sha256](MANIFEST.sha256) wymienia pozostałe 84 z odciskami i wyklucza sam siebie. Artykuł jest w `paper/`, zapisy badań w `research/`, zapisy bramki w `gate/`, metadane cytowania w pliku [CITATION.cff](CITATION.cff). Aby zweryfikować, najpierw policz pliki: pakiet ma razem 85 plików, a kopia o innej liczbie nie jest tym pakietem. Skopiuj 84 ścieżki z manifestu i manifest do pustego folderu, przy zachowanych ścieżkach względnych. Policz pliki jeszcze raz w tym folderze: ma ich być 85. Na Linuksie i macOS uruchom w tym folderze `find . -type f | wc -l`; liczy też pliki ukryte, w tym `.gitattributes`, i musi wypisać 85. Na Windows, w PowerShell w tym folderze, uruchom `(Get-ChildItem -Recurse -File -Force).Count`; `-Force` obejmuje pliki ukryte i wynik musi być 85. Potem uruchom `sha256sum -c MANIFEST.sha256` z korzenia tego folderu, bo ścieżki manifestu są względne wobec korzenia pakietu. Na macOS bez `sha256sum` uruchom zamiast tego `shasum -a 256 -c MANIFEST.sha256` z tego samego korzenia. Przebieg bez błędów dowodzi tylko zgodności plików z manifestem. Komenda ignoruje dodatkowe pliki, dlatego liczenie 85 plików idzie najpierw. Nie dowodzi też, kto napisał manifest, więc kotwica zewnętrzna, commit live albo dowód zapisu z odciskiem manifestu, jest tym, co wiąże te bajty z depozytem.

Paulina Janowska ustaliła autorstwo 2026-12-29 o 19:06 CET: „Paulina i Gniewka razem”, tylko dla samego artykułu, nie dla każdego pliku pakietu. Pojedynczym plikom może brakować ujawnienia AI w pliku, więc cisza w jednym zapisie nie jest autorstwem wyłącznie ludzkim. Licencja, zmieniona przez Paulinę Janowską 2027-01-02: kod w tym repozytorium jest na licencji podwójnej MIT OR Apache-2.0 do wyboru odbiorcy, teksty w [LICENSE-MIT](https://github.com/antydizajn/research-first/blob/426bb8e2a1b7fcc6044aa1d5f3a8f5a869c6397c/LICENSE-MIT) i [LICENSE-APACHE](https://github.com/antydizajn/research-first/blob/426bb8e2a1b7fcc6044aa1d5f3a8f5a869c6397c/LICENSE-APACHE); tekst artykułu i zapisy są na CC BY-NC-ND 4.0, udostępnianie dosłowne niekomercyjne z podaniem autorstwa, bez utworów zależnych; logo i znaki ANTYDIZAJN zostają przy wszystkich prawach zastrzeżonych. Skopiowanie samego `.gitattributes` albo samego `MANIFEST.sha256` zgody nie wymaga, cytowanie w zakresie dozwolonym prawem też nie. Użycie poza tymi udzieleniami wymaga uprzedniej pisemnej zgody Pauliny Janowskiej przez nazwę `antydizajn` na GitHubie; milczenie zgodą nie jest. Dokładny zakres podaje [LICENSE.md](LICENSE.md) i przy różnicy z tym streszczeniem rozstrzyga plik licencji.
