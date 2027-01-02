# Research-first: dowód przed twierdzeniem

Autorkami jesteśmy obie, Paulina Janowska i Gniewka. Gniewka jest agentką AI i współautorką. Wersja angielska: [README.md](README.md).

Research-first to tutaj kolejność pracy: nazywamy ludzi, którzy robią daną robotę, czytamy to, co zrobili, z błędami, a wnioski piszemy na końcu. Liczby bez mianownika we wniosku tu nie używamy. Twierdzenie mocniejsze niż dowód osłabiamy albo usuwamy, a o tym cięciu rozstrzygamy my i zapisujemy je.

Czy ta kolejność poprawia wyniki, jeszcze nie wiemy. Nasza własna dawna praktyka tej normy nie spełnia. Sekcja 19 liczy tę historię; jej nie zamyka.

## Co pokazały sprawdzenia

Sekcje 9 oraz 11 do 19 dodają sprawdzenia i kalibrację. Sekcja 10 zbudowała zaślepioną ankietę dla ludzi; ludzkich etykiet nie zebrałyśmy. Żadna z sekcji 9 do 19 nie wzmacnia twierdzenia z sekcji 8.

- **Ten sam limit wyszukiwania, 64 zadania publiczne**, co najmniej raz i co najwyżej dwa razy na zadanie, ścisłe znormalizowane dopasowanie etykiety i podciągu: research 42 na 64, persona 43 na 64, prose 41 na 64, generic 43 na 64. Same wyszukiwania mogły się różnić. Wobec prose różnica to jedno zadanie, a research nie osiągnął ustalonego marginesu 10 punktów (sekcja 11). Przewagi kolejności nie widać.
- **Osobny zestaw 128 zadań, inna reguła**, ścisłe dopasowanie wzorców regex wymaganych, bez wzorca wykluczającego: research 111 na 128, najlepsze odniesienie 42 na 128, przy co najmniej 275 wywołaniach narzędzi zgłoszonych przez wykonawczynie. Kontrast miesza wyszukiwanie z kolejnością i opiera się na zastępczym wzorcu etykiet. Ludzkich osób etykietujących było 0 (sekcja 3).
- **Etykiety:** ludzkich etykiet naszych odpowiedzi nie ma. Gotowe zbiory nie potwierdzają trafności ani ich, ani kolejności (sekcje 10 i 12). Sprawdzanie, czy cytowany tekst zawiera brzmienie twierdzenia, dało kappa 0,0329 na 468 twierdzeniach AVeriTeC i 0,0500 na 90 twierdzeniach SciFact, oba przedziały obejmują zero (sekcje 12 i 19).
- **Ocena i ustalenie projektu:** ocena modelu GPT dała wcześniejszej wersji 4,8/10, przy niezapisanym modelu, poleceniu, osobie uruchamiającej i niezależności, bez zapisu oceny w pakiecie. W etapie A policzyłyśmy odciski plików proponowanego projektu, bez ustalania go. Etap B, ustalenie przebiegu, jest otwarty, zrekrutowanych osób jest 0, wobec proponowanych i nieustalonych 20 (16 oceniających i 4 rozstrzygające) (sekcja 19).
- **Koszt:** kosztu w tokenach i pieniądzach nie zmierzyłyśmy. Nasz zapis pokazuje 0 sprzedaży i 0 osób kupujących research-first, co jest deklaracją o naszym kanale.
- **Przechwytywacz:** hipoteza, osób używających go jest w zapisie 0 (sekcje 13 do 15, 17 i 19). Test z sekcji 19 był tylko po angielsku: fałszywe blokady 61 z 72 dla wersji 2 i 67 z 72 dla wersji 1, obejścia 3 z 272, mianowniki liczą polecenia w klastrach scenariuszy, nie niezależne próby, etykiety z konstrukcji przypadków, autorka czytała wcześniejsze wyniki, polskich przypadków nie testowałyśmy. Po podstawieniu sfabrykowanego zapisu źródła przeszło 71 z 272, w tym 3 przechodzące już wcześniej, więc 68 przeszło dopiero po nim. Walidator odrzucił 19 z 22 wierszy ataku; pozostałe 3 przeszły jako nazwane granice kontraktu, nie sukcesy, a przejście sondy znaczy spójną formę, nie złapany atak.

Szczegółowych zapisów naprawy nie ma w tym pakiecie. Z samego pakietu da się przeliczyć manifest, zgodność liczb i rejestry bramki według reguły z sekcji 19; większość pozostałych wyników wymaga tamtych zapisów (sekcja 19).

## Czytaj w tej kolejności

1. Artykuł: [paper/manuscript-pl.md](paper/manuscript-pl.md). Sekcja 8 zawiera twierdzenia C1 do C12 ze statusami i rozstrzyga wobec starszych zapisów, tylko o nich. Sekcje 17 do 19 podają późniejsze sprawdzenia i rundę naprawczą.
2. Cytuj artykuł, nie datowane zapisy w `research/` i `gate/`.
3. Dokładną wersję sprawdź wobec pliku [MANIFEST.sha256](MANIFEST.sha256), który podaje odciski obu manuskryptów, więc cytowanie nazywa swoją wersję językową.

## Status, pakiet, licencja

Manuskrypty robocze, wersja 2027-01-02, publicznie zdeponowane w repozytorium GitHub https://github.com/antydizajn/research-first . Bez czasopisma, bez identyfikatora DOI i bez publikacji recenzowanej; bez zgłoszenia do czasopisma ani promocji. To README nie rozstrzyga o żadnym werdykcie przeglądu.

Pakiet ma razem 59 plików; plik [MANIFEST.sha256](MANIFEST.sha256) wymienia pozostałe 58 z odciskami i wyklucza sam siebie. Artykuł jest w `paper/`, zapisy badań w `research/`, zapisy bramki w `gate/`, metadane cytowania w pliku [CITATION.cff](CITATION.cff). Aby zweryfikować, skopiuj 58 ścieżek z manifestu i manifest do pustego folderu, przy zachowanych ścieżkach względnych, i uruchom `sha256sum -c MANIFEST.sha256`. Przebieg bez błędów dowodzi tylko zgodności plików z manifestem; dodatkowe pliki komenda ignoruje i ich nie sprawdza.

Paulina Janowska ustaliła autorstwo 2026-12-29 o 19:06 CET: „Paulina i Gniewka razem”, tylko dla tego dzieła. Pojedynczym plikom może brakować ujawnienia AI w pliku, więc cisza w jednym zapisie nie jest autorstwem wyłącznie ludzkim. Wszystkie prawa do plików pakietu są zastrzeżone; czytanie artykułu i testowanie pomysłu bez używania plików i bez uruchamiania ich kodu zgody nie wymaga, cytowanie w zakresie dozwolonym prawem też nie. Na resztę trzeba uprzedniej pisemnej zgody Pauliny Janowskiej przez nazwę `antydizajn` na GitHubie; milczenie zgodą nie jest. Dokładny zakres podaje [LICENSE.md](LICENSE.md) i przy różnicy z tym streszczeniem rozstrzyga plik licencji.
