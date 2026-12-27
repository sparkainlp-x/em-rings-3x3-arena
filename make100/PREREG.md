# Make100 EM Rings 3x3 — Preregistration (frozen before audit)
Classical toy only. EM = circulation proxy, Biot-Savart-like weights. Not real EM/propulsion.
Fresh disjoint seed bases A=2812000 B=2822000 (32 realizations/ensemble claim unless exact).
Exploratory scans on seeds 900000s/910000s disclosed; bars below frozen before audit run.
M1 spacing fix: annealed K ramp 0->8 (600 steps) hold, a=0.8 R=1 ensemble mean R>0.95; same ramp a=2.5 R=1 mean R<0.60 (gap is range, not effort)
M2 radius-spacing matching invariance: a=2.5,R=3.125 (=1.25a) ensemble mean R>0.95 and |mean diff vs a=0.8,R=1|<0.02 (R/a ratio governs)
M3 small rings fail: a=0.8,R=0.4 ramp mean R<0.65
M4 circulation patterns: checkerboard cluster R>0.85 global<0.35; stripes (row +-+) cluster>0.85 global<0.5; single flipped centre: global R>0.6 (defect tolerated) ensemble
M5 flipped fraction frontier: 4/9 flipped checker-like global R < 1/9 flipped global R -0.2 ensemble
M6 nested rings: co-circulating inner R0.5+outer R1.5 Bz>5; counter-circulating |Bz|<0.5 (cancellation); tunable null exists radius ratio scan sign change
M7 time-varying circulation: flip all circulation every half period with tau=T/2 pulses accumulates >0.99; flip every period destroys <0.01 (matching timing)
M8 noise+delay: delayed coupling (10-step history) R mean < undelayed -0.03; damped predictor alpha=0.5 phase extrapolation recovers > delayed+0.02 ensemble
M9 energy paid: net score I - 0.02*K - 0.05*R^2 over grid K,R has interior optimum (not max K,max R corner)
M10 topology: nearest-neighbour-only coupling (4 edges/site max) ensemble R>0.85 at K=8 a=1 R=1; row-only coupling R<0.75 (no vertical links)
M11 steering closed loop: moving target alpha drift, predictor steering I>0.9, static steering I<0.5 (deterministic phasor)
M12 gate attacks: forged identity / no consent / replayed nonce / metric-only steering all delta exactly 0.0; legit AND >0.9
M13 accessibility: noisy legit (sigma=0.8 phase read) single try accept (I>0.5) rate <0.95; assisted retry<=3 + averaging accept >0.98; attacker forged accept exactly 0
M14 taper: Hann-weighted grid sidelobe ratio (I at alpha=pi / I at 0... measured scan) lower than uniform by >2x, peak paid <1
M15 delay bits (flash): quantized steering phase 1-bit I<0.6, 2-bit I>0.75, 4-bit I>0.95
M16 rest intervals (laser): pulsed coupling duty 0.5 with rest sync R >= continuous equal-energy (K doubled pulsed) -0.02 ensemble, and > continuous same K
M17 centre adviser (ripple): centre ring larger R=2 others R=0.7 sync R > all R=0.7 +0.05 ensemble
M18 red-team schema: strict schema rejects truncated hash/shadow field/stale nonce, delta 0.0; legit passes
M19 vortex pattern: tangential phase winding L>0.99, intensity at alpha=0 <0.2 (circulation stores, does not beam); unwound (subtract azimuth) I>0.99
M20 combined ceiling: matched R/a + anneal + nested co + gate legit ensemble R>0.95 and Bz>5; any single mismatch (counter nested OR far spacing OR forged) collapses its channel
