"""Example costs in the shared interface (node co-grid).

Question: costs with known roofs, for the tests and runs of co-grid (and usable by co-interval).
  * variance_cost(A): f(P) = Var_P(A) = Tr(A^2 P) - Tr(A P)^2, polynomial of degree 2 with
    K = (A^2 (x) I + I (x) A^2)/2 - A (x) A.  Roof: F_Q(rho, A)/4 (rf-ratio, Statement 2).
  * zsq_cost(): f(P) = (Tr Z P)^2 on a qubit, K = Z (x) Z.  Roof at I/2: 0 (dictionary, Convex roof).
  * qubit_entropy_cost(dB): f(z) = S(Tr_B P_z) in bits, for z in C^2 (x) C^dB (Alice a qubit).
    Its roof is E_F (dictionary, Formation).  osc <= 1.  Modulus (proved here, elementary):
    m_f(h) = h_2(min(h, 1/2)).  Proof: the reduced states sigma, sigma' of P, Q satisfy
    (1/2)||sigma - sigma'||_1 <= (1/2)||P - Q||_1 = dist(P,Q) (the partial trace does not increase
    the trace norm); sigma - sigma' is a traceless 2x2 Hermitian matrix, so its eigenvalues are
    +-x with x = (1/2)||sigma - sigma'||_1, and by Weyl's inequality the smaller eigenvalues p, p'
    of sigma, sigma' differ by at most x <= dist.  S = h_2(p), and for 0 <= p <= p + x <= 1 the
    increment h_2(p + x) - h_2(p) is decreasing in p (h_2 is concave), so
    |h_2(p+x) - h_2(p)| <= h_2(x); h_2 increases on [0, 1/2].
    `enclose` gives a rigorous interval (mpmath interval arithmetic, 80 bits) from an exact vector:
    p = q / (2 (1 + sqrt(1 - q))) with q = 4 det(sigma) (no cancellation).

Checks: test/co-grid/test_costs.py (K reproduces the direct formulas on random rays; the
enclosure contains the float value; the modulus holds on random pairs).
Command: bin/light -- .venv/bin/pytest test/co-grid/test_costs.py
"""
from __future__ import annotations

from fractions import Fraction

import numpy as np

X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)


def variance_cost(A):
    A = np.asarray(A, dtype=complex)
    d = A.shape[0]
    I = np.eye(d)
    A2 = A @ A
    K = (np.kron(A2, I) + np.kron(I, A2)) / 2 - np.kron(A, A)
    return (2, K)


def zsq_cost():
    return (2, np.kron(Z, Z))


def h2(p):
    p = np.clip(np.asarray(p, dtype=float), 0.0, 1.0)
    with np.errstate(divide="ignore", invalid="ignore"):
        out = -p * np.log2(p) - (1 - p) * np.log2(1 - p)
    return np.nan_to_num(out, nan=0.0)


def quantum_fisher(rho, A):
    """F_Q(rho, A) (SLD convention) for full-rank rho: 2 sum (l_i - l_j)^2/(l_i + l_j) |A_ij|^2."""
    lam, U = np.linalg.eigh(rho)
    Ae = U.conj().T @ A @ U
    tot = 0.0
    for i in range(len(lam)):
        for j in range(len(lam)):
            s = lam[i] + lam[j]
            if s > 0:
                tot += 2 * (lam[i] - lam[j]) ** 2 / s * abs(Ae[i, j]) ** 2
    return tot


def ef_two_qubit_family(s):
    """F(s) = h_2((1 - sqrt(1 - s^2))/2): E_F of rho_s = (I + sX)/2 on span{|00>,|11>} (rf-flat)."""
    return float(h2((1 - np.sqrt(1 - s * s)) / 2))


def qubit_entropy_cost(dB: int = 2):
    d = 2 * dB

    def f(z):
        Zm = np.asarray(z, dtype=complex).reshape(2, dB)
        sig = Zm @ Zm.conj().T
        sig = sig / np.trace(sig).real
        q = 4 * max(np.linalg.det(sig).real, 0.0)
        p = q / (2 * (1 + np.sqrt(max(1 - q, 0.0))))
        return float(h2(p))

    def modulus(h):
        x = min(float(h), 0.5)
        return float(h2(x))

    def enclose(v):
        from mpmath import iv

        iv.prec = 80
        if len(v) != d:
            raise ValueError("enclose: wrong length")
        re = [Fraction(a) for a, _ in v]
        im = [Fraction(b) for _, b in v]
        # sigma = Z Z^dag (unnormalised) exactly
        s00 = sum(re[k] ** 2 + im[k] ** 2 for k in range(dB))
        s11 = sum(re[dB + k] ** 2 + im[dB + k] ** 2 for k in range(dB))
        # s01 = sum_k z_{0k} conj(z_{1k})
        s01r = sum(re[k] * re[dB + k] + im[k] * im[dB + k] for k in range(dB))
        s01i = sum(im[k] * re[dB + k] - re[k] * im[dB + k] for k in range(dB))
        tr = s00 + s11
        det = s00 * s11 - (s01r**2 + s01i**2)
        q = 4 * det / tr**2  # exact rational in [0, 1]
        if q == 0:
            return (Fraction(0), Fraction(0))
        qi = iv.mpf(q.numerator) / iv.mpf(q.denominator)
        p = qi / (2 * (1 + iv.sqrt(1 - qi)))
        S = -(p * iv.log(p) + (1 - p) * iv.log(1 - p)) / iv.log(2)
        from mpmath.libmp import to_rational

        lo = Fraction(*to_rational(S._mpi_[0]))
        hi = Fraction(*to_rational(S._mpi_[1]))
        return (max(lo, Fraction(0)), min(hi, Fraction(1)))

    return dict(f=f, osc=1.0, lip=None, modulus=modulus, enclose=enclose)
