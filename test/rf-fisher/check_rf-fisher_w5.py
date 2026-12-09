"""Wave-5 check of rf-fisher, written without the wave-3 author's code.

Questions:
  St.3(b)  Over all bosonic states with one-body density rho, does the least within-condensate
           noise L_N(f) obey F_Q/4 - t/(N-1) <= L_N <= L_{N+1} <= F_Q/4, t = (a_+ - a_-)^2/4, and
           the largest noise Var <= -L_N(-f) <= Var + min(Var, t)/(N-1) (the min is new in wave 5)?
  St.3(c)  Is L_N < F_Q/4 exactly when A_V and rho do not commute on V, including the edge case
           where A has only V-ker(rho) off-diagonal blocks (F_Q > 0 but no drop)?
  St.3(d)  The balanced qubit values.
  Circle   At N = 2, for every qubit (rebit or not): L_2 = F_Q/4 / (1 + sqrt(1 - |r|^2)), which is
           also the Wigner-Yanase skew information Tr(rho A^2) - Tr(sqrt(rho) A sqrt(rho) A)?
  Qutrits  At N = 2: L_2 against the skew information for real and for complex qutrits.
  St.2(b)  The relaxation of Sep(rho, rho) to states positive under partial transposition, at tight
           solver tolerance, for qutrits (numerical only; not a proof either way).

Construction (independent of test/rf-fisher/check_rf-fisher.py): the symmetric subspace is the
range of the average of all N! permutation operators on (C^d)^{⊗N}; its isometry S comes from an
eigendecomposition. Energies are Tr(K ⊗ I ... S Γ S^†); the one-body marginal is the partial
trace of S Γ S^†. F_Q is computed two ways: from the dictionary's equation for L, solved with
scipy's Sylvester solver on the support, and from the eigenbasis sum; they must agree.

Command (from the repository root):
  bin/light -- .venv/bin/python test/rf-fisher/check_rf-fisher_w5.py              # -> scratch/rf-fisher/
  bin/light -- .venv/bin/python test/rf-fisher/check_rf-fisher_w5.py --write-runs # -> runs/rf-fisher/
Seeds 5101-5199; Clarabel with absolute and relative gap tolerances 1e-10.
"""

import itertools
import subprocess
import sys
from math import comb, sqrt
from pathlib import Path

import cvxpy as cp
import numpy as np
from scipy.linalg import solve_sylvester, sqrtm

OUTDIR = Path("runs/rf-fisher") if "--write-runs" in sys.argv else Path("scratch/rf-fisher")
OUT = OUTDIR / "check_rf-fisher_w5.txt"
SDP_TOL = 2e-7      # comparisons involving an SDP value
STRICT = 1e-5       # a gap counts as strict above this
lines, fails = [], []


def log(s=""):
    print(s, flush=True)
    lines.append(s)


def check(name, ok, detail=""):
    log(f"  [{'ok' if ok else 'FAIL'}] {name} {detail}")
    if not ok:
        fails.append(name)


# ---------- small linear algebra ----------
def herm(M):
    return (M + M.conj().T) / 2


def rand_state(rng, d, rank=None, real=False):
    rank = d if rank is None else rank
    F = rng.standard_normal((d, rank)) + (0 if real else 1j * rng.standard_normal((d, rank)))
    R = F @ F.conj().T
    return R / np.trace(R).real


def rand_obs(rng, d, real=False):
    M = rng.standard_normal((d, d)) + (0 if real else 1j * rng.standard_normal((d, d)))
    return herm(M)


def fisher_sylvester(rho, A, tol=1e-12):
    """Dictionary: (rho L + L rho)/2 = -i[A, rho], F_Q = Tr(rho L^2); L solved on the support,
    with the block between support and kernel fixed by the equation (rho_V L_VK = RHS_VK * 2)."""
    s, U = np.linalg.eigh(rho)
    keep = s > tol
    Ab = U.conj().T @ A @ U
    rb = np.diag(s)
    rhs = 2 * (-1j) * (Ab @ rb - rb @ Ab)
    L = np.zeros(Ab.shape, dtype=complex)
    iV, iK = np.where(keep)[0], np.where(~keep)[0]
    rV = rb[np.ix_(iV, iV)]
    L[np.ix_(iV, iV)] = solve_sylvester(rV, rV, rhs[np.ix_(iV, iV)])
    if len(iK):
        # rho_V L_VK + L_VK rho_K = rho_V L_VK  (rho_K = 0)
        L[np.ix_(iV, iK)] = np.linalg.solve(rV, rhs[np.ix_(iV, iK)])
        L[np.ix_(iK, iV)] = L[np.ix_(iV, iK)].conj().T
    return np.trace(rb @ L @ L).real


def fisher_sum(rho, A, tol=1e-12):
    s, U = np.linalg.eigh(rho)
    Ab = U.conj().T @ A @ U
    tot = 0.0
    for a in range(len(s)):
        for b in range(len(s)):
            if s[a] + s[b] > tol:
                tot += 2 * (s[a] - s[b]) ** 2 / (s[a] + s[b]) * abs(Ab[a, b]) ** 2
    return tot


def skew(rho, A):
    q = sqrtm(rho)
    return np.trace(rho @ A @ A).real - np.trace(q @ A @ q @ A).real


def KA(A):
    d = A.shape[0]
    D = np.kron(A, np.eye(d)) - np.kron(np.eye(d), A)
    return D @ D / 2


# ---------- the symmetric subspace by averaging permutations ----------
_S = {}


def sym_isometry(d, N):
    if (d, N) in _S:
        return _S[(d, N)]
    dim = d ** N
    idx = np.array(list(itertools.product(range(d), repeat=N)))
    weights = d ** np.arange(N - 1, -1, -1)
    P = np.zeros((dim, dim))
    perms = list(itertools.permutations(range(N)))
    for p in perms:
        tgt = idx[:, list(p)] @ weights
        P[tgt, np.arange(dim)] += 1.0
    P /= len(perms)
    w, V = np.linalg.eigh(P)
    S = V[:, w > 0.5]
    assert S.shape[1] == comb(N + d - 1, d - 1)
    _S[(d, N)] = S.astype(complex)
    return _S[(d, N)]


def ptrace_rest(M, d, N):
    """Marginal of the first particle of an operator on (C^d)^{⊗N}."""
    T = M.reshape(d, d ** (N - 1), d, d ** (N - 1))
    return np.einsum("iaja->ij", T)


def level(K2, rho, N, sign=+1):
    """min of sign * Tr((K2 ⊗ I) S G S^†) over states G on Sym^N with first marginal rho."""
    d = rho.shape[0]
    S = sym_isometry(d, N)
    D = S.shape[1]
    H = S.conj().T @ np.kron(K2, np.eye(d ** (N - 2))) @ S
    H = herm(H)
    # marginal map: (G^(1))_{ij} = Tr(M_ij G), M_ij = S^† (|j><i| ⊗ I) S
    G = cp.Variable((D, D), hermitian=True)
    cons = [G >> 0, cp.real(cp.trace(G)) == 1]
    for i in range(d):
        for j in range(d):
            E = np.zeros((d, d), dtype=complex)
            E[j, i] = 1
            Mij = S.conj().T @ np.kron(E, np.eye(d ** (N - 1))) @ S
            cons.append(cp.trace(Mij @ G) == rho[i, j])
    prob = cp.Problem(cp.Minimize(sign * cp.real(cp.trace(H @ G))), cons)
    try:
        prob.solve(solver=cp.CLARABEL, tol_gap_abs=1e-9, tol_gap_rel=1e-9, tol_feas=1e-9)
    except cp.error.SolverError:
        prob.solve(solver=cp.CLARABEL)
    return sign * prob.value, prob.status


def on_support(rho, A, tol=1e-10):
    """Restrict a rank-deficient case to V = supp rho: rho_V and the compression of K_A to
    V (x) V (Statement 3, step <1>1: every admissible state lives on Sym^N V). Returns rho_V, K_2."""
    s, U = np.linalg.eigh(rho)
    Vb = U[:, s > tol]
    P = np.kron(Vb, Vb)
    return Vb.conj().T @ rho @ Vb, P.conj().T @ KA(A) @ P


def ppt_min(K, rho):
    d = rho.shape[0]
    W = cp.Variable((d * d, d * d), hermitian=True)

    def pt(X):  # partial transpose on the second factor
        return cp.partial_transpose(X, (d, d), 1)

    cons = [W >> 0, pt(W) >> 0,
            cp.partial_trace(W, (d, d), 1) == rho, cp.partial_trace(W, (d, d), 0) == rho]
    prob = cp.Problem(cp.Minimize(cp.real(cp.trace(K @ W))), cons)
    prob.solve(solver=cp.CLARABEL, tol_gap_abs=1e-11, tol_gap_rel=1e-11, tol_feas=1e-11,
               max_iter=500)
    return prob.value, prob.status


def case_data(rho, A, tol=1e-10):
    s, U = np.linalg.eigh(rho)
    Vb = U[:, s > tol]
    AV = Vb.conj().T @ A @ Vb
    rV = Vb.conj().T @ rho @ Vb
    ev = np.linalg.eigvalsh(AV)
    a = np.trace(rho @ A).real
    var = np.trace(rho @ A @ A).real - a * a
    t = (ev[-1] - ev[0]) ** 2 / 4
    comm = np.linalg.norm(AV @ rV - rV @ AV)
    f1, f2 = fisher_sylvester(rho, A), fisher_sum(rho, A)
    return dict(a=a, var=var, t=t, comm=comm, fq=f2, fq_err=abs(f1 - f2))


def run_statement3(name, rho, A, Ns):
    log(f"\n== St.3 {name}")
    c = case_data(rho, A)
    check("F_Q two ways", c["fq_err"] < 1e-10, f"(diff {c['fq_err']:.1e})")
    fq4, var, t = c["fq"] / 4, c["var"], c["t"]
    noncomm = c["comm"] > 1e-8
    log(f"  F_Q/4 = {fq4:.10f}, Var_rho(A) = {var:.10f}, t = {t:.10f}, ||[A_V, rho_V]|| = {c['comm']:.2e}")
    rV, K = on_support(rho, A)
    if rV.shape[0] < rho.shape[0]:
        amb, _ = level(KA(A), rho, 2, +1)
        loV, _ = level(K, rV, 2, +1)
        # the ambient programme has no interior point (kernel populations are forced to zero),
        # so Clarabel is only accurate to about 1e-4 there
        check("rank-deficient: ambient N=2 level = level on Sym^2 V with compressed K_A (to 2e-4)",
              abs(amb - loV) < 2e-4, f"({amb:.9f} vs {loV:.9f})")
    prev = -np.inf
    for N in Ns:
        lo, st1 = level(K, rV, N, +1)
        hi, st2 = level(K, rV, N, -1)
        log(f"  N={N}: L_N = {lo:.10f} ({st1}), max noise = {hi:.10f} ({st2}), "
            f"(F_Q/4-L_N)(N-1) = {(fq4 - lo) * (N - 1):.6f}")
        ok_b = (fq4 - t / (N - 1) - SDP_TOL <= lo <= fq4 + SDP_TOL and lo >= prev - SDP_TOL
                and var - SDP_TOL <= hi <= var + min(var, t) / (N - 1) + SDP_TOL)
        check(f"St.3(b) bounds and monotonicity at N={N}", ok_b)
        if noncomm:
            check(f"St.3(c) strict drop at N={N}", fq4 - lo > STRICT, f"(drop {fq4 - lo:.3e})")
        else:
            check(f"St.3(c) no drop (A_V commutes with rho on V) at N={N}", abs(fq4 - lo) < SDP_TOL,
                  f"(|F_Q/4 - L_N| = {abs(fq4 - lo):.1e})")
        prev = lo
    return c


def bloch(rho):
    return np.array([np.trace(rho @ P).real for P in PAULI])


PAULI = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]),
         np.array([[1, 0], [0, -1]], complex)]


def main():
    OUTDIR.mkdir(parents=True, exist_ok=True)
    try:
        commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True,
                                text=True).stdout.strip()
    except OSError:
        commit = "?"
    log("check_rf-fisher_w5.py (wave 5, independent of the wave-3 check); commit " + commit)
    log("command: bin/light -- .venv/bin/python test/rf-fisher/check_rf-fisher_w5.py"
        + (" --write-runs" if "--write-runs" in sys.argv else ""))

    # ---- Statement 3 on generic cases
    rng = np.random.default_rng(5101)
    run_statement3("complex qubit, seed 5101", rand_state(rng, 2), rand_obs(rng, 2), range(2, 7))
    rng = np.random.default_rng(5102)
    run_statement3("complex qutrit, seed 5102", rand_state(rng, 3), rand_obs(rng, 3), range(2, 5))
    rng = np.random.default_rng(5103)
    run_statement3("real qutrit, seed 5103", rand_state(rng, 3, real=True), rand_obs(rng, 3, real=True),
                   range(2, 5))
    rng = np.random.default_rng(5104)
    run_statement3("rank-two qutrit, generic A, seed 5104", rand_state(rng, 3, rank=2), rand_obs(rng, 3),
                   range(2, 5))

    # ---- the edge case: A_V commutes with rho on V, but A has V-ker blocks, so F_Q > 0
    rho = np.diag([0.7, 0.3, 0.0]).astype(complex)
    A = np.array([[1.0, 0, 0.8], [0, -0.5, 0.6j], [0.8, -0.6j, 0.3]], complex)
    c = run_statement3("edge case: rank-two qutrit, A_V diagonal, V-ker blocks only", rho, A, range(2, 5))
    check("edge case has F_Q > 0", c["fq"] > 0.1, f"(F_Q/4 = {c['fq'] / 4:.6f})")

    # ---- sharper upper bound in action: Var > t (large V-ker transitions)
    rho = np.diag([0.6, 0.4, 0.0]).astype(complex)
    A = np.array([[0.2, 0.1, 1.5], [0.1, -0.1, 1.2], [1.5, 1.2, 0.0]], complex)
    c = case_data(rho, A)
    log(f"\n== sharper upper bound: Var = {c['var']:.6f} > t = {c['t']:.6f}")
    for N in (2, 3, 4):
        rV, K = on_support(rho, A)
        hi, st = level(K, rV, N, -1)
        b_old, b_new = N * c["var"] / (N - 1), c["var"] + c["t"] / (N - 1)
        check(f"N={N}: max noise {hi:.8f} <= Var + t/(N-1) = {b_new:.8f} < N Var/(N-1) = {b_old:.8f}",
              hi <= b_new + SDP_TOL and b_new < b_old)

    # ---- St.3(d) the balanced qubit
    log("\n== St.3(d) balanced qubit, rho = I/2, A = Z")
    Z = PAULI[2]
    for N in range(2, 8):
        lo, _ = level(KA(Z), np.eye(2) / 2, N, +1)
        hi, _ = level(KA(Z), np.eye(2) / 2, N, -1)
        want = 1 + 1 / (N - 1) if N % 2 == 0 else 1 + 1 / N
        check(f"N={N}: min {lo:.2e}, max {hi:.10f} vs {want:.10f}", abs(lo) < SDP_TOL and abs(hi - want) < SDP_TOL)

    # ---- the circle and the sphere at N = 2
    log("\n== N=2 closed form on the circle and on the sphere: L_2 = (F_Q/4)/(1+sqrt(1-|r|^2)) = skew info")
    rng = np.random.default_rng(5110)
    worst = 0.0
    for k in range(24):
        if k < 12:   # rebit: real rho, real A (a_0 I + a_z Z + a_x X)
            th, rad = rng.uniform(0, 2 * np.pi), rng.uniform(0.05, 0.99)
            rho = (np.eye(2) + rad * (np.cos(th) * Z + np.sin(th) * PAULI[0])) / 2
            A = rng.normal() * np.eye(2) + rng.normal() * Z + rng.normal() * PAULI[0]
        else:        # sphere: any qubit, any A
            rho, A = rand_state(rng, 2), rand_obs(rng, 2)
        r = np.linalg.norm(bloch(rho))
        fq4 = fisher_sum(rho, A) / 4
        closed = fq4 / (1 + sqrt(max(0.0, 1 - r * r)))
        L2, _ = level(KA(A), rho, 2, +1)
        worst = max(worst, abs(L2 - closed), abs(skew(rho, A) - closed))
        if k in (0, 12):
            log(f"  e.g. |r| = {r:.4f}: L_2 = {L2:.10f}, closed form = {closed:.10f}, "
                f"skew = {skew(rho, A):.10f}, F_Q/4 = {fq4:.10f}")
    check("12 rebit and 12 qubit instances: L_2 = closed form = skew information", worst < SDP_TOL,
          f"(largest error {worst:.1e})")

    # ---- qutrits at N = 2 against the skew information
    log("\n== qutrits at N=2: L_2 against the Wigner-Yanase skew information")
    for kind, real in (("real", True), ("complex", False)):
        rng = np.random.default_rng(5120 if real else 5130)
        diffs = []
        for _ in range(6):
            rho, A = rand_state(rng, 3, real=real), rand_obs(rng, 3, real=real)
            L2, _ = level(KA(A), rho, 2, +1)
            diffs.append(L2 - skew(rho, A))
        log(f"  {kind}: L_2 - skew over 6 instances: " + " ".join(f"{x:+.2e}" for x in diffs))
        if real:
            check("real qutrits: L_2 <= skew (the symmetric vector sum sqrt(rho)_ij |ij>)",
                  max(diffs) < SDP_TOL)
            log(f"  real qutrits: strictly below skew in {sum(x < -STRICT for x in diffs)} of 6; "
                f"equal to it within {max(abs(x) for x in diffs):.1e} (observation, not a check)")
        else:
            log(f"  complex qutrits: above skew in {sum(x > STRICT for x in diffs)} of 6, "
                f"below in {sum(x < -STRICT for x in diffs)} of 6")

    # ---- St.2(b): PPT relaxation for qutrits, tight tolerance
    log("\n== St.2(b) PPT relaxation for qutrits (a lower bound for the separable minimum)")
    for seed in (5141, 5142, 5143):
        rng = np.random.default_rng(seed)
        rho, A = rand_state(rng, 3), rand_obs(rng, 3)
        fq4 = fisher_sum(rho, A) / 4
        v, st = ppt_min(KA(A), rho)
        log(f"  seed {seed}: PPT min - F_Q/4 = {v - fq4:+.2e} (status {st}, F_Q/4 = {fq4:.8f})")

    log("\nRESULT: " + ("all checks passed" if not fails else f"{len(fails)} FAILED: {fails}"))
    OUT.write_text("\n".join(lines) + "\n")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
