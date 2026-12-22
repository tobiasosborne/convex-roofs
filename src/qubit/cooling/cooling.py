"""The warm problem on the Bloch sphere and its cold limit (node qb-cooling).

Question: for a cost f on the sphere, a mean r inside the ball and a temperature tau > 0, which law
minimises  int f dmu + tau D(mu || nu)  among laws of mean r (nu the uniform law), what is its price,
and what do the price and the law tend to as tau -> 0?

Two solvers that share only the Newton step:
  warm(cost, r, tau)          product rule on the whole sphere (Gauss-Legendre in the height,
                              equal steps in the azimuth), for tau down to about 1e-4;
  warm_patches(gap, r, tau, points)  sum of small patches around given isolated contacts,
                              for tau from 1e-2 down to 1e-8 (the rest of the sphere is dropped, and
                              the caller must know that `points` lists every zero of the gap).
Cold limits:
  select_points(q, A, r)      minimise sum w log(w/A) over weights w >= 0 of mean r on the points q;
  tilt(points, weights, r)    the law  exp(b.n) kappa / norm  of mean r for a discretised measure kappa.

Domain (anything else raises ValueError): |r| < 1 - 1e-6, tau > 0, finite costs. `warm` refits on a
second, rotated grid and raises Unresolved if the two values of the price differ by more than
1e-9 + 1e-7 tau.
"""
import numpy as np


class Unresolved(ValueError):
    """The grid is too coarse for this temperature."""


def _mean(r):
    r = np.asarray(r, float)
    if r.shape != (3,) or not np.all(np.isfinite(r)) or np.linalg.norm(r) >= 1 - 1e-6:
        raise ValueError("the mean must be a point of the open ball, |r| < 1 - 1e-6")
    return r


def _temperature(tau):
    if not (np.isfinite(tau) and tau > 0):
        raise ValueError("the temperature must be positive")
    return float(tau)


def newton(points, logw, r, start=None, tol=1e-13, steps=200):
    """Minimise log sum exp(logw + b.(n - r)) over b in R^3. Returns b, the minimum, the probabilities.

    Directions in which every point has the same coordinate as r are left at zero (pseudo-inverse)."""
    d = points - r
    b = np.zeros(3) if start is None else np.array(start, float)

    def value(b):
        e = logw + d @ b
        m = e.max()
        p = np.exp(e - m)
        s = p.sum()
        return m + np.log(s), p / s

    F, p = value(b)
    for _ in range(steps):
        grad = p @ d
        if np.abs(grad).max() < tol:
            break
        c = d - grad
        cov = (c * p[:, None]).T @ c
        step = -np.linalg.pinv(cov, rcond=1e-13) @ grad
        t = 1.0
        while t > 1e-12:
            Fn, pn = value(b + t * step)
            if Fn <= F + 1e-15 * max(1, abs(F)):
                break
            t /= 2
        else:
            break
        b, F, p = b + t * step, Fn, pn
    if np.abs(p @ d).max() > 1e-9:
        raise ValueError("the mean was not reached: r is not in the relative interior of the hull")
    return b, F, p


def grid(nz=600, nphi=1200, rotation=None):
    """Product rule for the uniform law: points and weights (sum 1)."""
    z, w = np.polynomial.legendre.leggauss(nz)
    phi = 2 * np.pi * (np.arange(nphi) + 0.5) / nphi
    s = np.sqrt(1 - z**2)
    P = np.stack([np.outer(s, np.cos(phi)), np.outer(s, np.sin(phi)), np.outer(z, np.ones(nphi))], -1).reshape(-1, 3)
    W = np.repeat(w / 2 / nphi, nphi)
    return (P if rotation is None else P @ rotation.T), W


_R = np.linalg.qr(np.array([[1.0, 0.3, -0.7], [0.2, 1.1, 0.5], [0.9, -0.4, 0.8]]))[0]


def warm(cost, r, tau, nz=600, nphi=1200, check=True, start=None):
    """The fitted law at temperature tau.

    Returns a dict: price R_tau, slope b_tau, mean cost, relative entropy D, points, probabilities."""
    r, tau = _mean(r), _temperature(tau)
    P, W = grid(nz, nphi)
    f = np.asarray(cost(P), float)
    if f.shape != (len(P),) or not np.all(np.isfinite(f)):
        raise ValueError("the cost must be a finite function on the sphere")
    b, F, p = newton(P, np.log(W) - f / tau, r, start)
    price, mean_cost = -tau * F, float(p @ f)
    if check:
        P2, W2 = grid(nz, nphi, _R)
        e = np.log(W2) - np.asarray(cost(P2)) / tau + (P2 - r) @ b
        F2 = e.max() + np.log(np.exp(e - e.max()).sum())
        if abs(tau * (F2 - F)) > 1e-9 + 1e-7 * tau:
            raise Unresolved(f"grid {nz} x {nphi} too coarse at tau = {tau}: {tau*(F2-F):.2e}")
    return dict(price=price, slope=tau * b, mean_cost=mean_cost, entropy=(price - mean_cost) / tau, points=P, prob=p)


def frame(q):
    """Two unit tangent vectors at the point q of the sphere."""
    a = np.eye(3)[np.argmin(np.abs(q))]
    u = a - (a @ q) * q
    u /= np.linalg.norm(u)
    return u, np.cross(q, u)


def warm_patches(gap, r, tau, contacts, reach=9.0, n=241):
    """The fitted law of a gap g >= 0 with isolated nondegenerate zeros `contacts`.

    Patch: n = cos|v| q + sin|v| v/|v|, v = sqrt(tau) * (square grid of half-width `reach`), with the
    area factor sin|v|/|v| / 4 pi. Returns the rescaled price (R_tau - R_f)/tau, the field beta, the
    weights of the patches and the mean of g/tau. Refuses a well so wide that g/tau < 20 somewhere on
    the edge of its patch: the mass cut off there would not be negligible."""
    r, tau = _mean(r), _temperature(tau)
    if reach * np.sqrt(2 * tau) > 0.5:
        raise ValueError("patches too wide: use `warm` at this temperature")
    t = np.linspace(-reach, reach, n)
    v1, v2 = np.meshgrid(t, t, indexing="ij")
    v1, v2 = np.sqrt(tau) * v1.ravel(), np.sqrt(tau) * v2.ravel()
    rad = np.hypot(v1, v2)
    sinc = np.sinc(rad / np.pi)
    da = tau * (t[1] - t[0]) ** 2 / (4 * np.pi)
    Ps, L, G = [], [], []
    for q in np.asarray(contacts, float):
        u, w = frame(q)
        P = np.cos(rad)[:, None] * q + sinc[:, None] * (v1[:, None] * u + v2[:, None] * w)
        g = np.asarray(gap(P), float)
        edge = np.maximum(np.abs(v1), np.abs(v2)) > (reach - 1e-9) * np.sqrt(tau)
        if g[edge].min() < 20 * tau:
            raise Unresolved("a well reaches the edge of its patch")
        Ps.append(P)
        G.append(g / tau)
        L.append(np.log(da * sinc) - g / tau)
    P, L, G = np.concatenate(Ps), np.concatenate(L), np.concatenate(G)
    b, F, p = newton(P, L, r)
    k = len(contacts)
    return dict(excess=-F, beta=b, weights=p.reshape(k, -1).sum(1), mean_gap=float(p @ G))


def laplace_weight(H):
    """A = 1/(2 sqrt(det H)): the footprint of a contact with matrix of second derivatives H."""
    d = np.linalg.det(np.asarray(H, float))
    if d <= 0:
        raise ValueError("degenerate contact")
    return 1 / (2 * np.sqrt(d))


def tilt(points, weights, r):
    """The law exp(b.n) kappa / Z of mean r. Returns b, the probabilities and min D(.||kappa)."""
    b, F, p = newton(np.asarray(points, float), np.log(np.asarray(weights, float)), _mean(r))
    return b, p, -F


def select_points(q, A, r):
    """Weights on the points q minimising sum w log(w/A) at mean r, and the minimum.

    If r lies on the boundary of the hull of the points, the points outside the smallest face
    containing r get weight zero; the face is found by linear programmes."""
    from scipy.optimize import linprog
    q, A, r = np.asarray(q, float), np.asarray(A, float), _mean(r)
    M, rhs = np.vstack([q.T, np.ones(len(q))]), np.append(r, 1.0)
    top = []
    for j in range(len(q)):
        s = linprog(-np.eye(len(q))[j], A_eq=M, b_eq=rhs, bounds=(0, None), method="highs")
        if not s.success:
            raise ValueError("the mean is not in the hull of the points")
        top.append(-s.fun)
    J = np.array(top) > 1e-9
    b, p, H = tilt(q[J], A[J], r)
    w = np.zeros(len(q))
    w[J] = p
    return w, H


def band_grid(heights, tau, nphi=256, order=24):
    """Product rule on the whole sphere, refined geometrically in the height around `heights`."""
    tau = _temperature(tau)
    cuts = {-1.0, 1.0}
    for h in heights:
        scale = tau if abs(h) == 1 else np.sqrt(tau)  # 1 - |z| ~ tau at a pole, |z - h| ~ sqrt(tau) at a circle
        for k in range(-3, 80):
            step = scale * 2.0**k
            if step > 2:
                break
            cuts |= {h - step, h + step}
        cuts.add(h)
    cuts = np.array(sorted(c for c in cuts if -1 <= c <= 1))
    x, w = np.polynomial.legendre.leggauss(order)
    lo, hi = cuts[:-1, None], cuts[1:, None]
    z = ((lo + hi) / 2 + (hi - lo) / 2 * x).ravel()
    wz = ((hi - lo) / 2 * w).ravel() / 2
    phi = 2 * np.pi * (np.arange(nphi) + 0.5) / nphi
    s = np.sqrt(np.clip(1 - z**2, 0, None))
    P = np.stack([np.outer(s, np.cos(phi)), np.outer(s, np.sin(phi)), np.outer(z, np.ones(nphi))], -1).reshape(-1, 3)
    return P, np.repeat(wz / nphi, nphi)


def warm_band(gap, r, tau, heights, nphi=256, start=None):
    """The fitted law of a gap whose zeros lie on the latitudes `heights` (use +-1 for a pole)."""
    r = _mean(r)
    P, W = band_grid(heights, tau, nphi)
    g = np.asarray(gap(P), float) / tau
    keep = (g < 200) & (W > 0)
    P, W, g = P[keep], W[keep], g[keep]
    b, F, p = newton(P, np.log(W) - g, r, start)
    return dict(excess=-F, beta=b, mean_gap=float(p @ g), points=P, prob=p)
