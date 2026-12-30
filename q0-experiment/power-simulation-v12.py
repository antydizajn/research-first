#!/usr/bin/env python3
"""Power simulation for Q0 protocol v12. Stdout is JSON.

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
- V6 additions, all after the v5 cells in the same seeded stream, so
  the v5 main table is reproduced cell for cell: transport
  sensitivity for the equal-category-weight estimand (heterogeneous
  per-category delta, arm-level noise on top of shared task p,
  baseline sd and mean sensitivity, unequal category baseline
  means), a secondary-equivalence check where the whole 95 percent
  interval must fit inside 5pp (Bonferroni TOST alpha 0.025 per
  secondary contrast, seed 20261232), a joint check that a raw
  two-sided p at most 0.05 almost never coexists with 90 percent
  equivalence at delta zero (seed 20261233, normal approximation to
  the permutation p, named as an approximation), and a deterministic
  arm-dependent-missingness construction with Manski bounds.
  The homogeneous independent-runs table is one scenario, not the
  power of the four-category experiment.
- V7 additions, after every v6 transport cell in the same seeded
  stream, so every v6 cell is reproduced cell for cell: delta
  concentrated in 1 category (40, 0, 0, 0 and 0, 0, 0, 40pp, mean
  nominal +10pp), arm noise sd 0.20, within-task run correlation
  rho 0.5 and rho 1.0 under a mixture model where with probability
  rho the 3 runs of one arm on one task copy 1 shared Bernoulli
  draw and otherwise are independent (pairwise run correlation is
  exactly rho), and 1 combined cell (delta 20, 10, 10, 0pp, arm
  noise sd 0.15, rho 0.5). The planning range in the protocol is
  the minimum to maximum detection power over the full named
  scenario set printed here, baseline mean 0.90 cell included. It
  is the boundary of that named set, not a bound on the grid:
  shapes outside the set can give lower power and no claim covers
  them.
- V8 additions, after every v7 cell in the same seeded stream, so
  every v7 cell is reproduced cell for cell: the full corner grid of
  the named parameter box for a mean +10pp effect, delta shape
  homogeneous 10,10,10,10, concentrated 40,0,0,0, concentrated
  0,0,0,40 or heterogeneous 15,15,5,0pp, baseline mean 0.35, 0.65
  or 0.90 in every category, arm noise sd 0 or 0.20, run correlation
  0, 0.5 or 1.0, 72 corners in all. The planning range printed here
  is the minimum to maximum detection power over the 89 named
  scenarios, the 17 v7 scenarios plus the 72 corners. Combinations
  of concentrated delta, correlation, noise and ceiling baseline are
  inside that range. It is still the boundary of the named set, not
  a bound on the grid: interior parameter values can give lower
  power where clipping makes power non-monotone.
- V9 additions, after every v8 cell in the same seeded stream, so
  every v8 cell is reproduced cell for cell: targeted unequal
  category-baseline cells (the delta-bearing category at the 0.90
  ceiling while the other categories sit at 0.35, 0.50 or 0.65,
  run correlation 0.5 and 1.0, plus arm-noise and baseline-sd 0.25
  variants), because the v8 corner grid held the baseline mean
  equal in every category and unequal baselines fall below its
  floor. V9 also adds a deterministic analytic box grid: category
  baseline means independently from 0.35 to 0.90 in steps of 0.05
  (12 values per category, 20736 baseline vectors), the 4 delta
  shapes, arm noise sd 0 or 0.20, run correlation 0, 0.5 or 1.0
  and baseline sd 0.18 or 0.25, 48 configurations in all. The
  analytic cell power is the normal approximation
  Phi(mu / SE - 1.96) with mu and the task-difference variance
  computed by quadrature over the Beta baseline (split
  Gauss-Legendre with endpoint substitutions, exact for the
  U-shaped Beta at mean 0.90 and sd 0.25) and Gauss-Hermite over
  arm noise; the run-mean variance conditional on the arm
  probability p is p(1-p)(1+2*rho)/3 under the same mixture model.
  The planning floor is the minimum of the simulated named set
  and the analytic box minimum minus a 0.010 approximation
  allowance, rounded down to 3 decimals. It is a floor over that
  named box on a 0.05 baseline grid, not a bound on the grid:
  baseline means outside 0.35 to 0.90, sd above 0.25, noise above
  0.20, delta shapes outside the 4 named shapes and correlation
  shapes outside the mixture model can give lower power.
- V10 additions, after every v9 cell, with the v9 stream untouched
  so every v9 cell is reproduced cell for cell. The analytic box
  is widened per category: baseline mean 0.35 to 0.90 step 0.05,
  baseline sd 0.18 or 0.25 and arm noise sd 0 or 0.20 chosen
  independently in each category, the 4 delta shapes and run
  correlation 0, 0.5 or 1.0. The v9 box held sd and noise equal
  in every category, and the redteam round 8A cell with sd 0.25
  and noise 0 in the delta category and sd 0.18 and noise 0.20
  in the other categories fell below the v9 analytic worst cell.
  V10 also simulates the decision the protocol actually makes,
  a stratified BCa 95 percent interval over tasks, in the
  analytic worst cell of the widened box and in the v9 analytic
  worst cell: 4000 trials, 2000 bootstrap replicates per trial,
  seed 20261237, resampling 30 tasks with replacement inside
  each category, jackknife acceleration over the 120 tasks.
  The planning floor is the smaller BCa decision power of those
  2 named cells minus a 0.010 Monte Carlo and cell-choice
  allowance, rounded down to 3 decimals. It is a floor over
  those named decision cells, not a bound over the widened box:
  the analytic box minimum is a normal approximation, reported
  beside the BCa number, and no sentence may quote the analytic
  minimum or the v9 floor 0.038 as decision power.
- V11 additions, after every v10 cell, with the v10 stream and the
  v10 decision stream untouched, so every v10 cell is reproduced
  cell for cell. Redteam round 9A tranche X failed v10 on 12 of 12
  attacks; X3 was that the simulated decision used 2000 bootstrap
  replicates while the protocol decision named 20000 and no frozen
  BCa implementation. V11 freezes the protocol decision itself at
  2000 replicates with the exact algorithm in decision_bca_cell
  below (stratified resampling inside each category in the order
  EXTERNAL, LOCAL, TRAP, NO-SOURCE, numpy default_rng PCG64,
  rng.integers index draws, jackknife acceleration over the 120
  tasks, proportion below the estimate clipped to 1/(2R) and
  1-1/(2R) with R replicates, BCa alpha from the normal quantile
  formula, lower bound at sorted replicate position
  int(alpha*(R-1)) clipped to the replicate range), so the
  simulation simulates the same decision the protocol makes, at
  the same replicate count. The price is named: 2000 replicates
  carry Monte Carlo error in the interval itself, reported per
  cell. V11 also simulates that decision in 4 interior cells the
  v10 grid never touched: baseline sd 0.215 between 0.18 and 0.25,
  arm noise sd 0.10 between 0 and 0.20, run correlation 0.75 and
  0.5 between the grid points, and baseline means between the
  0.05 grid points. The planning floor is the smallest BCa
  decision power of the 6 named decision cells minus a 0.010
  Monte Carlo and cell-choice allowance, rounded down to
  3 decimals, named over those 6 cells and never as a bound over
  the box. The v10 floor 0.024 over 2 cells and the v9 floor
  0.038 are both retracted as the planning floor; they stay in
  the output as history blocks only.
- V12 note: redteam round 10A tranche X passed the v11 decision
  power claim in its named scope (X3) and failed 10 of 12 attacks
  elsewhere. V12 changes no decision, cell, seed or replicate
  count in this file; the planning floor stays 0.024 over the
  6 named decision cells. Only the version label and the output
  block names move to v12, so every number below reproduces the
  v11 run cell for cell.
"""
import json
import math
from statistics import NormalDist

import numpy as np

SEED = 20261230
EQUIVALENCE_CHECK_SEED = 20261231
SECONDARY_EQUIVALENCE_SEED = 20261232
JOINT_HOLM_EQUIVALENCE_SEED = 20261233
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


def simulate_raw(rng, n_tasks, mean, sd, delta):
    alpha, beta = beta_params(mean, sd)
    p_b = rng.beta(alpha, beta, size=(TRIALS, n_tasks))
    p_a = np.clip(p_b + delta, 0.0, 1.0)
    correct_b = rng.binomial(RUNS_PER_ARM, p_b) / RUNS_PER_ARM
    correct_a = rng.binomial(RUNS_PER_ARM, p_a) / RUNS_PER_ARM
    diff = correct_a - correct_b
    estimate = diff.mean(axis=1)
    se = diff.std(axis=1, ddof=1) / math.sqrt(n_tasks)
    return alpha, beta, p_b, p_a, diff, estimate, se


def simulate(rng, n_tasks, mean, sd, delta):
    alpha, beta, p_b, p_a, diff, estimate, se = simulate_raw(
        rng, n_tasks, mean, sd, delta)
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
        "equivalence_95ci_within_5pp": round(
            float(((lo95 >= -0.05) & (hi95 <= 0.05)).mean()), 3),
    }

def simulate_categories(rng, deltas, means=(0.65, 0.65, 0.65, 0.65),
                        sds=(0.18, 0.18, 0.18, 0.18), arm_noise_sd=0.0,
                        tasks_per_category=30, run_correlation=0.0):
    """Equal-category-weight estimand over 4 categories.

    Arm noise is an independent per task and arm latent shift with
    the stated sd, clipped to 0 to 1, on top of the shared task p.
    It makes the 3 runs of one arm on one task correlated beyond
    the shared p. Category order is EXTERNAL, LOCAL, TRAP,
    NO-SOURCE as listed by the caller.
    """
    estimates = []
    variances = []
    for delta, mean, sd in zip(deltas, means, sds):
        alpha, beta = beta_params(mean, sd)
        p_b = rng.beta(alpha, beta, size=(TRIALS, tasks_per_category))
        if arm_noise_sd:
            p_a = np.clip(
                p_b + delta
                + rng.normal(0.0, arm_noise_sd, size=p_b.shape), 0.0, 1.0)
            p_b_arm = np.clip(
                p_b + rng.normal(0.0, arm_noise_sd, size=p_b.shape),
                0.0, 1.0)
        else:
            p_a = np.clip(p_b + delta, 0.0, 1.0)
            p_b_arm = p_b
        def arm_mean(p):
            if run_correlation:
                shared = rng.binomial(1, p).astype(float)
                indep = rng.binomial(RUNS_PER_ARM, p) / RUNS_PER_ARM
                copy = rng.random(p.shape) < run_correlation
                return np.where(copy, shared, indep)
            return rng.binomial(RUNS_PER_ARM, p) / RUNS_PER_ARM
        diff = arm_mean(p_a) - arm_mean(p_b_arm)
        estimates.append(diff.mean(axis=1))
        variances.append(diff.var(axis=1, ddof=1) / tasks_per_category)
    estimate = np.mean(estimates, axis=0)
    se = np.sqrt(np.sum(variances, axis=0)) / len(deltas)
    lo95 = estimate - Z95 * se
    hi95 = estimate + Z95 * se
    lo90 = estimate - Z90 * se
    hi90 = estimate + Z90 * se
    return {
        "tasks_per_category": tasks_per_category,
        "categories": len(deltas),
        "delta_pp_per_category": [round(d * 100) for d in deltas],
        "baseline_mean_per_category": list(means),
        "baseline_sd_per_category": list(sds),
        "arm_noise_sd": arm_noise_sd,
        "run_correlation": run_correlation,
        "mean_estimate_pp": round(float(estimate.mean()) * 100, 3),
        "detect_above_0": round(float((lo95 > 0).mean()), 3),
        "prove_above_plus10pp": round(float((lo95 > 0.10).mean()), 3),
        "equivalence_within_5pp": round(
            float(((lo90 >= -0.05) & (hi90 <= 0.05)).mean()), 3),
        "equivalence_95ci_within_5pp": round(
            float(((lo95 >= -0.05) & (hi95 <= 0.05)).mean()), 3),
        "harm_below_0": round(float((hi95 < 0).mean()), 3),
    }


def _beta_nodes(mean, sd):
    """Quadrature nodes and weights for p ~ Beta(mean, sd).

    Split at 0.5 with p = 0.5*u^(1/alpha) on the left half and
    1-p = 0.5*u^(1/beta) on the right half, so the endpoint
    singularities of a U-shaped Beta (alpha or beta below 1, as at
    mean 0.90 and sd 0.25) cancel against the Jacobian.
    """
    alpha, beta = beta_params(mean, sd)
    x, w = np.polynomial.legendre.leggauss(160)
    u = (x + 1.0) / 2.0
    w = w / 2.0
    log_norm = (math.lgamma(alpha) + math.lgamma(beta)
                - math.lgamma(alpha + beta))
    p_left = 0.5 * u ** (1.0 / alpha)
    log_w_left = ((alpha - 1.0) * np.log(p_left)
                  + (beta - 1.0) * np.log(1.0 - p_left) - log_norm
                  + math.log(0.5 / alpha)
                  + (1.0 / alpha - 1.0) * np.log(u))
    q_right = 0.5 * u ** (1.0 / beta)
    p_right = 1.0 - q_right
    log_w_right = ((alpha - 1.0) * np.log(p_right)
                   + (beta - 1.0) * np.log(q_right) - log_norm
                   + math.log(0.5 / beta)
                   + (1.0 / beta - 1.0) * np.log(u))
    nodes = np.concatenate([p_left, p_right])
    weights = np.concatenate([w * np.exp(log_w_left),
                              w * np.exp(log_w_right)])
    return nodes, weights / weights.sum()


def _category_moments(mean, sd, delta, arm_noise_sd, run_correlation):
    """Mean and variance of 1 task difference in 1 category.

    Same model as simulate_categories: shared Beta baseline,
    p_A = clip(p + delta + arm noise), p_B = clip(p + arm noise),
    3 runs per arm under the copy-with-probability-rho mixture,
    whose conditional run-mean variance is p(1-p)(1+2*rho)/3.
    """
    p, weights = _beta_nodes(mean, sd)
    if arm_noise_sd:
        x, w = np.polynomial.hermite_e.hermegauss(25)
        w = w / w.sum()
        p_a = np.clip(p[:, None] + delta + arm_noise_sd * x[None, :],
                      0.0, 1.0)
        p_b = np.clip(p[:, None] + arm_noise_sd * x[None, :], 0.0, 1.0)
        mean_a_by_p = np.sum(w * p_a, axis=1)
        mean_b_by_p = np.sum(w * p_b, axis=1)
        e_a = float(np.sum(weights * mean_a_by_p))
        e_b = float(np.sum(weights * mean_b_by_p))
        e_a2 = float(np.sum(weights * np.sum(w * p_a ** 2, axis=1)))
        e_b2 = float(np.sum(weights * np.sum(w * p_b ** 2, axis=1)))
        e_ab = float(np.sum(weights * mean_a_by_p * mean_b_by_p))
        run_var = float(np.sum(weights * (
            np.sum(w * p_a * (1.0 - p_a), axis=1)
            + np.sum(w * p_b * (1.0 - p_b), axis=1))))
    else:
        p_a = np.clip(p + delta, 0.0, 1.0)
        p_b = p
        e_a = float(np.sum(weights * p_a))
        e_b = float(np.sum(weights * p_b))
        e_a2 = float(np.sum(weights * p_a ** 2))
        e_b2 = float(np.sum(weights * p_b ** 2))
        e_ab = float(np.sum(weights * p_a * p_b))
        run_var = float(np.sum(weights * (
            p_a * (1.0 - p_a) + p_b * (1.0 - p_b))))
    run_var *= (1.0 + 2.0 * run_correlation) / RUNS_PER_ARM
    mu = e_a - e_b
    var = ((e_a2 - e_a ** 2) + (e_b2 - e_b ** 2)
           - 2.0 * (e_ab - e_a * e_b) + run_var)
    return mu, var


def analytic_box_grid():
    """Worst analytic detection power over the named v9 box.

    Category baseline means independently 0.35 to 0.90 step 0.05,
    4 delta shapes, arm noise sd 0 or 0.20, run correlation 0,
    0.5 or 1.0, baseline sd 0.18 or 0.25. Equal category weights,
    30 tasks per category. Power is Phi(mu / SE - 1.96).
    """
    shapes = {
        "homogeneous_10_10_10_10pp": (0.10, 0.10, 0.10, 0.10),
        "concentrated_40_0_0_0pp": (0.40, 0.0, 0.0, 0.0),
        "concentrated_0_0_0_40pp": (0.0, 0.0, 0.0, 0.40),
        "heterogeneous_15_15_5_0pp": (0.15, 0.15, 0.05, 0.0),
    }
    means = [round(0.35 + 0.05 * i, 2) for i in range(12)]
    worst = None
    per_configuration = {}
    for sd in (0.18, 0.25):
        for noise in (0.0, 0.20):
            for corr in (0.0, 0.5, 1.0):
                for shape_name, deltas in shapes.items():
                    mus = []
                    variances = []
                    for delta in deltas:
                        moments = [_category_moments(
                            m, sd, delta, noise, corr) for m in means]
                        mus.append(np.array([row[0] for row in moments]))
                        variances.append(
                            np.array([row[1] for row in moments]))
                    mu = sum(
                        mus[i].reshape([12 if j == i else 1
                                        for j in range(4)])
                        for i in range(4)) / 4.0
                    var_estimate = sum(
                        variances[i].reshape([12 if j == i else 1
                                              for j in range(4)])
                        for i in range(4)) / (16.0 * 30.0)
                    z = mu / np.sqrt(var_estimate) - Z95
                    power = 0.5 * (1.0 + np.vectorize(math.erf)(
                        z / math.sqrt(2.0)))
                    index = np.unravel_index(
                        int(np.argmin(power)), power.shape)
                    cell = {
                        "baseline_sd": sd,
                        "arm_noise_sd": noise,
                        "run_correlation": corr,
                        "delta_shape": shape_name,
                        "baseline_mean_per_category": [
                            means[i] for i in index],
                        "mean_estimate_pp": round(
                            float(mu[index]) * 100, 3),
                        "analytic_detect_above_0": round(
                            float(power[index]), 4),
                    }
                    key = (f"sd_{sd:.2f}_noise_{noise:.2f}"
                           f"_corr_{corr:.1f}_{shape_name}")
                    per_configuration[key] = cell
                    if worst is None or cell["analytic_detect_above_0"] < worst["analytic_detect_above_0"]:
                        worst = cell
    return {
        "baseline_means_grid": means,
        "baseline_vectors": 12 ** 4,
        "configurations": len(per_configuration),
        "approximation": "Phi(mu / SE - 1.96), mu and variance by "
                         "quadrature over Beta baseline and arm noise",
        "worst_cell": worst,
        "per_configuration_worst": per_configuration,
    }


DECISION_BCA_SEED = 20261237
DECISION_TRIALS = 4000
DECISION_BOOTSTRAP_REPLICATES = 2000


def analytic_box_grid_v10():
    """Worst analytic detection power over the widened v10 box.

    Per category independently: baseline mean 0.35 to 0.90 step
    0.05 (12 values), baseline sd 0.18 or 0.25, arm noise sd 0
    or 0.20, so 48 options per category. The 4 delta shapes and
    run correlation 0, 0.5 or 1.0 give 12 configurations, each
    enumerated over all 48^4 category option combinations.
    Moments are cached by parameter tuple. Power is the normal
    approximation Phi(mu / SE - 1.96), named as such; the BCa
    decision power is simulated separately below.
    """
    shapes = {
        "homogeneous_10_10_10_10pp": (0.10, 0.10, 0.10, 0.10),
        "concentrated_40_0_0_0pp": (0.40, 0.0, 0.0, 0.0),
        "concentrated_0_0_0_40pp": (0.0, 0.0, 0.0, 0.40),
        "heterogeneous_15_15_5_0pp": (0.15, 0.15, 0.05, 0.0),
    }
    means = [round(0.35 + 0.05 * i, 2) for i in range(12)]
    cache = {}

    def moments(mean, sd, delta, noise, corr):
        key = (mean, sd, delta, noise, corr)
        if key not in cache:
            cache[key] = _category_moments(mean, sd, delta, noise, corr)
        return cache[key]

    worst = None
    per_configuration = {}
    for corr in (0.0, 0.5, 1.0):
        for shape_name, deltas in shapes.items():
            options = []
            for delta in deltas:
                rows = []
                for mean in means:
                    for sd in (0.18, 0.25):
                        for noise in (0.0, 0.20):
                            mu, var = moments(mean, sd, delta, noise, corr)
                            rows.append((mu, var, mean, sd, noise))
                options.append(rows)
            mus = [np.array([row[0] for row in rows]) for rows in options]
            variances = [np.array([row[1] for row in rows])
                         for rows in options]
            mu = sum(mus[i].reshape([48 if j == i else 1
                                     for j in range(4)])
                     for i in range(4)) / 4.0
            var_estimate = sum(
                variances[i].reshape([48 if j == i else 1
                                      for j in range(4)])
                for i in range(4)) / (16.0 * 30.0)
            z = mu / np.sqrt(var_estimate) - Z95
            power = 0.5 * (1.0 + np.vectorize(math.erf)(
                z / math.sqrt(2.0)))
            index = np.unravel_index(int(np.argmin(power)), power.shape)
            cell = {
                "run_correlation": corr,
                "delta_shape": shape_name,
                "delta_pp_per_category": [round(d * 100) for d in deltas],
                "baseline_mean_per_category": [
                    options[i][index[i]][2] for i in range(4)],
                "baseline_sd_per_category": [
                    options[i][index[i]][3] for i in range(4)],
                "arm_noise_sd_per_category": [
                    options[i][index[i]][4] for i in range(4)],
                "mean_estimate_pp": round(float(mu[index]) * 100, 3),
                "analytic_detect_above_0": round(float(power[index]), 4),
            }
            key = f"corr_{corr:.1f}_{shape_name}"
            per_configuration[key] = cell
            if worst is None or (cell["analytic_detect_above_0"]
                                 < worst["analytic_detect_above_0"]):
                worst = cell
    return {
        "baseline_means_grid": means,
        "options_per_category": 48,
        "configurations": len(per_configuration),
        "approximation": "Phi(mu / SE - 1.96), mu and variance by "
                         "quadrature over Beta baseline and arm noise; "
                         "sd and noise independent per category",
        "worst_cell": worst,
        "per_configuration_worst": per_configuration,
    }


def _decision_diffs(rng, deltas, means, sds, noises, run_correlation,
                    tasks_per_category=30):
    """Task paired differences, shape trials by 4 by tasks."""
    diffs = np.empty((DECISION_TRIALS, 4, tasks_per_category))
    for category in range(4):
        alpha, beta = beta_params(means[category], sds[category])
        p = rng.beta(alpha, beta,
                     size=(DECISION_TRIALS, tasks_per_category))
        if noises[category]:
            p_a = np.clip(p + deltas[category] + rng.normal(
                0.0, noises[category], size=p.shape), 0.0, 1.0)
            p_b = np.clip(p + rng.normal(
                0.0, noises[category], size=p.shape), 0.0, 1.0)
        else:
            p_a = np.clip(p + deltas[category], 0.0, 1.0)
            p_b = p

        def arm_mean(prob):
            if run_correlation:
                shared = rng.binomial(1, prob).astype(float)
                indep = rng.binomial(RUNS_PER_ARM, prob) / RUNS_PER_ARM
                copy = rng.random(prob.shape) < run_correlation
                return np.where(copy, shared, indep)
            return rng.binomial(RUNS_PER_ARM, prob) / RUNS_PER_ARM

        diffs[:, category, :] = arm_mean(p_a) - arm_mean(p_b)
    return diffs


def decision_bca_cell(rng, deltas, means, sds, noises, run_correlation):
    """Power of the protocol decision: stratified BCa 95 percent
    interval lower bound above 0, 30 tasks per category."""
    tasks_per_category = 30
    replicates = DECISION_BOOTSTRAP_REPLICATES
    diffs = _decision_diffs(rng, deltas, means, sds, noises,
                            run_correlation, tasks_per_category)
    estimate = diffs.mean(axis=(1, 2))
    category_mean = diffs.mean(axis=2)
    jackknife = (estimate[:, None, None]
                 + (category_mean[:, :, None] - diffs)
                 / (4 * (tasks_per_category - 1)))
    jackknife = jackknife.reshape(DECISION_TRIALS, -1)
    jack_mean = jackknife.mean(axis=1, keepdims=True)
    numerator = ((jack_mean - jackknife) ** 3).sum(axis=1)
    denominator = 6 * (((jack_mean - jackknife) ** 2).sum(axis=1) ** 1.5)
    acceleration = np.where(
        denominator > 0,
        numerator / np.where(denominator > 0, denominator, 1.0), 0.0)
    standard_error = np.sqrt(
        (diffs.var(axis=2, ddof=1) / tasks_per_category).sum(axis=1)) / 4
    normal_detect = estimate - Z95 * standard_error > 0
    bca_detect = np.zeros(DECISION_TRIALS, dtype=bool)
    percentile_detect = np.zeros(DECISION_TRIALS, dtype=bool)
    normal_dist = NormalDist()
    z_lower = normal_dist.inv_cdf(0.025)
    chunk = 100
    for start in range(0, DECISION_TRIALS, chunk):
        block = diffs[start:start + chunk]
        count = block.shape[0]
        boot = np.zeros((count, replicates))
        for category in range(4):
            index = rng.integers(
                0, tasks_per_category,
                size=(count, replicates, tasks_per_category))
            sampled = block[:, category, :][
                np.arange(count)[:, None, None], index]
            boot += sampled.mean(axis=2) / 4
        block_estimate = estimate[start:start + chunk]
        proportion = (boot < block_estimate[:, None]).mean(axis=1)
        proportion = np.clip(proportion, 1 / (2 * replicates),
                             1 - 1 / (2 * replicates))
        z0 = np.array([normal_dist.inv_cdf(float(value))
                       for value in proportion])
        accel = acceleration[start:start + chunk]
        alpha = np.array([
            normal_dist.cdf(float(
                z0[i] + (z0[i] + z_lower)
                / (1 - accel[i] * (z0[i] + z_lower))))
            for i in range(count)])
        boot_sorted = np.sort(boot, axis=1)
        position = np.clip((alpha * (replicates - 1)).astype(int),
                           0, replicates - 1)
        lower = boot_sorted[np.arange(count), position]
        bca_detect[start:start + chunk] = lower > 0
        percentile_detect[start:start + chunk] = (
            np.quantile(boot, 0.025, axis=1) > 0)
    return {
        "trials": DECISION_TRIALS,
        "bootstrap_replicates_per_trial": replicates,
        "tasks_per_category": tasks_per_category,
        "delta_pp_per_category": [round(d * 100) for d in deltas],
        "baseline_mean_per_category": list(means),
        "baseline_sd_per_category": list(sds),
        "arm_noise_sd_per_category": list(noises),
        "run_correlation": run_correlation,
        "mean_estimate_pp": round(float(estimate.mean()) * 100, 3),
        "normal_approx_detect_above_0": round(
            float(normal_detect.mean()), 4),
        "percentile_detect_above_0": round(
            float(percentile_detect.mean()), 4),
        "bca_detect_above_0": round(float(bca_detect.mean()), 4),
        "bca_monte_carlo_se": round(float(
            math.sqrt(bca_detect.mean() * (1 - bca_detect.mean())
                      / DECISION_TRIALS)), 4),
    }



def missingness_construction():
    """Deterministic arm-dependent missingness, no simulation.

    108 complete tasks with A minus B difference 0. 12 incomplete
    tasks, each missing 1 of 3 arm A runs, observed A mean 0 and
    B mean 1 on those tasks. Missing runs are 12 of 1440, that is
    0.83 percent. Complete-case estimate is 0pp. Counting missing
    runs incorrect over all 120 tasks gives -10pp. Manski bounds
    impute the missing A run as 0 or 1 and keep every observed run.
    """
    complete_tasks = 108
    incomplete_tasks = 12
    total_tasks = complete_tasks + incomplete_tasks
    missing_runs = incomplete_tasks * 1
    total_runs = total_tasks * 4 * RUNS_PER_ARM
    complete_case_pp = 0.0
    # Incomplete task difference, missing counted incorrect: 0 - 1.
    missing_incorrect_pp = incomplete_tasks * (-1.0) / total_tasks * 100
    # Bounds: missing A run 0 gives A mean 0, difference -1;
    # missing A run 1 gives A mean 1/3, difference -2/3.
    bound_lo_pp = incomplete_tasks * (-1.0) / total_tasks * 100
    bound_hi_pp = incomplete_tasks * (-2.0 / 3.0) / total_tasks * 100
    return {
        "complete_tasks": complete_tasks,
        "incomplete_tasks": incomplete_tasks,
        "missing_runs": missing_runs,
        "total_runs": total_runs,
        "missing_share_percent": round(missing_runs / total_runs * 100, 2),
        "complete_case_estimate_pp": complete_case_pp,
        "missing_counted_incorrect_estimate_pp": round(
            missing_incorrect_pp, 3),
        "manski_bound_lo_pp": round(bound_lo_pp, 3),
        "manski_bound_hi_pp": round(bound_hi_pp, 3),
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
        "tasks_80pct_secondary_equivalence_95ci_5pp_if_true_0": tasks_for(
            Z95 + Z_090, sd_at[0], 0.05),
        "secondary_equivalence_formula": (
            "ceil(((1.96 + 1.281552) * sd_at_delta_0 / 0.05)^2); "
            "whole 95 percent interval inside 5pp, Bonferroni TOST "
            "alpha 0.025 per secondary contrast, sd at zero."),
    }
    # V6 transport sensitivity, after every v5 cell in this stream.
    transport = {
        "heterogeneous_delta_15_15_5_0pp": simulate_categories(
            rng, (0.15, 0.15, 0.05, 0.0)),
        "arm_noise_sd_0_15_delta_10pp": simulate_categories(
            rng, (0.10, 0.10, 0.10, 0.10), arm_noise_sd=0.15),
        "arm_noise_sd_0_10_delta_10pp": simulate_categories(
            rng, (0.10, 0.10, 0.10, 0.10), arm_noise_sd=0.10),
        "baseline_sd_0_10_delta_10pp": simulate(rng, 120, 0.65, 0.10, 0.10),
        "baseline_sd_0_25_delta_10pp": simulate(rng, 120, 0.65, 0.25, 0.10),
        "baseline_mean_0_35_delta_10pp": simulate(rng, 120, 0.35, 0.18, 0.10),
        "baseline_mean_0_90_delta_10pp": simulate(rng, 120, 0.90, 0.18, 0.10),
        "category_means_0_80_0_65_0_65_0_50_delta_10pp":
            simulate_categories(
                rng, (0.10, 0.10, 0.10, 0.10),
                means=(0.80, 0.65, 0.65, 0.50)),
        "concentrated_delta_40_0_0_0pp": simulate_categories(
            rng, (0.40, 0.0, 0.0, 0.0)),
        "concentrated_delta_0_0_0_40pp": simulate_categories(
            rng, (0.0, 0.0, 0.0, 0.40)),
        "arm_noise_sd_0_20_delta_10pp": simulate_categories(
            rng, (0.10, 0.10, 0.10, 0.10), arm_noise_sd=0.20),
        "run_correlation_0_5_delta_10pp": simulate_categories(
            rng, (0.10, 0.10, 0.10, 0.10), run_correlation=0.5),
        "run_correlation_1_0_delta_10pp": simulate_categories(
            rng, (0.10, 0.10, 0.10, 0.10), run_correlation=1.0),
        "combined_delta_20_10_10_0pp_noise_0_15_corr_0_5":
            simulate_categories(
                rng, (0.20, 0.10, 0.10, 0.0), arm_noise_sd=0.15,
                run_correlation=0.5),
    }

    # V8 corner grid, after every v7 cell in the same seeded stream, so
    # every v7 cell is reproduced cell for cell. The named parameter box
    # for a mean +10pp effect: delta shape homogeneous 10,10,10,10,
    # concentrated 40,0,0,0, concentrated 0,0,0,40 or heterogeneous
    # 15,15,5,0pp; baseline mean 0.35, 0.65 or 0.90 in every category;
    # arm noise sd 0 or 0.20; run correlation 0, 0.5 or 1.0. All
    # 4 x 3 x 2 x 3 = 72 corners are simulated, so combinations of
    # concentrated delta, correlation, noise and ceiling baseline are
    # inside the planning range, not outside it. Baseline sd stays 0.18
    # in the corner grid; the v7 cells keep their own sd values.
    corner_shapes = {
        "homogeneous_10_10_10_10pp": (0.10, 0.10, 0.10, 0.10),
        "concentrated_40_0_0_0pp": (0.40, 0.0, 0.0, 0.0),
        "concentrated_0_0_0_40pp": (0.0, 0.0, 0.0, 0.40),
        "heterogeneous_15_15_5_0pp": (0.15, 0.15, 0.05, 0.0),
    }
    corners = {}
    for shape_name, deltas in corner_shapes.items():
        for base_mean in (0.35, 0.65, 0.90):
            for noise in (0.0, 0.20):
                for corr in (0.0, 0.5, 1.0):
                    key = (f"{shape_name}_mean_{base_mean:.2f}"
                           f"_noise_{noise:.2f}_corr_{corr:.1f}")
                    corners[key] = simulate_categories(
                        rng, deltas,
                        means=(base_mean,) * 4,
                        arm_noise_sd=noise, run_correlation=corr)
    named_detection = (
        [main_table[2]["detect_above_0"]]
        + [row["detect_above_0"] for row in sensitivity]
        + [row["detect_above_0"] for row in transport.values()]
        + [row["detect_above_0"] for row in corners.values()])
    planning_range_v8 = {
        "named_scenarios": len(named_detection),
        "v7_named_scenarios": 17,
        "v8_corner_cells": len(corners),
        "detect_above_0_min": min(named_detection),
        "detect_above_0_max": max(named_detection),
        "corner_detect_above_0_min": min(
            row["detect_above_0"] for row in corners.values()),
        "corner_detect_above_0_max": max(
            row["detect_above_0"] for row in corners.values()),
        "worst_corner": min(corners, key=lambda k: corners[k]["detect_above_0"]),
        "best_corner": max(corners, key=lambda k: corners[k]["detect_above_0"]),
    }

    # V9 targeted unequal-baseline cells, after every v8 corner in
    # the same seeded stream. The delta-bearing category sits at
    # the 0.90 ceiling while the other categories sit lower, which
    # the equal-baseline v8 corners never simulated.
    unequal = {}
    for low in (0.35, 0.50, 0.65):
        for corr in (0.5, 1.0):
            unequal[f"concentrated_0_0_0_40pp_means_{low:.2f}_{low:.2f}_{low:.2f}_0.90_corr_{corr:.1f}"] = simulate_categories(
                rng, (0.0, 0.0, 0.0, 0.40),
                means=(low, low, low, 0.90), run_correlation=corr)
            unequal[f"concentrated_40_0_0_0pp_means_0.90_{low:.2f}_{low:.2f}_{low:.2f}_corr_{corr:.1f}"] = simulate_categories(
                rng, (0.40, 0.0, 0.0, 0.0),
                means=(0.90, low, low, low), run_correlation=corr)
    for means in ((0.90, 0.90, 0.65, 0.35), (0.90, 0.65, 0.35, 0.35)):
        for corr in (0.5, 1.0):
            label = "_".join(f"{m:.2f}" for m in means)
            unequal[f"heterogeneous_15_15_5_0pp_means_{label}_corr_{corr:.1f}"] = simulate_categories(
                rng, (0.15, 0.15, 0.05, 0.0), means=means,
                run_correlation=corr)
    for means in ((0.35, 0.50, 0.65, 0.90), (0.90, 0.65, 0.50, 0.35)):
        for corr in (0.5, 1.0):
            label = "_".join(f"{m:.2f}" for m in means)
            unequal[f"homogeneous_10_10_10_10pp_means_{label}_corr_{corr:.1f}"] = simulate_categories(
                rng, (0.10, 0.10, 0.10, 0.10), means=means,
                run_correlation=corr)
    unequal["concentrated_0_0_0_40pp_means_0.50_0.50_0.50_0.90_noise_0.20_corr_1.0"] = simulate_categories(
        rng, (0.0, 0.0, 0.0, 0.40), means=(0.50, 0.50, 0.50, 0.90),
        arm_noise_sd=0.20, run_correlation=1.0)
    unequal["concentrated_0_0_0_40pp_means_0.50_0.50_0.50_0.90_sd_0.25_corr_1.0"] = simulate_categories(
        rng, (0.0, 0.0, 0.0, 0.40), means=(0.50, 0.50, 0.50, 0.90),
        sds=(0.25, 0.25, 0.25, 0.25), run_correlation=1.0)
    unequal["concentrated_0_0_0_40pp_mean_0.90_sd_0.25_corr_1.0"] = simulate_categories(
        rng, (0.0, 0.0, 0.0, 0.40), means=(0.90, 0.90, 0.90, 0.90),
        sds=(0.25, 0.25, 0.25, 0.25), run_correlation=1.0)
    unequal["concentrated_0_0_0_40pp_means_0.50_0.50_0.50_0.90_sd_0.25_noise_0.20_corr_1.0"] = simulate_categories(
        rng, (0.0, 0.0, 0.0, 0.40), means=(0.50, 0.50, 0.50, 0.90),
        sds=(0.25, 0.25, 0.25, 0.25), arm_noise_sd=0.20,
        run_correlation=1.0)
    analytic_box = analytic_box_grid()
    named_detection_v9 = named_detection + [
        row["detect_above_0"] for row in unequal.values()]
    analytic_floor = math.floor(
        (analytic_box["worst_cell"]["analytic_detect_above_0"]
         - 0.010) * 1000) / 1000
    planning_range_v9 = {
        "named_scenarios_simulated": len(named_detection_v9),
        "v8_named_scenarios": len(named_detection),
        "v9_unequal_baseline_cells": len(unequal),
        "simulated_detect_above_0_min": min(named_detection_v9),
        "simulated_detect_above_0_max": max(named_detection_v9),
        "worst_unequal_cell": min(
            unequal, key=lambda k: unequal[k]["detect_above_0"]),
        "analytic_box_worst_detect_above_0":
            analytic_box["worst_cell"]["analytic_detect_above_0"],
        "analytic_approximation_allowance": 0.010,
        "planning_floor": min(min(named_detection_v9), analytic_floor),
        "planning_ceiling": max(named_detection_v9),
    }
    check_rng = np.random.default_rng(EQUIVALENCE_CHECK_SEED)
    equivalence_check = [
        simulate(check_rng, n, 0.65, 0.18, 0.0) for n in (291, 446)
    ]
    secondary_rng = np.random.default_rng(SECONDARY_EQUIVALENCE_SEED)
    secondary_equivalence_check = [
        simulate(secondary_rng, n, 0.65, 0.18, 0.0)
        for n in (120, 291, 446, 547, 600)
    ]
    joint_rng = np.random.default_rng(JOINT_HOLM_EQUIVALENCE_SEED)
    joint_check = []
    for n in (120, 446):
        _, _, _, _, _, estimate, se = simulate_raw(
            joint_rng, n, 0.65, 0.18, 0.0)
        lo90 = estimate - Z90 * se
        hi90 = estimate + Z90 * se
        equivalence = (lo90 >= -0.05) & (hi90 <= 0.05)
        raw_p_at_most_0_05 = np.abs(estimate / se) > Z95
        joint_check.append({
            "n_tasks": n,
            "delta_pp": 0,
            "equivalence_90ci_within_5pp": round(
                float(equivalence.mean()), 3),
            "raw_p_at_most_0_05_normal_approx": round(
                float(raw_p_at_most_0_05.mean()), 3),
            "both_together": round(
                float((equivalence & raw_p_at_most_0_05).mean()), 4),
        })
    analytic_box_v10 = analytic_box_grid_v10()
    worst_v10 = analytic_box_v10["worst_cell"]
    decision_rng = np.random.default_rng(DECISION_BCA_SEED)
    decision_cells = {
        "analytic_worst_cell_v10_box": decision_bca_cell(
            decision_rng,
            tuple(d / 100 for d in worst_v10["delta_pp_per_category"]),
            tuple(worst_v10["baseline_mean_per_category"]),
            tuple(worst_v10["baseline_sd_per_category"]),
            tuple(worst_v10["arm_noise_sd_per_category"]),
            worst_v10["run_correlation"]),
        "analytic_worst_cell_v9_box": decision_bca_cell(
            decision_rng,
            (0.40, 0.0, 0.0, 0.0),
            (0.90, 0.50, 0.50, 0.50),
            (0.25, 0.25, 0.25, 0.25),
            (0.0, 0.0, 0.0, 0.0),
            1.0),
        "interior_concentrated_sd0215_noise010_corr075":
            decision_bca_cell(
                decision_rng,
                (0.40, 0.0, 0.0, 0.0),
                (0.875, 0.525, 0.525, 0.525),
                (0.215, 0.215, 0.215, 0.215),
                (0.10, 0.10, 0.10, 0.10),
                0.75),
        "interior_concentrated_mixed_sd_noise_corr050":
            decision_bca_cell(
                decision_rng,
                (0.40, 0.0, 0.0, 0.0),
                (0.85, 0.55, 0.45, 0.55),
                (0.25, 0.215, 0.18, 0.215),
                (0.0, 0.10, 0.20, 0.10),
                0.5),
        "interior_heterogeneous_sd0215_noise010_corr075":
            decision_bca_cell(
                decision_rng,
                (0.15, 0.15, 0.05, 0.0),
                (0.875, 0.625, 0.525, 0.475),
                (0.215, 0.215, 0.215, 0.215),
                (0.10, 0.10, 0.10, 0.10),
                0.75),
        "interior_homogeneous_ceiling_corr100":
            decision_bca_cell(
                decision_rng,
                (0.10, 0.10, 0.10, 0.10),
                (0.90, 0.50, 0.50, 0.50),
                (0.25, 0.18, 0.18, 0.18),
                (0.0, 0.20, 0.20, 0.20),
                1.0),
    }
    decision_bca_v10 = {
        "seed": DECISION_BCA_SEED,
        "trials_per_cell": DECISION_TRIALS,
        "bootstrap_replicates_per_trial": DECISION_BOOTSTRAP_REPLICATES,
        "decision": "stratified BCa 95 percent interval over tasks, "
                    "30 tasks resampled with replacement inside each "
                    "category, lower bound above 0",
        "cells": decision_cells,
    }
    bca_minimum = min(cell["bca_detect_above_0"]
                      for cell in decision_cells.values())
    bca_minimum_v10_cells = min(
        decision_cells[name]["bca_detect_above_0"]
        for name in ("analytic_worst_cell_v10_box",
                     "analytic_worst_cell_v9_box"))
    planning_range_v12 = {
        "analytic_box_worst_detect_above_0":
            worst_v10["analytic_detect_above_0"],
        "decision_bca_min_detect_above_0": bca_minimum,
        "decision_cells_named": len(decision_cells),
        "decision_allowance": 0.010,
        "planning_floor": math.floor((bca_minimum - 0.010) * 1000) / 1000,
        "simulated_normal_approx_max_detect_above_0":
            planning_range_v9["simulated_detect_above_0_max"],
        "floor_scope": "smallest BCa decision power of the 6 named "
                       "decision cells, 2 analytic worst cells and "
                       "4 interior cells, minus allowance; not a "
                       "bound over the widened analytic box; "
                       "protocol decision frozen at 2000 bootstrap "
                       "replicates, the same count simulated here",
    }
    planning_range_v10 = {
        "analytic_box_worst_detect_above_0":
            worst_v10["analytic_detect_above_0"],
        "decision_bca_min_detect_above_0": bca_minimum_v10_cells,
        "decision_allowance": 0.010,
        "planning_floor": math.floor((bca_minimum_v10_cells - 0.010) * 1000) / 1000,
        "simulated_normal_approx_max_detect_above_0":
            planning_range_v9["simulated_detect_above_0_max"],
        "floor_scope": "smaller BCa decision power of the 2 named "
                       "decision cells minus allowance; not a bound "
                       "over the widened analytic box",
    }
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
        "transport_sensitivity_v7": transport,
        "corner_grid_v8": corners,
        "planning_range_v8": planning_range_v8,
        "unequal_baseline_grid_v9": unequal,
        "analytic_box_grid_v9": analytic_box,
        "planning_range_v9": planning_range_v9,
        "secondary_equivalence_seed": SECONDARY_EQUIVALENCE_SEED,
        "secondary_equivalence_95ci_check_delta_0":
            secondary_equivalence_check,
        "joint_holm_equivalence_seed": JOINT_HOLM_EQUIVALENCE_SEED,
        "joint_raw_p_and_equivalence_delta_0": joint_check,
        "analytic_box_grid_v10": analytic_box_v10,
        "decision_bca_v12": decision_bca_v10,
        "planning_range_v12": planning_range_v12,
        "planning_range_v10": planning_range_v10,
        "arm_dependent_missingness_construction":
            missingness_construction(),
    }, indent=2))


if __name__ == "__main__":
    main()
