"""Do the worked examples, the one-parameter corollary and the Dicke evidence of bo-lastparticle hold?

Questions:
 1. Opening example, (|01>+|10>)/sqrt2 with the second qubit measured along z=(a,b):
    is w the mirror image of z, is dist(P_w,P_z)^2 the squared height of z, is its mean
    1/3 = theta_2, is the two-copy lift I_Sym2/3 and e_2 = 4/3?  For |00>, is the
    last-particle law the point mass at |0>, and does measuring both qubits give the mean
    (3|0><0|+|1><1|)/4 instead?
 2. Smallest case of Chiribella's bound: one qubit, j = M = 1, Bell pair with the other
    half untouched: is the trace norm of the output difference 1, against 4(1-1/sqrt2)?
 3. Corollary: with x = r(k-1)/(N-1), is the sharp growing bound <= 2(x+sqrt x) and the
    sharp fixed bound <= 6kx?  (Symbolic, then exact rationals on a grid.)  Also, on
    r <= 10, M < 200, is a_j = 4(1-sqrt(D_{M-j}/D_M)) <= 2rj/M (Chiribella's second bound)?
 4. Middle Dicke states |N/2,N/2>: N e_k / k for k = 2, N/4, N/2, the largest over
    2 <= k < N, and k = N, at N = 8, 16, 32, 64, 128 (Gauss-Legendre in t = |a|^2 with
    400 and 800 nodes; tolerance 1e-10 on the change).  Each e_k is also tested against
    the corollary's bounds.

Exact (sympy) for 1-3; numerical for 4. Shares no code with check_bo_lastparticle.py.

From the repository root:
bin/light -- .venv/bin/python test/bo-lastparticle/check_examples.py
"""

from fractions import Fraction
from math import comb, isqrt

import numpy as np
import sympy as sp
from scipy.special import roots_legendre


TH, PHI = sp.symbols("theta phi", real=True)


def sphere_mean(e):
    """Average over the uniform Bloch sphere (nu for a qubit): weight sin(theta)/(4 pi)."""
    e = sp.expand(sp.simplify(e))
    inner = sp.integrate(e, (PHI, 0, 2 * sp.pi)) / (2 * sp.pi)
    return sp.simplify(sp.integrate(sp.simplify(inner) * sp.sin(TH) / 2, (TH, 0, sp.pi)))


def trace_norm(m):
    return sum(abs(e) * mult for e, mult in sp.Matrix(m).eigenvals().items())


# ---------------------------------------------------------------- 1. opening example
def opening_example():
    th, phi = sp.symbols("theta phi", real=True)
    a, b = sp.cos(th / 2), sp.sin(th / 2) * sp.exp(sp.I * phi)  # z at Bloch angles (theta, phi)
    k0, k1 = sp.Matrix([1, 0]), sp.Matrix([0, 1])
    psi = (sp.kronecker_product(k0, k1) + sp.kronecker_product(k1, k0)) / sp.sqrt(2)
    zbra = sp.Matrix([[sp.conjugate(a), sp.conjugate(b)]])
    v = sp.kronecker_product(sp.eye(2), zbra) * psi                 # keep the first qubit
    v = sp.simplify(v)
    assert sp.simplify(v - sp.Matrix([sp.conjugate(b), sp.conjugate(a)]) / sp.sqrt(2)) == sp.zeros(2, 1)
    density = sp.simplify(2 * (v.H * v)[0])                         # D_1 ||v||^2
    assert density == 1                                              # z uniform

    def bloch(u):
        u0, u1 = u
        return sp.Matrix([2 * sp.re(sp.conjugate(u0) * u1), 2 * sp.im(sp.conjugate(u0) * u1),
                          sp.Abs(u0) ** 2 - sp.Abs(u1) ** 2]).applyfunc(sp.simplify)

    nz, nw = bloch((a, b)), bloch((sp.conjugate(b), sp.conjugate(a)))
    assert sp.simplify(nw - sp.Matrix([nz[0], nz[1], -nz[2]])) == sp.zeros(3, 1)
    w = sp.Matrix([sp.conjugate(b), sp.conjugate(a)])
    overlap = sp.simplify(sp.Abs((w.H * sp.Matrix([a, b]))[0]) ** 2)
    dist2 = sp.simplify(1 - overlap)
    assert sp.simplify(dist2 - nz[2] ** 2) == 0
    mean_dist2 = sphere_mean(dist2)
    theta2 = sp.Rational(2 - 1, 2 + 2 - 1)
    assert mean_dist2 == theta2 == sp.Rational(1, 3)

    # Two-copy lift of the law of w on Sym^2 C^2, basis |2,0>,|1,1>,|0,2>.
    def cond2(u0, u1):
        return sp.Matrix([u0 ** 2, sp.sqrt(2) * u0 * u1, u1 ** 2])
    c = cond2(*w)
    lift = (c * c.H).applyfunc(sphere_mean)
    assert sp.simplify(lift - sp.eye(3) / 3) == sp.zeros(3, 3)
    psi_sym = sp.Matrix([0, 1, 0])                                   # the triplet is |1,1>
    e2 = trace_norm(psi_sym * psi_sym.T - lift)
    assert sp.nsimplify(e2) == sp.Rational(4, 3)

    # |00>: last-particle law; and the law of measuring both qubits with 3 P_z^{x2} dnu.
    v00 = sp.kronecker_product(sp.eye(2), zbra) * sp.kronecker_product(k0, k0)
    assert sp.simplify(v00 - sp.Matrix([sp.conjugate(a), 0])) == sp.zeros(2, 1)   # w = |0>
    pz = sp.Matrix([a, b]) * sp.Matrix([a, b]).H
    husimi_weight = 3 * sp.Abs(a) ** 4                              # 3 |<z;2|00>|^2
    husimi_mean = pz.applyfunc(lambda e: sphere_mean(husimi_weight * e))
    assert husimi_mean == sp.diag(sp.Rational(3, 4), sp.Rational(1, 4))
    print("1. example: w = mirror of z; dist^2 = height^2; mean", mean_dist2, "= theta_2;",
          "lift = I/3; e_2 =", sp.nsimplify(e2), "; |00>: w=|0>, both measured: diag", list(husimi_mean.diagonal()))


# ---------------------------------------------------------------- 2. Chiribella, smallest case
def chiribella_smallest():
    th, phi = sp.symbols("theta phi", real=True)
    z = sp.Matrix([sp.cos(th / 2), sp.sin(th / 2) * sp.exp(sp.I * phi)])
    pz = z * z.H
    second = sp.kronecker_product(pz, pz).applyfunc(sphere_mean)
    swap = sp.Matrix(4, 4, lambda i, j: 1 if (i // 2, i % 2) == (j % 2, j // 2) else 0)
    assert second == (sp.eye(4) + swap) / 6
    bell = sp.Matrix([1, 0, 0, 1]) / sp.sqrt(2)
    phi_b = bell * bell.T
    # (id x U_{1,1})(Y) = D_1 Tr_2[(I x P_z) Y] x P_z integrated = (Y + Tr_2 Y x I)/3.
    tr2 = sp.Matrix(2, 2, lambda i, j: sum(phi_b[2 * i + s, 2 * j + s] for s in range(2)))
    out = (phi_b + sp.kronecker_product(tr2, sp.eye(2))) / 3
    # Check (id x U) against the integral form directly.
    direct = sp.zeros(4, 4)
    for i in range(2):
        for j in range(2):
            block = sp.Matrix(2, 2, lambda p, q: phi_b[2 * i + p, 2 * j + q])
            direct += sp.kronecker_product(sp.Matrix(2, 2, lambda p, q: 1 if (p, q) == (i, j) else 0),
                                           2 * sp.Matrix(2, 2, lambda p, q: sum(
                                               second[2 * x + p, 2 * y + q] * block[y, x]
                                               for x in range(2) for y in range(2))))
    assert sp.simplify(direct - out) == sp.zeros(4, 4)
    diff = out - phi_b
    norm = trace_norm(diff)
    bound = 4 * (1 - 1 / sp.sqrt(2))
    assert norm == 1 and norm < bound
    print("2. Chiribella, qubit, j=M=1, Bell pair: eigenvalues", sorted(diff.eigenvals().items()),
          "trace norm", norm, "bound 4(1-1/sqrt2) =", sp.N(bound, 6))


# ---------------------------------------------------------------- 3. corollary constants
def corollary():
    r, N = sp.symbols("r N", positive=True)
    gap = sp.factor(r / (N - 1) - (r - 1) / (N + r - 1))
    assert sp.simplify(gap - (r ** 2 + N - 1) / ((N - 1) * (N + r - 1))) == 0   # > 0 for N >= 2
    worst_g = worst_f = Fraction(0)
    for rr in range(1, 11):
        for NN in range(2, 201):
            M = NN - 1
            theta = Fraction(rr - 1, NN + rr - 1)
            for k in range(1, NN + 1):
                x = Fraction(rr * (k - 1), M)
                # growing: 2x + 2 sqrt((k-1)theta) <= 2x + 2 sqrt(x)  iff  (k-1)theta <= x
                assert (k - 1) * theta <= x
                if x:
                    worst_g = max(worst_g, (k - 1) * theta / x)
                if k < NN:
                    sharp = 2 * k * (k - 1) * theta + Fraction(4 * rr * k * (k - 1), M)
                    assert sharp <= 6 * k * x
                    if x:
                        worst_f = max(worst_f, sharp / (6 * k * x))
    # Chiribella's second bound in (13), a_j <= 2rj/M, on the same grid (floating point).
    for rr in range(2, 11):
        for M in range(1, 200):
            dims = [comb(m + rr - 1, rr - 1) for m in range(M + 1)]
            for j in range(1, M + 1):
                assert 4 * (1 - (dims[M - j] / dims[M]) ** 0.5) <= 2 * rr * j / M + 1e-12
    print("3. corollary: r/(N-1) - theta_N =", gap, "; grid r<=10, N<=200, all k:",
          f"max (k-1)theta/x = {float(worst_g):.6f}, max fixed/(6kx) = {float(worst_f):.6f}")


# ---------------------------------------------------------------- 4. middle Dicke states
def dicke_errors(N, n, ks, nodes):
    """e_k for |N-n, n> (n bosons in |1>); t = |a|^2 is uniform on [0,1] under nu."""
    M = N - 1
    x, wts = roots_legendre(nodes)
    t, wts = (1 + x) / 2, wts / 2
    # v(z) has |v_0|^2 = A c(t) (1-t) and |v_1|^2 = B c(t) t, with A = ((N-n)/N) C(M,n),
    # B = (n/N) C(M,n-1) and c(t) = t^(N-n-1) (1-t)^(n-1); c is kept in logarithms.
    A, B = (N - n) / N * comb(M, n), n / N * comb(M, n - 1)
    log_c = (N - n - 1) * np.log(t) + (n - 1) * np.log1p(-t)
    norm2 = A * (1 - t) + B * t                                       # ||v||^2 / c
    mass = N * wts * np.exp(log_c) * norm2                           # D_M ||v||^2 dnu
    s = A * (1 - t) / norm2                                          # |w_0|^2; phases average out
    overlap = (np.sqrt(A) + np.sqrt(B)) ** 2 * t * (1 - t) / norm2   # |<z|w>|^2
    out = {"mass": mass.sum(), "dist2": mass @ (1 - overlap)}
    for k in ks:
        lift = np.array([comb(k, m) * (mass @ (s ** (k - m) * (1 - s) ** m)) for m in range(k + 1)])
        exact = np.array([comb(n, m) * comb(N - n, k - m) / comb(N, k) for m in range(k + 1)])
        out[k] = np.abs(lift - exact).sum()
    return out


def dicke_sweep():
    print("4. middle Dicke |N/2,N/2>, r=2: N e_k / k")
    for N in (8, 16, 32, 64, 128):
        ks = list(range(1, N + 1))
        coarse, fine = dicke_errors(N, N // 2, ks, 400), dicke_errors(N, N // 2, ks, 800)
        theta = 1 / (N + 1)
        assert abs(fine["mass"] - 1) < 1e-12 and abs(fine["dist2"] - theta) < 1e-12
        assert fine[1] < 1e-12                                           # exact mean
        refine = max(abs(fine[k] - coarse[k]) for k in ks)
        assert refine < 1e-10
        for k in ks:                                                     # the corollary's bounds
            x = 2 * (k - 1) / (N - 1)
            assert fine[k] <= 2 * (x + np.sqrt(x)) + 1e-10
            assert k == N or fine[k] <= 6 * k * x + 1e-10
        ratios = {k: N * fine[k] / k for k in ks[1:]}
        kmax = max((k for k in ratios if k < N), key=ratios.get)
        picks = sorted({2, N // 4, N // 2})
        print(f"   N={N:3d}: " + ", ".join(f"k={k}: {ratios[k]:.4f}" for k in picks)
              + f"; max over 2<=k<N: {ratios[kmax]:.4f} at k={kmax}; k=N: {ratios[N]:.4f};"
              + f" refinement change {refine:.1e}")


if __name__ == "__main__":
    opening_example()
    chiribella_smallest()
    corollary()
    dicke_sweep()
