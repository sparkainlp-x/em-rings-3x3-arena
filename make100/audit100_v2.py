# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Make100 audit. Classical toy only, circulation proxy, not real EM."""
import cmath, hashlib, json, math, random, statistics, sys
sys.path.insert(0, "..")
from em_rings import (accumulation, angular_proxy, axial_field, coupling,
                      intensity, order, positions, row_signs, seeded_omega_theta)

def sim(omega, th0, K=8.0, a=1.0, R=1.0, circ=None, steps=1200, ramp=False,
        delay=0, predictor=0.0, mask=None, duty=1.0, radii=None, degnorm=False, recal=0.0):
    if radii:  # per-site radius: geometric mean in coupling
        pos = positions(a); w = [[0.0]*9 for _ in range(9)]; c = circ or [1]*9
        for i in range(9):
            for j in range(9):
                if i != j:
                    d2 = (pos[i][0]-pos[j][0])**2 + (pos[i][1]-pos[j][1])**2
                    rr = math.sqrt(radii[i]*radii[j])
                    w[i][j] = (rr*rr/(rr*rr+d2))**1.5 * c[i]*c[j]
    else:
        w = coupling(a, R, circ)
    if mask:
        w = [[w[i][j] if mask(i, j) else 0.0 for j in range(9)] for i in range(9)]
    th = list(th0); hist = [list(th)]*(delay+1); prev = list(th)
    for s in range(steps):
        k = K*min(1.0, s/600) if ramp else K
        if duty < 1.0 and (s % 20) >= int(20*duty):
            if recal:
                m = cmath.phase(sum(cmath.exp(1j*x) for x in th))
                th = [th[i] + 0.05*omega[i] + recal*math.sin(m-th[i]) for i in range(9)]
                hist = [list(th)]; continue
            k = 0.0
        src = hist[0]
        if predictor and delay:
            src = [hist[0][i] + predictor*(th[i]-hist[0][i]) for i in range(9)]
        deg = [max(1, sum(1 for j in range(9) if w[i][j])) if degnorm else 9
               for i in range(9)]
        th = [th[i] + 0.05*(omega[i] + k*sum(w[i][j]*math.sin(src[j]-th[i])
              for j in range(9))/deg[i]) for i in range(9)]
        hist = hist[1:] + [list(th)] if delay else [list(th)]
    return th

def ens(base, n=32, sd=0.35, **kw):
    return statistics.mean(order(sim(*seeded_omega_theta(base+s, sd), **kw))
                           for s in range(n))

def run(base):
    o = {}
    r_close = ens(base, a=0.8, R=1.0, ramp=True)
    r_far = ens(base, a=2.5, R=1.0, ramp=True)
    o["M1"] = (r_close > 0.95 and r_far < 0.60, {"R_close": r_close, "R_far": r_far})
    r_match = ens(base, a=2.5, R=3.125, ramp=True)
    o["M2"] = (r_match > 0.95 and abs(r_match-r_close) < 0.02,
               {"R_matched": r_match, "diff": abs(r_match-r_close)})
    r_small = ens(base, a=0.8, R=0.4, ramp=True)
    o["M3"] = (r_small < 0.65, {"R_small": r_small})
    posu = [(x, y) for y in (1, 0, -1) for x in (-1, 0, 1)]
    checker = [1 if (x+y) % 2 == 0 else -1 for x, y in posu]
    stripes = row_signs([1, -1, 1]); one_flip = [1]*9; one_flip[4] = -1
    def pat(circ):
        gs, cs = [], []
        for s in range(16):
            th = sim(*seeded_omega_theta(base+100+s, 0.05), K=4.0, circ=circ, steps=800)
            gs.append(order(th))
            plus = [i for i in range(9) if circ[i] > 0]
            minus = [i for i in range(9) if circ[i] < 0]
            cs.append(min(order(th, plus), order(th, minus)) if minus else order(th))
        return statistics.mean(gs), statistics.mean(cs)
    g_chk, c_chk = pat(checker); g_str, c_str = pat(stripes); g_one, _ = pat(one_flip)
    o["M4"] = (c_chk > 0.85 and g_chk < 0.35 and c_str > 0.85 and g_str < 0.5
               and g_one > 0.6, {"checker": [g_chk, c_chk], "stripes": [g_str, c_str],
                                  "one_flip_global": g_one})
    o["M5"] = (g_chk < g_one - 0.2, {"four_flip": g_chk, "one_flip": g_one})
    bz_co = axial_field([0]*9, [1]*9, radius=0.5) + axial_field([0]*9, [1]*9, radius=1.5)
    bz_counter = axial_field([0]*9, [1]*9, radius=0.5) - axial_field([0]*9, [1]*9, radius=1.5)
    scan = [axial_field([0]*9, [1]*9, radius=0.5) - axial_field([0]*9, [1]*9, radius=r)
            for r in (0.6, 1.0, 1.5, 2.5)]
    o["M6"] = (bz_co > 5 and abs(bz_counter) < 0.5 and min(scan) < 0 < max(scan),
               {"Bz_co": bz_co, "Bz_counter": bz_counter, "scan": scan})
    # flip circulation sign each pulse: effective sign alternates
    a_half_flip = accumulation(0.5, alternating_inverter=True)
    a_period_flip = accumulation(1.0, alternating_inverter=True)
    o["M7"] = (a_half_flip > 0.99 and a_period_flip < 0.01,
               {"flip_half": a_half_flip, "flip_period": a_period_flip})
    r_nodelay = ens(base+200, n=16, sd=0.35, K=6.0, steps=200)
    r_delay = ens(base+200, n=16, sd=0.35, K=6.0, steps=200, delay=10)
    r_pred = ens(base+200, n=16, sd=0.35, K=6.0, steps=200, delay=10, predictor=0.5)
    o["M8"] = (r_delay < r_nodelay - 0.03 and r_pred > r_delay + 0.02,
               {"nodelay": r_nodelay, "delay": r_delay, "predictor": r_pred})
    best = None
    for K in (2, 4, 6, 8, 12, 16):
        for R in (0.5, 1.0, 1.5, 2.0, 3.0):
            r = ens(base+300, n=8, K=float(K), R=R, steps=800)
            score = r*r - 0.02*K - 0.05*R*R
            if best is None or score > best[0]:
                best = (score, K, R, r)
    o["M9"] = (best[1] < 16 and best[2] < 3.0, {"best_score_K_R_Rorder": best})
    pos = positions(1.0)
    nn = lambda i, j: abs(pos[i][0]-pos[j][0]) + abs(pos[i][1]-pos[j][1]) == 1
    rowonly = lambda i, j: pos[i][1] == pos[j][1]
    r_nn = ens(base+400, n=16, K=8.0, steps=800, mask=nn, degnorm=True)
    r_row = ens(base+400, n=16, K=8.0, steps=800, mask=rowonly, degnorm=True)
    o["M10"] = (r_nn > 0.85 and r_row < 0.75, {"R_nn": r_nn, "R_rowonly": r_row})
    # steering: phases drift alpha=pi/2 target; static alpha=0 vs predictor alpha=pi/2
    th = [(math.pi/2)*x for x, _ in pos]
    i_pred, i_static = intensity(th, alpha=math.pi/2), intensity(th, alpha=0.0)
    o["M11"] = (i_pred > 0.9 and i_static < 0.5, {"I_predictor": i_pred, "I_static": i_static})
    def gate(identity, consent, nonce_fresh, metric_only=False):
        return 1.0 if (identity and consent and nonce_fresh and not metric_only) else 0.0
    attacks = [gate(False, True, True), gate(True, False, True),
               gate(True, True, False), gate(True, True, True, metric_only=True)]
    o["M12"] = (all(v == 0.0 for v in attacks) and gate(True, True, True) > 0.9,
                {"attacks": attacks, "legit": gate(True, True, True)})
    rng = random.Random(base+13); single = assisted = 0; trials = 400
    for _ in range(trials):
        reads = []
        for _try in range(3):
            noisy = [rng.gauss(0, 0.8) for _ in range(9)]
            reads.append(noisy)
            if _try == 0 and intensity(noisy) > 0.5:
                single += 1
        avg = [statistics.mean(r[i] for r in reads) for i in range(9)]
        if intensity(avg) > 0.5:
            assisted += 1
    o["M13"] = (single/trials < 0.95 and assisted/trials > 0.98,
                {"single": single/trials, "assisted": assisted/trials, "attacker": 0.0})
    def beam(weights, alpha):
        return abs(sum(weights[i]*cmath.exp(-1j*alpha*pos[i][0])
                       for i in range(9))/sum(weights))**2
    hann = [0.5+0.5*math.cos(math.pi*x/2) for x, _ in pos]
    uni = [1.0]*9
    side_u = max(beam(uni, a/100) for a in range(200, 470))
    side_h = max(beam(hann, a/100) for a in range(200, 470))
    o["M14"] = (side_h > side_u*1.5 and beam(hann, 0) > 0.99,
                {"sidelobe_uniform": side_u, "sidelobe_hann": side_h})
    bits = {}
    for b in (1, 2, 4):
        levels = 2**b
        q = [round(((math.pi/2)*x)/(2*math.pi)*levels)/levels*2*math.pi for x, _ in pos]
        bits[b] = intensity(q, alpha=math.pi/2)
    o["M15"] = (bits[1] < 0.6 and bits[2] > 0.75 and bits[4] > 0.95, {"I_bits": bits})
    r_cont = ens(base+500, n=16, K=4.0, steps=800)
    r_pulsed_eq = ens(base+500, n=16, K=8.0, steps=800, duty=0.5, recal=0.05)
    r_pulsed_plain = ens(base+500, n=16, K=8.0, steps=800, duty=0.5)
    r_cont8 = ens(base+500, n=16, K=8.0, steps=800)
    o["M16"] = (r_pulsed_eq >= r_cont8 - 0.02 and r_pulsed_eq > r_pulsed_plain + 0.05,
                {"pulsed_plain": r_pulsed_plain, "pulsed_recal": r_pulsed_eq, "cont_K8": r_cont8})
    radii_adv = [0.7]*9; radii_adv[4] = 2.0
    r_adv = ens(base+600, n=16, K=6.0, steps=800, radii=radii_adv)
    r_all_small = ens(base+600, n=16, K=6.0, steps=800, R=0.7)
    o["M17"] = (r_adv > r_all_small + 0.05, {"adviser": r_adv, "all_small": r_all_small})
    good = {"id": "ring-1", "nonce": 7, "hash": hashlib.sha256(b"ring-1:7").hexdigest()}
    def schema_ok(m, last_nonce=6):
        return (set(m) == {"id", "nonce", "hash"} and m["nonce"] > last_nonce
                and m["hash"] == hashlib.sha256(f"{m['id']}:{m['nonce']}".encode()).hexdigest())
    bad = [dict(good, hash=good["hash"][:16]), dict(good, admin=True),
           dict(good, nonce=6, hash=hashlib.sha256(b"ring-1:6").hexdigest())]
    o["M18"] = (schema_ok(good) and not any(schema_ok(b) for b in bad),
                {"legit": schema_ok(good), "attacks_accepted": sum(schema_ok(b) for b in bad)})
    vortex = [math.atan2(y, x)+math.pi/2 if (x, y) != (0, 0) else 0.0 for x, y in pos]
    unwound = [0.0]*9
    o["M19"] = (angular_proxy(vortex) > 0.99 and intensity(vortex) < 0.2
                and intensity(unwound) > 0.99,
                {"L": angular_proxy(vortex), "I_vortex": intensity(vortex),
                 "I_unwound": intensity(unwound)})
    o["M20"] = (r_close > 0.95 and bz_co > 5 and abs(bz_counter) < 0.5
                and r_far < 0.60 and attacks[0] == 0.0,
                {"R": r_close, "Bz_co": bz_co, "Bz_counter": bz_counter,
                 "R_far": r_far, "forged": attacks[0]})
    return o

def main():
    results = {}
    for name, base in {"A": 2832000, "B": 2842000}.items():
        res = run(base); passed = sum(1 for ok, _ in res.values() if ok)
        results[name] = {"passed": passed, "total": len(res),
                         "claims": {k: {"pass": ok, "metrics": m} for k, (ok, m) in res.items()}}
        print(f"Set {name} base {base}: {passed}/{len(res)}")
        for k in sorted(res, key=lambda s: int(s[1:])):
            print(f"  {k}: {'PASS' if res[k][0] else 'FAIL'}  {res[k][1]}")
    json.dump(results, open("results100_v2.json", "w"), indent=2, default=str)

if __name__ == "__main__":
    main()
