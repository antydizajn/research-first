#!/usr/bin/env python3
"""Q0 power repair simulation, tranche B.

Paired design: the same tasks run in both arms of the single
confirmatory contrast. Estimand: equal-category-weight mean of the
per-task paired difference in correctness, 4 categories, equal tasks
per category. Decision simulated: lower bound of the two-sided 95
percent normal-approximation interval above 0, with the standard
error built from the 4 within-category variances of the paired
differences. A percentile-bootstrap check of the recommended design
is included because the v12 decision is BCa, not the normal
approximation. This script is a repair design tool. It does not
freeze anything and it does not change PROTOCOL-v12 or the plan.

Scenarios, all with per-task baseline p_B drawn from a Beta with the
stated category mean and sd, p_A = clip(p_B + delta + arm noise):

- base: means 0.65 in 4 of 4 categories, sd 0.18, arm noise sd 0.
- robust: means 0.55, 0.65, 0.60, 0.70, sd 0.215, arm noise sd
  0.10 per arm. Category means are capped at 0.70 by design: the
  repair requires calibration that keeps every category mean inside
  0.45 to 0.75, so the saturated 0.90 category of the v12 worst
  cell is outside the repaired population, by name.
- heterogeneous_calibrated: means 0.65, sd 0.18, arm noise sd 0.10,
  delta split 2.5, 0.5, 0.5, 0.5 times the target mean delta, so
  the effect is concentrated but no category is saturated.
- label_error: robust scenario plus independent label flips with
  probability 0.02 per run in each arm, the price of single
  labelling most runs with a double-labelled audit subsample.
- old_worst_cell: the v12 decision cell with the smallest power,
  delta 40, 0, 0, 0 pp, means 0.90, 0.50, 0.50, 0.50, sd 0.25,
  arm noise 0, run correlation 1.0 in v12. Run correlation is not
  reproduced here; with 3 runs it can only widen the difference
  variance against the independent-run version simulated here, so
  the power printed for this cell is an upper bound, named as such.

Delta is the nominal shift before clipping. The realised mean shift
is measured in the simulation and reported beside every power, so a
nominal 10 pp that clipping turns into 1.4 pp is never quoted as
10 pp.
"""

import json
import math
from pathlib import Path

import numpy as np

SEED_SEARCH = 20261231
SEED_VERIFY = 20270101
SEED_BOOT = 20270102
TRIALS_SEARCH = 4000
TRIALS_VERIFY = 20000
Z_95 = 1.959964
Z_HOLM_3 = 2.393980  # two-sided alpha 0.05/3, worst Holm step of 3
TARGET_POWER = 0.80

SCENARIOS = {
    "base": {
        "means": (0.65, 0.65, 0.65, 0.65),
        "sds": (0.18, 0.18, 0.18, 0.18),
        "arm_noise_sd": 0.0,
        "delta_weights": (1.0, 1.0, 1.0, 1.0),
        "label_flip": 0.0,
    },
    "robust": {
        "means": (0.55, 0.65, 0.60, 0.70),
        "sds": (0.215, 0.215, 0.215, 0.215),
        "arm_noise_sd": 0.10,
        "delta_weights": (1.0, 1.0, 1.0, 1.0),
        "label_flip": 0.0,
    },
    "heterogeneous_calibrated": {
        "means": (0.65, 0.65, 0.65, 0.65),
        "sds": (0.18, 0.18, 0.18, 0.18),
        "arm_noise_sd": 0.10,
        "delta_weights": (2.5, 0.5, 0.5, 0.5),
        "label_flip": 0.0,
    },
    "label_error": {
        "means": (0.55, 0.65, 0.60, 0.70),
        "sds": (0.215, 0.215, 0.215, 0.215),
        "arm_noise_sd": 0.10,
        "delta_weights": (1.0, 1.0, 1.0, 1.0),
        "label_flip": 0.02,
    },
    "old_worst_cell": {
        "means": (0.90, 0.50, 0.50, 0.50),
        "sds": (0.25, 0.25, 0.25, 0.25),
        "arm_noise_sd": 0.0,
        "delta_weights": (4.0, 0.0, 0.0, 0.0),
        "label_flip": 0.0,
    },
}


def beta_params(mean, sd):
    var = sd * sd
    common = mean * (1.0 - mean) / var - 1.0
    return mean * common, (1.0 - mean) * common


def simulate_diffs(rng, scenario, delta, n_per_category, reps, trials):
    """Return diffs with shape (trials, 4, n_per_category) and the
    realised mean shift of the latent probabilities in pp."""
    diffs = np.empty((trials, 4, n_per_category))
    realised = []
    flip = scenario["label_flip"]
    for cat in range(4):
        alpha, beta = beta_params(scenario["means"][cat],
                                  scenario["sds"][cat])
        p_b = rng.beta(alpha, beta, size=(trials, n_per_category))
        noise = scenario["arm_noise_sd"]
        if noise:
            p_a = np.clip(p_b + delta * scenario["delta_weights"][cat]
                          + rng.normal(0.0, noise, p_b.shape), 0.0, 1.0)
            p_b_arm = np.clip(p_b + rng.normal(0.0, noise, p_b.shape),
                              0.0, 1.0)
        else:
            p_a = np.clip(p_b + delta * scenario["delta_weights"][cat],
                          0.0, 1.0)
            p_b_arm = p_b
        realised.append(float((p_a - p_b_arm).mean()) * 100.0)
        if flip:
            p_a = flip + (1.0 - 2.0 * flip) * p_a
            p_b_arm = flip + (1.0 - 2.0 * flip) * p_b_arm
        correct_a = rng.binomial(reps, p_a) / reps
        correct_b = rng.binomial(reps, p_b_arm) / reps
        diffs[:, cat, :] = correct_a - correct_b
    return diffs, float(np.mean(realised))


def power_from_diffs(diffs, zcrit):
    estimate = diffs.mean(axis=2).mean(axis=1)
    var = diffs.var(axis=2, ddof=1) / diffs.shape[2]
    se = np.sqrt(var.sum(axis=1)) / 4.0
    detected = estimate - zcrit * se > 0.0
    power = float(detected.mean())
    trials = diffs.shape[0]
    mcse = math.sqrt(power * (1.0 - power) / trials)
    return power, mcse, float(estimate.mean()) * 100.0


def simulate_power(rng, scenario_name, delta, n_per_category, reps,
                   trials, zcrit=Z_95):
    scenario = SCENARIOS[scenario_name]
    diffs, realised_pp = simulate_diffs(
        rng, scenario, delta, n_per_category, reps, trials)
    power, mcse, mean_estimate_pp = power_from_diffs(diffs, zcrit)
    return {
        "scenario": scenario_name,
        "delta_pp_nominal": round(delta * 100),
        "reps_per_task_per_arm": reps,
        "tasks_per_category": n_per_category,
        "tasks_total": 4 * n_per_category,
        "trials": trials,
        "power_detect_above_0": round(power, 4),
        "power_mcse": round(mcse, 4),
        "realised_latent_shift_pp": round(realised_pp, 2),
        "mean_estimate_pp": round(mean_estimate_pp, 2),
        "zcrit": zcrit,
    }


def find_n(scenario_name, delta, reps, zcrit=Z_95):
    """First n per category reaching the target in the search stream,
    then verified on a fresh stream and bumped by 2 per category
    until the verification also reaches the target. The search starts
    near a pilot estimate: 200 simulated trials of 500 tasks per
    category give the per-category difference variances and the
    realised shift, and the normal formula on those pilot moments
    brackets the simulated search. The pilot only chooses where to
    start looking; every reported n and power is simulated."""
    rng_pilot = np.random.default_rng(SEED_SEARCH + 777)
    pilot_diffs, realised_pp = simulate_diffs(
        rng_pilot, SCENARIOS[scenario_name], delta, 500, reps, 200)
    var_sum = float(pilot_diffs.var(axis=2, ddof=1).mean(axis=0).sum())
    realised = realised_pp / 100.0
    z_power = 0.841621
    n_estimate = var_sum / 16.0 / (realised / (zcrit + z_power)) ** 2
    n = max(8, int(0.8 * n_estimate) // 2 * 2)
    rng = np.random.default_rng(SEED_SEARCH)
    row = simulate_power(rng, scenario_name, delta, n, reps,
                         TRIALS_SEARCH, zcrit)
    if row["power_detect_above_0"] >= TARGET_POWER:
        while n > 8:
            lower = simulate_power(rng, scenario_name, delta, n - 2,
                                   reps, TRIALS_SEARCH, zcrit)
            if lower["power_detect_above_0"] < TARGET_POWER:
                break
            n -= 2
    else:
        while n <= 400:
            n += 2
            row = simulate_power(rng, scenario_name, delta, n, reps,
                                 TRIALS_SEARCH, zcrit)
            if row["power_detect_above_0"] >= TARGET_POWER:
                break
    bumps = 0
    while True:
        rng_verify = np.random.default_rng(SEED_VERIFY + bumps)
        verified = simulate_power(rng_verify, scenario_name, delta, n,
                                  reps, TRIALS_VERIFY, zcrit)
        if verified["power_detect_above_0"] >= TARGET_POWER or n > 400:
            break
        n += 2
        bumps += 1
    verified["search_trials_per_candidate"] = TRIALS_SEARCH
    verified["verification_bumps_of_2_per_category"] = bumps
    return verified


def bootstrap_check(scenario_name, delta, n_per_category, reps,
                    trials=4000, boot=1000):
    """Percentile bootstrap lower bound above 0, stratified by
    category, as a check on the normal approximation. Not BCa."""
    rng = np.random.default_rng(SEED_BOOT)
    scenario = SCENARIOS[scenario_name]
    diffs, realised_pp = simulate_diffs(
        rng, scenario, delta, n_per_category, reps, trials)
    estimate = diffs.mean(axis=2).mean(axis=1)
    var = diffs.var(axis=2, ddof=1) / n_per_category
    se = np.sqrt(var.sum(axis=1)) / 4.0
    normal_power = float((estimate - Z_95 * se > 0).mean())
    detected = 0
    chunk = 100
    for start in range(0, trials, chunk):
        block = diffs[start:start + chunk]
        b = block.shape[0]
        boot_means = np.zeros((b, boot))
        for cat in range(4):
            idx = rng.integers(0, n_per_category,
                               size=(b, boot, n_per_category))
            gathered = np.take_along_axis(
                block[:, cat, :][:, None, :].repeat(boot, axis=1),
                idx, axis=2)
            boot_means += gathered.mean(axis=2) / 4.0
        lower = np.quantile(boot_means, 0.025, axis=1)
        detected += int((lower > 0).sum())
    boot_power = detected / trials
    return {
        "scenario": scenario_name,
        "delta_pp_nominal": round(delta * 100),
        "reps_per_task_per_arm": reps,
        "tasks_total": 4 * n_per_category,
        "trials": trials,
        "bootstrap_replicates_per_trial": boot,
        "method": "stratified percentile bootstrap, not BCa",
        "power_percentile_bootstrap": round(boot_power, 4),
        "power_mcse": round(math.sqrt(boot_power * (1 - boot_power)
                                      / trials), 4),
        "power_normal_approx_same_trials": round(normal_power, 4),
        "realised_latent_shift_pp": round(realised_pp, 2),
    }


def cost_design(name, tasks, arms, reps, audit_share,
                kappa_pretest_runs=120, given_total_minutes=13056,
                original_labels_total=3120):
    """Human labelling cost. Labels: 1 per run, a second label on the
    audit share, adjudication on disagreements inside the audit at
    5 and 10 percent of the audit, plus a kappa pretest of 120 runs
    double labelled. Draft labelling, task authoring, calibration
    labelling and enrichment are excluded by name."""
    runs = tasks * arms * reps
    audit_runs = math.ceil(audit_share * runs)
    labels_base = runs + audit_runs + 2 * kappa_pretest_runs
    out = {
        "design": name,
        "tasks": tasks,
        "arms_labelled": arms,
        "reps_per_task_per_arm": reps,
        "runs_labelled": runs,
        "audit_share_double_labelled": audit_share,
        "audit_runs_double_labelled": audit_runs,
        "kappa_pretest_runs_double_labelled": kappa_pretest_runs,
        "labels_before_adjudication": labels_base,
        "excluded_by_name": [
            "draft labelling pass",
            "task authoring",
            "difficulty calibration labelling",
            "kappa enrichment scan labelling",
            "adjudication outside the audit subsample",
        ],
    }
    for rate in (0.05, 0.10):
        adjudications = math.ceil(rate * audit_runs)
        labels = labels_base + adjudications
        out[f"labels_disagreement_{int(rate * 100)}pct"] = labels
        for minutes in (2, 4, 6):
            out[f"minutes_disagreement_{int(rate * 100)}pct"
                f"_at_{minutes}min_per_label"] = labels * minutes
        out[f"scaled_from_given_{given_total_minutes}_min"
            f"_disagreement_{int(rate * 100)}pct"] = round(
                given_total_minutes * labels / original_labels_total)
    return out


def main():
    results = {
        "seed_search": SEED_SEARCH,
        "seed_verify": SEED_VERIFY,
        "seed_bootstrap": SEED_BOOT,
        "trials_search_per_candidate": TRIALS_SEARCH,
        "trials_verify": TRIALS_VERIFY,
        "target_power": TARGET_POWER,
        "decision": "lower bound of two-sided 95 percent interval "
                    "above 0, equal-category-weight paired mean",
        "scenarios": {
            name: {
                "baseline_mean_per_category": list(s["means"]),
                "baseline_sd_per_category": list(s["sds"]),
                "arm_noise_sd": s["arm_noise_sd"],
                "delta_weights": list(s["delta_weights"]),
                "label_flip_probability": s["label_flip"],
            }
            for name, s in SCENARIOS.items()
        },
    }

    # Old worst cell: power at the v12 size and at 4 times the tasks.
    rng = np.random.default_rng(SEED_SEARCH)
    results["old_worst_cell_at_v12_size"] = simulate_power(
        rng, "old_worst_cell", 0.10, 30, 3, TRIALS_VERIFY)
    results["old_worst_cell_at_480_tasks"] = simulate_power(
        rng, "old_worst_cell", 0.10, 120, 3, TRIALS_VERIFY)
    results["old_worst_cell_note"] = (
        "v12 BCa power in this cell is 0.0345 of 4000 trials with run "
        "correlation 1.0. The simulation here uses independent runs, "
        "so its power is an upper bound for the v12 cell, and the "
        "realised latent shift shows why: nominal mean delta 10 pp "
        "is clipped to about 1.4 pp by the saturated 0.90 category.")

    # Required n by scenario, delta and reps.
    required = []
    for scenario_name in ("base", "robust", "heterogeneous_calibrated",
                          "label_error"):
        for delta in (0.10, 0.15):
            for reps in (1, 2):
                required.append(find_n(scenario_name, delta, reps))
    for delta in (0.10, 0.15):
        required.append(find_n("robust", delta, 3))
        required.append(find_n("base", delta, 3))
    results["required_n"] = required

    # Multiplicity price: 3 confirmatory contrasts under Holm,
    # worst step alpha 0.05/3, against 1 confirmatory contrast.
    results["multiplicity_price_robust_delta10_reps2"] = {
        "one_confirmatory_contrast_alpha_0_05": find_n(
            "robust", 0.10, 2, Z_95),
        "three_confirmatory_contrasts_holm_worst_step": find_n(
            "robust", 0.10, 2, Z_HOLM_3),
    }

    # Power of the v12 size under the repaired scenarios, for scale.
    rng = np.random.default_rng(SEED_VERIFY)
    results["v12_size_under_repaired_scenarios"] = [
        simulate_power(rng, name, delta, 30, 3, TRIALS_VERIFY)
        for name in ("base", "robust", "heterogeneous_calibrated")
        for delta in (0.10, 0.15)
    ]

    # Recommended design: 2 reps, 1 confirmatory contrast, n equal
    # to the largest required n across the 4 repaired scenarios at
    # nominal delta 10 pp, so the recommendation covers the label
    # error and heterogeneous scenarios and not only the robust one.
    rec_rows = [r for r in required
                if r["delta_pp_nominal"] == 10
                and r["reps_per_task_per_arm"] == 2]
    rec = max(rec_rows, key=lambda r: r["tasks_total"])
    rec15_rows = [r for r in required
                  if r["delta_pp_nominal"] == 15
                  and r["reps_per_task_per_arm"] == 2]
    rec15 = max(rec15_rows, key=lambda r: r["tasks_total"])
    rec_r1_rows = [r for r in required
                   if r["delta_pp_nominal"] == 10
                   and r["reps_per_task_per_arm"] == 1]
    rec_r1 = max(rec_r1_rows, key=lambda r: r["tasks_total"])
    results["recommended"] = {
        "rule": "largest required n across base, robust, "
                "heterogeneous_calibrated and label_error at nominal "
                "delta 10 pp, 2 reps per task per arm, 1 "
                "confirmatory contrast at alpha 0.05, power at "
                "least 0.80 in search and in fresh verification",
        "binding_scenario_delta10": rec["scenario"],
        "tasks_total_delta10": rec["tasks_total"],
        "tasks_per_category_delta10": rec["tasks_per_category"],
        "power_binding_scenario_delta10": rec["power_detect_above_0"],
        "binding_scenario_delta15": rec15["scenario"],
        "tasks_total_delta15_same_rule": rec15["tasks_total"],
        "tasks_total_delta10_reps1_variant": rec_r1["tasks_total"],
        "binding_scenario_reps1_variant": rec_r1["scenario"],
    }
    rng_rec = np.random.default_rng(SEED_VERIFY + 555)
    results["power_at_recommended_n"] = [
        simulate_power(rng_rec, name, delta,
                       rec["tasks_per_category"], 2, TRIALS_VERIFY)
        for name in ("base", "robust", "heterogeneous_calibrated",
                     "label_error")
        for delta in (0.10, 0.15)
    ]
    results["bootstrap_check_recommended"] = bootstrap_check(
        "robust", 0.10, rec["tasks_per_category"], 2)
    results["bootstrap_check_recommended_label_error"] = \
        bootstrap_check("label_error", 0.10,
                        rec["tasks_per_category"], 2)

    # Human cost. Original grid: 120 tasks, 4 arms, 3 reps, every
    # run double labelled, plus the 120 run kappa pretest double
    # labelled. That is the denominator for the scaled column; the
    # given 13056 minutes is an audit total whose decomposition is
    # not in the v12 files, so the scaled column is a scenario, not
    # a recomputation of that total.
    original = cost_design("v12_grid_double_label_all", 120, 4, 3, 1.0)
    results["cost_original"] = original
    n_rec = rec["tasks_total"]
    n_rec_r1 = rec_r1["tasks_total"]
    results["cost_designs"] = [
        cost_design("recommended_ABD_reps2_audit30", n_rec, 3, 2, 0.30),
        cost_design("recommended_AB_only_reps2_audit30", n_rec, 2, 2,
                    0.30),
        cost_design("recommended_ABD_reps2_double_all", n_rec, 3, 2,
                    1.0),
        cost_design("variant_ABD_reps1_audit30", n_rec_r1, 3, 1, 0.30),
        cost_design("variant_ABD_reps1_double_all", n_rec_r1, 3, 1,
                    1.0),
    ]
    results["cost_note"] = (
        "Given audit total 13056 human minutes. Its decomposition "
        "into grid labels, draft labels, kappa, calibration and "
        "adjudication is not stated in PROTOCOL-v12-EN.md, README.md "
        "or benchmark-plan-v12.json, so no design here recomputes "
        "13056. The scaled column multiplies 13056 by the ratio of "
        "label counts against the v12 grid plus kappa pretest "
        "denominator of 3120 labels before adjudication, and holds "
        "only if minutes per label and the excluded components "
        "scale the same way. The minutes columns at 2, 4 and 6 "
        "minutes per label are the primary cost statement.")

    out_path = Path(__file__).with_name("power-repair-results.json")
    out_path.write_text(json.dumps(results, indent=2) + "\n",
                        encoding="utf-8")
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
