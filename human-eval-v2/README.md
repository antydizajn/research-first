# Human eval v2: blind rating survey, ready sets

Live: https://research-first-human-eval-v2-antydizajns-projects.vercel.app/

Polish version: [README.pl.md](README.pl.md)

64 records, 16 per arm (research, persona, prose, generic), 8 AVeriTeC
and 8 FreshQA per arm, disjoint task sets across arms, seed 20261232.
Answers come from the ready-set run of 2026-12-31 on AVeriTeC dev and
FreshQA DEV snapshot 2026-04-21. The rater sees question and answer
first, judged correct, borderline or wrong; gold and source reveal only
after that judgement locks, then gold is judged true yes, no or unknown.
No arm name, task id or dataset shown. Order is shuffled per rater code.
URLs are stripped from answers. Ratings are append-only in a private
server-side store under v2 prefixes. Each record needs at least 2
independent raters by design; export reports coverage and pairwise
Cohen kappa.

Limits: blindness is partial, style can leak the arm, a determined
rater could search the public repository by question text, two codes
cannot be proven to be two people, gold can be harvested under a
throwaway code, there is no rate limit, and FreshQA gold is dated
2026-04-21 so fast-changing answers may be newer than gold. Human
labels collected: 0 apart from excluded test ratings. The arm and gold
maps live only in deployment environment variables, never in this
repository. Export: GET /api/export with header x-export-key, JSON or
format=csv, 401 without the key.

Attribution: AVeriTeC claims by Schlichtkrull, Guo and Vlachos 2023, CC BY-NC 4.0, non-commercial use with attribution. FreshQA questions by Vu et al. 2023, repository licence Apache-2.0, data-sheet boundary named in the article sources file.
