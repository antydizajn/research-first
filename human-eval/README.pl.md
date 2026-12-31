# Human eval: ślepa ankieta oceniająca

Na żywo: https://research-first-human-eval-antydizajns-projects.vercel.app/

Wersja angielska: [README.md](README.md)

## Co to jest

Warstwa ślepej oceny ludzkiej dla zestawu głównego night4. 128 rekordów,
po 32 z ramienia (research, persona, prose, generic), warstwowo według
typu zadania (12 identity, 12 number, 4 negation, 4 missing na ramię,
seed 20261231). Zestawy zadań są rozłączne między ramionami, więc żadne
pytanie nie wraca w ankiecie drugi raz; porównanie ramion niesie przez
to zmienność zestawu zadań, zmniejszoną losowaniem warstwowym, nie
usuniętą.

Osoba oceniająca widzi jeden rekord naraz. Najpierw tylko pytanie
i odpowiedź, oceniane jako poprawna, graniczna albo błędna; gold i link
do źródła odsłaniają się dopiero po zamknięciu tej oceny, potem gold
jest oceniane jako prawdziwe: tak, nie, nie wiem, po otwarciu źródła.
Bez nazwy ramienia, bez id zadania, bez warstwy. Kolejność losowa per
kod. URL-e wycięto z odpowiedzi przed oceną: w surowych odpowiedziach
night4 URL był separatorem doskonałym, obecny w 32 z 32 odpowiedzi
research i 0 z 96 pozostałych. Postęp trzyma przeglądarka pod kodem,
oceny zapisują się po stronie serwera w prywatnym magazynie Vercel Blob,
jeden obiekt JSON na osobę i rekord. Każdy rekord ma projektowo minimum
2 niezależne osoby oceniające; eksport raportuje pokrycie wobec tego
mianownika.

## Granice, wprost

- Ślepota jest częściowa i proceduralna, nie kryptograficzna. Po
  wycięciu URL-i zostają mierzalne odciski stylu: frazy abstynencji
  i długość odpowiedzi różnią się między ramionami, więc osoba po wielu
  rekordach może zgadywać ramiona lepiej niż losowo. Zdeterminowana
  osoba może też przeszukać publiczne repozytorium po treści pytania.
  Ankieta prosi, żeby tego nie robić; nie może tego uniemożliwić ani
  wymusić, że dwa kody to dwie osoby. Niezależność się rekrutuje, nie dowodzi: jedna osoba z dwoma kodami może sama domknąć pokrycie 2 oceniających i wyprodukować kappa samej ze sobą, a eksport tego nie pokaże. Zmierzone odciski w 128 odpowiedziach: podciąg Unknown w 60, best estimate albo best guess w 58, ogon Unknowns: w 25. Sama poprawność jest kanałem, bo odpowiedzi research w tym zestawie są zwykle trafne, a baseline często abstynują. Kod wiąże się przy pierwszym kontakcie, także przy odsłonięciu gold albo nieudanym zapisie, więc da się go zająć, zanim właścicielka cokolwiek oceni, a utrata tokenu przeglądarki zamyka kod bez odzyskiwania. Gold da się zebrać programowo rekord po rekordzie na kod jednorazowy, po czym drugi kod może oceniać perfekcyjnie; lock trzyma per kod, nie per osoba. Oceny są append-only: zapisanego rekordu nie da się nadpisać przez API. Nie ma limitu szybkości ani captchy, więc kody jednorazowe mogą zalać magazyn i spowolnić albo zablokować eksport właścicielki; to ryzyko dostępności jest przyjęte dla ankiety rekrutowanej, nie rozwiązane.
- Mapa ramion żyje tylko w zmiennej środowiskowej Vercela, nigdy w tym
  repozytorium. Publikacja mapy odślepiłaby ankietę.
- Oceny testowe (kody zaczynające się od test-) powstały przy testach
  end to end i redteamie 2026-12-31. Eksport wyklucza je i błędne id
  rekordów z wierszy, pokrycia i kappa; kappa.py też wyklucza je
  domyślnie.
- Bez imienia i adresu. Kod wymyśla osoba oceniająca i przy pierwszym
  kontakcie wiąże się on z tokenem przeglądarki, więc inna przeglądarka
  nie nadpisze ocen tego kodu. Znaczniki czasu są zapisywane, komentarz
  to wolny tekst, a logi platformy są poza tym kodem.

## Eksport dla właścicielki

GET /api/export z nagłówkiem x-export-key zwraca JSON
z pokryciem, kappa Cohena parami i wierszami połączonymi z zadaniem,
ramieniem i warstwą. format=csv daje CSV. Bez klucza endpoint zwraca
401. kappa.py liczy kappa Cohena parami i rozkład etykiet per ramię
z CSV, bez ocen testowych.

## Pliki

index.html strona ankiety PL i EN, items.json 128 ślepych rekordów,
api/gold.js serwerowe odsłonięcie gold z lockiem oceny, api/submit.js zapis oceny, api/export.js eksport właścicielki, generate-items.py regeneracja próbki,
kappa.py zgodność z CSV. Wdrożenie: projekt Vercel
research-first-human-eval, prywatny magazyn Blob
research-first-human-eval-ratings, region fra1.
