"""qb-symmetry: do complex pushes move the ball, its distance, its roofs and concurrence as stated?

Questions checked (node nodes/qb-symmetry.md):
  S1  K_A keeps the sphere, maps chords to chords with the stated weight, composes, and is the
      Moebius map zeta -> (c + d zeta)/(a + b zeta) in the chart zeta = psi_1/psi_0;
  S2  the distance cosh d = (1 - r.s)/sqrt((1-|r|^2)(1-|s|^2)) is invariant; the Jacobian
      determinant of K_A is positive (pushes keep orientation);
  S3  two points go to the poles; a diagonal push slides along the axis and turns about it;
      the boost sqrt(rho(r)) sends the centre to r and fixes the ends of its diameter;
      a push keeps the rebit disc n_y = 0 when A is a multiple of a real matrix;
  S4  roof covariance R_{A.f}(r) = t_A(r) R_f(K_A r) for random quadratic f (rb-beyond
      Statement 1 gives R_f): the pulled-back law is exact, and a linear programme over a
      Fibonacci grid of 3000 sphere points plus those atoms finds nothing cheaper;
  S4b laws without atoms move by the weighted image  int h d(A_*mu) = int t_A(P) h(K_A P) dmu / t_A(r):
      the uniform law on the sphere under diag(2, 1) (Gauss-Legendre in n_z, 64 nodes), and the
      uniform law on a circle n_z = c, which is optimal for n_z^2, under random A (2000 equally
      spaced points, an LP over the grid plus the image points);
  S5  concurrence: Verstraete-Dehaene-De Moor Eq. (2) against Wootters' formula, product rays
      carried to product rays, q_{V'}(L a) = det A det B q_V(a), the canonical roof
      sqrt(r_x^2 + r_y^2), the general rank-two concurrence after moving the product rays to the
      poles, and the transformed canonical roof 2|Tr(L^dag |0><1| L rho)| against an LP;
  S6a a small nonzero q_V against an all-product plane: span{|00>, (|01> + eps|10>)/norm} has one
      product ray (a double root) for every eps > 0; span{|00>, |01>} is all products with every
      term of q_V exactly zero; the same plane after a random local unitary is refused as undecided.
Command from the repository root:
  bin/light -- .venv/bin/python -B runs/qubit/qb-symmetry/check.py
Writes runs/qubit/qb-symmetry/check.json. Seed 77141. Floating point throughout; the LP uses
HiGHS with feasibility tolerances 1e-10.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src/qubit/symmetry"))
import ball  # noqa: E402

SEED = 77141
rng = np.random.default_rng(SEED)
out = {"seed": SEED, "command": "bin/light -- .venv/bin/python -B runs/qubit/qb-symmetry/check.py"}
try:
    out["commit"] = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "HEAD"], capture_output=True,
                                   text=True).stdout.strip()
except Exception:  # noqa: BLE001
    out["commit"] = "unknown"


def cgauss(*shape):
    return rng.normal(size=shape) + 1j * rng.normal(size=shape)


def unit(v):
    return v / np.linalg.norm(v)


def random_sphere():
    return unit(rng.normal(size=3))


def random_ball(rmax=0.95):
    return random_sphere() * rmax * rng.uniform() ** (1 / 3)


# ---------------------------------------------------------------- S1, S2
e_sph, e_chord, e_comp, e_mob, e_dist, e_scal = 0.0, 0.0, 0.0, 0.0, 0.0, 0.0
min_jac = np.inf
for _ in range(60):
    A, B = cgauss(2, 2), cgauss(2, 2)
    n0, n1 = random_sphere(), random_sphere()
    e_sph = max(e_sph, abs(np.linalg.norm(ball.push(A, n0)) - 1))
    p = rng.uniform()
    mid = (1 - p) * n0 + p * n1
    t0, t1 = ball.trace_factor(A, n0), ball.trace_factor(A, n1)
    q = p * t1 / ((1 - p) * t0 + p * t1)
    e_chord = max(e_chord, np.max(np.abs(ball.push(A, mid) - ((1 - q) * ball.push(A, n0) + q * ball.push(A, n1)))))
    r = random_ball()
    e_comp = max(e_comp, np.max(np.abs(ball.push(B, ball.push(A, r)) - ball.push(B @ A, r))),
                 np.max(np.abs(ball.push(np.linalg.inv(A), ball.push(A, r)) - r)))
    e_scal = max(e_scal, np.max(np.abs(ball.push(A * (0.3 - 2j), r) - ball.push(A, r))))
    zeta = ball.chart(n0)
    e_mob = max(e_mob, abs(ball.mobius(A, zeta) - ball.chart(ball.push(A, n0))))
    s = random_ball()
    e_dist = max(e_dist, abs(ball.hyperbolic_cosh(ball.push(A, r), ball.push(A, s)) - ball.hyperbolic_cosh(r, s))
                 / ball.hyperbolic_cosh(r, s))
    h = 1e-6
    J = np.column_stack([(ball.push(A, r + h * e) - ball.push(A, r - h * e)) / (2 * h) for e in np.eye(3)])
    min_jac = min(min_jac, np.linalg.det(J))
out["S1"] = {"cases": 60, "sphere_to_sphere_max": e_sph, "chord_weight_max": e_chord,
             "composition_and_inverse_max": e_comp, "scalar_multiple_max": e_scal,
             "mobius_chart_max": e_mob}
out["S2"] = {"cases": 60, "relative_distance_change_max": e_dist, "least_jacobian_determinant": min_jac}

# ---------------------------------------------------------------- S3
e_pole, e_diag, e_boost, e_real, max_off = 0.0, 0.0, 0.0, 0.0, 0.0
north, south = np.array([0, 0, 1.0]), np.array([0, 0, -1.0])
for _ in range(40):
    a1, a2 = random_sphere(), random_sphere()
    A = ball.to_poles(a1, a2)
    e_pole = max(e_pole, np.max(np.abs(ball.push(A, a1) - north)), np.max(np.abs(ball.push(A, a2) - south)))
    s, phi = rng.normal(), rng.uniform(0, 2 * np.pi)
    D = np.diag([np.exp(s / 2), np.exp(-s / 2) * np.exp(1j * phi)])
    r = random_ball()
    t = np.cosh(s) + r[2] * np.sinh(s)
    xy = (r[0] + 1j * r[1]) * np.exp(1j * phi) / t
    pred = np.array([xy.real, xy.imag, (np.sinh(s) + r[2] * np.cosh(s)) / t])
    e_diag = max(e_diag, np.max(np.abs(ball.push(D, r) - pred)), abs(ball.trace_factor(D, r) - t))
    Bt = ball.boost(r)
    u = unit(r)
    e_boost = max(e_boost, np.max(np.abs(ball.push(Bt, np.zeros(3)) - r)),
                  np.max(np.abs(ball.push(Bt, u) - u)), np.max(np.abs(ball.push(Bt, -u) + u)))
    Ar = rng.normal(size=(2, 2)) * (0.7 + 0.4j)  # complex multiple of a real matrix
    Ac = cgauss(2, 2)
    th = rng.uniform(0, 2 * np.pi)
    m = np.array([np.sin(th), 0, np.cos(th)])
    e_real = max(e_real, abs(ball.push(Ar, m)[1]))
    max_off = max(max_off, max(abs(ball.push(Ac, np.array([np.sin(a), 0, np.cos(a)]))[1])
                               for a in np.linspace(0, 2 * np.pi, 13)))
out["S3"] = {"cases": 40, "two_points_to_poles_max": e_pole, "diagonal_push_formula_max": e_diag,
             "boost_max": e_boost, "real_multiple_keeps_disc_max_ny": e_real,
             "generic_complex_moves_disc_least_of_max_ny": None}
# the least, over cases, of the largest |n_y| of the image circle (generic A moves the disc)
least = np.inf
for _ in range(40):
    Ac = cgauss(2, 2)
    least = min(least, max(abs(ball.push(Ac, np.array([np.sin(a), 0, np.cos(a)]))[1])
                           for a in np.linspace(0, 2 * np.pi, 73)))
out["S3"]["generic_complex_moves_disc_least_of_max_ny"] = least

# ---------------------------------------------------------------- S4
grid = ball.fibonacci_sphere(3000)
rows, e_law_mean, e_law_cost = [], 0.0, 0.0
for case in range(24):
    A = cgauss(2, 2)
    a, b, Q = rng.normal(), rng.normal(size=3), rng.normal(size=(3, 3))
    f = ball.quadratic_cost(a, b, Q)
    r = random_sphere() if case < 3 else random_ball()
    s = ball.push(A, r)
    Rf, pts, wts = ball.quadratic_roof(a, b, Q, s)
    pred = ball.trace_factor(A, r) * Rf
    g = ball.transformed_cost(A, f)
    back_pts, back_wts = ball.pull_back_law(A, pts, wts, s)
    e_law_mean = max(e_law_mean, abs(back_wts.sum() - 1), np.max(np.abs(back_wts @ back_pts - r)))
    e_law_cost = max(e_law_cost, abs(back_wts @ g(back_pts) - pred))
    allp = np.vstack([grid, back_pts / np.linalg.norm(back_pts, axis=1, keepdims=True)])
    lp_aug, _ = ball.lp_roof(allp, g(allp), r)
    row = {"pure": bool(case < 3), "formula": pred, "lp_with_atoms_minus_formula": lp_aug - pred}
    if case >= 3:
        lp_grid, _ = ball.lp_roof(grid, g(grid), r)
        row["lp_grid_only_minus_formula"] = lp_grid - pred
    rows.append(row)
out["S4"] = {"cases": len(rows), "grid_points": len(grid), "pulled_back_law_mean_max": e_law_mean,
             "pulled_back_law_cost_max": e_law_cost,
             "lp_with_atoms_minus_formula_min": min(r_["lp_with_atoms_minus_formula"] for r_ in rows),
             "lp_with_atoms_minus_formula_max": max(r_["lp_with_atoms_minus_formula"] for r_ in rows),
             "lp_grid_only_minus_formula_min": min(r_["lp_grid_only_minus_formula"] for r_ in rows if not r_["pure"]),
             "lp_grid_only_minus_formula_max": max(r_["lp_grid_only_minus_formula"] for r_ in rows if not r_["pure"]),
             "rows": rows}

# ---------------------------------------------------------------- S4b laws without atoms
# (i) uniform law on the sphere, A = diag(2, 1): n_z is uniform on [-1, 1]
zq, wq = np.polynomial.legendre.leggauss(64)
wq = wq / 2
Ad = np.diag([2.0, 1.0])
tz = np.array([ball.trace_factor(Ad, np.array([0, 0, z])) for z in zq])
imz = np.array([ball.push(Ad, np.array([np.sqrt(1 - z * z), 0, z]))[2] for z in zq])
t0 = ball.trace_factor(Ad, np.zeros(3))
weighted_mean_z = float(wq @ (tz * imz) / t0)
moved_only_mean_z = float(wq @ imz)
s4b = {"uniform_sphere_diag21": {
    "weighted_image_mean_z": weighted_mean_z, "push_of_centre_z": float(ball.push(Ad, np.zeros(3))[2]),
    "weighted_mass": float(wq @ tz / t0),
    "points_moved_without_weights_mean_z": moved_only_mean_z,
    "five_thirds_minus_eight_ninths_ln4": 5 / 3 - 8 / 9 * np.log(4)}}
# (ii) uniform law on the circle n_z = c is optimal for h = n_z^2 at (0, 0, c) (rb-beyond Statement 1,
# lowest eigenspace the xy-plane). Its weighted image is optimal for A^{-1}.h at K_A(0, 0, c).
h = ball.quadratic_cost(0.0, np.zeros(3), np.diag([0.0, 0.0, 1.0]))
M = 2000
e_mean, e_mass, e_cost, gaps, unweighted_off = 0.0, 0.0, 0.0, [], np.inf
for _ in range(10):
    A = cgauss(2, 2)
    c = rng.uniform(-0.9, 0.9)
    ang = 2 * np.pi * np.arange(M) / M
    circ = np.column_stack([np.sqrt(1 - c * c) * np.cos(ang), np.sqrt(1 - c * c) * np.sin(ang), np.full(M, c)])
    r0 = np.array([0, 0, c])
    tA = np.array([ball.trace_factor(A, P) for P in circ])
    img = np.array([ball.push(A, P) for P in circ])
    wts = tA / M / ball.trace_factor(A, r0)
    target = ball.push(A, r0)
    Ai = np.linalg.inv(A)
    g = ball.transformed_cost(Ai, h)  # A^{-1}.h
    pred = c * c / ball.trace_factor(A, r0)  # t_{A^{-1}}(K_A r0) R_h(r0) = R_h(r0) / t_A(r0)
    e_mass = max(e_mass, abs(wts.sum() - 1))
    e_mean = max(e_mean, np.max(np.abs(wts @ img - target)))
    e_cost = max(e_cost, abs(wts @ g(img) - pred))
    unweighted_off = min(unweighted_off, np.max(np.abs(img.mean(axis=0) - target)))
    allp = np.vstack([grid, img[::10] / np.linalg.norm(img[::10], axis=1, keepdims=True)])
    lp, _ = ball.lp_roof(allp, g(allp), target)
    gaps.append(lp - pred)
s4b["uniform_circle_optimal_for_nz2"] = {
    "cases": 10, "circle_points": M, "weighted_image_mass_max_error": e_mass,
    "weighted_image_mean_max_error": e_mean, "weighted_image_cost_minus_formula_max": e_cost,
    "lp_grid_plus_image_minus_formula_min": min(gaps), "lp_grid_plus_image_minus_formula_max": max(gaps),
    "unweighted_image_mean_error_least": unweighted_off}
out["S4b"] = s4b

# ---------------------------------------------------------------- S6a small form against all-product plane
k00, k01, k10, k11 = np.eye(4)
small = {}
for eps in (1e-3, 1e-8, 1e-13):
    U = np.column_stack([k00, (k01 + eps * k10) / np.sqrt(1 + eps ** 2)]).astype(complex)
    roots = ball.product_rays(U)
    small[f"eps_{eps:g}"] = {"q_entry_max": float(np.max(np.abs(ball.support_form(U)))),
                             "q_error_bound_max": float(np.max(ball.support_form_bound(U))),
                             "roots_distance_from_00": max(float(1 - abs(v[0])) for v in roots),
                             "roots_nonproduct_weight_max": max(float(ball.nonproduct_weight(U @ v, 2, 2))
                                                                for v in roots)}
verdicts = {}
for name, U in {"span_00_01": np.column_stack([k00, k01]).astype(complex)}.items():
    try:
        ball.product_rays(U)
        verdicts[name] = "resolved"
    except ball.AllProducts:
        verdicts[name] = "all products (q_V exactly zero)"
    except ball.Undecided:
        verdicts[name] = "undecided"
from scipy.stats import unitary_group  # noqa: E402
W = np.kron(unitary_group.rvs(2, random_state=rng), unitary_group.rvs(2, random_state=rng))
Uw = W @ np.column_stack([k00, k01]).astype(complex)
try:
    ball.product_rays(Uw)
    verdicts["span_00_01_after_local_unitary"] = "resolved"
except ball.AllProducts:
    verdicts["span_00_01_after_local_unitary"] = "all products (q_V exactly zero)"
except ball.Undecided:
    verdicts["span_00_01_after_local_unitary"] = "undecided"
small["verdicts"] = verdicts
small["span_00_01_after_local_unitary_q_entry_max"] = float(np.max(np.abs(ball.support_form(Uw))))
small["span_00_01_after_local_unitary_error_bound_max"] = float(np.max(ball.support_form_bound(Uw)))
out["S6a"] = small

# ---------------------------------------------------------------- S5 concurrence
k00, k01, k10, k11 = np.eye(4)
e_vdd, e_root, e_form, e_canon, e_general, e_trans = 0.0, 0.0, 0.0, 0.0, 0.0, 0.0
for _ in range(40):
    U, _ = np.linalg.qr(cgauss(4, 2))
    r = random_ball()
    rho = U @ ball.state(r) @ U.conj().T
    A, B = cgauss(2, 2), cgauss(2, 2)
    K = np.kron(A, B)
    t = np.trace(K.conj().T @ K @ rho).real
    rho2 = K @ rho @ K.conj().T / t
    dd = abs(np.linalg.det(A) * np.linalg.det(B))
    e_vdd = max(e_vdd, abs(ball.wootters_concurrence(rho2) - dd * ball.wootters_concurrence(rho) / t))
    # logical push L = U'^dag K U between the two supports
    U2, _ = np.linalg.qr(K @ U)
    L = U2.conj().T @ K @ U
    e_vdd = max(e_vdd, np.max(np.abs(ball.bloch(U2.conj().T @ rho2 @ U2) - ball.push(L, r))),
                abs(ball.trace_factor(L, r) - t))
    for v in ball.product_rays(U):
        w = L @ v
        e_root = max(e_root, ball.nonproduct_weight(U2 @ w / np.linalg.norm(w), 2, 2))
    a_ = unit(cgauss(2))
    e_form = max(e_form, abs((L @ a_) @ ball.support_form(U2) @ (L @ a_)
                             - np.linalg.det(A) * np.linalg.det(B) * (a_ @ ball.support_form(U) @ a_)))
    # canonical support: concurrence roof sqrt(r_x^2 + r_y^2)
    Uc = np.column_stack([k00, k11]).astype(complex)
    rc = random_ball()
    e_canon = max(e_canon, abs(ball.wootters_concurrence(Uc @ ball.state(rc) @ Uc.conj().T) - np.hypot(rc[0], rc[1])))
    # general support: move its product rays to |00>, |11> by a local filter and read the canonical roof
    (v1, v2) = ball.product_rays(U)
    p1, p2 = U @ v1, U @ v2
    def factors(p):
        u_, s_, vh = np.linalg.svd(p.reshape(2, 2))
        return u_[:, 0], vh[0]
    (a1, b1), (a2, b2) = factors(p1), factors(p2)
    Af = np.linalg.inv(np.column_stack([a1, a2]))
    Bf = np.linalg.inv(np.column_stack([b1, b2]))
    Kf = np.kron(Af, Bf)
    tf = np.trace(Kf.conj().T @ Kf @ rho).real
    rhof = Kf @ rho @ Kf.conj().T / tf
    rf = ball.bloch(Uc.conj().T @ rhof @ Uc)
    leak = np.linalg.norm(rhof - Uc @ Uc.conj().T @ rhof @ Uc @ Uc.conj().T)
    pred = tf * np.hypot(rf[0], rf[1]) / abs(np.linalg.det(Af) * np.linalg.det(Bf))
    e_general = max(e_general, abs(ball.wootters_concurrence(rho) - pred), leak)
out["S5"] = {"cases": 40, "vdd_eq2_and_logical_push_max": e_vdd, "product_rays_to_product_rays_max": e_root,
             "quadratic_form_rescaling_max": e_form, "canonical_roof_vs_wootters_max": e_canon,
             "general_rank_two_via_poles_vs_wootters_max": e_general}

# transformed canonical cost (L.c)(n) = t_L(n) c(K_L n), c = sqrt(n_x^2 + n_y^2); its roof by covariance
canon = lambda n: np.hypot(n[..., 0], n[..., 1])  # noqa: E731
E01 = np.array([[0, 1], [0, 0]], dtype=complex)
rows5 = []
for case in range(10):
    L = cgauss(2, 2)
    r = random_ball()
    g = ball.transformed_cost(L, canon)
    pred = 2 * abs(np.trace(L.conj().T @ E01 @ L @ ball.state(r)))
    s = ball.push(L, r)
    # canonical optimal chord at s: parallel to z, through s
    zt = np.sqrt(max(1 - s[0] ** 2 - s[1] ** 2, 0))
    pts = np.array([[s[0], s[1], zt], [s[0], s[1], -zt]])
    wts = np.array([(1 + s[2] / zt) / 2, (1 - s[2] / zt) / 2]) if zt > 1e-12 else np.array([0.5, 0.5])
    back_pts, back_wts = ball.pull_back_law(L, pts, wts, s)
    allp = np.vstack([grid, back_pts / np.linalg.norm(back_pts, axis=1, keepdims=True)])
    lp_aug, _ = ball.lp_roof(allp, g(allp), r)
    lp_grid, _ = ball.lp_roof(grid, g(grid), r)
    rows5.append({"formula": pred, "lp_with_atoms_minus_formula": lp_aug - pred,
                  "lp_grid_only_minus_formula": lp_grid - pred,
                  "pulled_back_law_cost_minus_formula": back_wts @ g(back_pts) - pred})
out["S5"]["transformed_canonical_roof"] = {
    "cases": 10, "lp_with_atoms_minus_formula_min": min(x["lp_with_atoms_minus_formula"] for x in rows5),
    "lp_with_atoms_minus_formula_max": max(x["lp_with_atoms_minus_formula"] for x in rows5),
    "lp_grid_only_minus_formula_min": min(x["lp_grid_only_minus_formula"] for x in rows5),
    "lp_grid_only_minus_formula_max": max(x["lp_grid_only_minus_formula"] for x in rows5),
    "pulled_back_law_cost_abs_max": max(abs(x["pulled_back_law_cost_minus_formula"]) for x in rows5)}

# which logical pushes rescale c: diagonal and antidiagonal do, a Hadamard does not
pts = ball.fibonacci_sphere(500)
ratios = {}
for name, L in {"diagonal": np.diag([1.3 + 0.4j, -0.2 + 0.9j]),
                "antidiagonal": np.array([[0, 0.8 - 0.1j], [1.7j, 0]]),
                "hadamard": np.array([[1, 1], [1, -1]]) / np.sqrt(2)}.items():
    g = ball.transformed_cost(L, canon)
    mask = canon(pts) > 1e-3
    ratio = g(pts[mask]) / canon(pts[mask])
    ratios[name] = {"ratio_min": float(ratio.min()), "ratio_max": float(ratio.max()),
                    "abs_det": float(abs(np.linalg.det(L)))}
out["S5"]["rescaling_test"] = ratios

(ROOT / "runs/qubit/qb-symmetry/check.json").write_text(json.dumps(out, indent=1, default=float))
summary = {k: (v if k != "S4" else {kk: vv for kk, vv in v.items() if kk != "rows"}) for k, v in out.items()}
print(json.dumps(summary, indent=1, default=float))
