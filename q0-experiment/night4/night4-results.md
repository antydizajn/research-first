# Night4 main set results / Wyniki zestawu głównego

PL: Zestaw główny 128 świeżych zadań 2026 świeżych z 2026 roku,
4 ramiona po 128, razem 512 wymian. Strict target według wspólnego
scorera regex: research z obowiązkowym retrieval 111/128 (0,8672,
Wilson 95% 0,7976-0,9154), persona 40/128 (0,3125), prose 37/128
(0,2891), generic 42/128 (0,3281). Najlepszy baseline generic,
różnica sparowana research minus generic 53,91 punktu procentowego,
research tylko 76 zadań, generic tylko 7. Koszt research 275 tool
calls, 2,48 na odpowiedź strict, baseline 0 zapisanych wywołań retrieval z definicji ramienia. Rerun research 48, persona 48, generic 16, prose 0. Model Muse Spark, rodzina 3 porównań bez korekty, liczba fragmentów wzorca niezapisana. Warstwy research:
identity 47/48, number 41/48, negation 11/16, missing 12/16.
Falsyfikator praktyczny 10 pp bez progu kosztu: przeszedł dla pakietu retrieval plus
instrukcja na świeżych faktach. Granice: gold zastępczy autorów
tranż, labellerzy ludzcy 0, jedna rodzina modelu, scorer regex,
część gold ze snippetów primary po odpowiedziach limitu zapytań, błąd składania pytań
naprawiony rerunem skażonych zakresów, czas i tokeny niezmierzone.
To nie dowodzi samej kolejności słów ani skuteczności ogólnej.

EN: Main set of 128 fresh 2026 tasks,
4 arms of 128, 512 exchanges in total. Strict target by the common
regex scorer: research with mandatory retrieval 111/128 (0.8672,
Wilson 95% 0.7976-0.9154), persona 40/128 (0.3125), prose 37/128
(0.2891), generic 42/128 (0.3281). Best baseline generic, paired
research minus generic difference 53.91 percentage points, research
only 76 tasks, generic only 7. Research cost 275 tool calls, 2.48
per strict answer, baselines 0 recorded retrieval calls by arm definition. Rerun research 48, persona 48, generic 16, prose 0. Model Muse Spark, family of 3 comparisons without correction, reference excerpt count not recorded. Research layers: identity 47/48,
number 41/48, negation 11/16, missing 12/16. Practical falsifier
10 pp with no cost threshold: cleared for the retrieval-plus-instruction bundle on fresh
facts. Limits: surrogate gold from tranche authors, 0 human
labellers, one model family, regex scorer, part of gold from
primary snippets after rate-limit responses, a question-assembly error
repaired by rerunning contaminated ranges, time and tokens
unmeasured. This does not prove word order alone or general efficacy.

Hashes: q-all 408e8db1fbac016adcdddee98113792f97aba3b6be35f5252c2cb374c2f0f9fa,
gold-all 53700e09c213ef2cdcf5c36c9a2a5528edef45c4423ea3319ef9fe6f2e388ace.
