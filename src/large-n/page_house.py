"""Page's curve for distillation from boson blocks on the house example (explore/large-n, prediction 1).

Question.  sh-rates-2, Statement 6: N bosons, each carrying n uses of a state rho on the house
support span{00, 11}; q_N(rho^{⊗n}) is the least distillation rate (one-way or two-way; equal here)
over all states Gamma on Sym^N(V^{⊗n}) whose one-particle state is rho^{⊗n}.  On this support
(a correlated support) Bob's state of a block is its dephasing in the word basis, so the
distillation rate of a block is its relative entropy of coherence
    C(Gamma) = S(Delta Gamma) - S(Gamma)                 (sh-rates-2, Statement 7),
with Delta the dephasing in the product word basis of (C^D)^{⊗N}, D = 2^n.  In the occupation
(Fock) basis |o> of N bosons in the D word modes,
    S(Delta Gamma) = H(Gamma_oo) + sum_o Gamma_oo log2 M(o),   M(o) = N!/prod_w o_w!,
so q_N = (1/N) min C(Gamma) is a convex programme (C is a minimum of relative entropies).
Prediction 1: q_N(rho^{⊗n})/n -> min(E_C, d + gamma) along log2 N / n -> gamma, with
E_C = F(|x|), d = S(rho_B) - S(rho).  Here we compute q_N exactly (to solver tolerance) at small
n, N and compare with the two explicit sources: the condensate of formation-optimal product rays
and the random-phase source of sh-rates-2, Statement 6(vi).

Method: alternating minimisation of D(Gamma || delta) over Gamma (fixed one-particle state) and
over incoherent permutation-symmetric delta (Csiszar-Tusnady); the Gamma-step is a maximum-entropy
problem solved through its dual by L-BFGS.  Real arithmetic (the target is real).  Numerical:
reported values are C(Gamma) of an explicit feasible Gamma, whose one-particle constraint residual
is recorded (max abs entry).

Exact command:  bin/light -- .venv/bin/python src/large-n/page_house.py [x z] [--sizes n:N,...]
Writes runs/large-n/page_house.json (or page_house_<tag>.json).
"""
from __future__ import annotations

import itertools
import json
import math
import os
import subprocess
import sys
import time

import numpy as np
from scipy import sparse
from scipy.linalg import expm, eigh
from scipy.optimize import minimize
from scipy.special import gammaln

LN2 = math.log(2)


def h2(p):
    p = min(max(p, 0.0), 1.0)
    return 0.0 if p in (0.0, 1.0) else -(p * math.log2(p) + (1 - p) * math.log2(1 - p))


def house_state(x, z):
    """rho = (I + x X + z Z)/2 on the logical qubit (real, the house disc)."""
    if x * x + z * z > 1 + 1e-12:
        raise ValueError("outside the disc")
    return 0.5 * np.array([[1 + z, x], [x, 1 - z]])


def formation(x):
    return h2((1 + math.sqrt(max(0.0, 1 - x * x))) / 2)


def d_rate(x, z):
    r = math.hypot(x, z)
    return h2((1 + z) / 2) - h2((1 + r) / 2)


def fock_basis(D, N):
    occ = []
    for c in itertools.combinations_with_replacement(range(D), N):
        o = [0] * D
        for w in c:
            o[w] += 1
        occ.append(tuple(o))
    index = {o: i for i, o in enumerate(occ)}
    return occ, index


def log2_multinomial(o):
    N = sum(o)
    return float((gammaln(N + 1) - sum(gammaln(k + 1) for k in o)) / LN2)


def one_body_entries(occ, index, D):
    """Nonzero entries of a_w^† a_v in the Fock basis: list of (w, v, row j, col i, value)."""
    out = []
    for i, o in enumerate(occ):
        for v in range(D):
            if o[v] == 0:
                continue
            for w in range(D):
                o2 = list(o)
                o2[v] -= 1
                o2[w] += 1
                j = index[tuple(o2)]
                out.append((w, v, j, i, math.sqrt(o[v] * (o2[w] if w != v else o[v]))))
    return out


def one_body_combination(entries, C, M):
    """The M×M matrix of sum_{w,v} C[w, v] a_w^† a_v (second quantisation of C)."""
    A = np.zeros((M, M), dtype=np.result_type(C, float))
    for (w, v, j, i, val) in entries:
        A[j, i] += C[w, v] * val
    return A


class Problem:
    def __init__(self, rho, n, N):
        self.n, self.N = n, N
        sig = rho
        for _ in range(n - 1):
            sig = np.kron(sig, rho)
        self.sigma = sig
        self.D = D = 2 ** n
        self.occ, self.index = fock_basis(D, N)
        self.M = len(self.occ)
        self.logM = np.array([log2_multinomial(o) for o in self.occ])
        self.entries = one_body_entries(self.occ, self.index, D)
        # symmetric real basis of one-body operators O_{wv} (w <= v), normalised by N, stored sparse
        # as a K × M² matrix (row k = the flattened operator O_k)
        self.pairs = [(w, v) for w in range(D) for v in range(w, D)]
        kof = {pr: k for k, pr in enumerate(self.pairs)}
        rows, cols, vals = [], [], []
        for (w, v, j, i, val) in self.entries:
            k = kof[(min(w, v), max(w, v))]
            c = val / N if w == v else val / (2 * N)
            rows.append(k)
            cols.append(j * self.M + i)
            vals.append(c)
        self.O = sparse.csr_matrix((vals, (rows, cols)), shape=(len(self.pairs), self.M * self.M))
        self.s = np.array([sig[w, v] for (w, v) in self.pairs])
        self.lam = np.zeros(len(self.pairs))

    def gibbs(self, L, lam):
        K = np.diag(L) + (self.O.T @ lam).reshape(self.M, self.M)
        w, U = eigh(K)
        w = w - w.max()
        e = np.exp(w)
        Z = e.sum()
        G = (U * (e / Z)) @ U.T
        return G, math.log(Z) + 0.0, w, U

    def maxent(self, L, lam0, tol=1e-11):
        """argmin_Gamma { -S(Gamma) - Tr Gamma diag(L) } subject to the one-particle constraint."""
        def phi(lam):
            K = np.diag(L) + (self.O.T @ lam).reshape(self.M, self.M)
            w, U = eigh(K)
            m = w.max()
            e = np.exp(w - m)
            Z = e.sum()
            G = (U * (e / Z)) @ U.T
            val = m + math.log(Z) - lam @ self.s
            grad = self.O @ G.ravel() - self.s
            return val, grad
        r = minimize(phi, lam0, jac=True, method="L-BFGS-B",
                     options={"maxiter": 2000, "gtol": tol, "ftol": 1e-16, "maxcor": 30})
        G, _, _, _ = self.gibbs(L, r.x)
        return G, r.x

    def residual(self, G):
        return float(np.max(np.abs(self.O @ G.ravel() - self.s)))

    def coherence(self, G):
        """C(Gamma) = S(Delta Gamma) - S(Gamma), bits."""
        w = np.clip(np.linalg.eigvalsh(G), 0, None)
        w = w / w.sum()
        S = float(-(w[w > 1e-300] * np.log2(w[w > 1e-300])).sum())
        q = np.clip(np.diag(G), 0, None)
        q = q / q.sum()
        H = float(-(q[q > 1e-300] * np.log2(q[q > 1e-300])).sum())
        return H + float(q @ self.logM) - S

    def solve(self, iters=400, tol=1e-10, G0=None, verbose=False):
        if G0 is None:
            G, self.lam = self.maxent(np.zeros(self.M), self.lam)
        else:
            G = G0
        hist = []
        prev = math.inf
        for t in range(iters):
            q = np.clip(np.diag(G), 1e-300, None)
            L = np.log(q) - self.logM * LN2
            G, self.lam = self.maxent(L, self.lam)
            c = self.coherence(G)
            hist.append(c)
            if verbose and t % 20 == 0:
                print(t, c, self.residual(G), flush=True)
            if prev - c < tol * max(1.0, abs(c)) and t > 5:
                break
            prev = c
        return G, hist

    # explicit sources -------------------------------------------------------------------------
    def condensate_vec(self, psi):
        """Fock amplitudes of the condensate psi^{⊗N} (psi a real unit vector of C^D)."""
        v = np.empty(self.M)
        for i, o in enumerate(self.occ):
            amp = math.sqrt(math.exp(gammaln(self.N + 1) - sum(gammaln(k + 1) for k in o)))
            for w, k in enumerate(o):
                if k:
                    amp *= psi[w] ** k
            v[i] = amp
        return v

    def formation_source(self, x, z):
        """Product of the two chord ends (Bloch (x, ±sqrt(1-x²)) in (x, z)), weights averaging to z."""
        c = math.sqrt(max(0.0, 1 - x * x))
        ends = []
        for zz in (c, -c):
            a = math.atan2(x, zz)
            ends.append(np.array([math.cos(a / 2), math.sin(a / 2)]))
        pz = 0.5 if c == 0 else (1 + z / c) / 2
        weights = (pz, 1 - pz)
        G = np.zeros((self.M, self.M))
        for labels in itertools.product((0, 1), repeat=self.n):
            psi = np.array([1.0])
            wgt = 1.0
            for l in labels:
                psi = np.kron(psi, ends[l])
                wgt *= weights[l]
            if wgt == 0:
                continue
            v = self.condensate_vec(psi)
            G += wgt * np.outer(v, v)
        return G

    def random_phase_source(self):
        """sh-rates-2, Statement 6(vi): condensates of sum_i sqrt(w_i) e^{i θ_i} e_i, phases averaged."""
        w, V = np.linalg.eigh(self.sigma)
        if np.linalg.det(V) < 0:
            V[:, 0] *= -1
        # one-particle unitary V maps e_w (word) -> eigenvector; second quantise: Γ(V) = exp(Σ (log V)_{wv} a_w† a_v)
        from scipy.linalg import logm
        Lg = logm(V.astype(complex))
        A = one_body_combination(self.entries, Lg, self.M)
        GV = expm(A)
        probs = np.array([math.exp(gammaln(self.N + 1) - sum(gammaln(k + 1) for k in o)) *
                          float(np.prod([max(w[i], 0.0) ** k for i, k in enumerate(o)])) for o in self.occ])
        G = (GV * probs) @ GV.conj().T
        return np.real(G + G.conj().T) / 2


MAX_FOCK = 1200   # domain: Fock dimension C(N + 2^n - 1, N) at most this (one eigh per dual step)


def run(x, z, sizes, tag=""):
    rho = house_state(x, z)
    F, dd = formation(x), d_rate(x, z)
    rows = []
    for (n, N) in sizes:
        if math.comb(N + 2 ** n - 1, N) > MAX_FOCK:
            raise ValueError(f"(n, N) = ({n}, {N}): Fock dimension above {MAX_FOCK}; refused")
    for (n, N) in sizes:
        t0 = time.time()
        P = Problem(rho, n, N)
        Gf = P.formation_source(x, z)
        Gr = P.random_phase_source()
        cf, cr = P.coherence(Gf), P.coherence(Gr)
        # warm start from the better source, then also from max-entropy
        G, hist = P.solve(G0=None)
        copt = P.coherence(G)
        res = P.residual(G)
        # bounds (bits per use per particle)
        logdim = math.log2(math.comb(N + P.D - 1, N))
        row = {
            "n": n, "N": N, "fock_dim": P.M,
            "q_opt_per_use": copt / (n * N),
            "formation_source_per_use": cf / (n * N),
            "random_phase_source_per_use": cr / (n * N),
            "min_two_sources_per_use": min(cf, cr) / (n * N),
            "gap_two_sources_minus_opt_bits_per_block": min(cf, cr) - copt,
            "predicted_min_F_d_plus_logNfact": min(F, dd + math.log2(math.factorial(N)) / (n * N)),
            "gamma_eff_log2Nfact_over_nN": math.log2(math.factorial(N)) / (n * N),
            "lower_bound_max_d_F_minus_logdim": max(dd, F - logdim / (n * N)),
            "constraint_residual": res, "outer_iterations": len(hist),
            "last_improvement": (hist[-2] - hist[-1]) if len(hist) > 1 else None,
            "seconds": time.time() - t0,
        }
        rows.append(row)
        print(json.dumps({k: (round(v, 6) if isinstance(v, float) else v) for k, v in row.items()}), flush=True)
        _write(x, z, F, dd, rows, tag)
    return _write(x, z, F, dd, rows, tag)


def _write(x, z, F, dd, rows, tag):
    """Write the rows so far (called after every size, so an interrupted run keeps its data)."""
    out = {"question": __doc__.split("\n\n")[1], "x": x, "z": z, "E_C": F, "d": dd,
           "critical_exponent_prediction": F - dd,
           "command": "bin/light -- .venv/bin/python src/large-n/page_house.py " + " ".join(sys.argv[1:]),
           "commit": subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True,
                                    cwd=os.path.dirname(os.path.abspath(__file__))).stdout.strip(),
           "rows": rows}
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "runs", "large-n",
                        f"page_house{tag}.json")
    with open(path, "w") as fh:
        json.dump(out, fh, indent=1)
    return out


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    x, z = (float(args[0]), float(args[1])) if len(args) >= 2 else (0.5, 0.0)
    sizes = [(1, 1), (1, 2), (1, 4), (1, 8), (2, 1), (2, 2), (2, 3), (2, 4), (2, 6), (3, 2), (3, 3), (4, 2)]
    for a in sys.argv[1:]:
        if a.startswith("--sizes="):
            sizes = [tuple(int(t) for t in s.split(":")) for s in a.split("=", 1)[1].split(",")]
    tag = ""
    for a in sys.argv[1:]:
        if a.startswith("--tag="):
            tag = "_" + a.split("=", 1)[1]
    run(x, z, sizes, tag)
