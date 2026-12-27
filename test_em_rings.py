# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import math

from em_rings import (accumulation, axial_field, coupling, intensity, order,
                      row_signs)


def test_coupling_symmetric_same_circulation():
    w = coupling(1.0, 1.0, [1] * 9)
    for i in range(9):
        assert w[i][i] == 0.0
        for j in range(9):
            assert abs(w[i][j] - w[j][i]) < 1e-12


def test_middle_inverter_exact():
    th = [p for p in (0.0, math.pi, 0.0) for _ in range(3)]
    assert abs(intensity(th, row_signs([1, -1, 1])) - 1.0) < 1e-12
    assert abs(intensity(th, row_signs([1, 1, 1])) - 1 / 9) < 1e-12


def test_axial_field_sign_flip():
    th = [0.0] * 9
    assert abs(axial_field(th, [1] * 9) + axial_field(th, [-1] * 9)) < 1e-12


def test_accumulation():
    assert accumulation(1.0) > 0.999
    assert accumulation(0.5) < 1e-9
    assert accumulation(0.5, alternating_inverter=True) > 0.999


def test_order_bounds():
    assert abs(order([0.0] * 9) - 1.0) < 1e-12
    assert order([i * 2 * math.pi / 9 for i in range(9)]) < 1e-9
