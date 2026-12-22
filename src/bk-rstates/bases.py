"""Node bk-rstates: orthonormal bases on which functions are equal, and the maps used in its proofs.

Question: do the ingredients of the proofs have the stated properties, and what do the statements give for concrete
states of rank 4 and 6?
Commands: bin/light -- .venv/bin/pytest test/bk-rstates
          bin/light -- .venv/bin/python src/bk-rstates/bases.py      (writes runs/bk-rstates/examples.json)
"""
import json
import subprocess
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares


# ---------------------------------------------------------------- Statement 2, step 2: fermions over V
def fock(p):
    """Annihilation operators of p-1 fermionic modes, the parity, and Gamma(tau) for tau = diag(w^1, ..., w^(p-1))."""
    n = p - 1
    a = []
    for k in range(n):
        m = np.ones((1, 1))
        for j in range(n):
            m = np.kron(m, np.diag([1.0, -1.0]) if j < k else np.array([[0, 1.0], [0, 0]]) if j == k else np.eye(2))
        a.append(m)
    w = np.exp(2j * np.pi / p)
    parity, gamma = np.ones(1), np.ones(1, complex)
    for k in range(n):
        parity = np.kron(parity, [1.0, -1.0])
        gamma = np.kron(gamma, [1.0, w ** (k + 1)])
    return a, parity, gamma


def field(a, z):
    """c(z) = a*(z) + a(z)."""
    up = sum(zk * ak.conj().T for zk, ak in zip(z, a))
    return up + up.conj().T


# ---------------------------------------------------------------- Statement 4, step 1: points of R^3 to bases
def spinor(t):
    """A unit vector of C^2 whose Bloch vector is t."""
    x, y, z = t
    v = np.array([1 + z, x + 1j * y]) if z > 0 else np.array([x - 1j * y, 1 - z])
    return v / np.linalg.norm(v)


def directions(x, i):
    """The points t_ij of the unit sphere, j != i."""
    out, ri = [], np.linalg.norm(x[i])
    for j in range(len(x)):
        if j == i:
            continue
        rj = np.linalg.norm(x[j])
        if rj >= ri:
            out.append(x[j] / rj)
        else:
            u = (x[j] - x[i]) / np.linalg.norm(x[j] - x[i])
            out.append((x[i] - 2 * np.dot(x[i], u) * u) / ri)
    return out


def configuration_to_vectors(x):
    """Columns p_i in C^r: coefficients of the product over j != i of the linear forms that vanish at t_ij."""
    cols = []
    for i in range(len(x)):
        poly = np.ones(1, complex)
        for t in directions(x, i):
            a, b = spinor(t)
            poly = np.convolve(poly, [b, -a])  # b s - a t vanishes at (s, t) = (a, b)
        cols.append(poly / np.linalg.norm(poly))
    return np.array(cols).T


def configuration_to_basis(x):
    u, _, vh = np.linalg.svd(configuration_to_vectors(x))
    return u @ vh


# ---------------------------------------------------------------- solving for equal values
def unitary(x, n):
    m = x[: n * n].reshape(n, n) + 1j * x[n * n:].reshape(n, n)
    u, _, vh = np.linalg.svd(m)
    return u @ vh


def equal_basis(n, functions, seed, tries=20, tol=1e-10):
    """A unitary whose columns have equal values of each function; returns it with the residual and the starts used."""
    rng = np.random.default_rng(seed)

    def residual(x):
        u = unitary(x, n)
        vals = np.array([[f(u[:, i]) for i in range(n)] for f in functions])
        return (vals[:, 1:] - vals[:, :1]).ravel()

    for k in range(tries):
        sol = least_squares(residual, rng.normal(size=2 * n * n), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=300)
        err = float(np.max(np.abs(sol.fun)))
        if err < tol:
            return unitary(sol.x, n), err, k + 1
    return None, err, tries


# ---------------------------------------------------------------- examples
def random_state(rng, n, r):
    v = rng.normal(size=(n, r)) + 1j * rng.normal(size=(n, r))
    rho = v @ v.conj().T
    return rho / np.trace(rho).real


def entanglement(psi, da, db, q=1):
    """Entropy (q = 1, bits) or linear entropy (q = 2) of Alice's part."""
    s = np.linalg.svd(psi.reshape(da, db), compute_uv=False) ** 2
    s = s / s.sum()
    if q == 2:
        return float(1 - np.sum(s ** 2))
    s = s[s > 1e-300]
    return float(-np.sum(s * np.log2(s)))


def root(rho):
    w, u = np.linalg.eigh(rho)
    return u @ np.diag(np.sqrt(np.clip(w, 0, None))) @ u.conj().T


def examples():
    rng = np.random.default_rng(20261222)
    out = []
    for (da, db) in [(2, 2), (2, 3)]:
        n = da * db
        rho = random_state(rng, n, n)
        h = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
        h = (h + h.conj().T) / 2
        rt = root(rho)
        mean = np.trace(rho @ h).real
        m = rt @ (h - mean * np.eye(n)) @ rt
        ent = lambda e: entanglement(rt @ e, da, db)
        lin = lambda e: entanglement(rt @ e, da, db, 2)
        cases = [("energy and entanglement", [lambda e: (e.conj() @ m @ e).real, ent]),
                 ("weight and entanglement", [lambda e: np.linalg.norm(rt @ e) ** 2, ent])]
        # two functions that are not mean values: the entropy, and the mean of h minus the squared mean (the variance)
        def var(e):
            v = rt @ e
            v = v / np.linalg.norm(v)
            return (v.conj() @ h @ h @ v).real - (v.conj() @ h @ v).real ** 2
        cases.append(("variance of the energy and entanglement", [var, ent]))
        for name, fs in cases:
            u, err, starts = equal_basis(n, fs, seed=1)
            assert u is not None
            vec = rt @ u
            p = np.sum(np.abs(vec) ** 2, axis=0)
            psi = vec / np.sqrt(p)
            rebuilt = (psi * p) @ psi.conj().T
            out.append({
                "system": f"{da}x{db}", "rank": n, "equal": name, "members": n, "starts": starts,
                "residual": err, "error_of_mixture": float(np.linalg.norm(rebuilt - rho)),
                "weights": p.round(6).tolist(),
                "energy": [round(float((psi[:, i].conj() @ h @ psi[:, i]).real), 6) for i in range(n)],
                "energy_of_rho": round(float(mean), 6),
                "entanglement": [round(entanglement(psi[:, i], da, db), 6) for i in range(n)],
                "variance": [round(float(var(u[:, i])), 6) for i in range(n)],
            })
    return out


if __name__ == "__main__":
    root_dir = Path(__file__).resolve().parents[2]
    commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True, cwd=root_dir).stdout.strip()
    data = {"command": "bin/light -- .venv/bin/python src/bk-rstates/bases.py", "commit": commit,
            "status": "numerical", "seed": 20261222, "examples": examples()}
    (root_dir / "runs/bk-rstates/examples.json").write_text(json.dumps(data, indent=1) + "\n")
    for e in data["examples"]:
        print(e["system"], e["equal"], "residual %.1e mixture %.1e starts %d" % (e["residual"], e["error_of_mixture"], e["starts"]))
        print("   E", e["entanglement"], "\n   H", e["energy"], e["energy_of_rho"], "\n   p", e["weights"], "\n   V", e["variance"])
