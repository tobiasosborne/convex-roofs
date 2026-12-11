"""Which rays and flat-state bounds are visible at small dimensions?
Run from the repository root: bin/light -- .venv/bin/python -B src/mc-edge/edge.py
All inputs are finite complex isometries. Array order is (Alice, Bob) on each site.
"""
from pathlib import Path
import json
import subprocess

import numpy as np
from scipy.linalg import eigh, svd
from scipy.optimize import minimize
from scipy.special import xlogy


ROOT = Path(__file__).resolve().parents[2]
SEEDS = (2647, 4049)
SIZES = (4, 8, 12, 16)
FRACTIONS = (0.25, 0.5)
STARTS = 12
GTOL = 1e-8
FTOL = 1e-13
MAXITER = 160
SUPPORT_TOL = 1e-11


def haar(k, m, d, rng):
    if min(k, m, d) < 1 or d > k * m:
        raise ValueError("rank must be between 1 and the ambient dimension")
    raw = rng.standard_normal((k*m, d)) + 1j*rng.standard_normal((k*m, d))
    w, r = np.linalg.qr(raw)
    phases = np.diag(r)
    return w * (phases / np.abs(phases))


def entropy_gradient(b):
    """Entropy and ambient gradient for a normalised bipartite amplitude matrix."""
    values, u = eigh(b @ b.conj().T)
    values = np.maximum(values, 0.)
    entropy = -np.sum(xlogy(values, values)) / np.log(2)
    # The tangent space eliminates the constant identity term. The floor only
    # affects the gradient on singular directions of size below about 1e-15.
    logarithm = np.log2(np.maximum(values, 1e-30))
    return float(entropy), -2 * ((u * logarithm) @ u.conj().T) @ b


class RungMap:
    def __init__(self, w, k, pair=None):
        if k < 1 or w.ndim != 2 or w.shape[0] % k:
            raise ValueError("Alice dimension must divide the isometry height")
        if pair not in (None, "same", "conjugate"):
            raise ValueError("unknown pair orientation")
        if not np.allclose(w.conj().T @ w, np.eye(w.shape[1]), atol=1e-10, rtol=0):
            raise ValueError("columns must be orthonormal")
        self.w = w
        self.k = k
        self.m = w.shape[0] // k
        self.d = w.shape[1]
        self.v = None if pair is None else (w if pair == "same" else w.conj())

    def amplitude(self, x):
        if self.v is None:
            return (self.w @ x).reshape(self.k, self.m)
        a = self.w @ x.reshape(self.d, self.d) @ self.v.T
        return a.reshape(self.k, self.m, self.k, self.m).transpose(0, 2, 1, 3).reshape(self.k**2, self.m**2)

    def adjoint(self, b):
        if self.v is None:
            return self.w.conj().T @ b.ravel()
        a = b.reshape(self.k, self.k, self.m, self.m).transpose(0, 2, 1, 3).reshape(self.k*self.m, -1)
        return (self.w.conj().T @ a @ self.v.conj()).ravel()

    def sector(self):
        blocks = self.w.reshape(self.k, self.m, self.d)
        rows = [ (a.conj().T @ b).ravel() for a in blocks for b in blocks ]
        u, s, _ = svd(np.array(rows).T, full_matrices=False)
        return u[:, s > SUPPORT_TOL*s[0]]


def local_search(mapping, starts, sector=None):
    def project(x):
        return x if sector is None else x - sector @ (sector.conj().T @ x)

    def objective(packed):
        v = project(packed.view(np.complex128))
        length = np.linalg.norm(v)
        x = v / length
        value, g = entropy_gradient(mapping.amplitude(x))
        g = mapping.adjoint(g)
        g = project(g - x * np.vdot(x, g).real) / length
        return value, np.ascontiguousarray(g).view(float)

    best = None
    results = []
    for initial in starts:
        x = project(initial)
        if np.linalg.norm(x) < SUPPORT_TOL:
            continue
        x /= np.linalg.norm(x)
        result = minimize(objective, np.ascontiguousarray(x).view(float), jac=True,
                          method="L-BFGS-B", options=dict(ftol=FTOL, gtol=GTOL, maxiter=MAXITER))
        x = project(result.x.view(np.complex128))
        x /= np.linalg.norm(x)
        value, _ = entropy_gradient(mapping.amplitude(x))
        results.append(dict(bits=value, iterations=int(result.nit), converged=bool(result.success)))
        if best is None or value < best[0]:
            best = (value, x)
    if best is None:
        raise ValueError("no nonzero search direction in the requested subspace")
    return best, results


def flat_bounds(mapping):
    """Feasible PPT logarithmic field and an explicit orthonormal ensemble."""
    w, k, m, d = mapping.w, mapping.k, mapping.m, mapping.d

    def pt(x):
        return x.reshape(k, m, k, m).transpose(2, 1, 0, 3).reshape(k*m, k*m)

    p = w @ w.conj().T
    values, u = eigh(pt(p))
    a = (u * np.maximum(-values, 0.)) @ u.conj().T
    h, u = eigh(pt(a))
    weights = np.sum(abs(w.conj().T @ u)**2, axis=0) / d
    scale = max(float(h[-1]), np.linalg.norm(a, 2), 1e-15)
    trials = [float(weights @ np.log2(1 - z*h/scale)) for z in np.arange(16)/16]
    costs = []
    blocks = w.reshape(k, m, d)
    for block in blocks:
        _, basis = eigh(block.conj().T @ block)
        costs.append(np.mean([entropy_gradient(mapping.amplitude(v))[0] for v in basis.T]))
    return dict(ppt_lower=max(trials), basis_upper=float(min(costs)))


def draw(k, m, t, seed, starts_count=STARTS):
    d = int(t*k*m)
    rng = np.random.default_rng(np.random.SeedSequence([seed, k, m, d]))
    w = haar(k, m, d, rng)
    one = RungMap(w, k)

    def initial(size, count):
        return [rng.standard_normal(size) + 1j*rng.standard_normal(size) for _ in range(count)]

    (minimum, x), runs = local_search(one, initial(d, starts_count))
    row = dict(k=k, m=m, t=t, rank=d, seed=seed, single=minimum, single_runs=runs,
               bounds=flat_bounds(one))
    for orientation in ("same", "conjugate"):
        pair = RungMap(w, k, orientation)
        sector = pair.sector() if orientation == "conjugate" else None
        row["sector_dimension"] = 0 if sector is None else sector.shape[1]
        if sector is not None and sector.shape[1] == d*d:
            row[orientation] = None
            continue
        product = np.kron(x, x if orientation == "same" else x.conj())
        guesses = [product] + initial(d*d, starts_count)
        (val, v), runs = local_search(pair, guesses, sector)
        # If a pair looks cheaper, use its Schmidt factors as one-site starts.
        # This checks whether the single-site search merely missed a basin.
        if orientation == "same" and val < 2*minimum - 1e-7:
            left, singular, right = svd(v.reshape(d, d), full_matrices=False)
            candidates = [left[:, 0].copy(), right[0].copy()]
            (refined, refined_x), retries = local_search(one, candidates)
            row["one_site_recheck"] = dict(initial=minimum, apparent_pair=val,
                                           leading_schmidt_weight=float(singular[0]**2), starts=retries)
            if refined < minimum:
                minimum, x = refined, refined_x
                row["single"] = refined
                (trial, new_v), extra_runs = local_search(pair, [np.kron(x, x)])
                runs += extra_runs
                if trial < val:
                    val, v = trial, new_v
        row[orientation] = dict(bits=val, excess_vs_twice_single=val-2*minimum,
                                overlap=0. if sector is None else float(np.linalg.norm(sector.conj().T @ v)),
                                starts=runs)
    return row


if __name__ == "__main__":
    data = dict(question=__doc__.strip(), commit=subprocess.check_output(
        ["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, text=True).strip(),
        metadata=dict(seeds=SEEDS, sizes=SIZES, fractions=FRACTIONS, random_starts=STARTS,
                      gtol=GTOL, ftol=FTOL, maxiter=MAXITER, sector_relative_svd_tolerance=SUPPORT_TOL),
        rows=[])
    for k in (2, 3):
        for t in FRACTIONS:
            for m in SIZES:
                for seed in SEEDS:
                    data["rows"].append(draw(k, m, t, seed))
    (ROOT / "runs/mc-edge/search.json").write_text(json.dumps(data, indent=2) + "\n")
