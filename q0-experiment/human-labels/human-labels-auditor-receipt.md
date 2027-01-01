# Auditor receipt, human-label calibration, 2026-12-31

Four blind auditor sessions, same model family as the arm runners, Muse
Spark, transcript independence only. No session identifiers or model
version strings were recorded by the runtime handoffs, so independence is
asserted by the coordinator record, not proved by a receipt. Each auditor
was instructed to read only its blind file, forbidden to open other files
in the folder, the gold, the raw datasets, the article or the internet,
and to write one prediction per id. AVeriTeC auditors knew the record
count 124 and the four label names, not the 31-per-class quota.
HaluEval auditors knew the record count 160 and the yes/no definition,
not the 80/80 quota. Presentation order was file order, identical for
both auditors of a dataset. Blindness was procedural: sealed gold sat in
the same directory with the same permissions, and the seed and quotas
were in the protocol, so a determined auditor could have reconstructed
the gold. No evidence in the handoffs shows any auditor did.

Hashes sha256:
- blind AVeriTeC 26ced6700be59291791b1ae3dee6b8386a03e1464f4bc3018239236f8bb02274
- blind HaluEval ca15b65d48a8ab092bd59cc9dfaf15e08137b932985e253b942ac539711d5e7b
- sealed gold cf16ed05fd32bed27dc48988a243c3bbe7e1caa356dbfdfd5ac523d0b5221741
- pred A1 8a9992dfc9e9184513f6efe0280261eb8c57618fb93856f8698fe748bcf48c03
- pred A2 118ceddeb111aea4f7b4af4ee4d9f9cb9318742b50d1b120038404e938879676
- pred H1 96d9e2bd36425857d203ddf1c57fe3780695a34924ac4203d7626112c78ab694
- pred H2 3616e44d6f269edb03a4178d37485edde3a0a5000452c445e1c593d652a93e33

After publication of the gold file this sample is burned for blind reuse.

Prompt AVeriTeC, verbatim substance: read only the blind file, 124
records id/claim/evidence, forbidden to open other files in the folder,
gold, raw, article or internet; predict one label exactly Supported /
Refuted / Conflicting Evidence/Cherrypicking / Not Enough Evidence from
claim and evidence; write 124 JSONL rows id/pred; verify line count and
unique ids; report only count and distribution.
Prompt HaluEval, verbatim substance: read only the blind file, 160
records id/user_query/chatgpt_response, same prohibitions; predict
hallucination yes/no, yes when the response contains unverifiable,
non-factual or irrelevant content; write 160 JSONL rows; verify; report
only count and distribution.
