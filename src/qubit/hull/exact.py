"""Do the closed forms of qb-hull hold exactly, and how are the ten and the eight contacts cut?

Command: nice -n 10 bin/light -- .venv/bin/python -B src/qubit/hull/exact.py
Writes runs/qubit/hull/exact.json. Entries under "exact" are proved: identities in sympy, arithmetic in the field
Q(sqrt 13, sqrt 3), inequalities between fractions. No floating-point number enters them. Entries under "numerical" are floating point (seed 5).
"""
import json
import subprocess
from collections import Counter
from fractions import Fraction
from pathlib import Path

import numpy as np
import sympy as sp
from scipy.spatial import ConvexHull
from sympy.polys.matrices import DomainMatrix

x, y, z, al, b1, b2, q, t = sp.symbols("x y z alpha b1 b2 q t", real=True)
R = sp.Rational
re3 = x**3 - 3 * x * y**2
g10 = z**2 * (1 - z)**2 / 4 + R(9, 1024) * (1 + z)**3 * (1 - z) + R(3, 32) * z * re3
out = {}

# g10 = |z beta^2 + (3/8) conj(beta) alpha^3|^2 with alpha^2 = 1 - |beta|^2
be = b1 + sp.I * b2
w = 2 * al * be
A2 = 1 - b1**2 - b2**2
Z = A2 - b1**2 - b2**2
H = sp.expand(Z * be**2 + R(3, 8) * sp.conjugate(be) * al**3)
lhs = g10.subs({x: 2 * al * b1, y: 2 * al * b2, z: Z}, simultaneous=True)
d = sp.expand(lhs - sp.expand(sp.re(H)**2 + sp.im(H)**2))
out["g10_is_a_squared_modulus"] = sp.rem(sp.Poly(d, al), sp.Poly(al**2 - A2, al)).is_zero

# the ten zeros
s13, s3 = sp.sqrt(13), sp.sqrt(3)
zeros = [(sp.S(0), sp.S(0), sp.S(1))]
for r, sg in ((R(1, 2), -1), ((s13 - 1) / 4, -1), ((s13 + 1) / 4, 1)):
    for k in range(3):
        n = [2 * r / (1 + r**2) * sg * sp.cos(2 * sp.pi * k / 3), 2 * r / (1 + r**2) * sg * sp.sin(2 * sp.pi * k / 3),
             (1 - r**2) / (1 + r**2)]
        zeros.append(tuple(sp.radsimp(sp.simplify(c)) for c in n))
K = sp.QQ.algebraic_field(s13, s3)
inK = [[K.from_sympy(a) for a in n] for n in zeros]


def at(terms, n):
    v = K.zero
    for (i, j, k), a in terms:
        v += K.from_sympy(a) * n[0]**i * n[1]**j * n[2]**k
    return v


out["the_ten_points_are_on_the_sphere_and_different"] = len({tuple(n) for n in inK}) == 10 and all(
    n[0]**2 + n[1]**2 + n[2]**2 == K.one for n in inK)
out["g10_vanishes_at_ten_points"] = all(at(sp.Poly(g10, x, y, z).terms(), n) == K.zero for n in inK)
for d, name in ((3, "cubics"), (4, "quartics")):
    mons = [(i, j, k) for k in (0, 1) for i in range(d + 1) for j in range(d + 1) if i + j + k <= d]
    rows = [[at([(m, sp.S(1))], n) for m in mons] for n in inK]
    out[f"{name}_take_any_values_at_the_ten_zeros"] = int(DomainMatrix(rows, (10, len(mons)), K).rank()) == 10

# -xyz about the axis c = (1,1,1)/sqrt3
c = sp.Matrix([1, 1, 1]) / s3
e1 = sp.Matrix([1, -1, -1]) / s3 + c / 3
e1 = sp.simplify(e1 / e1.norm())
e2 = c.cross(e1)
n = q * c + x * e1 + y * e2
d = sp.expand(-n[0] * n[1] * n[2] - (3 * q - 5 * q**3) / (6 * s3) + re3 / (3 * sp.sqrt(6)))
out["minus_xyz_about_a_threefold_axis"] = sp.simplify(sp.expand(sp.rem(sp.expand(d), x**2 + y**2 + q**2 - 1, x))) == 0
ts = -(1 + 2 * sp.sqrt(6)) / 6
phi = (3 * t - 5 * t**3) / (6 * s3) - (1 - t**2)**R(3, 2) / (3 * sp.sqrt(6))
gap = (phi.subs(t, ts) - phi.subs(t, -1)) - sp.diff(phi, t).subs(t, ts) * (ts + 1)
out["tangent_height_root"] = sp.expand(36 * ts**2 + 12 * ts - 23) == 0 and sp.simplify(gap) == 0
# phi'' at t = -s is 5 s/sqrt3 - (2 s^2 - 1)/(sqrt6 sqrt(1 - s^2)). At s = 1/3 both terms are positive. At s = -ts, with
# fractions: 49/20 > sqrt6 > 22/9 bounds s, then the first term is above 14/5 and the second below 5/2.
s = sp.Symbol("s", positive=True)
out["phi_second_derivative"] = sp.simplify(sp.diff(phi, t, 2).subs(t, -s) - 5 * s / s3
                                           + (2 * s**2 - 1) / (sp.sqrt(6) * sp.sqrt(1 - s**2))) == 0
F = Fraction
lo6, hi6 = F(22, 9), F(49, 20)
lo, hi = (1 + 2 * lo6) / 6, (1 + 2 * hi6) / 6
out["phi_second_derivative_positive_at_both_ends"] = (
    2 * F(1, 9) < 1 and lo6**2 < 6 < hi6**2 and lo > F(98, 100) and hi < F(984, 1000)
    and 1 - hi**2 > F(17, 100)**2 and (5 * lo)**2 > 3 * F(14, 5)**2
    and 2 * hi**2 - 1 < 1 and 6 * F(17, 100)**2 * F(5, 2)**2 > 1)
assert all(out.values()), out

rng = np.random.default_rng(5)


def cut(points, degree, tries):
    m = np.stack([points[:, 0]**i * points[:, 1]**j * points[:, 2]**k for k in (0, 1) for i in range(degree + 1)
                  for j in range(degree + 1) if i + j + k <= degree], -1)
    count = Counter()
    for _ in range(tries):
        h = ConvexHull(np.c_[points, m @ rng.normal(size=m.shape[1])])
        count[int((h.equations[:, 3] < -1e-12).sum())] += 1
    return {str(k): count[k] for k in sorted(count)}


ten = np.array([[float(c) for c in n] for n in zeros])
cube = np.array([[a, b, c] for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)]) / 3**.5
five = np.array([[0, 0, 1], [0, 0, -1]] + [[np.cos(a), np.sin(a), 0] for a in 2 * np.pi * np.arange(3) / 3])
num = {"tetrahedra_from_ten_contacts": cut(ten, 4, 4000), "tetrahedra_from_the_cube": cut(cube, 4, 4000),
       "tetrahedra_from_five_contacts": cut(five, 3, 1000)}
head = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
Path("runs/qubit/hull").mkdir(parents=True, exist_ok=True)
Path("runs/qubit/hull/exact.json").write_text(json.dumps(
    {"code": "src/qubit/hull/exact.py", "base_commit": head, "seed": 5, "exact": {k: bool(v) for k, v in out.items()},
     "numerical": num}, indent=1))
print(out, num)
