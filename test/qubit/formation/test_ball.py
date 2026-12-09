"""Do the product roots, equal-cost chord and spin-flip spectrum give the same cost?
Command from the repository root: bin/light -- .venv/bin/python -B -m pytest -p no:cacheprovider test/qubit/formation
"""
import sys
from pathlib import Path

import numpy as np
import pytest
from scipy.special import entr

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from src.qubit.formation.ball import entanglement_of_formation, entropy_of_concurrence, product_roots


def logical(r):
    x, y, z = r
    return np.array([[1+z, x-1j*y], [x+1j*y, 1-z]])/2


def wootters(rho):
    # Wootters' nonzero lambdas via singular values of sqrt(rho) times its spin flip.
    vals, vecs = np.linalg.eigh(rho)
    sqrt_rho = (vecs * np.sqrt(np.where(vals > 4e-15, np.maximum(vals, 0), 0))) @ vecs.conj().T
    y = np.array([[0, -1j], [1j, 0]])
    lambdas = np.linalg.svd(sqrt_rho @ np.kron(y, y) @ sqrt_rho.conj(), compute_uv=False)
    return max(0., lambdas[0] - sum(lambdas[1:]))


def pure_c(basis, n):
    spinor = np.linalg.eigh(logical(n))[1][:, -1]
    return 2*abs(np.linalg.det((basis @ spinor).reshape(2, 2)))


def random_checks(seed, count):
    rng = np.random.default_rng(seed)
    errors = dict(wootters=0., root=0., mean=0., unit=0., equal_cost=0., formation=0., physical_input=0., endpoint_entropy=0.)
    for _ in range(count):
        basis = np.linalg.qr(rng.normal(size=(4, 2)) + 1j*rng.normal(size=(4, 2)))[0]
        r = rng.normal(size=3)
        r *= rng.uniform(0, 1)/np.linalg.norm(r)
        geom = product_roots(basis)
        c = geom.concurrence(r)
        rho = basis @ logical(r) @ basis.conj().T
        independent = wootters(rho)
        ends, weights = geom.chord(r)
        observed = [pure_c(basis, n) for n in ends]
        errors['wootters'] = max(errors['wootters'], abs(c-independent))
        errors['formation'] = max(errors['formation'], abs(geom.formation(r)-entropy_of_concurrence(independent)))
        errors['root'] = max(errors['root'], *(pure_c(basis, n) for n in geom.points))
        errors['physical_input'] = max(errors['physical_input'], abs(entanglement_of_formation(rho)-geom.formation(r)))
        for n in ends:
            physical = basis @ np.linalg.eigh(logical(n))[1][:, -1]
            spectrum = np.linalg.svd(physical.reshape(2, 2), compute_uv=False)**2
            errors['endpoint_entropy'] = max(errors['endpoint_entropy'], abs(entr(spectrum).sum()/np.log(2)-geom.formation(r)))
        errors['mean'] = max(errors['mean'], np.linalg.norm(weights @ ends-r))
        errors['unit'] = max(errors['unit'], max(abs(np.linalg.norm(ends, axis=1)-1)))
        errors['equal_cost'] = max(errors['equal_cost'], max(abs(np.array(observed)-c)))
    return errors


def test_random_wootters_first():
    assert max(random_checks(9709029, 180).values()) < 2e-12


def test_poles_double_all_real_restriction():
    eye = np.eye(4)
    r = [.3, -.4, .2]
    canonical = product_roots(eye[:, [0, 3]])
    assert canonical.concurrence(r) == pytest.approx(.5)
    double = product_roots(np.column_stack((eye[0], (eye[1]+eye[2])/np.sqrt(2))))
    assert double.concurrence(r) == pytest.approx(.4)
    ends, weights = double.chord(r)
    assert np.allclose(ends[:, 2], .2) and np.allclose(weights @ ends, r)
    all_products = product_roots(eye[:, :2])
    assert not all_products.points and all_products.formation(r) == 0
    bell = np.column_stack((eye[0]+eye[3], eye[1]-eye[2]))/np.sqrt(2)
    assert product_roots(bell).concurrence([0, 0, 0]) == pytest.approx(0, abs=1e-14)
    assert pure_c(bell, np.array([.6, 0, .8])) == pytest.approx(1)
    for n in ([0, 0, 1], [1, 0, 0]):
        ends, weights = canonical.chord(n)
        assert np.allclose(weights @ ends, n)
        assert canonical.formation(n) == pytest.approx(float(n[0]))


def test_refuse_bad_inputs():
    with pytest.raises(ValueError):
        product_roots(np.ones((4, 2)))
    with pytest.raises(ValueError):
        product_roots(np.eye(6, 2))
    with pytest.raises(ValueError):
        product_roots(np.eye(4, 2)).formation([0, 0, 1.1])
    with pytest.raises(ValueError):
        entropy_of_concurrence(-.01)
    with pytest.raises(ValueError):
        entanglement_of_formation(np.eye(4)/4)
    with pytest.raises(ValueError):
        entanglement_of_formation(np.diag([-1., 0, 0, 2.]))
    bell = np.array([1., 0, 0, 1.])/np.sqrt(2)
    assert entanglement_of_formation(np.outer(bell, bell)) == pytest.approx(1)


def test_antipodal_marks_need_a_scale_and_local_filter_reweights():
    eye = np.eye(4)
    other = np.column_stack((eye[0], (eye[2]+eye[3])/np.sqrt(2)))
    assert product_roots(other).concurrence([1, 0, 0]) == pytest.approx(1/np.sqrt(2))
    basis = eye[:, [0, 3]]
    r = np.array([.3, .4, -.1])
    rho = basis @ logical(r) @ basis.T
    a = np.array([[1.1, .2j], [.3, .8]])
    b = np.array([[.9, -.1], [.2j, .7]])
    filt = np.kron(a, b)
    raw = filt @ rho @ filt.conj().T
    trace = raw.trace().real
    image_basis = np.linalg.qr(filt @ basis)[0]
    state = image_basis.conj().T @ raw @ image_basis / trace
    image_r = [2*state[1, 0].real, 2*state[1, 0].imag, (state[0, 0]-state[1, 1]).real]
    expected = abs(np.linalg.det(a)*np.linalg.det(b))*.5/trace
    assert product_roots(image_basis).concurrence(image_r) == pytest.approx(expected)


def test_quadratic_matrix_and_certificate_at_a_generic_mean():
    from src.qubit.moments.sphere import PAULI, lift_operator, monomial_operator, ppt_minimum
    from src.qubit.formation.ball import SPIN_FLIP
    rng = np.random.default_rng(128)
    basis = np.linalg.qr(rng.normal(size=(4, 2)) + 1j*rng.normal(size=(4, 2)))[0]
    r = np.array([.18, -.35, -.27])
    geom = product_roots(basis)
    a, b = geom.points
    g = geom.scale**2
    op = np.eye(3, dtype=complex)
    for i, axis in enumerate("xyz"):
        op -= (a[i]+b[i]) * lift_operator(PAULI[axis], 2)
        for j, other in enumerate("xyz"):
            op += a[i]*b[j]*monomial_operator(axis+other)
    expected = geom.concurrence(r)**2
    assert ppt_minimum(g*op, r, 2, tolerance=1e-8)["objective"] == pytest.approx(expected, abs=1e-8)
    # Osborne's extension of the pure tangle by the physical spin flip
    # and its traceless quadratic correction are built separately.
    def extended(v):
        rho = basis @ logical(v) @ basis.conj().T
        return np.trace(rho @ SPIN_FLIP @ rho.conj() @ SPIN_FLIP).real

    eye = np.eye(3)
    matrix = np.array([[(extended(u+v)-extended(u-v)-extended(-u+v)+extended(-u-v))/8
                        for v in eye] for u in eye])
    osborne = extended(r) + np.linalg.eigvalsh(matrix)[0]*(1-r@r)
    assert osborne == pytest.approx(expected, abs=1e-12)
    for n in rng.normal(size=(30, 3)):
        n /= np.linalg.norm(n)
        assert pure_c(basis, n)**2 == pytest.approx(g*(1-a@n)*(1-b@n), abs=1e-13)


def test_nearly_coincident_roots_still_produce_a_flat_chord():
    rng = np.random.default_rng(38)
    eye = np.eye(4)
    for epsilon in (0., 1e-14, 1e-7):
        first = (eye[0]+epsilon*eye[3])/np.hypot(1., epsilon)
        basis = np.column_stack((first, (eye[1]+eye[2])/np.sqrt(2)))
        for _ in range(15):
            unitary = np.linalg.qr(rng.normal(size=(2, 2)) + 1j*rng.normal(size=(2, 2)))[0]
            rotated = basis @ unitary
            r = np.array([.31, -.27, .39])
            geometry = product_roots(rotated)
            ends, weights = geometry.chord(r)
            assert np.allclose(weights @ ends, r, atol=1e-14, rtol=0)
            for n in ends:
                assert pure_c(rotated, n) == pytest.approx(geometry.concurrence(r), abs=3e-13)
