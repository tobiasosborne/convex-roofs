"""Can a cost that was not designed around its contacts break Statements 4 and 5 of node qb-cooling?

Commands from the repository root (each under a minute; they are independent):
  nice -n 10 bin/light -- .venv/bin/python -u -B src/qubit/cooling/attack.py random 11
  nice -n 10 bin/light -- .venv/bin/python -u -B src/qubit/cooling/attack.py random 12
  nice -n 10 bin/light -- .venv/bin/python -u -B src/qubit/cooling/attack.py curves
Each writes runs/qubit/cooling/attack-<name>.json.

random SEED: 12 random polynomials of degree 4 with normal coefficients and random means, |r| < 0.6.
  The contacts are found from the warm law and then solved for, together with the supporting plane, from
  gap = 0, gradient = 0, sum w q = r. A trial counts only if the weights are positive and the gap is
  nonnegative on a grid; otherwise the search has not found the contact set, and the trial is reported
  as unresolved, not as a test. The matrices G_j are finite differences (error about 1e-6).
curves: a contact curve that is not planar, and a mean inside the hull of two contact circles.
Floating point; nothing is certified.
"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import fsolve, minimize

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from cooling import frame, grid, laplace_weight, tilt, warm, warm_band, warm_patches  # noqa: E402


def step(q, v):
    """The point reached from q along the great circle with tangent vector v."""
    u, w = frame(q)
    t = np.hypot(*v)
    return np.cos(t) * q + np.sinc(t / np.pi) * (v[0] * u + v[1] * w)


def gradient(F, q, e=1e-5):
    return np.array([F(step(q, (e, 0))) - F(step(q, (-e, 0))), F(step(q, (0, e))) - F(step(q, (0, -e)))]) / (2 * e)


def hessian(F, q, e=1e-3):
    a = lambda s, t: F(step(q, (s, t)))  # noqa: E731
    A = (a(e, 0) + a(-e, 0) - 2 * a(0, 0)) / e**2
    B = (a(0, e) + a(0, -e) - 2 * a(0, 0)) / e**2
    C = (a(e, e) + a(-e, -e) - a(e, -e) - a(-e, e)) / (4 * e**2)
    return np.array([[A, C], [C, B]])


def random_costs(seed):
    rng = np.random.default_rng(seed)
    powers = [(i, j, k) for i in range(5) for j in range(5) for k in range(5) if 1 <= i + j + k <= 4]
    P, _ = grid(120, 240)
    rows = []
    for trial in range(12):
        c = rng.normal(size=len(powers))
        f = lambda n: sum(a * n[..., 0]**i * n[..., 1]**j * n[..., 2]**k for a, (i, j, k) in zip(c, powers))  # noqa: E731
        r = rng.normal(size=3)
        r *= 0.6 * rng.random()**(1 / 3) / np.linalg.norm(r)
        s = None
        for tau in (0.3, 0.1, 0.03, 0.01):
            s = warm(f, r, tau, 120, 240, check=False, start=None if s is None else s["slope"] / tau)
        b = s["slope"]
        qs = []
        for i in rng.choice(len(P), 16, p=s["prob"]):
            q = P[i]
            for _ in range(2):
                q = step(q, minimize(lambda t: f(step(q, t)) - step(q, t) @ b, [0, 0], tol=1e-10).x)
            if all(np.linalg.norm(q - u) > 0.05 for u in qs):
                qs.append(q)
        near = np.argmin(np.stack([np.linalg.norm(P - q, axis=1) for q in qs]), 0)
        qs = [q for j, q in enumerate(qs) if s["prob"][near == j].sum() > 0.01]
        k = len(qs)
        row = dict(trial=trial, contacts=k)
        rows.append(row)
        if not 2 <= k <= 4:
            row["status"] = "unresolved"
            continue

        def unpack(x):
            Q = np.array([step(q, t) for q, t in zip(qs, x[:2 * k].reshape(k, 2))])
            b, a, w = x[2 * k:2 * k + 3], x[2 * k + 3], x[2 * k + 4:]
            return Q, b, a, w, lambda n: f(n) - n @ b - a

        def equations(x):
            Q, _, _, w, F = unpack(x)
            return np.concatenate([[v for q in Q for v in (F(q), *gradient(F, q))], w @ Q - r, [w.sum() - 1]])

        x = fsolve(equations, np.concatenate([np.zeros(2 * k), b, [(f(P) - P @ b).min()], np.ones(k) / k]), xtol=1e-13)
        Q, b0, a0, w, F = unpack(x)
        if np.abs(equations(x)).max() > 1e-8 or w.min() < 1e-3 or F(P).min() < -1e-7:
            row["status"] = "unresolved"
            continue
        H = float((w * np.log(w / [laplace_weight(hessian(F, q)) for q in Q])).sum())
        errors = {t: warm_patches(F, r, t, Q)["excess"] - np.log(1 / t) - H for t in (1e-4, 1e-5)}
        W = warm(f, r, 1e-3, 400, 800, check=False, start=b0 / 1e-3)
        row.update(status="tested", H=H, errors=errors,
                   whole_sphere_error_at_1e_3=float((W["price"] - a0 - b0 @ r) / 1e-3 - np.log(1e3) - H))
    return rows


def curves():
    rows = []
    h = lambda n: n[..., 2] - 0.3 * (n[..., 0]**2 - n[..., 1]**2)  # noqa: E731
    g = lambda n: h(n)**2 * (1 + 0.4 * n[..., 0])  # noqa: E731
    phi = 2 * np.pi * (np.arange(4000) + 0.5) / 4000
    c = 0.3 * np.cos(2 * phi)
    z = 2 * c / (1 + np.sqrt(1 + 4 * c * c))  # z = c (1 - z^2)
    s = np.sqrt(1 - z * z)
    C = np.stack([s * np.cos(phi), s * np.sin(phi), z], 1)
    dl = np.linalg.norm(np.roll(C, -1, 0) - np.roll(C, 1, 0), axis=1) / 2
    G = np.stack([-0.6 * C[:, 0], 0.6 * C[:, 1], np.ones(4000)], 1)
    G -= (G * C).sum(1)[:, None] * C
    gamma = 2 * (G**2).sum(1) * (1 + 0.4 * C[:, 0])
    r = np.array([0.1, 0.05, 0.02])
    b, _, D = tilt(C, dl / np.sqrt(8 * np.pi * gamma), r)
    for t in (1e-2, 1e-3):
        S = warm(g, r, t)
        rows.append(dict(example="non-planar curve", tau=t, D=D, error=S["price"] / t - 0.5 * np.log(1 / t) - D,
                         slope_error=float(np.abs(S["slope"] / t - b).max())))
    phi, R = 2 * np.pi * (np.arange(512) + 0.5) / 512, np.sqrt(0.75)
    C = np.concatenate([np.stack([R * np.cos(phi), R * np.sin(phi), 0 * phi + h], 1) for h in (0.5, -0.5)])
    r = np.array([0.3, 0.1, 0.2])
    _, _, D = tilt(C, np.full(1024, 2 * np.pi * R / 512 / np.sqrt(8 * np.pi * 2 * R * R)), r)
    for t in (1e-3, 1e-5):
        S = warm_band(lambda n: (n[:, 2]**2 - 0.25)**2, r, t, [0.5, -0.5])
        rows.append(dict(example="two circles, mean inside", tau=t, D=D, error=S["excess"] - 0.5 * np.log(1 / t) - D))
    return rows


if __name__ == "__main__":
    name = "-".join(sys.argv[1:])
    rows = curves() if sys.argv[1] == "curves" else random_costs(int(sys.argv[2]))
    commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    solver = hashlib.sha256(Path(__file__).with_name("cooling.py").read_bytes()).hexdigest()
    (ROOT / f"runs/qubit/cooling/attack-{name}.json").write_text(json.dumps(
        dict(command=f"src/qubit/cooling/attack.py {' '.join(sys.argv[1:])}", commit=commit, solver_sha256=solver, rows=rows), indent=1))
    for row in rows:
        print(row)
