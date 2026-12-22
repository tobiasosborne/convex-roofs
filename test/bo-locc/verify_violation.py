"""Independent re-check of the finite-N violations found by explore_levels.py (node bo-locc).

Question. For the saved instances runs/bo-locc/violation_N3_trial*.npz (a two-qubit state rho and a
local Kraus map of one party), is sum_x p_x L_3^S(rho_x) > L_3^S(rho)?
Independent pieces: the yield operator is built here as M_3 = (I - S_A)/3 (x) I_B, where S_A is the
symmetriser of Alice's three qubits (for a qubit Alice the only types at N = 3 are (3) and (2,1),
with f = 1 and 2), not from total spin as in levels.py; the symmetric subspace of three pairs is
built from the occupation basis; primal and dual problems are solved with Clarabel (levels.py
used SCS). Bounds: an explicit state with marginal exactly rho (solver state mixed with weight t
with a mixture of condensates) gives an upper bound on L(rho); a dual matrix W, shifted by the least
eigenvalue of M - Lambda*(W), gives a lower bound on each L(rho_x). Floating point, not certified.

Command (from the repository root):
  bin/light -- .venv/bin/python -B test/bo-locc/verify_violation.py [--write]
Prints; with --write also writes runs/bo-locc/violation_check.txt.
"""
import argparse
import glob
import itertools
import os
import subprocess
import warnings
from math import factorial

import cvxpy as cp
import numpy as np

warnings.filterwarnings("ignore")
N = 3


def kron_all(ms):
    o = ms[0]
    for m in ms[1:]:
        o = np.kron(o, m)
    return o


def sym_basis(d, n):
    """Orthonormal basis of Sym^n(C^d) from occupation vectors."""
    cols = []
    for occ in itertools.combinations_with_replacement(range(d), n):
        v = np.zeros(d ** n)
        perms = set(itertools.permutations(occ))
        for p in perms:
            v[np.ravel_multi_index(p, (d,) * n)] = 1.0
        cols.append(v / np.linalg.norm(v))
    return np.array(cols).T


def alice_symmetriser():
    """S_A on (C^2 (x) C^2)^{(x)3}: permutes Alice's three qubits, Bob's untouched."""
    dim = 4 ** N
    S = np.zeros((dim, dim))
    for perm in itertools.permutations(range(N)):
        for idx in range(dim):
            digits = np.unravel_index(idx, (2, 2) * N)  # a1 b1 a2 b2 a3 b3
            a = [digits[2 * i] for i in range(N)]
            b = [digits[2 * i + 1] for i in range(N)]
            a2 = [a[perm[i]] for i in range(N)]
            new = []
            for i in range(N):
                new += [a2[i], b[i]]
            S[np.ravel_multi_index(tuple(new), (2, 2) * N), idx] += 1.0
    return S / factorial(N)


def setup():
    Sb = sym_basis(4, N)
    M_full = (np.eye(4 ** N) - alice_symmetriser()) / N
    M = Sb.T @ M_full @ Sb
    O = {}
    for a in range(4):
        for b in range(4):
            E = np.zeros((4, 4))
            E[b, a] = 1.0
            O[(a, b)] = Sb.T @ kron_all([E] + [np.eye(4)] * (N - 1)) @ Sb
    return M, O


def upper(M, O, rho):
    D = M.shape[0]
    G = cp.Variable((D, D), hermitian=True)
    cons = [G >> 0] + [cp.trace(G @ O[(a, b)]) == rho[a, b] for a in range(4) for b in range(a, 4)]
    cp.Problem(cp.Minimize(cp.real(cp.trace(G @ M))), cons).solve(solver="CLARABEL")
    Gv = (G.value + G.value.conj().T) / 2
    w, U = np.linalg.eigh(Gv)
    Gv = (U * np.clip(w, 0, None)) @ U.conj().T
    Gv /= np.trace(Gv).real
    rp = np.array([[np.trace(Gv @ O[(a, b)]) for b in range(4)] for a in range(4)])
    t = min(1.0, 2 * np.linalg.norm(rho - rp, 2) / np.linalg.eigvalsh(rp)[0])
    sigma = rp + (rho - rp) / t
    assert np.linalg.eigvalsh(sigma)[0] >= 0
    return (1 - t) * np.trace(M @ Gv).real + t * np.linalg.eigvalsh(M)[-1], t


def lower(M, O, rho):
    W = cp.Variable((4, 4), hermitian=True)
    Lam = sum(W[a, b] * O[(b, a)] for a in range(4) for b in range(4))
    cp.Problem(cp.Maximize(cp.real(cp.trace(W @ rho))), [M - Lam >> 0]).solve(solver="CLARABEL")
    Wv = (W.value + W.value.conj().T) / 2
    Lv = sum(Wv[a, b] * O[(b, a)] for a in range(4) for b in range(4))
    return np.trace(Wv @ rho).real + np.linalg.eigvalsh((M - Lv + (M - Lv).conj().T) / 2)[0]


def main(write=False):
    M, O = setup()
    lines = ["# verify_violation.py: independent re-check of finite-N violations (node bo-locc)",
             "# command: bin/light -- .venv/bin/python -B test/bo-locc/verify_violation.py --write ; commit "
             + subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], text=True).strip(),
             "# M_3 = (I - Alice symmetriser)/3, occupation basis, Clarabel; floating point, not certified"]
    for f in sorted(glob.glob("runs/bo-locc/violation_N3_trial*.npz")):
        d = np.load(f)
        rho, K, party = d["rho"], d["kraus"], int(d["party"])
        I2 = np.eye(2)
        up, t = upper(M, O, rho)
        low = 0.0
        ps = []
        for k in K:
            Kh = np.kron(k, I2) if party == 0 else np.kron(I2, k)
            r = Kh @ rho @ Kh.conj().T
            p = np.trace(r).real
            ps.append(p)
            low += p * lower(M, O, r / p)
        lines.append(f"{os.path.basename(f)}: party {'AB'[party]}, outcomes {len(K)}, "
                     f"p = {np.round(ps, 4).tolist()}, L_3(rho) <= {up:.8f} (t = {t:.1e}), "
                     f"sum_x p_x L_3(rho_x) >= {low:.8f}, margin {low - up:+.3e}")
    print("\n".join(lines))
    if write:
        with open("runs/bo-locc/violation_check.txt", "w") as fh:
            fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--write", action="store_true", help="also write the output files in runs/bo-locc/")
    main(ap.parse_args().write)
