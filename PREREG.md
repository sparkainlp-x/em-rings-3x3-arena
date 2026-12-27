# Preregistration — EM Rings 3×3 (frozen before audit)

Classical toy simulation only. "Electromagnetic rings" = azimuthal circulation
proxy with Biot–Savart-like 1/r-style coupling weights. Not real EM, not
propulsion, not a claim about nature.

Model: 3×3 arena loops, positions (x,y) in {-a,0,a}^2. Each site carries a
ring of radius R with circulation direction c_i in {+1 (CCW), -1 (CW)} and a
phase theta_i. Signed coupling w_ij = (R^2/(R^2+d_ij^2))^(3/2) * c_i*c_j.
Kuramoto dynamics dtheta_i = omega_i + K * mean_j w_ij sin(theta_j-theta_i).
Row inverter signs s_row in {+,-}; steering intensity
I(alpha) = |mean_i s_i exp(i(theta_i - alpha*x_i))|^2.
Axial field proxy Bz(z) = sum_i c_i R^2/(R^2+d_i^2+z^2)^(3/2) cos(theta_i).

Two fresh disjoint seed sets: A base 2712000, B base 2722000.
16 claims, thresholds frozen here, FAILs kept, no bar moving.

- C1 Same circulation (all CCW), K=2, omega sd 0.1: order R > 0.90.
- C2 Checkerboard circulation: global R < 0.35 AND within-circulation
  cluster order > 0.85 (anti-phase clusters).
- C3 Global circulation flip (all CW vs all CCW): R identical (diff < 1e-9)
  AND Bz flips sign exactly (sum < 1e-9). Absolute direction invisible to
  sync, visible to field sign.
- C4 Ring radius buys range: far/near coupling ratio at R=2 exceeds ratio
  at R=0.5 by > 0.20.
- C5 Axial decay: Bz(0) > Bz(1) > Bz(2) > 0, and Bz(2)/Bz(0) < 0.35.
- C6 Middle-row inverter: row phases (0,pi,0), signs (+,-,+) give I=1.000
  (>0.999); signs (+,+,+) give I=0.111 (<0.12). Position matters.
- C7 Edge-row flip (+,+,-) on same phases gives I < 0.12 (worse than middle).
- C8 Global inverter flip invariance: I diff < 1e-12.
- C9 Steering gradient theta_i=(pi/2)x_i: I(+pi/2) > 0.999 and
  I(-pi/2) < 0.12. Direction from phase gradient.
- C10 Tangential circulation: CCW tangential phases give angular proxy
  L > 0.99; CW gives L < -0.99. Sign is direction.
- C11 Spacing gate: sync R at a=0.8 exceeds R at a=2.5 by > 0.25, and
  R(a=0.8) > 0.85 (K=1.2, omega sd 0.35, R_ring=1).
- C12 Phase noise: mean retained intensity sigma=0.3 > 0.85; sigma=1.0
  < 0.55 (200 trials per set).
- C13 Flash interval: accumulation tau=T is 1.0 (>0.999); tau=T/2 is 0
  (<1e-9), 8 pulses.
- C14 Inverter timing: alternating inverter rescues tau=T/2 to >0.999 and
  destroys tau=T to <1e-9. Timing, not magic.
- C15 Radius tradeoff: centre axial field Bz(0) decreases from R=0.5 to
  R=2 while far/near coupling ratio increases (both strict). Range is paid
  with centre field.
- C16 Dual gate: forged identity OR missing consent => steering delta
  exactly 0.0; identity AND consent => legit intensity > 0.90.
  Metric never gates.
