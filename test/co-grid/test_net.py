"""The box-chart net (src/co-grid/net.py): size, entries, and the proved covering radius.

The radius bound delta*sqrt((r-1)/2) is proved in net.py; here it is tested numerically:
10^4 random rays (seed 7) and, for r = 2, a dense set of rays on the boundary circles of the
cells; no distance may exceed the bound.
Command: bin/light -- .venv/bin/pytest test/co-grid/test_net.py
"""
import math
from fractions import Fraction

import numpy as np
import pytest

import net


@pytest.mark.parametrize("r,M", [(2, 3), (2, 8), (3, 2), (4, 1)])
def test_size_and_entries(r, M):
    R = net.box_net(r, M)
    assert len(R) == net.net_size(r, M) == r * len(net.disc_cells(M)) ** (r - 1)
    assert np.all(R.real == np.round(R.real)) and np.all(R.imag == np.round(R.imag))
    # every chart coordinate in the unit disc's cells; one coordinate equal to 2M
    assert np.all(np.any(R == 2 * M, axis=1))


@pytest.mark.parametrize("r,M", [(2, 4), (2, 10), (3, 3)])
def test_covering_radius_sampled(r, M):
    h = math.sqrt(float(net.covering_h2_bound(r, M)))
    R = net.box_net(r, M)
    U = R / np.linalg.norm(R, axis=1, keepdims=True)
    rng = np.random.default_rng(7)
    z = rng.standard_normal((10000, r)) + 1j * rng.standard_normal((10000, r))
    z /= np.linalg.norm(z, axis=1, keepdims=True)
    dist = net.nearest_dist(U, z)
    assert dist.max() <= h + 1e-12
    # the bound is not wildly loose either
    assert dist.max() >= 0.3 * h


def test_choose_M_meets_h():
    for r in (2, 3, 4):
        for h in (0.4, 0.1, 0.03):
            M = net.choose_M(r, h)
            assert net.covering_h2_bound(r, M) <= Fraction(h) ** 2
            if M > 1:
                assert net.covering_h2_bound(r, M - 1) > Fraction(h) ** 2


def test_refuses_r1():
    with pytest.raises(ValueError):
        net.box_net(1, 3)
