"""Do the finite and free constructions pass independent matrix and gradient checks?
bin/light -- .venv/bin/python -B -m pytest -q test/mc-free
"""
from pathlib import Path
import sys
import json

import numpy as np
from numpy.testing import assert_allclose
import pytest
from scipy.special import xlogy

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT/'src/mc-free'))
import free as f
import words as g


def direct(w, z, n):
    d = w.shape[1]
    m = w.shape[0]//2
    if n == 1:
        v = (w@z).reshape(2, m)
    else:
        assert n == 2 and z.size == d**2
        v = (np.kron(w, w)@z).reshape(2, m, 2, m).transpose(0, 2, 1, 3).reshape(4, -1)
    p = np.linalg.svd(v, compute_uv=False)**2
    p /= p.sum()
    return -xlogy(p, p).sum()/np.log(2)


def test_house():
    w = np.eye(4, dtype=complex)[:, [0, 3]]
    x = f.obs(w)
    assert_allclose(x[:2], 0)
    assert_allclose(x[2], np.diag([1, -1]))
    assert f.axis_norm(x) == 1
    assert_allclose(f.frame_value(np.eye(2), x)[0], 0)
    h = np.zeros((2, 2))
    args = f.pair_operators(x, h)
    for z, cost in [(np.eye(2), 1.), (np.ones((2, 2)), 2.), (np.diag([1, 0]), 0.)]:
        val, _ = f.pair_bill(z.astype(complex).ravel().view(float), *args)
        assert_allclose(val, cost, atol=1e-13)
    assert_allclose(f.unconditional(w), [0, 0], atol=1e-14)


def test_scalar_and_constant_channels():
    # A pure ray with Schmidt probabilities 4/5 and 1/5.
    w = np.sqrt(np.array([[.8], [0], [0], [.2]]))
    x = f.obs(w)
    target = np.log2(5)-1.6
    value, h, v, _ = f.fit(x, 101)
    assert_allclose([value, h.item(), f.unconditional(w)[0]], target, atol=2e-12)
    assert_allclose(v@v.conj().T, np.eye(1), atol=1e-12)
    b = f.boxes(x, h)
    assert -.001 < b['shift'] <= 0
    # Bell pair with a spectator on Bob's side: every input costs one bit.
    eye = np.eye(3)
    w = np.vstack([eye, 0*eye, 0*eye, eye])/np.sqrt(2)
    x = f.obs(w)
    assert_allclose(x, 0, atol=1e-14)
    val, h, _, _ = f.fit(x, 91)
    assert_allclose(val, 1, atol=1e-12)
    assert_allclose(h, eye, atol=1e-12)
    assert_allclose(f.unconditional(w)[0], 1, atol=1e-12)
    assert f.boxes(x, h+eye/3)['shift'] <= -1/3+1e-12


def test_frames_and_pair_gradient():
    w = f.haar(6, 4, 111)
    rng = np.random.default_rng(1337)
    x = f.obs(w)
    y = rng.normal(size=(4, 12))+1j*rng.normal(size=(4, 12))
    v, _, _ = f.polar(y)
    assert_allclose(v@v.conj().T, np.eye(4), atol=1e-12)
    value = sum(np.vdot(z, z).real*direct(w, z, 1) for z in v.T)/4
    flat = y.ravel().view(float)
    assert_allclose(f.objective(flat, x)[0], value, atol=1e-12)
    h = f.herm(y[:, :4])
    args = f.pair_operators(x, h)
    z = rng.normal(size=16)+1j*rng.normal(size=16)
    z /= np.linalg.norm(z)
    bill = direct(w, z, 2)-np.vdot(z, args[2]@z).real
    assert_allclose(f.pair_bill(z.view(float), *args)[0], bill, atol=1e-12)
    for fun, p, a in [(f.objective, flat, (x,)), (f.pair_bill, z.view(float), args)]:
        delta = 2e-6
        _, grad = fun(p, *a)
        for _ in range(6):
            direction = rng.normal(size=p.shape)
            direction /= np.linalg.norm(direction)
            slope = (fun(p+delta*direction, *a)[0]-fun(p-delta*direction, *a)[0])/(2*delta)
            assert_allclose(slope, grad@direction, atol=2e-8, rtol=0)


def test_axes_and_cover():
    w = f.haar(90, 4, 222)
    x = f.obs(w)
    assert f.axis_norm(x) < 1
    rho = np.ones((4, 4))/4
    out = np.eye(2, dtype=complex)/2
    used = np.zeros((4, 4), complex)
    for a, xi in zip(f.PAULI, x):
        for sign in (-1, 1):
            d, u = np.linalg.eigh(sign*xi)
            effect = (u*d.clip(0))@u.conj().T
            used += effect
            out += sign*a*np.trace(rho@effect)/2
    assert np.linalg.eigvalsh(used).max() < 1
    assert_allclose(out, (w@rho@w.conj().T).reshape(2, 90, 2, 90).trace(axis1=1, axis2=3))
    h = np.diag([1.2, 1., .6, .9])
    rng = np.random.default_rng(9)
    b = rng.normal(size=(1000, 3))*np.geomspace(.01, 50., 1000)[:, None]
    for budget in (1, 50000):
        bound = f.boxes(x, h, budget=budget)
        assert min(f.prices(b, x, h)) >= bound['shift']-1e-11
        assert bound['finished'] == (budget > 1)


@pytest.mark.parametrize('k', [2, 3, 4])
def test_word_measurement(k):
    t = g.thresholds(k)['spatial']
    b = g.letters(k)
    assert_allclose(sum(a@a for a in b), (k*k-1)*np.eye(k), atol=1e-13)
    swap = np.eye(k*k).reshape(k, k, k, k).swapaxes(0, 1).reshape(k*k, k*k)
    assert_allclose(sum(np.kron(a, a) for a in b), k*swap-np.eye(k*k), atol=1e-13)
    for root in (False, True):
        m = g.verify(k, t, root)
        assert m['min_eigenvalue'] >= -1e-11
        assert m['max_moment_error'] < 1e-11
    p = np.ones((k, k))/k
    assert np.linalg.eigvalsh(g.block(p, b, t*1.001))[0] < -1e-5
    # Independently check the diagonal compression threshold using directions.
    t0 = g.thresholds(k)['linear']
    assert_allclose((np.sqrt(1-t0)-np.sqrt((k-1)*t0))**2/k, 1/(k+1), atol=1e-14)
    if k == 2:
        u = g.thresholds(k)['axes']
        assert_allclose(3*u*(np.sqrt(3-u)+np.sqrt(1-u))**2, 1, atol=1e-14)


def test_free_action_independent():
    # Compute free moments from centred alternating products, independent of the word matrices.
    k, t = 2, .26
    b = g.letters(k)
    def trace(word):
        if not word:
            return 1.
        if len(word) == 1:
            return np.trace(word[0])/k if np.ndim(word[0]) else t
        for j in range(len(word)-1):
            x, y = word[j:j+2]
            if np.ndim(x) == np.ndim(y):
                return trace(word[:j]+([x@y] if np.ndim(x) else [1])+word[j+2:])
        # Centring every letter gives zero. Expand this zero and isolate the full word.
        val = 0.
        for mask in range(1, 1 << len(word)):
            keep, factor = [], 1.
            for j, a in enumerate(word):
                if mask & (1 << j):
                    factor *= -(np.trace(a)/k if np.ndim(a) else t)
                else:
                    keep.append(a)
            if factor:
                val -= factor*trace(keep)
        return val
    # Lengths 0,1,2 suffice for up to five compressed letters.
    def action(a):
        u = np.zeros((13, 13), complex)
        vector = g.left(a, b)
        u[1:4, 0] = np.sqrt(t)*vector
        u[4:, 1:4] = np.sqrt(t*(1-t))*np.kron(vector[:, None], np.eye(3))
        u += u.conj().T
        u[1:4, 1:4] = t*g.mul(a, b)
        u[4:, 4:] = t*np.kron(g.mul(a, b), np.eye(3))
        return u
    mats = [action(a) for a in b]
    for idx in [(1, 1), (0, 1, 2), (1, 1, 0, 0), (0, 1, 0, 1), (2, 1, 2, 0, 2)]:
        prod, word = np.eye(13), []
        for j in idx:
            prod = prod@mats[j]
            word += [1, b[j]]
        assert_allclose(prod[0, 0], trace(word)/t, atol=1e-13)


def test_refusals():
    for args in [(2, 5, 0), (2, 1, -5), (1.2, 1, 100)]:
        with pytest.raises(ValueError):
            f.haar(*args)
    for a in (np.eye(3), np.zeros((2, 1)), np.array([[np.nan], [1]])):
        with pytest.raises(ValueError):
            f.obs(a)
    for args in [(1, .2), (3, .0), (3, 1.), (5, .2)]:
        with pytest.raises(ValueError):
            g.verify(*args)
    with pytest.raises(ValueError):
        g.block(np.eye(2)/2, g.letters(2), .1)
    with pytest.raises(ValueError):
        f.polar(np.zeros((3, 4)))
    with pytest.raises(ValueError):
        f.boxes(np.zeros((3, 2, 2)), np.eye(2), target=-1)
    with pytest.raises(ValueError):
        f.pair_bill(np.zeros(8), *f.pair_operators(f.obs(np.eye(2)), np.eye(2)))
