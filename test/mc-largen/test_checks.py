"""Run bin/light -- .venv/bin/python -B -m pytest -q test/mc-largen."""
import importlib.util
import math
from pathlib import Path

import numpy as np
import pytest
from scipy.integrate import quad

path = Path(__file__).resolve().parents[2] / 'src/mc-largen/checks.py'
spec = importlib.util.spec_from_file_location('mc_largen_checks', path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def test_qubit_transpose_and_spectrum():
    bell = np.array([1.,0,0,1])/math.sqrt(2)
    p = np.outer(bell,bell)
    pt = module.partial_transpose(p,2)
    np.testing.assert_allclose(np.linalg.eigvalsh(pt), [-.5,.5,.5,.5], atol=1e-13)
    np.testing.assert_allclose(module.partial_transpose(pt,2), p, atol=1e-13)


def test_law_against_independent_moments_and_upper_quadrature():
    # Four freely independent symmetric signs give the Kesten density for their sum.
    # Transformed coordinate: x=(1+sqrt(3)*cos(theta))/2 for P transposed.
    def measure(theta):
        return 6*math.sin(theta)**2/(math.pi*(4-3*math.cos(theta)**2))
    def x(theta):
        return (1 + math.sqrt(3)*math.cos(theta))/2
    for order, exact in enumerate([1,.5,.5,.5,35/64,79/128]):
        assert quad(lambda theta: measure(theta)*x(theta)**order, 0, math.pi)[0] == pytest.approx(exact, abs=1e-12)
    zero = math.acos(-1/math.sqrt(3))
    lim = module.limits()
    u = 2*quad(lambda theta: measure(theta)*x(theta)**2, zero, math.pi)[0]
    assert u == pytest.approx(lim['negative_second'], abs=1e-13)
    upper = quad(lambda theta: module.binary_entropy(math.sin(theta)**2),0,math.pi/2)[0]*2/math.pi
    assert upper == pytest.approx(lim['upper'], abs=1e-12)
    assert lim['lower'] > .0094


def test_sample_and_domain():
    assert module.sample(1,9103)['lower'] < 1e-25
    s = module.sample(2,9103)
    assert 0 < s['lower'] <= s['upper'] <= 1
    assert module.gap(182,.11) < 0 < module.gap(183,.11)
    with pytest.raises(ValueError):
        module.sample(0,0)
    with pytest.raises(ValueError):
        module.gap(1,.5)
    with pytest.raises(ValueError):
        module.partial_transpose(np.eye(3),2)
    with pytest.raises(ValueError):
        module.lower_bound(-1,1)


def test_product_pencil_and_tensor_witness():
    m = 4
    rng = np.random.default_rng(5762)
    g = rng.normal(size=(m,2*m)) + 1j*rng.normal(size=(m,2*m))
    z, v = np.linalg.eig(-np.linalg.solve(g[:,m:], g[:,:m]))
    rays = np.vstack((v,v*z))
    np.testing.assert_allclose(g @ rays, 0, atol=1e-12)
    assert np.linalg.matrix_rank(rays, tol=1e-10) == m
    q = np.linalg.qr(rays)[0]
    proj = q @ q.conj().T
    pt = module.partial_transpose(proj,m)
    w, basis = np.linalg.eigh(pt)
    neg = np.maximum(0,-w)
    h = module.partial_transpose((basis*neg) @ basis.conj().T,m)
    b = 1.5*neg.max()
    field = np.eye(2*m)-h/(1+b)
    partial = np.linalg.eigvalsh(module.partial_transpose(field,m))
    assert partial.min() >= -1e-12 and partial.max() <= 1+1e-12
    fw, fb = np.linalg.eigh(field)
    log_field = (fb*np.log2(fw)) @ fb.conj().T
    value = np.trace(proj @ log_field).real/m
    lower = module.lower_bound(neg @ neg/m, neg.max())
    assert 0 < lower <= value
    # Evaluate the additive witness on entangled two-rung inputs directly.
    two_field = np.kron(log_field,np.eye(2*m)) + np.kron(np.eye(2*m),log_field)
    for _ in range(8):
        x = rng.normal(size=m*m) + 1j*rng.normal(size=m*m)
        ray = np.kron(q,q) @ (x/np.linalg.norm(x))
        matrix = ray.reshape(2,m,2,m).transpose(0,2,1,3).reshape(4,m*m)
        schmidt = np.linalg.svd(matrix,compute_uv=False)**2
        assert np.vdot(ray,two_field @ ray).real <= -sum(schmidt*np.log2(schmidt)) + 1e-12


def test_nearby_rank_comparison_rational_margin():
    # Conservative rational bounds from the two integration intervals in the proof.
    from fractions import Fraction as F
    u_floor = 2*F(1,7)*(F(1,15)*F(3,10)**2+F(1,5)**3)
    assert u_floor == F(1,250)
    c_floor = u_floor/(2*(1+F(11,20))*F(7,10))
    assert c_floor > F(9,5000)
    assert c_floor - F(1,500)*F(4,5) > F(42,10**6)


def test_conjugate_bell_insertion_with_nonscalar_fields():
    rng = np.random.default_rng(6251)
    d = 3
    atoms = []
    fields = []
    for _ in range(2):
        u = np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
        for v in u.T:
            atoms.append(v)
            h = rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
            fields.append(h @ h.conj().T)
    bell = np.eye(d).reshape(-1)/math.sqrt(d)
    p = np.outer(bell,bell)
    h = .2
    filt = np.eye(d*d)-h*p
    change = np.zeros_like(p, dtype=complex)
    cross = 0j
    for a,qa in zip(atoms,fields):
        for b,qb in zip(atoms,fields):
            w = np.kron(a,b.conj())
            z = filt @ w
            change += np.outer(z,z.conj())/len(atoms)**2
            op = np.kron(qa,np.eye(d))+np.kron(np.eye(d),qb.conj())
            cross += np.vdot(w,p @ op @ w)/len(atoms)**2
    np.testing.assert_allclose(change+(2*h-h*h)*p/d**2, np.eye(d*d)/d**2, atol=1e-13)
    c = sum(np.vdot(a,q @ a) for a,q in zip(atoms,fields))/len(atoms)
    np.testing.assert_allclose(cross,2*c/d**2,atol=1e-13)


def test_phase_word_fourth_moment():
    from itertools import product
    amps = np.array([.2+.1j,-.3j,.5])
    # Fourth roots integrate the two positive and two negative phase factors exactly.
    observations = [abs(np.dot(amps,v))**2 for v in product([1.,1j,-1.,-1j], repeat=3)]
    p = np.vdot(amps,amps).real
    assert np.mean(observations) == pytest.approx(p, abs=1e-13)
    assert np.mean(np.square(observations)) == pytest.approx(2*p*p-sum(abs(amps)**4), abs=1e-13)


def test_half_rank_spectral_trial():
    root3 = math.sqrt(3)
    def integrate(weight):
        def integrand(theta):
            x = (1+root3*math.cos(theta))/2
            f = min(1.,max(0.,(.2-x)/.4))
            density = 12*math.sin(theta)**2/(math.pi*(4-3*math.cos(theta)**2))
            return density*weight(x,f)
        corners = [math.acos((2*y-1)/root3) for y in (.2,-.2)]
        return quad(integrand,0,math.pi,points=corners,epsabs=1e-13)[0]
    mean = integrate(lambda x,f:f)
    second = integrate(lambda x,f:f*f)
    signal = integrate(lambda x,f:-x*f)
    w = second - (mean+signal)**2
    trial = signal/(w+1.5*signal)
    curvature = (-math.log1p(-1.5*trial)-1.5*trial)/(1.5**2)
    direct = (trial*signal-w*curvature)/math.log(2)
    assert direct == pytest.approx(module.limits()['ramp_lower'],abs=1e-13)
    assert direct > .01995
    with pytest.raises(ValueError):
        module.half_rank_bound(-1,1)
    with pytest.raises(ValueError):
        module.half_rank_bound(.5,1)
