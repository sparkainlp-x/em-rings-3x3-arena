# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Audit the 16 preregistered claims on two fresh disjoint seed sets."""
import json
import math
import random

from em_rings import (accumulation, angular_proxy, axial_field, coupling,
                      gated_intensity, intensity, order, positions, row_signs,
                      seeded_omega_theta, simulate)

SETS = {"A": 2712000, "B": 2722000}


def far_near_ratio(radius):
    w = coupling(spacing=1.0, radius=radius)
    near = abs(w[4][1])   # centre to edge neighbour, d=1
    far = abs(w[0][8])    # corner to opposite corner, d=2.83
    return far / near


def run_set(base, k_sync=2.0, k_spacing=1.2, c15_radii=(0.5, 2.0)):
    out = {}

    # C1 same circulation sync
    omega, theta0 = seeded_omega_theta(base + 1, 0.1)
    th = simulate(omega, theta0, k=k_sync, circulation=[1] * 9)
    out["C1"] = (order(th) > 0.90, {"R": order(th)})

    # C2 checkerboard circulation anti-phase clusters
    circ = [1 if (x + y) % 2 == 0 else -1 for x, y in
            [(x, y) for y in (1, 0, -1) for x in (-1, 0, 1)]]
    omega, theta0 = seeded_omega_theta(base + 2, 0.05)
    th = simulate(omega, theta0, k=2.0, circulation=circ)
    plus = [i for i in range(9) if circ[i] > 0]
    minus = [i for i in range(9) if circ[i] < 0]
    cluster = min(order(th, plus), order(th, minus))
    out["C2"] = (order(th) < 0.35 and cluster > 0.85,
                 {"R_global": order(th), "R_cluster_min": cluster})

    # C3 global circulation flip invariance + field sign flip
    omega, theta0 = seeded_omega_theta(base + 3, 0.1)
    th_ccw = simulate(omega, theta0, k=2.0, circulation=[1] * 9)
    th_cw = simulate(omega, theta0, k=2.0, circulation=[-1] * 9)
    bz_ccw = axial_field(th_ccw, [1] * 9)
    bz_cw = axial_field(th_cw, [-1] * 9)
    out["C3"] = (abs(order(th_ccw) - order(th_cw)) < 1e-9
                 and abs(bz_ccw + bz_cw) < 1e-9,
                 {"R_diff": abs(order(th_ccw) - order(th_cw)),
                  "Bz_ccw": bz_ccw, "Bz_cw": bz_cw})

    # C4 radius buys range
    r_small, r_big = far_near_ratio(0.5), far_near_ratio(2.0)
    out["C4"] = (r_big - r_small > 0.20, {"ratio_R0.5": r_small, "ratio_R2": r_big})

    # C5 axial decay
    th0 = [0.0] * 9
    bz = [axial_field(th0, [1] * 9, z=z) for z in (0.0, 1.0, 2.0)]
    out["C5"] = (bz[0] > bz[1] > bz[2] > 0 and bz[2] / bz[0] < 0.35,
                 {"Bz": bz, "ratio_z2_z0": bz[2] / bz[0]})

    # C6/C7/C8 inverter position + global flip
    row_phases = [0.0, math.pi, 0.0]
    th = [row_phases[r] for r in range(3) for _ in range(3)]
    i_mid = intensity(th, row_signs([1, -1, 1]))
    i_all = intensity(th, row_signs([1, 1, 1]))
    i_edge = intensity(th, row_signs([1, 1, -1]))
    i_flip = intensity(th, row_signs([-1, 1, -1]))
    out["C6"] = (i_mid > 0.999 and i_all < 0.12, {"I_middle": i_mid, "I_all_plus": i_all})
    out["C7"] = (i_edge < 0.12, {"I_edge": i_edge})
    out["C8"] = (abs(i_mid - i_flip) < 1e-12, {"diff": abs(i_mid - i_flip)})

    # C9 steering gradient
    pos = positions(1.0)
    th = [(math.pi / 2) * x for x, _ in pos]
    i_fwd = intensity(th, alpha=math.pi / 2)
    i_back = intensity(th, alpha=-math.pi / 2)
    out["C9"] = (i_fwd > 0.999 and i_back < 0.12, {"I_fwd": i_fwd, "I_back": i_back})

    # C10 tangential circulation sign
    th_ccw_t = [math.atan2(y, x) + math.pi / 2 if (x, y) != (0, 0) else 0.0
                for x, y in pos]
    th_cw_t = [math.atan2(y, x) - math.pi / 2 if (x, y) != (0, 0) else 0.0
               for x, y in pos]
    l_ccw, l_cw = angular_proxy(th_ccw_t), angular_proxy(th_cw_t)
    out["C10"] = (l_ccw > 0.99 and l_cw < -0.99, {"L_ccw": l_ccw, "L_cw": l_cw})

    # C11 spacing gate
    omega, theta0 = seeded_omega_theta(base + 11, 0.35)
    r_close = order(simulate(omega, theta0, k=k_spacing, spacing=0.8, radius=1.0))
    r_far = order(simulate(omega, theta0, k=k_spacing, spacing=2.5, radius=1.0))
    out["C11"] = (r_close - r_far > 0.25 and r_close > 0.85,
                  {"R_a0.8": r_close, "R_a2.5": r_far})

    # C12 phase noise retained intensity
    rng = random.Random(base + 12)
    means = {}
    for sigma in (0.3, 1.0):
        vals = []
        for _ in range(200):
            noisy = [rng.gauss(0.0, sigma) for _ in range(9)]
            vals.append(intensity(noisy))
        means[sigma] = sum(vals) / len(vals)
    out["C12"] = (means[0.3] > 0.85 and means[1.0] < 0.55,
                  {"I_sigma0.3": means[0.3], "I_sigma1.0": means[1.0]})

    # C13/C14 interval + inverter timing
    a_period = accumulation(1.0)
    a_half = accumulation(0.5)
    out["C13"] = (a_period > 0.999 and a_half < 1e-9,
                  {"tau_T": a_period, "tau_half": a_half})
    a_rescue = accumulation(0.5, alternating_inverter=True)
    a_destroy = accumulation(1.0, alternating_inverter=True)
    out["C14"] = (a_rescue > 0.999 and a_destroy < 1e-9,
                  {"alt_half": a_rescue, "alt_period": a_destroy})

    # C15 radius tradeoff
    bz_vals = [axial_field(th0, [1] * 9, radius=r) for r in c15_radii]
    decreasing = all(bz_vals[i] > bz_vals[i + 1] for i in range(len(bz_vals) - 1))
    out["C15"] = (decreasing and far_near_ratio(2.0) > far_near_ratio(0.5),
                  {"radii": list(c15_radii), "Bz": bz_vals})

    # C16 dual gate
    row_phases = [0.0, math.pi, 0.0]
    th = [row_phases[r] for r in range(3) for _ in range(3)]
    signs = row_signs([1, -1, 1])
    legit = gated_intensity(th, signs, 0.0, True, True)
    forged = gated_intensity(th, signs, 0.0, False, True)
    no_consent = gated_intensity(th, signs, 0.0, True, False)
    out["C16"] = (legit > 0.90 and forged == 0.0 and no_consent == 0.0,
                  {"legit": legit, "forged_delta": forged,
                   "no_consent_delta": no_consent})
    return out


def main():
    results = {}
    for name, base in SETS.items():
        res = run_set(base)
        passed = sum(1 for ok, _ in res.values() if ok)
        results[name] = {"passed": passed, "total": len(res),
                         "claims": {k: {"pass": ok, "metrics": m}
                                    for k, (ok, m) in res.items()}}
        print(f"Set {name} (seed base {base}): {passed}/{len(res)}")
        for k in sorted(res, key=lambda s: int(s[1:])):
            ok, m = res[k]
            print(f"  {k}: {'PASS' if ok else 'FAIL'}  {m}")
    with open("results.json", "w") as f:
        json.dump(results, f, indent=2)
    return results


if __name__ == "__main__":
    main()
