"""How fast does the warm price on the sphere reach the roof, and which law is left (node qb-cooling)?

Command from the repository root (about half a minute):
  nice -n 10 bin/light -- .venv/bin/python -B src/qubit/cooling/study.py
Writes runs/qubit/cooling/study.json. Deterministic, floating point; nothing is certified.
"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.special import iv, ive

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from cooling import laplace_weight, newton, select_points, tilt, warm_band, warm_patches  # noqa: E402

E = np.eye(3)
out = {}


def octahedron(a, b, c):
    """Cost a y^2 z^2 + b z^2 x^2 + c x^2 y^2, zero exactly at the six points +-e_i."""
    return lambda n: a * (n[:, 1] * n[:, 2])**2 + b * (n[:, 2] * n[:, 0])**2 + c * (n[:, 0] * n[:, 1])**2


SIX = np.array([E[0], -E[0], E[1], -E[1], E[2], -E[2]])


def rows(gap, r, contacts, A, taus):
    w, H = select_points(contacts, A, r)
    res = []
    for tau in taus:
        s = warm_patches(gap, r, tau, contacts)
        res.append(dict(tau=tau, constant=s["excess"] - np.log(1 / tau), error=s["excess"] - np.log(1 / tau) - H,
                        weights=s["weights"].tolist(), weight_error=float(np.abs(s["weights"] - w).max()),
                        mean_cost_over_tau=s["mean_gap"], beta=s["beta"].tolist()))
    return dict(r=list(r), contacts=np.asarray(contacts).tolist(), A=list(map(float, A)), limit_weights=w.tolist(),
                limit_constant=H, rows=res)


taus = [1e-3, 1e-4, 1e-5, 1e-6, 1e-7]
a, b, c = 1.0, 4.0, 9.0
A6 = np.repeat([laplace_weight(np.diag([2 * b, 2 * c])), laplace_weight(np.diag([2 * a, 2 * c])),
                laplace_weight(np.diag([2 * a, 2 * b]))], 2)
out["octahedron_centre"] = rows(octahedron(a, b, c), (0, 0, 0), SIX, A6, taus)
out["octahedron_inside"] = rows(octahedron(a, b, c), (0.2, 0.1, -0.3), SIX, A6, taus)
out["octahedron_edge"] = rows(octahedron(a, b, c), (0.5, 0.5, 0.0), SIX, A6, taus)
out["octahedron_face"] = rows(octahedron(a, b, c), (0.2, 0.3, 0.5), SIX, A6, taus)

# four contacts in the plane z = h; the gap has odd terms, so the wells are not symmetric
h = 0.4
R = np.sqrt(1 - h * h)
square = lambda n: (n[:, 2] - h)**2 * (1 + 0.5 * n[:, 0]) + (n[:, 0] * n[:, 1])**2  # noqa: E731
Q4 = np.array([[R, 0, h], [-R, 0, h], [0, R, h], [0, -R, h]])
A4 = [laplace_weight(np.diag([2 * R**2 * (1 + 0.5 * x), 2 * R**2])) for x in (R, -R, 0, 0)]
out["planar_square"] = rows(square, (0.2, 0.3, h), Q4, A4, taus)

chord = lambda n: (n[:, 2] - h)**2 * (1 + 0.5 * n[:, 0]) + n[:, 1]**2 * (1 + 0.3 * n[:, 0] + n[:, 2])  # noqa: E731
Q2 = Q4[:2]
A2 = [laplace_weight(np.diag([2 * R**2 * (1 + 0.5 * x), 2 * (1 + 0.3 * x + h)])) for x in (R, -R)]
out["chord"] = rows(chord, (0.3, 0, h), Q2, A2, taus)


# contact circles
def ring(height, gamma, nphi=512):
    """Footprint ds / sqrt(8 pi gamma) of the latitude circle at `height`."""
    phi = 2 * np.pi * (np.arange(nphi) + 0.5) / nphi
    s = np.sqrt(1 - height**2)
    P = np.stack([s * np.cos(phi), s * np.sin(phi), np.full(nphi, height)], 1)
    return P, 2 * np.pi * s / nphi / np.sqrt(8 * np.pi * gamma(P))


def band_rows(gap, r, heights, limit, taus, extra=None, nphi=256):
    res = []
    for tau in taus:
        s = warm_band(gap, r, tau, heights, nphi)
        row = dict(tau=tau, constant=s["excess"] - 0.5 * np.log(1 / tau), mean_cost_over_tau=s["mean_gap"],
                   excess=s["excess"])
        if limit is not None:
            row["error"] = row["constant"] - limit
        if extra:
            row.update(extra(s))
        res.append(row)
    return res


r = np.array([0.5, 0, 0.5])
rho0 = np.sqrt(0.75)
P, W = ring(0.5, lambda P: 2 * rho0**2 * np.ones(len(P)))
bb, p, H = tilt(P, W, r)
k = float(np.linalg.norm(bb[:2])) * rho0
closed = float(np.log(2 / np.sqrt(np.pi)) + k * r[0] / rho0 - np.log(iv(0, k)))
assert abs(H - closed) < 1e-10 and abs(iv(1, k) / iv(0, k) - r[0] / rho0) < 1e-10
cos2 = lambda s: dict(second_harmonic=float(s["prob"] @ (2 * s["points"][:, 0]**2 / (1 - s["points"][:, 2]**2) - 1)))  # noqa: E731
out["circle_z2"] = dict(r=r.tolist(), k=k, limit_constant=closed, limit_second_harmonic=float(iv(2, k) / iv(0, k)),
                        rows=band_rows(lambda n: (n[:, 2] - 0.5)**2, r, [0.5], closed, taus, cos2))

uneven = lambda n: n[:, 2]**2 * (1 + 0.8 * n[:, 0]) * (1 + 0.5 * n[:, 2])  # noqa: E731
P, W = ring(0.0, lambda P: 2 * (1 + 0.8 * P[:, 0]))
r = np.array([0.2, 0.1, 0.0])
bb, p, H = tilt(P, W, r)
m2 = lambda s: dict(mean_x2=float(s["prob"] @ s["points"][:, 0]**2))  # noqa: E731
out["circle_uneven"] = dict(r=r.tolist(), limit_constant=H, limit_mean_x2=float(p @ P[:, 0]**2),
                            rows=band_rows(uneven, r, [0.0], H, taus, m2))

# equator and north pole: z^2 (1 - z)
pole = lambda n: n[:, 2]**2 * (1 - n[:, 2])  # noqa: E731
P, W = ring(0.0, lambda P: 2 * np.ones(len(P)))
r = np.array([0.3, 0, 0])
bb, p, H = tilt(P, W, r)
mass = lambda s: dict(pole_mass=float(s["prob"][s["points"][:, 2] > 0.7].sum()))  # noqa: E731
out["equator_and_pole_in_disc"] = dict(r=r.tolist(), limit_constant=H,
                                       rows=band_rows(pole, r, [0.0, 1.0], H, taus, mass))


def slopes(rs):
    return [float((rs[i + 1]["excess"] - rs[i]["excess"]) / np.log(rs[i]["tau"] / rs[i + 1]["tau"])) for i in range(len(rs) - 1)]


# not covered: mean above the disc, and mean on the edge of the hull of two circles
rs = band_rows(pole, np.array([0, 0, 0.4]), [0.0, 1.0], None, taus, mass)
out["equator_and_pole_above"] = dict(r=[0, 0, 0.4], rows=rs, slopes=slopes(rs), expected_slope=0.7)
two = lambda n: (n[:, 2]**2 - 0.25)**2  # noqa: E731
rs = band_rows(two, np.array([rho0, 0, 0]), [0.5, -0.5], None, taus, nphi=1024)
out["two_circles_edge"] = dict(r=[rho0, 0, 0], rows=rs, slopes=slopes(rs), expected_slope=0.75)

# the transverse hypothesis cannot be dropped: g = (z-h+y^2)^2 + y^4 at r = (0,0,h), alpha = 3/4
u1, w1 = np.polynomial.legendre.leggauss(400)


def coupled(tau):
    """Constant (R_tau - R_f)/tau - (3/4) log(1/tau), in the coordinates u, v of the scaled well."""
    U, V = 12 * u1, 6 * u1
    Uu, Vv = np.meshgrid(U, V, indexing="ij")
    y, dz = tau**0.25 * Vv, tau**0.5 * Uu
    x2 = 1 - y**2 - (h + dz)**2
    area = np.where(x2 > 0, 2 / (4 * np.pi * np.sqrt(np.where(x2 > 0, x2, 1))), 0)
    lw = np.log(np.outer(12 * w1, 6 * w1) * area + 1e-300) - (Uu + Vv**2)**2 - Vv**4
    lam = 0.0
    for _ in range(100):
        e = lw + lam * Uu
        m = e.max()
        q = np.exp(e - m)
        s = q.sum()
        mean = (q * Uu).sum() / s
        lam -= mean / ((q * Uu**2).sum() / s - mean**2)
    e0 = lw.max() + np.log(np.exp(lw - lw.max()).sum())
    return float(-(m + np.log(s))), float(-e0), float(lam)


from scipy.special import gamma  # noqa: E402



def scaled_limit():
    """-log int e^{lam u} over the scaled well (tau = 0), at the best lam: the lower bound in the node."""
    Uu, Vv = np.meshgrid(12 * u1, 6 * u1, indexing="ij")
    lw = np.log(np.outer(12 * w1, 6 * w1) * 2 / (4 * np.pi * R)) - (Uu + Vv**2)**2 - Vv**4
    lam = 0.0
    for _ in range(100):
        q = np.exp(lw + lam * Uu)
        mean = (q * Uu).sum() / q.sum()
        lam -= mean / ((q * Uu**2).sum() / q.sum() - mean**2)
    return float(-np.log(np.exp(lw + lam * Uu).sum()))


naive = -np.log(2 / (4 * np.pi * R) * np.sqrt(np.pi) * 2 * gamma(1.25))
res = []
for tau in [1e-4, 1e-5, 1e-6, 1e-7, 1e-8]:
    full, free, lam = coupled(tau)
    res.append(dict(tau=tau, constant=full, free_energy_constant=free, lam=lam, error=full - naive))
out["transverse_needed"] = dict(r=[0, 0, h], footprint_constant=float(naive), scaled_well_bound=scaled_limit(), rows=res)

# the circle: two nondegenerate contacts at height h, mean on the chord (new for rb-analysis, Statement 4)
th0 = np.arccos(h)
wc = np.array([(1 + 0.3 / R) / 2, (1 - 0.3 / R) / 2])
gam = np.array([2 * R**2 * (1 + 0.5 * R), 2 * R**2 * (1 - 0.5 * R)])
Hc = float((wc * np.log(wc * np.sqrt(2 * np.pi * gam))).sum())
res = []
for tau in [1e-2, 1e-3, 1e-4, 1e-5]:
    th = 2 * np.pi * (np.arange(2**17) + 0.5) / 2**17
    P = np.stack([np.sin(th), 0 * th, np.cos(th)], 1)
    b, F, p = newton(P, np.full(len(th), -np.log(len(th))) - (P[:, 2] - h)**2 * (1 + 0.5 * P[:, 0]) / tau, np.array([0.3, 0, h]))
    res.append(dict(tau=tau, constant=float(-F - 0.5 * np.log(1 / tau)), error=float(-F - 0.5 * np.log(1 / tau) - Hc)))
out["rebit_chord"] = dict(r=[0.3, 0, h], limit_constant=Hc, rows=res)

# the circle, mean on the open side of a contact triangle: the third weight must vanish
angles = np.array([0.3, 2.0, 4.1])
corner = np.stack([np.cos(angles), np.sin(angles)], 1)
wall = lambda t: 1 + 0.3 * np.sin(t)  # noqa: E731
side = lambda t: wall(t) * np.prod([1 - np.cos(t - a) for a in angles], axis=0)  # noqa: E731
gam = np.array([wall(a) * np.prod([1 - np.cos(a - b) for b in angles if b != a]) for a in angles])
w2 = np.array([0.35, 0.65])
m = w2 @ corner[:2]
Hs = float((w2 * np.log(w2 * np.sqrt(2 * np.pi * gam[:2]))).sum())
res = []
for tau in [1e-3, 1e-4, 1e-5, 1e-6, 1e-7]:
    th = 2 * np.pi * (np.arange(2**18) + 0.5) / 2**18
    P = np.stack([np.cos(th), np.sin(th), 0 * th], 1)
    G = side(th) / tau
    b, F, p = newton(P, -np.log(2**18) - G, np.array([*m, 0.0]))
    third = float(p[np.argmax(P[:, :2] @ corner.T, axis=1) == 2].sum())
    res.append(dict(tau=tau, constant=float(-F - 0.5 * np.log(1 / tau)), error=float(-F - 0.5 * np.log(1 / tau) - Hs),
                    third_weight=third, mean_cost_over_tau=float(p @ G)))
out["rebit_open_side"] = dict(r=[*m, 0.0], limit_constant=Hs, rows=res)

# creased costs (al-entropic, Statement 5(b)): min k_j dist(., Q_j)^2 over +-x, +-y; dist^2 = (1 - n.q)/2.
# G_j = (k_j/2) I, so A_j = 1/k_j. The strengths are eight times (1, 2) and those of its check D3, so that
# every well fits in its patch; a common factor of k only rescales tau.
FOUR = SIX[:4]


def creased(k):
    return lambda n: (np.asarray(k) * (1 - n @ FOUR.T) / 2).min(1)


out["creased_centre"] = rows(creased([8, 8, 16, 16]), (0, 0, 0), FOUR, [1 / 8, 1 / 8, 1 / 16, 1 / 16], taus)
k4 = 8 * np.array([1.0, 4.0, 0.5, 2.0])
out["creased_inside"] = rows(creased(k4), (0.2, -0.1, 0), FOUR, 1 / k4, taus)

# contact curves that cross: x^2 y^2 at the centre. The azimuth is integrated exactly:
# int e^{-f/tau} dnu = int_0^1 e^{-A/2} I_0(A/2) dt with A = (1-t^2)^2/(4 tau).
res = []
for tau in [1e-5, 1e-7, 1e-9]:
    cut = np.concatenate([[0], np.geomspace(1e-14, 1, 400)])  # in 1 - t
    x, wq = np.polynomial.legendre.leggauss(20)
    lo, hi = cut[:-1, None], cut[1:, None]
    q = (lo + hi) / 2 + (hi - lo) / 2 * x
    A = (q * (2 - q))**2 / (4 * tau)
    I = ive(0, A / 2) * (hi - lo) / 2 * wq
    res.append(dict(tau=tau, mass_over_root_tau=float(I.sum() / np.sqrt(tau)), pole_share=float(I[q < 0.05].sum() / I.sum()),
                    mean_cost_over_tau=float((I * A * (1 - ive(1, A / 2) / ive(0, A / 2)) / 2).sum() / I.sum())))
slope = [(res[i + 1]["mass_over_root_tau"] - res[i]["mass_over_root_tau"]) / np.log(100) for i in range(2)]
out["crossing_circles"] = dict(r=[0, 0, 0], rows=res, slopes_in_L=slope, expected=float(1 / (2 * np.sqrt(np.pi))))

out["_about"] = dict(command="nice -n 10 bin/light -- .venv/bin/python -B src/qubit/cooling/study.py",
                     commit=subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip(),
                     solver_sha256=hashlib.sha256(Path(__file__).with_name("cooling.py").read_bytes()).hexdigest(),
                     note="floating point; constant = (R_tau - R_f)/tau - alpha log(1/tau); costs and conventions in the script")
path = ROOT / "runs/qubit/cooling/study.json"
path.parent.mkdir(parents=True, exist_ok=True)
path.write_text(json.dumps(out, indent=1))
for name, d in out.items():
    if name == "_about":
        continue
    print(name, {k: (np.round(v, 6).tolist() if not isinstance(v, str) else v) for k, v in d.items() if k not in ("rows", "contacts")})
    for row in d["rows"]:
        print("   ", {k: (np.round(v, 7).tolist()) for k, v in row.items() if k not in ("beta",)})
