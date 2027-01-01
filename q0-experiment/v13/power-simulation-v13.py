#!/usr/bin/env python3
"""Q0 v13 power: exact enumeration + Monte Carlo cross-check.

Design (manuscript section 13, github-package/paper/manuscript.md):
paired binary correctness, research-first minus prose-first, equal
retrieval and budget. Interval: Newcombe hybrid score interval for a
paired difference, two-sided alpha 0.05 (95 percent).
Decision zones (section 13 product heuristic, here: combined rule):
  PASS         point estimate >= 0.10 AND interval lower bound > 0
  FAIL         interval upper bound < 0.10
  INCONCLUSIVE otherwise
Detection (lower bound > 0) is reported separately; it is not PASS.

Cell probabilities from prose-first correct rate p2, discordant share
psi = p10 + p01 and delta = p10 - p01:
  p10 = (psi + delta) / 2   research correct, prose wrong
  p01 = (psi - delta) / 2   research wrong, prose correct
  p11 = p2 + delta - p10    both correct
  p00 = 1 - p2 - p10        both wrong
Exact power enumerates the multinomial distribution of (a, b, c, d)
over a truncated grid (mean +- 7 sd per margin); omitted probability
mass is computed and reported per cell, never assumed away.
Monte Carlo (seed 20261231, 200000 trials per cell) cross-checks the
exact numbers at the chosen n. Nothing here is frozen: p2, psi and the
planning delta values are proposals for the v13 freeze decision.
"""
import json
import math
from pathlib import Path

import numpy as np
from scipy.special import gammaln

HERE = Path(__file__).resolve().parent
Z = 1.959963984540054  # two-sided alpha 0.05
SEED = 20261231
MC_TRIALS = 200_000
P2_VALUES = [0.50, 0.65]
PSI_VALUES = [0.20, 0.30, 0.40]
THRESHOLD = 0.10


def wilson(p, n):
    """Wilson score interval bounds for proportion p at size n (arrays)."""
    denom = 1.0 + Z * Z / n
    centre = (p + Z * Z / (2 * n)) / denom
    half = Z * np.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n)) / denom
    return centre - half, centre + half


def newcombe(a, b, c, d):
    """Newcombe hybrid score interval for paired difference (b - c) / n.

    a both correct, b research only, c prose only, d both wrong.
    Arrays in, (point, lower, upper) arrays out.
    """
    a, b, c, d = (np.asarray(x, dtype=float) for x in (a, b, c, d))
    n = a + b + c + d
    p1 = (a + b) / n
    p2 = (a + c) / n
    delta = (b - c) / n
    l1, u1 = wilson(p1, n)
    l2, u2 = wilson(p2, n)
    denom = np.sqrt((a + b) * (c + d) * (a + c) * (b + d))
    phi = np.where(denom > 0, (a * d - b * c) / np.maximum(denom, 1e-300), 0.0)
    phi = np.clip(phi, -1.0, 1.0)
    lo_rad = (p1 - l1) ** 2 + (u2 - p2) ** 2 - 2 * phi * (p1 - l1) * (u2 - p2)
    hi_rad = (u1 - p1) ** 2 + (p2 - l2) ** 2 - 2 * phi * (u1 - p1) * (p2 - l2)
    lower = delta - np.sqrt(np.maximum(lo_rad, 0.0))
    upper = delta + np.sqrt(np.maximum(hi_rad, 0.0))
    return delta, lower, upper


def cell_probs(p2, psi, delta):
    p10 = (psi + delta) / 2
    p01 = (psi - delta) / 2
    p11 = p2 + delta - p10
    p00 = 1 - p2 - p10
    probs = np.array([p11, p10, p01, p00])
    assert np.all(probs >= -1e-12), (p2, psi, delta, probs)
    assert abs(probs.sum() - 1) < 1e-12
    return np.clip(probs, 0.0, 1.0)


def zone_probs(point, lower, upper, weights):
    detect = lower > 0
    passed = (point >= THRESHOLD) & detect
    failed = upper < THRESHOLD
    return {
        "detect_lower_above_0": float(weights[detect].sum()),
        "combined_pass": float(weights[passed].sum()),
        "fail_upper_below_10pp": float(weights[failed].sum()),
        "inconclusive": float(weights[~passed & ~failed].sum()),
    }


def exact_power(n, p2, psi, delta, sd_width=7.0):
    """Exact zone probabilities by truncated multinomial enumeration."""
    probs = cell_probs(p2, psi, delta)
    ranges = []
    for p in probs[:3]:  # a, b, c enumerated; d = n - a - b - c
        mean, sd = n * p, math.sqrt(n * p * (1 - p))
        lo = max(0, int(math.floor(mean - sd_width * sd)))
        hi = min(n, int(math.ceil(mean + sd_width * sd)))
        ranges.append(np.arange(lo, hi + 1))
    total = {k: 0.0 for k in
             ["detect_lower_above_0", "combined_pass",
              "fail_upper_below_10pp", "inconclusive"]}
    mass = 0.0
    logp = np.where(probs > 0, np.log(np.maximum(probs, 1e-300)), 0.0)
    for a_val in ranges[0]:
        bb, cc = np.meshgrid(ranges[1], ranges[2], indexing="ij")
        aa = np.full(bb.shape, a_val, dtype=float)
        dd = n - aa - bb - cc
        valid = dd >= 0
        if not valid.any():
            continue
        aa, bb, cc, dd = aa[valid], bb[valid].astype(float), \
            cc[valid].astype(float), dd[valid].astype(float)
        counts = np.stack([aa, bb, cc, dd], axis=1)
        if np.any((probs == 0) & (counts > 0)):
            keep = ~np.any((probs == 0) & (counts > 0), axis=1)
            counts = counts[keep]
            if len(counts) == 0:
                continue
        log_w = (gammaln(n + 1) - gammaln(counts + 1).sum(axis=1)
                 + counts @ logp)
        w = np.exp(log_w)
        point, lower, upper = newcombe(counts[:, 0], counts[:, 1],
                                       counts[:, 2], counts[:, 3])
        zp = zone_probs(point, lower, upper, w)
        for k in total:
            total[k] += zp[k]
        mass += float(w.sum())
    total["enumerated_mass"] = mass
    total["omitted_mass"] = 1.0 - mass
    return total


def mc_power(n, p2, psi, delta, trials=MC_TRIALS, seed=SEED):
    rng = np.random.default_rng(seed)
    probs = cell_probs(p2, psi, delta)
    counts = rng.multinomial(n, probs, size=trials).astype(float)
    point, lower, upper = newcombe(counts[:, 0], counts[:, 1],
                                   counts[:, 2], counts[:, 3])
    w = np.full(trials, 1.0 / trials)
    out = zone_probs(point, lower, upper, w)
    out["mcse_at_0.80"] = math.sqrt(0.8 * 0.2 / trials)
    out["trials"] = trials
    out["seed"] = seed
    return out


def mcnemar_approx_n(psi, delta=0.10):
    """Normal approximation from section 13, for comparison only."""
    return math.ceil((Z + 0.8416212335729143) ** 2 * psi / delta ** 2)


def main():
    results = {"seed": SEED, "mc_trials": MC_TRIALS, "z": Z,
               "threshold": THRESHOLD, "scenarios": [], "search": {}}

    # --- search: smallest multiple of 8 with exact detection power
    # >= 0.80 at delta 0.10 in every scenario; same for psi <= 0.30;
    # and smallest multiple of 8 with exact combined-rule power
    # >= 0.80 at planning delta 0.15 in every scenario.
    grid = list(range(64, 641, 8))
    detect_min = {f"p2={p2},psi={psi}": None
                  for p2 in P2_VALUES for psi in PSI_VALUES}
    combined15_min = dict(detect_min)
    curve = {}
    for n in grid:
        row = {}
        for p2 in P2_VALUES:
            for psi in PSI_VALUES:
                key = f"p2={p2},psi={psi}"
                det = exact_power(n, p2, psi, 0.10)["detect_lower_above_0"]
                comb = exact_power(n, p2, psi, 0.15)["combined_pass"]
                row[key] = {"detect_delta10": det, "combined_delta15": comb}
                if detect_min[key] is None and det >= 0.80:
                    detect_min[key] = n
                if combined15_min[key] is None and comb >= 0.80:
                    combined15_min[key] = n
        curve[str(n)] = row
        if all(v is not None for v in detect_min.values()) and \
                all(v is not None for v in combined15_min.values()):
            break
    n_all = max(detect_min.values())
    n_psi30 = max(v for k, v in detect_min.items() if "psi=0.4" not in k)
    n_comb15 = max(combined15_min.values())
    chosen = max(n_all, n_comb15)
    results["search"] = {
        "grid_step": 8,
        "detect_min_n_delta10_by_scenario": detect_min,
        "combined_min_n_delta15_by_scenario": combined15_min,
        "n_detect_all_scenarios": n_all,
        "n_detect_psi_up_to_0.30": n_psi30,
        "n_combined_delta15_all_scenarios": n_comb15,
        "chosen_n_pairs": chosen,
        "mcnemar_approx_n_by_psi": {str(psi): mcnemar_approx_n(psi)
                                    for psi in PSI_VALUES},
        "power_curve": curve,
    }

    # --- exact + Monte Carlo at chosen n, and at n_psi30 for contrast
    for n in sorted({chosen, n_psi30, 64}):
        for p2 in P2_VALUES:
            for psi in PSI_VALUES:
                for delta in [0.0, 0.10, 0.15]:
                    ex = exact_power(n, p2, psi, delta)
                    entry = {"n_pairs": n, "p2_prose_rate": p2, "psi": psi,
                             "delta": delta, "exact": ex}
                    if n == chosen:
                        entry["monte_carlo"] = mc_power(n, p2, psi, delta)
                    results["scenarios"].append(entry)

    # --- logistics arithmetic at chosen n (assumptions named in docs)
    records = 2 * chosen          # 2 arms, 1 record per arm per task
    ratings = 2 * records         # exactly 2 raters per record
    results["logistics"] = {
        "n_pairs": chosen,
        "records_2_arms": records,
        "ratings_2_per_record": ratings,
        "raters_proposal_unfrozen": 16,
        "records_per_rater": ratings / 16,
        "minutes_per_label_assumption": 4,
        "rating_minutes_per_rater_at_4min": ratings / 16 * 4,
        "adjudications_at_split_10_20_30_pct":
            [round(records * s) for s in (0.10, 0.20, 0.30)],
        "mean_pair_co_ratings_16_raters": records / math.comb(16, 2),
        "arm_wall_seconds_scaled_from_180_299_per_64_tasks":
            [round(180 * chosen / 64), round(299 * chosen / 64)],
        "total_rating_minutes_at_4min": ratings * 4,
    }
    # gate pilot sizing: Wilson upper bound if 0 bypasses in m tasks
    gate = {}
    for m in [59, 100, 150, 200, 300]:
        _, upper = wilson(np.array([0.0]), m)
        gate[str(m)] = {"wilson_upper_if_0_events": float(upper[0])}
    results["gate_pilot_zero_event_upper_bounds"] = gate

    out = HERE / "power-results-v13.json"
    out.write_text(json.dumps(results, indent=1) + "\n")
    print(f"detect min n by scenario: {detect_min}")
    print(f"combined(delta=0.15) min n by scenario: {combined15_min}")
    print(f"n_detect_all={n_all} n_psi30={n_psi30} "
          f"n_combined15={n_comb15} chosen={chosen}")
    print(f"McNemar approx: {results['search']['mcnemar_approx_n_by_psi']}")
    for e in results["scenarios"]:
        if e["n_pairs"] == chosen:
            ex, mc = e["exact"], e["monte_carlo"]
            print(f"n={chosen} p2={e['p2_prose_rate']} psi={e['psi']} "
                  f"delta={e['delta']}: exact detect="
                  f"{ex['detect_lower_above_0']:.4f} pass="
                  f"{ex['combined_pass']:.4f} fail="
                  f"{ex['fail_upper_below_10pp']:.4f} inconcl="
                  f"{ex['inconclusive']:.4f} omitted="
                  f"{ex['omitted_mass']:.2e} | MC detect="
                  f"{mc['detect_lower_above_0']:.4f} pass="
                  f"{mc['combined_pass']:.4f}")
    print(json.dumps(results["logistics"], indent=1))
    print(f"gate zero-event uppers: {gate}")
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
