"""Question: do the nearest pairs of node bk-urns, Statement 1, rebuild random boson states, and do Statements 2, 3, 5 hold for the
preparations they give? Greedy iteration of Statement 1(b), then nonnegative least squares on the pairs found.
Command: bin/light -- .venv/bin/python src/bk-urns/nearest.py d N seed      (writes runs/bk-urns/nearest-d<d>-N<N>-s<seed>.json)
"""
import json, math, subprocess, sys, time, pathlib
import numpy as np
from scipy.optimize import nnls
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from bosons import Bosons, random_hermitian, funcm, mean


def pairs_for(B, G, rng, steps, tol=1e-7, budget=1e9):
    """Greedy steps with equal weights (errors[k] = ||T_k - G||_2), then weights by nonnegative least squares over all pairs found,
    adding pairs for the residual until it is below tol. Returns pairs, weights, errors, final residual."""
    D = B.dim; S = []; P = []; err = []; T = np.eye(D) / D; t0 = time.time()

    def add(X):
        w, V = np.linalg.eigh(X); u, Phi = B.nearest(V[:, 0], rng, starts=24, steps=200)
        K = np.outer(B.condensate(u), Phi.conj()); K = (K + K.conj().T) / 2; P.append((u, Phi)); S.append(K)
    for k in range(1, steps + 1):
        add(T - G); T = S[0] if k == 1 else T + (S[-1] - T) / k; err.append(float(np.linalg.norm(T - G)))
    vec = lambda M: np.concatenate([M.real.ravel(), M.imag.ravel()])
    while True:
        A = np.array([vec(K) for K in S]).T; big = 1e3
        p, _ = nnls(np.vstack([A, big * np.ones(A.shape[1])]), np.append(vec(G), big), maxiter=20000)
        T = sum(q * K for q, K in zip(p, S)); res = float(np.linalg.norm(T - G))
        if res < tol or time.time() - t0 > budget: break
        keep = [i for i in range(len(p)) if p[i] > 0]; P[:] = [P[i] for i in keep]; S[:] = [S[i] for i in keep]
        R = (T - G) / max(res, 1e-300)
        for _ in range(3):
            add(R + 0.0 * R); Z = random_hermitian(D, rng); add(R + 0.2 * Z / np.linalg.norm(Z))
    keep = p > 1e-12
    return [q for q, k in zip(P, keep) if k], p[keep] / p[keep].sum(), err, res


def window(B, G, us, p, As):
    """For each A: (<Abar^2> - E<A>^2) / ((2/N) E Var(A)), which Statement 3 puts in [0, 1]."""
    out = []
    for A in As:
        a = np.einsum('ki,ij,kj->k', us.conj(), A, us).real; a2 = np.einsum('ki,ij,kj->k', us.conj(), A @ A, us).real
        M = B.avg(A); out.append((mean(G, M @ M) - p @ a ** 2) / (2 / B.N * (p @ (a2 - a ** 2))))
    return np.array(out)


def main(d, N, seed):
    rng = np.random.default_rng(seed); B = Bosons(d, N); G = B.random_pure(rng)
    P, p, err, res = pairs_for(B, G, rng, 200, budget=35.0)
    us = np.array([u for u, _ in P]); rho = B.density(G)
    # Statement 2 and the nearest property on random unit vectors
    V = rng.normal(size=(4000, d)) + 1j * rng.normal(size=(4000, d)); V /= np.linalg.norm(V, axis=1)[:, None]; CV = B.condensate(V)
    over = max(float(np.abs(CV.conj() @ Phi).max()) for _, Phi in P)
    As = [random_hermitian(d, rng) for _ in range(300)]
    w = window(B, G, us, p, As)
    dens = float(np.linalg.norm(np.einsum('k,ki,kj->ij', p, us, us.conj()) - rho))
    # Statement 5 for cos(t x + s): || ||_k = |t|^k
    r5 = 0.0; r5b = -9.0
    for A in As[:60]:
        ev = np.linalg.eigvalsh(A); De = ev[-1] - ev[0]; M = B.avg(A); a = np.einsum('ki,ij,kj->k', us.conj(), A, us).real
        for t in (0.5, 1, 2, 4):
            s = rng.uniform(0, 2 * np.pi); f = lambda x: np.cos(t * x + s)
            diff = mean(G, funcm(f, M)) - p @ f(a); r5 = max(r5, abs(diff) / (math.e / 4 * De ** 2 / N * t * t))
        c = 0.5 * (ev[0] + ev[-1]); t = 0.98 * np.pi / 2 / (De / 2); f = lambda x: -np.cos(t * (x - c))   # convex on the interval
        diff = mean(G, funcm(f, M)) - p @ f(a); r5b = max(r5b, -diff / ((2 * math.e + 1) / 8 * (De * De / N) ** 1.5 * t ** 3))
    bound = [(math.sqrt(B.dim) + 1) / math.sqrt(k) for k in range(1, 201)]
    return dict(node="bk-urns", status="numerical", d=d, N=N, seed=seed, pairs=len(p), residual=res, density_error=dens,
                greedy_error_k={str(k): err[k - 1] for k in (1, 10, 50, 200)}, greedy_over_bound_max=max(e / b for e, b in zip(err, bound)),
                largest_overlap_on_4000_random_unit_vectors=over, window_min=float(w.min()), window_max=float(w.max()), observables=len(As),
                statement5a_ratio_max=float(r5), statement5b_ratio_max=float(r5b))


if __name__ == "__main__":
    d, N, seed = map(int, sys.argv[1:4]); out = main(d, N, seed)
    out["commit"] = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
    out["command"] = f"bin/light -- .venv/bin/python src/bk-urns/nearest.py {d} {N} {seed}"
    path = pathlib.Path("runs/bk-urns") / f"nearest-d{d}-N{N}-s{seed}.json"; path.write_text(json.dumps(out, indent=1) + "\n"); print(json.dumps(out, indent=1))
