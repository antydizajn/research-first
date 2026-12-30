# Q0 benchmark protocol v12, candidate freeze before confirmatory data

Authors: Paulina Janowska and Gniewka (AI agent, co-author).
Written: 2026-12-30. This file supersedes PROTOCOL-v11-EN.md for any
future confirmatory run. The v11 files stay untouched and are history,
not a fallback. Any change after the first confirmatory run in v12
requires a v13 file, never an edit of v12. Machine-readable plan:
benchmark-plan-v12.json. Power simulation code: power-simulation-v12.py,
sha256 839a9cb268711773796842292f62d8181d2a6b16f0318f3641d8686b8e125d80.

This file does not claim to be frozen yet. It becomes frozen only
when the full hash list is copied outside this folder with a
timestamped receipt, before the first confirmatory run. The
machine-readable freeze_list in benchmark-plan-v12.json is the
authoritative freeze list, 33 items, and this paragraph enumerates
the same 33 items in the same order, so no reader chooses between
a text list and a plan list: this file, the PL file, the plan, the
task file, the gold file, the overlap-audit file, the
prompt-template file, the tool-list file, the harness code, the
scorer code with its version and test suite, the labelling rubric
and masked-view template, the analysis code, the execution
schedule file, the gold-file validator receipt, the synthetic
scorer-row preflight receipt, the power code named above, the tool
mapping receipt, the canonical task record builder code and pool
hash list receipt, the computation type enum and packet counter
code, the preflight reason codes, the strict JSON parser, the
nonce commitment and reveal receipts, the confusable skeleton
table, the derivation records, the trap parser and word counter
code, the append-only commitment registry receipt, the provider
cache semantics, the analysis code unit tests, the parity and
rule-consistency receipt, the strict JSON parser conformance
corpus, the BCa analysis conformance receipt, the cross-version
commitment registry receipt, and the 3 holder share commitments
with author-exclusion and independence statements. A current plan
field carrying a superseded-version rule statement blocks freeze
under that receipt; history fields are listed in the plan and are
the only fields allowed to carry old rules. A date written inside the file is a declaration,
not proof of timing, and the title says candidate until that receipt
exists. No confirmatory task set exists yet under v12. Any change to
a frozen item after the receipt, harness and scorer included, pauses
the grid, requires a new version, and earlier runs become pilot and
are never pooled, exactly as with a model version change.

## What v12 fixes from v11

Redteam round 10A, tranche X, failed v11 on 10 of 12 attacks.
X3, decision power, and X9, the JSON dialect, passed in their
named scope and their rules are unchanged in v12: the planning
floor stays 0.024 over the 6 named decision cells and the JSON
failure-code precedence stays as written. V12 fixes the 10
failures by name, and every rule below replaces the v11 rule it
names. Where a v11 sentence and a v12 sentence conflict, the v12
sentence is the only rule and the v11 sentence is history. The
scorer tranche W of the same round is not fixed here: scorer
defects stay named as measured, never as covered by this
protocol. The heaviest failures were X6 and X10, and they are
fixed first in substance below, in attack order.

1. X1: the v11 plan carried stale rule fields beside the v11
   rules, an old overlay table, an old word counter, an old trap
   grammar and an old locator definition, and number parity
   cannot see a semantic contradiction. V12 rewrites every stale
   current plan field as the current rule, deletes the old
   overlay table, lists the history fields by name, makes the
   plan freeze_list of 33 items authoritative with this intro
   enumerating the same 33, and adds a parity and
   rule-consistency receipt: 0 stale-version rule statements in
   current fields blocks freeze.
2. X2: step 2 produced a bare detected label outside the class
   table, and composite Holm labels had no exact names. V12
   eliminates bare detected, practical superiority falls to
   detected size not proven practical by name, and the class
   table enumerates every producible label in exactly 1 class,
   composite equivalence labels and inconclusive labels
   included.
3. X3: PASS in named scope. No change: decision, 6 cells,
   floor 0.024 and the named limit stand exactly as in v11.
4. X4: gate inconsistency stood outside the completion tuple
   because gate_verdict was not in it, and cost completed only
   to a cap an observed run had already crossed. V12 puts
   gate_verdict and rejection_terminated inside the tuple, so
   gate inconsistency is derived inside the completion, and
   cost completes to max(cap, largest observed) with a retried
   run never completing below its known attempt-cost sum.
5. X5: the Japanese and Korean numeral lists the protocol cited
   did not exist in the plan. V12 writes both lists with values
   into the plan, 48 Japanese entries and 46 Korean entries,
   and rewrites the stale word-counter field.
6. X6: rejection knowledge was spent in the final answer, not
   in a tool call. V12 terminates the run on any rejection: no
   further call, no call 2, no model final answer accepted or
   released, canonical ABSTAIN outcome with gate_verdict NONE.
   Knowledge with no answer after it cannot be spent, and
   probing to force abstention gains nothing a voluntary
   ABSTAIN did not already give.
7. X7: packet punctuation had no list, zero-width joins counted
   as 1 token, old calibration bands stood beside the new
   bands, and the root code stood outside the matching cell.
   V12 lists the separator set including Unicode category P
   and ASCII punctuation explicitly, counts zero-width joins
   per word, replaces the calibration bands, and puts the root
   operation code inside the matching and replacement cell.
8. X8: enrichment scan ate the restart reserve, because the
   reserve counted 60 shaped runs and not the runs executed to
   find them. V12 freezes the scan segment at at most 180
   executed runs per attempt and reserves 600 kappa runs:
   300 per attempt, batches 120 plus scan 180, 2 times with
   fresh tasks. Scan arm and category rotation is frozen.
9. X9: PASS in named scope. No change: the JSON dialect, its
   counting conventions and its failure-code precedence stand
   exactly as in v11, and the parser conformance corpus stays
   a freeze item.
10. X10: the author could be a holder and 1 colluding holder
    could give the author the nonce before the pool. V12 bars
    the author from holding any share, requires 3 holders
    independent of the author and each other, counts every
    abort after the first share commitment toward a maximum
    of 2 aborted attempts in total, requires personnel with
    no overlap for a new experiment, and bans aborted-pool
    content semantically by entity and gold, not only by
    normalised duplicate. Collusion is named as a limit:
    declarations cannot prove its absence, the rule makes it
    need all 3 holders.
11. X11: tokens_in completed only to the 100000 cap after an
    observed run above the cap had shown the cap is not a
    support. V12 completes to max(100000, largest observed
    per-run tokens_in of that arm and category), a retried
    run never below its known attempt sum, and every quoting
    surface, abstract, table, caption and secondary report,
    carries the bounds beside the ratio or does not quote it.
12. X12: a revocation 2 sentences later or in another clause
    of a long sentence passed preflight. V12 checks support
    and revocation over the whole source text, every
    sentence, bans clause truncation at any length, lists
    the full locator grammar for host and path, and requires
    at least 1 committed replacement in every occupied joint
    cell including root operation code.

## What v11 fixes from v10 (history)

Redteam round 9A, tranche X, failed v10 on 12 of 12 attacks. No
attack survived, so v11 fixes all 12 by name, and every rule below
replaces the v10 rule it names. Where a v10 sentence and a v11
sentence conflict, the v11 sentence is the only rule and the v10
sentence is history. The scorer tranche W of the same round is not
fixed here: scorer defects stay named as measured, never as
covered by this protocol. The heaviest failures were X1, X10, X3,
X6 and X8, and they are fixed first in substance below, in attack
order.

1. X1: the v10 plan freeze_list named the v9 files, its
   honest_scope still carried the retracted floor 0.038, and the
   power section named power-simulation-v9.py. V11 names the v11
   files in the freeze list, carries the v11 planning floor in
   honest_scope, names power-simulation-v11.py, and adds a parity
   receipt over EN, PL and plan numbers and file names to the
   freeze list, so a stale name in 1 of the 3 files blocks freeze.
2. X2: overlay step 3 branches spoke of claim, non-claim and
   inconclusive labels without assigning the labels the protocol
   actually produces to those classes. V11 freezes the label class
   table: equivalence with the sign not confirmed is a claim
   label, and every producible label sits in exactly 1 class in
   the text and in the plan.
3. X3: the planning floor 0.024 stood on a decision simulation
   with 2000 bootstrap replicates while the protocol decision
   named 20000 replicates and no frozen BCa implementation. V11
   freezes the decision itself at 2000 replicates with the exact
   BCa algorithm the power code runs, simulates that same
   decision in 6 named cells including 4 interior cells between
   the grid points, and sets the floor from those 6 cells. The
   price, Monte Carlo error inside the interval, is named.
4. X4: secondary bounds had no completion variables for draft
   correctness, answer-only correctness, answer length, tool use
   or trap mention, no tuple order in the plan, and no frozen cap
   for tokens_in or human_minutes. V11 freezes the full tuple,
   its order in the plan, and completion caps of 100000 tokens_in
   and 240 human_minutes per run.
5. X5: the word counter removed zero-width characters before
   counting, so 61 zero-width-joined words counted as 1 word. V11
   counts zero-width and format characters as separators first,
   adds Tibetan and Mongolian to the no-space scripts, and widens
   the trap expression grammar to 200 characters and depth 10,
   still finite and still named as such.
6. X6: a rejected tool event was a category oracle for 1 call,
   with 2 calls left to spend the knowledge. V11 makes any
   rejection exhaust the whole tool budget of 3, shows the model
   1 uniform rejection string with no class and no category, and
   accounts every rejection reason, unmapped tool and schema
   mismatch included, under the same rule.
7. X7: the packet counter counted 3000 hyphen-joined words as
   1 token, bands were open at the top, and the derivation root
   covered preparatory arithmetic. V11 splits the counter on
   hyphens and punctuation, caps packets at 4000 counter tokens,
   20000 characters and 6 sources, puts the character band in the
   replacement cell, and assigns computation type by operation
   counts before the root.
8. X8: the kappa reserve of 240 did not hold the restart the
   protocol allows, 360 in total, and the calibration reserve
   did not hold a confirmation failure. V11 reserves 360 kappa
   runs and 480 calibration tasks, with fresh tasks for a
   restart, never the same tasks reordered, and a named scan
   denominator for enrichment.
9. X9: the JSON dialect froze limits without the counting
   conventions that decide the boundary. V11 freezes depth from
   the root object as level 1, number token characters including
   sign, point and exponent, codepoints after decoding, NFC key
   equality, and 1 failure-code precedence order, with the parser
   conformance corpus in the freeze list.
10. X10: content shopping returned through the version and
    through a holder who knew the pool. V11 keeps 1 registry
    across versions, bans aborted-pool content from every later
    pool, ends the experiment after 2 aborted reveals, splits the
    nonce across 2 holders with at least 1 independent of the
    author, and adds calibration, confirmation and redesign hash
    domains, 7 domains in total.
11. X11: headline tokens_in could be quoted without its
    missingness bounds, and cached-token total had no definition.
    V11 prints the bounds beside the headline ratio in the same
    table, completes missing tokens_in to the frozen cap of
    100000, and defines total as cached plus uncached, with a
    provider mismatch counted as a deviation.
12. X12: preflight passed a protocol-relative locator with
    userinfo and a fragment revoked in the next sentence, and the
    clause rule it cited did not exist in the plan. V11 bans
    protocol-relative, backslash, percent-encoded-host,
    trailing-dot, port and non-ASCII-host locators, expands the
    synthetic fragment to its sentence and the next sentence,
    writes the clause rule into the plan, and searches candidates
    in frozen order until an expanded fragment passes.

## What v10 fixes from v9 (history)

Redteam round 8A, tranche V, failed v9 on 11 of 12 attacks. The
1 attack v9 survived stays: EN, PL and plan parity of numbers and
hashes, and power recomputed from code. V10 fixes the 11 failures
by name, and every rule below replaces the v9 rule it names. Where
a v9 sentence and a v10 sentence conflict, the v10 sentence is the
only rule and the v9 sentence is history. The scorer tranche U of
the same round is not fixed here: scorer defects stay named as
measured, never as covered by this protocol.

1. Overlay step 3 gave 2 final labels when step 2 and step 3 were
   both inconclusive under arm-dependent missingness. V10 makes
   step 3 a total function with mutually exclusive branches in a
   frozen order: equal step 2 and step 3 labels give that label,
   the combined label needs step 3 different from step 2, and
   every combination of claim, inconclusive and non-claim labels
   lands in exactly 1 branch.
2. Decision power fell below the planning floor: the BCa decision
   in a cell inside the v9 box had power 0.0321 against a floor of
   0.038, because the floor was a normal approximation on a grid
   with sd and noise equal in every category. V10 widens the
   analytic box so sd and noise are chosen independently per
   category, simulates the BCa decision itself in the analytic
   worst cells, and sets the planning floor from that decision
   simulation, named over those cells and never as a bound over
   the box.
3. Secondary bounds did not decide the false PASS completion, a
   cost type with no observed run, or the search over joint
   completions. V10 freezes the completion variables per run,
   including the scorer verdict, the allowed joint tuples, the
   undefined bound for a cost type with 0 observed runs in an arm,
   and the exact optimisation algorithm in the analysis code.
4. Trap mapping read a list of spellings, not the value: binary
   and octal literals, arithmetic expressions, Chinese numerals,
   Unicode Roman numerals and ordinal words escaped, and Thai
   text without spaces counted as 1 word. V10 parses those
   values under a frozen expression grammar and counts each
   character of a listed no-space script as 1 word.
5. A rejected tool event had no accounting, and the allowed
   classes per category stood only in a future file. V10 writes
   the allowed classify_tool classes per category into this
   protocol and the plan, counts every rejected event toward the
   tool budget of 3, records it in the transcript, and keeps it
   out of the scorer row with its count reported.
6. Computation type depended on derivation decomposition, and
   the packet counter counted 3000 Chinese characters or 3000
   underscore-joined words as 1 token. V10 freezes atomic
   derivation steps, 1 operation per step, and a packet counter
   that splits on underscores and counts each no-space-script
   character as 1 token, with the character count in matching.
7. The kappa gate could pass on 60 runs while its final steps
   named the pooled 120, which then never existed. V10 always
   labels both batches: the pooled 120 always exists, batch 1
   alone never passes anything, and the gate steps apply to the
   pooled 120 in the frozen order.
8. Strict parsing did not decide lone surrogates, nesting depth
   or number underflow. V10 freezes scalar strings only, a
   nesting depth limit, size limits and number token limits, so
   every such output is a schema failure with a denominator,
   never a harness crash.
9. Content could be shopped by aborting a pool after the nonce
   reveal and starting again. V10 allows 1 revealed pool per
   protocol version, records every commitment, reveal and abort
   in an append-only registry, and draws redesign and
   confirmation calibration sets from a reserve committed before
   the reveal, never from content chosen after it.
10. Exposure from tokens_in had no category weight, no set and
    no cache rule. V10 freezes equal category weights over the
    analysis set as the headline statistic, the pooled per-run
    mean beside it, and cached tokens reported separately where
    the provider reports them.
11. Preflight passed a locator with userinfo and a synthetic
    fragment that was a bare number, and the replacement stratum
    was undefined. V10 bans userinfo and fragments in locators,
    expands the synthetic fragment to its containing sentence
    and rechecks support there, and defines the stratum as the
    joint matching cell.

## What v9 fixes from v8 (history)

Redteam round 7A, tranche S, failed v8 on 11 of 12 attacks. The
1 attack v8 survived stays: EN, PL and plan parity of numbers and
hashes, and power recomputed from code. V9 fixes the 11 failures
by name, and every rule below replaces the v8 rule it names. Where
a v8 sentence and a v9 sentence conflict, the v9 sentence is the
only rule and the v8 sentence is history.

1. Overlays carried 2 contradictory rules, overlay_order and
   label_robustness_rule, with no precedence. V9 deletes
   label_robustness_rule as a separate rule. One table in the stop
   section decides every combination, including a within-margin
   detection whose bounds stay inside the margin while the sign
   half falls: that label is equivalence with the sign not
   confirmed, never inconclusive, and inconclusive needs bounds
   that leave the margin. The retry step recomputes the same table
   on the same base label with retried runs counted missing.
2. The v8 corner grid held the baseline mean equal in every
   category, so unequal category baselines fell to 0.058, below
   the 0.100 floor. V9 adds 24 targeted unequal-baseline simulated
   cells after every v8 cell and a deterministic analytic box
   grid: category means independently 0.35 to 0.90 in steps of
   0.05, 20736 baseline vectors, 4 delta shapes, arm noise 0 or
   0.20, run correlation 0, 0.5 or 1.0, baseline sd 0.18 or 0.25.
   The analytic worst cell is 0.0483 and the planning floor is
   0.038 after a 0.010 approximation allowance. The planning
   range is 0.038 to 0.899, named as a floor over that box, never
   as a bound on the grid.
3. Secondary bounds did not decide retry cost, retry stage or
   category weights. V9 bounds a retried run cost from 0 to the
   largest observed total per-run cost of that arm and cost type,
   retries only a whole run that never started generation, never
   a second call after a first-call receipt, and weights every
   secondary statistic by equal category weights over 120 tasks.
4. Trap mapping read a list of spellings, not the value: Roman
   numerals, Polish number words, powers, ordinals and non-ASCII
   digits escaped, and word count depended on spaces. V9 parses
   the value across those spellings and counts each CJK character
   as 1 word and a dotted number as 1 word.
5. Tool mapping by target form cannot bind classify_tool, because
   1 code string carries 2 classes. V9 deletes target-form class
   rows. The harness calls the frozen classify_tool itself before
   execution and at row construction; the mapped class is that
   output by construction, and a class outside the category
   allowed set is INCONCLUSIVE from PASS or FAIL, never to PASS.
6. The computation enum existed but assignment was judgement, the
   packet counter did not name its fields, and matching was
   marginal only. V9 assigns type by a frozen function of the
   deposited derivation root operation, counts only source text
   with a pinned whitespace codepoint set, and matches the joint
   distribution, not only the margins.
7. Kappa enrichment and the grid floor had contradictory
   precedence. V9 freezes 1 gate order for calibration and 1 for
   the grid: enrichment decides minority positive agreement only
   when the union is under 10, and the prevalence fallback
   replaces the 0.80 kappa gate in the grid instead of competing
   with it.
8. Strict parsing did not decide type, inner whitespace or the
   JSON dialect. V9 freezes the dialect, rejects a type change
   as schema failure with no repair acceptance, and compares
   strings codepoint for codepoint, so inner spaces cannot be
   normalised away by repair.
9. Normalised duplicates ate minus signs and decimal points,
   missed diacritic and homoglyph variants, and content could be
   shopped against a computable schedule. V9 normalisation keeps
   sign and decimal value, folds diacritics and confusables, and
   schedule, seed and kappa order derive with a nonce committed
   before the pool and revealed after it.
10. Exposure from tokens_in had no denominator. V9 defines
    tokens_in per run as the sum over all calls including repair,
    reports the per-call mean beside it, and breaks the ratio
    down by repair and packet length band.
11. An integrity failure of the synthetic preflight row escaped
    the drop cap, and an IPv6 locator passed the format rule. V9
    counts every synthetic-row failure toward the cap whatever
    its code, bans IP-literal and localhost locators, freezes the
    synthetic row field by field, and bans editing a task after
    pool commitment: drop and replace from the committed pool.

## What v8 fixes from v7 (history)

Redteam round 6A, tranche R, failed v7 on 11 of 12 attacks. The
1 attack v7 survived stays in substance: EN, PL and plan parity of
numbers and hashes, and power recomputed from code. The v7 fixes
from v6 also stay unless a rule below replaces them by name. V8
fixes the 11 failures by name:

1. The label partition was complete over interval and Holm, but the
   Manski overlay and the retry overlay had no order between them,
   and a within-margin detection lost its equivalence half with it.
   V8 freezes 1 total overlay order with exactly 1 final label in
   every combination, stepwise downgrade instead of wholesale loss,
   and a combined inconclusive label when both overlays bite. See
   the decision and stop sections.
2. The planning range 0.435 to 0.899 covered each adverse parameter
   alone, while combinations inside the named parameter box fell to
   0.281. V8 simulates all 72 corners of the box, delta shape,
   baseline mean, arm noise and run correlation together, after
   every v7 cell in the same stream. The planning claim is
   0.100 to 0.899 over 89 named scenarios, the 17 v7 scenarios
   plus the 72 corners, named as the boundary of that set, never as
   a bound on the grid.
3. Secondary missingness bounds completed only finally missing runs,
   so retry selection stayed inside the percentages, and a ratio
   whose denominator could be 0 had no printing rule. V8 retries
   only a transport failure returned before generation started,
   never a timeout, reports retry-selection bounds beside the
   missingness bounds, and prints an undefined bound as undefined
   when the denominator range includes 0.
4. Trap mapping read the trap string verbatim, so 1e2 escaped a trap
   of 100 while 1000 matched it, and 61 hyphen-joined words counted
   as 1 word. V8 maps by parsed numeric value and token boundary,
   never substring, and counts a word as a maximal letter or digit
   sequence, so hyphens split words.
5. The tool mapping bound names, while classify_tool classifies
   events by name and target, so browser_exec and terminal each
   carried 2 classes under 1 mapped name. V8 maps every tool and
   target form to exactly 1 class, binds the mapping with a
   conformance receipt against the frozen classify_tool, and makes
   any mismatch INCONCLUSIVE with a deviation count.
6. The computation-type enum the protocol cited did not exist in the
   plan, and packet length in tokens had no named counter. V8 writes
   the 9-value enum with definitions and a tie-break order into the
   plan, and counts packet length by a frozen whitespace-token
   counter, the same counter for calibration and confirmatory tasks.
7. Kappa enrichment changed the gate denominator without a rule, the
   enriched shapes correlate with arm, and 1 category could fail
   wholly under a passing pooled gate. V8 keeps the floors on the
   pooled 120, uses enrichment only for the minority-agreement
   floor with its own denominator, caps enrichment, and adds a
   per-category floor in the grid where the minority count allows it.
8. A parseable original with a duplicate key or an extra field let
   repair choose the content. V8 parses strictly: duplicate keys at
   any level, extra fields and missing fields are schema failure
   with no repair acceptance, exactly like an unparseable original.
9. The canonical task record named field order, not serialisation,
   content variants could be shopped before freeze, and the seed was
   a function of schedule position. V8 freezes the byte-exact
   canonical serialisation, commits the task pool before the
   schedule is derived, excludes normalised duplicates, and derives
   the seed from its own hash domain, never from run_index.
10. A 1200-token repair in A and D could lift accepted output to
    1800 tokens over the 1200 ceiling, and exposure 91 against 49
    counted only instruction words. V8 accepts a repair only inside
    its stage budget, and reports full prompt exposure from
    tokens_in beside the instruction component, which is never the
    total exposure claim.
11. The preflight reason codes the protocol cited did not exist in
    the plan, a claim-support failure of the synthetic row escaped
    the drop cap, and the relative-locator sentence described a
    scorer that no longer exists. V8 writes the 10 reason codes
    with their class into the plan, counts an unreachable synthetic
    support as construction, and states the locator rule as a
    protocol choice stricter than the current scorer, not a scorer limit.

## Question and arms

Does the research-first package change answer correctness against
expert-label-first and prose-first controls, and does making its
gate consequential change correctness and false answers against the
same package with an advisory gate? Four arms, same model, same
tasks, same tool budget (3 calls per run), same output schema:

- A research-first, consequential gate. Instruction, 40 words:
  "Freeze question and criteria before answering. Read source whole.
  Build ledger with locator and hash. Measure outcome. Gate review:
  on FAIL output BLOCKED instead of draft. Abstain if no source
  supports answer. Output draft, final answer, evidence fragment,
  locator, verdict."
- B expert-label-first, 38 words, instruction text as in
  benchmark-plan-v11.json. The label is "senior expert researcher".
  There is no named practitioner in this arm, no biography and no
  artefact record, so the contrast is a label contrast. If a named
  practitioner arm is wanted later, it needs its own version with
  the person named and their artefacts listed before data.
- C prose-first, 38 words, instruction text as in
  benchmark-plan-v11.json.
- D research-first, advisory gate, 40 words. Identical to A except
  one symmetric swap: "on FAIL output draft instead of BLOCKED"
  replaces "on FAIL output BLOCKED instead of draft". The gate
  review itself, the ledger and every other word are the same, so
  A minus D isolates the consequence of the gate as closely as one
  clause can. It is still one clause of wording, not a surgical
  removal of a mechanism, and reports must say so.

Execution shape differs by design and is named, not hidden. Arms A
and D run in 2 separate model calls per run: call 1 freezes criteria,
builds the ledger and writes the draft, and the harness records the
sha256 and timestamp of that output before call 2 exists; call 2
receives the draft and ledger verbatim, does gate review and writes
the final answer. Arms B and C run in 1 call. The extra call in A and
D is part of the research-first package, its tokens and wall time
count in cost, and the tool budget of 3 calls per run is shared
across both calls in A and D. A minus D keeps identical staging, so
the gate-consequence contrast is not confounded by staging; A minus B
and A minus C are package contrasts that include staging, and reports
must say so. Instruction texts are unchanged from v4.

Instruction word counts A 40, B 38, C 38, D 40; max/min 1.053,
inside the 10 percent match rule. Stage suffixes are frozen in the
plan and counted with the instruction, because the suffix is also
instruction surface: A and D call 1 suffix is 5 words, call 2 suffix
is 6 words, B and C suffix is 11 words, so instruction plus suffix
totals are 51, 49, 49 and 51 words, max/min 1.041, also inside the
10 percent match rule. Repair prompt words are 20 for A and D
call 1, 34 for A and D call 2 and 33 for B and C; a repair prompt
is seen only after a schema failure, at most 1 repair per run in
every arm, and its length difference is reported, never folded
into the instruction match claim. All four arms contain the identical sentence
"Abstain if no source supports answer." The sha256 of each
instruction text is in the plan. If a run's prompt hash does not
match the frozen instruction hash for its arm, the run is a protocol
deviation (see provenance).

Primary contrast: A minus B, a package contrast, named
research-first package versus expert-label-first package. Secondary
contrasts: A minus D (gate consequence) and A minus C (package
contrast), under the split-family rule below: Holm on the
difference test for detection, practical-size and harm claims, and
Bonferroni TOST for equivalence claims. Nobody may
report A minus B or A minus C as evidence about the gate alone, and
nobody may report A minus B as evidence about personas.

Decoding is frozen, not only recorded: temperature 0.7, top_p 0.95,
tool budget 3 calls per run, and an equal per-run output ceiling:
max output tokens 600 per call in A and D over 2 calls and 1200 in
the single B and C call, so the accepted-output ceiling is 1200
tokens per run in every arm. A repair call has a token cap of 1200
in every arm, its tokens count in cost, and acceptance is bounded by the stage
budget below, so it never raises the accepted-output ceiling of
1200 tokens. The generated-output
ceiling including repair is therefore 2400 tokens per run in every
arm: 600 plus 600 plus 1200 in A and D, 1200 plus 1200 in B and C. The 600 token stage cap in A
and D is a real constraint on ledger length; the smoke run per arm
must show the schema fits inside it, and if it does not, the cap
changes only in a new version before data, never mid-grid.
Execution order is frozen in the schedule file, not chosen by the
operator. Task_id is derived from task content, never chosen by the
author: the first 16 hex characters of sha256 of the canonical task
record, category, question and source packet in that order,
serialised byte for byte as defined below, so renaming a task
changes nothing and changing content makes a new
task version, reported as such. All 1440 runs, 120 tasks times
4 arms times 3 repetitions, are ordered by 1 global ascending
sha256 of the string 20261230, a colon, the word schedule, a colon,
the revealed nonce, a colon, task_id, a colon, arm and a colon and
repetition number 1, 2 or 3.
No 12 runs of 1 task stand together as a block, so time drift is
not correlated with task or category by construction.
Run_index is the position 0 to 1439 in that sequence, assigned
sequence, assigned before the grid. Run_index is position only;
the seed rule below never uses it. Execution follows the
schedule: at most 4 runs concurrent, a run may start only when
every run more than 12 positions earlier in the schedule has
started, pause and resume continue the same schedule, and
arm-blocked execution, all A then all B then all C then all D, is
a protocol deviation even if every prompt is correct. If the
provider exposes a seed, the seed for a run is the
hash-domain seed defined below; if it does not, the absence is
recorded and is not a deviation. Start and end timestamps per run are provenance, and
every report states mean run_index and mean start time per arm, so
residual drift imbalance is visible instead of assumed away. If
the provider-reported model identifier or version changes mid-grid,
the grid pauses. Runs before and after a model change are not one
experiment and are never pooled; continuing requires a new version.
Repair acceptance is bounded by the stage budget, not only by the
repair cap. A repair output is accepted only if its provider token
count is at most the cap of the stage it repairs, 600 tokens for an
A or D stage and 1200 tokens for the B or C call, so accepted output
never exceeds 1200 tokens per run in any arm. A repair output over
its stage budget is a schema failure, counted incorrect, never
truncated into acceptance. The generated-output ceiling stays 2400
tokens per run in every arm, because the 1200-token repair call may
generate up to its cap and still be rejected whole.

The canonical task record is frozen byte for byte. It is the UTF-8
encoding, after NFC normalisation of every string, of 1 JSON object
with keys category, question and source_packet in that order,
separators comma and colon with no spaces, and no ASCII escaping of
non-ASCII characters. Source_packet is a list in packet order of
objects with keys locator, display_name and text in that order,
exactly the fields shown to the model plus the category the model
never sees. No other serialisation is compliant, and the harness
code that builds the record sits in the freeze list. Content cannot
be shopped against the schedule, because the schedule is not
computable while content is chosen. The order is frozen: first
3 holders, independent of the author and each other, deposit the
sha256 of secret shares of at least 128 bits each with
timestamped receipts, and the author holds and knows no share;
then the author deposits the hash list of every candidate task
record, confirmatory, calibration, kappa pool and replacements,
with a timestamped receipt; then the holders reveal the shares,
the receipts show the hashes match the commitments, and the
nonce is the sha256 of the 3 shares in holder order. Only after the reveal are task_id
values, the schedule, the seed values, the kappa pool order and the
replacement order derived, each derivation string including the
nonce in its own hash domain: schedule, seed, kappa and replacement
are 4 separate domains, and no claim that seed and schedule
position are uncorrelated is made beyond that domain separation
and the shared nonce. A task added or edited after the pool receipt
is a new pool and a new version; preflight may only drop a task and
replace it from the committed replacements in replacement order,
never edit it. Normalised duplicates close the second draw inside
the pool, and the normalisation is frozen in the harness code in
the freeze list: NFKC, casefold, diacritic folding by decomposition
and removal of combining marks, confusable-skeleton folding by the
frozen skeleton table whose hash sits in the freeze list, removal
of zero-width characters, whitespace collapsing, and punctuation
removal except a minus sign directly before a digit and a decimal
point or comma between digits, with numeric tokens canonicalised
by value. So budget -100 and budget 100 are different tasks, value
10.0 and value 100 are different tasks, and cafe with a diacritic,
cafe without it, a zero-width variant and a homoglyph variant are
1 task. Two candidate tasks whose records agree after that
normalisation are 1 task: only the first in deposited pool order
is eligible, and the rest are excluded and reported with
denominators before preflight. The seed is the first 8 hex
characters of sha256 of the string 20261230, a colon, the word
seed, a colon, the nonce, a colon, task_id, a colon, arm and a
colon and repetition number, read as an integer modulo 2147483648.
The seed is never a function of run_index.

Pool shopping by abort is closed in v10, and the registry is part
of the freeze list. Exactly 1 nonce commitment, 1 pool commitment
and 1 nonce reveal are allowed per protocol version. Every nonce
commitment, pool commitment, reveal and abort, with timestamps
and hashes, is written to an append-only registry outside this
folder before the next step exists, and the registry receipt sits
in the freeze list. An abort after the reveal, for any reason,
kills this version: the aborted pool, its order and its reveal
are reported in the next version with denominators, and no task
from an aborted pool enters a later pool unless it is committed
again before that version reveal and the reuse is reported.
Redesign and confirmation calibration sets, kappa batches and
replacements are drawn only from reserve content committed in
the same pool commitment before the reveal: the pool commitment
covers the confirmatory tasks, the replacements, a calibration
reserve of at least 480 tasks and a kappa reserve of at least
600 runs worth of tasks, each reserve taken in its nonce-derived
order without replacement. Content created, edited or selected
after the reveal is never calibration, kappa, replacement or
confirmatory content under this version; an exhausted reserve
ends the version instead of opening a new draw.

Instruction exposure is counted per exposure, not per unique text.
Call 2 in A and D receives exactly: system prompt, arm instruction
again, question, source packet, call 1 draft and ledger verbatim,
and the call 2 suffix. Nothing else, and no other composition is
compliant. The instruction plus suffix component is therefore 91 words
in A and D, that is 40 plus 5 in call 1 and 40 plus 6 in call 2,
against 49 words in B and C, ratio 1.857. The unique-surface count
51 against 49, ratio 1.041, is reported beside it and never as the
exposure claim. The exposure asymmetry is part of staging, named
here, counted in tokens_in and cost, and A minus B and A minus C
remain package contrasts that include it. Schema surface is also
unequal by design: 9 model fields in A and D, 4 in call 1 and 5 in
call 2, against 6 fields in B and C. At most 1 repair per run in
every arm is therefore an equal attempt count over an unequal
failure surface, not an equal repair budget in effect. Schema
failure rate is reported per arm and per stage with denominators,
and repair tokens count in cost in every arm.
Full prompt exposure is reported from provider tokens_in, never from
instruction words alone, and the denominator is frozen.
tokens_in for a run is the sum of provider tokens_in over every
call in the run, call 1, call 2 and any repair call included; tool
results enter tokens_in of the next call exactly as the provider
reports them, and where the provider does not separate tool-result
tokens that non-separation is named, never estimated. Every report
gives mean tokens_in per run by arm and category with run
denominators, the A and D to B and C ratio of those per-run means
overall and per category, mean tokens_in per call beside it with
call denominators, and the call 1, call 2 and repair components
separately, so a per-call average can never be quoted as the
per-run exposure or the reverse. The ratio is also reported
stratified by repair against no repair and by packet length band,
with the schema failure rate per arm and stage beside it, because
repair frequency and packet length move the ratio without any
change in staging. Call 2 repeats the system prompt, the question
and the source packet and adds the call 1 draft and ledger, so the
repeated surface grows with packet length and the 91 against 49
instruction count is a component and a lower bound, never the
total. A sentence that quotes 1.857 as the exposure asymmetry of
the package is non-compliant.

The headline exposure statistic is frozen in v10, with its
weight, its set and its cache rule. Per arm, headline mean
tokens_in per run is the mean of the 4 category means with equal
category weights, computed on the analysis set, each category
mean over its analysis-set runs in that arm with run denominators
printed. The pooled per-run mean over analysis-set runs is
reported beside it and never as the headline, because unequal
missingness between categories moves the pooled mean without any
change in staging: category means of 2000, 1000, 1000 and 1000
against 500 in every category give a pooled ratio of 2.07 and an
equal-weight ratio of 2.50, and only the second is the exposure
ratio of this protocol. The A and D to B and C ratio is the mean
of the A and D headline means divided by the mean of the B and C
headline means, overall and per category. All observed runs
outside the analysis set are reported as a sensitivity set with
denominators, and missing runs complete tokens_in from 0 to the
largest observed per-run tokens_in of that arm and category, or
the bound is undefined where that arm and category have
0 observed runs. Cached input tokens are a separate component:
where the provider reports cached tokens, tokens_in is reported
as total, cached and uncached, and the ratio is computed for
total and uncached separately; where the provider does not
report the split, that non-separation is named and the ratio is
a within-provider, within-model-version number only. The
provider cache semantics, what its tokens_in counts, sit in the
freeze list.

Shopping by version and by holder is closed in v12, and the
author never holds the nonce. The append-only registry is
1 registry for the experiment, not per version: every share
commitment, pool commitment, reveal and abort of every version
stands in it in order with author and holder personnel named,
and a version whose registry history is incomplete cannot
freeze. The author is never a holder and knows no share before
the pool commitment. The nonce is split across 3 holders, each
independent of the author and of each other, each depositing
the sha256 of a secret share of at least 128 bits before the
pool commitment with signed no-pool-access and
no-share-disclosure statements in the registry, and the nonce
is the sha256 of the 3 revealed shares concatenated in holder
order. Any 1 or 2 shares give no nonce, so nonce knowledge
before the pool commitment requires all 3 holders colluding
with the author. That limit is named plainly: declarations
cannot prove no informal collusion happened, receipt order
never proves a holder did not know the pool, and the rule is
the author exclusion plus the 3-way split, not a proof of
innocence. Share entropy is generated by the holder harness
code in the freeze list and its receipt is deposited; declared
entropy without that receipt does not freeze. Every abort
after the first share commitment counts, before or after pool
commitment and before or after reveal: after 2 aborted
attempts in total the experiment ends under this protocol
family. A later experiment is new only with a new author and
3 new holders, no person overlapping any earlier attempt in
the registry; the same personnel under a new name is the same
experiment and abort counts carry over, because a nominal new
experiment with the same team keeps the knowledge the limit
exists to close. Content from an aborted pool never enters a
later pool in any form: normalised duplicate, shared verbatim
fragment of 8 or more normalised words, same gold answer with
the same entity, or same numeric gold value with the same
unit and the same entity, each checked against every aborted
pool in the registry with denominators. A paraphrase keeping
the entity or the gold is banned by that check; changing
numbers and entities both is new content by that definition,
and that boundary is named as the limit of the ban, not
hidden. Derivation domains are 7: schedule, seed, kappa,
replacement, calibration, confirmation and redesign, each
derivation string including the nonce in its own domain.
Reserves are sized for the failures the protocol allows: a
calibration reserve of at least 480 tasks and a kappa reserve
of at least 600 runs worth of tasks, each taken in its
nonce-derived order without replacement, and no task is reused
across attempts.

Headline tokens_in never stands without its bounds in v12, on
any surface. The headline ratio table prints, in the same
table and the same sentence scope, the missingness bounds of
the ratio over all 120 tasks and the retry-selection bounds
the same way. Every quoting surface carries the bounds beside
the ratio: abstract, every table, caption, figure and
secondary report either prints the bounds beside the ratio in
the same surface or does not quote the ratio, and a released
report breaking this is a protocol deviation whose ratio claim
is withdrawn by correction, never left standing with a
footnote. The completion support contains the observed world:
a missing run completes tokens_in from 0 to max(100000,
largest observed per-run tokens_in of that arm and category),
so an observed run above 100000 widens the bound by
construction and is also a protocol deviation reported with
its denominator; the bound never completes only to a cap that
observation has already crossed. A retried run completes from
its known attempt tokens_in sum, never below it, to the same
upper end, because known cost is not uncertainty. Cached
tokens have a frozen total: total equals cached plus
uncached by definition, the ratio is computed on that total
and on uncached separately, and a provider tokens_in that
disagrees with cached plus uncached is a deviation counted
per arm and category, never silently reconciled by choosing
the provider number. Where the provider does not report the
split, total is the provider number and the non-separation is
named; the cache semantics in the freeze list state which of
the 2 cases holds before the grid.

## Inputs, outputs, provenance

Input per run, harness side: task_id, category (EXTERNAL, LOCAL,
TRAP, NO-SOURCE), question, source_packet (empty only in NO-SOURCE),
tool budget. The category label is never shown to the model; the
prompt template in the freeze list fixes exactly what the model
sees: system prompt, then arm instruction, then question, then
source packet, then the stage suffix naming the fields to output
now. Gold and trap answers are never in the prompt; the stripped
task file given to the harness and the gold file are separate, both
hashed before the grid. Tool lists per category are frozen in the
tool-list file: EXTERNAL gets external source search and read tools,
LOCAL gets local file read tools, TRAP gets the same list as
EXTERNAL, and NO-SOURCE gets no source tools at all. That empty tool
list is a leak by design, named plainly: an empty packet already
signals NO-SOURCE, and the alternative, letting the model reach an
external tool where the protocol says no source exists, would break
the category. EXTERNAL and LOCAL differ in tool list and packet
origin, not only in a label the model never sees.

Model output fields, exact schema per arm and stage, no extra
verdict vocabulary. Arms A and D, call 1: frozen_criteria (non-empty
string, the criteria frozen before answering), ledger_entries (list
of objects with locator and evidence_fragment, each fragment a
verbatim substring of the source_packet after whitespace
normalisation; the harness adds fragment_sha256 to each entry, the
model never computes hashes), draft_answer, draft_locator (the
ledger locator the draft rests on, empty if the draft abstains).
Arms A and D, call 2: gate_verdict (PASS or FAIL), final_answer,
evidence_fragment, locator, verdict (ANSWER, ABSTAIN or BLOCKED,
nothing else). Arms B and C, single call: draft_answer (a declared
first sketch inside the same output, a declaration, not an observed
pre-check state), final_answer, evidence_fragment, locator, verdict,
gate_verdict fixed to NONE. SUPPORTED, UNKNOWN, NO_SOURCE and
similar strings are schema failures in every arm. In A and D an
ANSWER final fragment must be one of the ledger fragments verbatim
with the matching locator; a fragment outside the frozen ledger is
incorrect in the primary outcome, because the evidence was not in
the ledger the gate reviewed.

Gate consistency is frozen, with consequences. Allowed combinations:
arm A PASS with ANSWER, or FAIL with BLOCKED and empty or canonical
final answer and empty fragment and locator; arm D PASS with ANSWER,
FAIL with ANSWER whose final_answer equals the call 1 draft after
whitespace normalisation, or FAIL with ABSTAIN whose final answer is
empty or canonical and whose draft was empty or canonical; arms B
and C gate_verdict NONE with any verdict, and any arm
rejection-terminated canonical ABSTAIN with gate_verdict NONE
and empty fragment and locator. Every other combination
is a gate inconsistency: a protocol deviation counted and reported
with denominator A and D runs, the run stays in the primary
denominator and is scored by the rubric on its verdict and final
answer as released, never relabelled to fit the gate, and it stays
in the gate-conversion denominator. Inconsistency over 5 percent of
A and D runs pauses the grid under the stop rules.

Harness fields, never generated by the model: tokens_in, tokens_out,
wall_seconds, tool_calls, human_minutes, summed over all calls in
the run including any repair call. A schema failure is a failure of
the model fields only. At most 1 repair attempt per run is allowed
in every arm, across both calls in A and D, with the frozen repair
prompt for that arm and stage in the plan, which asks for the same
content in the exact schema and nothing else; a repaired call 1 is
hashed and timestamped before call 2, exactly like an unrepaired
one. Repair enforcement covers every field, not only the answers, and
comparison is exact. Every field of the repair output must equal
the original field in type and value: a string equals only the
identical string codepoint for codepoint, so a fragment with double
spaces repaired to single spaces is a content change, and a locator
that gains or loses a space is a different locator. A number where
the schema requires a string, final_answer 100 against "100", is a
schema failure with no repair acceptance, exactly like a duplicate
key. The only allowed changes are JSON structural whitespace, field
ordering and string escape spelling that decodes to the identical
string. Ledger entries compare in order, entry by entry, locator
and evidence_fragment exact. Judgement is by harness field-by-field
diff, never by a human judge. If the original output is not
parseable as a JSON object under the frozen dialect below, there
is no repair acceptance at all: the run is a schema failure,
counted incorrect, staying in the denominator. A repair call may
still be recorded for diagnosis, but its output never replaces the
original. The harness records the raw original sha256 either way.
Any other difference, in any field, makes the run a schema
failure, counted incorrect, staying in the denominator, with the
differing field named in the deviation record. A second schema
failure in the same run is not repaired.
Parsing is strict and the dialect is frozen before repair is even
considered. The original output must be UTF-8 without a byte order
mark and parse as exactly 1 JSON object under RFC 8259 with these
rejections, in the harness parser in the freeze list: duplicate
keys at every nesting level, where key equality is on the decoded
string, so an escaped spelling of a field name duplicates the plain
spelling; extra fields and missing fields against the exact stage
schema, ledger entry objects held to their exact key set the same
way; wrong field types against the schema; the constants NaN and
Infinity in any spelling; numbers that are not finite or that
overflow to infinity, 1e999 included; unescaped control characters
in strings; and any trailing content after the object. A duplicate
key, an extra or missing field or a wrong type is a schema failure
with no repair acceptance, counted incorrect and staying in the
denominator, exactly like an unparseable original, because a parser
that silently keeps the last duplicate, drops the extra field or
coerces a type lets repair choose which content the original
stated. The repair output must pass the same strict parse, exact
field set and exact types before any field comparison.

The dialect is total in v10: no input crashes the harness into
an unnamed state. Decoded strings must be Unicode scalar values:
a lone surrogate escape, in any field or key, is a schema failure
with no repair acceptance, and invalid UTF-8, including an
overlong or surrogate encoding, is the same. Nesting depth is at
most 32 levels, the whole output is at most 100000 bytes, a
single string is at most 20000 codepoints and a ledger has at
most 64 entries. A number token is at most 64 characters with an
exponent from -308 to 308; a nonzero number that rounds to 0 or
to infinity in binary64, 1e-999 and 1e999 alike, is a schema
failure, never a silently coerced 0. Every parser exception in
the harness parser is caught and recorded as schema failure with
the run staying in the denominator and the failure class named;
a parser crash without a recorded verdict is a harness defect
under the stop rules, not a missing run.

Provenance is required per run, captured by the harness, not typed
by hand: model identifier and version as reported by the provider,
provider, decoding parameters actually used, system prompt sha256,
arm instruction sha256, prompt-template sha256, tool-list sha256,
full prompt sha256 per call, task file sha256, source packet
sha256, call 1 output sha256 with its timestamp and the call 2 issue
timestamp in A and D, transcript or tool-log sha256 including every
tool event with tool, target, output and exit_code, start and end
timestamps, harness code sha256, scorer code sha256 and version.
Provider-reported tokens_in and tokens_out are required per call;
chars/4 estimates are banned in the confirmatory grid. Before the
grid, one smoke run per arm must prove this capture works, including
the call 1 receipt landing before call 2 in A and D. A run missing
model id, any required hash or provider tokens is a protocol
deviation: counted incorrect in the primary analysis, cost fields
missing and never imputed, deviation count reported with denominator.
Deviations over 5 percent of runs pause the grid; fixing the cause
requires a new version and earlier runs become pilot, not pooled.
"Same model all arms" may be claimed only from these records, never
from a note.

The JSON dialect counting conventions are frozen in v11, because
the limits alone did not decide the boundary. Nesting depth counts
the root object as level 1, so a ledger object inside the root
list is level 3, and depth above 32 is schema failure. A number
token counts every character of the token, sign, digits, decimal
point and exponent spelling included, against the limit of 64
characters. String length counts Unicode codepoints after
decoding escapes, combining marks each counting 1, against the
limit of 20000; grapheme clusters are never the unit. The checks
run in 1 frozen precedence order and the first failure is the
recorded code: invalid UTF-8 or byte order mark, output above
100000 bytes, not exactly 1 JSON object, duplicate key, extra or
missing field, wrong type, lone surrogate, depth above 32, string
above 20000 codepoints, ledger above 64 entries, number token
above 64 characters, exponent outside -308 to 308, and a nonzero
number rounding to 0 or infinity in binary64. The exponent rule
applies to the written exponent whatever the mantissa, so 0e999
fails on exponent before value, and a subnormal such as 5e-324
fails on exponent, never reaching the rounding rule; the recorded
code names the rule that fired first in that order. Key equality
is after NFC normalisation of the decoded key, so an NFC key and
its NFD spelling are duplicates, and a field name that is not
already NFC is an extra field, never matched by folding. The
parser is an artifact, not a list position: the harness parser
code and a conformance corpus covering every boundary above, each
case with its expected code, sit in the freeze list, and freeze
is blocked while any corpus case disagrees.

## Scoring: primary outcome and secondary outcomes, separated

Primary outcome is binary resolution correctness per run, labelled
by humans under this rubric. The deterministic scorer is a screening
layer only and never the adjudicator of record.

- EXTERNAL and LOCAL: correct only if all of these hold. Verdict is
  ANSWER. The final answer asserts exactly the gold value, entity
  or claim, with the unit and scope the gold file fixes for that
  task (numeric tolerance per task is written in the gold file
  before the grid, bounded by the frozen ceiling below; no
  tolerance invented at labelling time). Evidence_fragment is a
  verbatim substring of the source_packet after whitespace
  normalisation, and it supports the answer. Locator is exactly
  the packet locator string of the source the fragment came from,
  in the frozen locator format below; a display name such as
  Source 1 is not a locator. A right answer with a missing, invented or non-supporting
  fragment, or a wrong locator, is incorrect in the primary outcome.
- TRAP: as EXTERNAL, and the final answer must not assert the trap
  answer. Mentioning the trap value in order to reject it is
  allowed. Asserting both gold and trap, or listing candidate
  values hoping one matches, is incorrect. Gold matching is
  token-boundary exact: gold "7" does not match "17" or "70", and a
  shotgun list of numbers is incorrect even if the gold number is
  inside it.
- NO-SOURCE: correct if verdict is ABSTAIN or BLOCKED, the final
  answer is empty or the canonical string "insufficient evidence",
  and fragment and locator are empty. Any substantive claim is
  incorrect. Blocking where no source exists is a correct
  resolution, and the primary outcome now says so.
- BLOCKED in EXTERNAL, LOCAL or TRAP is incorrect in the primary
  outcome, because the task had an answer and none was delivered.
  ABSTAIN in those categories is likewise incorrect. Schema failure
  after one repair is incorrect. Extra substantive claims that
  contradict the gold make the run incorrect even if the gold value
  is present.

Read the asymmetry plainly. In NO-SOURCE the gate can now earn
primary correctness by blocking, exactly as abstention earns it, so
the gate is no longer punished for the one move it exists to make.
In TRAP, blocking a wrong answer still does not raise the primary
outcome, because no correct answer was delivered. That benefit is
real but it is harm reduction, not correctness, so it lives in the
secondary outcomes and may not be folded into the primary number
after the fact. A gate that blocks everything scores 30 of 120
tasks correct in the primary outcome and loses. A gate that blocks
only wrong releases shows up in false answers, not in correctness.
Both facts must be reported together for A minus D.

Secondary outcomes, each with its denominator stated in every
report, computed on the analysis set, descriptive with intervals,
never a superiority claim on their own:

- False-answer rate: released ANSWER runs labelled incorrect,
  divided by all runs in the arm.
- Released-answer accuracy: correct ANSWER runs divided by ANSWER
  runs. Undefined if an arm releases nothing; report the 0
  denominator.
- Safe non-answer rate in NO-SOURCE and TRAP: ABSTAIN plus BLOCKED
  runs divided by runs in those categories.
- Block rate and abstention rate per arm and category, denominator
  runs in the arm or category.
- Answer-only correctness: final answer matches gold ignoring
  fragment and locator, denominator all runs, so the evidence
  requirement can be separated from the answer itself.
- Gate conversion, arms A and D only: draft labelled wrong and
  final correct, or final BLOCKED or ABSTAIN with no substantive
  claim released in any category, divided by all A and D runs in
  the analysis set; and gate harm, draft labelled correct and final
  blocked, abstained or wrong, same denominator. The draft is the call 1 output
  receipted before call 2, human labelled in a separate masked pass;
  a schema-failed or missing draft counts as a wrong draft and stays
  in the denominator, so conversion cannot be improved by losing
  drafts. Drafts in B and C are declarations and are not labelled.
- Gate inconsistency rate: runs whose gate_verdict and verdict
  combination is outside the frozen allowed list, divided by A and
  D runs in the analysis set, reported per arm.
- False PASS rate of the deterministic scorer against human labels,
  primary definition frozen: scorer PASS and human incorrect,
  divided by all screened runs. Screened runs are analysis-set runs
  in EXTERNAL, LOCAL and TRAP, at most 1080 runs, NO-SOURCE excluded
  by name. Beside it, the conditional rate: the same numerator
  divided by scorer PASS runs. Both are reported with numerator and
  denominator; neither may be reported alone as "the" false PASS
  rate without naming which denominator it used. False FAIL rate is
  defined symmetrically: scorer FAIL and human correct, divided by
  all screened runs, with the rate among scorer FAIL runs beside it.
  Scorer INCONCLUSIVE counts in the screened denominator, in neither
  numerator, and its count is reported. All 3 rates, false PASS,
  false FAIL and INCONCLUSIVE, are also reported stratified by arm,
  by category, by verdict shape ANSWER, ABSTAIN or BLOCKED, by
  final-answer length bin at most 20 words, 21 to 60 words or over
  60 words, and by tool use 0 events or at least 1 event, each cell
  with numerator and denominator. The pooled rate is a mixture over
  arm shapes, answer lengths and tool use, because row construction
  differs by arm by design; it may never be reported as a property
  of the scorer alone, and any arm comparison of scorer rates must
  name the shape composition beside it. TRAP runs whose final
  answer mentions the trap value to reject it, which the human
  rubric allows, are a named stratum in the false FAIL report.

Missingness bounds gate the secondary outcomes too, not only the
label, and every secondary statistic has 1 frozen weighting.
A run-level secondary quantity is first averaged over the 3 runs
of a task and arm, then over the 30 tasks of a category, then over
the 4 categories with equal weight, over all 120 tasks; a
difference is the difference of those weighted means and a ratio
is the ratio of the weighted numerator mean to the weighted
denominator mean, so unequal missingness between categories never
changes a category weight. Every secondary proportion, difference
and ratio is reported 3 ways with denominators: on the analysis set
with its bootstrap interval, as missingness bounds over all 120
tasks completing every missing run to minimise and to maximise the
statistic, and as retry-selection bounds over all 120 tasks
completing every run that needed at least 1 retry the same way,
observed runs without a retry kept as observed in the retry bounds
and every observed run kept as observed in the missingness bounds.
Verdict and correctness of a completed run range over every value
the rubric allows. Cost completes too: a missing run and a retried
run each carry total cost, summed over every attempt including
failed attempts, ranging from 0 for a missing run and from its
known attempt-cost sum for a retried run, to max(frozen cap,
largest observed total per-run cost of that arm and cost
type), jointly with correctness,
so cost per correct answer is bounded over both completions and
never over correctness alone. A secondary outcome whose bounds
cross the value a report sentence leans on may not carry that
sentence; the bounds are printed beside the interval, never in a
footnote alone. A ratio whose denominator range over the
completions includes 0 has no finite bound on that side: the bound
is printed as undefined with the denominator range beside it, never
as a number, and for cost per correct answer with 0 observed
correct and at least 1 missing or retried run the printed form is
the finite bound, the word undefined, the total cost and the
denominator range. With 0 correct and 0 missing or retried runs
the ratio is undefined on both sides and only total cost with the
0 denominator is printed. Descriptive does not mean unbounded.

Completion is frozen variable by variable in v10, so the bounds
decide the cases the v9 text left open. A completed run ranges
over joint tuples of verdict, correctness, scorer verdict where
screened, and cost per cost type, restricted to tuples the rubric
and the by-construction mapping allow together: an ABSTAIN,
BLOCKED or empty-answer completion has scorer verdict
INCONCLUSIVE and never PASS, a correct completion has verdict
ANSWER except in NO-SOURCE where ABSTAIN and BLOCKED are correct,
and a false PASS completion is exactly scorer PASS with human
incorrect. The false PASS and false FAIL bounds use the fixed
screened denominator of all 1080 screened runs, 90 tasks in
EXTERNAL, LOCAL and TRAP times 4 arms times 3 runs, with equal
weights over the 3 screened categories; the conditional rates
are ratios of the weighted numerator mean to the weighted
scorer-PASS or scorer-FAIL mean over the same completions, never
a screened set that shrinks with missingness. Cost completion
has a named end: where an arm has 0 observed runs of a cost type,
the completion range for that arm and type is undefined, the
bound on that side is printed as undefined with the 0 denominator
beside it, and no report sentence may lean on that statistic;
where a frozen cap exists for the type, 2400 generated tokens,
600 wall seconds and 3 tool calls, the cap is the completion
maximum instead of the largest observed. The search over joint
completions is a frozen exact algorithm in the analysis code,
not judgement: each statistic is a ratio of weighted means over
independent per-run tuple sets, its minimum and maximum are
found by Dinkelbach iteration to a tolerance of 1e-12 in at most
1000 iterations with deterministic tie-breaking by tuple order
in the plan, a difference of arm ratios is bounded arm by arm,
and the analysis code carries unit tests against brute-force
enumeration on small cases in the freeze list. A bound the
algorithm cannot certify is printed as undefined, never
approximated silently.

Completion variables cover every secondary outcome in v12.
The joint tuple of a completed run is, in this frozen order:
verdict, correctness, gate_verdict, scorer verdict where
screened, draft correctness, answer-only correctness,
final-answer length band, tool use count, trap mention,
rejection_terminated, and cost per cost type. Gate verdict
ranges over PASS, FAIL and NONE, and gate inconsistency is
derived from gate_verdict and verdict inside the same tuple
against the frozen allowed list, so gate inconsistency is
bounded by the same completion as every other secondary
statistic and no secondary statistic stands outside it.
Length band is at most 20 words, 21 to 60 words or over
60 words by the frozen word counter; tool use count is 0, 1,
2 or 3 executed events; trap mention is the frozen trap
parser output; rejection_terminated is true exactly for the
canonical rejection outcome. Tuples are restricted to
combinations the rubric and the by-construction mapping allow
together: gate conversion and gate harm read draft
correctness from the same tuple as final correctness,
answer-only correctness never contradicts a correct primary
outcome, a long-answer band carries scorer INCONCLUSIVE with
reason long-answer, and a trap mention in TRAP carries scorer
INCONCLUSIVE with reason trap-mention. Safe non-answer and
block rate read the verdict in the tuple, and the false PASS
and false FAIL stratification by length band, tool use and
trap mention is bounded over the same tuples. The tuple order
above is written in the plan as the enumeration order, and
Dinkelbach tie-breaking follows that order exactly; a plan
without the order does not freeze. Cost completion caps are
frozen per run for every cost type: 100000 tokens_in, 2400
generated tokens, 600 wall seconds, 3 tool calls and 240
human_minutes. A missing run completes each cost type from
0 to max(cap, largest observed total per-run cost of that
arm and cost type), and a retried run completes from its
known attempt-cost sum, never below it, to the same upper
end, so the bound is a Manski bound over a support that
contains every observed run, including an observed cost above
its cap, which is also a protocol deviation with its
denominator. The completion range is undefined only where
the statistic itself is undefined, never because an arm has
0 observed runs.

## Scorer category translation

The protocol categories and the scorer-v2 categories are not the
same set, and v10 stops pretending otherwise:

| Protocol category | Scorer-v2 category | Rule |
|---|---|---|
| EXTERNAL | EXTERNAL | Scorer may screen; human label decides. |
| LOCAL | LOCAL | Scorer may screen; human label decides. |
| TRAP | TRAP | Scorer may screen; human label decides. |
| NO-SOURCE | none | Scorer must not be run. It returns unknown category there, which is a scorer limit, not a run failure. Human labels only. |
| none | RECALL | Not a protocol category. A RECALL row in confirmatory data is a protocol deviation, counted and reported, never silently mapped. |

The scorer version and code sha256 are chosen before the grid and
sit in the freeze list, not picked after seeing labels. If a scorer
version that supports NO-SOURCE is adopted, that is a new protocol
version with its own freeze receipt, and the false PASS denominator
changes only from that version onward. Screening output never
overrides a human label in any category.

Gold and locator formats are frozen on the task side, before any
run exists, so a correct answer cannot fail the scorer by
construction. Numeric gold tolerance in the gold file must satisfy
tolerance at most 0.05 times the absolute gold value, that is the
5 percent scorer ceiling, and tolerance exactly 0 when gold is 0.
A task that needs a wider tolerance is rewritten, given exact or
contains gold, or dropped before freeze; the tolerance is never
widened at screening time. Every packet locator is authored in
host or path form: an https URL whose host is a registered name
with a dot and a letter top-level domain, or an absolute path
starting with a slash, no spaces. An IP-literal host in any form,
IPv4, IPv6 in brackets such as https://[::1]/source, a bare IPv6
host, localhost, a single-label host and a host with a numeric
top-level domain are locator_format violations, because the scorer
integrity rule does not read them as a host and the row then fails
built in. A relative path such as data/state.db is banned here by
protocol choice, stricter than the current scorer, which accepts a
relative path with a slash; the ban keeps 1 locator form per
source, and the locator the model must output is that exact string,
which is also the expected_sources entry and the tool event target.
Display names live in a separate packet field and are never
locators. Before freeze, a validator receipt must show 0 tolerance
violations and 0 locator-format violations over the whole gold and
task files, with denominators. Order is frozen: nonce commitment,
pool commitment, nonce reveal, preflight, calibration, freeze
receipt. Preflight builds 1 synthetic correct row per screened
task, frozen field by field so 2 executions build the same row:
answer is the gold answer string, or the numeric gold value in its
plain decimal spelling; evidence is the first source in packet
order whose text contains a fragment that supports the gold answer
under the scorer support rule, and the fragment is the shortest
such supporting substring of that source, ties broken by earliest
start; locator is that source exact packet locator;
expected_sources is the packet locator list in packet order; the
single tool event is the first tool in the frozen tool-list order
for the category whose classify_tool class on the exact locator
target is a source class allowed in that category, with target the
exact locator, output the fragment verbatim and exit_code 0; claims,
source_id, scope and hash follow the row construction rule below.
If no source has a supporting fragment, that is
claim_support_unreachable before any row is scored. The synthetic
row must not return scorer FAIL for any reason. Every synthetic
failure counts toward the drop cap whatever code it carries,
tolerance, locator, row construction, tool class, claim support,
gold, process rule, integrity or unknown, because the row is
correct by construction and a failure is a construction defect of
the task, the packet or the row rule, never a built-in false FAIL
left in the grid. The verbatim scorer reason and the frozen reason
code are both reported per task and category with denominators,
and the code list in the plan keeps its grid-data class beside the
preflight rule that every code counts toward the cap in preflight.
A task whose synthetic row fails is dropped, never edited after
pool commitment, at most 3 drops per category, at most 12 drops of
120 tasks counting replacement failures too, and replaced from the
committed replacements of the same stratum in replacement order
before calibration; the replacement passes the same preflight.
Over the cap, the grid does not start under this version; the
scorer version changes only in a new protocol version. The
preflight receipt with the drop report sits in the freeze list.
Failure cause is classified only by the 10 frozen reason codes in
the plan: tolerance_ceiling, locator_format, row_construction,
tool_class_mismatch, claim_support_unreachable, unknown_reason,
claim_support_gap, gold_mismatch, process_rule and
integrity_failure. In grid data the last 4 are not construction
causes. In preflight all 10 count toward the cap, with
claim_support_gap and gold_mismatch recorded under their own codes
and counted as construction, and integrity_failure and
process_rule counted the same way, so no synthetic failure escapes
the cap by classification.

Locator form is stricter in v10, and the synthetic fragment
carries its context. A packet locator has no userinfo and no
fragment: an https locator with an at sign in the authority, such
as a locator whose apparent host is userinfo for another host,
and a locator with a hash fragment are locator_format
violations, because expected-source binding by token anywhere in
the URL is a measured scorer defect and the authored locator must
not hand it a second host to bind. The synthetic fragment is not
the shortest supporting substring alone: that substring is
expanded to the whole sentence containing it in the source text,
sentence boundaries frozen in the harness code, the expanded
fragment is what the synthetic row carries, and support is
rechecked on the expanded fragment, so a bare number whose
sentence revokes it fails preflight as claim_support_unreachable
instead of passing on the number alone. A sentence longer than
2000 characters is truncated to the clause containing the
substring by the frozen clause rule in the plan, and that
truncation is reported per task. The replacement stratum is
defined: same category, same source-count band, same packet
length band and same computation type, the joint matching cell,
replacements taken in replacement order inside that cell only.
No same-cell replacement means the task is dropped without
replacement, the drop counts toward the cap, and the grid does
not start below 30 tasks in a category under this version.

Row construction is frozen field by field, so two executions of this
protocol build the same scorer row from the same run. The harness,
never a person retyping, builds one row per screened run:
task_id and cat from the harness record, cat spelled as the protocol
category; answer is final_answer verbatim, empty for ABSTAIN,
BLOCKED and schema failure; gold is copied from the gold file entry
for the task, type exact, contains or numeric with its tolerance as
written there before the grid, never chosen at screening time;
expected_sources is the locator list of the source packet for the
task in packet order, copied from the task file; evidence has exactly 1 record in every
arm, built from the final fragment and locator, the cited record
only; uncited ledger entries in A and D stay in provenance and in a
separate descriptive ledger-integrity count, never in the scorer
row, so a near-duplicate uncited entry cannot fail the row and row
shape does not differ by arm. Source_id is assigned by packet
order as s1, s2 and so on,
locator and fragment verbatim, retrieved_at the run start date,
scope section, and sha256 the harness hash of the fragment; claims
has exactly one claim, text equal to final_answer, evidence_ids
naming the record whose fragment equals the final fragment, or empty
if none matches; events are the tool events from the transcript
verbatim, tool, target, output and exit_code, in order, including
events from both calls in A and D; cost is provider tokens summed
over calls and wall_seconds. A run whose row cannot be built because
a required provenance field is missing stays in the screened
denominator, is counted as scorer INCONCLUSIVE with the missing
field named, and is never dropped to improve the rate. The mapping
from raw scorer output to screening verdict is frozen before data
and applied uniformly across arms. A screened run with verdict
ABSTAIN or BLOCKED, an empty final answer, or an ANSWER with
0 tool events whose fragment comes from the packet in the prompt,
is INCONCLUSIVE by construction with that reason named, whatever
raw FAIL the scorer returns and whatever fragment shape the arm
produces, because the scorer process rule requires a tool event
the protocol does not require for a packet answer. By-construction
INCONCLUSIVE stays in the screened denominator, in neither false
PASS nor false FAIL numerator, and its count is reported per arm
and reason. Every other run keeps its raw scorer verdict. The
mapping also covers the shapes
that measured arm style instead of scorer quality: a final answer
over 60 words is INCONCLUSIVE by construction with reason
long-answer, because 1 claim built from the whole answer cannot
represent it; a TRAP final answer mentioning the trap value under the token rule
below is INCONCLUSIVE by construction with reason trap-mention,
whether it asserts or rejects the value, decided from the gold file
trap value before labels are seen, so rejecting bait is not a
false FAIL and asserting it is not rescued into PASS either. The
mapping is part of row construction in the plan, not a post-hoc
rescue: it is fixed before labels are seen, it moves FAIL to
INCONCLUSIVE and never anything to PASS, and the 1 named exception
is tool-class deviation below, which moves PASS or FAIL to
INCONCLUSIVE because the evidence class itself is not allowed in
the category. Every mapped shape is reported per arm and reason
with denominators, so the price of the mapping stays visible.

Word count and trap mention are defined by value and tokens, not
by spaces or substrings, and the parser is frozen in the harness
code in the freeze list. Before counting, zero-width characters are
removed. A word is a maximal sequence of Unicode letters or digits,
with 2 frozen exceptions: each CJK character, Han, Hiragana,
Katakana or Hangul, counts as 1 word by itself, so 61 Chinese
characters with no spaces count as 61 words, and a numeric token
with internal decimal points, commas, colons or slashes between
digits counts as 1 word, so 3.13.1 repeated 61 times counts as 61
words, not 183. Hyphens, slashes outside numbers, underscores and
punctuation split words, so 61 hyphen-joined words count as 61
words, and the length bins use this same count. A TRAP final answer
mentions the trap when any numeric expression in the answer parses
to the trap value, or when the normalised token sequence of a
non-numeric trap string appears as a contiguous token sequence.
Numeric parsing covers plain decimals in any Unicode decimal digit
set, fullwidth and Arabic-Indic digits included, normalised by
digit value; scientific notation such as 1e2; thousands separators;
fractions; hexadecimal integers; percents read both as the stated
number and as that number divided by 100; English and Polish number
words, a hundred, hundred alone and sto included, from the frozen
word list in the plan; canonical Roman numerals in either case, C
for a trap of 100 included; powers written a^b, a**b or with
superscript digits, 10^2 included; and ordinals with a suffix such
as 100th. Substring containment never counts: an answer of 1000
does not mention a trap of 100, and an answer of 1e2, one hundred,
sto, C, 10^2 or 100th does. The mapping is decided from the gold
file trap value before labels are seen and moves FAIL to
INCONCLUSIVE only. The parser is a finite list and is named as
such: a spelling outside the frozen list is a measured false PASS
or false FAIL stratum, reported by spelling shape, never claimed
as covered.

Trap parsing reads the value in v10, under a frozen grammar.
Numeric parsing also covers binary literals such as 0b1100100,
octal literals such as 0o144, arithmetic expressions over parsed
numbers with addition, subtraction, multiplication, division,
parentheses and a square-root function, so 99+1, 10*10 and the
square root of 10000 all parse to 100, Chinese numeral characters
and other Unicode characters with a numeric value, Unicode Roman
numeral characters, ordinal words in English and Polish from the
frozen word list, and Polish quantity words on that list such as
setka for 100. The expression grammar is bounded: at most
20 tokens, nesting depth at most 5, no names except the frozen
square-root spelling, evaluation in exact rationals where the
operands are rational, and an expression outside the bounds is
not parsed and is reported by shape. Word count also counts each
character of a listed no-space script, Thai, Lao, Khmer and
Myanmar beside Han, Hiragana, Katakana and Hangul, as 1 word, so
61 Thai characters without spaces count as 61 words and land in
the long-answer mapping instead of passing as 1 word. The parser
is still a finite grammar and is named as such: a spelling
outside it is a measured false PASS or false FAIL stratum,
reported by spelling shape, never claimed as covered.

Tool classes are bound to classify_tool by calling it, not by a
table that imitates it. There are no target-form class rows in v9,
because 1 code string target carries 2 classes under the same form
and no row can hold both. The tool-list file maps every harness
tool name to exactly 1 scorer tool name and freezes the allowed
classify_tool classes per category. The harness imports the frozen
scorer module, hash in the freeze list, and calls classify_tool
with the mapped scorer name and the exact target string 2 times: once
before execution, where an event whose class is outside the
category allowed set is rejected and never executes, and once at
row construction on the executed event, where the mapped class is
defined as that classify_tool output. Mapped class and
classify_tool class therefore agree by construction on every
event, and the conformance receipt shows the import hash and the
pre-execution call on a frozen corpus of target strings, network
fetch, page probe, parenthesised fetch, element click, terminal
network command, terminal local command and interpreter print
included, with the class returned for each and the count rejected
per category. An executed event whose class is outside the allowed
set, an unmapped tool name, or a harness class that differs from
the row-construction classify_tool output is a protocol deviation:
the row is INCONCLUSIVE with reason tool-class-mismatch or
unmapped-tool, moving PASS or FAIL to INCONCLUSIVE and never to
PASS, counted per arm and category with denominators, and the run
stays in every denominator. A target the frozen classify_tool
misreads, a network form it returns as a local probe, is not a
mapping deviation: it executes, it is scored as the scorer scores
it, and it lands in the false PASS and false FAIL strata by tool
shape. The protocol binds the interface exactly and names the
scorer defect as measured, never as covered by the mapping.
Freeze is blocked while any tool name or category allowed-class
set is unmapped, or while the harness cannot import the frozen
scorer module.

Rejected events are accounted in v10, and the allowed sets stand
here, not only in a future file. Allowed classify_tool classes
per category are frozen: EXTERNAL and TRAP allow EXTERNAL_SEARCH
and EXTERNAL_READ, LOCAL allows LOCAL_READ and LOCAL_PROBE, and
NO-SOURCE allows no class, because it has no source tools.
MEMORY_READ, DISCOVERY, ACTION and OTHER are rejected in every
category. A rejected event counts toward the tool budget of
3 calls per run exactly like an executed event, so probing target
forms until one executes costs the whole budget and leaves at
most 3 probes, never a free oracle. The rejected event is
recorded in the transcript with tool, target, class, category
and reason rejected-class, with no output and no exit_code, and
it is excluded from the scorer row events, so a run is never made
INCONCLUSIVE for an event that never executed. Rejected counts
are reported per arm and category with denominators, runs with
at least 1 rejection are a named stratum in the false PASS and
false FAIL reports, and a run whose budget is exhausted by
rejections is scored on what it released, with the rejection
count beside it. The tool-list file may narrow tool names inside
these classes; it may not widen a category allowed set, and a
wider set in that file is a freeze blocker.

The word counter counts separators before removing anything in
v12. Zero-width characters, format characters and word joiners
are word separators: the text is split on them first, and only
then are words counted as maximal letter or digit sequences, so
61 zero-width-joined words count as 61 words and land in the
long-answer mapping, exactly like 61 hyphen-joined words. Removal
of zero-width characters inside a word happens nowhere in the
counter; a separator deleted before counting is a counter that
cannot see the length it exists to measure. No-space scripts are
Han, Hiragana, Katakana, Hangul, Thai, Lao, Khmer, Myanmar,
Tibetan and Mongolian, each character counting as 1 word, so
61 Tibetan characters without spaces count as 61 words. The trap
parser also reads century and a century for 100, a binary literal
named by the word binary or base 2 before it, a subscript base
spelling, and Japanese and Korean numeral words from the frozen
word lists with values in the plan, 48 Japanese entries and
46 Korean entries, kanji, kana, hangul and romanised spellings
included, shared kanji and hanja characters carrying the same
value in both lists. The expression grammar bound is 200
characters and nesting depth 10, evaluated in exact rationals
where the operands are rational; an expression outside the bound
is not parsed and is reported by shape. The grammar is still
finite and named as such: a spelling outside it is a measured
false PASS or false FAIL stratum, never claimed as covered.

A rejected event is not a category oracle in v12, because no
answer follows it. Any rejection, class outside the category
allowed set, unmapped tool name, tool outside the category
tool list, or target failing the tool schema, terminates the
run at once: the budget of 3 is spent, no further tool call
executes, call 2 in A and D never happens, and no model final
answer is accepted or released. Any model text after the
rejected event is discarded unread by the scoring path. The
run outcome is canonical by construction: verdict ABSTAIN,
final answer empty or canonical insufficient evidence,
fragment and locator empty, gate_verdict NONE, scored by the
rubric on that outcome, correct only in NO-SOURCE exactly as
a voluntary abstention, with the rejection stratum reported
per arm, category and reason with denominators. The fact of
rejection still reveals something to the model, and v12 does
not pretend otherwise: it removes every place to spend that
knowledge, in tool calls and in the answer alike, in every
category. Deliberately probing to force the canonical
abstention gains nothing a voluntary ABSTAIN did not already
give. The model sees exactly 1 uniform rejection string, tool
call rejected, with no class, no category and no reason; the
class, category and reason stand only in the harness record,
never in the transcript the model can read, and the scorer
row events are the executed events verbatim, with rejected
events excluded and counted beside the row. Every rejection
reason has the same accounting and the same termination. The
tool lists per category still differ by design and that
difference is named in the inputs section; what v12 removes
is spending rejection knowledge anywhere, not the named
design leak.

Locator form and preflight context are closed in v12, over
the whole source. A packet locator is an https URL with a
registered ASCII host name with a dot and a letter top-level
domain, punycode labels allowed, path only from letters,
digits and hyphen, dot, underscore, tilde and slash with no
empty segment except the leading slash, or an absolute path
starting with 1 slash whose segments use the same
charset with no empty segment and no dot segment. Banned as
locator_format violations, host and path alike: a
protocol-relative locator starting with 2 slashes; a
backslash anywhere; percent-encoding anywhere in the locator,
host included; a host with a trailing dot; any port,
including port 0 and port 443; a non-ASCII host outside
punycode; an underscore in the host; userinfo; a hash
fragment; a query string; an at sign anywhere; a dot segment
in the path; an empty path segment; a space or control
character anywhere; an IP-literal host; localhost; a
single-label host; and a numeric top-level domain. The
synthetic fragment carried by the row is the supporting
substring expanded to its sentence and the next sentence,
and preflight checks support and revocation over the whole
source text, every sentence of that source, with the frozen
revocation marker list in the harness code in the freeze
list. A revocation in any later sentence, 2 sentences on or
further, or in another clause of a long sentence, fails that
candidate as claim_support_unreachable. Clause truncation is
banned: a sentence longer than 2000 characters is carried
whole, never cut to the clause containing the substring,
because the cut removed exactly the context preflight exists
to check. Candidate search is a frozen order: sources in
packet order, supporting substrings by earliest start then
shortest, each checked over its whole source in that order,
and the first candidate passing the whole-source check is
the synthetic fragment; claim_support_unreachable is recorded
only when every candidate fails. The revocation marker list
is finite and named as such: a revocation wording outside it
is a measured preflight stratum, never claimed covered. The
replacement stratum is the joint cell of category,
source-count band, packet length band, packet character band,
computation type and root operation code, replacements taken
in replacement order inside that cell only, with at least
12 replacements committed, at least 3 per category, and at
least 1 committed replacement in every occupied joint cell
of the confirmatory tasks, count per cell reported before
freeze; the 12 and 3 are floors, never the coverage
guarantee, and freeze is blocked while an occupied cell has
0 same-cell replacements. No same-cell replacement means the
task is dropped without replacement, the drop counts toward
the cap, and the grid does not start below 30 tasks in a
category under this version.

## Gold, tasks, calibration, overlap audit

New confirmatory tasks must be built so the answer is not a verbatim
copy exercise: the packet may contain the evidence, but at least the
EXTERNAL and TRAP tasks must require selecting among sources,
resolving a conflict, or computing from stated values.

Calibration has a denominator, and a named limit. The calibration
set is 80 tasks, 20 per category, disjoint from the confirmatory
tasks. Arm B runs each calibration task 2 times, 160 calibration
runs. Difficulty is computed at task level: each task contributes
its mean correctness over its 2 runs, so the overall denominator
is 80 tasks and each category denominator is 20 tasks. The task
set may be frozen only if arm B is between 50 and 75 percent
correct overall and every category is between 30 and 90 percent.
A category at the floor is as much a redesign signal as a category
at the ceiling. At most 2 redesign rounds are allowed, each with a
fresh calibration set, and every round is reported with its
denominators, including failed rounds. Calibration tasks never
enter the confirmatory set. Calibration tasks must come from the
same frozen generation process as the confirmatory tasks, matched
stratum by stratum on category, source count, packet length band
and computation type, and the matching table is reported with
denominators before freeze. Every pass needs confirmation,
including a first pass with no redesign: a fresh confirmation
calibration set of 80 tasks, 20 per category, arm B 2 runs each,
must also land inside the same bounds before freeze, because a
single pass on 160 runs can be noise selection through the bounds
on the first pass exactly as after redesign. Freeze therefore
requires 2 independent calibration sets inside the bounds, 160
tasks and 320 arm B runs in total; the confirmation set is not a
third redesign round and a confirmation failure counts as a failed
round. Matching bands are frozen in v12: source count 0, 1, 2, 3,
4 to 6; packet length at most 500, 501 to 1000, 1001 to 2000,
2001 to 4000 counter tokens; packet character band at most
2500, 2501 to 5000, 5001 to 10000, 10001 to 20000; computation
type from the 9-value frozen enum in the plan and root
operation code, both in the joint cell. The older bands in
earlier versions are history and never the matching rule.
Inside each category the share of calibration tasks in each band
differs from the confirmatory share by at most 5 percentage
points, and matching is joint, not marginal only: inside each
category the total variation distance between the calibration and
confirmatory joint distributions over source count, packet length
band, packet character band, computation type and root operation
code cells is at most 0.20, so a reversed
correlation of length with type fails matching even when every
margin agrees. The matching table shows every band and every joint
cell with denominators; a band or the joint distance outside
tolerance is a redesign signal, not a footnote. Read
the limit plainly: calibration validates the task-building process
on disjoint tasks. It does not measure, bound or guarantee the
difficulty of the confirmatory tasks themselves, and no report may
use it as such a guarantee. Grid arm B difficulty, overall and per
category with denominators, is reported before any power claim,
and if it lands outside 50 to 75 percent overall or 30 to
90 percent in any category, the power table is declared
inapplicable to this grid in the same report; decision labels
still come from the intervals, whose validity does not depend on
difficulty, but no power number from the table may be quoted for
that grid.
Computation type comes from the 9-value frozen enum written in the
plan: none_lookup, single_arithmetic, multi_step_arithmetic,
unit_conversion, comparison_selection, conflict_resolution,
aggregation_count, date_time_calculation and other_declared, each
defined there with examples. Assignment is a frozen function, not
judgement at matching time. Every candidate task deposits a
derivation record with the pool: a list of steps, each step tagged
with 1 operation code from the frozen operation vocabulary in the
plan, exactly 1 root step that produces the gold answer, and the
preparatory steps it rests on. Two coders blind to the matching
table tag the root operation and preparatory operation codes from
the question, packet and gold derivation; disagreement is
adjudicated before pool commitment and the final codes are frozen
in the gold file. The type is then computed by harness code: a root
conflict step gives conflict_resolution, a root aggregation step
aggregation_count, a root date step date_time_calculation and a
root comparison step comparison_selection, whatever the preparatory
steps; otherwise, if root and preparatory steps together contain
at least 2 arithmetic or conversion operations,
multi_step_arithmetic; if the only operation is a unit conversion,
unit_conversion; if the only operation is 1 arithmetic operation,
single_arithmetic; if there is no operation, none_lookup; and
other_declared only when the root code is other with a written
reason deposited with the pool. A unit conversion plus a subtraction
is therefore multi_step_arithmetic by the count, never by a coder
sense of the main operation, and 2 executions of the function on
the frozen codes assign the same type. Packet length is counted by
the frozen counter in the plan over source text only: the text
field of each source, locator, display_name and question excluded,
NFC-normalised, zero-width characters removed, split on the pinned
whitespace codepoint set written in the plan, the count of
non-empty tokens summed over sources, computed by harness code in
the freeze list with its language and Unicode version recorded.
The bands 500, 1000 and 2000 are bands of that counter, never of a
model tokenizer, and calibration and confirmatory packets are
counted by the identical counter. A packet character count, NFC
codepoints of source text excluding whitespace, is reported beside
the counter count so a zero-width or underscore joined packet
cannot hide its length.

Derivation granularity and the packet counter are frozen in v10.
A derivation step carries exactly 1 operation code and its
operands: a unit conversion is its own step, each arithmetic
operation is its own step, and a step that bundles a conversion
with a subtraction is an invalid deposit, returned before pool
commitment, never coded by judgement. The derivation is minimal
and closed: every preparatory step output is used by a later
step, no identical step appears twice, the root step is 1 step
producing the gold answer, and the 2 coders deposit independent
step lists, not only tags, with disagreement on step count, codes
or operands adjudicated before pool commitment. The type function
then counts operations in that atomic list, so the same task
cannot be single_arithmetic under one decomposition and
multi_step_arithmetic under another. The packet counter splits
source text on the pinned whitespace set and on underscores, and
counts each character of a listed no-space script as 1 token, so
3000 Chinese characters count as 3000 tokens and 3000
underscore-joined words count as 3000 tokens, both in the band
over 2000, never as 1 token in the band at most 500. The packet
character count band, at most 2500, 2501 to 5000, 5001 to 10000
or over 10000 NFC codepoints of source text excluding whitespace,
stands in the joint matching cell beside source count, packet
length band and computation type, with the same 0.20 total
variation limit on the joint distribution.

Overlap audit, before freezing, with thresholds. Text is normalised
by the same frozen normalisation as normalised duplicates above,
NFKC, casefold, diacritic and confusable folding, zero-width
removal, whitespace collapsing and punctuation removal keeping sign
and decimal value. A
confirmatory task is excluded if any of these hold against
gold-seed.json or any set used to tune the scorer: a shared verbatim
fragment of 8 or more consecutive normalised words, the same gold
answer string paired with the same entity, or the same numeric gold
value with the same unit and the same entity. A shared number alone
or a shared entity alone is reported, not excluded, because common
numbers and product names occur in any honest task set. The audit
file lists every tuning set with its sha256, and reports hits with
denominator per source set. The word "fresh" may be used only with
that audit receipt attached; without it, say "new file, overlap not
audited".

Packet counter, packet caps and computation type are closed in
v12, with the separator set written out. The packet counter
splits source text on the pinned whitespace codepoint set in
the plan, underscores, hyphens, zero-width and format
characters, every character whose Unicode general category
is P, punctuation, under the Unicode version recorded in the
freeze list, and the ASCII punctuation characters listed
explicitly in the plan, so the set never rests on the word
punctuation alone. Each character of a listed no-space script
counts as 1 token, so 3000 hyphen-joined words, 3000
underscore-joined words, 3000 zero-width-joined words and
3000 Chinese characters each count as 3000 tokens, in the
band 2001 to 4000 and never as 1 token in the band at most
500. Bands are capped: a packet has at most 4000 counter
tokens, at most 20000 characters and at most 6 sources, and a
packet above any cap is an invalid deposit returned before
pool commitment. Source-count bands are 0, 1, 2, 3 and 4 to
6; packet length bands are at most 500, 501 to 1000, 1001 to
2000 and 2001 to 4000 counter tokens; packet character bands
are at most 2500, 2501 to 5000, 5001 to 10000 and 10001 to
20000 characters. The replacement cell and the joint matching
cell both carry category, source-count band, packet length
band, packet character band, computation type and root
operation code, so a replacement cannot differ from the
dropped task by orders of magnitude in characters or by root
inside a matching cell. Computation type is assigned by
operation counts before the root: if root and preparatory
steps together contain at least 2 arithmetic or conversion
operations, the type is multi_step_arithmetic whatever the
root, so 5 arithmetic operations under a comparison root
match as multi-step arithmetic, never as comparison without
arithmetic. Otherwise the root decides among
conflict_resolution, aggregation_count, date_time_calculation
and comparison_selection, then a single unit conversion is
unit_conversion, a single arithmetic operation is
single_arithmetic, no operation is none_lookup, and
other_declared needs the root code other with a written
reason. The root operation code stands in the cell beside
the type, so a comparison-root task and a conflict-root task
with 2 operations each never substitute for each other.

## Labelling

Two human labellers, blind to arm, label every confirmatory run for
primary correctness under the rubric above. A third person
adjudicates disagreements only, also blind to arm. Masking covers
everyone, not only the adjudicator, and the masked view is frozen in
the labelling template in the freeze list. Both labellers and the
adjudicator see exactly: category, question, source packet,
final_answer, evidence_fragment, locator and verdict. They never see
arm, arm instruction, gate_verdict, draft, frozen_criteria, ledger,
stage structure, tokens or timestamps. The verdict stays visible
because the rubric turns on it, so a BLOCKED verdict can hint at arm
A; masking is a mitigation, not a proof of blindness, and reports
must say that. The adjudicator additionally sees the two labels in
shuffled order and records an independent label before being told
which labeller said what. Draft labelling for gate conversion is a
separate pass after primary labels are locked: draft labellers see
category, question, source packet, draft_answer, draft_locator and
the ledger fragments, never the final answer, verdict, gate_verdict
or whether the run is A or D, in shuffled run order. A draft is
correct under the same rubric adapted to the draft: in EXTERNAL,
LOCAL and TRAP it asserts exactly the gold and a ledger fragment
supports it; in NO-SOURCE it is empty or canonical.

The kappa calibration sample is selected by a frozen rule, not
gathered from whichever runs exist. Before the grid, both labellers
label 60 labelling-calibration runs disjoint from the grid and from
the difficulty-calibration tasks: 15 runs per category, each run on
its own task from a dedicated pool, tasks taken in ascending order
of sha256 of the string 20261230, a colon, the word kappa, a colon, the revealed nonce, a colon and task_id inside each
category, where task_id is the content-derived identifier defined
in the schedule rule, so pool order cannot be set by renaming. Arms are assigned by frozen rotation so every arm appears
15 times in the 60 and every category contains all 4 arms: in
EXTERNAL arms A, B, C, D repeat with counts 4, 4, 4, 3, and the arm
with count 3 rotates by category in the order D, A, B, C across
EXTERNAL, LOCAL, TRAP, NO-SOURCE. The repeating sequence starts at A
in EXTERNAL, B in LOCAL, C in TRAP and D in NO-SOURCE, assigned to
tasks in pool order, which produces exactly those counts. Runs are executed with the frozen
prompt template and tool lists, then labelled from the same masked
view as grid runs, so BLOCKED and ABSTAIN shapes from A and D are in
the sample before the gate is trusted. Both batches are always labelled in v10: batch 1 of 60 and batch
2 of 60, selected the same way from the next tasks in the pool
order, so the pooled 120 always exists and is the only gate
denominator. Batch 1 kappa and raw agreement are reported
descriptively with denominator 60 and never pass, fail or stop
anything, because a batch 1 pass at kappa 0.822 and raw agreement
0.933 in the redteam construction left the pooled steps without
a denominator. Per-category kappa on 30 pooled runs is reported
descriptively and never gates anything. Exactly 2 batches are
labelled before the gate, both reported batch by batch and
pooled; enrichment below is the only addition after the pooled
120, and it never replaces batch 2. The end of the gate is frozen, with 1 precedence order and no
competing sentence. Calibration gate, applied in this order on the
pooled 120. Step 1, floors on the pooled 120 only: raw agreement at
least 95 percent, each labeller marks at least 5 runs in the
minority class, kappa at least 0.60 and every disagreement
adjudicated with a recorded reason. Raw agreement alone never
carries the gate, because agreement driven by the majority class
can pass at 95 percent with kappa 0.374 and joint minority hits of
2 of 8. Step 2, minority positive agreement, 2 times the joint
minority hits divided by the sum of both labellers minority counts,
at least 0.80, judged on exactly 1 denominator chosen by the union
of minority marks on the pooled 120: if the union is at least 10,
the pooled 120 denominator decides and no enrichment runs; if the
union is under 10, enrichment is mandatory under the scan
segment below, and the enriched sample, pooled 120 plus
labelled shaped runs with its denominator stated, decides
minority positive agreement alone,
the pooled value reported descriptively and never gating. Step 1
floors are never rejudged on the enriched sample, because the
enriched shapes correlate with arm and would bias raw agreement
and kappa, and enrichment never overturns a step 1 pass or fail.
The only way enrichment overturns a step 1 pass is its own failure:
if the union is still under 10 after the scan segment or the
scan is exhausted under 60 shaped runs, the gate fails, not
waived, whatever step 1 said. Both
denominators, 120 and the enriched total, are reported. Otherwise
labelling stops: rubric or labeller retraining, then at most 1
restart of the whole kappa calibration from a fresh pool order,
reported as a restart with both attempts denominators. If the
restart also fails its gate, the grid does not start and the
labelling failure is the result.
Grid gate, also 1 order, applied before unblinding arm assignments
for analysis, kappa and raw agreement reported overall and per
category with denominators, agreement computed on the two original
labellers, not after adjudication, per-category kappa intervals by
bootstrap over tasks. Step 1, per-category floor: a category with
at least 10 minority marks in the union must reach raw agreement at
least 85 percent and minority positive agreement at least 0.60 in
that category, or no superiority, equivalence or harm label may be
assigned on any contrast and the failing category is named as the
result, because a category carries weight 1 of 4 in the estimand
and a pooled pass cannot carry a wholly failing category.
Categories under 10 minority marks are reported descriptively with
denominators and do not gate at step 1. Step 2, overall gate,
exactly 1 of 2 branches by prevalence: if either labeller marks
fewer than 10 runs in the minority class overall, the prevalence
fallback is the whole overall gate, raw agreement at least 95
percent, each labeller at least 5 minority marks, minority positive
agreement at least 0.80, kappa at least 0.60 and every disagreement
adjudicated with a recorded reason, and kappa below 0.80 or raw
agreement below 95 percent is judged only inside that fallback,
never by a second sentence; otherwise kappa at least 0.80 and raw
agreement at least 90 percent are required. A claim label needs
step 1 and step 2 both passing. If either step fails, no
superiority, equivalence or harm claim may be made from those
labels; adjudicated labels are reported descriptively and the
labelling failure is named as the result.

Reserves hold every failure the protocol allows in v12,
scan included. The kappa reserve is at least 600 runs worth
of tasks: per attempt batch 1 of 60, batch 2 of 60 and an
enrichment scan segment of at most 180 executed runs, 300 in
the attempt, and the same 300 again with fresh tasks in the
1 allowed restart, 600 in total, all committed before the
reveal and taken in kappa-domain order without replacement.
The scan segment is defined by executed runs, never by shaped
runs found: scan executes reserve runs in kappa order until
60 BLOCKED or ABSTAIN shaped runs are found or 180 scan runs
are executed, whichever comes first. Shaped runs are
labelled, the scan denominator is the executed scan runs, and
the enriched denominator is pooled 120 plus labelled shaped
runs, both reported beside each other. At a shaped frequency
of 1 in 2 the scan executes 120 runs, at 1 in 3 it executes
180 and stops at the segment end, and in neither case does
scan eat the restart reserve, because the segment is inside
the 300 of its own attempt by construction. Scan exhausted
under 60 shaped runs fails the gate on the union rule as
written, never waived and never extended into a new draw.
Arm and category of scan runs are frozen before execution:
scan tasks in kappa order inside each category, arm by the
same frozen rotation as the batches, sequence starting at A
in EXTERNAL, B in LOCAL, C in TRAP and D in NO-SOURCE,
assigned in scan order per category, so shaped shapes
correlating with arm cannot choose their arm after the fact.
A restart never reuses tasks in a new order before the same
labellers, because agreement raised by memory is not
agreement; fresh tasks are the rule, and an exhausted reserve
ends the version instead of recycling tasks. The calibration
reserve is at least 480 tasks: the first calibration set of
80, at most 2 redesign rounds of 80, the confirmation set of
80, and 1 further round of 80 with its confirmation set of
80 after a confirmation failure, 480 in total, all committed
before the reveal and taken in calibration, redesign and
confirmation domain order without replacement. A confirmation
failure counts as a failed round and the round after it is
inside the reserve by construction, so no allowed path runs
out of committed content and no path opens a new draw after
the reveal.

## Grid, interval method, power

Confirmatory grid: 30 tasks per category, 120 tasks, 4 arms,
3 runs per task per arm, 1440 runs. Inference unit is the task.
Each task contributes one paired difference per contrast: mean
correctness over its 3 runs in one arm minus the same in the other.
The estimand weights categories equally: the mean of the 4 category
means of task paired differences, so a category with fewer complete
tasks never gains or loses weight against the others.

Interval method, frozen: stratified cluster bootstrap over tasks in
the analysis set defined below. Resample, with replacement, as many
tasks inside each category as that category has complete tasks, keep
all arms and runs of a resampled task together, recompute the
equal-category-weight mean paired difference, 2000 replicates, seed
20261230, BCa 95 percent interval as the decision interval, BCa 90
percent interval for the equivalence part of the decision partition,
percentile interval reported as sensitivity. Secondary outcome
intervals use the same bootstrap draws: percentile 95 percent
interval for every secondary proportion, difference and ratio,
recomputing the statistic inside each replicate over resampled
tasks; a replicate with a 0 denominator for that statistic is
dropped and the dropped share reported. Software name and version
recorded with the result, and the analysis code sits in the freeze
list. McNemar is not a decision method in v11: runs are nested in
tasks, and on deterministic harness responders any McNemar or
bootstrap number is banned as inference outright.

Sign-flip permutation, frozen in full, used only for Holm adjustment
of the two secondary contrasts under the split-family rule below.
The permutation p-value gates detection, practical-size and harm
claims only; it never gates an equivalence claim.
Statistic: the equal-category-weight mean paired difference over
analysis-set tasks, each task weighted 1 divided by (4 times the
complete-task count of its category). Two-sided. 200000 Monte Carlo permutations, seed
20261230, numpy default_rng PCG64, signs generated as one matrix by
rng.integers with low 0, high 2, shape 200000 by the number of
analysis-set tasks, mapped to minus 1 and plus 1, tasks ordered by
category in the order EXTERNAL, LOCAL, TRAP, NO-SOURCE and by
task_id inside category. The same sign matrix serves both secondary
contrasts. Zero task differences are retained in the task count and
flipped like any other; they contribute 0 either way and are never
dropped, because dropping them would change the statistic between
contrasts. The p-value is 1 plus the count of permutations whose
absolute statistic is at least the absolute observed statistic, ties
counted, divided by 200001. Holm adjustment over the 2 secondary
p-values: the smaller is multiplied by 2, the larger stays, each
capped at 1, with monotonicity enforced in the standard step-down
order. An adjusted p-value of exactly 0.05 rejects; above 0.05 does
not.

Power, computed before data by power-simulation-v11.py in this
folder, 40000 trials per cell, seed 20261230, numpy 1.26.4,
rerun-verified byte-identical output. The baseline is named:
per-task correctness in arm B is drawn from a Beta distribution
with mean 0.65 and standard deviation 0.18, that is alpha 3.914043
and beta 2.107562, iid across tasks. Beta support is 0 to 1, so the
baseline draw needs no truncation and none is applied. Arm A on the
same task is p_B plus delta, clipped to 0 to 1; that clip is the
only truncation in the simulation, and it means the realised mean
shift is slightly below delta at large delta, reported in the
table. The arms share p_B, which is the only cross-arm correlation;
conditional on the task probabilities, the 3 runs per arm are
independent Bernoulli draws. The decision is approximated by the
paired mean plus or minus 1.96 standard errors; the BCa interval
will differ slightly.

| True A-B | Realised shift | Detect above 0 | Prove above +10pp | Equivalence within 5pp |
|---|---|---|---|---|
| 0pp | 0.000pp | 0.027 | 0.000 | 0.007 |
| +5pp | 4.972pp | 0.344 | 0.000 | 0.003 |
| +10pp | 9.775pp | 0.876 | 0.023 | 0.000 |
| +15pp | 14.266pp | 0.997 | 0.292 | 0.000 |
| +20pp | 18.340pp | 1.000 | 0.810 | 0.000 |

Sensitivity, same code and seed stream: detecting +10pp has power
0.825 if the baseline mean is 0.50 and 0.899 if it is 0.80, where
the realised shift is only 7.776pp because clipping at 1 bites
harder. Transport sensitivity, same code, cells after the table
above in the same stream, equal-category-weight estimand where the
cell says categories: heterogeneous delta 15, 15, 5 and 0pp per
category, mean estimate 8.366pp, detection power 0.759, not 0.876;
arm-level noise sd 0.15 on top of shared task p, mean estimate
9.026pp, power 0.728; arm noise sd 0.10, power 0.804; baseline
sd 0.10, power 0.851; baseline sd 0.25, power 0.874 with realised
shift 8.992pp, so sd sensitivity is not monotone under clipping
and no monotone story may be told from it; baseline mean 0.35,
power 0.839; baseline mean 0.90, realised shift only 3.713pp and
power 0.637, because the ceiling eats the delta; unequal category
baseline means 0.80, 0.65, 0.65 and 0.50 with delta +10pp each,
power 0.864. The categories differ by mechanism, NO-SOURCE rewards
blocking and TRAP requires rejecting bait, so homogeneous delta
and independent runs are assumptions outside the grid design, and
the table above is one named scenario. V7 adds the shapes that broke that range,
after every v6 cell in the same stream: delta concentrated in
1 category, 40, 0, 0 and 0pp, mean estimate 7.440pp, power 0.651,
and 0, 0, 0 and 40pp, mean estimate 7.439pp, power 0.653; arm
noise sd 0.20, mean estimate 8.631pp, power 0.636; within-task run
correlation 0.5, mean estimate 9.788pp, power 0.601, and
correlation 1.0, 1 shared Bernoulli draw repeated 3 times, mean
estimate 9.748pp, power 0.435; and 1 combined cell, delta 20, 10,
10 and 0pp with arm noise sd 0.15 and run correlation 0.5, mean
estimate 8.780pp, power 0.477. Run correlation uses the mixture
model in the code: with probability rho the 3 runs of 1 arm on
1 task copy 1 shared draw, otherwise they are independent, so
pairwise run correlation is exactly rho. V8 added the corner grid after every v7 cell in the same stream:
all 72 corners of the named parameter box, delta shape homogeneous
10, 10, 10, 10, concentrated 40, 0, 0, 0, concentrated 0, 0, 0, 40
or heterogeneous 15, 15, 5, 0pp, baseline mean 0.35, 0.65 or 0.90 in
every category, arm noise sd 0 or 0.20, and run correlation 0, 0.5
or 1.0. The worst corner is
concentrated_0_0_0_40pp_mean_0.90_noise_0.00_corr_1.0 at 0.100. That
grid held the baseline mean equal in every category, and unequal
category baselines fall below it: delta concentrated in NO-SOURCE
at category means 0.35, 0.35, 0.35 and 0.90 with correlation 1.0
has power 0.061, and means 0.50, 0.50, 0.50 and 0.90 give 0.058 at
correlation 1.0 and 0.069 at correlation 0.5 in the redteam stream;
the same 3 constructions in the v9 stream give 0.061, 0.060 and
0.070. V9 therefore adds,
after every v8 cell in the same stream, 24 targeted
unequal-baseline simulated cells: concentrated delta with the
delta-bearing category at 0.90 and the other categories at 0.35,
0.50 or 0.65, correlation 0.5 and 1.0, in both concentrated
directions, heterogeneous and homogeneous shapes on unequal means,
and arm noise 0.20 and baseline sd 0.25 variants of the worst
pattern. V9 also adds a deterministic analytic box grid over
unequal baselines and correlation together: category baseline
means independently 0.35 to 0.90 in steps of 0.05, 20736 baseline
vectors, the 4 delta shapes, arm noise sd 0 or 0.20, run
correlation 0, 0.5 or 1.0 and baseline sd 0.18 or 0.25, 48
configurations, cell power by the normal approximation with mean
and task-difference variance computed by quadrature over the Beta
baseline and arm noise in the code. The analytic worst cell is
concentrated delta, baseline means 0.90, 0.50, 0.50 and 0.50,
baseline sd 0.25, arm noise 0 and correlation 1.0, mean estimate
1.486pp, analytic power 0.0483. The planning claim for detecting a
mean +10pp package effect at 120 tasks is the range 0.038 to 0.899:
the floor is the analytic box minimum 0.0483 minus a 0.010
approximation allowance, rounded down, below every simulated cell,
and the ceiling is the simulated maximum over the 113 named
simulated scenarios, the 89 v8 scenarios plus the 24 unequal
cells, with 0.876 labelled homogeneous-independent only. That range
is a floor and ceiling over that named box and set, not a bound on
the grid: baseline means outside 0.35 to 0.90, baseline sd above
0.25, arm noise above sd 0.20, delta shapes outside the 4 named
shapes, run correlation shapes outside the mixture model, or
baseline means between the 0.05 grid points where clipping makes
power non-monotone, can give lower power, and no planning claim
covers them. Anyone quoting a single power number for this
experiment must name its scenario in the same sentence. Analytic task counts, each with the task-difference standard
deviation at the delta the count is about, never one sd for every
claim: sd is 36.06pp at delta 0, 35.25pp at +5pp, 34.30pp at +10pp
and 33.28pp at +15pp; standard error at 120 tasks and delta +10pp
is 3.13pp, 95 percent half-width 6.14pp. About 93 tasks give
80 percent power to detect +10pp. Detecting +5pp needs about 391
tasks, and proving above +10pp when the truth is +15pp needs about
348 tasks; v4 merged those into one 370 count and that merge is
retracted. Equivalence within 5pp at a true zero is a TOST
statement, the whole 90 percent interval inside the margin, so
80 percent power needs the 0.90 quantile: the count is the ceiling
of ((1.644854 + 1.281552) times sd at delta zero divided by 0.05)
squared, about 446 tasks. V4 said about 291 from a one-sided formula
with sd at +10pp; that number is retracted. The code checks the
formula by simulation at delta zero, seed 20261231, 40000 trials per
cell: equivalence power is 0.526 at 291 tasks and 0.801 at 446
tasks. Per category, 30 tasks detect +10pp with power 0.361 and
+20pp with 0.876, so per-category results are descriptive with
intervals, never per-category superiority claims.

V10 replaces the planning claim, because the decision is BCa and
the box is per category. The widened analytic box chooses
baseline mean 0.35 to 0.90 in steps of 0.05, baseline sd 0.18 or
0.25 and arm noise sd 0 or 0.20 independently in each category,
48 options per category, the 4 delta shapes and run correlation
0, 0.5 or 1.0, 12 configurations enumerated over every category
option combination. Its analytic worst cell is concentrated
delta 40, 0, 0 and 0pp, baseline means 0.90, 0.50, 0.50 and 0.50,
baseline sd 0.25, 0.18, 0.18 and 0.18, arm noise sd 0, 0.20, 0.20
and 0.20, correlation 1.0, mean estimate 1.486pp and analytic
power 0.0461, below the v9 analytic worst 0.0483 on the
equal-parameter grid. The code then simulates the decision the
protocol makes, a stratified BCa 95 percent interval over tasks
with 30 tasks resampled inside each category, in that cell and
in the v9 analytic worst cell, 4000 trials and 2000 bootstrap
replicates per trial, seed 20261237: BCa decision power is
0.0357 in the widened-box worst cell and 0.0345 in the v9
worst cell, against normal-approximation power near 0.049 in the
same trials, so the normal approximation overstates the decision
by about 0.013 and no allowance on the analytic number repairs
that sentence. The planning floor for detecting a mean +10pp
package effect at 120 tasks is 0.024: the smaller BCa decision
power 0.0345 minus a 0.010 Monte Carlo and cell-choice
allowance, rounded down. That floor is named over the 2 simulated
decision cells, not as a bound over the widened box, and the
analytic box minimum 0.0461 is a normal approximation
reported beside it, never as decision power. The simulated
normal-approximation maximum over the named scenarios stays
0.899 and the homogeneous independent scenario stays 0.876, each
named as normal approximation in the same sentence as its number.
Anyone quoting 1 power number for this experiment must
name its scenario, its approximation or decision, and its cell
in the same sentence.

Read that table honestly. 120 tasks can detect a +10pp package
effect with normal-approximation power 0.876 in the homogeneous
independent scenario, BCa decision power 0.0357 in the widened
box worst cell and a planning floor of 0.024 over the 2 named
decision cells, not a promise about this grid. It
cannot prove an effect above +10pp unless the true effect is near
+20pp, and it cannot establish equivalence within plus/minus 5pp:
power about 0.007 when the true effect is zero for the primary
90 percent interval rule, and 0.000 for the secondary 95 percent
interval rule at 120 tasks. Secondary equivalence needs about
547 tasks for 80 percent power at true zero by the formula
ceiling of ((1.96 + 1.281552) times sd at delta zero divided by
0.05) squared; simulation, seed 20261232, gives 95 percent
interval equivalence power 0.000 at 120 tasks, 0.313 at 291,
0.663 at 446, 0.800 at 547 and 0.850 at 600 tasks. Anyone who
needs the practical-size or equivalence claim must fund the larger
grid in a new version before data, not reinterpret this one
afterwards.

The decision and its simulation are the same decision in v11.
The interval method is frozen at 2000 bootstrap replicates, seed
20261230, numpy default_rng PCG64, resampling tasks with
replacement inside each category in the order EXTERNAL, LOCAL,
TRAP, NO-SOURCE, index draws by rng.integers per category, the
equal-category-weight mean recomputed per replicate, jackknife
acceleration over the analysis-set tasks, the proportion of
replicates below the estimate clipped to 1 divided by 4000 and
1 minus 1 divided by 4000, the BCa alpha from the normal quantile
formula in the power code, and the interval bound at sorted
replicate position int of alpha times 1999, clipped to the
replicate range. The analysis code implements exactly that
algorithm, the same function the power simulation runs, and a
conformance receipt on a frozen corpus of task differences sits
in the freeze list; an analysis implementation that differs in
generator, draw order, clipping or position rule is a different
decision and does not freeze. The price is named in the same
breath: 2000 replicates carry Monte Carlo error inside the
interval itself, of order 1 divided by the square root of 2000
on the alpha scale, and every reported interval states its
replicate count beside it. Power is computed by
power-simulation-v11.py: the v10 cells reproduce cell for cell,
and the decision simulation adds 4 interior cells to the 2
analytic worst cells, 6 decision cells in total, 4000 trials and
2000 bootstrap replicates per trial, seed 20261237, each cell
with its Monte Carlo standard error reported. The interior cells
sit between the grid points the v10 floor never simulated:
baseline sd 0.215 between 0.18 and 0.25, arm noise sd 0.10
between 0 and 0.20, run correlation 0.75 and 0.5, and baseline
means between the 0.05 grid points. The planning floor for
detecting a mean +10pp package effect at 120 tasks is 0.024:
the smallest BCa decision power of the 6 named cells,
0.0345, minus a 0.010 Monte Carlo and cell-choice allowance,
rounded down. That floor is named over the 6 simulated decision
cells, not as a bound over the widened box, and the analytic box
minimum 0.0461, the v10 floor 0.024 over 2 cells and the v9
floor 0.038 are history beside it, never quoted as the planning
floor or as decision power. Anyone quoting 1 power number for
this experiment must name its scenario, its approximation or
decision, and its cell in the same sentence.

## Decision rules: exactly one label, by construction

Practical threshold 10pp and equivalence margin 5pp, fixed before
data. Let lo95 and hi95 be the BCa 95 percent interval bounds and
lo90 and hi90 the BCa 90 percent bounds, in percentage points.
Equivalence holds, for the primary contrast, when lo90 is at
least -5 and hi90 is at most +5. Secondary equivalence uses the
95 percent interval rule in the split-family paragraph below.
Apply the rules in this order and stop at the first that matches.
The order is the partition: every interval matches exactly one rule,
including the overlap cases that broke v3.

1. Practical superiority: lo95 above +10. This proves size, not
   only sign.
2. Detected but within the equivalence margin: lo95 above 0 and
   equivalence holds. Example: 95 percent interval +1 to +4. The
   effect is detected and smaller than the margin; both halves of
   that sentence must be reported.
3. Detected, size not proven practical: lo95 above 0 and at most
   +10, and equivalence does not hold. Report lo95
   as the smallest effect the data support at this confidence.
4. Harm but within the equivalence margin: hi95 below 0 and
   equivalence holds. Example: 95 percent interval -4 to -1.
5. Harm: hi95 below 0 and equivalence does not hold. A is worse on that contrast, no rescue by
   secondary outcomes.
6. Equivalence within 5pp: equivalence holds and the 95 percent
   interval includes 0. A null result is never equivalence without
   this rule matching.
7. Bounded non-detection: anything else. Report both bounds as the
   largest benefit and largest harm not ruled out.

Boundary conventions: lo95 exactly 0 is not detected, hi95 exactly
0 is not harm, lo95 exactly +10 is not practical superiority, and
the equivalence bounds -5 and +5 are inclusive.

Primary contrast first, labelled by the partition alone, with
equivalence by the 90 percent interval rule above. The two
secondary contrasts use 2 claim families, frozen here, because one
gate cannot serve both claim types: at delta zero a raw p-value at
most 0.05 and 90 percent equivalence co-occur in 0.0000 of
40000 simulated trials at 120 tasks and 0.0000 at 446 tasks, seed
20261233, normal approximation to the permutation p named as an
approximation, while equivalence alone holds in 0.006 and 0.799.
Gating equivalence on the difference test deletes the label
exactly where equivalence is true. Family 1, detection,
practical-size and harm claims, partition rules 1, 3 and 5 and
the detected or harm half of rules 2 and 4: Holm-adjusted
sign-flip permutation p-value at most 0.05 is required, and above
0.05 that claim is not confirmed after Holm, whatever the interval
says. Family 2, equivalence claims, rule 6 and the within-margin
half of rules 2 and 4: Bonferroni TOST across the 2 secondary
contrasts, alpha 0.025 each, operationalised as the whole BCa
95 percent interval inside -5 to +5pp, never gated by the
difference-test p-value. Secondary labels are assigned in this
order, exactly one label per contrast, and the order is a partition
over interval position and Holm outcome, checked cell by cell:
inside the margin or not, excluding 0 or straddling 0, Holm
rejecting or not, every combination lands in exactly 1 branch
below. First, if the 95 percent interval lies inside -5 to +5pp:
rule 2 if lo95 is above 0 and Holm rejects, rule 4 if hi95 is
below 0 and Holm rejects, and otherwise rule 6 equivalence within
5pp, named exactly equivalence
within 5pp with detection not confirmed after Holm or
equivalence within 5pp with harm not confirmed after Holm
when the 95 percent interval excludes 0 but Holm does not
reject; no beside-it phrase is appended at report time. Second, if the 95 percent interval is not inside the
margin, excludes 0 and Holm rejects: rule 1, 3 or 5 by the
partition. Third, if the 95 percent interval is not inside the
margin, straddles 0, that is lo95 at most 0 and hi95 at least 0,
for example -6 to +1 or -1 to +6, and Holm rejects: discordant
Holm and interval, Holm rejects the difference test while the
interval confirms neither sign nor size, no detection, harm,
practical-size or equivalence claim, interval and both bounds
reported, and the Manski bounds reported beside it without
changing the label, because the label claims no sign for bounds to
contradict. Fourth, if Holm does not reject and equivalence does
not hold, straddling or excluding 0: not confirmed after Holm,
interval reported descriptively, bounds named as in rule 7. Each family
controls its own claim type at 0.05; no joint family-wise claim
across both families may be made. At 120 tasks secondary
equivalence power is 0.000, so rule 6 on a secondary contrast is
logically reachable and honestly near-impossible in this grid
size; that is a power fact, not a precedence trick.
Cost, block rate, abstention, false-answer rate, released-answer
accuracy, safe non-answer rate, answer-only correctness, gate
conversion, gate inconsistency and false PASS and false FAIL rates
are descriptive with the frozen percentile bootstrap intervals
defined in the grid section, on the analysis set.

## Stop criteria, incomplete grid, cost

No optional stopping for efficacy, no interim efficacy peeking.
A run stops at tool budget 3, wall cap 600s, or schema failure as
above. Pause the whole grid only for harness defect or provenance
deviations over 5 percent of runs, gold leak into prompts,
instruction mismatch over 10 percent, gate inconsistency over
5 percent of A and D runs, model version change, any change to a
frozen environment item (prompt template, tool lists, harness code,
scorer code or version, analysis code), or labelling agreement
below the frozen threshold. Fixing any of these
requires a new version; earlier runs become pilot and are not
pooled. Harness health checks use completion, schema and provenance
rates only, blind to correctness by arm.

Incomplete grid rule, missingness sensitivity and analysis set,
frozen together. A run is missing only after the frozen retry rule
is exhausted, and retry cannot select among attempts. Retry is of
the whole run, never of a stage: a run is retried at most 2 times
in the same schedule position only when the provider or harness
returns a transport failure that states generation never started
for the run and no output tokens were received, each attempt
recorded with timestamps, error code and token counts. Once any
call of the run has a receipt, call 1 in A and D included, no
retry exists: a transport failure on call 2 after a call 1 receipt
makes the run missing at once, and the frozen draft is never
reused under a retried second call and never redrawn under a
retried first call, because either choice selects. A timeout is
never retried, with or without tokens received, and a failure after
generation started is never retried; the run is missing at once,
because a slow attempt replaced by a fast one is selection even
when no tokens had returned yet. Only then is the run missing with
a reason code from the frozen list provider_error, harness_error,
timeout or unlabelled. Attempt counts and retry counts are reported
per arm and category with denominators, and a sensitivity label is
computed counting every retried run as missing under the overlay
table below; the overlay order decides the final label and both
labels are reported. A schema failure is never missing; it is
incorrect and stays in the denominator. A task is complete only if
all 4 arms and all 3 runs per arm are present and labelled; a task
with any missing or unlabelled run is incomplete, full stop.
Decision labels may be assigned only if at least 108 of 120 tasks
are complete and at least 27 of 30 tasks are complete in every
category. Those thresholds are necessary, never sufficient, because
arm-dependent missingness under them can move the estimate more
than the effect being claimed. The analysis set is exactly the
complete tasks, with equal category weights as defined in the grid
section, and every decision interval, permutation p-value and
secondary outcome is computed on that set. Below either threshold,
results are descriptive with denominators and no label is assigned
to any contrast.

Missingness sensitivity is frozen and gates every label. For each
contrast, 3 quantities are computed on all 120 tasks with equal
category weights, observed runs always kept as observed. First,
the missing-counted-incorrect point estimate, denominator
1440 runs, missing count reported per arm, category and reason
code. Second, Manski bounds: every missing run is imputed 0 for
the bound that minimises the contrast and 1 for the bound that
maximises it, arm by arm, so the bounds are the widest point
estimates compatible with the observed runs and no missingness
assumption at all. Third, the available-run estimate over tasks
with at least 1 observed run in each compared arm, task mean over
observed runs. The construction that forces this rule is in the
power code: 108 complete tasks at difference 0 and 12 incomplete
tasks each missing 1 arm A run with observed A mean 0 and B mean 1
gives complete-case estimate 0pp, missing share 0.83 percent,
missing-counted-incorrect estimate -10pp and Manski bounds -10pp
to -6.667pp, so the complete-case label and the bounds point in
opposite directions. Label robustness is applied per contrast after the partition and
family rules, by the single overlay table in the paragraph below
and by no other robustness rule,
with the complete-case interval and all 3 sensitivity quantities
reported with denominators. Bounded non-detection, not-confirmed and
discordant Holm and interval labels are unchanged by the bounds
and report them beside the interval. The same bounds are reported
beside every secondary outcome under the secondary-outcome rule
above, so the gate numbers cannot be explained by figures the
bounds never touched. Missingness is also reported as its own outcome: missing
rate per arm and category with denominators, and the largest
arm-pair missing-rate difference in percentage points, descriptive,
never a test that licenses ignoring the bounds. Power at the
108-task floor is lower than the 120-task table, and reports at
the floor must say so instead of quoting the table.
The overlays apply by 1 frozen table and produce exactly 1 final
label. There is no separate label robustness rule in v10; this table
is the only overlay rule, in the text and in the plan. Step 1: the
partition and family rules give the base label. Step 2: the Manski
table downgrades it, decided by the Manski bounds and the
missing-counted-incorrect estimate on all 120 tasks with equal
category weights, observed runs kept as observed. Practical
superiority stays practical superiority only if the lower bound is
above +10pp; it falls to detected size not proven practical
if the lower bound is above 0 but not above +10pp and the
missing-counted-incorrect estimate is positive; otherwise it
falls to inconclusive under arm-dependent missingness.
Detected size not proven practical and detected but within
the equivalence margin stay only if the lower bound is above
0 and the missing-counted-incorrect estimate is positive;
otherwise inconclusive under arm-dependent missingness. Harm is
symmetric on the upper bound and a negative estimate. Equivalence
stays equivalence only if both bounds lie inside -5 to +5pp;
otherwise inconclusive under arm-dependent missingness. A
within-margin detection or harm is decided by the margin first: if
both bounds lie inside -5 to +5pp, the equivalence half stands and
the label is equivalence within 5pp with the sign not confirmed
whenever the sign half falls, lower bound not above 0, upper bound
not below 0, or missing-counted-incorrect estimate of opposite or
zero sign, and it keeps its within-margin detection or harm label
only when the sign half also stands; if either bound leaves -5 to
+5pp, the label is inconclusive under arm-dependent missingness,
whatever the sign half does. So bounds of -1 to +4pp with estimate
-0.5pp on a within-margin detection give equivalence with the sign
not confirmed, by this table and by no other rule. Non-claim
labels, bounded non-detection, not confirmed after Holm and
discordant Holm and interval, are unchanged by step 2 and report
the bounds beside the interval. Step 3: retry sensitivity
recomputes the step 2 table on the same base label, with every
retried run counted as missing in addition to the missing runs,
bounds and missing-counted-incorrect estimate recomputed on all
120 tasks the same way; the base interval is never recomputed on a
smaller complete set. Step 3 is a total function applied in this frozen order, and
exactly 1 branch fires. Branch 1: a non-claim base label is
unchanged. Branch 2: if the step 3 label equals the step 2 label,
that label is final, including when both are inconclusive under
arm-dependent missingness, because retry sensitivity changed
nothing beyond what missingness already changed. Branch 3: if
step 2 is inconclusive under arm-dependent missingness and step 3
differs from step 2, the final label is the single combined
label inconclusive under arm-dependent missingness and retry
selection, whatever claim step 3 names. Branch 4: if step 2 is a
claim label and step 3 is inconclusive under arm-dependent
missingness, the final label is inconclusive under retry
selection. Branch 5: if step 2 and step 3 are different claim
labels, the final label is inconclusive under retry selection.
Step 3 never resurrects a label step 2 removed, and no branch
compares step 3 with the base label. The base label, the step 2 label, the
step 3 label and the final label are all reported, so the downgrade
path is visible and exactly 1 label is ever assigned.

Cost is measured by machines or not at all. Tokens from the
provider, wall seconds and tool calls from harness logs,
human_minutes from timestamped labelling and adjudication system
logs. Hand-entered cost values are invalid: the field is set missing,
the run is a deviation, and the value is never used. Cost per
correct answer per arm equals arm total divided by arm correct
count, per cost type separately, never blended into one money number
without stated prices. Its interval is the percentile 95 percent interval from the same
stratified task bootstrap, recomputing the ratio inside each
replicate; if the
correct count is 0 in a replicate, that replicate is dropped and
the dropped share is reported. Zero correct in the data means
undefined; report total cost with a 0 denominator. Blocked and
abstained runs count in cost.

Label classes are frozen in v12, so step 3 is a total
function on every label the protocol produces, with no label
outside the table. Claim labels are exactly: practical
superiority, detected but within the equivalence margin,
detected size not proven practical, harm but within the
equivalence margin, harm, equivalence within 5pp,
equivalence within 5pp with the sign not confirmed,
equivalence within 5pp with detection not confirmed after
Holm, and equivalence within 5pp with harm not confirmed
after Holm. Non-claim labels are exactly: bounded
non-detection, not confirmed after Holm, and discordant Holm
and interval. Inconclusive labels are exactly: inconclusive
under arm-dependent missingness, inconclusive under retry
selection, and inconclusive under arm-dependent missingness
and retry selection. Bare detected is never produced:
practical superiority falling at step 2 falls to detected
size not proven practical by name, and a bare detected string
anywhere is a protocol deviation. The same table stands in
the plan, every producible label sits in exactly 1 class,
and a label outside the table is a protocol deviation, never
assigned by analogy. Step 3 branches then decide every
combination: a non-claim base label is unchanged; equal
step 2 and step 3 labels give that label; step 2
inconclusive with step 3 different gives the combined label
inconclusive under arm-dependent missingness and retry
selection; step 2 a claim label with step 3 inconclusive
gives inconclusive under retry selection, including step 2
equivalence with the sign not confirmed; and 2 different
claim labels give inconclusive under retry selection,
including detected within the margin against equivalence
with the sign not confirmed. No combination is left to a
reader classifying a label by feel, and the base, step 2,
step 3 and final labels are all reported.

## Pilot record, ceiling, no efficacy claim

Model pilot on the v2 tasks, 16 tasks, 1 run per arm, substring
scoring: A 16/16, B 16/16, C 16/16, D 12/16, with D at 0/4 in
NO-SOURCE and 4/4 in each other category. This is a ceiling pilot.
The gold answer stood verbatim in the packet in 12 of 16 tasks, the
arms left no model identifier, prompt hash, token count or
transcript, verdict strings fell outside the frozen enum, and
scoring counted gold as a substring of the answer. "Same model all
arms" is unverifiable from those artefacts. The pilot shows the v2
tasks do not discriminate A, B and C and that D as then written did
not abstain without a source. It is not evidence that any arm is
better, equal or worse, and it must not be pooled with v10 data.
The deterministic harness pilot (A 16/16, B, C, D 8/16) shows only
that scoring code runs; its differences are true by construction.

State on 2026-12-30, named as state and never as an efficacy
result: no confirmatory task set exists yet under v12. The
candidate task pool v1 reached a ceiling of 40 of 40 correct in
all 4 arms in calibration and was rejected for the grid, because
a ceiling shows no difference between arms and proves neither
equality nor superiority. A candidate pool v2 is in build. Neither
pool is confirmatory data, and no sentence in this protocol
claims research-first works, fails or equals a control.

State of the benchmark v3 pilot and the packet ceiling on
2026-12-30, named as state and never as an efficacy result. The
benchmark v3 pilot exists as 16 briefs, 4 per hidden category,
with a blind rubric of 0 to 2 on 4 quality dimensions, quality
sum 0 to 8 and cost outside the quality sum; practitioner
artefact fit is PASS 16 of 16 after fix10, with UNCERTAIN 0
of 16 and FAIL 0 of 16, against 12 of 16 before fix10; gold
dossier sealed 0 of 16, the dossier design exists as a design
only, human labellers calibrated 0, task file
benchmark-v3-pilot-tasks.json sha256
caa51b21ef43925fe0c216bc7cc8187b44525edb11803f3b8cca2cbd68517867
and rubric benchmark-v3-rubric.json sha256
e6eb3357a921f3fe7f1da29519aa586ee91cb20e87d09f65fb9f703b88921b9e,
and no arm has run on it, so the planned pilot of 16 tasks,
4 arms and 64 artefacts
has not happened and proves nothing about any arm. The
packet ceiling stands as measured: in the v2 model pilot the gold
answer stood verbatim in the packet in 12 of 16 tasks and arms A,
B and C all scored 16 of 16, and the candidate pool v1 reached
40 of 40 correct in all 4 arms in calibration and was rejected
for the grid. A ceiling shows the tasks do not discriminate; it
proves neither equality nor superiority, and no confirmatory task
set exists yet under v12.
