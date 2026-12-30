#!/usr/bin/env python3
"""Power simulation for Q0 protocol v4. Stdout is JSON.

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
  Cells are simulated in the order printed below, all from the one
  seeded generator, so rerunning this file reproduces every number.
"""
import json
import math

import numpy as np

SEED = 20261230
TRIALS = 40000
RUNS_PER_ARM = 3
Z95 = 1.96
Z90 = 1.644854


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


def main():
    rng = np.random.default_rng(SEED)
    main_table = [simulate(rng, 120, 0.65, 0.18, d)
                  for d in (0.0, 0.05, 0.10, 0.15, 0.20)]
    sensitivity = [simulate(rng, 120, m, 0.18, 0.10) for m in (0.50, 0.80)]
    per_category = [simulate(rng, 30, 0.65, 0.18, d) for d in (0.10, 0.20)]
    sd_diff = main_table[2]["task_diff_sd_pp"] / 100.0
    z_power80 = 0.841621
    analytic = {
        "task_diff_sd_pp_at_delta_10pp": main_table[2]["task_diff_sd_pp"],
        "se_pp_at_120_tasks": round(sd_diff / math.sqrt(120) * 100, 2),
        "half_width_95_pp_at_120_tasks": round(
            Z95 * sd_diff / math.sqrt(120) * 100, 2),
        "tasks_80pct_detect_10pp": math.ceil(
            ((Z95 + z_power80) * sd_diff / 0.10) ** 2),
        "tasks_80pct_detect_5pp_or_prove_above_10pp_if_true_15pp": math.ceil(
            ((Z95 + z_power80) * sd_diff / 0.05) ** 2),
        "tasks_80pct_equivalence_5pp_if_true_0_approx": math.ceil(
            ((Z90 + z_power80) * sd_diff / 0.05) ** 2),
    }
    print(json.dumps({
        "seed": SEED,
        "trials_per_cell": TRIALS,
        "numpy_version": np.__version__,
        "main_table_120_tasks": main_table,
        "sensitivity_detect_10pp": sensitivity,
        "per_category_30_tasks": per_category,
        "analytic_check": analytic,
    }, indent=2))


if __name__ == "__main__":
    main()
