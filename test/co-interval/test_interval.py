"""Tests of src/co-interval/interval.py (roof_interval, formation_interval).

Question: does the combined certified interval contain the exact roof where it is known, and
are inputs outside the validated domain refused?
Command: bin/light -- .venv/bin/pytest test/co-interval
Checks (exact values first):
  * bo-gap: f = y_Z^2 at ρ = I/2, roof 0, levels (s_N - N)/(N(N-1)) exactly;
  * rf-flat: on ρ_s = (I + sX)/2 in span{|00>,|11>}, roof of c^2 is s^2 (Statement 1 with
    h(x) = x^2 and the flat law of Statement 2) and E_F = F(s) = h2((1 - sqrt(1-s^2))/2);
  * a random 2×3 state in ray mode (co-grid's net refuses it): certified, lower ≤ upper;
  * refusals.
"""
import math
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src" / "co-interval"))
import interval as I  # noqa: E402

needs_siblings = pytest.mark.skipif(I.level_module() is None or I.grid_module() is None,
                                    reason="co-level or co-grid not present")


def F(s):
    t = (1 - math.sqrt(1 - s * s)) / 2
    return -t * math.log2(t) - (1 - t) * math.log2(1 - t)


def rho_s(s):
    r = np.zeros((4, 4)); r[0, 0] = r[3, 3] = 0.5; r[0, 3] = r[3, 0] = s / 2
    return r


@needs_siblings
def test_bo_gap_interval():
    Z = np.diag([1.0, -1.0])
    r = I.roof_interval((2, np.kron(Z, Z)), np.eye(2) / 2, budget=dict(levels=(2, 3, 4), n_rays=500))
    assert r["certified"] and r["lower"] <= 0 <= r["upper"]
    for ent in r["levels"]:
        N = ent["N"]
        exact = ((N % 2) - N) / (N * (N - 1))
        assert exact - 1e-8 <= ent["check"]["lower"] <= exact
        assert ent["lower"] <= exact
    assert r["upper"] < 1e-6


@needs_siblings
@pytest.mark.parametrize("s", [0.5, 0.75])
def test_rf_flat_concurrence_squared(s):
    r = I.roof_interval(I.concurrence_squared_cost(), rho_s(s), budget=dict(levels=(2, 3), n_rays=500))
    assert r["certified"]
    assert r["lower"] <= s * s <= r["upper"]
    assert r["upper"] - s * s < 1e-4          # the grid finds the flat optimal law nearly
    assert r["lower_independent"] <= s * s <= r["upper_independent"]


@needs_siblings
def test_rf_flat_formation():
    s = 0.75
    r = I.formation_interval(rho_s(s), 2, 2, budget=dict(levels=(2, 3), n_rays=300, refine=True))
    assert r["certified"] and r["lower"] <= F(s) <= r["upper"]
    assert r["upper"] - F(s) < 1e-3


@needs_siblings
def test_random_2x3_ray_mode():
    rho = I.random_state(6, 7)
    k, K = I.linear_entropy_cost(2, 3)
    r = I.roof_interval((k, K), rho, budget=dict(levels=(2,), n_rays=300, refine=False, bipartite=(2, 3)))
    assert r["grid"]["mode"] == "rays" and "net_refusal" in r["grid"]
    assert r["certified"] and r["lower"] <= r["upper"]
    assert abs(r["upper"] - r["upper_independent"]) < 1e-9


# ---------------------------------------------------------------- refusals
@pytest.mark.parametrize("rho,msg", [
    (np.array([[0.5, 0.1], [0.0, 0.5]]), "Hermitian"),
    (np.eye(2) / 3, "trace"),
    (np.array([[1.2, 0], [0, -0.2]]), "positive"),
    (np.ones((2, 2)) / 2, "rank"),                       # pure, rank one
    (np.ones((3, 3)) / 6 + np.diag([0.5, 0, 0]), "rank"),  # rank 2, support not coordinate
    (np.eye(17) / 17, "dimension"),
    (np.eye(2)[:1] / 1, "square"),
])
def test_state_refusals(rho, msg):
    with pytest.raises(I.IntervalDomainError, match=msg):
        I.check_state(rho)


def test_cost_and_budget_refusals():
    rho = np.eye(2) / 2
    with pytest.raises(I.IntervalDomainError):
        I.roof_interval((2, np.eye(3)), rho)                           # wrong K shape
    with pytest.raises(I.IntervalDomainError):
        I.roof_interval((2, np.array([[0, 1j, 0, 0], [0] * 4, [0] * 4, [0] * 4])), rho)  # not Hermitian
    with pytest.raises(I.IntervalDomainError):
        I.roof_interval((2, np.eye(4)), rho, budget=dict(levels=(1,)))  # N < k
    with pytest.raises(I.IntervalDomainError):
        I.roof_interval((2, np.eye(4)), rho, budget=dict(colour="red"))
    with pytest.raises(I.IntervalDomainError):
        I.roof_interval((2, np.eye(4)), rho, budget=dict(grid="magic"))
    with pytest.raises(I.IntervalDomainError):
        I.roof_interval(dict(f=lambda z: 0.0, osc=1.0), rho)            # neither lip nor modulus
    with pytest.raises(I.IntervalDomainError):
        I.roof_interval("entropy", rho)
    with pytest.raises(I.IntervalDomainError):
        I.formation_interval(np.eye(6) / 6, 2, 2)                       # dA·dB ≠ d
    with pytest.raises(I.IntervalDomainError):
        I.formation_interval(np.eye(4) / 4, 1, 4)
    with pytest.raises(I.IntervalDomainError):
        I.roof_interval((2, np.eye(81)), np.eye(9) / 9, budget=dict(levels=(6,)))  # Sym^6 C^9 too big


def test_inconsistent_interval_is_an_error():
    with pytest.raises(I.InconsistentInterval):
        I._assemble([dict(value=1.0, certified=True, source="a")],
                    [dict(value=0.5, certified=True, source="b")], {})


def test_fannes_audenaert_modulus():
    import mpmath
    mpmath.mp.dps = 50
    m = I.fannes_audenaert_modulus(3)
    for h in (1e-6, 0.01, 0.3, 0.6):
        x = mpmath.mpf(h)
        val = x * mpmath.log(2, 2) - x * mpmath.log(x, 2) - (1 - x) * mpmath.log(1 - x, 2)
        assert val <= m(h) <= val + mpmath.mpf(1e-12)
    assert m(0.9) >= math.log2(3)
    m2 = I.fannes_audenaert_modulus(2)
    assert abs(m2(0.1) - (-0.1 * math.log2(0.1) - 0.9 * math.log2(0.9))) < 1e-12
