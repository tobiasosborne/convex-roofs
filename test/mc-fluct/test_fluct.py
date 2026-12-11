"""Check product-ray expansions. Run bin/light -- .venv/bin/python -B -m pytest -q -p no:cacheprovider test/mc-fluct."""
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'src/mc-fluct'))
from check import antisymmetric, pair_field, ray_error, smooth_checks, soft_example
from fluct import LOG2, entropy, formation_slope, haar_instance, house, pair_basis, variation, wedge_basis


def test_house_modes():
    for c in (0.25, 0.6, 0.9):
        basis, ends, h = house(c)
        k = 2*formation_slope(c)/c
        for a in ends:
            for b in ends:
                x = np.kron(a,b)
                aa, bb = a[::-1]*[-1,1], b[::-1]*[-1,1]
                for y, base in [(np.kron(aa,b),k), (np.kron(a,bb),k), (np.kron(aa,bb),2*k)]:
                    for phase, loss in [(1,2/LOG2), (1j,0)]:
                        got=variation(pair_basis(basis), x, phase*y, pair_field(h))
                        np.testing.assert_allclose(got,[0,0,base-loss],atol=2e-10)


def test_late_rank_opening_and_logarithm():
    u = np.diag([1,0])
    for y, leak, finite in [(np.diag([0,1]),1,1/LOG2),
                            (np.fliplr(np.eye(2))/np.sqrt(2),0,0)]:
        basis=np.array([u,y])
        row=ray_error(basis,np.eye(2)[0],np.eye(2)[1],np.zeros((2,2)),1,1e-4)
        assert abs(row['log']-leak)<1e-12
        assert abs(row['finite']-finite)<1e-12
        assert row['quadratic_error']<3e-7


def test_haar_and_house_finite_differences():
    for row in smooth_checks(np.random.default_rng(640211)):
        assert row['min_normal_coefficient'] > 0
        assert row['radius_radians'] > 0
        assert row['max_slope'] < 1e-10
        assert row['max_contact'] < 1e-10
        assert row['max_linear_error'] < 2e-6
        assert row['max_quadratic_error'] < 1e-4


@pytest.mark.parametrize('d', range(3,7))
def test_wedge(d):
    row=antisymmetric(d,np.random.default_rng(20+d))
    assert row['gram_error'] < 3e-12
    assert row['max_pairing_spectrum_error'] < 1e-12
    assert row['multiplicities']['0'] == 4*(d-2)
    for result in row['checks'].values():
        assert result['formula_error'] < 3e-12
        assert result['quadratic_error'] < 2e-6


def test_infinite_order_and_polynomial():
    a, _ = wedge_basis(3)
    z = np.kron(a[0],a[0])
    y = (np.kron(a[1],a[1])+np.kron(a[2],a[2]))/np.sqrt(2)
    t = 0.01
    s = np.linalg.svd(z*np.cos(t)+y*np.sin(t), compute_uv=False)
    expected=(np.cos(t)+np.sqrt(1+3*np.sin(t)**2))/4
    assert abs(s[0]-expected)<1e-12
    assert s[0]>0.5
    purity = sum(s**4)
    assert -(purity-0.5)*(purity-0.25)<0


def test_soft_renyi_preparation():
    row=soft_example()
    assert abs(row['coefficient']-row['expected'])<1e-12
    assert row['coefficient']<0
    assert row['mean_residual']<1e-12
    assert row['gain_bits_per_pair']>0


def test_orders_close_to_one_and_large():
    basis, (a,b), field = house(0.6)
    x = np.kron(a,b)
    y = np.kron(a[::-1]*[-1,1], b[::-1]*[-1,1])
    copies = pair_basis(basis)
    p = 1+1e-10
    q1 = variation(copies,x,y,pair_field(field),1)
    np.testing.assert_allclose(variation(copies,x,y,pair_field(field),p),q1,atol=2e-8)
    wedge, kinds = wedge_basis(3)
    line = np.array([np.kron(wedge[0],wedge[0]),np.kron(wedge[1],wedge[1])])
    x,y = np.eye(2)
    for p in (1.001,1.1,1000):
        q = variation(line,x,y,np.zeros((2,2)),p)
        np.testing.assert_allclose(q[2],p/(2*(p-1)*LOG2),rtol=2e-12)


def test_domain():
    with pytest.raises(ValueError):
        entropy(np.eye(2))
    with pytest.raises(ValueError):
        entropy(np.diag([1,0]),p=0.5)
    with pytest.raises(ValueError):
        haar_instance(np.random.default_rng(1),4)
    with pytest.raises(ValueError):
        variation(np.array([np.eye(1)]),np.ones(1),np.ones(1),np.eye(1))
    with pytest.raises(ValueError):
        wedge_basis(2)
