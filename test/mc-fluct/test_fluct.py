"""Check product-ray expansions. Run bin/light -- .venv/bin/python -B -m pytest -q -p no:cacheprovider test/mc-fluct."""
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'src/mc-fluct'))
from check import antisymmetric, pair_field, ray_error, smooth_checks, soft_example
from revision import flags, singular_triple, spin_case, triple_case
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


@pytest.mark.parametrize("label", ["house", "haar"])
def test_three_copy_induction(label):
    rng = np.random.default_rng(611239)
    factor = house(0.6) if label == "house" else haar_instance(rng, 3)
    result = triple_case(label, *factor, rng)
    assert result["lowest"] >= -1e-10
    assert result["normal_minimum"] > 1e-3
    assert result["max_cross_block"] < 1e-10
    assert result["minimum_sampled_GF_margin"] > -1e-10
    assert result["max_fd_error"] < 5e-5
    if label == "house":
        assert result["real_tangent"] == 14
        assert result["closed_matrix_error"] < 1e-10
    else:
        assert result["real_tangent"] == 52
        assert result["flat_modes"] == 3


def test_singular_three_copy_split():
    result = singular_triple()
    assert result["max_leak_error"] < 1e-12
    assert result["max_local_finite"] < 1e-12
    np.testing.assert_allclose(result["leakages"], [0, 0, 0.5, 0, 0.5, 0.5, 0.75], atol=1e-12)

    # Embed the two house levels beside an orthogonal local flag on each rung.
    # This leaves finite, genuinely three-rung entangled directions at a singular product.
    _, (a, b), field = house(0.6)
    ket = np.kron(np.kron(a, b), a)
    perp_a = np.array([-a[1], a[0]])
    perp_b = np.array([-b[1], b[0]])
    ray = np.kron(np.kron(perp_a, perp_b), perp_a)
    local_field = np.pad(field, ((0, 1), (0, 1)))
    total = np.kron(pair_field(local_field), np.eye(3)) + np.kron(np.eye(9), local_field)
    basis = np.array([np.diag(v) for v in np.eye(27)])
    old_words = [9*i + 3*j + k for i in range(2) for j in range(2) for k in range(2)]
    x, y = np.zeros(27), np.zeros(27)
    x[old_words], y[old_words] = ket, ray
    k = 2 * formation_slope(0.6) / 0.6
    np.testing.assert_allclose(variation(basis, x, y, total), [0, 0, 3*k - 2/LOG2], atol=1e-10)
    np.testing.assert_allclose(variation(basis, x, 1j*y, total), [0, 0, 3*k], atol=1e-10)
    assert abs(variation(basis, x, np.eye(27)[-1], total)[1] - 1) < 1e-12


@pytest.mark.parametrize("spins, zeros, normal", [
    ((0.5, 1, 0.5), 4, 0.592593), ((0.5, 1.5, 1), 4, 0.693421),
    ((1, 1.5, 0.5), 4, 0.868516), ((1, 2, 1), 4, 0.986508),
    ((1, 1, 1), 8, None), ((1, 1.5, 1.5), 4, None),
])
def test_spin_finite_directions(spins, zeros, normal):
    result = spin_case(spins, np.random.default_rng(2137), starts=3)
    assert result["zero_modes"] == zeros
    assert result["finite_minimum"] > -1e-10
    assert result["orbit_residual"] < 1e-10
    if normal is None:
        assert result["finite_normal_dimension"] == 0
    else:
        assert abs(result["normal_minimum"] - normal) < 1e-6
    assert abs(result["best_one"] - result["one_contact"]) < 1e-9
    assert abs(result["difference_from_product"]) < 1e-9


def test_flag_threshold_and_field_interval():
    result = flags()
    assert abs(result["threshold"] - 1.8352651783) < 1e-9
    assert abs(result["field_end"] - 11.1407239757) < 1e-9
    for order, minimum in result["order_and_min_one_site_slack"]:
        if order <= result["field_end"]:
            assert abs(minimum) < 1e-12
        else:
            assert minimum < -1e-6
    assert result["endpoint_two_site_slack"] < 0


def test_rectangular_flat_normals():
    bell = np.eye(2)/np.sqrt(2)
    basis = np.array([np.kron(bell, v[None, :]) for v in np.eye(2)])
    x, y = np.eye(4)[[0, 3]]
    copies = pair_basis(basis)
    for phase in (1, 1j):
        np.testing.assert_allclose(variation(copies, x, phase*y, 2*np.eye(4)), 0, atol=1e-12)
    coeff = (x + (1+1j)*y)/np.sqrt(3)
    np.testing.assert_allclose(entropy(np.tensordot(coeff, copies, axes=1)), 2, atol=1e-12)

def test_directional_expansion_away_from_a_contact():
    occupied = np.sqrt([0.75, 0.25])
    x = np.r_[occupied, 0]
    y = np.array([occupied[1], -occupied[0], 1])/np.sqrt(2)
    field = np.array([[0.1, 0.24], [0.24, -0.3]])
    basis = np.array([np.diag(x), np.diag(y)])
    result = ray_error(basis, *np.eye(2), field, 1, 5e-5)
    derivative = -2*np.dot(x[:2]*y[:2], np.log2(occupied**2)) - 2*field[0, 1]
    assert abs(result["first"] - derivative) < 1e-12
    assert abs(result["log"] - 0.5) < 1e-12
    assert result["linear_error"] < 1e-6
    assert result["quadratic_error"] < 1e-5
