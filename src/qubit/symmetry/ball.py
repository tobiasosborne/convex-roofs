"""Pushes of the Bloch ball and roofs of qubit costs (nodes qb-setup, qb-symmetry).

Conventions (dictionary.tex, "The qubit"): rho = (I + r.sigma)/2 with sigma = (X, Y, Z);
psi(n) = cos(t/2)|0> + e^{i p} sin(t/2)|1>; the chart zeta = psi_1/psi_0 = (n_x + i n_y)/(1 + n_z).
A push by an invertible complex 2x2 matrix A is K_A(rho) = A rho A^dag / t_A(rho),
t_A(rho) = Tr(A^dag A rho).

Domain: Bloch vectors with |r| <= 1 (to 1e-9), unit vectors on the sphere (to 1e-9),
invertible A (condition number below 1e12). Anything else raises ValueError.
"""
import numpy as np
from scipy.optimize import linprog

I2 = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)
PAULI = (X, Y, Z)
TOL = 1e-9


# ---------------------------------------------------------------- domain checks
def check_matrix(A):
    A = np.asarray(A, dtype=complex)
    if A.shape != (2, 2):
        raise ValueError("a push needs a 2x2 matrix")
    if not np.all(np.isfinite(A)) or np.linalg.cond(A) > 1e12:
        raise ValueError("a push needs an invertible matrix")
    return A


def check_ball(r):
    r = np.asarray(r, dtype=float)
    if r.shape[-1] != 3:
        raise ValueError("a Bloch vector has three coordinates")
    if np.any(np.linalg.norm(r, axis=-1) > 1 + TOL):
        raise ValueError("Bloch vector outside the closed ball")
    return r


def check_sphere(n):
    n = check_ball(n)
    if np.any(np.abs(np.linalg.norm(n, axis=-1) - 1) > TOL):
        raise ValueError("a pure state needs a unit Bloch vector")
    return n


# ---------------------------------------------------------------- states and vectors
def state(r):
    """Density matrix (or unnormalised (I + r.sigma)/2) of a Bloch vector."""
    r = check_ball(r)
    return 0.5 * (I2 + r[0] * X + r[1] * Y + r[2] * Z)


def bloch(rho):
    """Bloch vector of a positive 2x2 matrix after normalising its trace."""
    rho = np.asarray(rho, dtype=complex)
    t = np.trace(rho).real
    return np.array([np.trace(rho @ P).real for P in PAULI]) / t


def vector(n):
    """Unit vector psi(n) on the ray of the unit Bloch vector n."""
    n = check_sphere(n)
    theta = np.arccos(np.clip(n[2], -1, 1))
    phi = np.arctan2(n[1], n[0])
    return np.array([np.cos(theta / 2), np.exp(1j * phi) * np.sin(theta / 2)])


def ray_bloch(psi):
    psi = np.asarray(psi, dtype=complex)
    return bloch(np.outer(psi, psi.conj()))


def chart(n):
    """zeta = psi_1/psi_0 = (n_x + i n_y)/(1 + n_z); infinity at the south pole."""
    n = check_sphere(n)
    if 1 + n[2] < 1e-14:
        return np.inf
    return (n[0] + 1j * n[1]) / (1 + n[2])


def mobius(A, zeta):
    """The push of A in the chart: zeta -> (c + d zeta)/(a + b zeta)."""
    (a, b), (c, d) = check_matrix(A)
    if zeta == np.inf:
        return d / b if b != 0 else np.inf
    den = a + b * zeta
    return np.inf if den == 0 else (c + d * zeta) / den


# ---------------------------------------------------------------- the push
def trace_factor(A, r):
    """t_A(r) = Tr(A^dag A rho(r)), affine in r and positive on the closed ball."""
    A = check_matrix(A)
    return np.trace(A.conj().T @ A @ state(r)).real


def push(A, r):
    """K_A(r): the Bloch vector of A rho A^dag / t_A."""
    A = check_matrix(A)
    return bloch(A @ state(r) @ A.conj().T)


def boost(r):
    """The positive square root of rho(r): it sends the centre to r."""
    r = check_ball(r)
    if np.linalg.norm(r) > 1 - 1e-12:
        raise ValueError("the boost needs an interior point")
    w, V = np.linalg.eigh(state(r))
    return V @ np.diag(np.sqrt(w)) @ V.conj().T


def to_poles(n1, n2):
    """A matrix whose push sends n1 to the north pole (|0>) and n2 to the south pole (|1>)."""
    n1, n2 = check_sphere(n1), check_sphere(n2)
    if np.linalg.norm(n1 - n2) < 1e-9:
        raise ValueError("the two points must be distinct")
    return np.linalg.inv(np.column_stack([vector(n1), vector(n2)]))


def hyperbolic_cosh(r, s):
    """cosh of the invariant distance between two interior points."""
    r, s = check_ball(r), check_ball(s)
    return (1 - r @ s) / np.sqrt((1 - r @ r) * (1 - s @ s))


# ---------------------------------------------------------------- costs and roofs
def quadratic_cost(a, b, Q):
    Q = 0.5 * (np.asarray(Q, float) + np.asarray(Q, float).T)
    b = np.asarray(b, float)
    return lambda n: a + n @ b + np.einsum("...i,ij,...j->...", n, Q, n)


def quadratic_roof(a, b, Q, r):
    """rb-beyond Statement 1: a + b.r + r^T Q r + (1 - |r|^2) lambda_min(Q), with an attaining law."""
    r = check_ball(r)
    Q = 0.5 * (np.asarray(Q, float) + np.asarray(Q, float).T)
    w, V = np.linalg.eigh(Q)
    value = a + np.asarray(b) @ r + r @ Q @ r + (1 - r @ r) * w[0]
    v = V[:, 0]
    delta = max(1 - r @ r, 0.0)
    if delta < 1e-15:
        return value, np.array([r / np.linalg.norm(r)]), np.array([1.0])
    rv = r @ v
    tp, tm = -rv + np.sqrt(rv**2 + delta), -rv - np.sqrt(rv**2 + delta)
    pts = np.array([r + tm * v, r + tp * v])
    pts /= np.linalg.norm(pts, axis=1, keepdims=True)
    wts = np.array([tp / (tp - tm), -tm / (tp - tm)])
    return value, pts, wts


def transformed_cost(A, f):
    """(A.f)(n) = t_A(n) f(K_A(n))."""
    A = check_matrix(A)

    def g(n):
        n = np.atleast_2d(n)
        out = np.array([trace_factor(A, m) * f(push(A, m)) for m in n])
        return out
    return g


def pull_back_law(A, pts, wts, s):
    """Move a law of mean s (for f) back to a law of mean K_{A^{-1}}(s) (for A.f)."""
    A = check_matrix(A)
    Ai = np.linalg.inv(A)
    new_pts = np.array([push(Ai, q) for q in pts])
    new_wts = np.array([w * trace_factor(Ai, q) for q, w in zip(pts, wts)]) / trace_factor(Ai, s)
    return new_pts, new_wts


def fibonacci_sphere(N):
    k = np.arange(N) + 0.5
    z = 1 - 2 * k / N
    phi = np.pi * (1 + 5 ** 0.5) * k
    rho = np.sqrt(1 - z * z)
    return np.column_stack([rho * np.cos(phi), rho * np.sin(phi), z])


def lp_roof(points, costs, r):
    """Least average cost of a law on the given sphere points with mean r (HiGHS)."""
    r = check_ball(r)
    points = check_sphere(points)
    m = len(points)
    A_eq = np.vstack([np.ones(m), points.T])
    b_eq = np.concatenate([[1.0], r])
    res = linprog(costs, A_eq=A_eq, b_eq=b_eq, bounds=(0, None), method="highs",
                  options={"primal_feasibility_tolerance": 1e-10, "dual_feasibility_tolerance": 1e-10})
    if res.status != 0:
        raise RuntimeError("linear programme failed: " + res.message)
    return res.fun, res.x


# ---------------------------------------------------------------- two qubits
YY = np.kron(Y, Y)


def pure_concurrence(psi):
    """|psi^T (Y x Y) psi| for a unit vector of two qubits (= 2|det Z|)."""
    psi = np.asarray(psi, dtype=complex)
    return abs(psi @ YY @ psi) / (np.vdot(psi, psi).real)


def wootters_concurrence(rho):
    """Wootters 1998, Eq. (10): max(0, l1 - l2 - l3 - l4), l_i square roots of eig(rho rho~)."""
    rho = np.asarray(rho, dtype=complex)
    rt = YY @ rho.conj() @ YY
    ev = np.sqrt(np.clip(np.sort(np.linalg.eigvals(rho @ rt).real)[::-1], 0, None))
    return max(0.0, ev[0] - ev[1] - ev[2] - ev[3])


def support_form(U):
    """The quadratic form q_V(alpha) = (U alpha)^T (Y x Y) (U alpha) of a support with isometry U (4x2)."""
    U = np.asarray(U, dtype=complex)
    return U.T @ YY @ U


def product_rays(U):
    """Logical vectors of the product rays of span(U) (two qubits): zeros of q_V."""
    S = support_form(U)
    if np.max(np.abs(S)) < 1e-12:
        raise ValueError("every ray of this support is a product")
    # q(alpha, beta) = S00 alpha^2 + 2 S01 alpha beta + S11 beta^2; two roots with multiplicity
    if abs(S[0, 0]) < 1e-14:
        other = np.array([-S[1, 1], 2 * S[0, 1]]) if abs(S[0, 1]) > 1e-14 else np.array([1.0, 0.0])
        roots = [np.array([1.0, 0.0], dtype=complex), other.astype(complex)]
    else:
        roots = [np.array([z, 1.0], dtype=complex) for z in np.roots([S[0, 0], 2 * S[0, 1], S[1, 1]])]
    return [v / np.linalg.norm(v) for v in roots]


def nonproduct_weight(psi, dA, dB):
    """1 - (largest Schmidt weight): zero exactly on product vectors."""
    Zm = np.asarray(psi, dtype=complex).reshape(dA, dB)
    s = np.linalg.svd(Zm, compute_uv=False)
    s = s / np.linalg.norm(s)
    return 1 - s[0] ** 2
