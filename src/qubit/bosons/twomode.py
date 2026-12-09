"""N bosons in two modes: Dicke-basis operators, marginals, levels and last-particle rounding.

Question: for a sphere cost of degree k <= N with its unique representative K_k, what is the
least energy of N bosons at a prescribed one-body Bloch vector (the level), and what does
last-particle rounding of a level state give?

Library module of node qb-bosons; no command of its own. It is used by
src/qubit/bosons/levels.py, src/qubit/bosons/rounding.py and test/qubit/bosons/.

Conventions (dictionary, "The qubit"): Dicke vector |N-j, j>, j = number of bosons in mode 1,
ordered j = 0..N; spinor psi(n) = (cos(t/2), e^{i p} sin(t/2)); P(n) = (I + n.sigma)/2.
Domain: N a positive integer; Bloch vectors in the closed unit ball; operators Hermitian.
Everything else is refused with ValueError.
"""
from itertools import product
from math import comb, sqrt

import cvxpy as cp
import numpy as np


PAULI = {
    "i": np.eye(2, dtype=complex),
    "x": np.array([[0, 1], [1, 0]], dtype=complex),
    "y": np.array([[0, -1j], [1j, 0]], dtype=complex),
    "z": np.diag([1, -1]).astype(complex),
}


def check_count(n, least=1, name="N"):
    if isinstance(n, bool) or not isinstance(n, (int, np.integer)) or n < least:
        raise ValueError(f"{name} must be an integer at least {least}")
    return int(n)


def check_bloch(r):
    r = np.asarray(r, dtype=float)
    if r.shape != (3,) or not np.all(np.isfinite(r)):
        raise ValueError("a Bloch vector has three finite real components")
    if np.linalg.norm(r) > 1 + 1e-12:
        raise ValueError("a Bloch vector lies in the closed unit ball")
    return r


def check_hermitian(a, size=None, name="operator"):
    a = np.asarray(a, dtype=complex)
    if a.ndim != 2 or a.shape[0] != a.shape[1] or (size is not None and a.shape[0] != size):
        raise ValueError(f"{name} must be a square matrix of the right size")
    if not np.allclose(a, a.conj().T, atol=1e-12):
        raise ValueError(f"{name} must be Hermitian")
    return a


def spinor(n):
    """Unit spinor of the Bloch direction n (any nonzero 3-vector is normalised)."""
    n = np.asarray(n, dtype=float)
    if n.shape != (3,) or np.linalg.norm(n) == 0:
        raise ValueError("a direction is a nonzero 3-vector")
    x, y, z = n / np.linalg.norm(n)
    if z > -1 + 1e-15:
        c = np.sqrt((1 + z) / 2)
        return np.array([c, (x + 1j * y) / (2 * c)])
    return np.array([0, 1], dtype=complex)


def projector(n):
    x, y, z = np.asarray(n, dtype=float)
    return (PAULI["i"] + x * PAULI["x"] + y * PAULI["y"] + z * PAULI["z"]) / 2


def condensate(n, count):
    """Dicke amplitudes of |n; N> = psi(n)^{(x)N}."""
    count = check_count(count)
    a, b = spinor(n)
    return np.array([np.sqrt(comb(count, j)) * a ** (count - j) * b ** j for j in range(count + 1)])


def second_quantise(w, count):
    """dGamma(W) on Sym^N C^2 in the Dicke basis, for a 2x2 matrix W."""
    count = check_count(count)
    w = np.asarray(w, dtype=complex)
    if w.shape != (2, 2):
        raise ValueError("W must be 2x2")
    out = np.zeros((count + 1, count + 1), dtype=complex)
    for j in range(count + 1):
        out[j, j] = (count - j) * w[0, 0] + j * w[1, 1]
        if j < count:  # one boson moves from mode 0 to mode 1
            amp = np.sqrt((count - j) * (j + 1))
            out[j + 1, j] = w[1, 0] * amp
            out[j, j + 1] = w[0, 1] * amp
    return out


def collective(count):
    """dGamma(X), dGamma(Y), dGamma(Z)."""
    return [second_quantise(PAULI[a], count) for a in "xyz"]


def bloch_of(state):
    """One-body Bloch vector Tr(Gamma dGamma(sigma))/N of a state on Sym^N."""
    state = np.asarray(state, dtype=complex)
    count = len(state) - 1
    check_count(count)
    return np.array([np.real(np.trace(state @ op)) / count for op in collective(count)])


def marginal(state, k):
    """k-particle marginal of a state (or any matrix) on Sym^N, in the Dicke basis of Sym^k.

    Between kept words with p and q ones the discarded words with t ones contribute
    binom(N-k, t) Gamma_{p+t,q+t} / sqrt(binom(N,p+t) binom(N,q+t)).
    """
    state = np.asarray(state, dtype=complex)
    count = len(state) - 1
    check_count(count)
    k = check_count(k, name="k")
    if k > count:
        raise ValueError("k may not exceed N")
    out = np.zeros((k + 1, k + 1), dtype=complex)
    for p in range(k + 1):
        for q in range(k + 1):
            total = 0
            for t in range(count - k + 1):
                total += comb(count - k, t) * state[p + t, q + t] / np.sqrt(
                    comb(count, p + t) * comb(count, q + t))
            out[p, q] = sqrt(comb(k, p) * comb(k, q)) * total
    return out


def hamiltonian(kk, count):
    """H_N: the average of K_k over k-sets of particles; the adjoint of `marginal`."""
    kk = check_hermitian(kk, name="K_k")
    k = len(kk) - 1
    check_count(k, name="k")
    count = check_count(count)
    if count < k:
        raise ValueError("N must be at least the degree k")
    out = np.zeros((count + 1, count + 1), dtype=complex)
    for p in range(k + 1):
        for q in range(k + 1):
            for t in range(count - k + 1):
                out[p + t, q + t] += (sqrt(comb(k, p) * comb(k, q)) * comb(count - k, t)
                                      / sqrt(comb(count, p + t) * comb(count, q + t))) * kk[p, q]
    return out


def dicke_isometry(k):
    """Columns: the Dicke vectors of Sym^k inside (C^2)^{(x)k} (small k only)."""
    k = check_count(k, name="k")
    if k > 12:
        raise ValueError("the labelled tensor space is built only for k <= 12")
    out = np.zeros((2 ** k, k + 1))
    for index, word in enumerate(product((0, 1), repeat=k)):
        j = sum(word)
        out[index, j] = 1 / np.sqrt(comb(k, j))
    return out


def symmetric_operator(labels, coefficients=None):
    """Restrict sum_c coefficient * (sigma_{l1} (x) ... (x) sigma_{lk}) to Sym^k (Dicke basis).

    `labels` is a list of strings over 'ixyz' of one common length k.
    """
    if not labels or len({len(s) for s in labels}) != 1 or any(set(s) - set("ixyz") for s in labels):
        raise ValueError("labels: nonempty strings over 'ixyz' of one length")
    coefficients = [1] * len(labels) if coefficients is None else coefficients
    k = len(labels[0])
    full = np.zeros((2 ** k, 2 ** k), dtype=complex)
    for s, c in zip(labels, coefficients):
        term = np.array([[1]], dtype=complex)
        for a in s:
            term = np.kron(term, PAULI[a])
        full += c * term
    v = dicke_isometry(k)
    return v.T @ full @ v


def symbol(op, n):
    """s_N(K)(n) = <n;N|K|n;N>."""
    op = np.asarray(op, dtype=complex)
    vec = condensate(n, len(op) - 1)
    return float(np.real(vec.conj() @ op @ vec))


# The costs of the node. Each: degree, representative on Sym^k, symbol, and the sphere roof.

def _roof_sq(r):
    return r[2] ** 2


def _roof_perp(r):
    return r[0] ** 2 + r[1] ** 2


def _roof_cube(r):
    """Roof of n_z^3: (3 r_z - 1)/4 on the solid cone spanned by the south pole and the circle
    at height 1/2 (n_z^3 - (3 n_z - 1)/4 = (n_z + 1)(2 n_z - 1)^2/4 >= 0), and r_z^3 on the axis
    above height 1/2 (tangent line, contact on the circle at that height). Elsewhere refused."""
    z, rho = r[2], np.hypot(r[0], r[1])
    if z <= 0.5 and rho <= (1 + z) / np.sqrt(3) + 1e-15:
        return (3 * z - 1) / 4
    if z > 0.5 and rho <= 1e-12:
        return z ** 3
    raise ValueError("the roof of n_z^3 is coded on the cone over the circle at height 1/2 "
                     "and on the axis only")


COSTS = {
    "sq": dict(k=2, labels=["zz"], f=lambda n: n[2] ** 2, roof=_roof_sq,
               text="n_z^2 with K_2 = Z(x)Z (bo-gap)"),
    "perp": dict(k=2, labels=["xx", "yy"], f=lambda n: n[0] ** 2 + n[1] ** 2, roof=_roof_perp,
                 text="n_x^2 + n_y^2 with K_2 = X(x)X + Y(x)Y = I - Z(x)Z on Sym^2"),
    "cube": dict(k=3, labels=["zzz"], f=lambda n: n[2] ** 3, roof=_roof_cube,
                 text="n_z^3 with K_3 = Z(x)Z(x)Z"),
}


def cost_operator(name):
    if name not in COSTS:
        raise ValueError(f"unknown cost {name!r}")
    return symmetric_operator(COSTS[name]["labels"])


def roof(name, r):
    return float(COSTS[name]["roof"](check_bloch(r)))


# Levels.

def level_sdp(h, r, eps=1e-10):
    """Least Tr(H Gamma) over states on Sym^N with one-body Bloch vector r (Clarabel)."""
    h = check_hermitian(h, name="H_N")
    r = check_bloch(r)
    count = len(h) - 1
    check_count(count)
    ops = collective(count)
    gamma = cp.Variable((count + 1, count + 1), hermitian=True)
    constraints = [gamma >> 0, cp.real(cp.trace(gamma)) == 1]
    constraints += [cp.real(cp.trace(op @ gamma)) == count * r[a] for a, op in enumerate(ops)]
    problem = cp.Problem(cp.Minimize(cp.real(cp.trace(h @ gamma))), constraints)
    problem.solve(solver=cp.CLARABEL, tol_gap_abs=eps, tol_gap_rel=eps, tol_feas=eps)
    if problem.status not in ("optimal", "optimal_inaccurate"):
        raise RuntimeError(f"SDP status {problem.status}")
    return problem.value, gamma.value, problem.status


def dual_value(h, r, b):
    """b.r + lambda_low(H_N - sum_a b_a dGamma(sigma_a)/N): a lower bound on the level."""
    count = len(h) - 1
    ops = collective(count)
    g = h - sum(b[a] * ops[a] for a in range(3)) / count
    return float(np.dot(b, r) + np.linalg.eigvalsh(g)[0])


def level_dual(h, r, start=None, rounds=4):
    """Maximise the concave dual over the three field components (local polish only)."""
    from scipy.optimize import minimize
    h = check_hermitian(h, name="H_N")
    r = check_bloch(r)
    b = np.zeros(3) if start is None else np.asarray(start, dtype=float)
    best = (dual_value(h, r, b), b)
    for _ in range(rounds):
        res = minimize(lambda v: -dual_value(h, r, v), best[1], method="Nelder-Mead",
                       options=dict(xatol=1e-12, fatol=1e-15, maxiter=20000))
        val = dual_value(h, r, res.x)
        if val > best[0]:
            best = (val, res.x)
    return best


def chord_mixture(r, count):
    """A mixture of two condensates with one-body Bloch vector r (chord along z, or a point)."""
    r = check_bloch(r)
    rho2 = 1 - r[0] ** 2 - r[1] ** 2
    if rho2 <= 1e-15 or abs(np.linalg.norm(r) - 1) < 1e-14:
        n = r / np.linalg.norm(r) if np.linalg.norm(r) > 0 else np.array([0, 0, 1.0])
        v = condensate(n, count)
        return np.outer(v, v.conj())
    h = np.sqrt(rho2)
    up, down = np.array([r[0], r[1], h]), np.array([r[0], r[1], -h])
    p = (r[2] + h) / (2 * h)
    vu, vd = condensate(up, count), condensate(down, count)
    return p * np.outer(vu, vu.conj()) + (1 - p) * np.outer(vd, vd.conj())


def feasible_upper(h, r, gamma):
    """Turn an approximate optimiser into an exactly feasible state; return its energy.

    Clip the spectrum, renormalise, then admix the least weight lam of a two-condensate
    mixture that restores the mean exactly. Returns (energy, lam).
    """
    r = check_bloch(r)
    count = len(h) - 1
    vals, vecs = np.linalg.eigh((gamma + gamma.conj().T) / 2)
    vals = np.clip(vals, 0, None)
    g = (vecs * vals) @ vecs.conj().T
    g /= np.real(np.trace(g))
    r1 = bloch_of(g)
    lam_lo, lam_hi = 0.0, 1.0
    if np.linalg.norm(r - r1) > 0:
        for _ in range(200):
            lam = (lam_lo + lam_hi) / 2
            if np.linalg.norm((r - (1 - lam) * r1) / lam) <= 1:
                lam_hi = lam
            else:
                lam_lo = lam
    lam = lam_hi if np.linalg.norm(r - r1) > 0 else 0.0
    if lam == 0.0:
        state = g
    else:
        target = (r - (1 - lam) * r1) / lam
        target *= min(1.0, 1 / max(np.linalg.norm(target), 1e-300))
        state = (1 - lam) * g + lam * chord_mixture(target, count)
    err = np.linalg.norm(bloch_of(state) - r)
    if err > 1e-9:
        raise RuntimeError(f"mean not restored ({err:.2e})")
    return float(np.real(np.trace(h @ state))), lam, state


def level_bracket(h, r):
    """A numerical bracket lower <= L_N <= upper: dual value of a field, energy of a feasible state."""
    value, gamma, status = level_sdp(h, r)
    upper, lam, state = feasible_upper(h, r, gamma)
    lower, b = level_dual(h, r)
    return dict(lower=lower, upper=upper, sdp=float(value), status=status, admix=lam,
                field=[float(x) for x in b], state=state)


# Last-particle rounding (bo-lastparticle) on the qubit.

def sphere_rule(nu, nphi):
    """Gauss-Legendre in cos(theta) (nu nodes) times equally spaced phases (nphi); weights sum to 1."""
    u, wu = np.polynomial.legendre.leggauss(check_count(nu, name="nu"))
    phi = 2 * np.pi * np.arange(check_count(nphi, name="nphi")) / nphi
    uu, pp = np.meshgrid(u, phi, indexing="ij")
    weights = np.outer(wu / 2, np.full(nphi, 1 / nphi)).ravel()
    s = np.sqrt(np.clip(1 - uu.ravel() ** 2, 0, None))
    points = np.stack([s * np.cos(pp.ravel()), s * np.sin(pp.ravel()), uu.ravel()], axis=1)
    return points, weights


def kept_vector(psi, z):
    """v(z) = (I (x) <z;N-1|) Psi for Psi in Sym^N (Dicke amplitudes) and a spinor z."""
    psi = np.asarray(psi, dtype=complex)
    count = len(psi) - 1
    check_count(count)
    m = count - 1
    zc = np.conj(z)
    v = np.zeros(2, dtype=complex)
    for b in (0, 1):
        for t in range(m + 1):
            if t + b <= count:
                v[b] += comb(m, t) * zc[0] ** (m - t) * zc[1] ** t * psi[t + b] / np.sqrt(comb(count, t + b))
    return v


def rounding_law(state, nu=96, nphi=None, cutoff=1e-13, decomposition=None):
    """Atoms (Bloch vectors) and weights of the last-particle rounding law on a quadrature grid.

    The mixed input is split into pure summands (bo-lastparticle, first statement): by default
    its spectral decomposition, or the given list of (weight, unit vector) pairs, which must sum
    to the state. For a degenerate state the spectral split is not unique and the law depends
    on it. Returns (bloch_vectors, weights, spinors); the weights integrate the density N||v||^2.
    """
    state = check_hermitian(state, name="state")
    count = len(state) - 1
    check_count(count, least=2)
    nphi = 2 * (count + 4) + 8 if nphi is None else nphi
    points, weights = sphere_rule(nu, nphi)
    spinors = np.array([spinor(p) for p in points])
    if decomposition is None:
        vals, vecs = np.linalg.eigh(state)
        decomposition = list(zip(vals, vecs.T))
    else:
        total = sum(t * np.outer(v, np.conj(v)) for t, v in decomposition)
        if not np.allclose(total, state, atol=1e-12):
            raise ValueError("the decomposition does not sum to the state")
    out_n, out_w, out_s = [], [], []
    for t, psi in decomposition:
        if t < cutoff:
            continue
        for z, wz in zip(spinors, weights):
            v = kept_vector(psi, z)
            nv = np.vdot(v, v).real
            if nv < 1e-300:
                continue
            u = v / np.sqrt(nv)
            out_s.append(u)
            out_n.append([2 * np.real(np.conj(u[0]) * u[1]), 2 * np.imag(np.conj(u[0]) * u[1]),
                          abs(u[0]) ** 2 - abs(u[1]) ** 2])
            out_w.append(t * wz * count * nv)
    return np.array(out_n), np.array(out_w), np.array(out_s)


def lift_of_law(spinors, weights, k):
    """Gamma_k[mu] in the Dicke basis of Sym^k for a discrete law given by spinors."""
    k = check_count(k, name="k")
    out = np.zeros((k + 1, k + 1), dtype=complex)
    for u, w in zip(spinors, weights):
        vec = np.array([np.sqrt(comb(k, j)) * u[0] ** (k - j) * u[1] ** j for j in range(k + 1)])
        out += w * np.outer(vec, vec.conj())
    return out


def trace_norm(a):
    return float(np.sum(np.abs(np.linalg.eigvalsh((a + a.conj().T) / 2))))


def rounding_errors(state, ks, nu=96, nphi=None, decomposition=None):
    """e_k = ||Gamma^(k) - Gamma_k[mu]||_1 for the last-particle law, the law's mean error,
    its total mass, and the law itself."""
    n, w, s = rounding_law(state, nu=nu, nphi=nphi, decomposition=decomposition)
    mean_err = float(np.linalg.norm(w @ n - bloch_of(state)))
    errors = {k: trace_norm(marginal(state, k) - lift_of_law(s, w, k)) for k in ks}
    return errors, mean_err, float(w.sum()), (n, w, s)


def bounds_r2(count, k):
    """The accepted bounds on e_k at r = 2 (bo-lastparticle and its accepted sharpening)."""
    theta = 1 / (count + 1)
    m = count - 1
    fixed = min(2, 2 * k * (k - 1) * theta + 8 * k * (k - 1) / m) if k < count else None
    growing = 4 * (k - 1) / m + 2 * np.sqrt((k - 1) * theta)
    sharp = min(2, (2 + np.sqrt(2)) * k / count)
    return dict(fixed=fixed, growing=float(growing), sharp=float(sharp))


# Exact levels on the axis, for Hamiltonians that are functions of dGamma(Z).

def axis_level_exact(name, count, rz):
    """Exact rational level at the target (0, 0, rz) when H_N is diagonal in the Dicke basis.

    Rotation about z commutes with H_N, so averaging over it keeps energy and target and kills
    every coherence; the level is the lower convex envelope of the points (s_j, E_j),
    s_j = 1 - 2j/N, evaluated at rz. Exact in rationals for the three costs of COSTS.
    """
    from fractions import Fraction as Q
    count = check_count(count)
    if name not in COSTS or count < COSTS[name]["k"]:
        raise ValueError("unknown cost or N below its degree")
    rz = Q(rz)
    if abs(rz) > 1:
        raise ValueError("|r_z| <= 1")
    n = count
    pts = []
    for j in range(n + 1):
        m = Q(n - 2 * j)  # eigenvalue of dGamma(Z)
        if name == "sq":
            e = (m * m - n) / (n * (n - 1))
        elif name == "perp":
            e = 1 - (m * m - n) / (n * (n - 1))
        else:
            e = (m ** 3 - (3 * n - 2) * m) / (n * (n - 1) * (n - 2))
        pts.append((m / n, e))
    pts.sort()
    best = None
    for a in range(len(pts)):
        for b in range(a, len(pts)):
            (sa, ea), (sb, eb) = pts[a], pts[b]
            if sa <= rz <= sb:
                val = ea if sa == sb else ea + (eb - ea) * (rz - sa) / (sb - sa)
                best = val if best is None or val < best else best
    return best


# Closest mixture of condensates at k = 2 or 3 with the same mean (exact test of qb-moments).

def partial_transpose_first(x):
    """Gamma^{T_[1]} of an operator on Sym^k (Dicke basis), as a 2^k x 2^k matrix (k <= 6)."""
    x = np.asarray(x, dtype=complex)
    k = len(x) - 1
    v = dicke_isometry(k)
    full = (v @ x @ v.T).reshape(2, 2 ** (k - 1), 2, 2 ** (k - 1))
    return full.transpose(2, 1, 0, 3).reshape(2 ** k, 2 ** k)


def closest_mixture_distance(target, eps=1e-9):
    """min ||target - Gamma_k[mu]||_1 over laws mu with the same one-body mean, k = 2 or 3.

    At k <= 3 the lifts Gamma_k[mu] are exactly the states X on Sym^k with X^{T_[1]} >= 0
    (qb-moments, Statements 1-2), so this is one semidefinite programme.
    """
    target = check_hermitian(target, name="target")
    k = len(target) - 1
    if k not in (2, 3):
        raise ValueError("k must be 2 or 3")
    r = bloch_of(target)
    v = dicke_isometry(k)
    x = cp.Variable((k + 1, k + 1), hermitian=True)
    p = cp.Variable((k + 1, k + 1), hermitian=True)
    q = cp.Variable((k + 1, k + 1), hermitian=True)
    full = v @ x @ v.T
    blocks = [[full[2 ** (k - 1) * a:2 ** (k - 1) * (a + 1), 2 ** (k - 1) * b:2 ** (k - 1) * (b + 1)]
               for b in range(2)] for a in range(2)]
    pt = cp.bmat([[blocks[0][0], blocks[1][0]], [blocks[0][1], blocks[1][1]]])
    ops = collective(k)
    cons = [x >> 0, cp.real(cp.trace(x)) == 1, p >> 0, q >> 0, target - x == p - q,
            (pt + pt.H) / 2 >> 0]
    cons += [cp.real(cp.trace(op @ x)) == k * r[a] for a, op in enumerate(ops)]
    prob = cp.Problem(cp.Minimize(cp.real(cp.trace(p) + cp.trace(q))), cons)
    prob.solve(solver=cp.CLARABEL, tol_gap_abs=eps, tol_gap_rel=eps, tol_feas=eps)
    return float(prob.value), prob.status
