# OR-Tools CP-SAT rater recruitment schedule and budget options, protocol v13, 2026-12-31

Tranche 11. Simulation and pricing for sections 5 to 7 of
`PROTOCOL-v13-EN.md`, not a real recruitment, not confirmatory data, and
no protocol or manuscript file was edited. Protocol inputs, all unfrozen
proposals: 16 raters, 78 records each, 1248 ratings, 4 minutes per label,
recruitment window elapsed h 4-28, rating window h 28-76. Assumptions
added here and labelled: one paid 60 minute coordinator-led onboarding per
rater, rating split into 3 sessions of 104 minutes, at most 8 raters
rating concurrently, coordinator onboards one rater at a time, and
synthetic availability windows seeded 20261231 (3 windows of 4 h in the
recruitment phase, 4 windows of 8 h in the rating phase per rater). The
windows are not real people; 16 slots do not prove 16 different people,
and recruitment yield is priced separately below, not modelled as solved.

## Schedule result

CP-SAT (OR-Tools 9.15.6755, 8 workers, seed 20261231) status
**OPTIMAL**, objective 277212060 equals best bound
277212060, wall time 0.149 s, 18
branches, 0 conflicts. The objective is lexicographic:
rating makespan first, then the sum of onboarding end times. Optimal
makespan is 46.20 h elapsed, inside the h 76 deadline,
and the last onboarding ends at 21.00 h,
inside the h 28 recruitment deadline. OPTIMAL is a statement about this
model on synthetic windows, not about real recruits showing up.

Greedy earliest-fit on a 15 minute grid, raters in slot order, same
windows and caps: feasible, makespan 46.23 h, last onboarding ends 22.00 h. Greedy essentially ties CP-SAT here,
so as in section 6 the value is the proof that no schedule beats the
makespan under these windows, plus infeasibility proofs in the
sensitivity rows, not a better schedule. The makespan objective
front-loads sessions into the earliest windows; the slack against the
h 76 deadline is availability-driven in this simulation, and spreading
work for fatigue or dropout cover is not modelled.

| slot | onboarding, elapsed h | rating sessions, elapsed h |
|---|---|---|
| R01 | 14.00-15.00 | 32.73-34.47, 34.47-36.20, 31.00-32.73 |
| R02 | 10.00-11.00 | 28.00-29.73, 29.73-31.47, 34.20-35.93 |
| R03 | 20.00-21.00 | 35.00-36.73, 36.73-38.47, 38.47-40.20 |
| R04 | 9.00-10.00 | 36.00-37.73, 37.73-39.47, 39.47-41.20 |
| R05 | 17.00-18.00 | 41.00-42.73, 42.73-44.47, 44.47-46.20 |
| R06 | 16.00-17.00 | 31.00-32.73, 32.73-34.47, 34.47-36.20 |
| R07 | 13.00-14.00 | 40.00-41.73, 43.47-45.20, 41.73-43.47 |
| R08 | 5.00-6.00 | 29.00-30.73, 30.73-32.47, 32.47-34.20 |
| R09 | 11.00-12.00 | 29.00-30.73, 30.73-32.47, 32.47-34.20 |
| R10 | 8.00-9.00 | 34.20-35.93, 30.73-32.47, 29.00-30.73 |
| R11 | 15.00-16.00 | 39.73-41.47, 41.47-43.20, 38.00-39.73 |
| R12 | 12.00-13.00 | 33.00-34.73, 34.73-36.47, 36.47-38.20 |
| R13 | 4.00-5.00 | 29.00-30.73, 30.73-32.47, 32.47-34.20 |
| R14 | 18.00-19.00 | 42.73-44.47, 44.47-46.20, 41.00-42.73 |
| R15 | 6.00-7.00 | 29.00-30.73, 33.20-34.93, 31.47-33.20 |
| R16 | 7.00-8.00 | 29.00-30.73, 30.73-32.47, 32.47-34.20 |

Sensitivity, each re-solved with CP-SAT:

| scenario | status | makespan h | last onboarding h |
|---|---|---:|---:|
| rating_window_24h | OPTIMAL | 46.20 | 21.00 |
| rating_window_72h | OPTIMAL | 46.20 | 21.00 |
| onboarding_30min | OPTIMAL | 46.20 | 20.50 |
| onboarding_120min | INFEASIBLE | - | - |
| coordinator_cap_2 | OPTIMAL | 46.20 | 21.00 |
| min_per_label_2 | OPTIMAL | 43.60 | 21.00 |
| min_per_label_6 | OPTIMAL | 48.80 | 21.00 |
| recruitment_slip_to_h36 | OPTIMAL | 46.20 | 21.00 |

Only the 120 minute onboarding row binds among these single changes:
16 raters times 2 coordinator hours is 32 h against the 24 h recruitment
window, proved INFEASIBLE with 1 coordinator, while a second coordinator,
a 24 h rating window and a recruitment deadline relaxed to h 36 keep the
same optimal makespan, and 2 or 6 minutes per label move it to 43.60 h
and 48.80 h. The slip row keeps availability windows drawn inside
h 4-28 and rating starting at h 28, and the 72 h rating row keeps windows
drawn inside h 28-76, so neither models the change its name suggests.
The schedule is slack; coordinator onboarding capacity and the pay rate
are the binding quantities. The model also gives the coordinator to
onboarding alone, while the protocol schedule table assigns the
coordinator to task pool building at h 4-16 and gold sealing at h 16-19,
so this schedule needs a separate or rescheduled coordinator inside
that protocol.

## Cost: what the 10/50/200 PLN options do and do not cap

Paid human time for the 16 raters is schedule-invariant at fixed
headcount and load: rating 83.2 h plus onboarding
16.0 h is 99.2 h however the
sessions are arranged, so no schedule makes labelling cheaper; only the
rate, the headcount, the minutes per label or unpaid onboarding move it.
Adjudication is a separate pool of 4 in the protocol and is priced, not
scheduled here: at split rates 10/20/30 percent it is
62/125/187
records, 4.13/8.33/12.47
rating hours plus 4.0 h of
pool onboarding at the same 60 minute assumption.

Section 7 scopes the 10/50/200 PLN options to incremental cost per
additional correct answer between arms, about 312/1560/6240 PLN of total
incremental spend at 31.2 expected additional correct answers, and
reports labelling cost in total outside the increment because it is
near-equal between arms by construction. Under that reading the schedule
above is feasible under every option and the options bound arm token and
tool spend, not rater pay. Charging rater pay to the increment would be a
category error against the protocol as written.

If the freeze instead redefines an option as a total human-labelling
envelope, the break-even hourly rate for the 16 raters is
3.15/15.73/62.9
PLN/h for the 312/1560/6240 PLN envelopes, or
3.75/18.75/75.0
PLN/h counting rating time only with onboarding unpaid. Re-solving the
schedule with each envelope as a hard budget constraint, at arithmetic
rate scenarios that are not market claims:

| PLN per additional correct | envelope PLN | 10 PLN/h | 25 PLN/h | 50 PLN/h | 75 PLN/h | 100 PLN/h |
|---:|---:|---|---|---|---|---|
| 10 | 312 | INFEASIBLE | INFEASIBLE | INFEASIBLE | INFEASIBLE | INFEASIBLE |
| 50 | 1560 | OPTIMAL | INFEASIBLE | INFEASIBLE | INFEASIBLE | INFEASIBLE |
| 200 | 6240 | OPTIMAL | OPTIMAL | OPTIMAL | INFEASIBLE | INFEASIBLE |

INFEASIBLE there is a proof, not a search failure: fixed paid hours times
the rate already exceeds the envelope, so no arrangement of windows can
fit it. At 50 PLN/h the 16 raters cost 4960.0 PLN,
which is 158.97 PLN per
expected additional correct answer if wrongly charged to the increment,
between the 50 and 200 options; the full rate table is in
`v13-cost-schedule-raw.json`.

Recruitment yield is the unmodelled risk: to confirm 16 raters at
acceptance yields 0.5/0.7/0.9 the coordinator must contact about
32.0/22.9/17.8
people in expectation, before dropout during the 48 h rating window,
which this model does not price or schedule. A reserve rater costs one
onboarding hour plus any rating load actually shifted, and breaks the
equal 78 record load and pair cap of the assignment simulation unless
the assignment is recomputed.

## Files and limits

`v13-cost-schedule.py` is the code, run as
`../../ortools-venv/bin/python v13-cost-schedule.py` from this folder;
`v13-cost-schedule-raw.json` holds every number above, the synthetic
windows and the full schedule. Limits: availability is invented and
seeded; minutes per label, onboarding length, platform cap and all rates
are assumptions or arithmetic scenarios, not measurements or market
evidence; adjudication scheduling, dropout, retraining after a failed
agreement gate and coordinator attention beyond onboarding are not
modelled; and nothing here freezes a budget option, which remains a
decision for the freeze with a currency and price-list date.
