"""Verify V4 (non-commuting limits, Bell-pair and pure-input crossovers) and
V5 (formation-operator sector weights, shifted-lattice polynomial, two-qubit exact enumeration).
Command: bin/light -- .venv/bin/python plan/scratch/neon-verify-1/verify_v4_v5.py
"""
import numpy as np
from math import factorial, comb, log2, e
from fractions import Fraction


def partitions(n: int, max_parts: int | None = None, max_val: int | None = None):
    """Generate all partitions of n with at most max_parts parts, in decreasing order."""
    if max_val is None:
        max_val = n
    if n == 0:
        yield ()
        return
    if max_parts is not None and max_parts == 0:
        return
    for first in range(min(n, max_val), 0, -1):
        for rest in partitions(n - first, None if max_parts is None else max_parts - 1, first):
            yield (first,) + rest


def hook_dim(lam) -> int:
    """f^lambda via hook-length formula (exact integer)."""
    n = sum(lam)
    if n == 0:
        return 1
    # Conjugate partition
    conj = [sum(1 for row in lam if row >= j) for j in range(1, lam[0] + 1)]
    prod_hooks = 1
    for i, row_len in enumerate(lam):
        for j in range(row_len):
            hook = (row_len - j) + (conj[j] - i) - 1
            prod_hooks *= hook
    return factorial(n) // prod_hooks


def weyl_dim(lam, d: int) -> int:
    """dim U_lambda(C^d) via exact Weyl dimension formula."""
    if len(lam) > d:
        return 0
    padded = list(lam) + [0] * (d - len(lam))
    num = 1
    den = 1
    for i in range(d):
        for j in range(i + 1, d):
            num *= (padded[i] - padded[j] + j - i)
            den *= (j - i)
    assert num % den == 0
    return num // den


def schur_poly_two_distinct_or_general(lam, weights: np.ndarray) -> float:
    """Evaluate Schur polynomial s_lambda(x_1, ..., x_d) via bialternant ratio or
    semistandard Young tableaux? For general repeated weights, use Weyl character
    by tiny perturbation OR exact Jacobi-Trudi determinant in homogeneous symmetric polynomials h_k!
    Jacobi-Trudi: s_lambda = det(h_{lambda_i - i + j})_{1 <= i,j <= l} works for ANY repeated weights!
    """
    if len(lam) == 0:
        return 1.0
    l = len(lam)
    max_k = lam[0] + l
    # Compute complete homogeneous symmetric polynomials h_0, ..., h_{max_k} via recurrence:
    # prod_{m} 1/(1 - w_m t) = sum_k h_k t^k
    # Adding one variable w: h_k <- h_k + w * h_{k-1}
    h = np.zeros(max_k + 1, dtype=np.float64)
    h[0] = 1.0
    for w in weights:
        for k in range(1, max_k + 1):
            h[k] += w * h[k - 1]
    M = np.zeros((l, l), dtype=np.float64)
    for i in range(l):
        for j in range(l):
            idx = lam[i] - i + j
            if idx >= 0:
                M[i, j] = h[idx]
    return float(np.linalg.det(M))


print("=== V4: Part 1 — (f^lambda)^2 <= N! and sum (f^lambda)^2 = N! ===")
for N in range(1, 13):
    dims = [hook_dim(lam) for lam in partitions(N)]
    sum_sq = sum(f * f for f in dims)
    max_sq = max(f * f for f in dims)
    assert sum_sq == factorial(N), f"RSK identity failed at N={N}"
    assert max_sq <= factorial(N)
print("Checked sum (f^lambda)^2 = N! and (f^lambda)^2 <= N! exactly for N=1..12.")

print("\n=== V4: Part 2 — Bell-pair exact L_N^S(Phi_2^{\otimes m}) and uniform finite bounds ===")
const_loss = 0.5 * log2(4 * e)
max_violation_bell = 0.0
for m in [1, 2, 3, 4, 5]:
    q = 2 ** m
    for N in [1, 2, 4, 6, 8, 10, 14, 18]:
        # Exact sum over partitions of N with <= q parts
        total_p = Fraction(0, 1)
        val = 0.0
        qN = q ** N
        for lam in partitions(N, max_parts=q):
            f = hook_dim(lam)
            u = weyl_dim(lam, q)
            p_frac = Fraction(f * u, qN)
            total_p += p_frac
            if f > 1:
                val += float(p_frac) * log2(f)
        assert total_p == 1, f"Probabilities don't sum to 1 for m={m}, N={N}: {total_p}"
        L_NS = val / N
        ub = min(float(m), 0.5 * log2(N))
        lb = ub - const_loss
        if L_NS < lb - 1e-12 or L_NS > ub + 1e-12:
            print(f"VIOLATION at m={m}, N={N}: lb={lb}, L_NS={L_NS}, ub={ub}")
            max_violation_bell = max(max_violation_bell, max(lb - L_NS, L_NS - ub))
        if N in [2, 8, 18]:
            print(f"m={m} (q={q:2d}), N={N:2d}: lb={lb:+.4f} <= L_N^S={L_NS:.6f} <= ub={ub:.4f} (L_N^S/m={L_NS/m:.4f}, log2(N)/(2m)={log2(N)/(2*m):.4f})")
print(f"Bell-pair finite uniform bound max violation: {max_violation_bell:.2e}")

print("\n=== V4: Part 3 — Non-maximally entangled pure input P (Schmidt weights 0.8, 0.2) ===")
p0 = 0.8
S_bits = -p0 * log2(p0) - (1 - p0) * log2(1 - p0)
print(f"Single-copy entropy S = h_2(0.8) = {S_bits:.6f} bits")
for m in [1, 2, 3]:
    # Spectrum of sigma^{\otimes m}
    spec = np.array([1.0])
    for _ in range(m):
        spec = np.concatenate([spec * p0, spec * (1 - p0)])
    q = len(spec)
    for N in [2, 4, 8, 12, 16]:
        total_p = 0.0
        val = 0.0
        for lam in partitions(N, max_parts=q):
            f = hook_dim(lam)
            s_val = schur_poly_two_distinct_or_general(lam, spec)
            prob = f * s_val
            total_p += prob
            if f > 1 and prob > 0:
                val += prob * log2(f)
        assert abs(total_p - 1.0) < 1e-10, f"Prob sum error for m={m}, N={N}: {total_p}"
        L_NS = val / N
        ub_exact = min(m * S_bits, 0.5 * log2(factorial(N)) / N)
        assert -1e-12 <= L_NS <= ub_exact + 1e-10
        print(f"m={m}, N={N:2d}: L_N^S/m = {L_NS/m:.5f}, ub/m = {ub_exact/m:.5f}, min(S, log2(N)/(2m)) = {min(S_bits, log2(N)/(2*m)):.5f}")

print("\n=== V5: Part 1 — Two-qubit exact enumeration via SU(2)_A Casimir on Sym^N(C^2 x C^2) for N=1..10 ===")


def sym_basis_4(N: int):
    basis = []
    for n00 in range(N + 1):
        for n01 in range(N - n00 + 1):
            for n10 in range(N - n00 - n01 + 1):
                n11 = N - n00 - n01 - n10
                basis.append((n00, n01, n10, n11))
    return basis


def build_alice_casimir_two_qubit(N: int) -> np.ndarray:
    """Build J_A^2 = (J_A^z)^2 + 1/2 (J_A^+ J_A^- + J_A^- J_A^+) directly in Sym^N(C^2 x C^2) occupation basis.
    Modes: 0=(00), 1=(01), 2=(10), 3=(11).
    Alice=0 has modes 0,1; Alice=1 has modes 2,3.
    J_A^+ = a_0^dag a_2 + a_1^dag a_3; J_A^- = (J_A^+)^dag; J_A^z = 1/2 (n_0 + n_1 - n_2 - n_3).
    """
    basis = sym_basis_4(N)
    idx = {t: i for i, t in enumerate(basis)}
    D = len(basis)
    Jp = np.zeros((D, D), dtype=np.float64)
    Jz = np.zeros((D, D), dtype=np.float64)
    for col, (n0, n1, n2, n3) in enumerate(basis):
        Jz[col, col] = 0.5 * (n0 + n1 - n2 - n3)
        if n2 > 0:
            row = idx[(n0 + 1, n1, n2 - 1, n3)]
            Jp[row, col] += np.sqrt(n2 * (n0 + 1))
        if n3 > 0:
            row = idx[(n0, n1 + 1, n2, n3 - 1)]
            Jp[row, col] += np.sqrt(n3 * (n1 + 1))
    Jm = Jp.T
    J2 = Jz @ Jz + 0.5 * (Jp @ Jm + Jm @ Jp)
    return J2


max_eig_err = 0.0
for N in range(1, 11):
    J2 = build_alice_casimir_two_qubit(N)
    DN = J2.shape[0]
    assert DN == comb(N + 3, 3)
    evals = np.linalg.eigvalsh(J2)
    # Expected sectors: j = 0, ..., floor(N/2), spin s = (N - 2j)/2, eigenvalue s(s+1), mult (N-2j+1)^2
    counts = {}
    for j in range(N // 2 + 1):
        s = 0.5 * (N - 2 * j)
        target = s * (s + 1)
        matches = np.abs(evals - target) < 1e-8
        cnt = int(np.sum(matches))
        if cnt > 0:
            max_eig_err = max(max_eig_err, float(np.max(np.abs(evals[matches] - target))))
        expected_cnt = (N - 2 * j + 1) ** 2
        assert cnt == expected_cnt, f"Mismatch at N={N}, j={j}: got {cnt}, expected {expected_cnt}"
        counts[j] = cnt
    assert sum(counts.values()) == DN
    masses = [f"j={j}:{counts[j]}/{DN}" for j in range(N // 2 + 1)]
    print(f"N={N:2d} (D_N={DN:3d}): " + ", ".join(masses))
print(f"Two-qubit exact enumeration N=1..10: ALL match (N-2j+1)^2 / C(N+3,3) exactly (max Casimir eig err {max_eig_err:.2e}).")

print("\n=== V5: Part 2 — General (a, b) shifted-lattice formula in <2>1 ===")
for a, b in [(2, 2), (2, 3), (2, 4), (3, 3), (3, 4)]:
    for N in range(1, 9):
        DN = comb(N + a * b - 1, N)
        # Check exact identity sum_{lam} dim U_lam^A dim U_lam^B = DN
        # AND check proportionality to prod_{i<j<=a}(x_i-x_j)^2 prod_{i=1}^a prod_{u=1}^{b-a}(x_i+u)
        ratios = set()
        sum_dim = 0
        for lam in partitions(N, max_parts=a):
            dA = weyl_dim(lam, a)
            dB = weyl_dim(lam, b)
            sum_dim += dA * dB
            padded = list(lam) + [0] * (a - len(lam))
            x = [padded[i] + a - (i + 1) for i in range(a)]
            poly = 1
            for i in range(a):
                for j in range(i + 1, a):
                    poly *= (x[i] - x[j]) ** 2
                for u in range(1, b - a + 1):
                    poly *= (x[i] + u)
            ratios.add(Fraction(dA * dB, poly))
        assert sum_dim == DN, f"Dim sum failed for (a,b)=({a},{b}), N={N}"
        assert len(ratios) == 1, f"Non-constant ratio for (a,b)=({a},{b}), N={N}: {ratios}"
    print(f"(a,b)=({a},{b}), N=1..8: exact match! Ratio (dA*dB)/poly = {next(iter(ratios))} (constant across all diagrams).")

print("\n=== V5: Part 3 — Direct Casimir enumeration for (a, b) = (2, 3), N=1..6 ===")


def sym_basis_k(k: int, N: int):
    basis = []
    def gen(idx, rem, cur):
        if idx == k - 1:
            basis.append(tuple(cur + [rem]))
            return
        for c in range(rem + 1):
            gen(idx + 1, rem - c, cur + [c])
    gen(0, N, [])
    return basis


for N in range(1, 7):
    # 6 modes: (0,0),(0,1),(0,2) [Alice=0] and (1,0),(1,1),(1,2) [Alice=1]
    basis = sym_basis_k(6, N)
    idx = {t: i for i, t in enumerate(basis)}
    D = len(basis)
    assert D == comb(N + 5, 5)
    Jp = np.zeros((D, D), dtype=np.float64)
    Jz = np.zeros((D, D), dtype=np.float64)
    for col, occ in enumerate(basis):
        Jz[col, col] = 0.5 * (sum(occ[:3]) - sum(occ[3:]))
        for b_idx in range(3):
            if occ[3 + b_idx] > 0:
                o2 = list(occ)
                o2[b_idx] += 1
                o2[3 + b_idx] -= 1
                row = idx[tuple(o2)]
                Jp[row, col] += np.sqrt(occ[3 + b_idx] * (occ[b_idx] + 1))
    J2 = Jz @ Jz + 0.5 * (Jp @ Jp.T + Jp.T @ Jp)
    evals = np.linalg.eigvalsh(J2)
    for j in range(N // 2 + 1):
        s = 0.5 * (N - 2 * j)
        target = s * (s + 1)
        cnt = int(np.sum(np.abs(evals - target) < 1e-8))
        lam = (N - j, j)
        expected = weyl_dim(lam, 2) * weyl_dim(lam, 3)
        assert cnt == expected, f"(2,3) mismatch at N={N}, j={j}: {cnt} vs {expected}"
    print(f"(2,3) N={N} (D_N={D:3d}): all sectors match dim U^A * dim U^B exactly.")
print("V4 and V5 checks passed!")
