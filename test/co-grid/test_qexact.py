"""Exact Gaussian-rational linear algebra (src/co-grid/qexact.py).

Checks: LDL positive-definiteness against numpy eigenvalues; LDL reconstructs A exactly;
column_basis finds the rank of rank-deficient matrices; sqrt bounds.
Command: bin/light -- .venv/bin/pytest test/co-grid/test_qexact.py
"""
from fractions import Fraction

import numpy as np
import pytest

import qexact as qx
from qexact import QI


def _rand_herm(rng, n, shift):
    A = rng.integers(-5, 6, (n, n)) + 1j * rng.integers(-5, 6, (n, n))
    H = A + A.conj().T + shift * np.eye(n)
    return H


@pytest.mark.parametrize("seed", range(6))
def test_pos_def_matches_eigenvalues(seed):
    rng = np.random.default_rng(seed)
    for shift in (-4, 0, 6, 15, 30):
        H = _rand_herm(rng, 4, shift)
        ev = np.linalg.eigvalsh(H).min()
        if abs(ev) < 1e-9:
            continue
        assert qx.is_pos_def(qx.qmat(H)) == (ev > 0)


def test_ldl_reconstructs_exactly():
    rng = np.random.default_rng(1)
    H = _rand_herm(rng, 4, 40)
    Hq = qx.qmat(H)
    L, D, ok = qx.ldl(Hq)
    assert ok
    Dm = [[QI(D[i]) if i == j else qx.ZERO for j in range(4)] for i in range(4)]
    assert qx.matmul(qx.matmul(L, Dm), qx.adj(L)) == Hq


def test_ldl_refuses_non_hermitian():
    with pytest.raises(ValueError):
        qx.ldl(qx.qmat(np.array([[1, 2], [0, 1]])))


def test_column_basis_rank():
    v = np.array([1, 2j, 0, 1])
    w = np.array([0, 1, 1, 1j])
    A = np.outer(v, v.conj()) + np.outer(w, w.conj())
    piv, basis = qx.column_basis(qx.qmat(A))
    assert len(piv) == 2


def test_sqrt_bounds():
    for q in (Fraction(2), Fraction(1, 3), Fraction(10**-7)):
        assert qx.sqrt_upper(q) ** 2 >= q
        assert qx.sqrt_lower(q) ** 2 <= q
        assert qx.sqrt_upper(q) - qx.sqrt_lower(q) < Fraction(1, 10**12)
