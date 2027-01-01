# Q0 v13 candidate protocol for the section 13 design

EN: `PROTOCOL-v13-EN.md`. PL: `PROTOCOL-v13-PL.md`, with
`README.pl.md` beside this file. Candidate, not frozen; no
confirmatory data exist under it; every open numeric limit is marked
as an unfrozen proposal in both protocol files, and section 15 of
the manuscript reports it in those terms. This is not the section 9
power-repair design that also carried the v13 name; the BCa
simulation requirement belongs to that candidate, while this
protocol uses exact enumeration and Monte Carlo and contains no BCa
simulation. The proposed size is
312 complete pairs, itself an unfrozen proposal.

Power code: `power-simulation-v13.py` (exact enumeration plus
Monte Carlo, seed 20261231). Output: `power-results-v13.json`.
Headline from that execution: 312 complete pairs give exact
detection power 0.8059 to 0.9844 at a 10 percentage point paired
difference across discordant shares 0.40 to 0.20, while the
section 13 combined PASS rule has probability 0.4825 to 0.4894 at
exactly 10 points and 0.9206 to 0.9815 at 15 points. Detection is
the powered quantity. The combined rule cannot reach power 0.80
at exactly 10 points at any n, because the point estimate reaches
10 in about half of runs, so quoting either number alone misstates
the design. Schedule: the recorded OR-Tools CP-SAT makespan of
99 hours in `../ortools/`, cited with its model mismatches, 4 arm
sessions and 2 auditor sessions where this protocol has 2 arms, and
17 jobs counting sessions rather than table rows, not re-solved
here. The 99 hours are elapsed makespan under planning
assumptions, not human hours and not a measured duration.

Assignment simulation, reported in section 17 of the manuscript:
v13-assignment-simulation.py, v13-assignment-results.md,
v13-assignment-results-pl.md, v13-assignment-raw.json and
v13-assignment-simulated.csv sit in this folder. It simulates the
rater assignment, it is not a real assignment and not confirmatory
data: 312 tasks, 624 records, 16 rater slots, 2 raters per record,
78 records per rater, 1248 ratings, pair cap 8, no rater seeing
both arms of one task, lengths bootstrapped from 64 observed
lengths. Solver status OPTIMAL, load spread 1 character, largest
deviation 0.625 characters, where the best feasible randomised
greedy alone gives a spread of 80 characters, and greedy plus
local search reached a spread of 3 characters in both sensitivity
scenarios; the hint came from greedy plus swap local search, so
OPTIMAL is about this model on simulated lengths, not rating
quality. Arm counts per rater run 31 to 45 of 78 against a balanced
39, reported, not enforced, so rater severity is partly confounded
with arm for the paired-difference estimand until the frozen design
bounds imbalance or pre-specifies a rater-effect adjustment or
sensitivity analysis; 16 slots do not prove 16 people; adjudication assignment
is not simulated; human labels remain 0; the frozen run must
recompute on real stripped records.

Cost and schedule simulation, reported in section 18 of the
manuscript: v13-cost-schedule.py, v13-cost-schedule-results.md,
v13-cost-schedule-results-pl.md, v13-cost-schedule-raw.json,
v13-sensitivity.py, v13-sensitivity-results.md,
v13-sensitivity-results-pl.md and v13-sensitivity-raw.json sit
in this folder. It simulates the rater window on synthetic
availability windows with a dedicated onboarding coordinator, which
conflicts with the protocol schedule table unless onboarding gets a
separate or rescheduled coordinator. Solver status OPTIMAL,
makespan 46.20 hours against greedy 46.23 hours, 120 minute
onboarding INFEASIBLE with 1 coordinator, paid rater time 99.2
hours however sessions are arranged. The 18-cell interaction grid
over onboarding 30, 60 and 120 minutes, 1 or 2 coordinators and 2,
4 and 6 minutes per label gives 15 OPTIMAL and 3 INFEASIBLE, the
only infeasible corner being 120 minutes with 1 coordinator, and a
second coordinator changes the makespan by 0.00 hours where 1
coordinator is already feasible. The 10, 50 and 200 PLN options
cap incremental cost per additional correct answer, not total
labelling pay; rate scenarios are arithmetic, not market claims;
recruitment yield, dropout and kappa retraining are not modelled as
solved; human labels remain 0 and no budget option is frozen.

MANIFEST.sha256 at the repository root covers the 58 package files,
not this folder. Package files and q0-experiment/ sit side by side
at the repository root, so the package verification script in the
main README must run on a package-only tree, not on the whole
repository root; SHA256SUMS here covers this folder.
