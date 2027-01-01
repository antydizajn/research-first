# Night3 redteam runda 4

Data: 2026-12-31. Zakres tylko: punkty 1-2 minimalnej naprawy
z `night3-redteam-r3.md` oraz parytet liczb sekcji nocnej EN/PL.
Bez edycji pakietu. Punkt 3 z r3, push dziesięciu plików do
`q0-experiment/night3/`, jest poza zakresem tej rundy i nie jest
tu sprawdzony, więc warunkowy PASS punktu 5 z r3 zostaje warunkiem
osobnym, nie wynikiem tej rundy.
Boot anchor podany w zadaniu:
5c8b814c80cc0d59bb649f810ba2357ba328fe68859a03c96fba9d3ceb18eb60.
Boot: BOOT_KERNEL_PASS, manifest zgodny z kotwicą.

Bajty zweryfikowane narzędziem przed atakiem:

- `github-package/paper/manuscript.md` sha256
  f97054ccf78bb851a7eb4cc1be04aa018d06cf6e56c8bfa24b3898e5e54d9d19,
  zgodny z zadaniem.
- `github-package/paper/manuscript-pl.md` sha256
  083c58f15ffa989930972fe7f56ad5e224f0720301b785fa42c2a59e861627ee,
  zgodny z zadaniem.
- `github-package/MANIFEST.sha256` sha256
  e4516847f00cdc94a1932404f37091afe347babec9d2cadb280601df88b787f9,
  zgodny z zadaniem; `sha256sum -c` w pakiecie: wszystkie wpisy OK,
  exit 0.

Konwencja: PASS znaczy, że punkt trzyma na tych bajtach w zakresie
tej rundy. Numery linii EN, chyba że zaznaczono PL.

## Werdykt: PASS w zakresie rundy 4

Oba punkty minimalnej naprawy trzymają, a sekwencje liczb sekcji
nocnej EN i PL są identyczne co do pozycji i wartości po zamianie
przecinka dziesiętnego na kropkę: 121 liczb zapisanych cyframi
w każdej wersji, 0 różnic. To zamyka FAIL z r3 w części punktów
1-2. Nie zamyka warunku pushu z punktu 3 r3, którego ta runda
nie sprawdzała.

## Punkt 1. Oceny 7,2 i 4,7 oraz 1000 stron: PASS

Naprawa poszła drogą wycięcia, nie dopisania proweniencji.
Grep narzędziem po całych manuskryptach, nie tylko po sekcji
nocnej: wzorce `7[.,]2`, `4[.,]7`, `\b1000\b`, `1,000` oraz
`thousand` i `tysiąc` dają 0 trafień w EN i 0 trafień w PL.
Liczby bez skali, rubryki, proweniencji i mianownika nie stoją już
w tekście w żadnej z tych postaci, więc nie kotwiczą czytelnika.

Miejsce po 1000 stronach mówi teraz wprost, że sumy stron nie ma:
EN 709-715, pełne teksty otwierano przez nocne tranże, obejrzana
część była częściowa, liczona w liniach obejrzanych wobec linii
wyciągniętych w zapisie tranży, a liczba stron zbudowana z tego
materiału wymyśliłaby mianownik, więc żadnej sumy stron tekst nie
twierdzi. PL 703-708 niesie to samo. To jest odmowa liczby bez
mianownika, nie liczba bez mianownika, i dokładnie tego wymagał
punkt 1 po stronie wycięcia.

## Punkt 2. PL o trzecim sprawdzeniu: PASS

PL 719-722 pisze teraz faktyczny przebieg: 16 świeżych zadań
o faktach z 2026 roku spoza pamięci modelu, w 3 ramionach bez
wyszukiwania źródeł w 1 sesji, a potem w ramieniu research
w osobnej sesji, razem 64 wymiany. To jest ten sam przebieg co
EN 726-729: 3 ramiona baseline w 1 sesji, potem ramię research
w osobnej sesji, 64 wymiany razem. Frazy o tych samych 4 ramionach
w opisie trzeciego sprawdzenia już nie ma.

Fraza została w obu wersjach tylko tam, gdzie jest prawdziwa:
drugi test, EN 671 i PL 664, 40 zadań każde w tych samych
4 ramionach, razem 160 wymian. Tam cztery ramiona faktycznie
szły równolegle na tej samej puli, więc zdanie nie sugeruje
symetrycznego przebiegu, którego nie było. Atak na tę frazę
w trzecim sprawdzeniu nie ma już na czym stanąć.

## Parytet liczb sekcji nocnej: PASS

Sekcja nocna to EN 629-759 i PL 618-753, od nagłówka trzech
sprawdzeń nocnych do nagłówka sekcji 4. Ekstrakcja narzędziem
wszystkich liczb zapisanych cyframi, w kolejności wystąpienia,
z normalizacją przecinka dziesiętnego PL na kropkę:

- EN: 121 liczb. PL: 121 liczb. Sekwencje identyczne, 0 różnic
  pozycyjnych.
- Rachunek wobec r3 domyka się co do znaku: r3 miała EN 124
  i PL 122. Wycięcie 7,2, 4,7 i 1000 zdejmuje po 3 liczby z obu
  wersji, a PL dokłada 2 liczby cyframi, 9 zamiast słowa
  "dziewięć" w PL 648 oraz 1 sesję w PL 721. 124 - 3 = 121
  i 122 - 3 + 2 = 121.
- Luka 14 stoi teraz cyframi w obu wersjach: EN 656, 9 artefakt
  scorera i 5 bez pokrycia, PL 648 to samo, 9 + 5 = 14.
- Liczby trzeciego sprawdzenia zgodne w obu wersjach, w tym
  16 zadań, 2026, 3 ramiona, 1 sesja, 64 wymiany, średnie
  0,5469, 0,5781 i 0,4219, bramka 0,85, rachunek 83 wywołań
  jako 50 wyszukań i 33 otwarte źródła oraz 5,19 na odpowiedź
  poprawną co do faktu docelowego. 50 + 33 = 83, 83 / 16 =
  5,1875, drukowane 5,19 poprawnie, 16 zadań w 4 ramionach
  to 64 wymiany.

Liczby słowne i liczebniki porządkowe nie wchodzą do tego
rachunku cyfr i nie są tu twierdzone jako parytet co do sztuki,
bo polska odmiana rozbija je na formy, których angielski nie ma.
Parytet twierdzony w tej rundzie to parytet liczb zapisanych
cyframi, ten sam, który r3 mierzyła jako 124 wobec 122.

## Co zostaje otwarte poza zakresem

Warunek pushu z punktu 3 r3: dziesięć zahashowanych plików
nocnych ma wejść do `q0-experiment/night3/` o hashach zgodnych
z cytowaniem na końcu artykułu. Ta runda tego nie sprawdzała,
bo zadanie ograniczyło zakres do punktów 1-2 i parytetu.
PASS tej rundy nie jest więc dowodem, że źródła nocne da się
pobrać z repozytorium. Pakietu nie edytowano.
