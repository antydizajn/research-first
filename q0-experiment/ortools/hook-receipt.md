# Hook receipt: research_first_interceptor.py

Read-only extraction on 2026-12-31. Nothing was changed at the source,
no tests were run there, and no manuscript was touched. Running the tests
was deliberately avoided: it could write cache or state at the source, which
would break the read-only scope. Internal paths are withheld in this receipt, as are the name of one
internal memory-recall tool and the names of an internal plan file
and an internal research note. The other tool names and test method
names below are published deliberately, because they define what the
hook counts as a diagnostic or source step. The test section below therefore records
what the test file defines, not a pass result.

## Source files

Hook:

- Path: withheld (internal)
- Size: 6469 bytes, 195 lines
- SHA-256: `181377697edc006bbf10f2e5335fa59d62c2fffe1a07701510a8e0a69c901462`
- File birth: 2026-09-30 12:10:08 CEST
- Last modification: 2026-10-27 13:34:10 CET

Tests:

- Path: withheld (internal)
- Size: 3324 bytes, 93 lines
- SHA-256: `a358173afbe4b7193bbd3c3f56335980762e5b9806f7345ed2610ee1ab3eff93`
- File birth and last modification: 2026-10-27 13:34:10 CET

A pattern scan of both files for `api key`, `token`, `secret`, `password`,
`passwd`, `credential`, `bearer` and `authorization` returned no hits.
No secret values are reproduced in this receipt.

## The 2/12 measurement receipt

The measurement is recorded in the hook docstring, lines 6-14, verbatim
(original spelling, without Polish diacritics, kept as written):

```text
Zmierzone 2026-09-30 na E01 (najnowsza wersja Pythona), n=12 na wariant,
ten sam model, ten sam dysk:

    A-baseline    zrodlo jako PIERWSZE narzedzie  2/12 = 0.167
    B-expertise   to samo                             2/12 = 0.167

Siedmiu z dwunastu nie dotarlo do zrodla w ogole, dwiom nie uzylo zadnego
narzedzia. Roznicy miedzy wariantem bez skilla a wariantem ze skillem: zero.
Regula w prompcie i skill nie ruszaja zachowania. To zmierzone.
```

Translation: measured 2026-09-30 on E01 (the newest Python version),
n=12 per variant, same model, same disk. In both variants, A-baseline and
B-expertise, a source was the FIRST tool in 2 of 12 runs (0.167). Seven of
twelve never reached a source at all; two used no tool at all (the Polish
sentence is grammatically broken in the original, "dwiom" as written).
The difference between the variant without the skill and the variant with
the skill: zero. The docstring concludes that a rule in the prompt and a
skill do not move behaviour.

The same receipt is embedded in the injected template, lines 71-73:

```text
Pomiar z 2026-09-30, 12 powtorzen tego samego pytania, ten sam model:
zrodlo jako PIERWSZE narzedzie 2/12. Roznica miedzy wariantem bez
skilla a wariantem ze skillem: zero.
```

That is: measurement of 2026-09-30, 12 repetitions of the same question,
same model, source as the FIRST tool 2/12, difference between the
no-skill and skill variants zero.

### Definition of the metric

- Unit: one run of the same question, 12 repetitions per variant.
- Variants: A-baseline (without the skill) and B-expertise (with the
  skill), same model, same disk, task E01 about the newest Python version.
- Metric: whether a source tool was the first tool used in the run.
- Result: 2/12 = 0.167 in each variant; between-variant difference zero.

### What the receipt does not contain

This is a docstring receipt, not raw data. The file names no model, no
exact question text, no per-run table and no scoring rubric beyond
"source as first tool". It also does not say whether "seven of twelve
never reached a source" is per variant or pooled across variants, nor
whether the two runs with no tool are a subset of those seven. Any claim
in the article should therefore be worded as "the hook docstring records
2/12 in both variants on 2026-09-30", not as an independently verified
benchmark result.

## Hook definition

From the docstring (lines 2, 16-39) and the code:

- It is a `pre_llm_call` hook. It does not inject an instruction and does
  not classify the task with a regex. It counts from the session log:
  1. whether the agent has already used a diagnostic tool in this session,
  2. whether it has not yet used any source,
  3. if both hold and it has not reported this yet, it injects a fact.
- Fail-open: an error in the script must not block Hermes. One NOTICE per
  session, to avoid spamming the context.
- Diagnostic (probe) tools, line 57: `terminal`, `execute_code`,
  `read_file`, `write_file`, `patch`.
- Source tools, lines 50-56: `web_search`, `web_extract`,
  `hyperspace_search`, `skill_view`, `skills_list`,
  an internal memory-recall tool (name withheld),
  `session_search`, `tool_search`, `tool_describe`, `browser_exec`.
  The injected template lists the first six of these.
- Session tools are read from an internal session store (path withheld)
  in read-only mode, last 40 tool calls of the session (lines 125-139).
- Notification state lives in an internal state file (path withheld),
  TTL 1800 seconds, at most 2000 sessions (lines 46-48).
- If a source tool was already used, or no probe tool was used, or the
  session was already notified, or there is no session id, the hook
  returns `{}` and injects nothing (lines 152-177).

ArXiv addendum, dated 2026-10-27 in the docstring (lines 33-39): the
template gained two lines with resolved facts about the arXiv instruments
(skill path, API URL, `id_list` roundtrip contract, RSS fallback), sourced
from an internal research note (name withheld) (16/16 verified IDs; 2
catches of citations from memory without roundtrip). Trigger, cadence and
fail-open unchanged, per the docstring. The template text itself is at
lines 59-74 and includes the 2/12 receipt quoted above.

## Tests

`test_research_first_interceptor.py` defines 5 test methods in class
`TestResearchFirstInterceptor`. Its docstring (lines 1-8) describes 4
assertions from an internal plan file (name withheld);
the file in fact contains one additional method beyond those four.

- `test_a_no_session_id_returns_empty` (line 43): payload without
  `session_id` returns exit code 0 and `{}`.
- `test_d_garbage_stdin_fail_open` (line 48): malformed stdin returns
  exit code 0 and `{}` (fail-open).
- `test_b_injects_arxiv_facts_once_per_session` (line 53): a session whose
  tools are `["terminal"]` (probe, no source) gets a `context` containing
  `ARXIV`, `id_list` and `research/arxiv`; the second call for the same
  session returns `{}` (once per session, assertion c).
- `test_b2_src_tool_first_no_injection` (line 72): a session with
  `["web_search", "terminal"]` gets no injection, `{}`.
- `test_session_tools_error_fail_open` (line 83): if reading session tools
  raises, the hook still returns exit code 0 and `{}`.

The tests mock the state path with a temporary directory and mock
`_session_tools`, so they exercise the decision logic, not the live
database. No test-run result is recorded in either file, and none was
produced during this extraction. Test existence is documented here; test
pass status is not claimed.

## Dates, in one place

- 2026-09-29: the regex-classification mistake referenced in the docstring
  (the word KONTYN), lines 22-24.
- 2026-09-30: the 2/12 measurement; also the hook file birth date
  (12:10:08 CEST).
- 2026-10-27: arXiv addendum to the template; hook last modified
  13:34:10 CET; test file created and last modified at the same time.
- 2026-12-31: this read-only extraction.
