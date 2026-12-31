# Human eval v2: ślepa ankieta, gotowe zestawy

Na żywo: https://research-first-human-eval-v2-antydizajns-projects.vercel.app/

Wersja angielska: [README.md](README.md)

64 rekordy, 16 na ramię (research, persona, prose, generic), 8 AVeriTeC
i 8 FreshQA na ramię, rozłączne zestawy zadań między ramionami, seed
20261232. Odpowiedzi pochodzą z runu gotowych zestawów z 2026-12-31 na
AVeriTeC dev i FreshQA DEV snapshot 2026-04-21. Oceniająca osoba widzi
najpierw pytanie i odpowiedź, ocena poprawna, graniczna albo błędna;
gold i źródło odsłaniają się dopiero po zamknięciu tej oceny, potem
gold jest oceniane jako prawdziwe tak, nie albo nie wiem. Bez nazwy
ramienia, id zadania i zestawu. Kolejność losowa per kod. URL-e wycięte
z odpowiedzi. Oceny append-only w prywatnym magazynie serwerowym pod
prefiksami v2. Każdy rekord mają ocenić minimum 2 niezależne osoby z
projektu; eksport raportuje pokrycie i kappa Cohena parami.

Granice: ślepota jest częściowa, styl może zdradzać ramię, zdeterminowana
osoba może szukać w publicznym repozytorium po tekście pytania, dwa kody
nie dowodzą dwóch osób, gold da się zebrać na kod jednorazowy, nie ma
rate limitu, a gold FreshQA jest z 2026-04-21, więc odpowiedzi
fast-changing mogą być nowsze niż gold. Etykiet ludzkich: 0 poza
wykluczonymi ocenami testowymi. Mapy ramion i gold żyją tylko w
zmiennych środowiskowych deploymentu, nigdy w repozytorium. Eksport:
GET /api/export z nagłówkiem x-export-key, JSON albo format=csv, bez
klucza 401.

Atrybucja: claimy AVeriTeC, Schlichtkrull, Guo i Vlachos 2023, CC BY-NC 4.0, użycie niekomercyjne z atrybucją. Pytania FreshQA, Vu i in. 2023, licencja repozytorium Apache-2.0, granica arkusza nazwana w pliku źródeł artykułu.
