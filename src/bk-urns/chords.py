"""Question: do Statements 1, 2(b), 4, 5 and 6 of node bk-chords hold on random and on the special states?
Command: bin/light -- .venv/bin/python src/bk-urns/chords.py      (writes runs/bk-urns/chords.json)
Floating point, seed 1.
"""
import json, math, pathlib, subprocess, sys
import numpy as np
from scipy.linalg import null_space
from scipy.optimize import linprog
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from bosons import Bosons, PAULI, random_hermitian, herm_basis, spin, funcm, mean


def chord_ensemble(B, G):
    """Points v (6 x 3) and weights of the chord preparation; refuses a pure density."""
    if B.d != 2: raise ValueError("chords need a qubit")
    S = [B.avg(s) for s in PAULI]; r = np.array([mean(G, s) for s in S]); g = 1 - r @ r
    if g < 1e-12: raise ValueError("|r| = 1: the state is a condensate")
    C = np.array([[mean(G, (a @ b + b @ a) / 2) for b in S] for a in S]) - np.outer(r, r)
    w, V = np.linalg.eigh(C); w = np.clip(w, 0, None); pts, ps = [], []
    for k in range(3):
        e = V[:, k]; b = r @ e; q = math.sqrt(b * b + g); t1, t2 = -b + q, b + q
        pts += [r + t1 * e, r - t2 * e]; ps += [w[k] / w.sum() * t2 / (t1 + t2), w[k] / w.sum() * t1 / (t1 + t2)]
    return np.array(pts), np.array(ps), r, C


def lune_state(N, s):
    """Statement 5: the common vector of {n1.J <= m0} and {n2.J <= -m0}, in the basis of spin(N)."""
    if N < 2 or not 0 < s < np.pi / 2: raise ValueError("need N >= 2 and 0 < s < pi/2")
    Jx, Jy, Jz = spin(N); m0 = (N % 2) / 2; c, t = math.cos(s), math.sin(s); rows = []
    for A, m in ((c * Jx + t * Jy, m0), (-c * Jx + t * Jy, -m0)):
        w, V = np.linalg.eigh(A); rows.append(V[:, w > m + 1e-6].conj().T)
    K = null_space(np.vstack(rows), rcond=1e-11)
    if K.shape[1] != 1: raise RuntimeError("the common space is not one-dimensional")
    return K[:, 0], m0


def lune_bound(N, s):
    """(<Zbar^2> in the state, lower bound for E Z^2 over preparations in the lune, both in closed arithmetic from r_y)."""
    g, m0 = lune_state(N, s); j = N / 2; J = spin(N); ev = lambda A: float(np.real(g.conj() @ A @ g))
    ry = ev(J[1]) / j; c0 = m0 / j; c, t = math.cos(s), math.sin(s)
    # Z^2 = 1 - X^2 - Y^2, |Y| = -Y, X^2 <= (c0 + |Y| t)^2/c^2 <= (c0^2 + (2 c0 t + t^2)|Y|)/c^2, Y^2 <= |Y|, E|Y| = -r_y
    return ev(J[2] @ J[2]) / j ** 2, 1 - c0 ** 2 / c ** 2 - (1 + (2 * c0 * t + t * t) / c ** 2) * abs(ry), ry


def three_point(rng, cases):
    """Largest left minus right side of (three) over random a, c and cubic hinges, relative to the size of phi."""
    c = rng.random(cases); a = (1 - c) * rng.random(cases); k = rng.uniform(-1, 1, cases); sg = rng.choice([-1, 1], cases)
    f = lambda x: np.maximum(sg * x - k, 0) ** 3
    return float((((f(a + c) + f(a - c)) / 2 - (1 - a) * f(0) - a * f(1.0) - c * c / 2 * (f(1.0) + f(-1.0) - 2 * f(0))) / (f(1.0) + f(-1.0) + 1e-300)).max())


def main(seed=1):
    rng = np.random.default_rng(seed); out = dict(node="bk-chords", status="numerical", seed=seed)
    worst = 0.0; n = 0
    for N in (1, 2, 3, 4, 7, 10):
        B = Bosons(2, N)
        for _ in range(60):
            G = B.random_pure(rng)
            if N == 1 or rng.random() < .5: G = 0.6 * G + 0.4 * B.random_pure(rng)
            pts, ps, r, C = chord_ensemble(B, G); g = 1 - r @ r; P = (pts.T * ps) @ pts - np.outer(r, r)
            worst = max(worst, float(np.abs(C / (1 + 2 / (N * g)) - P).max()), float(np.abs(ps @ pts - r).max()), float(np.abs((pts ** 2).sum(1) - 1).max())); n += 1
    out["statement1"] = dict(states=n, N=[1, 2, 3, 4, 7, 10], largest_deviation=worst)
    # Statement 2(b) against a linear programme on sphere points
    k = np.arange(4000) + .5; z = 1 - 2 * k / 4000; ph = np.pi * (1 + 5 ** .5) * k; S = np.array([np.sqrt(1 - z * z) * np.cos(ph), np.sqrt(1 - z * z) * np.sin(ph), z]).T; dev = []
    for _ in range(10):
        M = rng.normal(size=(3, 3)); M = M + M.T; kk = rng.normal(size=3); r = rng.normal(size=3); r *= rng.random() / np.linalg.norm(r)
        f = np.einsum('ij,jk,ik->i', S, M, S) + S @ kk; lp = linprog(f, A_eq=np.vstack([S.T, np.ones(len(S))]), b_eq=np.append(r, 1), method="highs").fun
        dev.append(lp - (r @ M @ r + kk @ r + (1 - r @ r) * np.linalg.eigvalsh(M)[0]))
    out["statement2b"] = dict(cases=10, sphere_points=4000, lp_minus_formula_min=float(min(dev)), lp_minus_formula_max=float(max(dev)))
    out["statement4_inequality"] = dict(cases=10 ** 6, largest_relative_excess=three_point(rng, 10 ** 6))
    # Statement 4 on states: the coin toss against random hinges
    B = Bosons(2, 2); bad = -9.0
    for _ in range(300):
        l = rng.random(); l = max(l, 1 - l); g = np.zeros(3, complex); g[B.index[(2, 0)]] = math.sqrt(l); g[B.index[(0, 2)]] = math.sqrt(1 - l); G = np.outer(g, g.conj())
        R, S2 = 2 * l - 1, 2 * math.sqrt(l * (1 - l)); nn = rng.normal(size=3); nn /= np.linalg.norm(nn); c = rng.uniform(-1, 1); f = lambda x: np.maximum(x - c, 0) ** 3
        bad = max(bad, (f(R * nn[2] + S2 * nn[0]) + f(R * nn[2] - S2 * nn[0])) / 2 - mean(G, funcm(f, B.avg(sum(a * b for a, b in zip(nn, PAULI))))))
    out["statement4_states"] = dict(cases=300, largest_excess=float(bad))
    rows = []
    for N in (2, 3, 4, 5, 6, 7, 8, 20):
        for s in (0.1, 0.03, 0.01, 0.003):
            q, b, ry = lune_bound(N, s); rows.append(dict(N=N, s=s, r_y=ry, bosons_Z2=q, least_E_Z2_in_lune_at_least=b, no_preparation=bool(b > q)))
    out["statement5"] = rows
    # Statement 6
    B = Bosons(3, 4); T = herm_basis(3); G = B.random_pure(rng); s6 = sum(mean(G, B.avg(t) @ B.avg(t)) for t in T)
    occ = (2, 1, 1); g = np.zeros(B.dim); g[B.index[occ]] = 1; G = np.outer(g, g); p = np.array(occ) / 4; d6 = 0.0
    th = 2 * np.pi * rng.random((200000, 3)); psi = np.sqrt(p) * np.exp(1j * th); mc = 0.0
    for _ in range(20):
        A = random_hermitian(3, rng); M = B.avg(A); m = float(np.real(np.diag(A)) @ p); e2 = m * m + 2 * sum(p[i] * p[k] * abs(A[i, k]) ** 2 for i in range(3) for k in range(i))
        d6 = max(d6, abs(mean(G, M @ M) - e2 - sum((p[i] + p[k]) * abs(A[i, k]) ** 2 for i in range(3) for k in range(i)) / 4))
        mc = max(mc, abs(float((np.einsum('ki,ij,kj->k', psi.conj(), A, psi).real ** 2).mean()) - e2) / np.linalg.norm(A) ** 2)
    B2 = Bosons(3, 2); l = rng.random(3); l /= l.sum(); g = np.zeros(B2.dim)
    for i in range(3): o = [0, 0, 0]; o[i] = 2; g[B2.index[tuple(o)]] = math.sqrt(l[i])
    G = np.outer(g, g); d62 = 0.0; sg = np.array([[1, a, b] for a in (1, -1) for b in (1, -1)]) * np.sqrt(l)
    for _ in range(50):
        A = random_hermitian(3, rng); M = B2.avg(A); ex = mean(G, M @ M) - float((np.einsum('ki,ij,kj->k', sg, A, sg).real ** 2).mean()); D = np.real(np.diag(A))
        fo = l @ D ** 2 - (l @ D) ** 2 + sum((math.sqrt(l[i]) - math.sqrt(l[k])) ** 2 / 2 * A[i, k].imag ** 2 + ((math.sqrt(l[i]) + math.sqrt(l[k])) ** 2 / 2 - 4 * l[i] * l[k]) * A[i, k].real ** 2 for i in range(3) for k in range(i))
        d62 = max(d62, abs(ex - fo))
    out["statement6"] = dict(sum_rule_d3_N4=s6, expected=1 + 2 / 4, occupation_formula_deviation=d6, phases_monte_carlo_deviation=mc, two_bosons_formula_deviation=d62)
    return out


if __name__ == "__main__":
    out = main(); out["commit"] = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
    out["command"] = "bin/light -- .venv/bin/python src/bk-urns/chords.py"
    pathlib.Path("runs/bk-urns/chords.json").write_text(json.dumps(out, indent=1) + "\n")
    for k, v in out.items():
        if k != "statement5": print(k, v)
    for r in out["statement5"]: print(r)
