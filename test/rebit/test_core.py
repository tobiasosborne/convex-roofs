"""The three methods of src/rebit agree; degenerate cases; refusals.

Question: do the Toeplitz SDP, the refined LP and the refined lower hull give the same R_f(m),
to the spec's tolerance (1e-7 for polynomial costs, 1e-6 for the entropy), on seeded random states
and on the degenerate cases |m| = 1, m = 0, repeated roots, f̂_k → 0?  Do the brackets hold
(lower ≤ value, both within tolerance)?  Are bad inputs refused?

Command: bin/light -- .venv/bin/pytest test/rebit/test_core.py test/rebit/test_closed.py -q
"""
import numpy as np
import pytest

import rebit
from rebit import twoatom

TOL = {"sq": 1e-7, "c3": 1e-7, "c4": 1e-7, "q4": 1e-7, "ent": 1e-6}


def _rand_states(n, seed):
    rng = np.random.default_rng(seed)
    r = np.sqrt(rng.uniform(0, 1, n))
    return r * np.exp(2j * np.pi * rng.uniform(0, 1, n))


def _check(cost, m, tol):
    s = rebit.solve(cost, m)
    ups = {k: r.upper for k, r in s["by_method"].items()}
    for k, u in ups.items():
        assert np.isfinite(u), (k, m)
        assert abs(u - s["value"]) <= tol, (k, m, ups)
    assert s["lower"] <= s["value"] + 1e-12
    assert s["value"] - s["lower"] <= tol, (m, s["value"], s["lower"])
    assert abs(np.dot(s["weights"], np.exp(1j * s["angles"])) - m) < 1e-9
    assert len(s["angles"]) <= 3
    return s


@pytest.mark.parametrize("key", rebit.KEYS)
def test_random_states(key):
    for m in _rand_states(6, seed=hash(key) % 1000):
        _check(key, m, TOL[key])


@pytest.mark.parametrize("key", rebit.KEYS)
def test_boundary_and_centre(key):
    cost = rebit.get_cost(key)
    for phi in (0.0, 0.3, np.pi / 3, 2.0, np.pi):
        m = np.exp(1j * phi)
        assert abs(rebit.roof(key, m) - cost.f(np.array([phi]))[0]) < 1e-12
        if cost.fourier is not None:   # the SDP solves its programme on the circle too
            r = rebit.solve_method(key, m, "sdp")
            assert abs(r.value - cost.f(np.array([phi]))[0]) < 1e-6
    _check(key, 0j, TOL[key])
    _check(key, 0.999 * np.exp(0.4j), TOL[key])


def test_repeated_root():
    # f = (1 - cos θ)² = |e^{iθ} - 1|⁴ / 4: a fourth-order zero at θ = 0 (a double root of q)
    f = rebit.TrigPoly.from_cos_sin(a0=1.5, cos={1: -2.0, 2: 0.5}, key="rep")
    for m in (0.5, 0.9, 0.2 + 0.3j, 0j):
        s = _check(f, m, 1e-7)
    assert abs(rebit.roof(f, 1.0)) < 1e-14


def test_small_top_coefficient():
    # f̂_4 → 0: cos 2θ + ε cos 4θ; the roof tends to that of cos 2θ (a quadratic)
    from rebit import closed
    for eps in (1e-3, 1e-9):
        f = rebit.TrigPoly.from_cos_sin(cos={2: 1.0, 4: eps}, key="small")
        g = rebit.TrigPoly.from_cos_sin(cos={2: 1.0}, key="c2")
        for m in (0.3 + 0.1j, 0j, -0.6j):
            s = _check(f, m, 1e-7)
            assert abs(s["value"] - closed.quadratic(g, m)) <= 2 * eps + 1e-9


def test_tiling_structure():
    T = rebit.tiling("c3")
    assert len(T["faces"]) == 1 and T["faces"][0]["refined"]
    assert np.allclose(T["faces"][0]["corners"], np.pi / 3 * np.array([1, 3, 5]), atol=1e-10)
    T = rebit.tiling("c4")
    assert len(T["faces"]) == 1
    assert np.allclose(T["faces"][0]["corners"], np.pi / 4 * np.array([1, 3, 5, 7]), atol=1e-10)
    T = rebit.tiling("sq")
    assert T["faces"] == []
    for a, b, ok in T["chords"]:           # parallel chords: θ' = -θ
        assert ok and abs(np.angle(np.exp(1j * (a + b)))) < 1e-9


def test_two_atoms_worse_in_triangle():
    # inside the flat triangle of cos 3θ two atoms cannot reach -1 (seed §3, now computed)
    for m in (0j, 0.35 + 0.2j, 0.2j):
        v2 = twoatom.best_two_atoms("c3", m)[0]
        assert v2 > rebit.roof("c3", m) + 0.1


def test_witness_and_q():
    for key in ("c3", "q4"):
        w = rebit.witness(key, 0.35 + 0.2j)
        assert w["t"].min() > -1e-12
        qv = np.exp(1j * np.multiply.outer(w["theta"], np.arange(len(w["q"])))) @ w["q"]
        assert np.max(np.abs(np.abs(qv) ** 2 - w["t"])) < 1e-8


def test_refusals():
    with pytest.raises(ValueError):
        rebit.roof("sq", 1.01)
    with pytest.raises(ValueError):
        rebit.roof("sq", complex(np.nan))
    with pytest.raises(ValueError):
        rebit.roof("nope", 0.1)
    with pytest.raises(ValueError):
        rebit.solve_method("sq", 0.1, "magic")
    with pytest.raises(ValueError):
        rebit.solve_method("ent", 0.1, "sdp")
    with pytest.raises(ValueError):
        rebit.TrigPoly([1j, 0.5])
