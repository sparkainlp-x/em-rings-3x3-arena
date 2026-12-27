# Make100 V2 — frozen before audit. Fresh seeds A=2832000 B=2842000.
V1 16/20+16/20 FAILs kept (M8,M10,M14,M16). Exploratory seeds 930000s/940000s disclosed.
Only M8/M10/M14/M16 mechanisms corrected; other 16 claims/bars unchanged, rerun all.
M8 delay hurts transient (steps=200, delay=10): R_delay < R_nodelay-0.03; damped predictor 0.5 recovers > R_delay+0.02. (Steady state delay was invisible in V1.)
M10 degree-normalized sparse coupling: NN-only R>0.85, row-only R<0.75 at K=8.
M14 taper negative law: 3-column Hann sidelobe (alpha scan 2.0..4.7) HIGHER than uniform (taper needs aperture; propulsion taper law does not transfer to 3 columns).
M16 rest+recalibration: pulsed K=8 duty0.5 with rest-phase mean recalibration 0.05/step R >= continuous K8 -0.02 and > pulsed-no-recal +0.05.
