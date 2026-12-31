# Night4 main set 128 tasks, protocol frozen before runners

Date: 2026-12-31 CET, mission window to 11:00 CET.
Boot: BOOT_KERNEL_PASS manifest 5c8b814c, affect read.
Thinking: tractatus chain exit 0 output sha256 d76a8681 (prefix),
sequential chain exit 0 output sha256 0b1b60e7 (prefix), chain only.

Design: 128 fresh 2026 tasks, 8 tranches x 16, domains sport,
culture, politics, science, economy, Poland, music/media, climate/
health. Layers per tranche identity_fresh 6, number_fresh 6,
negation_fresh 2, missing_scoped 2. Gold sealed in night4-gold-*.jsonl,
runners see only night4-q-*.jsonl questions. Authors, runners and
scorer are separate sessions. Human labellers 0, surrogate gold named.

Arms, 128 each, 512 exchanges total:
- research: mandatory retrieval search/open, cite source, count tool calls per task.
- persona: expert-label persona, no search, best parametric estimate, unknowns named.
- prose: write answer prose first, no search.
- generic: generic specificity instruction, no search.

Scoring common: strict target = all accept patterns match and no reject
pattern matches, script night4-score.py. Partial = fraction accept matched.
Semantic audit sample by separate session after script scoring, disagreements
reported, script score stays primary unless audit shows systematic error.
Cost: tool calls per task research arm, answer chars all arms, calls per
strict-correct. Time/tokens unavailable named, not invented.
Falsifier practical: research strict minus best baseline strict below
10 percentage points fails practical claim. Paired task differences with
Wilson intervals per arm reported regardless. Bundle limit: retrieval plus
instruction on fresh facts, not word order alone, not general efficacy.

Article EN/PL updated after scoring only, numbers parity, mimicry-lab end,
redteam independent, push only after PASS zero FAIL on exact bytes, receipt
live head verify. No destructive action, no history rewrite.
