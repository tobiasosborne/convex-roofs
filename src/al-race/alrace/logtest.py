"""The logarithmic product test (nodes/al-lower.md, Statement 3), with a real optimiser.

Statement 3: if T > 0 and <ab|T|ab> <= 1 for every unit product vector, then S(psi) >= <psi|log2 T|psi>
for every pure psi, so E_F(rho) >= f(Y) := tr(rho log2 T). Every Y >= 0 with T = I - Y^Gamma > 0
qualifies (<ab|Y^Gamma|ab> = <a b~|Y|a b~> >= 0). f is concave in Y (the logarithm is operator
concave and Y -> I - Y^Gamma is affine), and the feasible set is convex, so we maximise it by
projected gradient ascent:
    grad f(Y) = -(Dlog_T[rho])^Gamma / ln 2, Dlog_T[rho] = U (L o U^dag rho U) U^dag,
    L_ij = (ln t_i - ln t_j)/(t_i - t_j) (1/t_i on the diagonal), T = U diag(t) U^dag,
then Y <- (Y + a grad)_+, with backtracking to keep T > 0 and f increasing.
Every iterate is a proof; the search decides nothing. The final Y = Z Z^dag is evaluated by the
prover's checked evaluator (src/al-lower/interface.py, `roof`, candidate 'ppt_log' with
factor Z and step 1: interval scalars and a verified allowance), so the number we report is
the prover's evaluation of our Y.
"""
import time
import numpy as np

from .core import ptrans_B
from .bounds import Result


def _f_and_grad(rho, Y, d):
    T = np.eye(d * d) - ptrans_B(Y, d, d)
    t, Uu = np.linalg.eigh(0.5 * (T + T.conj().T))
    if t[0] <= 1e-9:
        return -np.inf, None
    R = Uu.conj().T @ rho @ Uu
    f = float(np.real(np.diag(R)) @ np.log2(t))
    lt = np.log(t)
    diff = t[:, None] - t[None, :]
    with np.errstate(divide='ignore', invalid='ignore'):
        L = np.where(np.abs(diff) > 1e-12 * np.maximum(t[:, None], t[None, :]),
                     (lt[:, None] - lt[None, :]) / np.where(diff == 0, 1, diff),
                     2.0 / (t[:, None] + t[None, :]))
    Dl = Uu @ (L * R) @ Uu.conj().T
    G = -ptrans_B(0.5 * (Dl + Dl.conj().T), d, d) / np.log(2)
    return f, G


def _psd(Y):
    w, V = np.linalg.eigh(0.5 * (Y + Y.conj().T))
    keep = w > 0
    return (V[:, keep] * w[keep]) @ V[:, keep].conj().T, V[:, keep] * np.sqrt(w[keep])


def optimise(state, iters=300, time_limit=60.0, Y0=None):
    """Projected gradient ascent; returns (f estimate, Z with Y = Z Z^dag, history)."""
    dA, dB = state.dims
    if dA != dB:
        raise ValueError("square local dimensions")
    d = dA
    rho = state.rho
    t0 = time.perf_counter()
    if Y0 is None:
        w, V = np.linalg.eigh(ptrans_B(rho, d, d))
        neg = w < 0
        if not neg.any():
            return 0.0, np.zeros((d * d, 1), complex), []
        P = V[:, neg] @ V[:, neg].conj().T
        lam = np.linalg.eigvalsh(ptrans_B(P, d, d))[-1]
        best = (-np.inf, None)
        for s in np.linspace(0.05, 0.95, 19) / lam:          # a line search on t P_-
            f, _ = _f_and_grad(rho, s * P, d)
            if f > best[0]:
                best = (f, s * P)
        Y = best[1]
    else:
        Y = Y0
    f, G = _f_and_grad(rho, Y, d)
    a = 1.0 / max(np.linalg.norm(G), 1e-12) * 0.1
    hist = [(0, f)]
    for it in range(iters):
        if time.perf_counter() - t0 > time_limit:
            break
        for _ in range(30):
            Yn, _ = _psd(Y + a * G)
            fn, Gn = _f_and_grad(rho, Yn, d)
            if fn > f:
                break
            a *= 0.5
        else:
            break
        Y, f, G = Yn, fn, Gn
        a *= 1.5
        hist.append((it + 1, f))
    _, Z = _psd(Y)
    return f, Z, hist


def log_product(state, iters=300, time_limit=60.0, Z=None):
    """With Z given (a replay) nothing is optimised: Y = Z Z^dag is evaluated as it is."""
    t0 = time.perf_counter()
    if Z is None:
        f, Z, hist = optimise(state, iters=iters, time_limit=time_limit)
    else:
        f, hist = None, [(0, None)]
    from .external import _roof
    roof = _roof()                                         # puts src/al-lower on the path
    from api import pack                                   # the prover's module
    d = state.dims[0]
    rho = 0.5 * (state.rho + state.rho.conj().T)
    out = roof(rho, (d, d), options={"log_steps": 0, "dense_limit": 0,
                                        "candidates": [("ppt_log", {"factor_y": pack(Z),
                                                                    "step": 1.0})]})
    lo = float(out["interval"][0])
    return Result("log_product", lo, time=time.perf_counter() - t0, record=dict(
        statement="E_F >= tr(rho log2(I - Y^Gamma)), Y = Z Z^dag >= 0 (nodes/al-lower.md, St. 3)",
        source="Statement 3 of nodes/al-lower.md; Y found here by projected gradient ascent; "
               "value evaluated by src/al-lower/interface.py (the prover's checked evaluator)",
        search_value=f, iterations=len(hist) - 1, winner=out["lower_proof"].get("kind"),
        numerics="the prover's: interval scalars, verified allowance for the factorisation"),
        payload=dict(kind="log", Z=Z))
