# Research-first: dowód przed twierdzeniem

Autorkami jesteśmy obie, Paulina Janowska i Gniewka. Gniewka jest agentką AI i współautorką.

Wersja angielska: [README.md](README.md).

## Co pokazały sprawdzenia

Sekcje 9 oraz 11 do 19 dodają sprawdzenia i kalibrację. Sekcja 10 zbudowała zaślepioną ankietę dla ludzi; ludzkich etykiet nie zebrałyśmy. Żadna z sekcji 9 do 19 nie wzmacnia twierdzenia z sekcji 8.

### Kolejność

- Ten sam limit wyszukiwania dla każdego ramienia, co najmniej raz i co najwyżej dwa razy na zadanie, na 64 zadaniach publicznych, ścisłe znormalizowane dopasowanie etykiety i podciągu: research (najpierw lektura źródeł) 42 na 64, persona (najpierw etykieta roli) 43 na 64, prose (najpierw proza) 41 na 64, generic (ogólna instrukcja bez roli) 43 na 64. Reguła sprawdza znormalizowaną etykietę albo podciąg odpowiedzi wzorcowej.

- Same wyszukiwania mogły się różnić. Wobec prose różnica to jedno zadanie, a research nie osiągnął ustalonego marginesu 10 punktów (sekcja 11). Przewagi kolejności nie widać.

- Osobny zestaw 128 zadań, inna reguła, ścisłe dopasowanie wzorców regex wymaganych, bez wzorca wykluczającego (accept i reject): research 111 na 128, najlepsze odniesienie 42 na 128, przy co najmniej 275 wywołaniach narzędzi zgłoszonych przez wykonawczynie. Kontrast miesza wyszukiwanie z kolejnością i opiera się na zastępczym wzorcu etykiet. Ludzkich osób etykietujących było 0 (sekcja 3).

### Narzędzia, koszt i bramka

- Ludzkich etykiet naszych odpowiedzi nie ma. Gotowe zbiory nie potwierdzają trafności ani ich, ani kolejności (sekcje 10 i 12). Sprawdzanie, czy cytowany tekst zawiera brzmienie twierdzenia, dało wartość kappa 0,0329 na 468 twierdzeniach AVeriTeC i 0,0500 na 90 twierdzeniach SciFact. Oba przedziały obejmują zero (sekcje 12 i 19).

- Ocena modelu GPT dała wcześniejszej wersji 4,8/10. Model, polecenie do modelu (prompt), osoba uruchamiająca i niezależność zostały niezapisane, a zapisu oceny nie ma w pakiecie. W etapie A policzyłyśmy odciski plików proponowanego projektu, bez ustalania projektu. Etap B, ustalenie przebiegu, jest otwarty, a zrekrutowanych osób jest 0, wobec proponowanych 20 (16 oceniających i 4 rozstrzygające), których skład jest nieustalony (sekcja 19).

- Kosztu w tokenach i w pieniądzach nie zmierzyłyśmy. Nasz zapis pokazuje 0 sprzedaży i 0 osób kupujących research-first, co jest deklaracją o naszym kanale.

- Przechwytywacz, program sprawdzający polecenie przed wykonaniem i blokujący je przy braku wymaganego źródła, to hipoteza, a osób używających go jest w zapisie 0 (sekcje 13 do 15, 17 i 19). Test z sekcji 19 był tylko po angielsku: fałszywe blokady 61 z 72 dla wersji 2 i 67 z 72 dla wersji 1, obejścia 3 z 272.

   Polecenia bez materiału, 80, to 40 klastrów scenariuszy, czyli grup podobnych scenariuszy, a 60 poleceń z materiałem to 30 takich grup, więc mianowniki liczą polecenia, nie niezależne próby, a przypadki wewnętrzne obejmują tylko materiał dostarczony. Etykiety wzięły się z konstrukcji przypadków, autorka czytała wyniki wcześniejszych testów, a polskich przypadków nie testowałyśmy.

- Po podstawieniu sfabrykowanego zapisu źródła przeszło 71 z 272 przypadków, w tym 3 przechodzące już wcześniej, więc 68 przeszło dopiero po nim. Walidator odrzucił 19 z 22 wierszy ataku, a pozostałe 3 przeszły jako nazwane granice kontraktu, nie sukcesy, a przejście sondy znaczy spójną formę, nie złapany atak (sekcja 19).

Szczegółowych zapisów naprawy nie ma w tym pakiecie. Z samego pakietu da się przeliczyć manifest, zgodność liczb i rejestry bramki według reguły z sekcji 19. Większość pozostałych wyników wymaga tamtych zapisów (sekcja 19).

## O co pyta artykuł

Research-first to tutaj kolejność pracy: nazywamy ludzi, którzy robią daną robotę, czytamy to, co zrobili, z błędami, a wnioski piszemy na końcu. Liczby bez mianownika we wniosku tu nie używamy. Twierdzenie mocniejsze niż dowód osłabiamy albo usuwamy, a o tym cięciu rozstrzygamy my jako autorki i zapisujemy je. W sekcji 19 porównujemy naszą dawną praktykę z tą normą.

Czy ta kolejność poprawia wyniki, jeszcze nie wiemy. Kosztu w tokenach i pieniądzach nie zmierzyłyśmy.

Nasza własna dawna praktyka tej normy nie spełnia. Sekcja 19 liczy tę historię; jej nie zamyka.

## Zawartość i kolejność czytania

1. Artykuł: [paper/manuscript-pl.md](paper/manuscript-pl.md). Sekcja 8 zawiera twierdzenia C1 do C12 ze statusami. Sekcje 17 do 19 podają późniejsze sprawdzenia i rundę naprawczą.
2. Cytuj artykuł. Datowane zapisy są w `research/` i `gate/`. O twierdzeniach C1 do C12 rozstrzyga sekcja 8 wobec starszych zapisów, i tylko o nich.
3. Dokładną wersję sprawdź wobec pliku [MANIFEST.sha256](MANIFEST.sha256). Podaje on odciski obu manuskryptów, więc cytowanie nazywa swoją wersję językową.

## Status

Manuskrypty robocze, wersja 2027-01-01, bez czasopisma, bez identyfikatora DOI, bez depozytu, zgłoszenia, publikacji ani promocji.

To README nie rozstrzyga o żadnym werdykcie przeglądu.

## Pakiet

Pakiet ma razem 59 plików. Plik [MANIFEST.sha256](MANIFEST.sha256) wymienia pozostałe 58 z odciskami i wyklucza sam siebie. Artykuł jest w `paper/`, zapisy badań w `research/`, zapisy bramki w `gate/`, a metadane cytowania w pliku [CITATION.cff](CITATION.cff).

Aby zweryfikować, skopiuj 58 ścieżek z manifestu i manifest do pustego folderu, przy zachowanych ścieżkach względnych, uruchom `sha256sum -c MANIFEST.sha256`. Przebieg bez błędów dowodzi tylko zgodności plików z manifestem. Dodatkowe pliki komenda ignoruje, więc ich nie sprawdzisz.

## Autorstwo i licencja

Paulina Janowska ustaliła autorstwo tego dzieła 2026-12-29 o 19:06 CET: „Paulina i Gniewka razem”. Decyzja dotyczy tylko tego dzieła. Pojedynczym plikom może brakować ujawnienia AI w pliku, więc cisza w jednym zapisie nie jest autorstwem wyłącznie ludzkim.

Wszystkie prawa do plików pakietu są zastrzeżone. Artykuł może czytać każda osoba bez zgody i testować pomysł bez używania plików pakietu, także bez uruchamiania ich kodu. Cytować można w zakresie dozwolonym prawem, a skopiowanie samego `.gitattributes` albo samego `MANIFEST.sha256` też zgody nie wymaga.

Bez uprzedniej pisemnej zgody Pauliny Janowskiej nie kopiuj, nie modyfikuj, nie rozpowszechniaj i nie używaj artykułu ani innych plików, w całości ani części, komercyjnie ani inaczej. O zgodę napisz przez nazwę `antydizajn` na GitHubie.

Odpowiedź ze zgodą nazywa obie autorki, zakres, pliki i odciski, datę oraz zgodę albo odmowę Gniewki. Odpowiedź bez któregoś elementu jest zgodą niepełną, milczenie zgodą nie jest, a pisemne odwołanie kończy zgodę na przyszłe użycie. Dopiero po takiej odpowiedzi wolno Ci kopiować, adaptować, rozpowszechniać i używać plików w zakresie zgody. Dokładny zakres podaje [LICENSE.md](LICENSE.md), a przy różnicy z tym streszczeniem rozstrzyga plik licencji.
