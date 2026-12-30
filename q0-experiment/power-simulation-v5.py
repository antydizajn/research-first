#!/usr/bin/env python3
"""Power simulation for Q0 protocol v5. Stdout is JSON.

Frozen design choices, named so the table can be recomputed exactly:
- Baseline per-task correctness in arm B: p_B ~ Beta(alpha, beta),
  iid across tasks, with alpha and beta solved from the stated mean
  and standard deviation. Beta support is [0, 1], so no truncation
  of the baseline draw is needed or applied.
- Arm A on the same task: p_A = clip(p_B + delta, 0, 1). The clip
  is the only truncation in the simulation. It bites only when
  p_B + delta exceeds 1, so the realised mean shift is slightly
  below delta at large delta; the realised shift is reported.
- Arms share p_B, which is the only source of cross-arm correlation
  on a task. Conditional on p_B and p_A, the 3 runs per arm are
  independent Bernoulli draws, counted with a binomial draw.
- Decision approximation: task differences d_i, mean plus or minus
  1.96 standard errors for the 95 percent interval and 1.644854
  standard errors for the 90 percent interval. The confirmatory
  BCa bootstrap interval will differ slightly.
- Seed 20261230, numpy default_rng (PCG64), 40000 trials per cell.
  Main, sensitivity and per-category cells are simulated in the
  order printed below, all from the one seeded generator, so the
  main table is identical to v4 cell for cell.
- Analytic task counts use the task-difference standard deviation
  at the delta the count is about, never one sd for every claim:
  detection and proof counts use sd at that delta, and the
  equivalence count uses sd at delta zero. Equivalence within
  5pp at true zero is a TOST statement: the whole 90 percent
  interval must fit inside the margin, so 80 percent power needs
  the 0.90 quantile 1.281552, not the 0.80 quantile 0.841621.
  The v4 formula used 0.841621 with sd at delta +10pp and gave
  291 tasks; that number is retracted. The correct normal
  approximation is ((1.644854 + 1.281552) * sd_at_zero / 0.05)^2,
  about 446 tasks. Two extra simulation cells at 291 and 446
  tasks, delta zero, separate seed 20261231, check the formula
  by simulation instead of trusting the algebra.
"""
import json
import math

import numpy as np

SEED = 20261230
EQUIVALENCE_CHECK_SEED = 20261231
TRIALS = 40000
RUNS_PER_ARM = 3
Z95 = 1.96
Z90 = 1.644854
Z_POWER80 = 0.841621
Z_090 = 1.281552


def beta_params(mean, sd):
    var = sd * sd
    common = mean * (1.0 - mean) / var - 1.0
    return mean * common, (1.0 - mean) * common


def simulate(rng, n_tasks, mean, sd, delta):
    alpha, beta = beta_params(mean, sd)
    p_b = rng.beta(alpha, beta, size=(TRIALS, n_tasks))
    p_a = np.clip(p_b + delta, 0.0, 1.0)
    correct_b = rng.binomial(RUNS_PER_ARM, p_b) / RUNS_PER_ARM
    correct_a = rng.binomial(RUNS_PER_ARM, p_a) / RUNS_PER_ARM
    diff = correct_a - correct_b
    estimate = diff.mean(axis=1)
    se = diff.std(axis=1, ddof=1) / math.sqrt(n_tasks)
    lo95 = estimate - Z95 * se
    hi95 = estimate + Z95 * se
    lo90 = estimate - Z90 * se
    hi90 = estimate + Z90 * se
    return {
        "n_tasks": n_tasks,
        "baseline_mean": mean,
        "baseline_sd": sd,
        "beta_alpha": round(alpha, 6),
        "beta_beta": round(beta, 6),
        "delta_pp": round(delta * 100),
        "realised_mean_shift_pp": round(float((p_a - p_b).mean()) * 100, 3),
        "task_diff_sd_pp": round(float(diff.std()) * 100, 2),
        "detect_above_0": round(float((lo95 > 0).mean()), 3),
        "prove_above_plus10pp": round(float((lo95 > 0.10).mean()), 3),
        "equivalence_within_5pp": round(
            float(((lo90 >= -0.05) & (hi90 <= 0.05)).mean()), 3
        ),
        "harm_below_0": round(float((hi95 < 0).mean()), 3),
    }


def tasks_for(z_sum, sd, distance):
    return math.ceil((z_sum * sd / distance) ** 2)


def main():
    rng = np.random.default_rng(SEED)
    main_table = [simulate(rng, 120, 0.65, 0.18, d)
                  for d in (0.0, 0.05, 0.10, 0.15, 0.20)]
    sensitivity = [simulate(rng, 120, m, 0.18, 0.10) for m in (0.50, 0.80)]
    per_category = [simulate(rng, 30, 0.65, 0.18, d) for d in (0.10, 0.20)]
    sd_at = {row["delta_pp"]: row["task_diff_sd_pp"] / 100.0
             for row in main_table}
    analytic = {
        "task_diff_sd_pp_at_delta_0pp": main_table[0]["task_diff_sd_pp"],
        "task_diff_sd_pp_at_delta_5pp": main_table[1]["task_diff_sd_pp"],
        "task_diff_sd_pp_at_delta_10pp": main_table[2]["task_diff_sd_pp"],
        "task_diff_sd_pp_at_delta_15pp": main_table[3]["task_diff_sd_pp"],
        "se_pp_at_120_tasks_delta_10pp": round(
            sd_at[10] / math.sqrt(120) * 100, 2),
        "half_width_95_pp_at_120_tasks_delta_10pp": round(
            Z95 * sd_at[10] / math.sqrt(120) * 100, 2),
        "tasks_80pct_detect_10pp_sd_at_10pp": tasks_for(
            Z95 + Z_POWER80, sd_at[10], 0.10),
        "tasks_80pct_detect_5pp_sd_at_5pp": tasks_for(
            Z95 + Z_POWER80, sd_at[5], 0.05),
        "tasks_80pct_prove_above_10pp_if_true_15pp_sd_at_15pp": tasks_for(
            Z95 + Z_POWER80, sd_at[15], 0.05),
        "tasks_80pct_equivalence_5pp_if_true_0_sd_at_0pp": tasks_for(
            Z90 + Z_090, sd_at[0], 0.05),
        "equivalence_formula": (
            "ceil(((1.644854 + 1.281552) * sd_at_delta_0 / 0.05)^2); "
            "TOST at true zero, 0.90 quantile, sd at zero. "
            "The v4 count 291 used 0.841621 and sd at delta +10pp "
            "and is retracted."),
        "retracted_v4_tasks_equivalence": 291,
    }
    check_rng = np.random.default_rng(EQUIVALENCE_CHECK_SEED)
    equivalence_check = [
        simulate(check_rng, n, 0.65, 0.18, 0.0) for n in (291, 446)
    ]
    print(json.dumps({
        "seed": SEED,
        "equivalence_check_seed": EQUIVALENCE_CHECK_SEED,
        "trials_per_cell": TRIALS,
        "numpy_version": np.__version__,
        "main_table_120_tasks": main_table,
        "sensitivity_detect_10pp": sensitivity,
        "per_category_30_tasks": per_category,
        "analytic_check": analytic,
        "equivalence_power_check_delta_0": equivalence_check,
    }, indent=2))


if __name__ == "__main__":
    main()
