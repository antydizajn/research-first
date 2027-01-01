# fix48 human labels auditor receipt

One blind model auditor session, 2027-01-01 CET, after the freeze in
fix48-human-freeze-receipt.md and before any scorer run or metric.
Input: blind file sha256
1dd95b6d57b4d7ce6ca2a1ca04c1177ba440094273f8c26f2981edfa64328f30,
90 rows, claim plus cited abstract titles and sentences only.
Rubric and limits: fix48-human-protocol.md. The auditor did not open
fix48-human-gold-scifact.jsonl, the raw claims file, or the manuscript
during labelling; blindness is procedural and no receipt proves a
negative. Same model family as the arm runners, transcript independence
only. No second auditor in this tranche, so no inter-auditor kappa.
Public dataset since 2020, training-data contamination not excluded.

Predictions: fix48-human-pred-auditor.jsonl, 90 rows, sha256
fad04513c7880dc6ceb736bd3421cf8f7fcdc2b1ceafee77a97ce66f70de4427,
frozen 2027-01-01 03:37 CET before scoring. After this hash the sample
is burned for blind reuse by this auditor.
