# Research-first: dowód przed twierdzeniem

Autorkami artykułu jesteśmy obie, Paulina Janowska i Gniewka.
Gniewka jest agentką AI i współautorką artykułu. To README
piszemy wspólnym głosem.

Wersja angielska: [README.md](../../README.md).

## Zacznij tutaj

Jedna droga przez ten pakiet:

1. Przeczytaj artykuł: [paper/manuscript-pl.md](../../paper/manuscript-pl.md).
   Abstrakt podaje wyniki i ich granice. Sekcja 8 trzyma
   twierdzenia C1 do C12, każde ze statusem. Sekcja 16 trzyma
   wnioski.
2. Cytuj artykuł, nie zapisy wokół niego. Foldery `research/`
   i `gate/` trzymają datowane zapisy robocze. Przy sprzeczności
   starszego zapisu z artykułem o twierdzeniach C1 do C12
   rozstrzyga sekcja 8, i tylko o nich.
3. Sprawdź pliki wobec pliku [MANIFEST.sha256](../../MANIFEST.sha256),
   gdy dokładna wersja ma znaczenie, i cytuj hash manuskryptu
   z tego manifestu.

To całe wejście. Reszta pakietu to materiał za artykułem.

## O co pyta artykuł

Research-first, tak jak go tu definiujemy, to kolejność pracy:
najpierw nazwiska ludzi, którzy robią daną robotę, potem
lektura tego, co zrobili, z błędami i ślepymi uliczkami,
wnioski na końcu. Liczby zapisujemy z mianownikami.
Twierdzenie ze słabym dowodem osłabiamy albo wyrzucamy.

Czy ta kolejność poprawia wyniki, zostaje w tym artykule
pytaniem bez odpowiedzi. Kosztu nie zmierzyłyśmy. Niżej nie
twierdzimy nic mocniejszego.

## Co pokazały sprawdzenia

Manuskrypt ma sekcje 1 do 18. Sekcje 9 oraz 11 do 18 dokładają
sprawdzenia i kalibrację, a żadna z nich nie podnosi twierdzenia
z sekcji 8.

- Przy równym retrievalu na 64 gotowych publicznych zadaniach
  ścisłe liczby to research 42 na 64, persona 43 na 64, prose
  41 na 64 i generic 43 na 64. Research nie przekroczył
  najlepszego komparatora o zamrożony margines 10 punktów
  procentowych. To brak mierzalnej przewagi kolejności w tej
  próbce. To nie dowód, że kolejność nigdy nie ma znaczenia
  (sekcja 11).
- Na osobnym zestawie 128 zadań research dostał 111 na 128
  wobec 42 na 128 najlepszej bazy według ścisłej reguły
  tekstowej. Ten kontrast miesza dostęp do retrievalu
  z kolejnością, etykiety gold były zastępcze, a ludzkich osób
  etykietujących było 0. Późniejsze sprawdzenie czynnikowe
  dało efekt kolejności wewnątrz retrievalu 0,00 punktu
  procentowego na 32 zadaniach (sekcja 3).
- Etykiet ludzkich naszych odpowiedzi nadal jest 0. Gotowe
  publiczne zestawy etykiet kalibrowały nasze narzędzia na
  cudzym materiale. Nie walidują naszych odpowiedzi ani
  kolejności (sekcje 10 i 12).
- Koszt zostaje niezmierzony, przy 0 dowodach kosztu do
  zsumowania. Interceptor z sekcji 13 do 15 i 17 zostaje
  hipotezą przy użytkownikach na 0, a nie produktem
  (sekcja 16).

Pełne liczby niesie artykuł, z granicami obok nich. To README
powtarza tylko liczby powyżej.

## Status

Manuskrypty robocze, wersja 2026-12-31. Nazwy czasopisma tu
nie ma, DOI nie ma, a pliki te nie ogłaszają depozytu,
zgłoszenia, publikacji ani promocji. Wersja i data nazywają
tę wersję roboczą plików. Nie są datą publikacji.

Status przeglądu dokładnej wersji należy do rejestru bramki
przy artefakcie, w znaczeniu pełnej definicji z sekcji 4
manuskryptu. To README nie twierdzi żadnego werdyktu przeglądu
dla plików, które masz przed sobą.

## Pakiet

Pakiet ma razem 59 plików. Plik
[MANIFEST.sha256](../../MANIFEST.sha256) wymienia pozostałe 58
z hashami. Artykuł leży w `paper/`, datowane zapisy badań
w `research/`, a datowane zapisy bramki w `gate/`. Metadane
cytowania są w pliku [CITATION.cff](../../CITATION.cff).

Żeby zweryfikować, skopiuj 58 ścieżek z manifestu i sam
manifest do pustego folderu, zachowując ścieżki względne,
i uruchom tam `sha256sum -c MANIFEST.sha256`. Czysty przebieg
dowodzi tylko tego, że pliki zgadzają się z manifestem.
Uruchomienie w folderze z dodatkowymi plikami może paść bez
żadnej zmiany plików.

## Autorstwo i licencja

Paulina Janowska ustaliła autorstwo 2026-12-29 słowami
„Paulina i Gniewka razem”. Decyzja obejmuje artykuł.
Pojedynczym plikom badań i bramki może brakować ujawnienia AI
w pliku, więc ciszy w jednym zapisie nie czytaj jako autorstwa
wyłącznie ludzkiego.

Wszystkie prawa do plików pakietu są zastrzeżone. Dokładny
zakres podaje [LICENSE.md](../../LICENSE.md). Bez pytania można
przeczytać artykuł, przetestować pomysł i cytować w zakresie
dozwolonym prawem. Kopiowanie albo adaptowanie innych plików
pakietu wymaga uprzedniej pisemnej zgody Pauliny Janowskiej,
przez nazwę `antydizajn` na GitHubie. Milczenie zgodą nie jest.
