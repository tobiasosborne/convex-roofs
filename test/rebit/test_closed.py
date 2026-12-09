"""The closed formulas of the seed (src/rebit/closed.py) against the numerics.

Command: bin/light -- .venv/bin/pytest test/rebit/test_closed.py -q
"""
import numpy as np

import rebit
from rebit import closed


def _states(n=8, seed=1):
    rng = np.random.default_rng(seed)
    return np.sqrt(rng.uniform(0, 1, n)) * np.exp(2j * np.pi * rng.uniform(0, 1, n))


def test_quadratics():
    rng = np.random.default_rng(5)
    costs = [rebit.get_cost("sq")]
    for i in range(3):
        f0, f1, f2 = rng.normal(), rng.normal() + 1j * rng.normal(), rng.normal() + 1j * rng.normal()
        costs.append(rebit.TrigPoly([f0, f1, f2], key=f"quad{i}"))
    for c in costs:
        for m in _states():
            assert abs(rebit.roof(c, m) - closed.quadratic(c, m)) < 1e-9


def test_sq_is_z_squared():
    for m in _states():
        assert abs(closed.quadratic("sq", m) - m.real ** 2) < 1e-14


def test_flat_faces():
    for key in ("c3", "c4"):
        for m in list(_states(20, 2)) + [0j]:
            v = closed.flat_face(key, m)
            if v is not None:
                assert abs(rebit.roof(key, m) - v) < 1e-10
            else:
                assert rebit.roof(key, m) > -1 + 1e-9


def test_entropy():
    for m in list(_states(10, 3)) + [0j, 0.5, 0.7j]:
        assert abs(rebit.roof("ent", m) - closed.entropy(m)) < 1e-9
