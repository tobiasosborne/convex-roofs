"""Tests of explore/large-n (predictions 1, 2, 3, 6a): closed forms, independent recomputations,
the coherence identity, and the size refusal.
Run: bin/light -- .venv/bin/python -B -m pytest -q test/large-n
"""
import itertools
import math
import os
import sys

import numpy as np
import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src", "large-n"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src", "mc-renyi"))
import boson_corrections as bc  # noqa: E402
import lab_clusters as lc  # noqa: E402
import lab_planar as lp  # noqa: E402
import page_house as ph  # noqa: E402
from core import cost, trial_cost_closed  # noqa: E402


def entropy_bits(rho):
    w = np.clip(np.linalg.eigvalsh(rho), 0, None)
    w = w[w > 1e-15]
    return float(-(w * np.log2(w)).sum())


# ---------------------------------------------------------------- prediction 2: the planar threshold
@pytest.mark.parametrize("d", [3, 4, 5])
def test_threshold_is_the_root_of_the_mc_renyi_closed_form(d):
    pt = float(lp.p_T(d))
    assert abs(trial_cost_closed(d, pt) - 2.0) < 1e-9


def test_threshold_expansion():
    """(p_T - 2) d -> 2/ln 2, and the next correction is O(1/d²)."""
    for d in (1024, 4096):
        pt = lp.p_T(d)
        assert abs(float((pt - 2) * d) - 2 / math.log(2)) < 8.0 / d


@pytest.mark.parametrize("d", [3, 4, 5, 6, 7, 8])
def test_trial_purity_closed_form(d):
    assert abs(float(2 ** (-lp.trial_renyi(d, 2))) - float(lp.purity_closed(d))) < 1e-30


# ---------------------------------------------------------------- the replica sectors of Ψ_T ⊗ Ψ_T
@pytest.mark.parametrize("d", [3, 4])
def test_sector_law_is_diagonal_and_gives_the_purity(d):
    r = lc.replica_sectors_of_trial(d)
    law = r["joint_law"]
    assert abs(sum(law.values()) - 1) < 1e-12
    for key, w in law.items():
        y1, y2 = key.split(",")
        if y1 != y2:
            assert w < 1e-12
        else:
            assert abs(w - r["site_marginal_law"][y1]) < 1e-12
    assert abs(r["purity_from_sectors"] - r["purity_closed"]) < 1e-12


def test_sector_projectors_resolve_the_identity():
    P = lc.sector_projectors(4)
    k = 6
    S = sum(P.values())
    assert np.allclose(S, np.eye(k * k), atol=1e-12)
    for a, b in itertools.combinations(P.values(), 2):
        assert np.allclose(a @ b, 0, atol=1e-12)
    dims = {y: round(float(np.trace(Py))) for y, Py in P.items()}
    assert dims == {"22": 20, "211": 15, "1111": 1}


def test_qutrit_baryon_costs_four_bits():
    out = lc.baryon_qutrit()
    for v in out["costs"].values():
        assert abs(v - 4.0) < 1e-9


@pytest.mark.parametrize("d,p", [(3, math.inf), (3, 5.0), (4, 4.0)])
def test_paired_four_site_vector_costs_twice_the_pair(d, p):
    T = lc.four_site(d, ((0, 1), (2, 3)))
    assert abs(cost(T, d, 4, p) - 2 * trial_cost_closed(d, p)) < 1e-9


# ---------------------------------------------------------------- prediction 6a: the boson correction
def test_schur_weyl_level_small_N_by_hand():
    """N = 3, qubit (a, b): λ = (2, 1) has f = 2 and probability 2·s_(2,1)(a, b) = 2ab; so L_3 = 2ab/3."""
    a, b = 0.8, 0.2
    L, tot = bc.level(3, (a, b))
    assert abs(float(tot) - 1) < 1e-14          # the inputs are doubles, so (a + b)^3 = 1 to 1e-16
    assert abs(float(L) - 2 * a * b / 3) < 1e-14


@pytest.mark.parametrize("s", [(0.6, 0.3, 0.1), (1 / 3, 1 / 3, 1 / 3)])
def test_schur_weyl_law_is_normalised(s):
    _, tot = bc.level(12, s)
    assert abs(float(tot) - 1) < 1e-14          # total (Σ s)^N, Σ s = 1 up to rounding of the doubles


def test_flat_qubit_coefficient():
    """N (S - L_N) between N = 256 and 512 grows by c·1 with c -> (r-1)(r+2)/4 = 1."""
    g = []
    for N in (256, 512):
        L, _ = bc.level(N, (0.5, 0.5))
        g.append(N * (1 - float(L)))
    assert abs((g[1] - g[0]) - 1.0) < 0.01


# ---------------------------------------------------------------- prediction 1: the Page solver
def symmetric_isometry(D, N, occ):
    """Columns: normalised symmetric states |o> in (C^D)^{⊗N}."""
    W = np.zeros((D ** N, len(occ)))
    for j, o in enumerate(occ):
        word = [w for w in range(D) for _ in range(o[w])]
        perms = set(itertools.permutations(word))
        for pw in perms:
            W[np.ravel_multi_index(pw, (D,) * N), j] = 1.0
        W[:, j] /= math.sqrt(len(perms))
    return W


def one_particle(Gfull, D, N, i):
    T = Gfull.reshape((D,) * (2 * N))
    keep_in, keep_out = i, N + i
    idx = list(range(2 * N))
    letters = "abcdefghijklmnop"
    ins = [letters[k] for k in range(N)]
    outs = [letters[N + k] for k in range(N)]
    for k in range(N):
        if k != i:
            outs[k] = ins[k]
    sub = "".join(ins) + "".join(outs) + "->" + ins[i] + outs[i]
    return np.einsum(sub, T)


def total_correlation(G, D, N):
    return sum(entropy_bits(one_particle(G, D, N, i)) for i in range(N)) - entropy_bits(G)


@pytest.mark.parametrize("n,N", [(1, 3), (2, 2)])
def test_coherence_formula_and_the_correlation_identity(n, N):
    """Fock-basis formula for C(Γ) against the full tensor space; and C = nN d + T(Γ) - T(ΔΓ)."""
    x, z = 0.5, 0.0
    P = ph.Problem(ph.house_state(x, z), n, N)
    G, _ = P.solve()
    assert P.residual(G) < 1e-8
    W = symmetric_isometry(P.D, N, P.occ)
    Gfull = W @ G @ W.T
    DG = np.diag(np.diag(Gfull))
    C_full = entropy_bits(DG) - entropy_bits(Gfull)
    assert abs(P.coherence(G) - C_full) < 1e-8
    for i in range(N):
        assert np.allclose(one_particle(Gfull, P.D, N, i), P.sigma, atol=1e-7)
    rhs = n * N * ph.d_rate(x, z) + total_correlation(Gfull, P.D, N) - total_correlation(DG, P.D, N)
    assert abs(C_full - rhs) < 1e-6


def test_one_boson_gives_the_coherence_of_the_product():
    P = ph.Problem(ph.house_state(0.5, 0.0), 3, 1)
    G, _ = P.solve()
    assert abs(P.coherence(G) / 3 - ph.d_rate(0.5, 0.0)) < 1e-8


def test_mixing_two_sources_gains_at_most_one_bit():
    P = ph.Problem(ph.house_state(0.5, 0.0), 2, 3)
    G1 = P.formation_source(0.5, 0.0)
    G2 = P.random_phase_source()
    c1, c2 = P.coherence(G1), P.coherence(G2)
    for lam in (0.1, 0.3, 0.5, 0.9):
        cm = P.coherence(lam * G1 + (1 - lam) * G2)
        assert cm >= lam * c1 + (1 - lam) * c2 - ph.h2(lam) - 1e-9
        assert cm <= lam * c1 + (1 - lam) * c2 + 1e-9          # C is convex


def test_sources_have_the_right_one_particle_state():
    P = ph.Problem(ph.house_state(0.5, 0.0), 2, 3)
    for G in (P.formation_source(0.5, 0.0), P.random_phase_source()):
        assert abs(np.trace(G) - 1) < 1e-10
        assert P.residual(G) < 1e-10


def test_page_grid_refuses_large_fock_spaces():
    with pytest.raises(ValueError):
        ph.run(0.5, 0.0, [(1, 2), (6, 2)], tag="_refusal_test")
    assert not os.path.exists(os.path.join(HERE, "..", "..", "runs", "large-n", "page_house_refusal_test.json"))
