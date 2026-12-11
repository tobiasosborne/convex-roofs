"""Check the word-space information comparison by direct integration and exact algebra.
From repo root: bin/light -- .venv/bin/python -B -m pytest -q test/mc-free
"""
from itertools import product
from pathlib import Path
import sys
import json

import numpy as np
from numpy.testing import assert_allclose
import pytest
import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT/'src/mc-free'))
import words
import part2


def quadrature(k):
    # Squared coordinates of a uniform complex ray are uniform on the simplex.
    # Integrate each degree-four moment by three Gauss points and five phases.
    from scipy.special import roots_jacobi
    factors = []
    for i in range(1, k):
        a, b = roots_jacobi(3, k-1-i, 0)
        factors.append(list(zip((a+1)/2, b/b.sum())))
    for choice in product(*factors):
        v, wt = np.array(choice).T
        mag = np.sqrt(np.r_[v, 1]*np.r_[1, np.cumprod(1-v)])
        for theta in product(range(5), repeat=k-1):
            ray = mag*np.exp((2j*np.pi/5)*np.r_[0, theta])
            yield wt.prod()/5**(k-1), np.outer(ray, ray.conj())


@pytest.mark.parametrize('k', [2, 3])
@pytest.mark.parametrize('root', [True, False])
@pytest.mark.parametrize('scale', [.8, 1., 1.4])
def test_local_blocks(k, root, scale):
    t = float(part2.region(k))*scale
    h = k*k-1
    edge = np.sqrt(t if root else t*(1-t))
    r = 2*(t+np.sqrt(h*t*(1-t)))
    u = t/r
    z = .5+.4/k
    g = 1-r*r/(k+1)
    alpha = .5-u
    letters = words.letters(k)
    mats = np.zeros((h+1, h+1, h+1), complex)
    second = np.zeros((h, h+1, h, h+1), complex)
    for wt, pr in quadrature(k):
        block = words.block(pr, letters, u, root)
        block[1:, 0] *= edge/(r*np.sqrt(u if root else u*(1-u)))
        block[0, 1:] = block[1:, 0].conj()
        assert np.linalg.eigvalsh(block)[0] >= -2e-12
        val = r*np.einsum('iab,ba->i', letters, pr)
        mats += wt*np.r_[1, val][:, None, None]*block
        second += wt*np.einsum('ij,uv->iujv', np.outer(val, val), block)
    want = np.zeros_like(mats)
    want[0] = np.diag([1 if root else alpha]+[1-alpha]*h)
    for i, a in enumerate(letters):
        want[i+1, 0, i+1] = want[i+1, i+1, 0] = edge
        want[i+1, 1:, 1:] = t*words.mul(a, letters)
    assert_allclose(mats, want, atol=2e-12)
    coeff = np.einsum('iab,jbc,lca->ijl', letters, letters, letters)/k
    cov = np.einsum('ijl,luv->iujv', coeff, mats[1:])-second
    mass = np.diag([1 if root else alpha+(z-alpha)*g]+[1-alpha-(z-alpha)*g]*h)
    cov += np.einsum('ij,uv->iujv', np.eye(h), mass)
    par = cov[:, 0, :, 0]
    row = cov[:, 0, :, 1:].reshape(h, -1)
    child = cov[:, 1:, :, 1:].reshape(h*h, -1)
    X = coeff.transpose(2, 0, 1).reshape(h, -1)
    F = np.eye(h*h).reshape(h, h, h*h).transpose(1, 0, 2).reshape(h*h, h*h)
    J = np.outer(np.eye(h).ravel(), np.eye(h).ravel())
    A = X.conj().T@X+J
    D = np.einsum('iab,jbc,ucd,vda->iujv', letters, letters, letters, letters,
                  optimize=True).reshape(h*h, -1)/k
    I = np.eye(h*h)
    ml = (k*I+A+D@F)/(k+2)
    mr = (k*I+F@A@F+D)/(k+2)
    mq = (I-(ml+mr)/k+(k*(I+F+J)+(I+F)@A@(I+F)+D+D@F)/(k*(k+3)))/k
    b = 1-z*g-alpha*r*r/(k+1)
    assert_allclose(par, (1 if root else z)*g*np.eye(h), atol=2e-12)
    assert_allclose(row, edge*X@(I-r/(k+2)*(I+F)), atol=2e-12)
    assert_allclose(child, (b-t)*I+t*A-r*r*(u*ml+(.5-k*u)*mq), atol=2e-12)
    assert_allclose(D@X.conj().T, -(I+F)@X.conj().T, atol=2e-12)
    assert_allclose(D@J, -J, atol=2e-12)
    y = edge**2/par[0, 0].real
    schur = child-row.conj().T@np.linalg.solve(par, row)
    p, q = (k*k-4)/2, k*k/2
    v = np.sqrt([p, q])
    rhs = (b-t)*np.eye(2)+t*np.outer(v, v)
    rhs -= r*r*np.array([[(1+u*(p-k-2))/(k+2), u*np.sqrt(p*q)/(k+2)],
                         [u*np.sqrt(p*q)/(k+2), u*k/2]])
    v[0] *= 1-2*r/(k+2)
    rhs -= y*np.outer(v, v)
    cols = [(I+sign*F)@X.conj().T/(2*np.sqrt(weight))
            for sign, weight in ((1, p), (-1, q)) if weight]
    W = np.hstack(cols)
    assert_allclose(W.conj().T@schur@W, np.kron(rhs[-len(cols):, -len(cols):],
                                                np.eye(h)), atol=2e-12)
    assert_allclose(schur@J, (b+t*(h-1)-r*r*alpha)*J, atol=2e-12)
    if scale <= 1:
        assert np.linalg.eigvalsh(schur)[0] > 0


def test_signs():
    data = json.loads((ROOT/'runs/mc-free/part2.json').read_text())
    assert json.loads(json.dumps(part2.verify())) == data['sign_tests']
    for row in data['thresholds']:
        assert str(part2.region(row['k'])) == row['new_exact']
        assert row['new'] > row['old']
    with pytest.raises(ValueError):
        part2.region(1)


def test_division_free_signs():
    # A second check. Form the inequalities directly in the shifted
    # variables, without rational functions, cancellation or binomial expansion.
    _, j, w, s = sp.polys.rings.ring('j,w,s', sp.ZZ)
    def positive(poly):
        pairs = {}
        for (i, l, a), val in poly.items():
            pair = pairs.setdefault((i, l), [0, 0])
            pair[a % 2] += int(val)*2**(a//2)
        assert any(pairs[0, 0])
        for a, b in pairs.values():
            if a*b < 0:
                assert a*(a*a-2*b*b) > 0
            else:
                assert min(a, b) >= 0
    k = j+2
    d, n = 4*k*(1+w), (2*k-1)*s
    h = k*k-1
    H = h*d*d+n*n
    R = 2*n*(h*d+n)
    Z, N = 5*k+4, 10*k*(k+1)
    G = (k+1)*H**2-R**2
    positive(G)
    # Twice b-t in units of 1/(N H^2).
    B = 20*k*(G+R**2-(k+1)*n*n*H)-2*Z*G-10*k*(R**2-2*R*n*n)
    positive(B+2*N*h*n*n*H-N*(R**2-2*R*n*n))
    positive(k*(k+2)*(k+3)*B-N*(4*k**2*(k+3)*R*n*n+
                                      (R**2-2*k*R*n*n)*(k*k+5*k+2)))
    # Before subtracting the rank-one term, diagonals and twice
    # the coefficient of sqrt(pq) in units of 2 N (k+2) H^2.
    P, Q = k*k-4, k*k
    U = (k+2)*(B+P*N*n*n*H)-N*(2*R**2+(P-2*k-4)*R*n*n)
    V = (k+2)*(B+Q*N*n*n*H-N*R*n*n*k)
    C = N*((k+2)*n*n*H-R*n*n)
    Y = N*n*n*(H-n*n)
    E = (k+2)*H-2*R
    positive(Z*G*V-Y*N*(k+2)*H**2*Q)
    # The quadratic term cancels in the determinant.
    positive(Z*G*(k+2)*(U*V-P*Q*C**2)-Y*N*(
        P*E**2*V+Q*((k+2)*H)**2*U-2*P*Q*C*E*(k+2)*H))


@pytest.mark.parametrize('k', [2, 3])
def test_linear_covariance(k):
    # Independent quadrature of Statement 13, using a fixed compression.
    from scipy.linalg import block_diag
    base = words.letters(k)
    t = 1/(12*k*k)
    r = (k+1)*((k-2)*t+2*np.sqrt((k-1)*t*(1-t)))+1e-3
    h = k*k-1
    V = np.vstack((np.sqrt(1-t)*np.kron(np.eye(k).reshape(k*k, 1)/np.sqrt(k), np.eye(k)),
                   np.sqrt(t)*np.eye(k)))
    def T(a):
        return V.conj().T@block_diag(np.kron(a, np.eye(k*k)), a)@V
    second = np.zeros((h, k, h, k), complex)
    first = np.zeros((h, k, k), complex)
    for wt, pr in quadrature(k):
        val = r*np.einsum('iab,ba->i', base, pr)
        effect = np.eye(k)+(k+1)/r*(k*T(pr)-np.eye(k))
        assert np.linalg.eigvalsh(effect)[0] > 0
        first += wt*val[:, None, None]*effect
        second += wt*np.einsum('ij,uv->iujv', np.outer(val, val), effect)
    assert_allclose(first, [T(a) for a in base], atol=2e-12)
    G = np.block([[T(a@b) for b in base] for a in base])-second.reshape(k*h, k*h)
    v = r/(k+2)
    want = (1-r**2/(k+1))*np.eye(h*k)+sum(
        np.kron((1-v)*words.mul(a, base, 'right')-v*words.mul(a, base), T(a)) for a in base)
    assert_allclose(G, want, atol=2e-12)
    assert np.linalg.eigvalsh(G)[0] > 0


@pytest.mark.parametrize('k', [2, 3])
def test_mutual_information_with_reference(k):
    # Compress to the empty word and its children. The parent part
    # at length one is required for the identity to be preserved.
    t = float(part2.region(k))
    r = 2*(t+np.sqrt((k*k-1)*t*(1-t)))
    assert r > 1
    u = t/r
    base = words.letters(k)
    j = np.arange(k*k*3).reshape(-1, 3)
    v = np.cos(j)+1j*np.sin(np.sqrt(2)*j)
    v /= np.linalg.norm(v)
    y = np.zeros((3*k, 3*k), complex)
    marginal = v.T@v.conj()
    def entropy(x):
        values = np.linalg.eigvalsh(x)
        assert values.min() >= -1e-12
        vals = values[values > 0]
        return -np.dot(vals, np.log2(vals))
    measured_info = entropy(marginal)
    for wt, pr in quadrature(k):
        block = words.block(pr, base, u, True)
        block[1:, 0] *= np.sqrt(t/u)/r
        block[0, 1:] = block[1:, 0].conj()
        block[1:, 1:] += (.5-u)*np.eye(k*k-1)
        record = wt*v.T@block.T@v.conj()
        prob = np.trace(record).real
        measured_info -= prob*entropy(record/prob)
        y += np.kron(r*pr+(1-r)*np.eye(k)/k, record)
    assert_allclose(np.trace(y.reshape(k, 3, k, 3), axis1=0, axis2=2), marginal, atol=1e-12)
    out = np.trace(y.reshape(k, 3, k, 3), axis1=1, axis2=3)
    assert measured_info > entropy(marginal)+entropy(out)-entropy(y) > 0
