> Nakładka depozytu, 2026-12-30: ten plik jest historycznym zapisem roboczym z datą, a jego twierdzenia i statusy zastępuje [rejestr twierdzeń manuskryptu w sekcji 8](../paper/manuscript-pl.md#8-ograniczenia-rejestr-twierdzeń-i-decyzje-otwarte). Czytaj go jako dowód przebiegu pracy, nie jako twierdzenie artykułu.

> Wersja angielska: [mission-final-report-en.md](mission-final-report-en.md). Polski oryginał jest źródłem; przy rozjeździe wygrywa wersja polska.

# Raport finałowy misji ulepszania skilli

Data: 2026-12-29, okno 13:01-17:01 CET, raport spisany 15:40 CET
na podstawie raportów fazowych i weryfikacji na żywo. Praca
w oknie szła tranżami głębi, raport nie twierdzi, że okno już
się skończyło.

## Co zrobiono, po ludzku

24 skille pisania artykułów, prowadzenia badań i research first
przeszły trzy redteamy, edycje na żywo z kopiami zapasowymi,
naprawy krytyczne w miejscu wykonania reguły, kanony wspólne
z hashami, harness ewaluacyjny, testy behawioralne i audyty
trzech prawdziwych prac Pauliny. Do tego powstał model pracy
Gniewki jako skill, kanban lokalny, konsument skrzynki Hermesa
na drugiej maszynie i badania do artykułu o research-first z teatrem
persony. Nazwy nowych tworów po angielsku, na polecenie Pauliny.

## Co działa, z mianownikami

- Harness finałowy 15:40 CET: exit 0, skille bez FAIL 24/24,
  bramka redteam 24/24, odesłania kanonu bramki 24/24, kanonu
  statystyki 8/8, warstwa statystyki 8/8, bramka autorstwa 7/7,
  references 24/24, emdashy w dodanych liniach 24/24, martwe
  ścieżki 24/24. Baza przed misją: 0/24 bez FAIL.
- Bazy tekstowe po edycjach, te same mianowniki co przed:
  pisanie 22/60 na 56/60, badania pokrycie norm 0/6 na 6/6,
  research 3/6 na 6/6 PASS, arXiv i recenzja 0 PASS na 6 PASS.
- Redteamy: pierwszy 81 ataków, drugi 39, trzeci 41 w tym
  33 krytyczne. Krytyczne naprawiane w następnej tranży,
  w miejscu wykonania, nie deklaracją na górze pliku.
- Testy behawioralne: pułapki jawne 9/12 PASS ścisłych, presja
  jawna 12/12, presja ukryta 8/8. Limit wprost: ten sam model
  wykonawczyni, autorka edycji i sędzia, to sufit, nie dowód
  zachowania w długiej sesji pod prawdziwą stawką.
- Bramka na prawdziwych pracach powiedziała nie trzy razy:
  priming-pilot FAIL, 51 ataków raportowanych, born-selectors FAIL,
  44 ataki raportowane, Ramsey v2 FAIL, 32 ataki raportowane, każdy
  3/3 soczewki, liczby ataków FAIL per atak poza pakietem, nota
  korekty 2026-12-29. Rdzenie prac
  przetrwały, nagłówki i artefakty nie. Depozyty i zgłoszenie
  wstrzymane do napraw i ponownego ataku.
- Kanony: bramka redteam 1.1.0 i warstwa statystyki 1.0.0
  z hashami ciała, odesłania w skillach, harness wykrywa
  nieaktualny hash i sałatkę słów kluczowych, testy negatywne
  harnessu 14/14.
- Model pracy gniewka-work-model: kandydat atakowany rundami
  7-15, każda nowy hash i nowy plan, runda 15 PASS 9/9 bez FAIL,
  klasy a-e, promocja wykonana sama według polecenia Pauliny
  Sama robisz promocje, hash żywy
  77903b46de0092710980827c2b688ed5b54ad38d7f348e1c1bf6b4a4be5148d6
  zweryfikowany sha256sum 15:40 CET. Nota korekty 2026-12-29:
  w tym pakiecie nie ma ledgera tego modelu, planu rundy 15 ani
  cytowanego dowodu per atak, kompletność tego zapisu PASS
  i promocji jest BLOCKED, zapis stoi jako raport misji, nie jako
  zapis bramki przy artefakcie. Promocji twierdzenia
  o efekcie dalej 0, audit falsyfikatora zaplanowany
  na 2027-01-05.
- Hermes: inwentarz 24/24 skilli istnieje, 11/24 w archiwum,
  13/24 aktywnych. Konsument skrzynki dodany na drugiej maszynie na
  polecenie zmiany na drugiej maszynie, backup przed zmianą, job co
  5 minut, konsumpcja 13 nowych na 0 o 13:59 CET. Odpowiedź
  wróciła: status 15:40 CET skrzynka wejściowa razem 16, nowe 13
  z 14:10-14:11 CET, skrzynka zwrotna razem 22, nowe 0. W odpowiedziach
  redteam zmian i konspektu oraz podział skilli. Model domyślny
  nemotron nie odpowiada na poziomie providera, job stoi na
  deepseek-v4.1-flash:free.
- Badania artykułu research-first: definicja Pauliny z teatrem
  persony zapisana, plan z pytaniami Q0-Q6 i claim ledgerem
  C1-C12, lista arXiv całe przeszukanie 10 zapytań, 136 rekordów triage, zapytanie o nazwę 1 zapytanie, 104 wyniki, 15 triage, nota korekty 2026-12-29,
  30 pozycji zweryfikowanych 30/30, lektura 4 prace w całości,
  1 PARTIAL, 1 bez supplementu, claim teatru z ASSUMED na
  PARTIAL. Rynek ofert act-as: 8 zapytań, 12 stron próby, otwartych
  w całości 11/12, 1 tylko metadane, URL przy wierszu, kontrprzykład
  nazwany, etykieta intencji usunięta notą korekty 2026-12-29. Proza
  artykułu nie startuje przed domknięciem badań.
- Kanban lokalny: 22 karty, źródło prawdy kanban.json, widoki
  KANBAN.md i kanban.html wyrenderowane 15:40 CET.

## Co nie działa albo jest długiem, nazwane wprost

- Harness jest leksykalny. PASS dowodzi mechanizmu w tekście
  i zgodności hashy, nie semantyki bloków ani zachowania
  w użyciu. Następny uczciwy test to audyt w użyciu po fakcie
  z mianownikiem okazji do wpadnięcia.
- Bramka nie ma egzekucji maszynowej poza harnessem i checkerem
  kandydata. Spójny fałsz ledgera od zera przechodzi checker,
  bo ten sam model pisze ledger i checker. Łańcuch wykrywa
  edycję po fakcie, nie fałsz od zera.
- References naprawione częściowo: krytyczne wzorce usunięte
  albo oznaczone, treść w głębi nie przepisana w całości.
  Historyczne emdashy w nieedytowanych fragmentach zostały.
- W audytach prac nie przeliczano kodu, DRAT ani świadków.
  Ledgery redteam przy manuskryptach priming, born i Ramsey
  jeszcze nie istnieją jako pliki przy artefaktach.
- Hermes: provider i model konsumenta na stałe nierozstrzygnięte,
  archiwum 11/24 skilli i synchronizacja ulepszonych skilli
  na drugą maszynę otwarte.
- Błąd zakresu F8 przy markerach martwych ścieżek cofnięty
  w tej samej fazie, z zastrzeżeniem o możliwej końcowej nowej
  linii w plikach poza misją.
- Standing budget przed zapisem finału: 83121 B wobec freeze
  75501 B przed zapisem, przekroczenie 7620 B istniało przed
  tą tranżą. Po zapisie linii misji do pamięci wewnętrznej: 83815 B,
  przekroczenie 8314 B. Demote wymaga osobnego zakresu Pauliny.

## Decyzje Pauliny, otwarte

1. Naprawy priming, born i Ramsey po audytach FAIL i kolejność.
   Pakiet napraw priming gotowy jako propozycja, bez edycji repo.
2. Autorstwo AI i disclosure per dzieło przed depozytem.
3. Provider i kredyt Hermesa, archiwum 11/24, synchronizacja
   skilli na drugą maszynę.
4. Pełne czyszczenie historycznych emdashów i references
   w głębi: tak albo nie.
5. Ledgery redteam jako pliki przy manuskryptach.
6. Artykuł research-first: dokończenie badań, potem konspekt
   i proza protokołem v2, bramka przed depozytem.

## Pliki

Indeks, kontrakt, harness, kanban, protokół pracy i model pracy
gniewka-work-model: pliki robocze poza tym pakietem, ścieżki
wewnętrzne celowo niepublikowane. Nazwy bez ścieżek wystarczają
do proweniencji zapisu.

## Receipt pamięci

Zapis w pamięci wewnętrznej autorów potwierdzony odczytem
zwrotnym: status completed, recall po markerze wewnętrznym
zwrócił 54 wyniki, pozycja 1 zwraca wpis o PASS 9/9 runda 15
hash 77903b46 i 24 skillach po 3 redteamach. Nazwa banku,
marker i identyfikatory rekordów celowo poza pakietem
publicznym. Sam zapis bez odczytu nie jest tu twierdzony.

---

[Powrót do indeksu badań](README.md#polski)
