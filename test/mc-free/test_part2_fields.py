"""Do free cumulants reproduce the word calculations and do the scalar bounds hold?
Run from repo root: bin/light -- .venv/bin/python -B -m pytest -q test/mc-free
"""
from functools import cache
from itertools import product, combinations
import json
from pathlib import Path
import sys
import numpy as np
from numpy.testing import assert_allclose
import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT/'src/mc-free'))
import part2_fields as f


def cumulant_moments(base, t):
    # In a noncrossing partition group the block containing position 0,
    # leaving one independent moment in each intervening gap and at the end.
    @cache
    def trace(word):
        mat = np.eye(len(base[0]))
        for i in word:
            mat = mat@base[i]
        return np.trace(mat)/len(mat)

    @cache
    def cumulant(word):
        return trace(word)-proper(word, False)

    @cache
    def compressed(word):
        if not word:
            return 1.
        return t**(len(word)-1)*cumulant(word)+proper(word, True)

    def proper(word, use_t):
        total = 0.
        for size in range(1, len(word)):
            for others in combinations(range(1, len(word)), size-1):
                indices = (0,)+others
                term = cumulant(tuple(word[j] for j in indices))
                if use_t:
                    term *= t**(size-1)
                for i, j in zip(indices, others+(len(word),)):
                    gap = word[i+1:j]
                    term *= compressed(gap) if use_t else trace(gap)
                total += term
        return total
    return compressed


@pytest.mark.parametrize('k,t', [(2, .07), (3, .5), (3, .95)])
def test_tensor_moments(k, t):
    a = f.letters(k)
    I = np.eye(k)
    left = [a[0]+I/4, a[-1]-a[1]/4, a[-2]/2]
    right = [a[1]/2+I/3, a[0]/3, a[-1]+I/6]
    mat = sum(np.kron(x, y) for x, y in zip(left, right))
    c1, c2 = cumulant_moments(left, t), cumulant_moments(right, t)
    target = [sum(c1(w)*c2(w) for w in product(range(3), repeat=i)) for i in range(7)]
    assert_allclose(f.moments(k, t, mat), target, atol=2e-11)


@pytest.mark.parametrize('k,t', [(2, .04), (3, .3)])
def test_bell(k, t):
    d = k*k
    vals = f.moments(k, t, f.bell(k))
    assert_allclose(vals[1:3], [1/d, (1+(d-1)*t*t)/d**2], atol=1e-13)
    b = 3.25
    assert_allclose(f.centered(-b*f.bell(k), k), b*f.bell(k)-f.g(d, b)*np.eye(d),
                    atol=1e-13)
    a = f.random_field(k, 1000)
    v = f.centered(a, k)
    coeff = f.coefficients(v, k)
    assert_allclose(coeff[0, 1:], 0, atol=1e-13)
    assert_allclose(coeff[1:, 0], 0, atol=1e-13)
    assert_allclose(f.moments(k, t, v, depth=1)[2],
                    coeff[0, 0]**2+t*t*np.linalg.norm(coeff[1:, 1:])**2, atol=1e-13)


def test_envelope():
    for a, b in ((.1, 1.), (.5, .5), (2., 4.)):
        x = np.r_[a, b, np.linspace(0, 5, 401)]
        vals = np.polynomial.polynomial.polyval(x*x, f.majorant(a, b))
        assert_allclose(vals[:2], x[:2], atol=1e-12)
        assert np.all(vals >= x-1e-12)
    for law in ([1., -1.], [-1., 0., 1.], [-2., 3., -4., 5.], [0.]):
        info = f.intervals([np.mean(np.array(law)**i) for i in range(7)])
        assert np.mean(np.maximum(law, 0)) <= info['upper']+1e-11
    with pytest.raises(ValueError):
        f.majorant(2, 1)
    with pytest.raises(ValueError):
        f.matrices(3, .1, 4)
    with pytest.raises(ValueError):
        f.coefficients(np.eye(4)*1j, 2)
    with pytest.raises(ValueError):
        f.rank_bounds(183, .1, -1.)


def test_data():
    data = json.loads((ROOT/'runs/mc-free/part2_fields.json').read_text())
    for row in data['small']:
        for name, info in row['fields'].items():
            if name == 'classical':
                assert info['interval'] == [0., 0.]
                continue
            assert info['interval'][1] <= f.intervals(info['mixed']['moments'])['upper']+1e-12
    examples = [row for row in data['large'] if row['k'] == 183 and row['t'] in (.1, .5)]
    assert len(examples) == 2
    for row in examples:
        assert row['letter_scalar'] < 0 and row['interval'] == [0., 0.]
        for delta in (0., .1, 1., 16., 100.):
            assert f.rank_bounds(183, row['t'], row['strength']+delta)['letter_scalar'] < 0


@pytest.mark.parametrize('k,t', [(2, .14), (3, .5)])
def test_first_letter_rank_one(k, t):
    # Check the phase average against the Schmidt formula and include
    # the empty-word edges of the compressed rank-one field.
    v = np.arange(1, k+1, dtype=float)
    v /= np.linalg.norm(v)
    z = np.diag(v).ravel()
    proj = np.outer(z, z)
    average = np.zeros_like(proj, complex)
    for theta in product(range(3), repeat=k):
        phases = np.exp(2j*np.pi*np.array(theta)/3)
        vec = np.kron(v*phases.conj(), phases)
        average += np.outer(vec, vec.conj())/3**k
    target = np.kron(np.diag(v**2), np.eye(k))
    target += proj-np.diag(z**2)
    assert_allclose(average, target, atol=1e-12)
    T = [x.toarray() for x in f.matrices(k, t, 1)]
    N = [np.eye(k*k)]
    for op in T[1:]:
        letter = op.copy()/t
        letter[:, 0] = 0
        letter[0] = 0
        N.append(letter)
    delta = sum(c*np.kron(T[i], T[j]-t*N[j])
                for (i, j), c in np.ndenumerate(f.coefficients(proj, k)))
    lam = v[-1]**2
    assert np.linalg.eigvalsh(delta)[-1] <= (1-t)*lam/k+2*np.sqrt(t*lam/k)
    assert f.remainder(k, .1) == 1
    assert_allclose(f.remainder(k, .99), (k*k-1)/99)
