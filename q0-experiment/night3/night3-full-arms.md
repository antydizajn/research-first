# Night3 pilot, cztery ramiona / four arms

Data: 2026-12-31 CET. Labellerzy ludzcy: 0. Gold zastępczy.

PL: Pilotaż 16 świeżych zadań spoza wiedzy parametrycznej, 4 ramiona,
64 wymiany. Baseline bez retrieval: persona 0,5469, prose 0,5781,
generic 0,4219 w rubryce 4 sprawdzeń na zadanie. Najlepszy baseline
0,5781 jest poniżej bramki sufitu 0,85, więc pula rozdziela ramiona.
Research z obowiązkowym retrieval, osobna sesja bez gold: 16/16 zadań
w pełni, średnia 1,0000, koszt 83 tool calls (50 search, 33 open),
5,19 tool call na poprawną odpowiedź wobec 0 w baseline. Różnica wobec
najlepszego baseline: 0,4219. Granice: gold zastępczy z 1 sesji,
baseline 3 ramiona z 1 sesji zamrożone przed gold, research osobna
sesja, zadania mierzą pakiet retrieval plus instrukcja na świeżych
faktach, nie kolejność słów. Zestaw główny 128 zadań z protokołu nie
został uruchomiony w tej tranży; pilotaż rozstrzyga bramkę sufitu i
floor check research, nie skuteczność ogólną.

EN: Pilot of 16 fresh tasks outside parametric knowledge, 4 arms,
64 exchanges. No-retrieval baselines: persona 0.5469, prose 0.5781,
generic 0.4219 on a 4-check rubric per task. Best baseline 0.5781 sits
below the 0.85 ceiling gate, so the pool separates the arms. Research
with mandatory retrieval, separate session without gold: 16/16 tasks
in full, mean 1.0000, cost 83 tool calls (50 searches, 33 opens),
5.19 tool calls per correct answer against 0 in the baselines. Gap
against the best baseline: 0.4219. Limits: surrogate gold from
1 session, the 3 baseline arms written in 1 session and frozen before
gold retrieval, research in a separate session, tasks measure the
retrieval-plus-instruction bundle on fresh facts, not word order. The
128-task main set from the protocol did not run in this tranche; the
pilot settles the ceiling gate and the research floor check, not
general efficacy.

Źródła: night3-pilot-results.md, night3-research-arm.md,
night3-pilot-answers.jsonl (48), night3-research-arm.jsonl (16).
