"""Check conditioning geometry and path pivots independently of the reported tail table.
Command: bin/light -- .venv/bin/python -B -m pytest -p no:cacheprovider test/al-smoothed
"""
from itertools import combinations
from pathlib import Path
import sys

import numpy as np
import pytest
from scipy.linalg import expm
from scipy.optimize import linprog

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src/al-smoothed"))
from local import columns, repaired_preparation, solve, system
from study import formation_components, master_breakpoints, product_roots, rebit_components


def test_newton_jacobian_and_repair():
    x = np.array([.56, .42, .3, 2.85, -.09, .01, .59])
    mean = np.array([.2, .3])
    _, actual = system(x, mean)
    directions = 1e-6 * np.eye(7)
    expected = np.array([(system(x+h, mean)[0]-system(x-h, mean)[0])/2e-6
                         for h in directions]).T
    np.testing.assert_allclose(actual, expected, atol=2e-10)
    weights, atoms = repaired_preparation(x, mean)
    assert min(weights) > -2e-15
    np.testing.assert_allclose(weights.sum(), 1)
    np.testing.assert_allclose(weights @ atoms, mean, atol=1e-14)
    np.testing.assert_allclose(np.linalg.norm(atoms, axis=1), 1)


@pytest.mark.parametrize("target", [(.2, .3), (0., 0.), (-.25, .2)])
def test_endpoints_against_exact_roof(target):
    result = solve(target)
    exact = target[1]**2
    for row in result["iterates"]:
        assert row["lower"] <= exact + 1e-15 <= row["upper"] + 3e-15
        assert row["far"] > 0
    assert len(result["iterates"]) <= 5
    assert result["iterates"][-1]["upper"] - result["iterates"][-1]["lower"] <= 1e-12


def test_quadratic_curvature_by_direct_differentiation():
    a, b = -.24, .38
    mean = np.array([.22, -.43])
    gap, component = rebit_components(a, b, mean)
    assert gap == pytest.approx(2*np.hypot(a, b))
    q = np.array([[a,b],[b,-a]])
    eigen, axes = np.linalg.eigh(q)
    unit = axes[:, 1]
    projection = mean @ unit
    # Slack = gap * (n dot unit - projection)^2 / (4+gap).
    exact_curvature = 2*gap*(1-projection**2)/(4+gap)
    assert component["curvature"] == pytest.approx(exact_curvature)
    assert component["weight"] > 0
    assert component["singular"] > 0


def test_formation_geometry_against_spin_flip_and_direct_entropy():
    rng = np.random.default_rng(328)
    z = rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
    basis = expm(.2j*(z+z.conj().T))[:, [0,3]]
    mean = np.array([0., 0., .3])
    stats = formation_components(basis, mean)
    y = np.array([[0, -1j], [1j, 0]])
    scaled = basis @ np.diag(np.sqrt([.65,.35]))
    singular = np.linalg.svd(scaled.T @ np.kron(y, y) @ scaled, compute_uv=False)
    assert stats["concurrence"] == pytest.approx(singular[0]-singular[1])
    roots = product_roots(basis)
    ends, _ = roots.chord(mean)
    # Differentiate physical pure entropy minus the tangent of the independently fitted roof.
    h = 2e-5
    grad = np.array([(roots.formation(mean+h*e)-roots.formation(mean-h*e))/(2*h)
                     for e in np.eye(3)])
    floor = np.inf
    for atom in ends:
        transverse = np.linalg.svd(atom[None,:], full_matrices=True)[2][1:]
        def slack(offset):
            n = atom + offset @ transverse
            x, yy, zz = n/np.linalg.norm(n)
            projector = np.array([[1+zz, x-1j*yy], [x+1j*yy, 1-zz]])/2
            ket = basis @ np.linalg.eigh(projector)[1][:,-1]
            spectrum = np.linalg.svd(ket.reshape(2,2), compute_uv=False)**2
            return -spectrum @ np.log2(spectrum) - np.array([x, yy, zz]) @ grad
        step = 1e-3
        hessian = np.empty((2,2))
        for i,j in [(0,0), (0,1), (1,0), (1,1)]:
            v, w = step*np.eye(2)[[i,j]]
            hessian[i,j] = (slack(v+w)-slack(v-w)-slack(-v+w)+slack(-v-w))/(4*step**2)
        floor = min(floor, np.linalg.eigvalsh(hessian)[0])
    assert stats["curvature"] == pytest.approx(floor, rel=5e-5)


@pytest.mark.parametrize("dim", [2,3])
def test_pivots_by_independent_primal_lp(dim):
    rng = np.random.default_rng(123)
    points = rng.normal(size=(13, dim))
    points /= np.linalg.norm(points, axis=1)[:,None]
    moments = np.vstack([np.ones(len(points)), points.T])
    # All projected basis feasibility endpoints partition the axis. Midpoints identify
    # each genuinely optimal basis, independently of the lifted convex-hull routine.
    cuts = {-.5, .5}
    unit = np.eye(dim+1)
    for indices in combinations(range(len(points)), dim+1):
        m = moments[:, indices]
        p0, p1 = np.linalg.solve(m, unit[:, :2]).T
        for x in -p0[np.abs(p1)>1e-11]/p1[np.abs(p1)>1e-11]:
            if -.5 < x < .5:
                cuts.add(float(x))
    cuts = sorted(cuts)
    previous = None
    bases = 0
    for a,b in zip(cuts[:-1],cuts[1:]):
        if b-a < 1e-10:
            continue
        result = linprog(points[:,0]**2, A_eq=moments,
                         b_eq=unit[:,0]+(a+b)/2*unit[:,1], bounds=(0,None), method="highs")
        if result.success:
            support = tuple(np.nonzero(result.x>1e-8)[0])
            bases += support != previous
            previous = support
    assert master_breakpoints(points) == max(0, bases-1)


def test_refuse_degenerate_or_out_of_scope_inputs():
    with pytest.raises(ValueError):
        rebit_components(0, 0, np.zeros(2))
    with pytest.raises(ValueError):
        formation_components(np.eye(4)[:,[0,3]], np.zeros(3))
    with pytest.raises(ValueError):
        master_breakpoints(np.zeros((5,2)))
    with pytest.raises(ValueError):
        solve((.8, .2))
def test_degree_five_jets_with_an_extra_dependent_column():
    import sympy as sp
    t = sp.symbols("t", real=True)
    x, y = (1-t*t)/(1+t*t), 2*t/(1+t*t)
    atoms = (0, 1, -1)
    extra = sp.Rational(1, 2)
    a = sp.Matrix([[1, x.subs(t,i), y.subs(t,i)] for i in atoms])
    cardinal = sp.Matrix([[1,x,y]])*a.inv()
    nonzero = [f for f in cardinal if f.subs(t,extra) != 0]
    b = nonzero[0]*nonzero[1]
    # The correction preserves the three active values and gradients.
    patches = [b**2, b**2*(y-y.subs(t,extra))]
    for f in patches:
        for i in atoms:
            assert f.subs(t,i) == sp.diff(f,t).subs(t,i) == 0
    assert sp.Matrix([[sp.diff(f,t,j).subs(t,extra) for f in patches]
                      for j in [0,1]]).det() != 0
    # Degree 5 cardinal corrections separately control each quadratic jet.
    for index, centre in enumerate(atoms):
        tangent = y if centre == 0 else x
        local = tangent-tangent.subs(t,centre)
        jets = [cardinal[index]**3*local**j for j in range(3)]
        assert sp.Matrix([[sp.diff(f,t,j).subs(t,centre) for f in jets]
                          for j in range(3)]).det() != 0
        for other in set(atoms)-{centre}:
            for f in jets:
                assert all(sp.diff(f,t,j).subs(t,other) == 0 for j in range(3))


def test_multiplier_hermitian_projection_off_stationarity():
    rng = np.random.default_rng(945)
    z = rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
    support = np.linalg.qr(z)[0][:,:2]
    frame = np.linalg.qr(z[:,:2])[0].T
    root_values = np.array([.88, np.sqrt(1-.88**2)])
    d = np.diag(root_values)
    rho = d@d
    raw = np.zeros((2,2), dtype=complex)
    moment = np.zeros_like(raw)
    cost = 0.
    for u in frame.T:
        amplitude = support @ d @ u
        p = np.vdot(amplitude,amplitude).real
        psi = amplitude.reshape(2,2)
        eigen, basis = np.linalg.eigh(psi@psi.conj().T/p)
        minus_log = (basis * -np.log2(eigen)) @ basis.conj().T
        physical_gradient = np.kron(minus_log, np.eye(2)) @ amplitude
        h = d @ support.conj().T @ physical_gradient
        raw += np.outer(support.conj().T @ physical_gradient, (d@u).conj())
        moment += np.outer(h, u.conj())
        cost += p*(-eigen @ np.log2(eigen))
    short = raw @ np.linalg.inv(rho)
    field = np.linalg.inv(d) @ ((moment+moment.conj().T)/2) @ np.linalg.inv(d)
    assert np.linalg.norm(short-short.conj().T) > .001
    np.testing.assert_allclose(field, (short+short.conj().T)/2, atol=1e-14)
    assert np.trace(field@rho).real == pytest.approx(cost)
def test_transport_replays_on_both_costs():
    import json
    from fractions import Fraction
    from transport import verify
    rows = json.loads((ROOT/"runs/al-smoothed/transport.json").read_text())["cases"]
    for row in rows:
        eps = Fraction(row["tolerance"])
        assert Fraction(row["sup_norm_upper"]) <= eps/4
        inner, outer = row["perturbed_certificate"], row["original_certificate"]
        assert verify(row["perturbed"], inner, str(eps/2))
        assert verify(row["original"], outer, str(eps))
        assert Fraction(outer["L"]) <= Fraction(row["original_exact"]) <= Fraction(outer["U"])
        assert outer["ensemble"] == inner["ensemble"]
