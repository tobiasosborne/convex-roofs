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


# ================================================================ round 2
import json  # noqa: E402

from core import alice_matrix, equal_expectation_decomposition, renyi_weighted  # noqa: E402
from bounds import exact_two_copies, lower_bound_two_copies, rational_primal  # noqa: E402
from hessian import orbit_tangent  # noqa: E402
from search import objective, tensor_to_x  # noqa: E402
import qutrit_moment  # noqa: E402

ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
RUNS = os.path.join(ROOT, "runs", "mc-renyi")


def _load(name):
    return json.load(open(os.path.join(RUNS, name)))


# ---------------------------------------------------------------- numerics near p = 1 and large p
@pytest.mark.parametrize("p", [1 + 2 ** -52, 1 - 1e-12, 1 + 1e-7, 1.4, 0.6, 64.0, 1024.0, 1e6])
def test_product_costs_two_at_every_order(p):
    d = 3
    T = product([singlet_pair(d), singlet_pair(d)])
    assert abs(cost(T, d, 2, p) - 2) < 1e-12
    assert abs(objective(tensor_to_x(T, d, 2), d, 2, p)[0] - 2) < 1e-12


def test_trial_cost_continuous_at_one_and_large_p():
    for d in (3, 4, 8):
        h1 = trial_cost_closed(d, 1.0)
        for s in (2 ** -52, 1e-12, 1e-8):
            assert abs(trial_cost_closed(d, 1 + s) - h1) < 1e-6
            assert abs(trial_cost_closed(d, 1 - s) - h1) < 1e-6
        assert abs(trial_cost_closed(d, 1e9) - L_inf(d)) < 1e-6
        assert abs(renyi_weighted([0.25], [4], 1024.0) - 2) < 1e-12


def test_gradient_near_one_matches_finite_differences():
    rng = np.random.default_rng(1)
    x = rng.standard_normal(18)
    x /= np.linalg.norm(x)
    for p in (1 + 1e-7, 0.6, 1.4, 50.0):
        _, g = objective(x, 3, 2, p)
        e = rng.standard_normal(18)
        h = 1e-6
        fd = (objective(x + h * e, 3, 2, p)[0] - objective(x - h * e, 3, 2, p)[0]) / (2 * h)
        assert abs(fd - g @ e) < 1e-6


def test_entry_points_check_dimensions():
    with pytest.raises(ValueError):
        to_tensor([1.0], 2, 0)
    with pytest.raises(ValueError):
        to_tensor([1.0, 2.0], 3, 1)                   # k = 3 coefficients expected
    with pytest.raises(ValueError):
        alice_matrix(np.zeros((3, 3, 3)), 3, 2)
    with pytest.raises(ValueError):
        objective(np.ones(18), 3, 0, 2.0)


# ---------------------------------------------------------------- free part (Statement 2)
@pytest.mark.parametrize("p", [1.5, 3.0, math.inf])
def test_equal_expectation_decomposition_bounds_the_roof(p):
    """R_p(τ) <= S_p(Tr_B τ): every atom of the decomposition has S_p(β) <= S_p(σ)."""
    rng = np.random.default_rng(4)
    d = 3
    G = rng.standard_normal((9, 5)) + 1j * rng.standard_normal((9, 5))
    tau = G @ G.conj().T
    tau /= np.trace(tau).real
    sig = np.einsum("abcb->ac", tau.reshape(d, d, d, d))
    w, U = np.linalg.eigh(sig)
    if p == math.inf:
        H = np.outer(U[:, -1], U[:, -1].conj())
    else:
        H = (U * w ** (p - 1)) @ U.conj().T
    q, Phi = equal_expectation_decomposition(tau, np.kron(H, np.eye(d)))
    assert np.abs((Phi * q) @ Phi.conj().T - tau).max() < 1e-12
    S = renyi(w, p)
    for j in range(Phi.shape[1]):
        assert cost(Phi[:, j].reshape(d, d), d, 1, p) <= S + 1e-10


# ---------------------------------------------------------------- the corrected Q row (Statement 8)
@pytest.mark.parametrize("d", [3, 4, 5])
def test_KdaggerK_and_corrected_Q_row(d):
    P = antisym_projector(d)
    D = np.kron(P, P)                                    # order A B A' B'
    phi = np.eye(d).reshape(-1) / math.sqrt(d)
    # K x = D (x_{AA'} ⊗ Φ_{BB'}): build the d^4 × d^2 matrix, factors reordered to A B A' B'
    K = np.zeros((d ** 4, d * d))
    for i in range(d * d):
        x = np.zeros(d * d)
        x[i] = 1
        v = np.multiply.outer(x.reshape(d, d), phi.reshape(d, d))       # axes A A' B B'
        v = np.transpose(v, (0, 2, 1, 3)).reshape(-1)                    # A B A' B'
        K[:, i] = D @ v
    KK = K.T @ K
    assert np.abs(KK - ((d - 2) / (4 * d) * np.eye(d * d) + np.outer(phi, phi) / 4)).max() < 1e-12
    Q = 4 * d / (d - 2) * K @ (np.eye(d * d) - np.outer(phi, phi)) @ K.T
    assert np.abs(Q @ Q - Q).max() < 1e-10 and round(np.trace(Q)) == d * d - 1
    ctab, labels = ppt_table_closed(d)
    t = {"1111": -1, "22": 0.5, "211": 0}
    s = {"1111": 1, "22": 1, "211": -1}
    for y in labels:
        assert abs(float(ctab["Q"][y]) - 4 / (d - 2) * (t[y] - s[y] / d)) < 1e-12
        assert abs(float(ctab["Psi"][y]) - 2 * s[y] / (d * (d - 1))) < 1e-12


# ---------------------------------------------------------------- certificates from both sides
def test_primals_match_duals():
    for d, n in [(3, 2), (4, 2), (5, 3), (8, 3)]:
        z, y, _ = rational_certificate(d, n)
        named, _ = rational_primal(d, n)
        prim = {k.replace("|", ","): Fraction(v) for k, v in named.items() if v != "0"}
        ok, msg = cc.check_primal(d, n, z, prim)
        assert ok, msg
    bad = {"22,22": Fraction(1)}
    assert not cc.check_primal(4, 2, Fraction(9, 34), bad)[0]


def test_stored_certificates():
    data = _load("ppt_lp.json")
    assert len(data["certificates"]) == 18
    for rec in data["certificates"]:
        z = Fraction(rec["zeta"])
        assert cc.check(rec["d"], rec["n"], z, [Fraction(v) for v in rec["dual"]])[0]
        assert cc.check_primal(rec["d"], rec["n"], z, {k: Fraction(v) for k, v in rec["primal"].items()})[0]


def test_worked_certificate_d3_n2():
    var, mult, obj, cons = cc.programme(3, 2)
    assert var == [("22", "22"), ("211", "211")]
    assert obj == [Fraction(1, 4), Fraction(0)]
    rec = next(r for r in _load("ppt_lp.json")["certificates"] if r["d"] == 3 and r["n"] == 2)
    assert [Fraction(v) for v in rec["dual"]] == [0, 0, 0, 0]


# ---------------------------------------------------------------- qutrits, two copies (Statement 8)
def test_qutrit_fourth_moment_identity():
    ok, _, _ = qutrit_moment.check()
    assert ok


def test_qutrit_fourth_moment_on_random_vectors():
    rng = np.random.default_rng(9)
    for _ in range(50):
        q = schmidt_probs(random_ladder(3, 2, rng), 3, 2)
        assert (q ** 4).sum() <= 4 / 4 ** 4 + 1e-14
    assert lower_bound_two_copies(3, 4.0, 0.25) == (2.0, "qutrit_fourth_moment")
    assert exact_two_copies(3, 3.5) == 2.0 and exact_two_copies(4, 3.0) is None


# ---------------------------------------------------------------- stability (Statement 9)
@pytest.mark.parametrize("d,values", [(3, {0, 1}), (4, {0, 1, 2})])
def test_product_quadratic_form_spectrum(d, values):
    A, B, TB = hessian_matrices(d)
    w = np.linalg.eigvalsh(-A)
    assert set(np.round(w).astype(int)) == values and np.allclose(w, np.round(w), atol=1e-9)


def test_product_unstable_at_infinity_only():
    import run_twocopy as rt
    assert abs(rt.pinf_family(3, 0.01) - 1.99971160518827) < 1e-12
    for d in (3, 5):
        for t in (1e-2, 1e-3, 1e-4):
            assert rt.pinf_family(d, t) < 2
    T = product([singlet_pair(3, 0, 1)] * 2) + 1e-3 * product([singlet_pair(3, 0, 2)] * 2) \
        + 1e-3 * product([singlet_pair(3, 1, 2)] * 2)
    assert cost(T, 3, 2, 20.0) > 2                          # finite order: still above 2


@pytest.mark.parametrize("d", [3, 4])
def test_orbit_dimensions(d):
    assert orbit_tangent(tensor_to_x(trial_vector(d), d, 2), d).shape[1] == d * d - 1
    x0 = tensor_to_x(product([singlet_pair(d), singlet_pair(d)]), d, 2)
    assert orbit_tangent(x0, d).shape[1] == 8 * (d - 2)


# ---------------------------------------------------------------- three copies
def test_placed_trial_lone_site():
    import run_threecopy as r3
    for w in range(3):
        Sj, _, _ = site_entropies_of(r3.placed_trial(4, w))
        assert abs(Sj[w] - 1) < 1e-12 and all(abs(Sj[i] - 2) < 1e-12 for i in range(3) if i != w)


def site_entropies_of(T):
    from core import site_entropies
    return site_entropies(T, 4, 3, 2.0)


# ---------------------------------------------------------------- the delivered data
@pytest.mark.parametrize("d", [3, 4, 5, 6, 7, 8])
def test_twocopy_json_intervals(d):
    j = _load(f"twocopy_d{d}.json")
    for r in j["rows"]:
        p = math.inf if r["p"] == "inf" else r["p"]
        wit = min(2.0, trial_cost_closed(d, p))
        assert r["lower"] <= r["upper"]
        assert r["b2_lo"] == 1 - r["upper"] / 2 and r["b2_hi"] == 1 - r["lower"] / 2
        assert r["best_found"] >= r["lower"] - 1e-9          # the search never beats a proof
        if r["exact"]:
            assert r["lower"] == r["upper"]
        else:
            assert abs(r["upper"] - wit) < 1e-15
        if d == 3 and p <= 4:
            assert r["exact"] and r["b2_lo"] == 0 and r["b2_hi"] == 0
        if p == math.inf:
            assert r["exact"] and r["upper"] == L_inf(d)
    row = next(r for r in j["rows"] if r["p"] == 0.75)
    if d == 3:
        assert row["b2_lo"] == 0.0 and row["b2_hi"] == 0.0


@pytest.mark.parametrize("d", [3, 4])
def test_threecopy_json_intervals(d):
    j = _load(f"threecopy_d{d}.json")
    for r in j["rows"]:
        p = math.inf if r["p"] == "inf" else r["p"]
        assert abs(r["upper"] - min(3.0, trial_cost_closed(d, p) + 1)) < 1e-15
        assert r["lower"] <= r["upper"] and r["best_found"] >= r["lower"] - 1e-9
        assert r["b3_lo"] == 1 - r["upper"] / 3
    if d == 3:
        assert all(r["exact"] for r in j["rows"] if r["p"] != "inf" and r["p"] <= 2)
