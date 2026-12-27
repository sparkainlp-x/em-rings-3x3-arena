# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""3x3 arena loops + electromagnetic-ring circulation proxy.

Classical toy simulation only: azimuthal circulation proxy with
Biot-Savart-like coupling weights. Not real electromagnetism, not propulsion.
"""
import cmath
import math
import random

POSITIONS_UNIT = [(x, y) for y in (1, 0, -1) for x in (-1, 0, 1)]  # rows top..bottom


def positions(spacing=1.0):
    return [(spacing * x, spacing * y) for x, y in POSITIONS_UNIT]


def coupling(spacing=1.0, radius=1.0, circulation=None):
    """Signed weights w_ij = (R^2/(R^2+d^2))^(3/2) * c_i*c_j, zero diagonal."""
    pos = positions(spacing)
    circ = circulation or [1] * 9
    w = [[0.0] * 9 for _ in range(9)]
    for i in range(9):
        for j in range(9):
            if i == j:
                continue
            d2 = (pos[i][0] - pos[j][0]) ** 2 + (pos[i][1] - pos[j][1]) ** 2
            base = (radius ** 2 / (radius ** 2 + d2)) ** 1.5
            w[i][j] = base * circ[i] * circ[j]
    return w


def simulate(omega, theta0, k=2.0, spacing=1.0, radius=1.0, circulation=None,
             steps=800, dt=0.05):
    w = coupling(spacing, radius, circulation)
    theta = list(theta0)
    for _ in range(steps):
        nxt = []
        for i in range(9):
            pull = sum(w[i][j] * math.sin(theta[j] - theta[i]) for j in range(9)) / 9.0
            nxt.append(theta[i] + dt * (omega[i] + k * pull))
        theta = nxt
    return theta


def order(theta, idx=None):
    idx = idx if idx is not None else range(len(theta))
    vals = [cmath.exp(1j * theta[i]) for i in idx]
    return abs(sum(vals) / len(vals))


def row_signs(signs):
    """Expand 3 row signs to 9 site signs (rows top, middle, bottom)."""
    return [signs[r] for r in range(3) for _ in range(3)]


def intensity(theta, signs=None, alpha=0.0, spacing=1.0):
    pos = positions(spacing)
    s = signs or [1] * 9
    vals = [s[i] * cmath.exp(1j * (theta[i] - alpha * pos[i][0])) for i in range(9)]
    return abs(sum(vals) / 9.0) ** 2


def axial_field(theta, circulation, radius=1.0, z=0.0, spacing=1.0):
    """Bz proxy above centre: sum c_i R^2/(R^2+d_i^2+z^2)^(3/2) cos(theta_i)."""
    pos = positions(spacing)
    total = 0.0
    for i in range(9):
        d2 = pos[i][0] ** 2 + pos[i][1] ** 2
        total += circulation[i] * radius ** 2 / (radius ** 2 + d2 + z ** 2) ** 1.5 \
            * math.cos(theta[i])
    return total


def angular_proxy(theta, spacing=1.0):
    """Mean sin(theta_i - azimuth_i) over the 8 outer sites: +1 CCW tangential."""
    pos = positions(spacing)
    vals = []
    for i, (x, y) in enumerate(pos):
        if x == 0 and y == 0:
            continue
        vals.append(math.sin(theta[i] - math.atan2(y, x)))
    return sum(vals) / len(vals)


def accumulation(tau_over_period, pulses=8, alternating_inverter=False):
    vals = []
    for n in range(pulses):
        sign = (-1) ** n if alternating_inverter else 1
        vals.append(sign * cmath.exp(2j * math.pi * tau_over_period * n))
    return abs(sum(vals) / pulses)


def gated_intensity(theta, signs, alpha, identity_ok, consent_ok, spacing=1.0):
    """Dual gate: identity AND consent admit the steering command.
    Metric never gates; a refused command leaves intensity at baseline 0."""
    if identity_ok and consent_ok:
        return intensity(theta, signs, alpha, spacing)
    return 0.0


def seeded_omega_theta(seed, omega_sd):
    rng = random.Random(seed)
    omega = [rng.gauss(0.0, omega_sd) for _ in range(9)]
    theta0 = [rng.uniform(-math.pi, math.pi) for _ in range(9)]
    return omega, theta0
