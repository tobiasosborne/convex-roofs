"""Does exact arithmetic reproduce the qutrit ensemble and one-copy certificate?
From the repository root: bin/light -- .venv/bin/python -B -m pytest -q -p no:cacheprovider test/mc-ladder/test_certificate.py
This checker imports no search or certificate-generation code.
"""
import json
from fractions import Fraction
from pathlib import Path

import sympy as sp

RECORD = Path(__file__).resolve().parents[2] / "runs/mc-ladder/frames.json"


def test_exact_qutrit_certificate():
    cert = json.loads(RECORD.read_text())["qutrit"]["certificate"]
    omega = (-1 + sp.I*sp.sqrt(3)) / 2
    roots = (sp.Integer(1), omega, sp.conjugate(omega))
    mean = sp.zeros(9)
    for zero in range(3):
        for phase in roots:
            v = sp.zeros(3, 1)
            v[(zero+1) % 3], v[(zero+2) % 3] = 1, -phase
            proj = (v * v.H / 2).applyfunc(sp.expand_complex)
            assert proj.trace() == 1
            assert (proj**2 - proj).applyfunc(sp.simplify) == sp.zeros(3)
            raw = sp.eye(3) + proj
            assert (raw * raw.H - sp.eye(3) - 3*proj).applyfunc(sp.simplify) == sp.zeros(3)
            vector = raw.reshape(9, 1)
            mean += vector * vector.H / 54
    bell = sp.eye(3).reshape(9, 1)
    phi = bell * bell.H / 3
    target = sp.Rational(cert["overlap"])*phi + sp.Rational(cert["other_eigenvalue"])*(sp.eye(9)-phi)
    assert (mean - target).applyfunc(sp.simplify) == sp.zeros(9)
    assert target.trace() == 1 and (phi*target).trace() == sp.Rational(8, 9)
    # The supporting line proved in Statement 12 has height log2(3)-3(1-f) at overlap f.
    # Check its numeric enclosure by integer powers and both reported rational endpoints.
    n, k = cert["N"], cert["k"]
    assert (1 << k) < 3**n < (1 << (k+1))
    shift = 3 * (1 - Fraction(cert["overlap"]))
    bounds = [Fraction(k+i, n) - shift for i in (0, 1)]
    assert list(map(Fraction, cert["one_copy_interval"])) == bounds
    assert list(map(Fraction, cert["mean_field_interval"])) == [2*x for x in bounds]


def test_qutrit_lower_plane_on_the_probability_simplex():
    log_two = sp.log(2)
    t = sp.symbols("t", positive=True)

    # Introduce one missing Schmidt amplitude, starting at an arbitrary boundary point.
    # The old coordinates have natural entropy h and sum of amplitudes s.
    h, s = sp.symbols("h s", real=True)
    old_mass = 1 - t**2
    boundary_entropy = old_mass * (h - sp.log(old_mass)) - t**2 * sp.log(t**2)
    boundary_cost = boundary_entropy - log_two * (s * sp.sqrt(old_mass) + t)**2
    assert sp.limit(sp.diff(boundary_cost, t), t, 0, dir="+") == -2 * log_two * s

    # In the multiplier equation distinct amplitudes solve 2x log(x) + c x = constant.
    c = sp.symbols("c", real=True)
    assert sp.diff(2*t*sp.log(t) + c*t, t, 2) == 2/t

    # With at most two amplitudes, start from the three normalised probabilities.
    weights = [a / (t**2 + 2) for a in (t**2, 1, 1)]
    entropy = -sum(p * sp.log(p) for p in weights)
    amplitude_sum = sum(sp.sqrt(p) for p in weights)
    cost = entropy - log_two * amplitude_sum**2
    g = log_two * (t + 1 - 2/t) - 2 * sp.log(t)
    difference = sp.diff(cost, t) - 4*t*g / (t**2 + 2)**2
    assert sp.simplify(sp.expand_log(difference)) == 0

    # Rolle's theorem exhausts the roots once these three are found.
    assert sp.Poly(sp.cancel(t**2 * sp.diff(g, t)), t).all_coeffs() == [log_two, -2, 2*log_two]
    for root in (1, sp.sqrt(2), 2):
        assert sp.simplify(g.subs(t, root)) == 0
    assert sp.limit(g, t, 0, dir="+") == -sp.oo
    for minimum in (1, 2):
        assert sp.simplify(cost.subs(t, minimum) - (sp.log(3) - 3*log_two)) == 0
