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
    # The refereed one-copy supporting line has height log2(3)-3(1-f) at overlap f.
    # Check its numeric enclosure by integer powers and both reported rational endpoints.
    n, k = cert["N"], cert["k"]
    assert (1 << k) < 3**n < (1 << (k+1))
    shift = 3 * (1 - Fraction(cert["overlap"]))
    bounds = [Fraction(k+i, n) - shift for i in (0, 1)]
    assert list(map(Fraction, cert["one_copy_interval"])) == bounds
    assert list(map(Fraction, cert["mean_field_interval"])) == [2*x for x in bounds]
