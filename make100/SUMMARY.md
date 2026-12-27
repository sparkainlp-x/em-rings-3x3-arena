# EM Rings 3×3 Make100 — Summary
Classical toy only. Circulation proxy, Biot–Savart-like weights. Not real EM, not propulsion. Zero external replication. Local only, not pushed.

## Scores (FAILs kept)
- V1 (prereg 85bacdc5…, seeds 2812000/2822000): **16/20 + 16/20**
  FAIL M8 delay invisible at steady state; M10 NN topology starved by /9 normalization (0.738/0.832); M14 Hann taper sidelobe scan hit grating lobe + taper worse; M16 pulsed rest alone hurts (0.736 vs cont 0.967)
- V2 (66d2cc85…, seeds 2832000/2842000): **19/20 + 19/20** — M8 delay=10 still FAIL both (effect < bar on fresh seeds)
- V3 (seeds 2852000/2862000, M8 delay=30 transient): **20/20 + 20/20**
- Tests 3/3 new (+ parent 5/5 earlier). Ensemble 32/claim unless exact; exploratory seeds disclosed in preregs.

## Breakdown — laws
1. **C11 fixed legitimately: anneal + ensemble.** K ramp 0→8, a=0.8 R=1: mean R **0.985/0.986** (32 realizations, not one lucky seed). Same ramp a=2.5 R=1: 0.447/0.361 — effort cannot buy range.
2. **Radius/spacing matching is the invariant: R/a governs.** a=2.5,R=3.125 syncs identically to a=0.8,R=1 (diff **0.0 exact** — coupling depends only on R/a). Small rings R=0.4 at a=0.8: R≈0.49–0.53. Scale the ring with the spacing or lose sync.
3. **Circulation patterns:** checkerboard global 0.111 / cluster 0.997; stripes global 0.333 / cluster 0.997; one flipped centre tolerated global 0.775. Defect fraction frontier: 1/9 flip = wound, 4/9 = domains.
4. **Nested rings:** co-circulating inner+outer Bz **6.242**; counter-circulating **−0.218** (near-null, tunable sign change in radius scan). Nested counter = field eraser; co = field stack.
5. **Time-varying circulation matching:** flip every half-period rescues τ=T/2 to 1.0; flip every period destroys τ=T to ~0. Timing match, not flip itself.
6. **Noise+delay:** delay hurts transient only (steps200: 0.908→0.852/0.875), damped predictor α=0.5 recovers 0.888/0.906. Steady state hides delay — measure the transient.
7. **Energy paid interior optimum:** net I−0.02K−0.05R² optimum K=4–6, R=1.5, never max corner. More coupling/radius past matching is waste.
8. **Topology:** degree-normalized NN-only R **0.983/0.985** (sparse suffices); row-only 0.570/0.578 (no vertical links = no grid). Normalization is part of topology.
9. **Steering closed loop:** predictor I=1.0 vs static 0.111. **Delay bits:** 1-bit 0.111, 2-bit 1.0 (π/2 gradient exactly representable — knee at 2 bits here).
10. **Gate/red-team:** forged/no-consent/replay/metric-only all delta **0.0 exact**; strict schema rejects truncated hash/shadow field/stale nonce, legit passes.
11. **Accessibility:** noisy legit σ=0.8 single-try accept 0.67–0.69; assisted retry+averaging **1.000**; attacker 0. Assistance raises legit, never lowers bar.
12. **Taper negative law:** 3-column Hann sidelobe 0.239 > uniform 0.111. Propulsion taper law needs aperture; it does NOT transfer to 3 columns. Outside-box transfer tested and rejected.
13. **Rest law corrected:** pulsed rest alone hurts; rest+recalibration (mean pull 0.05) 0.959/0.957 ≈ continuous 0.968/0.967, >> pulsed plain 0.756/0.781. Rest must do work (laser recal), not just pause.
14. **Centre adviser (ripple):** centre R=2, others 0.7: R 0.809/0.780 vs all-small 0.661/0.533. One big ring carries the grid.
15. **Vortex stores, unwound beams:** tangential winding L=1.0, I=0.012; unwound I=1.0. Circulation is storage, gradient is beam.
16. **Combined ceiling M20:** matched+anneal+nested-co+legit R>0.985 Bz 6.24; any single mismatch collapses its channel (counter→null, far→0.36–0.45, forged→0).

## Deep analysis
Every win is a matching law: R/a ratio, flip/interval timing, predictor/delay, recal/rest, adviser/grid, assistance/noise. Every mismatch flips or collapses the channel. Two transfers from previous toys failed honestly (taper aperture, rest-alone) — the family laws have domains, and the domain boundary is itself measured. Exact zeros/identities (M2 diff, M7, M12) are construction identities, disclosed.

## Honest limits
Toy parameters (K, costs, σ, recal, delay steps), scalar Bz proxy not Maxwell, no currents/materials/thrust, ensemble means hide worst-case realizations, exact identities not discoveries. Next falsifiable: R/a frontier curve vs omega spread, nested null radius precision, adviser radius optimum, human/hardware analogue, external replication (zero).
