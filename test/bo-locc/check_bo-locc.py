"""Check of node bo-locc (nodes/bo-locc.tex), smallest cases.

Question.
  (A) Two qubits: for random states rho and random local Kraus maps of Alice or Bob (and random
      two-round protocols), is  sum_x p_x E_F(rho_x) <= E_F(rho)  (Statement 3(b),(c)), with E_F
      from the closed form of node rf-flat, Statement 2?  Numerical (floating point).
  (B) The map on laws (Statement 1): for a law mu of rho, is the barycentre of mu_x equal to rho_x,
      and does identity (eq:locc-adjoint) hold?  On the rf-flat family rho_s with its optimal
      two-ray law, is sum_x p_x int s dmu_x <= E_F(rho_s), and E_F(rho_x) <= int s dmu_x?
      Pure-state inequality of Statement 3(a) for A=C^3, B=C^2, output A'=C^4.  Numerical.
  (C) Statement 4(a), exactly: for N <= 6, the law of the outcome counts when Alice measures every
      boson of Gamma_N[mu] equals the mu-mixture of multinomial laws.  Exact rational arithmetic
      (Gaussian rationals), computed from the explicit N-fold tensor-product matrices, for Alice's
      marginal (N <= 6) and for the whole pairs (N <= 3).
  (D) Statement 4(b) in floating point for N = 3 (whole pairs, 64 dimensions): the post-measurement
      state equals the posterior formula.
  (E) Statement 5 in floating point, N = 2, A = B = C^2: a linear relation sum_j c_j P_j^(x)2 = 0
      among condensates is respected by the one-particle rule for K = sqrt(c) * unitary, and is
      violated for K = diag(a, b) (x) I, a != b.
  (F) Statement 5 for orbitals in V = span{|00>, |11>}, N = 2, 3: which filters k of Alice respect every
      linear relation among the condensates of V?  Expected: k^dag k with equal diagonal entries (a coin
      toss, measuring X) or with one zero diagonal entry (measuring Z), and no other.  The same for the
      real rays of V only (the circle).
  (G) The circle paragraph: q, the angle map, p, the mean, the formation inequality, the mean concurrence
      and the posterior weight, from the closed formulas and from the matrices.

Command (from the repository root):
  bin/light -- .venv/bin/python -B test/bo-locc/check_bo-locc.py [--write]
Prints; with --write also writes runs/bo-locc/check.txt.  Seeds are fixed below.  Runtime: well under 2 min.
"""
import argparse
import os
import subprocess
import sys
import time
from fractions import Fraction as Fr
from itertools import product
from math import factorial, log2

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from levels import (I2, apply_alice, apply_bob, ent_entropy, entropy_bits, formation, h2,  # noqa: E402
                    random_instrument, random_state, reduced_B)

OUT = []
TOL = 1e-9


def out(s=""):
    print(s, flush=True)
    OUT.append(s)


def commit():
    try:
        return subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], text=True).strip()
    except Exception:
        return "unknown"


# ------------------------------------------------------------------ (A)
def part_A(seed=20261208, trials=2000, trials2=500):
    rng = np.random.default_rng(seed)
    min_slack = np.inf
    viol = 0
    max_rel_gain = 0.0
    for _ in range(trials):
        rank = int(rng.integers(1, 5))
        rho = random_state(rng, rank)
        m = int(rng.integers(2, 5))
        side = int(rng.integers(0, 2))
        K = random_instrument(rng, m)
        app = apply_alice if side == 0 else apply_bob
        tot = 0.0
        for Kx in K:
            r = app(Kx, rho)
            p = np.trace(r).real
            if p < 1e-14:
                continue
            tot += p * formation(r / p)
        ef = formation(rho)
        slack = ef - tot
        min_slack = min(min_slack, slack)
        viol += slack < -TOL
        if ef > 1e-6:
            max_rel_gain = max(max_rel_gain, tot / ef)
    out(f"(A1) one local Kraus map: seed={seed}, trials={trials}, rank uniform in 1..4, "
        f"outcomes uniform in 2..4, party uniform in (Alice, Bob)")
    out(f"     min over trials of E_F(rho) - sum_x p_x E_F(rho_x) = {min_slack:.3e}; "
        f"violations below -{TOL:g}: {viol}")
    out(f"     largest ratio sum_x p_x E_F(rho_x) / E_F(rho) (E_F > 1e-6): {max_rel_gain:.6f}")

    # two rounds: Alice measures, then Bob measures with an outcome-dependent map
    min_slack2 = np.inf
    viol2 = 0
    for _ in range(trials2):
        rho = random_state(rng, int(rng.integers(1, 5)))
        KA = random_instrument(rng, 2)
        tot = 0.0
        for Ka in KA:
            r = apply_alice(Ka, rho)
            pa = np.trace(r).real
            KB = random_instrument(rng, int(rng.integers(2, 4)))
            for Kb in KB:
                rr = apply_bob(Kb, r)
                pb = np.trace(rr).real
                if pb < 1e-14:
                    continue
                tot += pb * formation(rr / pb)
        slack = formation(rho) - tot
        min_slack2 = min(min_slack2, slack)
        viol2 += slack < -TOL
    out(f"(A2) two rounds (Alice 2 outcomes, then Bob 2..3 outcomes chosen per Alice outcome): "
        f"trials={trials2}")
    out(f"     min slack = {min_slack2:.3e}; violations: {viol2}")


# ------------------------------------------------------------------ (B)
def law_update(zs, ws, K, side):
    """Statement 1: from a finite law (unit vectors zs, weights ws) and a local map, return for each
    outcome p_x and the updated law (rays, weights)."""
    res = []
    for Kx in K:
        Kh = np.kron(Kx, I2) if side == 0 else np.kron(I2, Kx)
        qs = np.array([np.linalg.norm(Kh @ z) ** 2 for z in zs])
        px = float((ws * qs).sum())
        if px < 1e-14:
            continue
        rays = [Kh @ z / np.linalg.norm(Kh @ z) for z, q in zip(zs, qs) if q > 0]
        wts = np.array([w * q / px for w, q in zip(ws, qs) if q > 0])
        res.append((px, rays, wts, Kh))
    return res


def bary(rays, wts):
    return sum(w * np.outer(z, z.conj()) for z, w in zip(rays, wts))


def part_B(seed=777, trials=500):
    rng = np.random.default_rng(seed)
    # B1: barycentre and adjoint identity for random finite laws
    max_bary_err = 0.0
    max_adj_err = 0.0
    for _ in range(trials):
        k = int(rng.integers(1, 7))
        zs = [v / np.linalg.norm(v) for v in (rng.normal(size=(k, 4)) + 1j * rng.normal(size=(k, 4)))]
        ws = rng.dirichlet(np.ones(k))
        rho = bary(zs, ws)
        side = int(rng.integers(0, 2))
        K = random_instrument(rng, int(rng.integers(2, 5)))
        upd = law_update(zs, ws, K, side)
        lhs = 0.0
        for px, rays, wts, Kh in upd:
            rx = Kh @ rho @ Kh.conj().T / px
            max_bary_err = max(max_bary_err, np.abs(bary(rays, wts) - rx).max())
            lhs += px * sum(w * ent_entropy(z) for z, w in zip(rays, wts))
        # right side: int E_K g dmu with g = entanglement entropy
        rhs = 0.0
        for z, w in zip(zs, ws):
            for Kx in K:
                Kh = np.kron(Kx, I2) if side == 0 else np.kron(I2, Kx)
                y = Kh @ z
                q = np.linalg.norm(y) ** 2
                if q > 0:
                    rhs += w * q * ent_entropy(y / np.sqrt(q))
        max_adj_err = max(max_adj_err, abs(lhs - rhs))
    out(f"(B1) map on laws: seed={seed}, trials={trials}, random laws of 1..6 rays on C^2(x)C^2")
    out(f"     max entry error |bary(mu_x) - rho_x| = {max_bary_err:.3e}; "
        f"max error in identity (eq:locc-adjoint), g = entanglement entropy: {max_adj_err:.3e}")

    # B2: the rf-flat family rho_s = (I + s X_logical)/2 with its optimal two-ray law
    worst = []
    for s in (0.2, 0.5, 0.8, 0.95):
        e00 = np.zeros(4, complex); e00[0] = 1
        e11 = np.zeros(4, complex); e11[3] = 1
        th = np.arccos(np.sqrt(1 - s * s))  # Bloch vector (s, 0, +-sqrt(1-s^2)) on the logical qubit
        zp = np.cos(th / 2) * e00 + np.sin(th / 2) * e11
        zm = np.sin(th / 2) * e00 + np.cos(th / 2) * e11
        zs, ws = [zp, zm], np.array([0.5, 0.5])
        rho = bary(zs, ws)
        F = h2((1 - np.sqrt(1 - s * s)) / 2)
        cost_mu = sum(w * ent_entropy(z) for z, w in zip(zs, ws))
        efr = formation(rho)
        min_a = np.inf
        min_b = np.inf
        min_c = np.inf
        for _ in range(200):
            side = int(rng.integers(0, 2))
            K = random_instrument(rng, int(rng.integers(2, 5)))
            upd = law_update(zs, ws, K, side)
            tot_law = 0.0
            tot_ef = 0.0
            for px, rays, wts, Kh in upd:
                rx = Kh @ rho @ Kh.conj().T / px
                c = sum(w * ent_entropy(z) for z, w in zip(rays, wts))
                e = formation(rx)
                min_c = min(min_c, c - e)
                tot_law += px * c
                tot_ef += px * e
            min_a = min(min_a, cost_mu - tot_law)
            min_b = min(min_b, tot_law - tot_ef)
        worst.append((s, F, efr, cost_mu, min_a, min_b, min_c))
    out("(B2) rf-flat family rho_s, optimal law = two rays with logical Bloch vectors (s,0,+-sqrt(1-s^2)),"
        " 200 random local maps per s")
    out("     s, F(s), E_F(rho_s) closed form, cost of law, min[E_F(rho)-sum p_x int s dmu_x], "
        "min[sum p_x int s dmu_x - sum p_x E_F(rho_x)], min_x[int s dmu_x - E_F(rho_x)]")
    for row in worst:
        out("     " + ", ".join(f"{v:.6g}" for v in row))

    # B3: pure-state inequality, A=C^3, B=C^2, Alice output A'=C^4
    min_slack = np.inf
    for _ in range(trials):
        z = rng.normal(size=6) + 1j * rng.normal(size=6)
        z /= np.linalg.norm(z)
        K = random_instrument(rng, int(rng.integers(2, 5)), d_in=3, d_out=4)

        def ee(v, dA):
            Zm = v.reshape(dA, 2)
            s_ = Zm @ Zm.conj().T
            return entropy_bits(s_ / np.trace(s_).real)
        lhs = 0.0
        for Kx in K:
            y = np.kron(Kx, I2) @ z
            q = np.linalg.norm(y) ** 2
            if q > 0:
                lhs += q * ee(y / np.sqrt(q), 4)
        min_slack = min(min_slack, ee(z, 3) - lhs)
    out(f"(B3) pure-state inequality E_K f <= f, entropy of entanglement, A=C^3, B=C^2, A'=C^4, "
        f"trials={trials}: min slack = {min_slack:.3e}")


# ------------------------------------------------------------------ (C) exact
class Q:
    """Gaussian rational a + b i."""
    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        self.a = Fr(a)
        self.b = Fr(b)

    def __add__(self, o):
        return Q(self.a + o.a, self.b + o.b)

    def __mul__(self, o):
        return Q(self.a * o.a - self.b * o.b, self.a * o.b + self.b * o.a)

    def conj(self):
        return Q(self.a, -self.b)

    def __eq__(self, o):
        return self.a == o.a and self.b == o.b


ZERO = Q(0)


def mat(rows):
    return [[x if isinstance(x, Q) else Q(x) for x in r] for r in rows]


def mmul(A, B):
    n, k, m = len(A), len(B), len(B[0])
    return [[sum((A[i][t] * B[t][j] for t in range(k)), ZERO) for j in range(m)] for i in range(n)]


def dag(A):
    return [[A[j][i].conj() for j in range(len(A))] for i in range(len(A[0]))]


def kron(A, B):
    return [[A[i][j] * B[k][l] for j in range(len(A[0])) for l in range(len(B[0]))]
            for i in range(len(A)) for k in range(len(B))]


def madd(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mscale(c, A):
    return [[c * x for x in r] for r in A]


def tr_prod(A, B):
    s = ZERO
    for i in range(len(A)):
        for j in range(len(A)):
            s = s + A[i][j] * B[j][i]
    return s


def eye(n):
    return [[Q(1) if i == j else ZERO for j in range(n)] for i in range(n)]


def exact_kraus():
    R = mat([[Fr(3, 5), Fr(-4, 5)], [Fr(4, 5), Fr(3, 5)]])
    U = [eye(2),
         mat([[Fr(3, 5), Q(0, Fr(4, 5))], [Q(0, Fr(4, 5)), Fr(3, 5)]]),
         mat([[Fr(5, 13), Fr(12, 13)], [Fr(-12, 13), Fr(5, 13)]])]
    D = [mat([[Fr(1, 3), 0], [0, Fr(2, 3)]]),
         mat([[Fr(2, 3), 0], [0, Fr(1, 3)]]),
         mat([[Fr(2, 3), 0], [0, Fr(2, 3)]])]
    K = [mmul(mmul(U[x], D[x]), R) for x in range(3)]
    S = mmul(dag(K[0]), K[0])
    for x in (1, 2):
        S = madd(S, mmul(dag(K[x]), K[x]))
    assert S == eye(2), "Kraus completeness fails"
    return K


def exact_law():
    """Three unnormalised Gaussian-rational vectors on C^2 (x) C^2 and rational weights."""
    vecs = [[Q(1, 2), Q(0, 1), Q(-1), Q(3, 1)],
            [Q(2), Q(1, -1), Q(0, 2), Q(1)],
            [Q(1), Q(0), Q(0), Q(1)]]
    wts = [Fr(1, 2), Fr(1, 3), Fr(1, 6)]
    projs = []
    for v in vecs:
        nrm = sum((x * x.conj() for x in v), ZERO)
        P = [[v[i] * v[j].conj() * Q(1 / nrm.a) for j in range(4)] for i in range(4)]
        projs.append(P)
    return projs, wts


def ptrace_B(P):
    """Alice's reduced state of a 4x4 matrix on C^2 (x) C^2 (index 2a+b)."""
    return [[P[2 * a][2 * a2] + P[2 * a + 1][2 * a2 + 1] for a2 in range(2)] for a in range(2)]


def counts_of(xs, m):
    c = [0] * m
    for x in xs:
        c[x] += 1
    return tuple(c)


def multinomial(n):
    r = factorial(sum(n))
    for k in n:
        r //= factorial(k)
    return r


def part_C(Nmax=6, Nmax_pairs=3):
    K = exact_kraus()
    F = [mmul(dag(k), k) for k in K]  # effects on A
    projs, wts = exact_law()
    sig = [ptrace_B(P) for P in projs]
    m = 3
    out("(C) exact: Kraus K_x = U_x D_x R (rational unitaries U_x, R; D_x = diag(1/3,2/3), diag(2/3,1/3),"
        " diag(2/3,2/3)); law of three Gaussian-rational rays, weights 1/2, 1/3, 1/6")
    for N in range(1, Nmax + 1):
        # physics side: explicit 2^N x 2^N Alice marginal and count operators E_n built recursively
        G = None
        for P_A, w in zip(sig, wts):
            T = P_A
            for _ in range(N - 1):
                T = kron(T, P_A)
            T = mscale(Q(w), T)
            G = T if G is None else madd(G, T)
        E = {(0,) * m: [[Q(1)]]}
        for _ in range(N):
            E2 = {}
            for n, M in E.items():
                for y in range(m):
                    n2 = tuple(n[i] + (i == y) for i in range(m))
                    term = kron(M, F[y])
                    E2[n2] = term if n2 not in E2 else madd(E2[n2], term)
            E = E2
        phys = {n: tr_prod(M, G) for n, M in E.items()}
        # formula side: mixture of multinomials with q_y(P_j) = tr(F_y sigma_j)
        ok = True
        total = ZERO
        for n in E:
            val = Fr(0)
            for P_A, w in zip(sig, wts):
                qs = [tr_prod(F[y], P_A) for y in range(m)]
                assert all(q.b == 0 for q in qs)
                term = Fr(multinomial(n)) * w
                for y in range(m):
                    term *= qs[y].a ** n[y]
                val += term
            ok &= (phys[n] == Q(val))
            total = total + phys[n]
        out(f"    N={N} (Alice's halves, {2 ** N}-dim): {len(E)} count vectors; physics == mixture of "
            f"multinomials exactly: {ok}; total probability == 1: {total == Q(1)}")
        if N <= Nmax_pairs:
            # whole pairs: Gamma_N[mu] on (C^4)^(x)N and count operators with K (x) I_B
            Fh = [kron(f, eye(2)) for f in F]
            Gp = None
            for P, w in zip(projs, wts):
                T = P
                for _ in range(N - 1):
                    T = kron(T, P)
                T = mscale(Q(w), T)
                Gp = T if Gp is None else madd(Gp, T)
            okp = True
            for xs in product(range(m), repeat=N):
                Ex = Fh[xs[0]]
                for x in xs[1:]:
                    Ex = kron(Ex, Fh[x])
                pr = tr_prod(Ex, Gp)
                n = counts_of(xs, m)
                okp &= (Q(Fr(multinomial(n))) * pr == phys[n])
            out(f"    N={N} (whole pairs, {4 ** N}-dim, every record): multinomial(n) * Pr(record) == "
                f"Pr(counts n) exactly: {okp}")


# ------------------------------------------------------------------ (D) float, N = 3
def part_D(seed=4242, N=3):
    rng = np.random.default_rng(seed)
    k = 3
    zs = [v / np.linalg.norm(v) for v in (rng.normal(size=(k, 4)) + 1j * rng.normal(size=(k, 4)))]
    ws = rng.dirichlet(np.ones(k))
    K = random_instrument(rng, 2)
    Kh = [np.kron(Kx, I2) for Kx in K]

    def tensor(ms):
        o = ms[0]
        for mm in ms[1:]:
            o = np.kron(o, mm)
        return o
    Gam = sum(w * tensor([np.outer(z, z.conj())] * N) for z, w in zip(zs, ws))
    worst = 0.0
    for kmeas in range(1, N + 1):
        for xs in product(range(2), repeat=kmeas):
            Op = tensor([Kh[x] for x in xs] + [np.eye(4)] * (N - kmeas))
            post = Op @ Gam @ Op.conj().T
            pr = np.trace(post).real
            post /= pr
            # posterior formula of Statement 4(b)
            wpost = []
            terms = []
            for z, w in zip(zs, ws):
                ys = [Kh[x] @ z for x in xs]
                wn = np.prod([np.linalg.norm(y) ** 2 for y in ys])
                wpost.append(w * wn)
                terms.append(tensor([np.outer(y, y.conj()) / np.linalg.norm(y) ** 2 for y in ys]
                                    + [np.outer(z, z.conj())] * (N - kmeas)))
            Zn = sum(wpost)
            formula = sum(wp / Zn * t for wp, t in zip(wpost, terms))
            worst = max(worst, np.abs(post - formula).max(), abs(pr - Zn))
    out(f"(D) Statement 4(b), N={N}, whole pairs (64-dim), seed={seed}, law of 3 random rays, "
        f"random 2-outcome map, every k=1..{N} and every record: max entry error = {worst:.3e}")


# ------------------------------------------------------------------ (E) float, N = 2
def part_E(seed=99, N=2):
    rng = np.random.default_rng(seed)
    from levels import sym_isometry
    S = sym_isometry(4, N)  # 16 x 10
    nrays = 120
    zs = [v / np.linalg.norm(v) for v in (rng.normal(size=(nrays, 4)) + 1j * rng.normal(size=(nrays, 4)))]
    cond = [S.conj().T @ np.kron(np.outer(z, z.conj()), np.outer(z, z.conj())) @ S for z in zs]
    A = np.array([c.ravel() for c in cond]).T  # 100 x 120
    _, sv, Vh = np.linalg.svd(A)
    c = Vh[-1].conj()  # a null vector: sum_j c_j P_j^(x)2 = 0
    rel = np.linalg.norm(A @ c)

    def defect(Kh):
        img = []
        for z in zs:
            y = Kh @ z
            q = np.linalg.norm(y) ** 2
            Phi = np.outer(y, y.conj()) / q
            img.append(S.conj().T @ (q * np.kron(Phi, Phi)) @ S)
        return np.linalg.norm(sum(cj * im for cj, im in zip(c, img)))
    th = 0.7
    U = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]], dtype=complex)
    d_unit = defect(np.kron(np.sqrt(0.3) * U, I2))
    d_diag = defect(np.kron(np.diag([0.9, 0.4]).astype(complex), I2))
    out(f"(E) Statement 5, N=2, A=B=C^2, seed={seed}: {nrays} condensates, null combination with "
        f"|sum c_j P_j^(x)2| = {rel:.2e} (|c| = 1)")
    out(f"    image under the one-particle rule: K = sqrt(0.3) U (x) I: {d_unit:.2e};  "
        f"K = diag(0.9, 0.4) (x) I: {d_diag:.3e}")


# ------------------------------------------------------------------ (F) Statement 5 on a support V
E00, E11 = np.eye(4, dtype=complex)[0], np.eye(4, dtype=complex)[3]


def npow(v, N):
    o = v
    for _ in range(N - 1):
        o = np.kron(o, v)
    return o


def relation_defect(kh, zs, N):
    """zs: unit vectors of C^4. Largest norm of sum_j c_j L(P_j^N) over unit c with sum_j c_j P_j^N = 0,
    relative to the norm of the images; also the dimension of the span of the condensates."""
    cond = np.array([np.outer(npow(z, N), npow(z, N).conj()).ravel() for z in zs]).T
    img = []
    for z in zs:
        y = kh @ z
        q = np.linalg.norm(y) ** 2
        v = npow(y / np.sqrt(q), N)
        img.append(q * np.outer(v, v.conj()).ravel())
    img = np.array(img).T
    _, sv, Vh = np.linalg.svd(cond, full_matrices=True)
    rank = int((sv > 1e-10 * sv[0]).sum())
    null = Vh[rank:].conj().T
    return np.linalg.norm(img @ null, 2) / np.linalg.norm(img, 2), rank


def part_F(seed=515):
    rng = np.random.default_rng(seed)
    plus = np.array([[1, 1], [1, 1]], dtype=complex) / 2
    th = 0.7
    U = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]], dtype=complex)
    H = np.array([[1, 1], [1, -1]], dtype=complex) / np.sqrt(2)
    filters = [("sqrt(0.3) unitary (coin toss)", np.sqrt(0.3) * U), ("|0><0| (measure Z)", np.diag([1.0, 0]) + 0j),
               ("|+><+| (measure X)", plus), ("diag(0.8,0.6) (weak)", np.diag([0.8, 0.6]) + 0j),
               ("H diag(0.8,0.6) H (weak, X basis)", H @ np.diag([0.8, 0.6]) @ H),
               ("U diag(0.8,0.6) U^T (weak, tilted)", U @ np.diag([0.8, 0.6]) @ U.T)]
    out(f"(F) Statement 5, seed={seed}: largest relative image of a linear relation among condensates "
        f"(zero = the rule is linear)")
    out("    columns: k; diagonal of k^dag k; then N=2, N=3 on complex rays of V=span{|00>,|11>}; "
        "N=2, N=3 on its real rays; N=2 on all of A(x)B")
    n = 40
    cz = rng.normal(size=(n, 2)) + 1j * rng.normal(size=(n, 2))
    rz = rng.normal(size=(n, 2))
    onV = [[c[0] * E00 + c[1] * E11 for c in (zz / np.linalg.norm(zz, axis=1)[:, None])] for zz in (cz, rz)]
    full = rng.normal(size=(120, 4)) + 1j * rng.normal(size=(120, 4))
    full = list(full / np.linalg.norm(full, axis=1)[:, None])
    for name, k in filters:
        kh = np.kron(k, I2)
        ds = [relation_defect(kh, zs, N) for zs in onV for N in (2, 3)] + [relation_defect(kh, full, 2)]
        assert [r for _, r in ds] == [9, 16, 5, 7, 100]     # (N+1)^2 complex, 2N+1 real, 10^2 on A(x)B
        f = np.diag(k.conj().T @ k).real
        out(f"    {name:36s} ({f[0]:.2f}, {f[1]:.2f})  " + "  ".join(f"{d:.1e}" for d, _ in ds))


# ------------------------------------------------------------------ (G) the circle
def part_G(seed=616, trials=2000):
    rng = np.random.default_rng(seed)
    e = dict(q=0.0, angle=0.0, p=0.0, mean=0.0, ef=0.0, conc=0.0, post=0.0)
    slack = np.inf

    def F(s):
        return h2((1 + np.sqrt(max(0.0, 1 - s * s))) / 2)

    def bloch(r):                       # z + i x of a 4x4 matrix supported on span{|00>,|11>}
        assert abs(np.trace(r) - r[0, 0] - r[3, 3]) < 1e-12
        return complex(((r[0, 0] - r[3, 3]) / np.trace(r)).real, (2 * r[0, 3] / np.trace(r)).real)
    for _ in range(trials):
        vt = rng.uniform(0, np.pi / 2)
        a = np.cos(2 * vt)
        r = np.sqrt(1 - a * a)
        K = {1: np.kron(np.diag([np.cos(vt), np.sin(vt)]), np.eye(2)),
             -1: np.kron(np.diag([np.sin(vt), np.cos(vt)]), np.eye(2))}
        k = int(rng.integers(1, 5))
        th, w = rng.uniform(0, 2 * np.pi, k), rng.dirichlet(np.ones(k))
        zs = [(np.cos(t / 2) * E00 + np.sin(t / 2) * E11).real for t in th]
        rho = sum(wi * np.outer(z, z) for wi, z in zip(w, zs))
        m = bloch(rho)
        z, x = m.real, m.imag
        tot = conc = 0.0
        for s in (1, -1):
            for t, v in zip(th, zs):
                y = K[s] @ v
                q = y @ y
                e["q"] = max(e["q"], abs(q - (1 + s * a * np.cos(t)) / 2))
                if q > 1e-6:
                    e["angle"] = max(e["angle"], abs(bloch(np.outer(y, y)) - (np.cos(t) + s * a + 1j * r * np.sin(t))
                                                     / (1 + s * a * np.cos(t))))
            rx = K[s] @ rho @ K[s]
            p = np.trace(rx)
            e["p"] = max(e["p"], abs(p - (1 + s * a * z) / 2))
            if p < 1e-6:
                continue
            ms = (z + s * a + 1j * r * x) / (1 + s * a * z)
            e["mean"] = max(e["mean"], abs(bloch(rx) - ms))
            e["ef"] = max(e["ef"], abs(formation(rx / p) - F(abs(ms.imag))))
            tot += p * F(abs(ms.imag))
            conc += p * abs(ms.imag)
        slack = min(slack, F(abs(x)) - tot)
        e["conc"] = max(e["conc"], abs(conc - r * abs(x)))
        rec = rng.choice([1, -1], size=4)
        np_ = int((rec == 1).sum())
        phys = np.array([np.prod([v @ K[s] @ K[s] @ v for s in rec]) for v in zs])
        form = (1 + a * np.cos(th)) ** np_ * (1 - a * np.cos(th)) ** (4 - np_) / 16
        e["post"] = max(e["post"], np.abs(phys - form).max())
    out(f"(G) the circle, seed={seed}, {trials} random real laws of 1..4 angles and filter angles: largest errors")
    out("    " + ", ".join(f"{k}: {v:.1e}" for k, v in e.items()))
    out(f"    least F(|x|) - sum p F(|x_pm|) = {slack:+.1e}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--write", action="store_true", help="also write runs/bo-locc/check.txt")
    args = ap.parse_args()
    t0 = time.time()
    out("# check_bo-locc.py: node bo-locc, smallest cases")
    out(f"# command: bin/light -- .venv/bin/python -B test/bo-locc/check_bo-locc.py --write ; commit {commit()}")
    out(f"# numerical parts use float64, tolerance {TOL:g} for counting violations; part (C) is exact")
    for part in (part_A, part_B, part_C, part_D, part_E, part_F, part_G):
        part()
    out(f"# runtime {time.time() - t0:.1f} s")
    if args.write:
        os.makedirs("runs/bo-locc", exist_ok=True)
        with open("runs/bo-locc/check.txt", "w") as fh:
            fh.write("\n".join(OUT) + "\n")
