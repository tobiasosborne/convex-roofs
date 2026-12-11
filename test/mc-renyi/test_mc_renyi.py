"""Tests of node mc-renyi.  Closed forms first, then refusals, then the bounds and the Hessian.
Run: bin/light -- .venv/bin/python -B -m pytest -q test/mc-renyi
"""
import math
import os
import sys
from fractions import Fraction

import numpy as np
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "src", "mc-renyi"))
from core import (antisym_projector, check_n, cost, embedding, product, random_ladder, renyi,  # noqa: E402
                  schmidt_probs, singlet_pair, to_tensor, trial_cost_closed, trial_probs_closed,
                  trial_vector)
from bounds import L_inf, lam_star, ppt_table_closed, ppt_table_numeric, rational_certificate  # noqa: E402
from hessian import fd_hessian_check, hessian_matrices, hessian_Sp  # noqa: E402
from search import search  # noqa: E402
import check_certificate as cc  # noqa: E402

PS = [0.3, 0.5, 1, 2, 3.7, math.inf]


# ---------------------------------------------------------------- closed forms
@pytest.mark.parametrize("p", PS)
def test_d3_one_copy_cost_is_one_bit(p):
    rng = np.random.default_rng(1)
    for _ in range(20):
        T = random_ladder(3, 1, rng)
        assert abs(cost(T, 3, 1, p) - 1.0) < 1e-10


@pytest.mark.parametrize("d", [4, 5, 6, 7])
def test_one_copy_spectrum_pairs_and_range(d):
    rng = np.random.default_rng(d)
    m = d // 2
    for _ in range(10):
        q = schmidt_probs(random_ladder(d, 1, rng), d, 1)
        q = q[: 2 * m]
        assert np.allclose(q[0::2], q[1::2], atol=1e-10)          # equal pairs
        for p in PS:
            v = renyi(q, p)
            assert 1 - 1e-10 <= v <= 1 + math.log2(m) + 1e-10
    flat = sum(singlet_pair(d, 2 * j, 2 * j + 1) for j in range(m)) / math.sqrt(m)
    for p in PS:
        assert abs(cost(flat, d, 1, p) - (1 + math.log2(m))) < 1e-10
        assert abs(cost(singlet_pair(d), d, 1, p) - 1) < 1e-12


@pytest.mark.parametrize("d", [3, 4, 5, 6])
def test_trial_vector_closed_form(d):
    q = np.sort(schmidt_probs(trial_vector(d), d, 2))
    assert np.allclose(q, np.sort(trial_probs_closed(d)), atol=1e-12)
    assert abs(q.max() - lam_star(d)) < 1e-12
    for p in PS:
        assert abs(renyi(q, p) - trial_cost_closed(d, p)) < 1e-10
    assert abs(trial_cost_closed(d, math.inf) - L_inf(d)) < 1e-12


def test_werner_holevo_formula_d3():
    # Werner–Holevo eq. (11): ||S⊗S(Φm)||_p = (1/3)(1 + 2^{3-2p})^{1/p}
    for p in [1.5, 2, 4.7823, 7]:
        val = (1 / 3) * (1 + 2 ** (3 - 2 * p)) ** (1 / p)
        assert abs(trial_cost_closed(3, p) - p / (1 - p) * math.log2(val)) < 1e-12


@pytest.mark.parametrize("p", PS)
def test_product_vectors_add(p):
    rng = np.random.default_rng(7)
    a, b = random_ladder(5, 1, rng), random_ladder(5, 1, rng)
    assert abs(cost(product([a, b]), 5, 2, p) - cost(a, 5, 1, p) - cost(b, 5, 1, p)) < 1e-9


@pytest.mark.parametrize("d", [3, 4, 5])
def test_pinf_bound_on_random_vectors(d):
    rng = np.random.default_rng(11)
    for _ in range(30):
        q = schmidt_probs(random_ladder(d, 2, rng), d, 2)
        assert q.max() <= lam_star(d) + 1e-12


def test_irreducible_commutant_is_scalar():
    """The only operators on V ⊗ V commuting with (Λ²U1)⊗(Λ²U2) for random U1, U2 are scalars."""
    d = 4
    E = embedding(d)
    rng = np.random.default_rng(3)

    def lam2(U):
        return E.T @ np.kron(U, U) @ E

    def haar(n):
        Z = rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))
        Q, R = np.linalg.qr(Z)
        return Q * (np.diag(R) / abs(np.diag(R)))
    gs = [np.kron(lam2(haar(d)), lam2(haar(d))) for _ in range(3)]
    n = gs[0].shape[0]
    rows = [np.kron(g, np.eye(n)) - np.kron(np.eye(n), g.T) for g in gs]     # vec(gX - Xg) = 0
    ns = n * n - np.linalg.matrix_rank(np.vstack(rows), tol=1e-8)
    assert ns == 1


# ---------------------------------------------------------------- refusals
@pytest.mark.parametrize("bad", [0, -1, "x", float("nan")])
def test_refuses_bad_p(bad):
    with pytest.raises(ValueError):
        renyi([0.5, 0.5], bad)


def test_refuses_bad_d_and_n():
    with pytest.raises(ValueError):
        embedding(1)
    with pytest.raises(ValueError):
        embedding(2.5)
    with pytest.raises(ValueError):
        check_n(0, 3)
    with pytest.raises(ValueError):
        check_n(4, 9)          # 9^8 entries: over the size limit
    with pytest.raises(ValueError):
        hessian_Sp(3, 1.0)     # the expansion needs p > 1
    with pytest.raises(ValueError):
        ppt_table_closed(2)


# ---------------------------------------------------------------- bounds and certificates
@pytest.mark.parametrize("d", [3, 4])
def test_ppt_table_numeric_equals_closed(d):
    tab, t, labels = ppt_table_numeric(d)
    ctab, cl = ppt_table_closed(d)
    assert max(abs(tab[r][y] - float(ctab[r][y])) for r in ctab for y in cl) < 1e-10
    assert {y: round(t[y], 12) for y in labels} == {y: float(v) for y, v in cc.TV.items() if y in labels}


@pytest.mark.parametrize("d", [3, 4])
def test_exact_table(d):
    ex = cc.exact_table(d)
    cl, cols = cc.table(d)
    assert all(ex[r][c] == cl[r][c] for r in cl for c in cols)


@pytest.mark.parametrize("d,n,expected", [(3, 1, Fraction(1, 2)), (3, 2, Fraction(1, 4)),
                                          (3, 3, Fraction(1, 8)), (4, 1, Fraction(1, 2))])
def test_certificates_exact(d, n, expected):
    z, y, val = rational_certificate(d, n)
    assert z == expected
    ok, msg = cc.check(d, n, z, y)
    assert ok, msg


def test_certificate_checker_rejects_a_false_value():
    z, y, val = rational_certificate(4, 2)
    ok, _ = cc.check(4, 2, Fraction(1, 4), y)        # 1/4 is not proved by this dual vector
    assert not ok


# ---------------------------------------------------------------- Hessian at the product point
@pytest.mark.parametrize("d", [3, 4])
def test_hessian_structure(d):
    A, B, TB = hessian_matrices(d)
    assert np.abs(B).max() < 1e-12                       # the in-support block vanishes
    w = np.linalg.eigvalsh(-A)
    assert np.sum(np.abs(w) < 1e-9) == 8 * (d - 2)        # the orbit of products of minimisers
    nz = np.sort(w[np.abs(w) > 1e-9])
    assert np.allclose(nz, np.round(nz), atol=1e-9) and nz.min() > 0.5 and nz.max() < 2.5
    for p in [1.5, 3.0, 6.0]:
        H = hessian_Sp(d, p, (A, B, TB))
        wh = np.linalg.eigvalsh(H)
        assert abs(wh[wh > 1e-9].min() - p / ((p - 1) * math.log(2))) < 1e-9
        if p >= 2:   # below p = 2 the finite difference carries an error of order h^(2p-2)
            rng = np.random.default_rng(5)
            c = rng.standard_normal(len(TB))
            c /= np.linalg.norm(c)
            assert abs(fd_hessian_check(d, p, c @ TB, h=1e-3) - c @ H @ c) < 1e-4


# ---------------------------------------------------------------- search, small
def test_search_d3():
    v2, _, _ = search(3, 2, 2.0, starts=3, seed=0)
    assert abs(v2 - 2.0) < 1e-8
    v6, _, _ = search(3, 2, 6.0, starts=3, seed=0, extra_starts=[trial_vector(3)])
    assert abs(v6 - trial_cost_closed(3, 6.0)) < 1e-8
    v1, _, _ = search(3, 2, 1.0, starts=3, seed=0)
    assert abs(v1 - 2.0) < 1e-6           # Yura: F_2 = 2 at p = 1
