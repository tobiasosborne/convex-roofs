"""Do the moment matrices, PPT programmes and quartic certificates agree with direct checks?
Command from the repository root: bin/light -- .venv/bin/python -B -m pytest -p no:cacheprovider test/qubit/moments
"""
import json
import sys
from fractions import Fraction
from itertools import product
from math import comb
from pathlib import Path

import numpy as np
import pytest


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src/qubit/moments"))
import certificate
from compute import quadratic_check, quartic_operator
from sphere import lift_operator, monomial_operator, partial_transpose, ppt_minimum, state_from_moments


def dicke_isometry(n):
    counts = [sum(word) for word in product((0, 1), repeat=n)]
    result = np.zeros((2**n, n+1))
    for row, i in enumerate(counts):
        result[row, i] = 1/np.sqrt(comb(n, i))
    return result


@pytest.mark.parametrize("mean", [np.zeros(3), np.array([0.2, -0.4, 0.1]), np.array([2, -2, 1])/3])
def test_exact_quadratic_roof(mean):
    case = quadratic_check(mean)
    assert case["objective"] == pytest.approx(case["exact_formula_value"], abs=1e-7)
    assert case["mean_error"] < 1e-7
    assert min(case["cut_min_eigenvalues"]) > -1e-7


@pytest.mark.parametrize("n", [2, 3, 4])
def test_matrices_on_complex_preparations(n):
    rng = np.random.default_rng(413)
    spinors = rng.normal(size=(8, 2)) + 1j*rng.normal(size=(8, 2))
    spinors /= np.linalg.norm(spinors, axis=1)[:, None]
    weights = rng.dirichlet(np.ones(len(spinors)))
    p = spinors[:, :, None] * spinors[:, None, :].conj()
    w = 2*p[:, 0, 1]
    z = (p[:, 0, 0] - p[:, 1, 1]).real
    moments = {(k, h): weights @ (w**k * z**h) for k in range(n+1) for h in range(n-k+1)}
    moments[0, 0] = 1
    state = state_from_moments(n, moments)
    for k in range(n+1):
        block = np.kron(dicke_isometry(k), dicke_isometry(n-k))
        expected = np.zeros((len(block.T), len(block.T)), dtype=complex)
        for spinor, weight in zip(spinors, weights):
            ray = np.ones(1)
            for i in range(n):
                ray = np.kron(ray, spinor.conj() if i < k else spinor)
            projection = block.T @ ray
            expected += weight * np.outer(projection, projection.conj())
        assert np.allclose(partial_transpose(state, k), expected, atol=1e-14, rtol=0)


def test_complex_cubic_chord_and_pure_state():
    # z^2(1+x) is nonnegative, vanishing on the equator and the centre's x chord.
    operator = lift_operator(monomial_operator("zz"), 3) + monomial_operator("zzx")
    assert abs(ppt_minimum(operator, [0, 0, 0], 3)["objective"]) < 1e-7
    # Pure state with nonreal spinor, cost x y z, also checks the sign of Y.
    mean = np.array([1, 2, -2])/3
    cost = monomial_operator("xyz")
    assert ppt_minimum(cost, mean, 3)["objective"] == pytest.approx(np.prod(mean), abs=1e-7)


def test_quartic_symbol_at_rays_and_pole():
    for t in (0, 1, 0.7+0.9j, -0.31j):
        u = abs(t)**2
        expected = (abs(u - 3/7 + np.sqrt(5/21)*t**3)**2 + (1-3*u+u**2)**2)/(1+u)**4
        xyz = np.array([2*np.real(t), 2*np.imag(t), 1-u])/(1+u)
        x, y, z = xyz
        a, b = (1+z)/2, (1-z)/2
        d = b-3*a/7
        cartesian = a*a*d*d+(5/21)*a*b**3+np.sqrt(5/21)*d*(x**3-3*x*y*y)/4+(1-5*a*b)**2
        occupations = np.array([np.sqrt(comb(4, i))*t**i for i in range(5)])/(1+u)**2
        assert np.vdot(occupations, quartic_operator() @ occupations).real == pytest.approx(expected)
        assert cartesian == pytest.approx(expected)
    assert quartic_operator()[-1, -1] == 1


def test_exact_certificates_and_extensions():
    data = json.loads((ROOT / "runs/qubit/qb-moments/levels.json").read_text())
    assert certificate.tura_list()["cut_ranks"] == [5, 7, 8]
    roof = certificate.roof_bracket(data["roof_witness"])
    lower = certificate.five_particle_bound(data["five_particle_witness"])["lower_decimal"]
    assert 0 < Fraction(lower) <= Fraction(roof["lower"])
    for n in (4, 5, 6):
        result = ppt_minimum(quartic_operator(), np.zeros(3), n)
        target = 0 if n == 4 else float(roof["outward_decimal"][0])
        assert result["objective"] == pytest.approx(target, abs=1e-7)
        assert min(result["cut_min_eigenvalues"]) > -1e-7


def test_rejects_bad_inputs():
    with pytest.raises(ValueError, match="ball"):
        ppt_minimum(np.eye(2), [1, 1, 0], 1)
    with pytest.raises(ValueError, match="degree"):
        ppt_minimum(np.eye(4), [0, 0, 0], 2)
    with pytest.raises(ValueError, match="Hermitian"):
        ppt_minimum(np.array([[0, 1], [0, 0]]), [0, 0, 0], 1)
    with pytest.raises(ValueError, match="cut"):
        partial_transpose(np.eye(3), 3)
    with pytest.raises(ValueError, match="missing"):
        state_from_moments(2, {(0, 0): 1})
    with pytest.raises(ValueError, match="axes"):
        monomial_operator("r")
