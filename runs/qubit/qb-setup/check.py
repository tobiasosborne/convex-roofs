"""qb-setup: do preparations, measurements, rank-two supports and product points behave as stated?

Questions checked (node nodes/qb-setup.md):
  S1  the spectrum (1 +- |r|)/2, the two-point law along r, and the point mass at a pure state;
      four points can be needed: for f = squared distance to the nearest vertex of a regular
      tetrahedron, an LP at the centre over a Fibonacci grid plus the vertices puts weight 1/4 on each;
  S2  ensembles of a full-rank qubit state <-> rank-one measurements on the purifying partner:
      the partner measures F_i = M_i^T (transpose in the eigenbasis), sqrt(rho) M_i sqrt(rho) = p_i P_i,
      also at I/2 where M_i = 2 p_i P_i and the mean is zero; for the Bell pair, measuring P_{+y}
      on the partner prepares P_{-y}, and measuring P_{+y}^T = P_{-y} prepares P_{+y};
  S3  ensembles of a rank-two state of C^3 x C^3 lie on the rays of its support, and in a
      basis of the support they are laws on the Bloch sphere with the right mean;
  S4  product points of two-dimensional supports: two qubits (two, one, all), C^2 x C^3
      (an exact example with none: every ray keeps weight at least 1/4 outside
      its largest Schmidt term) and random supports. For a random plane of C^2 x C^3 or C^3 x C^3
      (as stored, in binary floating point) the coefficient vectors (s^2, st, t^2) of all its 2x2
      minors span C^3 when their third singular value exceeds a bound on its rounding error; then
      no ray is a product. The smallest weight seen on a grid plus a local search is an UPPER
      bound on the least weight over the plane, and is reported as observed.
Command from the repository root:
  bin/light -- .venv/bin/python -B runs/qubit/qb-setup/check.py
Writes runs/qubit/qb-setup/check.json. Seed 50921. Floating point throughout.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize
from scipy.stats import unitary_group

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src/qubit/symmetry"))
import ball  # noqa: E402

SEED = 50921
rng = np.random.default_rng(SEED)
out = {"seed": SEED, "command": "bin/light -- .venv/bin/python -B runs/qubit/qb-setup/check.py"}
try:
    out["commit"] = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "HEAD"], capture_output=True,
                                   text=True).stdout.strip()
except Exception:  # noqa: BLE001
    out["commit"] = "unknown"


def random_ball(rng, rmax=0.95):
    v = rng.normal(size=3)
    return v / np.linalg.norm(v) * rmax * rng.uniform() ** (1 / 3)


def random_decomposition(rho, m, rng):
    """fd-ensembles Statement 2, Eq. (fd-finite): sqrt(p_i) z_i = sum_a conj(U_ia) sqrt(s_a) e_a."""
    s, E = np.linalg.eigh(rho)
    keep = s > 1e-12
    s, E = s[keep], E[:, keep]
    U = unitary_group.rvs(m, random_state=rng)
    W = np.conj(U[:, : len(s)]) * np.sqrt(s)  # rows i, columns a
    vecs = W @ E.T  # row i: sqrt(p_i) z_i
    p = np.sum(np.abs(vecs) ** 2, axis=1)
    return p, vecs / np.sqrt(p)[:, None]


# ---------------------------------------------------------------- S1
err_spec, err_two, err_pure = 0.0, 0.0, 0.0
for _ in range(50):
    r = random_ball(rng)
    ev = np.linalg.eigvalsh(ball.state(r))
    R = np.linalg.norm(r)
    err_spec = max(err_spec, np.max(np.abs(ev - np.array([(1 - R) / 2, (1 + R) / 2]))))
    u = r / R
    pts, wts = np.array([u, -u]), np.array([(1 + R) / 2, (1 - R) / 2])
    err_two = max(err_two, np.max(np.abs(wts @ pts - r)))
    # pure state: E|n - r|^2 = 2 - 2 r.E n; any law with mean r on the sphere has it zero
    n = u
    law = rng.dirichlet(np.ones(4))
    pts4 = np.array([ball.ray_bloch(ball.vector(n) + 1e-1 * rng.normal(size=2)) for _ in range(4)])
    mean = law @ pts4
    err_pure = max(err_pure, abs(law @ np.sum((pts4 - n) ** 2, axis=1) - (2 - 2 * n @ mean)))
out["S1"] = {"cases": 50, "spectrum_max_error": err_spec, "two_point_mean_max_error": err_two,
             "spread_identity_max_error": err_pure}
# four points can be needed: the tetrahedron cost
tet = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(3)
tet_cost = lambda P: np.min(np.sum((P[:, None, :] - tet[None]) ** 2, axis=2), axis=1)  # noqa: E731
grid_t = np.vstack([tet, ball.fibonacci_sphere(2000)])
val_t, x_t = ball.lp_roof(grid_t, tet_cost(grid_t), np.zeros(3))
out["S1"]["tetrahedron"] = {"lp_value_at_centre": float(val_t), "vertex_weights": [float(w) for w in x_t[:4]],
                            "weight_off_vertices": float(x_t[4:].sum())}

# ---------------------------------------------------------------- S2
err_meas, err_rank, err_prep, err_centre = 0.0, 0.0, 0.0, 0.0
for case in range(40):
    r = np.zeros(3) if case < 10 else random_ball(rng)
    rho = ball.state(r)
    m = int(rng.integers(2, 7))
    p, Z = random_decomposition(rho, m, rng)
    s, E = np.linalg.eigh(rho)
    rinv = E @ np.diag(s ** -0.5) @ E.conj().T
    M = [pi * rinv @ np.outer(z, z.conj()) @ rinv for pi, z in zip(p, Z)]
    err_meas = max(err_meas, np.max(np.abs(sum(M) - np.eye(2))))
    err_rank = max(err_rank, max(np.linalg.svd(Mi, compute_uv=False)[1] for Mi in M))
    # measure M_i^T (transpose in the eigenbasis) on the partner of Psi = sum sqrt(s_a) e_a x e_a
    Psi = sum(np.sqrt(s[a]) * np.kron(E[:, a], E[:, a]) for a in range(2))
    for pi, z, Mi in zip(p, Z, M):
        Mt = E @ (E.conj().T @ Mi @ E).T @ E.conj().T
        joint = np.kron(np.eye(2), Mt) @ np.outer(Psi, Psi.conj())
        cond = joint.reshape(2, 2, 2, 2).trace(axis1=1, axis2=3)
        err_prep = max(err_prep, np.max(np.abs(cond - pi * np.outer(z, z.conj()))))
    if case < 10:
        nvec = np.array([ball.ray_bloch(z) for z in Z])
        err_centre = max(err_centre, np.max(np.abs(p @ nvec)),
                         max(np.max(np.abs(Mi - 2 * pi * np.outer(z, z.conj()))) for pi, z, Mi in zip(p, Z, M)))
# Bell pair (|00> + |11>)/sqrt2: measure F on the partner, read the first qubit
bell = np.array([1, 0, 0, 1]) / np.sqrt(2)
Ppy = ball.state(np.array([0, 1.0, 0]))
Pmy = ball.state(np.array([0, -1.0, 0]))
def prepared(F):
    joint = np.kron(np.eye(2), F) @ np.outer(bell, bell.conj())
    cond = joint.reshape(2, 2, 2, 2).trace(axis1=1, axis2=3)
    return ball.bloch(cond), float(np.trace(cond).real)
bell_out = {"measure_P+y_prepares": prepared(Ppy)[0].tolist(), "measure_P+y_probability": prepared(Ppy)[1],
            "measure_P+y_transpose_prepares": prepared(Ppy.T)[0].tolist(),
            "P+y_transpose_equals_P-y": float(np.max(np.abs(Ppy.T - Pmy)))}
out["S2"] = {"bell_y_example": bell_out, "cases": 40, "centre_cases": 10, "sum_of_effects_max_error": err_meas,
             "second_singular_value_max": err_rank, "prepared_state_max_error": err_prep,
             "centre_mean_and_effect_max_error": err_centre}

# ---------------------------------------------------------------- S3
err_out, err_unit, err_mean, err_rot = 0.0, 0.0, 0.0, 0.0
for _ in range(30):
    G = rng.normal(size=(9, 2)) + 1j * rng.normal(size=(9, 2))
    U, _ = np.linalg.qr(G)  # isometry C^2 -> V in C^3 x C^3
    r = random_ball(rng)
    big = U @ ball.state(r) @ U.conj().T
    p, Zs = random_decomposition(big, int(rng.integers(2, 8)), rng)
    Pi = U @ U.conj().T
    err_out = max(err_out, max(np.linalg.norm(z - Pi @ z) for z in Zs))
    ns = np.array([ball.ray_bloch(U.conj().T @ z) for z in Zs])
    err_unit = max(err_unit, np.max(np.abs(np.linalg.norm(ns, axis=1) - 1)))
    err_mean = max(err_mean, np.max(np.abs(p @ ns - r)))
    # another basis of V: U W. Bloch vectors rotate by the same rotation for every point.
    W = unitary_group.rvs(2, random_state=rng)
    O = np.array([[np.trace(W.conj().T @ Pa @ W @ Pb).real / 2 for Pb in ball.PAULI] for Pa in ball.PAULI])
    ns2 = np.array([ball.ray_bloch((U @ W).conj().T @ z) for z in Zs])
    err_rot = max(err_rot, np.max(np.abs(ns2 - ns @ O)), abs(np.linalg.det(O) - 1))
out["S3"] = {"cases": 30, "space": "C^3 x C^3", "distance_from_support_max": err_out,
             "unit_length_max_error": err_unit, "mean_max_error": err_mean,
             "change_of_basis_is_a_rotation_max_error": err_rot}


# ---------------------------------------------------------------- S4
def min_nonproduct_weight(U, dA, dB, rng, grid=4000):
    pts = ball.fibonacci_sphere(grid)
    vals = [ball.nonproduct_weight(U @ ball.vector(n), dA, dB) for n in pts]
    best = pts[int(np.argmin(vals))]
    th, ph = np.arccos(np.clip(best[2], -1, 1)), np.arctan2(best[1], best[0])

    def obj(x):
        v = np.array([np.cos(x[0] / 2), np.exp(1j * x[1]) * np.sin(x[0] / 2)])
        return ball.nonproduct_weight(U @ v, dA, dB)
    res = minimize(obj, [th, ph], method="Nelder-Mead", options={"xatol": 1e-12, "fatol": 1e-15})
    return min(res.fun, min(vals))


k00, k01, k10, k11 = np.eye(4)
s4 = {}
# two distinct: span{00, 11}; double: span{00, (01+10)/sqrt2}; all: span{00, 01}
for name, cols in {"two_distinct": [k00, k11], "double": [k00, (k01 + k10) / np.sqrt(2)],
                   "all_products": [k00, k01]}.items():
    U = np.column_stack(cols).astype(complex)
    S = ball.support_form(U)
    disc = S[0, 1] ** 2 - S[0, 0] * S[1, 1]
    entry = {"q_matrix_max_abs": float(np.max(np.abs(S))), "discriminant_abs": float(abs(disc))}
    try:
        entry["root_concurrences"] = [float(ball.pure_concurrence(U @ v)) for v in ball.product_rays(U)]
        entry["verdict"] = "two roots with multiplicity"
    except ball.AllProducts:
        entry["verdict"] = "all products (q_V exactly zero)"
    s4[name] = entry
# random two-qubit supports: two distinct product rays, of zero concurrence
worst, mindisc = 0.0, np.inf
for _ in range(100):
    U, _ = np.linalg.qr(rng.normal(size=(4, 2)) + 1j * rng.normal(size=(4, 2)))
    S = ball.support_form(U)
    mindisc = min(mindisc, abs(S[0, 1] ** 2 - S[0, 0] * S[1, 1]))
    worst = max(worst, max(ball.nonproduct_weight(U @ v, 2, 2) for v in ball.product_rays(U)))
s4["random_two_qubit"] = {"cases": 100, "root_nonproduct_weight_max": worst,
                          "smallest_discriminant_abs": float(mindisc)}
# C^2 x C^3: span{(|00>+|11>)/sqrt2, (|01>+|12>)/sqrt2}: no product ray; least nonproduct weight 1/4
e = np.eye(6)
idx = lambda i, j: 3 * i + j  # noqa: E731
U = np.column_stack([(e[idx(0, 0)] + e[idx(1, 1)]) / np.sqrt(2), (e[idx(0, 1)] + e[idx(1, 2)]) / np.sqrt(2)])
s4["none_2x3_example"] = {"min_nonproduct_weight": float(min_nonproduct_weight(U, 2, 3, rng)),
                          "predicted": 0.25}
def minor_certificate(U, dA, dB):
    """Coefficients (s^2, st, t^2) of every 2x2 minor of s Z1 + t Z2; their third singular value and an
    upper bound on its rounding error (Weyl: |sigma_3 - fl(sigma_3)| <= ||C - fl(C)||_F + SVD error)."""
    Z1, Z2 = U[:, 0].reshape(dA, dB), U[:, 1].reshape(dA, dB)
    rows, mags = [], []
    for i in range(dA):
        for j in range(i + 1, dA):
            for k in range(dB):
                for l in range(k + 1, dB):
                    a, b = (Z1[i, k], Z2[i, k]), (Z1[j, l], Z2[j, l])
                    c, d = (Z1[i, l], Z2[i, l]), (Z1[j, k], Z2[j, k])
                    rows.append([a[0] * b[0] - c[0] * d[0],
                                 a[0] * b[1] + a[1] * b[0] - c[0] * d[1] - c[1] * d[0],
                                 a[1] * b[1] - c[1] * d[1]])
                    mags.append([abs(a[0] * b[0]) + abs(c[0] * d[0]),
                                 abs(a[0] * b[1]) + abs(a[1] * b[0]) + abs(c[0] * d[1]) + abs(c[1] * d[0]),
                                 abs(a[1] * b[1]) + abs(c[1] * d[1])])
    C = np.array(rows)
    sv = np.linalg.svd(C, compute_uv=False)
    eps = np.finfo(float).eps
    bound = 8 * eps * np.linalg.norm(np.array(mags)) + 8 * eps * sv[0]
    return float(sv[2]), float(bound)


for dims, cases in [((2, 3), 10), ((3, 3), 10)]:
    d = dims[0] * dims[1]
    vals, certs = [], []
    for _ in range(cases):
        U, _ = np.linalg.qr(rng.normal(size=(d, 2)) + 1j * rng.normal(size=(d, 2)))
        vals.append(float(min_nonproduct_weight(U, *dims, rng)))
        certs.append(minor_certificate(U, *dims))
    s4[f"random_{dims[0]}x{dims[1]}"] = {
        "cases": cases,
        "no_product_ray_certified": all(sv > bd for sv, bd in certs),
        "minor_third_singular_value_min": min(sv for sv, _ in certs),
        "minor_error_bound_max": max(bd for _, bd in certs),
        "observed_least_nonproduct_weight_min": min(vals),
        "observed_least_nonproduct_weight_note": "upper bounds on each plane's least weight (grid + local search)",
        "values": vals}
s4["none_2x3_example"]["minor_certificate"] = list(minor_certificate(
    np.column_stack([(e[idx(0, 0)] + e[idx(1, 1)]) / np.sqrt(2), (e[idx(0, 1)] + e[idx(1, 2)]) / np.sqrt(2)]), 2, 3))
out["S4"] = s4

(ROOT / "runs/qubit/qb-setup/check.json").write_text(json.dumps(out, indent=1, default=float))
print(json.dumps(out, indent=1, default=float))
