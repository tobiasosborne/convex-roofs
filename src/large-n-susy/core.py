"""Primitives for the supersymmetry exploration (explore/large-n/susy.md).

Question: what do one- and two-copy compressions T_K = (W^{(x)n})^dag (K (x) 1) W^{(x)n} of a
Haar isometry W : C^D -> C^k (x) C^m look like, and how small can the entanglement entropy be on
V = ran W, on V (x) conj(V) and on V (x) V?

This file is a library; the scripts that use it state their own questions and commands.
Conventions: entropies in bits; vectors of A (x) B are indexed (a, x) with a in A (size k), x in B
(size m), flattened row-major as a*m + x.  W has shape (k*m, D) and W_a = W[a*m:(a+1)*m, :].
A vector of V (x) conj(V) is the D x D matrix Phi with Psi = sum_ij Phi_ij w_i (x) conj(w_j);
its operator on A (x) B is X = W Phi W^dag.  A vector of V (x) V is Psi = sum_ij Phi_ij w_i (x) w_j,
with X = W Phi W^T.  Alice holds (a, b) (first and second copy), Bob holds (x, y).
"""
import math

import numpy as np
from scipy.optimize import minimize

LN2 = math.log(2)


def check_dims(k, m, D):
    if not (isinstance(k, (int, np.integer)) and isinstance(m, (int, np.integer))
            and isinstance(D, (int, np.integer))):
        raise ValueError('k, m, D must be integers')
    if k < 2 or m < 1 or D < 1 or D > k * m:
        raise ValueError('need k >= 2, m >= 1, 1 <= D <= k*m')


def haar_isometry(k, m, D, rng):
    """First D columns of a Haar unitary on C^{km} (Gaussian QR with phase fix)."""
    check_dims(k, m, D)
    g = (rng.standard_normal((k * m, D)) + 1j * rng.standard_normal((k * m, D))) / math.sqrt(2)
    q, r = np.linalg.qr(g)
    ph = np.diag(r) / np.abs(np.diag(r))
    return q * ph[None, :]


def blocks(W, k):
    """W_a = (<a| (x) 1) W, shape (k, m, D)."""
    km, D = W.shape
    if km % k:
        raise ValueError('rows of W must be a multiple of k')
    return W.reshape(k, km // k, D)


def tmats(W, k):
    """T_ac = W_a^dag W_c = W^dag (E_ac (x) 1) W, shape (k, k, D, D)."""
    Wb = blocks(W, k)
    return np.einsum('axi,cxj->acij', Wb.conj(), Wb)


def entropy_bits(p):
    p = np.asarray(p, dtype=float)
    p = p[p > 1e-300]
    return float(-(p * np.log2(p)).sum())


def vn_entropy(sigma):
    return entropy_bits(np.linalg.eigvalsh(sigma))


def L_k(p, k):
    """L_k(p) = h_2(p) + (1-p) log2(k-1): entropy of (p, (1-p)/(k-1), ...)."""
    p = float(p)
    if not 0 <= p <= 1:
        raise ValueError('p must lie in [0,1]')
    h = entropy_bits([p, 1 - p])
    return h + (1 - p) * math.log2(k - 1) if k > 1 else 0.0


def bcn_edge(k, t):
    """Largest limiting Alice eigenvalue a(k,t) on a Haar support (BCN Thm 5.2 via x_+)."""
    if not (0 < t < 1):
        raise ValueError('t must lie in (0,1)')
    u = 1.0 / k
    if t + u >= 1:
        return 1.0
    return (math.sqrt(t * (1 - u)) + math.sqrt(u * (1 - t))) ** 2


def bcn_min_entropy(k, t):
    """Limit of the one-copy minimum entropy on a Haar support: L_k(a(k,t))."""
    return L_k(bcn_edge(k, t), k)


def bell_output_entropy(k, t):
    """Limit of the Alice entropy of the Bell vector of V (x) conj(V) (BCN Thm 6.2)."""
    big = t + (1 - t) / k ** 2
    return entropy_bits([big] + [(1 - t) / k ** 2] * (k * k - 1))


# ---------------------------------------------------------------------------------------------
# Linear maps from a parameter vector to Alice-by-Bob matrices, with adjoints
# ---------------------------------------------------------------------------------------------

class OneCopy:
    """f in C^D -> M = (W f) reshaped to k x m."""

    def __init__(self, W, k):
        self.W, self.k = W, k
        self.m = W.shape[0] // k
        self.shape = (W.shape[1],)

    def fwd(self, f):
        return (self.W @ f).reshape(self.k, self.m)

    def adj(self, G):
        return self.W.conj().T @ G.reshape(-1)


class TwoCopy:
    """Phi (D x D) -> M[(a,b),(x,y)] = X[(a,x),(b,y)], X = W1 Phi W2^dag (conj=True) or W1 Phi W2^T.

    W1 = W2 = W gives V (x) conj(V) (conj=True) or V (x) V (conj=False); independent W1, W2 give
    the free proxies.
    """

    def __init__(self, W1, W2, k, conj=True):
        self.W1, self.W2, self.k, self.conj = W1, W2, k, conj
        self.m = W1.shape[0] // k
        self.R = W2.conj() if conj else W2      # X = W1 Phi R^T
        self.shape = (W1.shape[1], W2.shape[1])

    def fwd(self, Phi):
        k, m = self.k, self.m
        X = self.W1 @ Phi @ self.R.T
        return X.reshape(k, m, k, m).transpose(0, 2, 1, 3).reshape(k * k, m * m)

    def adj(self, G):
        k, m = self.k, self.m
        GX = G.reshape(k, k, m, m).transpose(0, 2, 1, 3).reshape(k * m, k * m)
        return self.W1.conj().T @ GX @ self.R.conj()


def entropy_and_grad(f, amap, proj=None):
    """S(Alice) of the normalised vector amap.fwd(P f) and its gradient in f (complex form G:
    dS = Re <G, df>).  proj: optional orthogonal projector (callable) applied to f."""
    g = proj(f) if proj is not None else f
    M = amap.fwd(g)
    n = float(np.vdot(g, g).real)
    sig = (M @ M.conj().T) / n
    lam, U = np.linalg.eigh(sig)
    lam = np.clip(lam, 1e-300, None)
    S = float(-(lam * np.log2(lam)).sum())
    Lm = -(U * (np.log2(lam) + 1 / LN2)) @ U.conj().T          # dS = Tr L dsigma
    Gf = (2.0 / n) * (amap.adj(Lm @ M) - (S - 1 / LN2) * g)
    if proj is not None:
        Gf = proj(Gf)
    return S, Gf


def min_entropy(amap, rng, starts=20, proj=None, maxiter=2000, extra=None, tol=1e-12):
    """Local search (L-BFGS from random starts) for the least Alice entropy.

    Returns (best value, best vector, list of all local values).  extra: callable(f) -> (value,
    complex gradient) added to the objective (used by the column-generation oracle)."""
    shape = amap.shape
    nre = int(np.prod(shape))

    def unpack(x):
        return (x[:nre] + 1j * x[nre:]).reshape(shape)

    def fun(x):
        f = unpack(x)
        S, G = entropy_and_grad(f, amap, proj)
        if extra is not None:
            e, Ge = extra(f)
            S, G = S + e, G + Ge
        G = G.reshape(-1)
        return S, np.concatenate([G.real, G.imag])

    best, bestf, vals = np.inf, None, []
    for _ in range(starts):
        x0 = rng.standard_normal(2 * nre)
        res = minimize(fun, x0, jac=True, method='L-BFGS-B',
                       options={'maxiter': maxiter, 'ftol': tol, 'gtol': 1e-9})
        vals.append(float(res.fun))
        if res.fun < best:
            best, bestf = float(res.fun), unpack(res.x)
    if proj is not None:
        bestf = proj(bestf)
    return best, bestf / np.linalg.norm(bestf), vals


def alice_state(f, amap):
    M = amap.fwd(f)
    s = M @ M.conj().T
    return s / np.trace(s).real


# ---------------------------------------------------------------------------------------------
# Two-copy operators T_K on V (x) conj(V) and V (x) V as matrices on vec(Phi) (row-major)
# ---------------------------------------------------------------------------------------------

def two_copy_TK(T1, T2, K, k, conj=True):
    """Matrix of Phi -> sum K[(a,b),(c,d)] T1_ac Phi T2_db (conj) or T1_ac Phi T2_bd^T (no conj).

    T1, T2: arrays (k,k,D,D) of T_ac for the two copies.  Row-major vec: vec(A Phi B) = (A kron B^T)
    vec(Phi).  Returns a D1*D2 square matrix."""
    K4 = K.reshape(k, k, k, k)
    D1, D2 = T1.shape[2], T2.shape[2]
    out = np.zeros((D1 * D2, D1 * D2), dtype=complex)
    for a in range(k):
        for b in range(k):
            for c in range(k):
                for d in range(k):
                    w = K4[a, b, c, d]
                    if w == 0:
                        continue
                    right = T2[d, b].T if conj else T2[b, d]
                    out += w * np.kron(T1[a, c], right)
    return out


def zero_mode_basis(T):
    """Orthonormal (Hilbert-Schmidt) basis of span{T_c = W^dag (c (x) 1) W : c in M_k} in M_D,
    returned as an array (r, D*D) of row-major vecs."""
    k = T.shape[0]
    vecs = np.array([T[a, c].reshape(-1) for a in range(k) for c in range(k)])
    q, _ = np.linalg.qr(vecs.T)
    return q.T


def projector_off(basis):
    """Callable projecting a D x D matrix onto the orthogonal complement of span(basis)."""
    B = basis

    def proj(Phi):
        v = Phi.reshape(-1)
        v = v - B.T @ (B.conj() @ v)
        return v.reshape(Phi.shape)

    return proj


def bell_A(k):
    """Unit Bell vector of A (x) conj(A) in the (a,b) -> a*k+b ordering."""
    v = np.zeros(k * k)
    v[[a * k + a for a in range(k)]] = 1 / math.sqrt(k)
    return v
