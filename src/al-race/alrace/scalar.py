"""Scalar functions of the portfolio, each with a stated rounding rule.

1. The isotropic envelope. For a Schmidt probability vector mu on m entries put
   lam(mu) = (sum_i sqrt(mu_i))^2, a number in [1, m]. Let R_m(lam) = min{H(mu) : lam(mu) = lam}.
   Terhal and Vollbrecht (PRL 85, 2625 (2000); refs/terhal-2000-eof-isotropic-quant-ph-0005062,
   the paragraph after Lemma 1, Eqs. (13)-(17)) show by Lagrange multipliers that a minimiser has
   its nonzero entries in at most two values gamma >= delta, with multiplicities n, k, and give
   the two candidate solutions of Eq. (16). We take the minimum over ALL (n, k, sign) with
   n + k <= m, and the uniform vectors; we do NOT use their Lemma 2 (which reduces to n = 1 and
   rests, for d = 3, on an unpublished proof, their note [8]).
   R_m is nondecreasing (proof in nodes/al-race.md, "The isotropic envelope": move weight from a
   smaller entry to a larger one; H and lam both decrease continuously).
   Lower envelope used: on a grid 1 = l_0 < ... < l_K = m, monotonicity gives R_m >= R_m(l_k) on
   [l_k, l_{k+1}]; the lower convex hull of (1, 0) and the points (l_{k+1}, R_m(l_k)) is a convex
   function below R_m, hence below its convex envelope co R_m, and it is nondecreasing.
   Rounding: each R_m(l_k) is evaluated in binary64 from elementary functions; we subtract
   1e-12 (relative error of the entropy sums is below 50 u log2 m, far under this).

2. The Werner function eps2(c) = h2((1 - sqrt(1 - c^2))/2), c in [0, 1] (Vollbrecht and Werner,
   PRA 64, 062307 (2001), Eq. (56) and the derivation before it; refs/vollbrecht-2001-symmetry-
   quant-ph-0010095): every pure state psi has S(psi_A) >= eps2(max(0, -<psi|F|psi>)), F the swap,
   and eps2 is convex and increasing.

3. Wootters' concurrence (PRL 80, 2245 (1998), Eqs. (9)-(10); refs/wootters-1998-formation-
   quant-ph-9709029), batched.
"""
import functools
import numpy as np

ROUND = 1e-12


def h2(x):
    x = np.clip(np.asarray(x, dtype=float), 0.0, 1.0)
    with np.errstate(divide='ignore', invalid='ignore'):
        a = np.where(x > 0, -x * np.log2(np.where(x > 0, x, 1)), 0.0)
        b = np.where(x < 1, -(1 - x) * np.log2(np.where(x < 1, 1 - x, 1)), 0.0)
    return a + b


def _candidates(m, lam):
    """All Terhal-Vollbrecht candidate entropies at the points lam (array); min over them."""
    lam = np.asarray(lam, dtype=float)
    best = np.full(lam.shape, np.inf)
    sl = np.sqrt(lam)
    for n in range(1, m + 1):
        # uniform on n entries: only at lam == n (kept exactly for the grid points that hit it)
        best = np.where(np.abs(lam - n) < 1e-15, np.minimum(best, np.log2(n)), best)
        for k in range(1, m - n + 1):
            disc = n * k * (n + k - lam)
            ok = disc >= 0
            sd = np.sqrt(np.where(ok, disc, 0.0))
            for sgn in (1.0, -1.0):
                x = (n * sl + sgn * sd) / (n * (n + k))
                y = (sl - n * x) / k
                good = ok & (x >= 0) & (y >= -1e-15)
                y = np.clip(y, 0, None)
                g, dl = x * x, y * y
                with np.errstate(divide='ignore', invalid='ignore'):
                    H = (-n * np.where(g > 0, g * np.log2(np.where(g > 0, g, 1)), 0)
                         - k * np.where(dl > 0, dl * np.log2(np.where(dl > 0, dl, 1)), 0))
                best = np.where(good, np.minimum(best, H), best)
    return best


@functools.lru_cache(maxsize=64)
def iso_envelope(m, K=200000):
    """Return (hx, hy): vertices of a convex, nondecreasing lower bound of co R_m on [1, m]."""
    if m < 2:
        return np.array([1.0, 1.0]), np.array([0.0, 0.0])
    t = np.linspace(0.0, 1.0, K + 1)
    # denser near both ends
    s = 0.5 - 0.5 * np.cos(np.pi * t)
    grid = 1.0 + (m - 1) * s
    grid[-1] = float(m)
    R = _candidates(m, grid)
    if not np.all(np.isfinite(R)):
        raise ArithmeticError("isotropic envelope: a grid point has no candidate")
    R = np.maximum.accumulate(R)  # equals R (nondecreasing); guards rounding
    px = np.concatenate([[1.0], grid[1:]])
    py = np.concatenate([[0.0], R[:-1]]) - ROUND
    py[0] = 0.0
    # lower convex hull (monotone chain); px increasing
    hx, hy = [], []
    for x, y in zip(px, py):
        while len(hx) >= 2 and (hy[-1] - hy[-2]) * (x - hx[-2]) >= (y - hy[-2]) * (hx[-1] - hx[-2]):
            hx.pop(); hy.pop()
        hx.append(x); hy.append(y)
    hy = np.maximum(np.array(hy), 0.0)
    return np.array(hx), hy


def iso_lower(m, lam):
    """Proved lower bound on co R_m(lam') for every lam' >= lam (lam may be a lower bound)."""
    if m < 2:
        return 0.0
    lam = float(min(max(lam, 1.0), m))
    hx, hy = iso_envelope(m)
    return float(max(np.interp(lam, hx, hy), 0.0))


def iso_exact(d, F):
    """Closed form of E_F for the d x d isotropic state with fidelity F, in floating point, for
    REFERENCE values only (al-simplex Statement 16; Terhal-Vollbrecht Theorem 1 with the convex
    hull taken on the computer). Used by tests and validation, never as a bound."""
    if F <= 1.0 / d:
        return 0.0
    if d == 2:
        return float(h2(0.5 + np.sqrt(F * (1 - F))))
    Fc = 4.0 * (d - 1) / d ** 2
    if F >= Fc:
        return float(np.log2(d) + d * np.log2(d - 1) / (d - 2) * (F - 1))
    g = (np.sqrt(F) + np.sqrt((d - 1) * (1 - F))) ** 2 / d
    return float(h2(g) + (1 - g) * np.log2(d - 1))


def eps2(c):
    c = np.clip(np.asarray(c, dtype=float), 0.0, 1.0)
    return h2((1 - np.sqrt(1 - c * c)) / 2)


def werner_exact(f):
    """E_F of a Werner state with swap expectation f (VW Eq. (56)); reference values."""
    return float(eps2(max(0.0, -f)))


SY2 = np.array([[0, 0, 0, -1], [0, 0, 1, 0], [0, 1, 0, 0], [-1, 0, 0, 0]], dtype=complex)


def concurrence(blocks):
    """Batched Wootters concurrence of unnormalised 2x2 blocks (..., 4, 4) -> (C, err).

    C(rho) = max(0, l1 - l2 - l3 - l4), l_i the singular values of A^T (sy x sy) A for any
    factor rho = A A^dagger (Wootters Eq. (9) and the remark that the l_i are the square roots
    of the eigenvalues of rho rho~). We take A from the Hermitian eigendecomposition with
    negative rounding eigenvalues set to zero.

    Error allowance err (for the exact PSD block b that the computed block approximates): the
    computed factor A satisfies AA^dagger = b + P with ||P||_op <= delta, delta = the eigenvalue
    allowance plus the largest clipped negative eigenvalue. Stacking factors of b and of the
    perturbation, tau(b) is a corner of tau(b+P) up to entries of norm <= 2 sqrt(||b|| delta) +
    delta, so by Weyl each l_i moves by at most that much; four of them enter C. Plus the
    allowance of the singular-value routine on tau. Homogeneous of degree one in the block."""
    u = 2.0 ** -53
    Bh = 0.5 * (blocks + np.conj(np.swapaxes(blocks, -1, -2)))
    w, V = np.linalg.eigh(Bh)
    nrm = np.linalg.norm(Bh, axis=(-2, -1))
    delta = 8 * 4 * u * nrm + np.abs(np.clip(w, None, 0)).max(-1)
    w = np.clip(w, 0, None)
    A = V * np.sqrt(w)[..., None, :]
    tau = np.swapaxes(A, -1, -2) @ SY2 @ A
    s = np.linalg.svd(tau, compute_uv=False)
    C = s[..., 0] - s[..., 1] - s[..., 2] - s[..., 3]
    err = 4 * (2 * np.sqrt(nrm * delta) + delta) + 4 * 8 * 4 * u * np.linalg.norm(tau, axis=(-2, -1))
    return np.clip(C, 0, None), err


def wootters_E(C):
    C = np.clip(np.asarray(C, dtype=float), 0.0, 1.0)
    return h2((1 + np.sqrt(1 - C * C)) / 2)
