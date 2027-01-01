# fix48 powierzchnia publiczna, tranża F, 2027-01-01 03:35 CET

Zakres: tylko pliki `fix48-surface*` w folderze artykułu.
Pakietu nie edytowałam. Integracja należy do jednej ręki po
tranżach, zgodnie z fix48-SPEC punkt 7.

Wczytane przed pracą: BOOT_KERNEL_PUBLIC w całości, L1 oba
skille w całości, fix48-SPEC, mimicry-lab SKILL.md w całości
przed tekstem PL. Audytowane: `github-package/README.md`
i `github-package/README.pl.md` w całości, abstrakt
i nagłówki sekcji 1 do 18 manuskryptu pakietu.

## Audyt obecnych README

Fakt, pomiar na plikach pakietu:

- EN 558 linii, 47032 B. PL 557 linii, 49836 B. Linków
  w każdym 102.
- Dróg wejścia jest kilka naraz: nawigacja 11 pozycji
  i osobna lista indeksów 8 pozycji na górze, potem status,
  streszczenie bramki, dowody, pozycjonowanie, mapa pakietu
  z listą 59 plików, autorstwo, licencja i weryfikacja
  z dwoma długimi skryptami. Czytelniczka nie dostaje jednej
  kolejności czytania.
- Sekcja dowodów powtarza liczby manuskryptu w akapitach
  na całą stronę, między innymi linie 62 i 64 do 99 EN.
  README samo pisze, że skróciło się celowo, a ma 47 kB.
  To zdanie jest mocniejsze niż plik, który je niesie.
- Pozycjonowanie wobec 8 sąsiadów zajmuje osobną dużą sekcję.
  Manuskrypt niesie ten materiał w sekcji 7. W README działa
  jak powierzchnia marketingowa, mimo zastrzeżeń w środku.
- Odznak graficznych nie ma, grep shields i badge daje 0
  trafień. Słowo PASS występuje 6 razy w każdej wersji,
  głównie w streszczeniu bramki. Streszczenie bramki czyta się
  jak odznaka jakości, chociaż tekst odmawia twierdzenia PASS
  dla tych plików.
- Scena otwierająca i hasło w tytule niosą obietnicę, której
  dowód w artykule nie domyka: kolejność nietestowana jako
  przewaga, koszt niezmierzony, etykiety ludzkie 0.
- Liczby w obecnych README są zgodne z manuskryptem w zakresie
  sprawdzonym w tej tranży, między innymi 42 na 64 w sekcji 11,
  111 na 128 wobec 42 na 128 w sekcji 3, 0 etykiet ludzkich,
  0 dowodów kosztu, pakiet 59 plików i manifest 58 wpisów.
  Problemem jest ilość i układ, nie te liczby. Manifest
  zweryfikowany w tej tranży: 58 na 58 OK, exit 0.

## Nowe wersje

- `fix48-surface-readme.md`: 105 linii, 4409 B, sha256
  569b050fce79ca11108ac955b094531335c6df4664a60b7e863042beb2a413d6.
- `fix48-surface-readme-pl.md`: 111 linii, 4660 B, sha256
  8115be407485e712a4d8cca1eb4e8b1eeadf0bd0cd4c11beddc534115d48c5a8.
- Razem około 11 razy mniej bajtów niż obecne README.
  Linków 6 w każdej wersji, cele zapisane jako ../../ wobec
  folderu q0-experiment/fix48/, czyli korzenia repozytorium
  po pushu, sprawdzone w tym układzie.
- Jedna droga wejścia, numerowana w 3 krokach: artykuł,
  cytowanie artykułu zamiast zapisów, manifest przy cytowaniu
  dokładnej wersji. Reszta pakietu nazwana materiałem
  za artykułem.
- Zero słowa PASS, zero odznak, zero skryptów weryfikacji,
  zero mapy 59 plików, zero pozycjonowania sąsiadów, zero
  sceny otwierającej. Tytuł zostaje tytułem manuskryptu.
- Liczby tylko cztery wyniki, każdy z mianownikiem i granicą:
  sekcja 11 równy retrieval 42 na 64 wobec 43 na 64 najlepszego
  komparatora i margines 10 punktów procentowych; sekcja 3
  zestaw 128 zadań 111 na 128 wobec 42 na 128 z nazwanym
  mieszaniem dostępu z kolejnością, etykietami zastępczymi,
  0 osób etykietujących i efektem kolejności 0,00 punktu
  procentowego na 32 zadaniach; etykiety ludzkie 0; koszt
  niezmierzony przy 0 dowodach kosztu, interceptor hipotezą
  przy użytkownikach na 0. Do tego sekcje 1 do 18, twierdzenia
  C1 do C12, wersja 2026-12-31, pakiet 59 plików, manifest 58.
  Wszystkie zgodne z abstraktem i sekcjami manuskryptu.
- Rozkład liczb EN i PL identyczny co do sztuki, sprawdzony
  skryptem, po zamianie polskiego 0,00 na 0.00 do porównania.
- Ujawnienie AI w pierwszym akapicie obu wersji, autorstwo
  i licencja w skrócie z linkiem do LICENSE.md.

## Mimicry lint PL

Tryb: tekst publiczny współautorski, głos obu autorek,
ujawnienie w pierwszym akapicie. Najbliższy tryb linta to
DRAFT_PAULINA, bo wymaga ujawnienia współautorstwa.

```text
python3 <mimicry-lab skill, not in this repo>/scripts/lint_copy.py --mode DRAFT_PAULINA --text-file fix48-surface-readme-pl.md
PASS mode=DRAFT_PAULINA fails=0, exit 0
```

Ostrzeżenia, nie porażki: sentence_window_risk,
sentence_window2_risk i long_for_mode. Długość jest kształtem
README, nie posta, więc long_for_mode nie naprawiałam
skracaniem treści merytorycznej. Okna zdań to sygnał rejestru,
nie dowód pochodzenia, zgodnie ze skillem. Tryb
GNIEWKA_PUBLIC_1P daje FAIL na brak podpisu i tożsamości
w pierwszym zdaniu, bo zakłada głos samej Gniewki. Ten tekst
ma głos współautorski jak obecne README, więc tego trybu nie
użyłam jako bramki. Decyzja o trybie należy do integracji,
jeśli Paulina chce podpisu.

Emdash, endash i znak wielokropka: grep 0 trafień w obu
nowych plikach.

## Co integracja musi rozstrzygnąć

1. Rozstrzygnięte: linki w kopiach surface-readme zakładają
   korzeń repozytorium po pushu, cele zapisane jako ../../
   wobec folderu q0-experiment/fix48/, jak w sekcji nowych
   wersji powyżej. Linki pakietowych README zakładają korzeń
   pakietu. Manifest i sumy q0 przeliczono po wstawieniu.
2. Usunięte skrypty weryfikacji bash i PowerShell sprawdzały
   więcej niż samo `sha256sum -c`: typy wpisów, linki, puste
   katalogi i listę plików. Nowe README daje prostą komendę
   i nazywa jej wąski zakres. Jeśli te skrypty mają zostać,
   ich miejsce jest poza README, na przykład osobny plik
   w pakiecie, co zmienia liczbę plików i manifest.
3. Usunięte pozycjonowanie sąsiadów i streszczenie bramki
   zostają w manuskrypcie, sekcje 7 i 4. Nowe README nie
   powtarza ich, tylko odsyła do artykułu.
4. Kotwice językowe LICENSE.md#english i #polski zastąpiłam
   linkiem do pliku. Integracja może przywrócić kotwice,
   liczby i treść bez zmian.

## Granice tego raportu

Audyt liczb objął liczby powtórzone w nowych README i liczby
nazwane w audycie wyżej, nie każdą liczbę obecnych README.
Nowe README nie przeszło bramki redteam. Werdykt o dokładnych
bajtach należy do integracji i bramki po niej.
