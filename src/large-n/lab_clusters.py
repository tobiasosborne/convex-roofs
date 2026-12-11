"""Pairs or larger clusters in the Rényi laboratory (explore/large-n, predictions 3 and 4).

Question: on V = Λ²(C^d), is the least Rényi cost m_4(p, d) on four copies equal to twice the
two-copy candidate, 2·min{2, S_p(Ψ_T)} ("mean field of pairs is exact")?  And three side
questions that calibrate the replica picture: (i) the per-site replica sectors (22, 211, 1111 of
Λ²⊗Λ²) of Ψ_T ⊗ Ψ_T, whose weights reproduce the purity; (ii) the cost of the qutrit 'baryon',
the SU(3)-invariant vector of V^{⊗3} at d = 3; (iii) the best vector in the three-dimensional
family of four-site vectors invariant under U on sites 1, 2 and Ū on sites 3, 4.

Uses the accepted code of nodes/mc-renyi.md (src/mc-renyi/core.py, search.py) for the cost and
its gradient; everything else is here.  Exact command:
  bin/light -- .venv/bin/python src/large-n/lab_clusters.py [--quick]
Writes runs/large-n/lab_clusters.json.  Numerical: L-BFGS from seeded Gaussian and structured
starts (seed 20261211), eigenvalue floor 1e-13 relative (mc-renyi convention).
"""
from __future__ import annotations

import functools
import itertools
import json
import math
import os
import subprocess
import sys

import numpy as np
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "mc-renyi"))
from core import (embedding, to_tensor, cost, trial_vector, trial_cost_closed, singlet_pair,  # noqa: E402
                  product, schmidt_probs, renyi)
from search import minimise, tensor_to_x, coeffs_to_tensor, cost_of_x  # noqa: E402

SEED = 20261211


def levi_civita(d):
    eps = np.zeros((d,) * d)
    for perm in itertools.permutations(range(d)):
        sign = np.linalg.det(np.eye(d)[list(perm)])
        eps[perm] = sign
    return eps


@functools.lru_cache(maxsize=None)
def sector_projectors(d):
    """Projectors Π_22, Π_211, Π_1111 on V⊗V in the basis e_i ⊗ e_j (k² × k², real)."""
    E = embedding(d)                       # d² × k
    k = E.shape[1]
    E2 = np.kron(E, E)                     # d^4 × k², order (a1 b1)(a2 b2)
    # totally antisymmetric projector on (C^d)^{⊗4}
    A = np.zeros((d ** 4, d ** 4))
    for perm in itertools.permutations(range(4)):
        sign = np.linalg.det(np.eye(4)[list(perm)])
        P = np.zeros((d,) * 8)
        idx = np.indices((d,) * 4).reshape(4, -1)
        src = np.ravel_multi_index(idx, (d,) * 4)
        dst = np.ravel_multi_index(idx[list(perm)], (d,) * 4)
        M = np.zeros((d ** 4, d ** 4))
        M[dst, src] = 1
        A += sign * M
    A /= 24
    P1111 = E2.T @ A @ E2
    Frep = np.zeros((k * k, k * k))
    for i in range(k):
        for j in range(k):
            Frep[j * k + i, i * k + j] = 1
    P211 = (np.eye(k * k) - Frep) / 2
    P22 = np.eye(k * k) - P211 - P1111
    return {"22": P22, "211": P211, "1111": P1111}


def replica_sectors_of_trial(d):
    """Joint law p(y1, y2) of the per-site sectors of Ψ_T ⊗ Ψ_T' (two replicas, two sites)."""
    k = d * (d - 1) // 2
    C = np.eye(k) / math.sqrt(k)           # coefficients of Ψ_T in e_i ⊗ e_j (real basis)
    # Ψ⊗Ψ' coefficients v[i1, i2, i1', i2'] -> matrix [(i1 i1'), (i2 i2')]
    v = np.einsum("ab,cd->abcd", C, C)     # (i1, i2, i1', i2')
    V = np.transpose(v, (0, 2, 1, 3)).reshape(k * k, k * k)
    P = sector_projectors(d)
    t = {"22": 0.5, "211": 0.0, "1111": -1.0}
    law, purity = {}, 0.0
    for y1, y2 in itertools.product(P, P):
        w = float(np.linalg.norm(P[y1] @ V @ P[y2].T) ** 2)
        law[f"{y1},{y2}"] = w
        purity += t[y1] * t[y2] * w
    marg = {y: float(np.trace(P[y]) / k ** 2) for y in P}
    return {"d": d, "joint_law": law, "site_marginal_law": marg,
            "purity_from_sectors": purity,
            "purity_closed": (1 - 2 * (d - 2) / (d * (d - 1))) / 4}


def baryon_qutrit():
    d = 3
    eps = levi_civita(d)
    T = np.einsum("xyz,xab,ycd,zef->abcdef", eps, eps, eps, eps)
    T = T / np.linalg.norm(T)
    q = schmidt_probs(T, d, 3)
    return {"spectrum_distinct": sorted(set(np.round(q, 12).tolist()), reverse=True),
            "costs": {str(p): renyi(q, p) for p in (1.0, 2.0, 4.0, 6.0, math.inf)}}


def four_site(d, pairing):
    """Ψ_T ⊗ Ψ_T with the given pairing of four sites, e.g. ((0, 1), (2, 3))."""
    PT = trial_vector(d)                   # indices a1 b1 a2 b2
    letters = "abcdefgh"                   # a_j = letters[2j], b_j = letters[2j+1]
    (i, j), (k_, l) = pairing
    s1 = letters[2 * i] + letters[2 * i + 1] + letters[2 * j] + letters[2 * j + 1]
    s2 = letters[2 * k_] + letters[2 * k_ + 1] + letters[2 * l] + letters[2 * l + 1]
    return np.einsum(f"{s1},{s2}->abcdefgh", PT, PT)


def invariant_family(d, coeffs):
    """Ψ_X with X = Σ c_y Π_y (U on sites 1, 2 and Ū on sites 3, 4)."""
    P = sector_projectors(d)
    k = d * (d - 1) // 2
    X = sum(c * P[y] for c, y in zip(coeffs, ("22", "211", "1111")))
    C = X.reshape(k, k, k, k)              # [(i1 i2),(i3 i4)] -> i1 i2 i3 i4
    return to_tensor(C.reshape(-1), d, 4)


def best_in_family(d, p, rng):
    def f(x):
        c = np.array([x[0], x[1] * np.exp(1j * x[3]), x[2] * np.exp(1j * x[4])])
        T = invariant_family(d, c)
        if np.linalg.norm(T) < 1e-12:
            return 10.0
        return cost(T, d, 4, p)
    best = (math.inf, None)
    for _ in range(3):
        x0 = rng.standard_normal(5)
        r = minimize(f, x0, method="Nelder-Mead", options={"maxiter": 600, "xatol": 1e-9, "fatol": 1e-12})
        if r.fun < best[0]:
            best = (float(r.fun), r.x.tolist())
    return best


def search4(d, p, n_gauss, rng):
    k = d * (d - 1) // 2
    s = singlet_pair(d)
    starts = {
        "singlets": product([s, s, s, s]),
        "pairs_12_34": four_site(d, ((0, 1), (2, 3))),
        "pairs_13_24": four_site(d, ((0, 2), (1, 3))),
        "pair_12_singlets": np.einsum("abcd,ef,gh->abcdefgh", trial_vector(d), s, s),
    }
    for c in range(3):
        coeffs = rng.standard_normal(3) + 1j * rng.standard_normal(3)
        starts[f"invariant_family_{c}"] = invariant_family(d, coeffs)
    out = {}
    for name, T in starts.items():
        x0 = tensor_to_x(T, d, 4)
        out[name + "_start_cost"] = cost_of_x(x0, d, 4, p)
        v, _ = minimise(d, 4, p, x0, maxiter=2000)
        out[name] = v
        x1 = x0 + 0.3 * rng.standard_normal(x0.size) / math.sqrt(x0.size)
        v1, _ = minimise(d, 4, p, x1 / np.linalg.norm(x1), maxiter=2000)
        out[name + "_perturbed"] = v1
    gvals = []
    for _ in range(n_gauss):
        x0 = rng.standard_normal(2 * k ** 4)
        v, _ = minimise(d, 4, p, x0 / np.linalg.norm(x0), maxiter=2000)
        gvals.append(v)
    out["gaussian"] = gvals
    vals = [v for key, v in out.items() if not key.endswith("_start_cost") and key != "gaussian"] + gvals
    best = min(vals)
    witness = 2 * min(2.0, trial_cost_closed(d, p))
    return {"d": d, "p": p if p != math.inf else "inf", "best_found": best, "pair_witness": witness,
            "best_minus_witness": best - witness, "runs": out}


def main():
    quick = "--quick" in sys.argv
    rng = np.random.default_rng(SEED)
    res = {"question": __doc__.split("\n\n")[1], "seed": SEED,
           "command": "bin/light -- .venv/bin/python src/large-n/lab_clusters.py" + (" --quick" if quick else ""),
           "commit": subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True,
                                    cwd=HERE).stdout.strip()}
    res["replica_sectors"] = [replica_sectors_of_trial(d) for d in (3, 4, 5, 6)]
    res["baryon_qutrit"] = baryon_qutrit()
    fam = []
    for d, ps in ((3, (2.0, 5.0, math.inf)), (4, (2.0, 4.0, math.inf))):
        for p in ps:
            v, x = best_in_family(d, p, rng)
            fam.append({"d": d, "p": p if p != math.inf else "inf", "best_in_invariant_family": v,
                        "pair_witness": 2 * min(2.0, trial_cost_closed(d, p)), "argmin": x})
    res["invariant_family"] = fam
    rows = []
    plan = [(3, (1.0, 2.0, 4.0, 5.0, 6.0, math.inf), 4 if quick else 10),
            (4, (1.0, 2.0, 3.0, 3.5, 4.0, 6.0, math.inf), 2 if quick else 4)]
    for d, ps, ng in plan:
        for p in ps:
            r = search4(d, p, ng, rng)
            rows.append(r)
            print(d, p, round(r["best_found"], 10), round(r["pair_witness"], 10), f"{r['best_minus_witness']:.2e}", flush=True)
    res["four_copies"] = rows
    path = os.path.join(HERE, "..", "..", "runs", "large-n", "lab_clusters.json")
    with open(path, "w") as fh:
        json.dump(res, fh, indent=1, default=float)


if __name__ == "__main__":
    main()
