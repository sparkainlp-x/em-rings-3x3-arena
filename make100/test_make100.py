# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import sys
sys.path.insert(0, "..")
from audit100_v3 import ens, sim
from em_rings import axial_field, order, seeded_omega_theta

def test_matching_invariance():
    a = ens(990000, n=4, a=0.8, R=1.0, ramp=True)
    b = ens(990000, n=4, a=2.5, R=3.125, ramp=True)
    assert abs(a-b) < 1e-9 and a > 0.9

def test_nested_counter_cancels():
    co = axial_field([0]*9, [1]*9, radius=0.5) + axial_field([0]*9, [1]*9, radius=1.5)
    counter = axial_field([0]*9, [1]*9, radius=0.5) - axial_field([0]*9, [1]*9, radius=1.5)
    assert co > 5 and abs(counter) < 0.5

def test_anneal_beats_far():
    assert ens(991000, n=4, a=0.8, R=1.0, ramp=True) > ens(991000, n=4, a=2.5, R=1.0, ramp=True) + 0.3

if __name__ == "__main__":
    test_matching_invariance(); test_nested_counter_cancels(); test_anneal_beats_far()
    print("3/3 tests pass")
