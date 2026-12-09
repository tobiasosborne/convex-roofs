"""Is the Toeplitz level within the bounds of bo-toeplitz for one qubit?

Questions (one qubit, V = C^2, r = 2; Dicke basis |j> = |N-j, j>, j bosons in |1>):
 1. Self-test of the setup: does the one-body marginal of a condensate |z;N> come out as |z><z|,
    and does T_N(1) = I and T_N(y_W) = (dGamma(W) + tr W)/(N+r) hold (the Husimi-mean formula)?
 2. Costs |y_Z|, -|y_Z| (continuous, not polynomial) and y_Z^2 (degree 2), whose roofs are
    exact: |r_z|, -sqrt(1 - r_x^2 - r_y^2), r_z^2.  For seven full-rank states and
    N in {2,...,30} the levels L_N^T(f; rho) and (when defined) U_N(f; rho) are computed by
    a semidefinite programme (cvxpy + Clarabel, tolerance below).  Checked:
      (a) L >= R(rho~_N)  with rho~_N = (N rho + I)/(N+2)     [Statement 1, exact]
      (b) L <= R(rho) + eps_N                                    [Statement 1 + Cor.]
      (c) R(rho) <= L + b_N,  b_N = theta_N osc f + mhat(theta_N)  [Corollary, last particle]
      (d) R(rho) <= L + eta_N osc f                              [Corollary, lambda_min]
      (e) U_N - eps_N - etatilde_N osc f <= R <= U_N             [Corollary, shifted marginal]
      (f) polynomial bound for y_Z^2 (kappa = 1, k = 2)          [Statement 2]
 3. At rho = I/2 the cost |y_Z| is Z-symmetric, so the level problem is a linear programme
    over the diagonal of Gamma in the Dicke basis: solved in exact rational arithmetic (lower
    convex envelope) and compared with the SDP value; also against C(N+1, N//2)/2^(N+1)... for
    even N (observed closed form).
 4. Sharpness: f = +-dist(., |0>) at the near-pure states rho_delta = diag(1-delta, delta):
    R - L tends to -/+ E sqrt(1-U), U ~ Beta(N+1, 1), which equals eps_N for f = +dist; the
    ratio to b_N for f = -dist is printed.

Exact (fractions) for the matrix entries of T_N(f) for |y_Z| and y_Z^2 and for question 3;
numerical (SDP, solver tolerance 1e-8, comparisons with slack 2e-6) for the levels; numerical
quadrature (scipy.integrate.quad, abs. tol. 1e-12) for eps_N.  No random numbers.

From the repository root:
bin/light -- .venv/bin/python test/bo-toeplitz/check_bo_toeplitz.py [--write-runs]
Output: scratch/bo-toeplitz/check.json and check.txt; with --write-runs, the same in runs/bo-toeplitz/
"""

import json
import warnings
import os
import subprocess
import sys
from fractions import Fraction
from math import comb, gamma, lgamma, exp, sqrt

import cvxpy as cp
import numpy as np
from scipy.integrate import quad

SLACK = 2e-6          # allowed violation of an inequality by the SDP value
SOLVER_TOL = 1e-9
NS = [2, 3, 4, 5, 6, 8, 10, 12, 16, 20, 24, 30]
STATES = {             # Bloch vectors, all of length < 1 (full rank, r = 2)
    "I/2": (0.0, 0.0, 0.0),
    "(0.3,0,0.4)": (0.3, 0.0, 0.4),
    "(0.6,0,0)": (0.6, 0.0, 0.0),
    "(0,0,0.9)": (0.0, 0.0, 0.9),
    "(0.5,0.2,0.5)": (0.5, 0.2, 0.5),
    "(0.8,0,0.5)": (0.8, 0.0, 0.5),
    "(0,0,0.99)": (0.0, 0.0, 0.99),
}
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "runs" if "--write-runs" in sys.argv[1:] else "scratch", "bo-toeplitz")
LINES = []
INACC = []   # (status, marginal residual, most negative eigenvalue) of every SDP


def say(s=""):
    print(s)
    LINES.append(s)


# ---------- exact integrals in t = |z_0|^2, uniform on [0,1] under nu for a qubit ----------

def poly_mul(p, q):
    out = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


def poly_integral(p, lo, hi):
    return sum(c * (hi ** (k + 1) - lo ** (k + 1)) / (k + 1) for k, c in enumerate(p))


def weight_poly(N, j):
    """t^(N-j) (1-t)^j as coefficient list in t."""
    p = [Fraction(0)] * (N - j) + [Fraction(1)]
    one_minus = [Fraction(1), Fraction(-1)]
    for _ in range(j):
        p = poly_mul(p, one_minus)
    return p


def toeplitz_diag_exact(N, cost):
    """Diagonal of T_N(f) in the Dicke basis for f depending on t only (it is diagonal:
    f is invariant under the phase rotation of the second mode, which has distinct
    eigenvalues on the Dicke states).  Entry j: (N+1) C(N,j) int_0^1 f(t) t^(N-j)(1-t)^j dt."""
    half = Fraction(1, 2)
    out = []
    for j in range(N + 1):
        w = weight_poly(N, j)
        if cost == "absZ":          # |2t-1|
            lin = [Fraction(-1), Fraction(2)]
            p = poly_mul(lin, w)
            val = poly_integral(p, half, Fraction(1)) - poly_integral(p, Fraction(0), half)
        elif cost == "negabsZ":
            lin = [Fraction(-1), Fraction(2)]
            p = poly_mul(lin, w)
            val = -(poly_integral(p, half, Fraction(1)) - poly_integral(p, Fraction(0), half))
        elif cost == "Z2":          # (2t-1)^2
            sq = poly_mul([Fraction(-1), Fraction(2)], [Fraction(-1), Fraction(2)])
            val = poly_integral(poly_mul(sq, w), Fraction(0), Fraction(1))
        elif cost == "one":
            val = poly_integral(w, Fraction(0), Fraction(1))
        elif cost == "Z":
            val = poly_integral(poly_mul([Fraction(-1), Fraction(2)], w), Fraction(0), Fraction(1))
        else:
            raise ValueError(cost)
        out.append((N + 1) * comb(N, j) * val)
    return out


def toeplitz_diag_dist(N, sign):
    """f = sign * dist(P, |0>) = sign * sqrt(1-t): entries (N+1) C(N,j) B(N-j+1, j+3/2)."""
    out = []
    for j in range(N + 1):
        lb = lgamma(N - j + 1) + lgamma(j + 1.5) - lgamma(N + 2.5)
        out.append(sign * (N + 1) * comb(N, j) * exp(lb))
    return np.array(out)


# ---------- mode operators and marginals ----------

def mode_ops(N):
    """a_0^dag a_0, a_1^dag a_1, a_0^dag a_1 on the Dicke basis |j> = |N-j, j>."""
    n = N + 1
    n0 = np.diag([N - j for j in range(n)]).astype(float)
    n1 = np.diag([j for j in range(n)]).astype(float)
    a0d_a1 = np.zeros((n, n))
    for j in range(1, n):          # |N-j, j> -> sqrt(j) sqrt(N-j+1) |N-j+1, j-1>
        a0d_a1[j - 1, j] = sqrt(j * (N - j + 1))
    return n0, n1, a0d_a1


def condensate(N, z):
    z0, z1 = z
    return np.array([sqrt(comb(N, j)) * z0 ** (N - j) * z1 ** j for j in range(N + 1)], dtype=complex)


def marginal(G, N):
    n0, n1, a0d_a1 = mode_ops(N)
    r00 = np.trace(G @ n0) / N
    r11 = np.trace(G @ n1) / N
    r10 = np.trace(G @ a0d_a1) / N      # (Gamma^(1))_{10} = tr(Gamma a_0^dag a_1)/N
    return np.array([[r00, np.conj(r10)], [r10, r11]])


def bloch_to_rho(b):
    x, y, z = b
    return 0.5 * np.array([[1 + z, x - 1j * y], [x + 1j * y, 1 - z]])


# ---------- the level problem ----------

def level(Tdiag, N, sigma):
    """min tr(T G) over states G on Sym^N C^2 with one-body density sigma, for T diagonal in
    the Dicke basis.  Such T commute with the phase rotations e^{i phi dGamma(n_1)}, which
    multiply sigma_10 by e^{i phi}; so we may rotate sigma_10 to |sigma_10| >= 0.  Then the
    data are real, complex conjugation maps feasible G to feasible G with the same value, and
    averaging G with its conjugate shows a real symmetric minimiser exists."""
    n = N + 1
    sigma = np.array([[sigma[0, 0].real, abs(sigma[1, 0])], [abs(sigma[1, 0]), sigma[1, 1].real]])
    G = cp.Variable((n, n), symmetric=True)
    n0, n1, a0d_a1 = mode_ops(N)
    d = cp.diag(G)
    # tr(G A) = sum_{jk} G_jk A_kj, written elementwise (fast to compile)
    cons = [G >> 0, cp.sum(d) == 1,
            np.diag(n1) @ d / N == float(np.real(sigma[1, 1])),
            cp.sum(cp.multiply(G, a0d_a1.T)) / N == float(sigma[1, 0])]
    obj = cp.Minimize(np.asarray(Tdiag, dtype=float) @ d)
    prob = cp.Problem(obj, cons)
    prob.solve(solver=cp.CLARABEL, tol_gap_abs=SOLVER_TOL, tol_gap_rel=SOLVER_TOL,
               tol_feas=SOLVER_TOL)
    if prob.status not in ("optimal", "optimal_inaccurate"):
        raise RuntimeError(prob.status)
    Gv = G.value
    # independent feasibility check of the returned matrix
    res = np.abs(marginal(Gv, N) - sigma).max()
    neg = min(0.0, float(np.linalg.eigvalsh((Gv + Gv.conj().T) / 2).min()))
    INACC.append((prob.status, res, neg))
    assert res < 1e-6 and neg > -1e-6, (prob.status, res, neg)
    return float(prob.value), Gv


def level_complex(Tdiag, N, sigma):
    """The same problem with a complex Hermitian variable and no rotation (cross-check)."""
    n = N + 1
    G = cp.Variable((n, n), hermitian=True)
    n0, n1, a0d_a1 = mode_ops(N)
    cons = [G >> 0, cp.real(cp.trace(G)) == 1,
            cp.real(cp.trace(G @ n1)) / N == float(np.real(sigma[1, 1])),
            cp.trace(G @ a0d_a1) / N == complex(sigma[1, 0])]
    prob = cp.Problem(cp.Minimize(cp.real(cp.trace(np.diag(Tdiag) @ G))), cons)
    prob.solve(solver=cp.CLARABEL)
    return float(prob.value)


# ---------- roofs, moduli, error terms ----------

def roof(cost, b):
    x, y, z = b
    if cost == "absZ":
        return abs(z)
    if cost == "negabsZ":
        return -sqrt(max(0.0, 1 - x * x - y * y))
    if cost == "Z2":
        return z * z
    raise ValueError(cost)


OSC = {"absZ": 1.0, "negabsZ": 1.0, "Z2": 1.0}
LIP = {"absZ": 2.0, "negabsZ": 2.0, "Z2": 4.0}   # w.r.t. dist; see node, Check paragraph


def eps_N(N, lip, osc):
    """E min(lip*sqrt(X), osc), X = 1-U ~ Beta(1, N+1) (density (N+1)(1-x)^N), r = 2."""
    val, err = quad(lambda x: min(lip * sqrt(x), osc) * (N + 1) * (1 - x) ** N, 0, 1,
                    epsabs=1e-12, epsrel=1e-12, limit=200,
                    points=[min(1.0, (osc / lip) ** 2)])
    return val


def mhat(t, lip, osc):
    # m(h) = min(lip h, osc); m(sqrt t) = min(lip sqrt t, osc) is concave in t, so the
    # largest mean of m(d) under E d^2 <= t is m(sqrt t) (Jensen).
    return min(lip * sqrt(t), osc)


def main():
    warnings.filterwarnings("ignore", message="Solution may be inaccurate")
    rev = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT,
                         capture_output=True, text=True).stdout.strip()
    say("bo-toeplitz check; command: bin/light -- .venv/bin/python test/bo-toeplitz/check_bo_toeplitz.py")
    say(f"git HEAD {rev}; cvxpy {cp.__version__}, Clarabel; SDP tol {SOLVER_TOL}; slack {SLACK}")
    record = {"command": "bin/light -- .venv/bin/python test/bo-toeplitz/check_bo_toeplitz.py",
              "git": rev, "solver_tol": SOLVER_TOL, "slack": SLACK, "Ns": NS,
              "states": STATES, "q1": {}, "q2": [], "q3": [], "q4": []}

    # ----- Q1 self-tests -----
    say("\nQ1 self-tests")
    worst_marg = 0.0
    worst_lin = 0.0
    for N in [2, 5, 9]:
        for z in [(1, 0), (0.6, 0.8j), (np.cos(0.7), np.exp(0.3j) * np.sin(0.7))]:
            v = condensate(N, z)
            G = np.outer(v, v.conj())
            zz = np.array(z, dtype=complex)
            worst_marg = max(worst_marg, np.abs(marginal(G, N) - np.outer(zz, zz.conj())).max())
        one = toeplitz_diag_exact(N, "one")
        assert all(x == 1 for x in one), "T_N(1) != I"
        # T_N(y_Z) = (dGamma(Z) + tr Z)/(N+2): Dicke j has dGamma(Z) eigenvalue N - 2j.
        tz = toeplitz_diag_exact(N, "Z")
        assert all(tz[j] == Fraction(N - 2 * j, N + 2) for j in range(N + 1)), "Husimi mean"
    say(f"  max |marginal(|z;N>) - |z><z|| = {worst_marg:.2e}; T_N(1)=I and "
        f"T_N(y_Z)=(dG(Z)+trZ)/(N+2) hold exactly for N=2,5,9")
    assert worst_marg < 1e-12
    cross = 0.0
    for N in [4, 8]:
        for cost in ["absZ", "negabsZ"]:
            T = np.array([float(x) for x in toeplitz_diag_exact(N, cost)])
            rho = bloch_to_rho(STATES["(0.5,0.2,0.5)"])
            cross = max(cross, abs(level(T, N, rho)[0] - level_complex(T, N, rho)))
    say(f"  real reduction vs complex Hermitian SDP at Bloch (0.5,0.2,0.5), N=4,8: "
        f"max difference {cross:.1e}")
    assert cross < 1e-6
    record["q1"] = {"marginal_err": worst_marg, "T1_identity": True, "husimi_mean_exact": True,
                    "real_vs_complex": cross}

    # ----- Q2 bounds -----
    say("\nQ2 two-sided bounds (min over states of the slack; negative = violation)")
    worst = {k: float("inf") for k in "abcdef"}
    worst_ratio_lower = 0.0
    worst_ratio_upper = 0.0
    for cost in ["absZ", "negabsZ", "Z2"]:
        osc, lip = OSC[cost], LIP[cost]
        for N in NS:
            T = np.array([float(x) for x in toeplitz_diag_exact(N, cost)])
            theta = 1.0 / (N + 1)
            eps = eps_N(N, lip, osc)
            bN = theta * osc + mhat(theta, lip, osc)
            for name, b in STATES.items():
                rho = bloch_to_rho(b)
                lam = (1 - np.linalg.norm(b)) / 2
                L, _ = level(T, N, rho)
                R = roof(cost, b)
                bt = tuple(N * c / (N + 2) for c in b)
                Rtilde = roof(cost, bt)
                eta = (1 - 2 * lam) / (1 + N * lam)
                row = {"cost": cost, "N": N, "state": name, "L": L, "R": R,
                       "R_rho_tilde": Rtilde, "eps_N": eps, "b_N": bN, "eta_N": eta}
                worst["a"] = min(worst["a"], L - Rtilde)
                worst["b"] = min(worst["b"], R + eps - L)
                worst["c"] = min(worst["c"], L + bN - R)
                worst["d"] = min(worst["d"], L + eta * osc - R)
                if R - L < 0:
                    worst_ratio_lower = max(worst_ratio_lower, (L - R) / eps)
                else:
                    worst_ratio_upper = max(worst_ratio_upper, (R - L) / min(bN, eta * osc))
                # shifted marginal
                if (N + 2) * lam >= 1:
                    gam = ((N + 2) * rho - np.eye(2)) / N
                    U, _ = level(T, N, gam)
                    etat = (1 / lam - 2) / N
                    row.update({"U": U, "etatilde_N": etat})
                    worst["e"] = min(worst["e"], U - R, R - (U - eps - etat * osc))
                if cost == "Z2":
                    k, r = 2, 2
                    kap = 1.0
                    blp = min(2.0, 2 * k * (k - 1) * theta + 4 * r * k * (k - 1) / (N - 1)) \
                        if N > k else None
                    lo = -(2 * r * k / N) * kap
                    if blp is not None:
                        hi = (2 * r * k / N + blp) * kap
                        worst["f"] = min(worst["f"], (R - L) - lo, hi - (R - L))
                        row.update({"poly_lo": lo, "poly_hi": hi})
                record["q2"].append(row)
        say(f"  {cost}: done")
    for k, v in worst.items():
        say(f"  ({k}) smallest slack {v:+.3e}")
        assert v > -SLACK, f"inequality ({k}) violated"
    say(f"  largest (L-R)/eps_N when L>R: {worst_ratio_lower:.4f}; "
        f"largest (R-L)/min(b_N, eta_N osc) when R>=L: {worst_ratio_upper:.4f}")
    record["q2_worst_slack"] = worst
    record["q2_ratios"] = {"lower": worst_ratio_lower, "upper": worst_ratio_upper}

    # table at I/2 and one off-centre state for |y_Z|
    say("\n  |y_Z| table: N, L(I/2), eps_N, L((0.3,0,0.4)) - R, b_N, eta_N")
    for N in NS:
        rows = {r_["state"]: r_ for r_ in record["q2"] if r_["cost"] == "absZ" and r_["N"] == N}
        a, o = rows["I/2"], rows["(0.3,0,0.4)"]
        say(f"  {N:3d}  {a['L']:.6f}  {a['eps_N']:.6f}  {o['L'] - o['R']:+.6f}  "
            f"{o['b_N']:.6f}  {o['eta_N']:.6f}")

    # ----- Q3 exact LP at I/2 -----
    say("\nQ3 rho = I/2, f = |y_Z|: exact Dicke-diagonal LP vs SDP")
    worst_q3 = 0.0
    for N in NS + [7, 9, 11]:
        c = toeplitz_diag_exact(N, "absZ")
        # min sum p_j c_j, sum p_j = 1, sum p_j j = N/2: lower convex envelope at N/2
        target = Fraction(N, 2)
        best = None
        for i in range(N + 1):
            for k in range(i, N + 1):
                if i == k:
                    if i == target:
                        v = c[i]
                    else:
                        continue
                else:
                    if not (i <= target <= k):
                        continue
                    w = (target - i) / (k - i)
                    v = (1 - w) * c[i] + w * c[k]
                best = v if best is None or v < best else best
        sdp, _ = level(np.array([float(x) for x in c]), N, bloch_to_rho((0, 0, 0)))
        closed = Fraction(comb(N + 1, N // 2), 2 ** (N + 1)) if N % 2 == 0 else None
        worst_q3 = max(worst_q3, abs(float(best) - sdp))
        say(f"  N={N:2d}: LP exact {float(best):.10f}  SDP {sdp:.10f}  "
            + (f"C(N+1,N/2)/2^(N+1) = {float(closed):.10f} equal: {closed == best}" if closed is not None
               else f"c_(N-1)/2 = {float(c[(N - 1) // 2]):.10f} equal: {c[(N - 1) // 2] == best}"))
        record["q3"].append({"N": N, "lp_exact": str(best), "lp_float": float(best), "sdp": sdp,
                             "closed_form_even": str(closed) if closed is not None else None,
                             "closed_equal": (closed == best) if closed is not None
                             else (c[(N - 1) // 2] == best)})
    say(f"  largest |LP - SDP| = {worst_q3:.2e}")
    assert worst_q3 < 1e-6

    # ----- Q4 sharpness -----
    say("\nQ4 sharpness, f = +-dist(., |0>), rho_delta = diag(1-delta, delta)")
    for N in [4, 10, 30]:
        Edist = gamma(1.5) * gamma(N + 2) / gamma(N + 2.5)      # E sqrt(1-U), U~Beta(N+1,1)
        eps_plus = eps_N(N, 1.0, 1.0)                            # m(h) = h for dist
        theta = 1.0 / (N + 1)
        b_minus = theta + sqrt(theta)
        say(f"  N={N}: E sqrt(1-U) = {Edist:.8f}, eps_N(+dist) = {eps_plus:.8f}, "
            f"b_N(-dist) = {b_minus:.8f}, ratio {Edist / b_minus:.4f}")
        for delta in [1e-2, 1e-4, 1e-6]:
            rho = np.diag([1 - delta, delta]).astype(complex)
            out = {}
            for sign, label in [(1, "+dist"), (-1, "-dist")]:
                T = toeplitz_diag_dist(N, sign)
                L, _ = level(T, N, rho)
                R = delta if sign == 1 else -sqrt(delta)     # exact roofs (node, Check)
                out[label] = R - L
            say(f"     delta={delta:.0e}: R-L(+dist) = {out['+dist']:+.6f}  "
                f"R-L(-dist) = {out['-dist']:+.6f}")
            record["q4"].append({"N": N, "delta": delta, "E_sqrt": Edist, "eps_plus": eps_plus,
                                 "b_minus": b_minus, "RL_plus": out["+dist"],
                                 "RL_minus": out["-dist"]})
        assert abs(Edist - eps_plus) < 1e-9

    n_inacc = sum(1 for s_, _, _ in INACC if s_ != "optimal")
    say(f"\nSDPs solved: {len(INACC)}; flagged inaccurate by the solver: {n_inacc}; "
        f"largest marginal residual {max(r_ for _, r_, _ in INACC):.1e}; "
        f"most negative eigenvalue {min(n_ for _, _, n_ in INACC):.1e}")
    record["sdp_count"] = len(INACC)
    record["sdp_inaccurate"] = n_inacc
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "check.json"), "w") as fh:
        json.dump(record, fh, indent=1, default=str)
    with open(os.path.join(OUT, "check.txt"), "w") as fh:
        fh.write("\n".join(LINES) + "\n")
    say("\nall checks passed")


if __name__ == "__main__":
    sys.exit(main())
