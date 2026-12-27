# EM Rings 3×3 — Summary

Classical toy simulation only. "Electromagnetic rings" = azimuthal
circulation proxy (CW/CCW per site) with Biot–Savart-like coupling weights
(R²/(R²+d²))^(3/2). Not real electromagnetism, not propulsion, no claim
about nature. External replication: zero.

## Scores (FAILs kept)
- V1 (prereg sha256 f988d289…, seeds 2712000/2722000): **14/16 + 13/16**
  - FAIL C1 set B (R=0.701, mean-normalized coupling too weak at K=2)
  - FAIL C11 both sets (same weak-coupling cause; spacing order even
    inverted in set A: R 0.482 @a=0.8 vs 0.550 @a=2.5)
  - FAIL C15 both sets (grid centre field R=0.5→2 rises 3.012→3.020;
    outer rings compensate the centre ring's 1/R fall)
- V2 (prereg sha256 c68f0b67…, fresh seeds 2732000/2742000, stronger K,
  C15 corrected): **16/16 + 15/16**
  - FAIL C11 set B kept: R(a=0.8)=0.762 < 0.85 bar (spacing gap itself
    held: 0.762 vs 0.288). One omega realization resists sync.
  - Note: V2 prereg said K=6 for C1/C3; code applied K=6 to C1 only,
    C3 ran K=2. C3 is an exact identity at any K, result unaffected.

Tests: 5/5 (run manually; pytest not installed in this VM).

## Laws measured
1. **Circulation agreement syncs, disagreement clusters.** All-CCW R≈0.996;
   checkerboard CW/CCW global R≈0.11–0.13 but within-circulation clusters
   R≈0.99 — anti-phase domains, not disorder.
2. **Absolute circulation is invisible to sync, visible to field sign.**
   Global CW↔CCW flip: R diff exactly 0.0, Bz flips sign exactly.
   Relative circulation is everything (arena law, ring edition).
3. **Ring radius buys range, paid in centre field.** Far/near coupling
   ratio 0.059 (R=0.5) → 0.269 (R=2); centre Bz 4.31 (R=0.25) → 3.02
   (R=2) → 2.00 (R=4), with a compensation bump R=0.5→2 (V1 FAIL).
4. **Axial decay:** Bz 3.184 → 1.623 → 0.578 at z=0,1,2 (ratio 0.181).
5. **Middle inverter position law holds in rings:** (+,−,+) I=1.000 vs
   all-plus and edge-flip I=0.111; global flip diff 0.0.
6. **Steering from phase gradient:** I(+π/2)=1.000, I(−π/2)=0.111.
7. **Tangential sign:** CCW angular proxy L=+1.0, CW L=−1.0.
8. **Spacing gate:** a=0.8 syncs (0.964/0.762), a=2.5 does not
   (0.321/0.288) at equal K — coupling range is the gate.
9. **Noise:** retained intensity σ=0.3 → 0.92; σ=1.0 → 0.44.
10. **Interval + inverter timing:** τ=T accumulates 1.0, τ=T/2 cancels 0;
    alternating inverter rescues half-period to 1.0, destroys period to 0.
11. **Dual gate:** forged identity or missing consent → delta exactly
    0.0; identity AND consent → legit I=1.0. Metric never gates.

## Honest limits
Exact zeros/ones are phasor identities by construction. Coupling form,
K, noise and omega spreads are toy parameters. Bz is a scalar proxy sum,
not a Maxwell solution; no currents, no materials, no thrust.
Next falsifiable: imperfect circulation assignment (fraction flipped vs
cluster order), radius×spacing joint frontier, delayed coupling.

## Make100 (make100/SUMMARY.md)
V1 16/20+16/20, V2 19/20+19/20, V3 20/20+20/20 fresh seeds, FAILs kept. C11 fixed by anneal+ensemble (R 0.985); R/a matching invariant exact; nested counter Bz null; taper/rest transfers rejected honestly.
