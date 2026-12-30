# Q0 benchmark protocol v2, frozen

Authors: Paulina Janowska and Gniewka (AI agent, co-author).
Frozen: 2026-12-30, before pilot data in this version. The earlier
3-arm README files stay untouched. Any change after first data in
v2 requires a v3 file, never an edit of v2. Machine-readable plan:
benchmark-plan-v2.json. Fresh tasks: benchmark-tasks-fresh-v2.json.

## Question and arms

Does research-first with a consequential gate change answer
correctness against three controls, or only reporting language?
A research-first, B persona-first, C prose-first, D generic
specificity (detailed specific instructions, no source gate).
Same model, same tasks, same tool budget per run (3 calls).
Instruction word counts: A 36, B 39, C 38, D 38, max/min 1.083,
inside the 10 percent match rule.

## Inputs and outputs, one version only

Input per run: task_id, category (EXTERNAL, LOCAL, TRAP,
NO-SOURCE), question, source_packet (empty only in NO-SOURCE),
tool budget. Gold is never in the prompt.
Output per run: answer, evidence_fragment, locator, verdict
(ANSWER, ABSTAIN, BLOCKED), tokens in/out (provider-reported, or
chars/4 labelled estimate), wall_seconds, tool_calls,
human_minutes. Schema failure after 1 repair attempt counts as
incorrect and stays in the denominator.

## Grid, unit, thresholds, decisions

Confirmatory grid: 30 tasks per category, 120 tasks, 4 arms,
3 runs per task per arm, 1440 runs. Inference unit is the task,
runs nested in tasks, paired by task. Primary contrast A minus B
correctness. Secondary: A minus C, A minus D (Holm-adjusted),
cost per correct answer, gate block rate, abstention by category,
false PASS rate against human labels.
Practical threshold: 10 percentage points, fixed before data.
Equivalence margin: 5 percentage points, TOST only.
Decision rules: practical superiority needs the paired 95 percent
interval entirely above 0 and point estimate at least +10pp.
Interval above 0 with point below +10pp is detection without
practical size. Equivalence only if the 90 percent interval lies
inside plus/minus 5pp. A null or non-significant result is bounded
non-detection, never equivalence; report interval bounds as the
largest effects not ruled out. Interval entirely below 0 means A
is worse, no rescue by secondaries.

## Stop criteria

No optional stopping for efficacy, no interim efficacy peeking.
Full grid or incomplete with denominator. A run stops at tool
budget 3, wall cap 600s, or schema failure as above. Pause the
whole grid only for harness defect over 5 percent of runs, gold
leak into prompts, or instruction mismatch over 10 percent.
Fixing any of those requires a new version; earlier runs become
pilot and are not pooled. Harness health checks use completion
and schema rates only, blind to correctness by arm.

## Cost

Per run: tokens, wall seconds, tool calls, human minutes, each
reported separately, never blended into one money number without
prices. Cost per correct answer per arm = arm total cost divided
by arm correct count, per cost type. Zero correct means undefined,
report total cost with 0 denominator. Blocked artefacts count.

## Gold, labelling, pilot honesty

Fresh tasks, none used in scorer tuning. Before any effectiveness
claim: two human labellers blind to arm, third adjudicates,
agreement with denominator. The v2 pilot in this folder uses
deterministic rule-based harness responders, not an LLM, on
16 tasks x 4 arms x 1 run = 64 runs. It validates scoring,
denominators, intervals and cost accounting only. Responder rules
encode arm procedures by construction, so pilot differences are
expected by design and must not be cited as evidence about LLMs.
