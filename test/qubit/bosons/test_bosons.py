"""Do the two-mode boson tools of qb-bosons agree with bo-gap, rb-bosons and direct tensor checks?
Command from the repository root:
    bin/light -- .venv/bin/python -B -m pytest -p no:cacheprovider test/qubit/bosons
Tested first against the closed forms of bo-gap (levels -1/(N-1), -1/N at the centre).
"""
import sys
from fractions import Fraction
from math import comb
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src/qubit/bosons"))
import levels
from twomode import (COSTS, axis_level_exact, bloch_of, closest_mixture_distance, collective,
                     condensate, cost_operator, dicke_isometry, hamiltonian, level_bracket,
                     marginal, partial_transpose_first, roof, rounding_errors, second_quantise,
                     spinor, symbol, symmetric_operator)

RNG = np.random.default_rng(20261209)


def unit(v):
    return v / np.linalg.norm(v)


# bo-gap first.

@pytest.mark.parametrize("n", range(2, 11))
def test_bo_gap_closed_form(n):
    expected = Fraction(-1, n - 1) if n % 2 == 0 else Fraction(-1, n)
    assert axis_level_exact("sq", n, 0) == expected
    b = level_bracket(hamiltonian(cost_operator("sq"), n), [0, 0, 0])
    assert b["lower"] - 1e-9 <= float(expected) <= b["upper"] + 1e-9
    assert b["upper"] - b["lower"] < 1e-7


def test_bo_gap_hamiltonian_identity():
    for n in (2, 5, 9):
        dz = second_quantise(np.diag([1, -1]), n)
        h = hamiltonian(cost_operator("sq"), n)
        assert np.allclose(h, (dz @ dz - n * np.eye(n + 1)) / (n * (n - 1)))
        h3 = hamiltonian(cost_operator("cube"), max(n, 3))
        m = max(n, 3)
        dz = second_quantise(np.diag([1, -1]), m)
        assert np.allclose(h3, (dz @ dz @ dz - (3 * m - 2) * dz) / (m * (m - 1) * (m - 2)))


# The building blocks.

def test_symbols_and_marginals_against_tensors():
    for name in COSTS:
        kk = cost_operator(name)
        for n in (COSTS[name]["k"], 6):
            h = hamiltonian(kk, n)
            for _ in range(4):
                p = unit(RNG.normal(size=3))
                assert abs(symbol(h, p) - COSTS[name]["f"](p)) < 1e-12
    n = 5
    a = RNG.normal(size=(n + 1, n + 1)) + 1j * RNG.normal(size=(n + 1, n + 1))
    g = a @ a.conj().T
    g /= np.trace(g)
    v = dicke_isometry(n)
    full = v @ g @ v.T
    for k in (1, 2, 3, 4):
        pt = np.einsum("aibi->ab", full.reshape(2 ** k, 2 ** (n - k), 2 ** k, 2 ** (n - k)))
        vk = dicke_isometry(k)
        assert np.allclose(vk.T @ pt @ vk, marginal(g, k))
        assert np.allclose(vk @ vk.T @ pt @ vk @ vk.T, pt)
    # one-body Bloch vector of a condensate
    p = unit(RNG.normal(size=3))
    c = condensate(p, 7)
    assert np.allclose(bloch_of(np.outer(c, c.conj())), p)


def test_perp_is_identity_minus_sq_on_two_bosons():
    assert np.allclose(cost_operator("perp"), np.eye(3) - cost_operator("sq"))
    assert np.allclose(symmetric_operator(["xx", "yy", "zz"]), np.eye(3))


# Statement 2: the circular occupation matrix of a sphere law.

def test_circular_matrix_of_a_condensate():
    n = 6
    minus, plus = np.array([1, -1j]) / np.sqrt(2), np.array([1, 1j]) / np.sqrt(2)
    for _ in range(5):
        p = unit(RNG.normal(size=3))
        z = spinor(p)
        ap, am = np.vdot(plus, z), np.vdot(minus, z)
        amp = np.array([np.sqrt(comb(n, j)) * ap ** j * am ** (n - j) for j in range(n + 1)])
        a = np.sqrt([comb(n, j) / 2 ** n for j in range(n + 1)])
        g = np.outer(amp, amp.conj()) / np.outer(a, a)
        zeta = p[2] + 1j * p[0]
        for j in range(n + 1):
            for l in range(j, n + 1):
                want = (1 + p[1]) ** j * (1 - p[1]) ** (n - l) * zeta ** (l - j)
                assert abs(g[j, l] - want) < 1e-12
        # on the circle (n_y = 0) every diagonal is constant
    p = np.array([np.sin(0.7), 0, np.cos(0.7)])
    z = spinor(p)
    ap, am = np.vdot(plus, z), np.vdot(minus, z)
    amp = np.array([np.sqrt(comb(n, j)) * ap ** j * am ** (n - j) for j in range(n + 1)])
    g = np.outer(amp, amp.conj()) / np.outer(a, a)
    for d in range(n + 1):
        assert np.allclose(np.diag(g, d), np.exp(1j * 0.7 * d))


# Statement 3: t(K_2) is the spread of the quadratic form on the qubit.

def test_double_excitation_is_spread():
    for _ in range(3):
        c = RNG.normal(size=(3, 3))
        c = (c + c.T) / 2
        labels, coeffs = [], []
        for i, a in enumerate("xyz"):
            for j, b in enumerate("xyz"):
                labels.append(a + b)
                coeffs.append(c[i, j])
        k2 = symmetric_operator(labels, coeffs)
        best = 0
        u, w = np.polynomial.legendre.leggauss(200)
        for x in u:
            for phi in np.linspace(0, 2 * np.pi, 400, endpoint=False):
                p = np.array([np.sqrt(1 - x * x) * np.cos(phi), np.sqrt(1 - x * x) * np.sin(phi), x])
                zz = spinor(p)
                perp = np.array([-np.conj(zz[1]), np.conj(zz[0])])
                vp = np.array([perp[0] ** 2, np.sqrt(2) * perp[0] * perp[1], perp[1] ** 2])
                vz = np.array([zz[0] ** 2, np.sqrt(2) * zz[0] * zz[1], zz[1] ** 2])
                best = max(best, abs(vp.conj() @ k2 @ vz))
        ev = np.linalg.eigvalsh(c)
        assert best <= ev[-1] - ev[0] + 1e-9
        assert best >= ev[-1] - ev[0] - 2e-3


# Statement 4: the three costs.

def test_square_turned_about_the_axis():
    h4 = hamiltonian(cost_operator("sq"), 4)
    a = level_bracket(h4, [0.18, 0.24, 0.2])
    b = level_bracket(h4, [0.3, 0, 0.2])
    assert abs(a["lower"] - (-0.2)) < 1e-7 and abs(b["lower"] - (-0.2)) < 1e-7  # rb-bosons St. 5, first case
    h2 = hamiltonian(cost_operator("sq"), 2)
    w = 1 - np.sqrt(1 - 0.09 - 0.64)
    c = level_bracket(h2, [0.48, 0.64, 0.3])
    assert abs(c["lower"] - (w + 0.09 / w - 1)) < 1e-7  # rb-bosons St. 5, N = 2 case


def test_perp_exact_on_axis_and_not_off_it():
    for n in (2, 3, 6, 11):
        h = hamiltonian(cost_operator("perp"), n)
        assert np.linalg.eigvalsh(h)[0] > -1e-12  # H_N >= 0, poles give zero
        assert axis_level_exact("perp", n, Fraction(1, 3)) == 0
    b = level_bracket(hamiltonian(cost_operator("perp"), 2), [0.3, 0, 0])
    assert roof("perp", [0.3, 0, 0]) - b["upper"] > 0.04


def test_perp_two_boson_level_in_closed_form():
    h = hamiltonian(cost_operator("perp"), 2)
    for _ in range(6):
        r = RNG.uniform(0, 0.97) * unit(RNG.normal(size=3))
        want = (r[0] ** 2 + r[1] ** 2) / (1 + np.sqrt(1 - r @ r))
        b = level_bracket(h, r)
        assert b["lower"] - 1e-8 <= want <= b["upper"] + 1e-8


@pytest.mark.parametrize("n", [2, 3, 5, 8])
def test_perp_contact_moves_two_bosons(n):
    # <z' z' z^(n-2)| H_n |z^n> has modulus r_perp^2 / binom(n, 2); a one-body field gives zero
    p = np.array([0.6, 0, 0.8])
    z = spinor(p)
    perp = np.array([-np.conj(z[1]), np.conj(z[0])])
    roots = np.exp(2j * np.pi * np.arange(n + 1) / (n + 1))

    def power(u):
        return np.array([np.sqrt(comb(n, j)) * u[0] ** (n - j) * u[1] ** j for j in range(n + 1)])

    pair = sum(power(z + e * perp) * e ** -2 for e in roots) / (n + 1) / comb(n, 2)
    v = condensate(p, n)
    h = hamiltonian(cost_operator("perp"), n)
    assert abs(abs(np.vdot(pair, h @ v)) - 0.36 / comb(n, 2)) < 1e-12
    for op in collective(n):
        assert abs(np.vdot(pair, op @ v)) < 1e-12


@pytest.mark.parametrize("n", [3, 6])
def test_perp_is_below_its_roof_off_the_axis(n):
    b = level_bracket(hamiltonian(cost_operator("perp"), n), [0.6, 0, 0.1])
    assert roof("perp", [0.6, 0, 0.1]) - b["upper"] > 1e-3


def test_cube_gap_bound_on_the_cone():
    # gap <= (3N-2)(1+r_z)/(4(N-1)(N-2)) with equality on the axis when 4 divides N: exact rationals
    for n in range(3, 41):
        for i in range(-20, 11):
            rz = Fraction(i, 20)
            gap = (3 * rz - 1) / 4 - axis_level_exact("cube", n, rz)
            bound = Fraction(3 * n - 2, 4 * (n - 1) * (n - 2)) * (1 + rz)
            assert 0 <= gap <= bound
            if n % 4 == 0:
                assert gap == bound
    for n in (4, 7):
        rz, rho = -0.1, 0.4
        b = level_bracket(hamiltonian(cost_operator("cube"), n), [rho, 0, rz])
        assert (3 * rz - 1) / 4 - b["lower"] <= (3 * n - 2) * (1 + rz) / (4 * (n - 1) * (n - 2)) + 1e-8


@pytest.mark.parametrize("n", [3, 4, 5, 6, 8])
def test_cube_axis_levels(n):
    kk = cost_operator("cube")
    for rz in (0, Fraction(3, 10), Fraction(-1, 2)):
        exact = axis_level_exact("cube", n, rz)
        b = level_bracket(hamiltonian(kk, n), [0, 0, float(rz)])
        assert b["lower"] - 1e-8 <= float(exact) <= b["upper"] + 1e-8
        assert float(exact) <= roof("cube", [0, 0, float(rz)]) + 1e-15
    assert roof("cube", [0, 0, 0]) == -0.25
    # on the cone the roof is flat: the south pole and the circle at height 1/2 attain it
    pts = [np.array([np.sqrt(3) / 2 * np.cos(a), np.sqrt(3) / 2 * np.sin(a), 0.5])
           for a in (0.3, 2.0, 4.4)]
    for wts in ([0.2, 0.3, 0.1, 0.4], [0.5, 0.1, 0.1, 0.3]):
        mean = wts[0] * np.array([0, 0, -1.0]) + sum(w * p for w, p in zip(wts[1:], pts))
        cost = -wts[0] + sum(wts[1:]) / 8
        assert abs(roof("cube", mean) - cost) < 1e-12
    t = np.linspace(-1, 1, 2001)
    assert np.all(t ** 3 - (3 * t - 1) / 4 >= -1e-15)


# Statement 5: last-particle rounding.

@pytest.mark.parametrize("n", [2, 4, 6])
def test_rounding_middle_dicke(n):
    v = np.zeros(n + 1)
    v[n // 2] = 1
    state = np.outer(v, v)
    errors, mean_err, mass, (pts, w, _) = rounding_errors(state, [2], nu=64)
    assert abs(mass - 1) < 1e-12 and mean_err < 1e-12
    assert abs(errors[2] - 2 * n / (n * n - 1)) < 1e-10
    assert abs(w @ pts[:, 2] ** 2 - 1 / (n + 1)) < 1e-12
    assert abs(closest_mixture_distance(marginal(state, 2))[0] - 1 / (n - 1)) < 1e-6


def test_rounding_random_state_obeys_sharp_bound():
    n = 7
    a = RNG.normal(size=n + 1) + 1j * RNG.normal(size=n + 1)
    a /= np.linalg.norm(a)
    state = np.outer(a, a.conj())
    errors, mean_err, mass, _ = rounding_errors(state, [2, 3, 7], nu=96)
    assert abs(mass - 1) < 1e-10 and mean_err < 1e-10
    for k, e in errors.items():
        assert e <= min(2, (2 + np.sqrt(2)) * k / n)


def test_circular_condensates_round_exactly():
    n = 4
    p, m = condensate([0, 1, 0], n), condensate([0, -1, 0], n)
    state = 0.5 * (np.outer(p, p.conj()) + np.outer(m, m.conj()))
    errors, mean_err, mass, _ = rounding_errors(state, [2, 3], nu=64,
                                                decomposition=[(0.5, p), (0.5, m)])
    assert max(errors.values()) < 1e-10
    # the same state split into its two cat vectors rounds with an error
    cats = [(0.5, (p + s * m) / np.linalg.norm(p + s * m)) for s in (1, -1)]
    errors, _, _, _ = rounding_errors(state, [2], nu=64, decomposition=cats)
    assert errors[2] > 0.1


@pytest.mark.parametrize("n", [2, 3, 6])
def test_cat_split_error_is_one_minus_the_mean_square_height(n):
    p, m = condensate([0, 1, 0], n), condensate([0, -1, 0], n)
    state = 0.5 * (np.outer(p, p.conj()) + np.outer(m, m.conj()))
    cats = [(0.5, (p + s * m) / np.linalg.norm(p + s * m)) for s in (1, -1)]
    errors, _, _, (pts, w, _) = rounding_errors(state, [2], nu=64, decomposition=cats)
    assert errors[2] >= 1 - w @ pts[:, 1] ** 2 - 1e-10 > 1e-3


def test_partial_transpose_sees_the_dicke_pair():
    g = np.zeros((3, 3))
    g[1, 1] = 1
    assert np.linalg.eigvalsh(partial_transpose_first(g))[0] < -0.4
    c = condensate(unit(RNG.normal(size=3)), 3)
    assert np.linalg.eigvalsh(partial_transpose_first(np.outer(c, c.conj())))[0] > -1e-12


# The run.

def test_level_run_covers_every_bracket_once():
    todo = levels.tasks()
    assert len(todo) == len({(name, tuple(r), n) for name, r, n in todo}) == 279


# Refusals.

def test_refusals():
    with pytest.raises(ValueError):
        second_quantise(np.eye(2), 0)
    with pytest.raises(ValueError):
        hamiltonian(cost_operator("cube"), 2)
    with pytest.raises(ValueError):
        marginal(np.eye(3) / 3, 3)
    with pytest.raises(ValueError):
        level_bracket(hamiltonian(cost_operator("sq"), 3), [0.8, 0.8, 0])
    with pytest.raises(ValueError):
        hamiltonian(np.array([[0, 1], [0, 0]]), 3)
    with pytest.raises(ValueError):
        roof("cube", [0.7, 0, 0])
    with pytest.raises(ValueError):
        closest_mixture_distance(np.eye(5) / 5)
    with pytest.raises(ValueError):
        cost_operator("quartic")
    with pytest.raises(ValueError):
        axis_level_exact("sq", 1, 0)
    with pytest.raises(ValueError):
        rounding_errors(np.eye(2) / 2, [1])
