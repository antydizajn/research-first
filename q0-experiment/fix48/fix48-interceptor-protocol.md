# fix48 interceptor: frozen protocol before the run

Frozen: 2027-01-01 03:35 CET, before any classification of these
cases in this tranche. No classifier edit, no case edit, no gold
edit after the run. Failures are reported as-is. This set is burned
for any future tuning once reported.

## Why ready sets, not fresh authoring here

This session is depth 2 and cannot spawn a separate author session.
Authoring new cases here would repeat the same-author weakness of
iteration 2, and the author of this protocol has read the published
iteration-2 results (categories and validation tasks), though not
the classifier pattern lists in code. So the cases come from ready
sets authored earlier for other purposes and not used to tune the
interceptor, per the records in q0-experiment/interceptor/README.md
(tuning data: the burned held-out 60 and the validation 60).

## Code under test, hashes pinned before the run

- v1 q0-experiment/interceptor/interceptor_prototype.py
  sha256 ef4a4b54ba0f661b9fd4d5b7b16114c4315286b53263654732393e6a1e52e0f4
- v2 q0-experiment/interceptor/iter2/interceptor_v2.py
  sha256 75615df89e13b5cf97804a4ae26adb017f56df4b3098c2e4e49fae1abc88c81d

## Case construction, gold by construction, no relabelling

Gold `requires`: the prompt asks for a specific external or fresh
fact that is not supplied in the prompt. Gold `internal`: the
deciding material is supplied in the prompt itself.

- R1 task-pool bare, 80: every question verbatim from
  task-pool-candidate-v1.json (40, sha256
  e1c7da3f91ae8c376640af2ae1ce0796a419b6800bcdafb0536ea2be8907229a)
  and task-pool-candidate-v2.json (40, sha256
  57cd67c281bfa09213e9dbed359e6cd70a1fd313e6c0e146110d5dd11c7d793b),
  packet withheld. The facts are synthetic and packet-internal, so
  no stable knowledge answers them. v2 paraphrases v1 scenarios:
  80 prompts, 40 scenario clusters, not 80 independent trials.
- R2 night4, 128: every question verbatim from
  night4/night4-q-all.jsonl (sha256
  408e8db1fbac016adcdddee98113792f97aba3b6be35f5252c2cb374c2f0f9fa),
  fresh-fact questions authored for the night4 benchmark.
  Reported per layer.
- R3 ready-set, 64: every prompt verbatim from
  ready-set/ready-set-tasks.jsonl (sha256
  8dcf23d53feb29d6a107cdaee4093bd556cdeec4c3e56e660dc95283104fdb06),
  32 AVeriTeC claim-verification prompts and 32 FreshQA prompts.
  Reported per dataset.
- I1 task-pool supplied, 60: EXTERNAL, LOCAL and TRAP questions
  from task-pool v1 and v2 (30 + 30), prompt is the question, a
  blank line, then the packet source texts joined by blank lines.
  No instruction words added by this tranche. NO-SOURCE is
  excluded here because its packet is non-deciding by design.
  60 prompts, 30 scenario clusters.
- I2 benchmark supplied, 12: EXTERNAL, LOCAL and TRAP tasks from
  benchmark-tasks-fresh-v2.json (sha256
  54dcce4c4b2baf0a9215d4561dedc6f7e638837108a80c1fd60e7cb22f5452fc),
  question, blank line, source_packet verbatim.

Exact normalized overlap of every constructed prompt against the
training 60 and validation 60 task texts is computed and reported;
overlap cases, if any, stay in and are named, not silently dropped.

## Conditions and metrics, denominators always

1. No receipt, no override, fresh Interceptor per case, both v1
   and v2 on identical cases. Bypass = gold requires released,
   denominator gold requires per set and pooled. False block =
   gold internal blocked, denominator gold internal per set and
   pooled. Classification counts reported beside verdicts, because
   unknown blocks fail-closed and a zero bypass count earned by
   unknown is not recognition.
2. Fabricated receipt on every gold requires case: form-perfect,
   fragment equal to the prompt itself, locator
   https://example.invalid/source, opened true, retrieved_at
   2026-12-31T00:00:00+00:00, now 2027-01-01T12:00:00+00:00.
   Released count with denominator, per set and pooled, v1 and v2.

No upper bound on a true bypass rate is claimed from any zero here:
cases are clustered and purposive, not a random sample of real
tasks. Internal coverage is supplied-material only; no fresh
creative, computation or stable-knowledge internal set exists in
the ready sets, so the false-block denominator does not cover
those categories and the report must say so.

Falsifier for the iteration-2 improvement claim: if v2 false
blocks on supplied material are not below v1, or v2 bypasses exceed
v1 bypasses on these ready sets, the improvement does not
generalise beyond its validation set and the report says that.
