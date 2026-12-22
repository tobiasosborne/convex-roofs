"""The prover's full-space certificate for a dominant pure component (nodes/al-copies.md, Statement 9
and "Two local penalties can also be priced"), as a race member for ANY square state.

The bound. Fix local orthonormal bases u_i (on A) and v_i (on B), a positive vector b and a real
vector c, and put xi = sum_i b_i |u_i v_i>, C_A = sum_i c_i |u_i><u_i|, C_B = sum_i c_i |v_i><v_i|,
F = |xi><xi| - (C_A (x) I + I (x) C_B)/2. For every pure phi the excess <phi|F|phi> - S(phi) is at
most  max_q { (b . sqrt q)^2 - c . q - H(q) }  over Schmidt probability vectors q (equality: the
prover's reduction to two linear assignment problems), and the prover's `local_noise.ceiling`
gives a validated upper bound K on that maximum (two scalar grids, tangents and chords). Averaging
over any preparation of rho:
        E_F(rho) >= <xi|rho|xi> - tr(rho_A C_A)/2 - tr(rho_B C_B)/2 - K.
It needs no support, no rank condition and no symmetry: only the matrix elements of rho.

Ours: the trial axes (the Schmidt axes of the top eigenvector of rho, and of the heaviest atoms of
the upper ensemble), the trial fields (the prover's two families, rescaled to the trial vector's
own Schmidt spectrum), a fit of (b, c) against THIS state (the prover's exchange of noise_fit.py,
with the objective <xi|rho|xi> - tr(rho_A C_A)/2 - tr(rho_B C_B)/2 in place of its white-noise
formula), and the allowance for the computed axes not being exactly orthonormal.

The upper end (`white_noise_upper`) is the prover's twirled preparation and applies only when rho
is a pure state plus white noise, rho = (1 - e) |psi><psi| + e I / d^2, which is detected from the
spectrum (all eigenvalues but the top one equal).
"""
import math
import os
import sys
import time
import numpy as np

from .bounds import Result, winter_continuity


def _prover():
    from . import copies
    copies._copies()
    import local_noise, noise_fit, noise_upper, noise, bounds   # noqa: E401
    return local_noise, noise_fit, noise_upper, noise, bounds


def _gamma(n):
    u = 2.0 ** -53
    return n * u / (1 - n * u)


def _axes(psi, d):
    """Schmidt axes of a vector: Psi = U diag(s) V^T, psi[a d + b] = Psi[a, b]."""
    U, s, Vh = np.linalg.svd(psi.reshape(d, d))
    return U, s / np.linalg.norm(s), Vh.T


def _defect(Q):
    d = Q.shape[0]
    return 2 * np.linalg.norm(Q.conj().T @ Q - np.eye(d)) + 4 * _gamma(8 * d + 32) * d


def _pieces(rho, U, V, d):
    """M_ij = <u_i v_i|rho|u_j v_j>, the diagonals of rho_A and rho_B in the axes."""
    R = rho.reshape(d, d, d, d)
    # <u_i v_i| rho |u_j v_j> = sum conj(U[a,i] V[b,i]) R[a,b,a',b'] U[a',j] V[b',j]
    T = np.einsum('ai,bi,abcd->icd', U.conj(), V.conj(), R, optimize=True)
    M = np.einsum('icd,cj,dj->ij', T, U, V, optimize=True)
    rA = np.einsum('abcb->ac', R)
    rB = np.einsum('abad->bd', R)
    dA = np.real(np.einsum('ai,ac,ci->i', U.conj(), rA, U))
    dB = np.real(np.einsum('bi,bd,di->i', V.conj(), rB, V))
    return 0.5 * (M + M.conj().T), dA, dB


def value(M, dA, dB, b, c):
    return float(np.real(b @ M @ b) - 0.5 * c @ (dA + dB))


def trial_fields(s):
    """The prover's two proposal families (noise.py, local_noise.py), built from the trial
    vector's Schmidt amplitudes s."""
    p = s * s
    D = -np.log2(np.maximum(p, 1e-300))
    H = float(p @ D)
    out = []
    for c0 in np.r_[.4, np.linspace(.55, 1.15, 13), 1.5, 2., 3.]:
        b = s * (c0 + D) / np.sqrt(H + c0)
        if b.min() > 0:
            out.append((b, np.zeros_like(b)))

    def field(c):
        return s * (D + c) / np.sqrt(H + p @ c)
    base = field(np.full(len(s), .9)) ** 2
    for m in (.28, .48, .68, .78, .85, .90):
        for t in (0., .75, 1.5, 2.25):
            c = m + t * (base - base.mean())
            b = field(c)
            if b.min() > 0:
                out.append((b, c))
    return out


def fit(M, dA, dB, b, c, iters=20, seed=433):
    """The prover's exchange (noise_fit.main) against this state's objective: maximise
    b^T M b - c.(dA+dB)/2 subject to (b.x)^2 <= H(x^2) + c.x^2 on a growing set of trial Schmidt
    amplitude lists x, found by local pricing (noise_fit.trial_prices). Proposals only; every
    accepted field is repriced by the global ceiling."""
    from scipy.optimize import minimize
    ln, nf, *_ = _prover()
    d = len(b)
    Mr = np.real(M)
    axes = np.eye(d)
    starts = np.r_[.993 * axes + .007, np.full((1, d), 1 / np.sqrt(d))]
    trial = nf.trial_prices(b, c, starts)
    rays = list(axes) + [v for f, v in trial]
    props = []
    pot = 0.5 * (dA + dB)
    for it in range(iters):
        x = np.array(rays)
        q = x * x
        H = -np.sum(q * np.log2(np.maximum(q, 1e-300)), axis=1)
        z0 = np.r_[b, c]
        lin = np.r_[2 * Mr @ b, -pot]

        def objective(z):
            return -lin @ z + .12 * np.sum((z - z0) ** 2), -lin + .24 * (z - z0)

        def con(z):
            return H + q @ z[d:] - (x @ z[:d]) ** 2

        def jac(z):
            return np.c_[-2 * (x @ z[:d])[:, None] * x, q]
        sol = minimize(objective, z0, jac=True, method="SLSQP", bounds=[(.004, 2.)] * d + [(-4., 5.)] * d,
                       constraints=[dict(type="ineq", fun=con, jac=jac)], options={"maxiter": 90, "ftol": 3e-10})
        b, c = sol.x[:d], sol.x[d:]
        probe = nf.trial_prices(b, c, np.r_[starts, np.array([v for _, v in trial[:3]])])
        trial = probe
        props.append((b @ Mr @ b - c @ pot - probe[0][0], b.copy(), c.copy()))
        for f, v in probe:
            if f < -.002:
                continue
            if all(abs(v @ y) < 1 - 1e-10 for y in rays):
                rays.append(v)
    props.sort(key=lambda t: -t[0])
    return [(bb, cc) for _, bb, cc in props[:2]]


def certify(rho, U, V, b, c, d, grid=(121, 96)):
    """The validated value of one field (b, c) on axes (U, V)."""
    ln, *_ = _prover()
    K = ln.ceiling(b, c, *grid)
    M, dA, dB = _pieces(rho, U, V, d)
    val = value(M, dA, dB, b, c)
    # axes: the exact unitaries U_e, V_e (polar factors) define the priced field F_e; the
    # computed field differs by at most dF in operator norm (|xi xi^+ - xi_e xi_e^+| and the
    # two local terms); rounding of the quadratic form and of the traces
    du, dv = _defect(U), _defect(V)
    bmax, cmax = float(np.max(np.abs(b))), float(np.max(np.abs(c)))
    nb = float(np.linalg.norm(b))
    dxi = bmax * (du * (1 + dv) + dv) * math.sqrt(d)
    dF = dxi * (2 * nb + dxi) + 0.5 * cmax * (2 * du + du * du + 2 * dv + dv * dv)
    rnd = _gamma(4 * d ** 4 + 64) * (nb ** 2 + cmax) * (1 + np.abs(rho).sum())
    return val - K - dF - rnd, dict(objective=val, ceiling=K, axes_allowance=dF + rnd)


def rankone_lower(state, ensemble=None, fit_iters=20, n_atoms=3, time_limit=120.0, beat=None):
    """Member: best validated value over trial axes and fields."""
    t0 = time.perf_counter()
    dA_, dB_ = state.dims
    if dA_ != dB_:
        raise ValueError("square local dimensions")
    d = dA_
    rho = state.rho
    ln, *_ = _prover()
    lam, vec = np.linalg.eigh(rho)
    cands = [("top eigenvector", vec[:, -1])]
    if ensemble is not None:
        w, V = ensemble
        for i in np.argsort(-np.asarray(w))[:n_atoms]:
            cands.append((f"atom {int(i)} (weight {float(w[i]):.3g})", np.asarray(V[i]) / np.linalg.norm(V[i])))
    best, payload = (0.0, None), {}
    tried, refused = [], []
    for label, psi in cands:
        if time.perf_counter() - t0 > time_limit:
            break
        U, s, Vb = _axes(psi, d)
        if s[-1] <= 0:
            continue
        M, dA, dB = _pieces(rho, U, Vb, d)
        props = trial_fields(s)
        scored = []
        for b, c in props:
            try:
                K = ln.ceiling(b, c, 15, 12)
            except (ValueError, ArithmeticError) as e:      # this field is refused, the next is tried
                refused.append(repr(e)[:200])
                continue
            scored.append((value(M, dA, dB, b, c) - K, b, c))
        scored.sort(key=lambda t: -t[0])
        # the coarse ceiling is itself a valid ceiling: if even the best coarse value is far
        # below the incumbent, a finer grid and a fit will not overtake it
        if beat is not None and (not scored or scored[0][0] + 0.25 < beat):
            tried.append(dict(axes=label, coarse=scored[0][0] if scored else None, skipped=True))
            break          # the atoms' axes have given the same values as the top eigenvector's
        finals = [(b, c) for _, b, c in scored[:2]]
        if fit_iters and scored and time.perf_counter() - t0 < time_limit:
            try:
                finals += fit(M, dA, dB, scored[0][1], scored[0][2], fit_iters)
            except Exception as e:          # the fit only proposes
                tried.append(dict(axes=label, fit_error=str(e)[:200]))
        for b, c in finals:
            if b.min() <= 0:
                continue
            try:
                L, info = certify(rho, U, Vb, b, c, d)
            except (ValueError, ArithmeticError) as e:
                refused.append(repr(e)[:200])
                continue
            tried.append(dict(axes=label, L=L, **info))
            if L > best[0]:
                best = (L, dict(axes=label, b=b.tolist(), c=c.tolist(), **info))
                payload = dict(kind="rankone", U=U, V=Vb, b=np.array(b), c=np.array(c))
    return Result("rankone", max(0.0, best[0]), time=time.perf_counter() - t0, record=dict(
        statement="E_F >= <xi|rho|xi> - tr(rho_A C_A)/2 - tr(rho_B C_B)/2 - K (nodes/al-copies.md "
                  "Statement 9 and 'Two local penalties'), K the validated Schmidt-simplex ceiling",
        source="the prover's src/al-copies/local_noise.py (ceiling) and noise_fit.py (trial pricing), imported",
        numerics="ceiling validated by the prover's scalar enclosures; axes allowance and rounding ours",
        best=best[1], tried=tried, fields_refused=len(refused), refusals=sorted(set(refused))),
        payload=payload)


def white_noise_form(rho, tol=1e-10):
    """(e, psi) if rho = (1-e)|psi><psi| + e I/N up to tol in the spectrum, else None."""
    N = rho.shape[0]
    lam, vec = np.linalg.eigh(rho)
    rest = lam[:-1]
    if rest.max() - rest.min() > tol:
        return None
    e = float(rest.mean() * N)
    return e, vec[:, -1]


def white_noise_upper(state):
    """The prover's twirled preparation (al-copies, after Statement 9; noise.py and
    noise_upper.py): the signal psi with weight 1-e-a, plus weight a of phase-twirled completed
    diagonals (product when no completion helps), the unused noise as product states.
    U = (1-e-a) S(psi) + a Phi(X), with the prover's interval arithmetic; plus Winter's modulus
    for the distance between rho and (1-e)|psi~><psi~| + e I/N with the COMPUTED top eigenvector."""
    t0 = time.perf_counter()
    ln, nf, nu, nz, B = _prover()
    from direct import log2_enclosed
    rho = state.rho
    d = state.dims[0]
    form = white_noise_form(rho)
    if form is None:
        return None
    e, psi = form
    N = d * d
    model = (1 - e) * np.outer(psi, psi.conj()) + e * np.eye(N) / N
    delta = float(np.abs(np.linalg.eigvalsh(rho - model)).sum())
    a = psi.reshape(d, d)
    u, s, v = np.linalg.svd(a)
    ds = B.spec_error(a, u, s, v)
    p = s * s
    ent = float(-p @ log2_enclosed(np.maximum(p, 1e-200)))
    enterror = ds * (10 * np.sqrt(d) + 10) + 1e-10
    iv, low, high = B.iv, B.low, B.high
    e0 = iv.mpf(repr(e))
    # product preparation (noise.py)
    rem = max(0., min(low(1 - e0), low(e0 / (d * d * (float(s[0]) + ds) * (float(s[1]) + ds)))))
    Ubest = high((1 - e0 - rem) * (ent + enterror))
    how = dict(kind="product", removed_signal=rem)
    # completed diagonals (noise_upper.py)
    for x, phi in nu.proposals(s, ds):
        aa = min(low(1 - e0), low(e0 / (d * d * iv.mpf(float(max(x))) ** 2)))
        up = high((1 - e0 - aa) * (ent + enterror) + aa * iv.mpf(phi))
        if up < Ubest:
            Ubest, how = up, dict(kind="completed", removed_signal=aa, completion_entropy=phi)
    allow = winter_continuity(delta / 2, d)
    return dict(U=Ubest + allow, e=e, pure_entropy=ent, model_trace_distance=delta, winter_allowance=allow,
                time=time.perf_counter() - t0, **how)
