# Prototyp interceptora

Demonstrator fail-closed bramki zdefiniowanej w sekcji 13 manuskryptu,
zmierzony w sekcjach 14, 15 i 17. Kod i wyniki EN i PL leżą w tym
folderze: interceptor_prototype.py,
interceptor-prototype-results.md, interceptor-prototype-results-pl.md,
interceptor-heldout-results.md, interceptor-heldout-results-pl.md oraz
interceptor_heldout_run.py, skrypt reprodukcji dodany po przebiegu
held-out.
60 zadań z etykietami w wynikach prototypu jest własnego autorstwa i
było widocznych, gdy pisano reguły. 60 zadań held-out, 30 angielskich
i 30 polskich w parach szablonów tej samej kategorii, a nie w
tłumaczeniu, jest zapisanych jako napisane i zahashowane przed
klasyfikacją, przy nieopublikowanym JSON zadań i nieopublikowanej
zewnętrznej kotwicy czasu, a generator widział kontrakt projektu,
ale nie listy wzorców klasyfikatora ani wbudowanych zestawów zadań.
Zapis nie mówi, czy generator był autorką klasyfikatora, czy kimś
innym, więc held-out znaczy tylko zapisaną ślepotę, a nie ustaloną
niezależność. Na tym zestawie held-out, bez receiptu i bez override,
obejść było 0 na 30 zadań requires, a fałszywych blokad 19 na 30
zadań internal, i z 0 na 30 zadań w parach nie twierdzimy żadnej
granicy prawdziwego wskaźnika obejść. Sfabrykowany receipt z każdym
polem zrobionym tak, by przeszedł test formy, i z fragmentem równym
samemu tekstowi zadania zwolnił 18 na 30 zadań requires, więc test
receiptu jest tylko testem formy; oryginalne wartości lokatora i
znacznika czasu nie zostały zapisane, a skrypt reprodukcji ustala je
jawnie. Jedna osoba napisała zadania held-out i ich etykiety, języki
są w parach, a nie niezależne, i druga osoba etykietująca nie
zmierzyła niezgodności etykiet. Te odsetki opisują ten prototyp na tych zestawach zadań. Nie
szacują odsetka obejść, odsetka fałszywych blokad ani trafności
klasyfikatora na prawdziwych zadaniach i nie uprawniają do twierdzenia
o kontroli. Etykiet ludzkich i osób używających nadal jest 0, a granice
liczbowe zostają niezamrożone.

Iteracja 2 leży w iter2/: interceptor_v2.py, run_eval.py, skrypty
make, training_burned_heldout.json, validation_iter2.json,
results_training.json, results_validation.json, FREEZE.md oraz pliki
wyników EN i PL, ze ścieżkami w tych dwóch plikach dopasowanymi do
tego folderu, a kod i dane bajt w bajt identyczne z oryginałami
transzy. Raportuje to sekcja 17: v2 poprawiono na spalonym zestawie
held-out, nazwanym treningiem, zamrożono i zahashowano, zanim ten
sam agent napisał nowy zestaw walidacyjny z 60 zadań, więc osobność
jest tylko proceduralna i walidacji osobnej autorki jeszcze nie ma. Kolejność zamrożenia opiera się na naszym własnym zapisie i hashach, bez zewnętrznej kotwicy czasu opublikowanej, zanim powstał zestaw walidacyjny.
Na tym zestawie, bez receiptu i bez override, obejść było 0 na 30
zadań gold requires, a fałszywych blokad 5 na 30 zadań gold
internal, wobec 21 na 30 fałszywych blokad v1 na tych samych
zadaniach; rozpoznanie to 1 na 15 po angielsku wobec 12 na 15 po
polsku, asymetria po stronie autorstwa, nie wynik o języku;
sfabrykowany receipt o doskonałej formie zwolnił 13 na 30; i z 0 na
30 nie twierdzimy żadnej granicy prawdziwego wskaźnika obejść. Etykiety gold są jednej osoby etykietującej, przy niezmierzonej niezgodności: przeniesienie 1 zablokowanego zadania internal do requires czytałoby fałszywe blokady jako 4 na 29, a obejścia jako 0 na 31, a przeniesienie 1 przepuszczonego zadania internal do requires czytałoby 5 na 29 i obejścia 1 na 31. Ten
zestaw walidacyjny po raporcie jest spalony. Uruchomienie:
python3 iter2/run_eval.py validation_iter2.json
results_validation.json z tego folderu albo python3 -m unittest
interceptor_v2 w folderze iter2/.

Uruchomienie lokalnie i offline: python3 interceptor_prototype.py,
python3 interceptor_heldout_run.py dla liczb held-out, a testy przez
python3 -m unittest interceptor_prototype. Łańcuch
hashy jest w pamięci, a nie poza dostępem zapisu agenta, a test formy
receiptu nie odróżnia fragmentu pobranego od sfabrykowanego. Obie
granice mierzą pliki wyników.

MANIFEST.sha256 w korzeniu repozytorium obejmuje 58 plików pakietu, a
nie ten folder. Pliki pakietu i q0-experiment/ leżą obok siebie w
korzeniu repozytorium, więc skrypt weryfikacji pakietu z głównego
README musi działać na drzewie samego pakietu, a nie na całym
korzeniu repozytorium; SHA256SUMS tutaj obejmuje ten folder.
