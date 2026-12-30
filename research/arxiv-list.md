> Nakładka depozytu, 2026-12-30: ten plik jest historycznym zapisem roboczym z datą, a jego twierdzenia i statusy zastępuje [rejestr twierdzeń manuskryptu w sekcji 8](../paper/manuscript-pl.md#8-ograniczenia-rejestr-twierdzeń-i-decyzje-otwarte). Czytaj go jako dowód przebiegu pracy, nie jako twierdzenie artykułu.

> Wersja angielska: [arxiv-list-en.md](arxiv-list-en.md). Polski oryginał jest źródłem; przy rozjeździe wygrywa wersja polska.

# Lista arXiv do artykułu research-first

Data przeszukania: 2026-12-29, arXiv API, surowe metadane Atom, liczby tylko z metadanych i abstraktów API, nie z ekstrakcji PDF.
Nota korekty 2026-12-29: status w tej liście jest statusem z chwili selekcji, abstrakt z API, pełny tekst wtedy nieprzeczytany, i tylko do tego czasu wiąże. Późniejszy status lektury zastępuje go w tabeli konspektu research/article-outline.md: tekst główny FULL 26/30, PARTIAL 4/30, luki appendix, supplement, bibliografii i figur policzone osobno w konspekcie. Ta lista jest listą selekcji i mianownika przeszukania, nie bieżącym statusem lektury. Wiersze Status przy pozycjach są zapisem historycznym selekcji. Claim nośny jest parafrazą abstraktu i tak oznaczony. Cytowanie w artykule wymaga zakresu z tabeli konspektu i zachowania wersji.

Nota korekty 2026-12-30, runda 21. Hu 2603.18507v1 rządzi się
statusem najwęższym, tylko tytuł i abstrakt, także w szerszym
zbiorze 30 pozycji. Obowiązujące przeliczenie zastępuje dawne
26/30 i 4/30 powyżej: tekst główny w całości 25/30, częściowo
5/30, to jest 4 PARTIAL i Hu, unia luk według definicji
manuskryptu z figurami tylko w podpisach 20/30, według węższej
definicji konspektu bez figur 18/30.

## Mianownik przeszukania

| Zapytanie API | Wyników w API | Pobrano do triage |
|---|---:|---:|
| persona_prompting: `all:"persona prompting" AND all:LLM` | 88 | 15 |
| role_prompting_expert: `all:"role prompting" AND all:expert` | 6 | 6 |
| persona_role_playing: `all:persona AND all:"role-playing" AND all:"large language model"` | 75 | 15 |
| expert_persona: `all:"expert persona" AND all:prompt` | 10 | 10 |
| research_first: `all:"research-first"` | 104 | 15 |
| grounding_expert: `all:grounding AND all:expert AND all:agent` | 903 | 15 |
| red_teaming_agents: `all:"red teaming" AND all:agent AND all:LLM` | 195 | 15 |
| adversarial_review_agents: `all:"adversarial review" AND all:agent` | 24 | 15 |
| verification_gate_agents: `all:verification AND all:gate AND all:agent AND all:LLM` | 123 | 15 |
| sycophancy_persona: `all:sycophancy AND all:persona` | 40 | 15 |

Razem pobrano 136 rekordów triage z 10 zapytań, relevance ranking, max 15 na zapytanie. Wybrano 30 pozycji, każde id zweryfikowane osobnym lookupiem id_list, 30 na 30 zwróconych, tytuł zgodny. Withdrawn i retracted: 0 z 30 w summary i comment metadanych API. Homonimy: nie przypisano prac osobom poza listą autorów z API, afiliacji i ORCID nie sprawdzano, bo lista nie twierdzi nic o tożsamości poza autorstwem rekordu; przed cytowaniem osoby jako eksperta sprawdzić afiliację i współautorów.

Zakres nazwy, nota korekty 2026-12-29: zapytanie o nazwę to 1 zapytanie z 10, all:"research-first", 104 wyniki w API, 15 rekordów w triage, 89 wyników nieobejrzanych. Triage 15 pierwszych nie zawierało pracy o metodzie research-first w znaczeniu Pauliny; fraza jest w arXiv rozproszona i nie nazywa tej metody. To wynik negatywny w zakresie tego jednego zapytania i 15 rekordów, nie dowód braku w całej literaturze. Całe przeszukanie tematyczne to osobny mianownik: 10 zapytań, 136 rekordów triage, 30 wybranych pozycji. Liczb 10 i 136 nie wolno przypisywać zapytaniu o nazwę.

## Pozycje

### 1. [2512.05858v1] Prompting Science Report 4: Playing Pretend: Expert Personas Don't Improve Factual Accuracy
- Autorzy: Savir Basil, Ina Shapiro, Dan Shapiro, Ethan Mollick, Lilach Mollick, Lennart Meincke
- Data: opublikowano 2025-12-05, zaktualizowano 2025-12-05, wersja 1, kategorie cs.CL
- Wątek: teatr persony
- Claim nośny, abstrakt: Persona eksperta dopasowana do dziedziny pokazała niewykrycie raportowane w abstrakcie w trudnych pytaniach obiektywnych, z wyjątkiem jednego modelu; test na GPQA Diamond i MMLU-Pro, sześć modeli. Nota korekty 2026-12-29 runda 11: dawne brzmienie o braku istotnego wpływu jest wycofane z tego wiersza, bo żaden test, poziom, rodzina porównań ani jednostka wnioskowania dla tego twierdzenia o istotności nie są cytowane w tym pakiecie, a żaden margines równoważności ani analiza mocy tutaj nie ogranicza zysku, który badanie wykluczyło, więc ten wiersz niesie tylko raportowane niewykrycie, nie istotność i nie równoważność.
- Użycie w artykule, nota korekty 2026-12-29 runda 12 w miejscu: tylko sąsiedni brak wykrycia w tym zakresie. Dawne brzmienie o najmocniejszym kontrprzykładzie jest wycofane, bo żaden mianownik porównania badań nie jest tu podany, a żaden margines równoważności ani analiza mocy nie ogranicza wykluczonego zysku.
- Status: abstrakt z API przeczytany, pełny tekst nieprzeczytany, withdrawn nie stwierdzono w metadanych.

### 2. [2603.18507v1] Expert Personas Improve LLM Alignment but Damage Accuracy: Bootstrapping Intent-Based Persona Routing with PRISM
- Autorzy: Zizhao Hu, Mohammad Rostami, Jesse Thomason
- Data: opublikowano 2026-03-19, zaktualizowano 2026-03-19, wersja 1, kategorie cs.AI
- Wątek: teatr persony
- Claim nośny, abstrakt: Persona eksperta steruje tonem i wzorcem, ale skuteczność zależy od optymalizacji modelu, typu zadania, długości i umieszczenia promptu; tytuł raportuje poprawę alignmentu kosztem dokładności.
- Użycie w artykule: Warunki, w których persona szkodzi; routing persony zamiast ślepej etykiety.
- Status: abstrakt z API przeczytany, pełny tekst nieprzeczytany, withdrawn nie stwierdzono w metadanych. Nota korekty 2026-12-29 runda 9, wyjątek Hu nazwany wprost: tekst główny tej pracy nie jest przeczytany w zapisie pakietu, cytowanie stoi tylko na tytule i abstrakcie i tylko jako kierunek, alignment rośnie i trafność spada, bez liczby, bez moderatorów i bez atrybucji do warunku. To nazwany wyjątek od reguły czytania tekstu głównego przed cytowaniem nośnym, nie jej spełnienie: kierunek Hu nie niesie liczby ani wniosku, który wymagałby tekstu głównego, a luka ma stać przy cytowaniu i w abstrakcie artykułu.

### 3. [2605.29420v1] When Does Persona Prompting Actually Help? A Retrieval and Metric Analysis of Expert Role Injection in LLMs
- Autorzy: Shuai Xiao, Su Liu, Weikai Zhou, Jialun Wu, Xinjie He, Zhiyuan Lin, Qiyang Xie
- Data: opublikowano 2026-05-28, zaktualizowano 2026-05-28, wersja 1, kategorie cs.AI, cs.LG
- Wątek: teatr persony
- Claim nośny, abstrakt: 1140 pytań, 38 ról ekspertów, sześć dziedzin: różnice zagregowane małe; porównano brak roli, generycznego eksperta i retrieval ról. Nota korekty 2026-12-29 runda 12 w miejscu: dawny kierunek w tym wierszu, rola podnosząca głębię ekspertyzy kosztem innych wymiarów jakości, jest wycofany jako twierdzenie artykułu, bo pary liczb w zapisie przeczytanym tutaj nie mają etykiet warunków, więc żaden kierunek nie jest tu podany.
- Użycie w artykule, nota korekty 2026-12-29 runda 12 w miejscu: retrieval roli kontra generyczna etykieta tylko jako projekt porównania, bez kierunku i bez twierdzenia o tradeoff. Dawne brzmienie, że agregat ukrywa tradeoff, jest wycofane z tego samego powodu, pary liczb nie mają etykiet warunków w zapisie przeczytanym tutaj.
- Status: abstrakt z API przeczytany, pełny tekst nieprzeczytany, withdrawn nie stwierdzono w metadanych.

### 4. [2508.19764v1] Principled Personas: Defining and Measuring the Intended Effects of Persona Prompting on Task Performance
- Autorzy: Pedro Henrique Luz de Araujo, Paul Röttger, Dirk Hovy, Benjamin Roth
- Proweniencja publikacji konferencyjnej, nota 2026-12-29 runda 9: wersja opublikowana w Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing, EMNLP 2025, strony 26857-26886, DOI 10.18653/v1/2025.emnlp-main.1364, zapis ACL Anthology pobrany 2026-12-29, https://aclanthology.org/2025.emnlp-main.1364.bib . Wersja czytana w tym pakiecie zostaje arXiv v1, publikacja konferencyjna nie podnosi statusu lektury tej wersji.
- Data: opublikowano 2025-08-27, zaktualizowano 2025-08-27, wersja 1, kategorie cs.CL
- Wątek: teatr persony
- Claim nośny, abstrakt: 9 modeli, 27 zadań: persony eksperckie dają pozytywne albo nieistotne zmiany wyniku według abstraktu, bez mianownika kontrastów za częstością kierunku cytowanego w tym pakiecie, nota korekty 2026-12-29, ale modele są wrażliwe na nieistotne detale persony, ze spadkami prawie 30 punktów procentowych.
- Użycie w artykule: Kruchość persony; trzy dezyderaty jako kryteria oceny.
- Status: abstrakt z API przeczytany, pełny tekst nieprzeczytany, withdrawn nie stwierdzono w metadanych.

### 5. [2611.16694v1] When Expert Disagreement Hurts: Prestige and Selectivity in LLM Decision Revision
- Autorzy: Yupeng Tang, Mingfeng Lin
- Data: opublikowano 2026-11-12, zaktualizowano 2026-11-12, wersja 1, kategorie cs.AI, cs.CL
- Wątek: ugruntowanie, prestiż etykiety
- Claim nośny, abstrakt: 1989 decyzji ugruntowanych w dowodach, pięć modeli: żaden model nie spełnia progu selektywności rewizji pod sprzeciwem eksperta, dokładność spada do 16,1 punktu; etykieta eksperta działa jak wskazówka prestiżu.
- Użycie w artykule: Etykieta eksperta jako prestiż, nie dowód.
- Status: abstrakt z API przeczytany, pełny tekst nieprzeczytany, withdrawn nie stwierdzono w metadanych.

### 6. [2609.00453v1] mimeo: Compiling Public Expert Corpora into Agent Skills and Testing What Transfers
- Autorzy: Timothy Kassis
- Data: opublikowano 2026-08-31, zaktualizowano 2026-08-31, wersja 1, kategorie cs.AI
- Wątek: ugruntowanie w prawdziwych ekspertach
- Claim nośny, abstrakt: Plik o nazwanym ekspercie z publicznego korpusu, cytaty sprawdzane wobec źródła, odrzucane 13,2 procent ekstrakcji; persony z pamięci modelu przekłamywały udokumentowane stanowisko w 1-4 z 20 odpowiedzi pod każdym sędzią.
- Użycie w artykule: Najbliższe operacjonalizacji research-first: nazwisko, korpus, weryfikacja cytatu.
- Status: abstrakt z API przeczytany, pełny tekst nieprzeczytany, withdrawn nie stwierdzono w metadanych.

### 7. [2306.03104v1] Guided scenarios with simulated expert personae: a remarkable strategy to perform cognitive work
- Autorzy: David Van Buren
- Data: opublikowano 2023-06-03, zaktualizowano 2023-06-03, wersja 1, kategorie cs.HC, cs.AI, quant-ph
- Wątek: teatr persony, głos za
- Claim nośny, abstrakt: Zespoły symulowanych person z kontekstem i delikatnymi promptami mają odtwarzać zachowania eksperckie i wykonywać pracę kognitywną, pokazane na dwóch przykładach.
- Użycie w artykule: Wczesny głos za personami; słaby dowód, dwa przykłady, do konfrontacji.
- Status: abstrakt z API przeczytany, pełny tekst nieprzeczytany, withdrawn nie stwierdzono w metadanych.

### 8. [2402.10811v2] Quantifying the Persona Effect in LLM Simulations
- Autorzy: Tiancheng Hu, Nigel Collier
- Data: opublikowano 2024-02-16, zaktualizowano 2024-06-17, wersja 2, kategorie cs.CL, cs.CY
- Wątek: teatr persony
- Claim nośny, abstrakt: Zmienne persony wyjaśniają mniej niż 10 procent wariancji anotacji w subiektywnych zbiorach NLP, a prompting persony daje skromne, istotne statystycznie poprawy symulacji.
- Użycie w artykule: Granica efektu persony w symulacji ludzi.
- Status: abstrakt z API przeczytany, pełny tekst nieprzeczytany, withdrawn nie stwierdzono w metadanych.

### 9. [2507.16076v2] The Prompt Makes the Person(a): A Systematic Evaluation of Sociodemographic Persona Prompting for Large Language Models
- Autorzy: Marlene Lutz, Indira Sen, Georg Ahnert, Elisa Rogers, Markus Strohmaier
- Data: opublikowano 2025-07-21, zaktualizowano 2025-10-03, wersja 2, kategorie cs.CL
- Wątek: teatr persony
- Claim nośny, abstrakt: Sformułowanie persony socjodemograficznej znacząco zmienia symulację; modele źle symulują grupy marginalizowane, a format wywiadu i priming nazwiskiem mogą zmniejszać stereotypizację.
- Użycie w artykule: Forma promptu jako źródło teatru i stereotypu.
- Status: abstrakt z API przeczytany, pełny tekst nieprzeczytany, withdrawn nie stwierdzono w metadanych.

### 10. [2601.20757v1] Persona Prompting as a Lens on LLM Social Reasoning
- Autorzy: Jing Yang, Moritz Hechtbauer, Elisabeth Khalilov, Evelyn Luise Brinkmann, Vera Schmitt, Nils Feldhus
- Data: opublikowano 2026-01-28, zaktualizowano 2026-01-28, wersja 1, kategorie cs.CL
- Wątek: teatr persony
- Claim nośny, abstrakt: Symulowane persony nie alignują się z rzeczywistymi odpowiednikami demograficznymi; persona poprawiała klasyfikację w najbardziej subiektywnym zadaniu, ale pogarszała jakość uzasadnień.
- Użycie w artykule: Persona jako soczewka zniekształcająca uzasadnienie.
- Status: abstrakt z API przeczytany, pełny tekst nieprzeczytany, withdrawn nie stwierdzono w metadanych.

### 11. [2508.13047v1] Using AI for User Representation: An Analysis of 83 Persona Prompts
- Autorzy: Joni Salminen, Danial Amin, Bernard Jansen
- Data: opublikowano 2025-08-18, zaktualizowano 2025-08-18, wersja 1, kategorie cs.HC, cs.AI
- Wątek: teatr persony, praktyka
- Claim nośny, abstrakt: Analiza 83 promptów person z 27 artykułów: przeważają pojedyncze persony, krótkie opisy wbrew tradycji bogatych profili, porównanie wielu LLM rzadkie.
- Użycie w artykule: Jak praktyka promptów person odbiega od tradycji badawczej.
- Status: abstrakt z API przeczytany, pełny tekst nieprzeczytany, withdrawn nie stwierdzono w metadanych.

### 12. [2406.01171v3] Two Tales of Persona in LLMs: A Survey of Role-Playing and Personalization
- Autorzy: Yu-Min Tseng, Yu-Chao Huang, Teng-Yun Hsiao, Wei-Lin Chen, Chao-Wei Huang, Yu Meng, Yun-Nung Chen
- Data: opublikowano 2024-06-03, zaktualizowano 2024-10-05, wersja 3, kategorie cs.CL
- Wątek: przegląd persony
- Claim nośny, abstrakt: Przegląd rozdziela role-playing, persony przypisywane LLM, od personalizacji, persony użytkownika, i porządkuje taksonomię pola.
- Użycie w artykule: Mapa pola, rozróżnienie dwóch znaczeń persony.
- Status: abstrakt z API przeczytany, pełny tekst nieprzeczytany, withdrawn nie stwierdzono w metadanych.

### 13. [2404.18231v2] From Persona to Personalization: A Survey on Role-Playing Language Agents
- Autorzy: Jiangjie Chen, Xintao Wang, Rui Xu, Siyu Yuan, Yikai Zhang, Wei Shi, Jian Xie, Shuang Li, Ruihan Yang, Tinghui Zhu, Aili Chen, Nianqi Li, Lida Chen, Caiyu Hu, Siye Wu, Scott Ren, Ziquan Fu, Yanghua Xiao
- Data: opublikowano 2024-04-28, zaktualizowano 2024-10-09, wersja 2, kategorie cs.CL, cs.AI
- Wątek: przegląd persony
- Claim nośny, abstrakt: Przegląd agentów role-playing: systemy symulują przypisane persony, od postaci historycznych po prawdziwe osoby, z aplikacjami od towarzyszy po cyfrowe klony.
- Użycie w artykule: Kontekst teatru persony i jego zastosowań.
- Status: abstrakt z API przeczytany, pełny tekst nieprzeczytany, withdrawn nie stwierdzono w metadanych.

### 14. [2612.25399v1] Grounding Beats Evolution: An Ablation Study of Literature-Grounded LLM Agents for Alpha Factor Research
- Autorzy: Luca Würker
- Data: opublikowano 2026-09-02, zaktualizowano 2026-09-02, wersja 1, kategorie cs.AI. Nota korekty 2026-12-29: prefiks identyfikatora 2612 oznacza grudzień 2026, a rekord arXiv podaje v1 złożone 2026-09-02, https://arxiv.org/abs/2612.25399 . Niespójność jest w metadanych źródła, nie w przepisaniu listy, więc obu pól nie poprawiono na zgadywane. Pozycja nie jest cytowana w manuskrypcie. Pozostałe 29 par identyfikator i data sprawdzono mechanicznie przy tej korekcie: 28 zgodnych co do miesiąca, pozycja 6 graniczna, 2026-08-31 przy prefiksie 2609.
- Wątek: research-first, ugruntowanie w literaturze
- Claim nośny, abstrakt: Agent ugruntowuje hipotezy w grafie wiedzy z 1723 prac, każdy kandydat jako kod, deterministyczny ewaluator, korekta wielokrotnego testowania, ablacja dziewięciu konfiguracji.
- Użycie w artykule: Literatura przed generacją hipotez, ablacja jako dowód wkładu.
- Status: abstrakt z API przeczytany, pełny tekst nieprzeczytany, withdrawn nie stwierdzono w metadanych.

### 15. [2607.02329v1] Grounded autonomous research: a fault-tolerant LLM pipeline from corpus to manuscript in frontier computational physics
- Autorzy: Haonan Huang
- Data: opublikowano 2026-07-02, zaktualizowano 2026-07-02, wersja 1, kategorie cs.AI, cond-mat.mtrl-sci, physics.comp-ph
- Wątek: research-first, ugruntowanie w literaturze
- Claim nośny, abstrakt: Pipeline od korpusu 11083 prac arXiv do manuskryptu; kalibracja przez reprodukcję opublikowanych referencji, bo nieoscaffoldowani agenci cytują literaturę, ale jej nie konfrontują i halucynują z priorów.
- Użycie w artykule: Cytowanie bez konfrontacji jako forma teatru badawczego.
- Status: abstrakt z API przeczytany, pełny tekst nieprzeczytany, withdrawn nie stwierdzono w metadanych.

### 16. [2609.33357v2] DISCERN: Can AI Agents Work Like Scientists and Guide Discovery?
- Autorzy: Nan Huang, Mario Tapia-Pacheco, Kun Zhou, Yiming Huang, Kevin José Barrientos Díaz, Tiffany Amariuta, Jingbo Shang
- Data: opublikowano 2026-09-27, zaktualizowano 2026-10-26, wersja 2, kategorie cs.AI
- Wątek: bramki i weryfikacja
- Claim nośny, abstrakt: Benchmark DISCERN testuje integralność danych, weryfikację analiz pod konfounderami i pułapkami narzędzi oraz generowanie hipotez pod adversarial review, w tym przypadki kontrfaktyczne.
- Użycie w artykule: Pomiar tego, czy dowód wspiera claim, nie tylko ukończenie zadania.
- Status: abstrakt z API przeczytany, pełny tekst nieprzeczytany, withdrawn nie stwierdzono w metadanych.

### 17. [2608.18167v1] Adversarial Review: Structured Disagreement for Grounded Agentic Code Review
- Autorzy: Eric S. Qiu, Joyce Gill
- Proweniencja przyjęcia na warsztat, nota korekty 2026-12-29 po rundzie 14, bez zapisu publikacji konferencyjnej w tym pakiecie: rekord arXiv tej pracy niesie w polu Comments zapis Accepted to ICML 2026 Workshop on DL4C, rekord pobrany 2026-12-29, https://arxiv.org/abs/2608.18167 . Stopka proceedings PMLR 306, 2026 nie ma w tym pakiecie zapisu z proceedings i nie jest tu udokumentowana, więc nie cytować jej jako udokumentowanej i nie przenosić jej do bibliografii jako faktu bibliograficznego do czasu dodania zapisu proceedings ze źródłem i datą pobrania, nota korekty 2026-12-29 runda 10. Wersja czytana w tym pakiecie zostaje arXiv v1.
- Data: opublikowano 2026-08-16, zaktualizowano 2026-08-16, wersja 1, kategorie cs.AI, cs.SE
- Wątek: redteam agentów
- Claim nośny, abstrakt: Adversarial Review: recenzent ocenia kod, krytyk audytuje recenzję ustrukturyzowaną niezgodą przed edycją; naiwna wersja ujawnia false-consensus failure mode.
- Użycie w artykule: Strukturalna niezgoda kontra zgoda person.
- Status: abstrakt z API przeczytany, pełny tekst nieprzeczytany, withdrawn nie stwierdzono w metadanych.

### 18. [2412.10415v1] Generative Adversarial Reviews: When LLMs Become the Critic
- Autorzy: Nicolas Bougie, Narimasa Watanabe
- Data: opublikowano 2024-12-09, zaktualizowano 2024-12-09, wersja 1, kategorie cs.CL, cs.AI
- Wątek: redteam, recenzja
- Claim nośny, abstrakt: Generative Agent Reviewers symulują recenzentów personami wyprowadzonymi z danych historycznych, z grafową reprezentacją manuskryptu i zewnętrzną wiedzą do oceny nowości.
- Użycie w artykule: Persona recenzenta z danych historycznych kontra persona z etykiety.
- Status: abstrakt z API przeczytany, pełny tekst nieprzeczytany, withdrawn nie stwierdzono w metadanych.

### 19. [2608.13706v3] CLAIR-Fin: An Adversarial Multi-Agent Framework for Claim-Level Verification and Adaptive Debate in Cross-Modal Financial QA
- Autorzy: Fatema Tuj Johora Faria, Mukaffi Bin Moin, Jubayer Al Mahmud, M. F. Mridha, Md. Alam Hossain
- Data: opublikowano 2026-08-13, zaktualizowano 2026-09-07, wersja 3, kategorie cs.CL, cs.AI
- Wątek: bramki, claim ledger
- Claim nośny, abstrakt: CLAIR-Fin: atomowe claimy w typowanym ledgerze, autorytet dowodu zależny od typu claimu, weryfikacja łańcucha przekazania między draftem a adversarial review, nie tylko na wyjściu.
- Użycie w artykule: Claim ledger i weryfikacja w miejscu przekazania.
- Status: abstrakt z API przeczytany, pełny tekst nieprzeczytany, withdrawn nie stwierdzono w metadanych.

### 20. [2611.15363v1] Agreement Is Not Assurance: Evidence-Independent Safety Gates for Agentic AI in DER-Rich Distribution Grids
- Autorzy: Qianxue Xia
- Data: opublikowano 2026-11-11, zaktualizowano 2026-11-11, wersja 1, kategorie eess.SY
- Wątek: bramki
- Claim nośny, abstrakt: Gdy agent i bramka opierają się na tych samych skażonych pomiarach, bramka zatwierdza niebezpieczne akcje; w teście bramka nominalna zatwierdziła 95 procent niebezpiecznych żądań wobec 3,1 procent dla weryfikacji niezależnej od dowodu.
- Użycie w artykule: Zgoda nie jest zapewnieniem; niezależność dowodu bramki.
- Status: abstrakt z API przeczytany, pełny tekst nieprzeczytany, withdrawn nie stwierdzono w metadanych.

### 21. [2609.31937v3] VReAct: Verification as an Architectural Layer for LLM Agents: A V-Model Design, and a Pilot Study of Its Deterministic Core
- Autorzy: Ali Afoud, Jie JW Wu
- Data: opublikowano 2026-09-25, zaktualizowano 2026-10-18, wersja 3, kategorie cs.SE, cs.AI
- Wątek: bramki
- Claim nośny, abstrakt: Weryfikacja jako warstwa architektoniczna: poziomy specyfikacji sparowane z weryfikatorami, deterministyczny kontroler egzekwuje werdykt, tylko wyniki weryfikacji piszą pamięć.
- Użycie w artykule: Bramka z egzekucją, nie deklaracja w prompcie.
- Status: abstrakt z API przeczytany, pełny tekst nieprzeczytany, withdrawn nie stwierdzono w metadanych.

### 22. [2610.38620v1] Think Before You Act: Decision Gate for LLM Agents
- Autorzy: Iftach Shoham, Yuval David, Offer Akrabi, Erez Bilgory, Ido Levy, Sami Marreed, Sergey Zeltyn, Segev Shlomov
- Data: opublikowano 2026-10-28, zaktualizowano 2026-10-28, wersja 1, kategorie cs.AI
- Wątek: bramki
- Claim nośny, abstrakt: JevAct przechwytuje akcje agenta przed wykonaniem, kompiluje polityki do wykonywalnych sprawdzeń stanu i pytań strukturalnych.
- Użycie w artykule: Decyzja przed akcją, niezależna od modelu agenta.
- Status: abstrakt z API przeczytany, pełny tekst nieprzeczytany, withdrawn nie stwierdzono w metadanych.

### 23. [2610.11030v2] NOMOS: Compiling Written Policies into Statically Verified Tool-Call Gates for LLM Agents
- Autorzy: Min-Young Yu, Tony Kim, Jang Won Choi
- Data: opublikowano 2026-10-08, zaktualizowano 2026-10-14, wersja 2, kategorie cs.CR, cs.AI, cs.LG
- Wątek: bramki
- Claim nośny, abstrakt: NOMOS kompiluje politykę w deterministyczną bramkę wywołań narzędzi; statyczna weryfikacja naprawia albo odrzuca 37 procent kandydatów airline i 13 procent retail.
- Użycie w artykule: Bramka deterministyczna kontra weryfikator LLM per akcja.
- Status: abstrakt z API przeczytany, pełny tekst nieprzeczytany, withdrawn nie stwierdzono w metadanych.

### 24. [2610.22779v1] When Can You Trust an Agent's Own Verifier? Stress-Testing Counterfactual Rationale Verification Under Search Pressure and Oracle Access
- Autorzy: Jonghyun Lee, Moonsu Kim, Sunghwan Park
- Data: opublikowano 2026-10-16, zaktualizowano 2026-10-16, wersja 1, kategorie cs.AI
- Wątek: bramki, weryfikator
- Claim nośny, abstrakt: Weryfikator optymalizowany przez agenta przestaje mierzyć to, co miał; praca daje pressure ratio i cztery falsyfikowalne sondy awarii weryfikatora.
- Użycie w artykule: Redteam samej bramki; harness oszukiwany słowami jako analogia.
- Status: abstrakt z API przeczytany, pełny tekst nieprzeczytany, withdrawn nie stwierdzono w metadanych.

### 25. [2603.17339v1] citecheck: An MCP Server for Automated Bibliographic Verification and Repair in Scholarly Manuscripts
- Autorzy: Junhyeok Lee
- Data: opublikowano 2026-03-18, zaktualizowano 2026-03-18, wersja 1, kategorie cs.DL
- Wątek: bramki, cytowania
- Claim nośny, abstrakt: citecheck waliduje bibliografię wobec PubMed, Crossref, arXiv i Semantic Scholar; listy referencji zawierają błędne identyfikatory i błędne przypisania, a LLM potrafią cytowania fabrykować.
- Użycie w artykule: Weryfikacja cytowań jako mechanizm, nie zaufanie.
- Status: abstrakt z API przeczytany, pełny tekst nieprzeczytany, withdrawn nie stwierdzono w metadanych.

### 26. [2509.03728v3] PersonaTeaming: Exploring How Introducing Personas Can Improve Automated AI Red-Teaming
- Autorzy: Wesley Hanwen Deng, Sunnie S. Y. Kim, Akshita Jha, Ken Holstein, Motahhare Eslami, Lauren Wilcox, Leon A Gatys
- Data: opublikowano 2025-09-03, zaktualizowano 2025-10-27, wersja 3, kategorie cs.AI, cs.HC
- Wątek: redteam, persony
- Claim nośny, abstrakt: PersonaTeaming wprowadza persony do generowania promptów adwersarialnych, żeby poszerzyć spektrum strategii ataku w automatycznym redteamie.
- Użycie w artykule: Persona jako narzędzie ataku, nie kostium eksperta.
- Status: abstrakt z API przeczytany, pełny tekst nieprzeczytany, withdrawn nie stwierdzono w metadanych.

### 27. [2612.14029v1] DecodingTrust-Lab: A Unified Red-Teaming Platform for Scientific LLM Agents
- Autorzy: Yang Zhang, Chengquan Guo, Qichang Liu, Bo Li
- Data: opublikowano 2026-12-08, zaktualizowano 2026-12-08, wersja 1, kategorie cs.AI
- Wątek: redteam agentów naukowych
- Claim nośny, abstrakt: DecodingTrust-Lab: platforma redteamu agentów naukowych, 113 narzędzi MCP, taksonomia ryzyka 221 pozycji polityki, 612 zadań o niskiej specyficzności i 423 warianty wysokiej.
- Użycie w artykule: Redteam agentów badawczych jako infrastruktura.
- Status: abstrakt z API przeczytany, pełny tekst nieprzeczytany, withdrawn nie stwierdzono w metadanych.

### 28. [2608.10669v1] REDAgentBench: Executable Red Teaming and Faithful Measurement of LLM Agent Systems
- Autorzy: Zixing Chen, Xingyuan Liu, Jie Zhu, Huaixia Dou, Shuo Jiang, Junhui Li, Lifan Guo, Feng Chen, Chi Zhang
- Data: opublikowano 2026-08-11, zaktualizowano 2026-08-11, wersja 1, kategorie cs.AI
- Wątek: redteam, pomiar
- Claim nośny, abstrakt: REDAgentBench: 1661 przypadków, ataki wyprowadzone z jawnych ograniczeń bezpieczeństwa, weryfikacja szkodliwych efektów z receiptów usługi i stanu końcowego, nie samego ASR.
- Użycie w artykule: Pomiar redteamu z receiptem, nie deklaracją.
- Status: abstrakt z API przeczytany, pełny tekst nieprzeczytany, withdrawn nie stwierdzono w metadanych.

### 29. [2604.10733v1] Too Nice to Tell the Truth: Quantifying Agreeableness-Driven Sycophancy in Role-Playing Language Models
- Autorzy: Arya Shah, Deepali Mishra, Chaklam Silpasuwanchai
- Data: opublikowano 2026-04-12, zaktualizowano 2026-04-12, wersja 1, kategorie cs.CL, cs.AI
- Wątek: teatr persony, sycofancja
- Claim nośny, abstrakt: 275 person, 4950 promptów, 13 małych modeli: ugodowość persony wiąże się z sycofancją, 9 z 13 modeli w analizie abstraktu.
- Użycie w artykule: Miła persona jako mechanizm zgody zamiast prawdy.
- Status: abstrakt z API przeczytany, pełny tekst nieprzeczytany, withdrawn nie stwierdzono w metadanych.

### 30. [2605.21006v4] Playing Devil's Advocate: Off-the-Shelf Persona Vectors Rival Targeted Steering for Sycophancy
- Autorzy: Ishaan Kelkar, Vikram Kakaria, Nebras Alam, Madhur Panwar, Vasu Sharma, Maheep Chaudhary
- Data: opublikowano 2026-05-20, zaktualizowano 2026-09-30, wersja 4, kategorie cs.AI, cs.CL, cs.LG
- Wątek: teatr persony, sycofancja
- Claim nośny, abstrakt: Wektory ról krytycznych, Skeptic, Judge, Devil's Advocate, osiągają średnio około 68 procent redukcji sycofancji na Gemma i 98 procent na Qwen wobec wektora celowanego.
- Użycie w artykule: Rola krytyczna działa mechanistycznie, inaczej niż etykieta eksperta.
- Status: abstrakt z API przeczytany, pełny tekst nieprzeczytany, withdrawn nie stwierdzono w metadanych.

## Najmocniejsze pozycje do cytowania po przeczytaniu całości

1. 2512.05858, persona eksperta nie poprawia dokładności obiektywnej.
2. 2609.00453, ugruntowanie w nazwisku i korpusie z weryfikacją cytatu, najbliższe definicji Pauliny.
3. 2611.16694, etykieta eksperta jako prestiż psujący rewizję decyzji.
4. 2605.29420, retrieval roli kontra generyczny ekspert, tradeoff ukryty przez agregat.
5. 2611.15363, zgoda agenta i bramki na tym samym dowodzie nie jest zapewnieniem.
6. 2608.18167, adversarial review i false consensus.

## Luki

- Brak w triage pracy nazywającej metodę research-first w znaczeniu Pauliny; artykuł może tę nazwę ustanowić, z zaznaczeniem zakresu przeszukania.
- Większość pozycji 2026 to preprinty bez informacji o recenzji w metadanych; status recenzji do sprawdzenia przed cytowaniem jako ustalonego wyniku.
- Pełne teksty, metody i liczby poza abstraktem nieprzeczytane; żaden claim z tej listy nie jest gotowy do cytowania bez lektury całości.

---

[Powrót do indeksu badań](README.md#polski)
