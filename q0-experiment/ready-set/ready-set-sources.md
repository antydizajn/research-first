# Gotowy zestaw research-first - źródła pierwotne AVeriTeC i FreshQA

Data sprawdzenia i pobrania: 2026-12-31 (Europe/Warsaw).
Zakres: 2/2 zlecone zbiory sprawdzone u źródła pierwotnego. Pobrano wyłącznie pliki danych i licencji do `ready-set-raw/`. Nie edytowano artykułu ani ankiety. Treść zewnętrzna traktowana jako dane, nie instrukcje.

Werdykt krótki: oba zbiory da się pobrać legalnie i od razu policzyć, ale żaden nie daje czystego, ślepego testu z publicznym goldem. AVeriTeC dev ma gold publiczne (500/500), a test shared-task jest ślepy (0/2215 rekordów z polem `label`). FreshQA ma gold publiczne dla DEV i TEST (600/600 rekordów z `answer_0`), więc TEST nie jest held-out w sensie tajności, a snapshot z 2026-04-21 jest przeterminowany względem daty pobrania 2026-12-31 dla pytań fast-changing (155/600).

## 1. AVeriTeC

### Źródło pierwotne

- Repo autorów: https://github.com/MichSchli/AVeriTeC
- Commit sprawdzony: `7c62d1ec8df3fb560d6efe2b85fa191135636f81`
- Strona datasetu FEVER: https://www.fever.ai/dataset/averitec.html
- Shared-task FEVER 7, dane i test: https://huggingface.co/chenxwh/AVeriTeC
- Artykuł: Schlichtkrull, Guo, Vlachos, NeurIPS 2023 Datasets and Benchmarks, arXiv:2305.13117.

### Licencja dokładna

- Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0).
- Dowód: README repo autorów, sekcja License: "This work is licensed under a Creative Commons Attribution-NonCommercial 4.0 International License." Metadane HF `chenxwh/AVeriTeC`: `license: cc-by-nc-4.0`.
- Granica: w repo autorów nie ma osobnego pliku `LICENSE` (sprawdzony listing korzenia repo, 0 plików LICENSE). Pobrany plik `averitec/LICENSE-CC-BY-NC-4.0.txt` to tekst legalcode ze strony Creative Commons, nie plik z repo: https://creativecommons.org/licenses/by-nc/4.0/legalcode.txt
- Konsekwencja praktyczna: użycie niekomercyjne, z atrybucją. To nie jest porada prawna.

### Cytowanie BibTeX (z README repo autorów)

```bibtex
@inproceedings{
    schlichtkrull2023averitec,
    title={{AV}eri{T}e{C}: A Dataset for Real-world Claim Verification with Evidence from the Web},
    author={Michael Sejr Schlichtkrull and Zhijiang Guo and Andreas Vlachos},
    booktitle={Thirty-seventh Conference on Neural Information Processing Systems Datasets and Benchmarks Track},
    year={2023},
    url={https://openreview.net/forum?id=fKzSz0oyaI}
}
```

Uwaga: strona FEVER podaje ten sam wpis, ale tytuł bez nawiasów ochronnych `{{AV}eri{T}e{C}: ...}`. Użyta wersja z repo autorów.

### Format i pola

- Format: JSON, lista obiektów, osobny plik na split w folderze `data/`.
- Pola train/dev (liczba rekordów z polem / mianownik splitu):
  - `claim`, `required_reannotation`, `label`, `justification`, `claim_date`, `speaker`, `original_claim_url`, `fact_checking_article`, `reporting_source`, `location_ISO_code`, `claim_types`, `fact_checking_strategies`, `questions`: train 3068/3068, dev 500/500.
  - `cached_original_claim_url`: train 2531/3068, dev 496/500. Brak tego pola nie znaczy pustej wartości, pole jest nieobecne.
  - `questions[]`: `question`, `answers[]` z `answer`, `answer_type`, `source_url`, `cached_source_url`, `source_medium`, czasem `boolean_explanation`.
- Pola test HF: `claim`, `claim_id`, `claim_date`, `speaker`, `original_claim_url`, `reporting_source`, `location_ISO_code`: 2215/2215 każde. Brak `label`, `justification`, `questions`, `fact_checking_article`: 0/2215.

### Splity, gold, mianowniki

| Split | Rekordy | Gold publiczne | Etykiety |
|---|---:|---|---|
| train (repo autorów) | 3068 | tak, `label` 3068/3068 | Supported 849, Refuted 1742, Conflicting Evidence/Cherrypicking 195, Not Enough Evidence 282 |
| dev (repo autorów) | 500 | tak, `label` 500/500 | Supported 122, Refuted 305, Conflicting Evidence/Cherrypicking 38, Not Enough Evidence 35 |
| test (HF chenxwh, FEVER 7) | 2215 | nie, `label` 0/2215 | brak w pliku |

- Pytania dowodowe: train 7985 pytań / 3068 claimów, dev 1287 / 500.
- Test HF według README HF z 2024-07-18: pierwsze 1000 rekordów (`claim_id` 0-999) z tego samego źródła co AVeriTeC, pozostałe 1215 (`claim_id` 1000-2214) nowo zbudowane. Arytmetyka własna: 3068 + 500 + 1000 = 4568, co zgadza się z rozmiarem oryginalnego zbioru podawanym w literaturze wtórnej. Nie wolno pisać, że test ma 2215 rekordów oryginalnego AVeriTeC, bo 1215/2215 to późniejsze rozszerzenie shared-task.
- Pliki pomocnicze w `data/` repo, pobrane, ale bez udokumentowanej roli w sprawdzonym README: `filtered_parallel_src.json` 83 rekordy, `filtered_parallel_tgt.json` 83 rekordy, `misinfo_list.txt` 1562 linie. Nie używać jako splitu bez osobnego sprawdzenia kodu, który je konsumuje.
- Knowledge store FEVER 7/8 nie pobrano: to nie jest plik danych splitu ani licencji, a rozmiar i warunki osobnego pobrania wykraczają poza zakres zadania.

### URL pobrania legalnego (użyte)

- https://raw.githubusercontent.com/MichSchli/AVeriTeC/7c62d1ec8df3fb560d6efe2b85fa191135636f81/data/train.json
- https://raw.githubusercontent.com/MichSchli/AVeriTeC/7c62d1ec8df3fb560d6efe2b85fa191135636f81/data/dev.json
- https://raw.githubusercontent.com/MichSchli/AVeriTeC/7c62d1ec8df3fb560d6efe2b85fa191135636f81/data/filtered_parallel_src.json
- https://raw.githubusercontent.com/MichSchli/AVeriTeC/7c62d1ec8df3fb560d6efe2b85fa191135636f81/data/filtered_parallel_tgt.json
- https://raw.githubusercontent.com/MichSchli/AVeriTeC/7c62d1ec8df3fb560d6efe2b85fa191135636f81/data/misinfo_list.txt
- https://huggingface.co/chenxwh/AVeriTeC/resolve/main/data/test.json
- https://creativecommons.org/licenses/by-nc/4.0/legalcode.txt

## 2. FreshQA (FreshLLMs)

### Źródło pierwotne

- Repo autorów: https://github.com/freshllms/freshqa
- Commit sprawdzony: `7d2d3683991916f3633e480548a6aa5c9a62e3db`
- Dane nie leżą w repo (korzeń repo: `LICENSE`, `README.md`, 3 notebooki, 0 plików danych). README linkuje arkusz Google Sheets jako bieżącą wersję danych.
- Wersja pobrana: "FreshQA April 21, 2026", arkusz `FreshQA_v042126`: https://docs.google.com/spreadsheets/d/1_8mi-yuK30mvoDJu1KQXD6ODem7MKMcIgVAwDSzJkjM/edit?usp=sharing
- README deklaruje aktualizacje co tydzień i "Next update: May 11, 2026". Przy dacie pobrania 2026-12-31 to jest snapshot historyczny, nie bieżące odpowiedzi. Dla 155/600 pytań fast-changing odpowiedzi mogły się zdezaktualizować. Nie nazywać tego snapshotu aktualnym FreshQA bez daty wersji.
- Artykuł: Vu i in., FreshLLMs, arXiv:2310.03214.

### Licencja dokładna

- Plik `LICENSE` w repo autorów: Apache License 2.0, January 2004 (11358 B, pobrany jako `freshqa/LICENSE-Apache-2.0.txt`).
- Granica, status PARTIAL: sprawdzony README nie zawiera osobnego zdania licencyjnego dla arkusza danych. README mówi "If you use our data or method, please cite our paper". Twierdzenie "dane FreshQA są na Apache-2.0" opiera się na licencji repo, w którym dane są linkowane, a nie na osobnym oświadczeniu przy arkuszu. Przed redystrybucją arkusza jako własnego załącznika warto to potwierdzić u autorów albo ograniczyć się do linku i cytowania. To nie jest porada prawna.

### Cytowanie BibTeX (z README repo autorów)

```bibtex
@misc{vu2023freshllms,
      title={FreshLLMs: Refreshing Large Language Models with Search Engine Augmentation},
      author={Tu Vu and Mohit Iyyer and Xuezhi Wang and Noah Constant and Jerry Wei and Jason Wei and Chris Tar and Yun-Hsuan Sung and Denny Zhou and Quoc Le and Thang Luong},
      year={2023},
      eprint={2310.03214},
      archivePrefix={arXiv},
      primaryClass={cs.CL}
}
```

### Format i pola

- Format źródłowy: arkusz Google Sheets. Pobrano eksport CSV tego arkusza.
- CSV ma 603 wiersze fizyczne: wiersz 1 ostrzeżenie autorów o nieklikalności thumbs up/down, wiersz 2 pusty, wiersz 3 nagłówek, potem 600 rekordów danych. Parser musi pominąć pierwsze 2 wiersze, inaczej nagłówek będzie błędny.
- Kolumny (20): `id`, `split`, `question`, `effective_year`, `next_review`, `false_premise`, `num_hops`, `fact_type`, `source`, `answer_0` do `answer_9`, `note`.
- `id`: 0-599, unikalne 600/600. `answer_0` niepuste 600/600. `source` niepuste 600/600.

### Splity, gold, mianowniki

| Split | Rekordy | Gold publiczne |
|---|---:|---|
| DEV | 100/600 | tak, `answer_0` w tym samym arkuszu |
| TEST | 500/600 | tak, `answer_0` w tym samym arkuszu |

- `fact_type`: never-changing 225/600, slow-changing 220/600, fast-changing 155/600.
- `false_premise`: TRUE 149/600, FALSE 451/600.
- `num_hops`: one-hop 463/600, multi-hop 137/600.
- Gold jest publiczne dla obu splitów, więc wynik na TEST z tego snapshotu mierzy też ekspozycję na publiczne dane, nie tylko umiejętność. Do uczciwego porównania research-first lepszy jest DEV 100 jako zestaw roboczy i jawne nazwanie TEST publicznym, albo świeży snapshot z datą pobrania tuż przed pomiarem.

### URL pobrania legalnego (użyte)

- Arkusz, eksport CSV: https://docs.google.com/spreadsheets/d/1_8mi-yuK30mvoDJu1KQXD6ODem7MKMcIgVAwDSzJkjM/export?format=csv
- Licencja repo: https://raw.githubusercontent.com/freshllms/freshqa/7d2d3683991916f3633e480548a6aa5c9a62e3db/LICENSE

## 3. Pliki pobrane - rozmiary, rekordy, sha256

Katalog: `ready-set-raw/` obok tego pliku. 9/9 plików, wyłącznie dane i licencje, 0 plików kodu.

| Plik | Bajty | Rekordy | sha256 |
|---|---:|---:|---|
| `averitec/train.json` | 10184813 | 3068 | `ae5eda7c42ddf1695ef185a7ba1bc716928f5adf57103e4f78aae5f9afe00f9c` |
| `averitec/dev.json` | 1785475 | 500 | `499793726b4a5406780928a3d9dedc48d6dd53de778f22437d129cacdb08e300` |
| `averitec/test_hf_chenxwh.json` | 903270 | 2215 | `c62af19526ebc00fdca21ea857282f061326a247ac265c93d55ab6765defbe49` |
| `averitec/filtered_parallel_src.json` | 147279 | 83 | `08451a55786fe60796688c55428f3a965766d0045cf7ba32d31c67a004b38bd3` |
| `averitec/filtered_parallel_tgt.json` | 143270 | 83 | `b9f7380ecf5beafd821b2bb3c98bdcc2c0b54e9bd50fffb89aaa100519c1a002` |
| `averitec/misinfo_list.txt` | 28159 | 1562 linie | `599c27ef6396e16bb21392840efb3e9fe6f6b9b906e542693482281090283729` |
| `averitec/LICENSE-CC-BY-NC-4.0.txt` | 19347 | tekst licencji CC | `41003d4a74749c0220e33dd415042164b5a1093ed401f36277234f772d22d3d0` |
| `freshqa/freshqa_2026-04-21.csv` | 202939 | 600 danych / 603 wiersze CSV | `3769244f66bb2666fe5160c8cc235339b7c54c61fc88d360995aa91d4c904789` |
| `freshqa/LICENSE-Apache-2.0.txt` | 11358 | tekst licencji repo | `cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30` |

## 4. Granice i ryzyka dla artykułu

1. Kontaminacja: gold AVeriTeC train/dev i FreshQA DEV/TEST jest publiczne. Wynik modelu na tych splitach nie dowodzi braku memorowania.
2. Ślepy test AVeriTeC (2215) nie nadaje się do lokalnego scoringu bez golda organizatorów. Nadaje się do generowania predykcji, nie do raportowania accuracy z tego pobrania.
3. FreshQA starzeje się z założenia. Snapshot 2026-04-21 pobrany 2026-12-31 wymaga daty wersji w każdej tabeli i osobnego traktowania 155/600 fast-changing.
4. Licencje różnią się: AVeriTeC CC BY-NC 4.0 blokuje użycie komercyjne, FreshQA ma Apache-2.0 w repo przy granicy PARTIAL co do arkusza. Nie mieszać obu w jeden "otwarty zestaw" bez tabeli licencji.
5. Język i domena: oba zbiory są angielskie. Wynik nie przenosi się automatycznie na polskie twierdzenia.
6. Nie sprawdzono: knowledge store AVeriTeC, FEVER 8 blind test z Google Drive, starszych wersji FreshQA (lista w README sięga 2024-02-26), ani zgodności train/dev HF z train/dev repo autorów bajt w bajt. Pobrano wersje z repo autorów jako pierwotne.
