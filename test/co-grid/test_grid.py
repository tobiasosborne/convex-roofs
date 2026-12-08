"""The grid programme grid_bound (src/co-grid/grid.py) against exact roofs, an independent LP
and the independent checker (src/co-grid/check.py).

Exact results first:
  * qubit variance: roof_Var(A)(rho) = F_Q(rho, A)/4 (rf-ratio, Statement 2);
  * (Tr ZP)^2 at I/2: roof 0 (dictionary, Convex roof);
  * two-qubit formation on the rf-flat family rho_s = (I + sX)/2 on span{|00>,|11>}:
    E_F = F(s) = h_2((1 - sqrt(1 - s^2))/2) (dictionary, two-qubit model; rf-flat);
  * the two-pole qubit grid of A8: the bare lower end exceeds the upper when h^2 >= lambda_min,
    and the code refuses such h.
Then: the grid LP value against cvxpy + CLARABEL on the same grid; a qutrit variance; refusals.
Command: bin/light -- .venv/bin/pytest test/co-grid/test_grid.py
"""
import math
from fractions import Fraction

import numpy as np
import pytest

import costs
import net
from check import check
from grid import GridDomainError, a8_lower_formula, grid_bound, _solve_lp


def qubit_rho(x, y, z):
    return 0.5 * (np.eye(2) + x * costs.X + y * costs.Y + z * costs.Z)


def family(s):
    rho = np.zeros((4, 4), dtype=complex)
    rho[0, 0] = rho[3, 3] = 0.5
    rho[0, 3] = rho[3, 0] = s / 2
    return rho


# ----------------------------------------------------------------------------- exact results


@pytest.mark.parametrize(
    "bloch,A",
    [((0.0, 0.0, 0.6), costs.X), ((0.3, -0.2, 0.5), costs.X + 0.5 * costs.Z), ((0.1, 0.4, 0.0), costs.Y)],
)
def test_qubit_variance_roof_is_fisher(bloch, A):
    rho = qubit_rho(*bloch)
    cost = costs.variance_cost(A)
    exact = costs.quantum_fisher(rho, A) / 4
    res = grid_bound(cost, rho, n_rays=2500, refine=True)
    assert res["certified"]
    # `exact` is itself a float (error ~1e-16): compare with 1e-12 slack
    assert res["lower"] <= exact + 1e-12 and exact <= res["upper"] + 1e-12
    assert res["upper"] - exact < 1e-9  # refinement (moving atoms): the upper end is sharp
    assert res["info"]["upper_grid_float"] - exact < 5e-3  # grid LP alone
    ck = check(res, cost, rho)
    assert ck["all_ok"], ck


def test_zsq_at_maximally_mixed():
    rho = np.eye(2) / 2
    cost = costs.zsq_cost()
    res = grid_bound(cost, rho, n_rays=2000, refine=True)
    assert res["certified"] and res["lower"] <= 0 <= res["upper"]
    assert res["upper"] < 1e-9
    assert check(res, cost, rho)["all_ok"]


@pytest.mark.parametrize("s", [0.3, 0.6, 0.9])
def test_two_qubit_formation_family(s):
    rho = family(s)
    cost = costs.qubit_entropy_cost(2)
    res = grid_bound(cost, rho, n_rays=1200, refine=True)
    exact = costs.ef_two_qubit_family(s)
    assert res["certified"]
    assert res["info"]["r"] == 2 and res["info"]["d"] == 4
    assert res["lower"] <= exact + 1e-12 and exact <= res["upper"] + 1e-12
    assert res["upper"] - exact < 1e-6
    ck = check(res, cost, rho)
    assert ck["all_ok"], ck


# ----------------------------------------------------------------------------- the two-pole counterexample


def test_two_pole_grid_counterexample():
    """Two poles {|0>,|1>}: covering radius h = 1/sqrt2 (the equator), rho = diag(0.8, 0.2),
    f = (Tr ZP)^2.  The grid LP has the single feasible point (0.8, 0.2), U = 1, while the roof
    is 0.36 (convexity of the square).  With any modulus m_f(h) <= osc f = 1 the A8 expression is
    U - m_f(h) - h osc/(lambda_min - h^2) >= 1 - 1 + (1/sqrt2)/0.3 > U: the lower end exceeds the
    upper end, so h^2 < lambda_min is necessary.  The code refuses."""
    rho = np.diag([0.8, 0.2]).astype(complex)
    poles = np.eye(2, dtype=complex)
    h = math.sqrt(0.5)
    U = 0.8 * 1 + 0.2 * 1
    lam = 0.2
    bare = U - 1.0 - h * 1.0 / (lam - h * h)
    assert bare > U  # the expression, evaluated naively, is above the upper bound
    with pytest.raises(GridDomainError):
        a8_lower_formula(U, 1.0, h, 1.0, lam)
    with pytest.raises(GridDomainError, match="lambda_min"):
        grid_bound(costs.zsq_cost(), rho, rays=poles, h=h)
    with pytest.raises(GridDomainError, match="lambda_min"):
        grid_bound(costs.zsq_cost(), rho, h=0.45)  # 0.45^2 > 0.2


# ----------------------------------------------------------------------------- independent LP


def test_lp_value_against_cvxpy_clarabel():
    import cvxpy as cp

    rho = qubit_rho(0.2, 0.1, -0.4)
    cost = costs.variance_cost(costs.X + 0.3 * costs.Y)
    res = grid_bound(cost, rho, n_rays=800)
    M = res["info"]["M"]
    R = net.box_net(2, M)
    Zr = R / np.linalg.norm(R, axis=1, keepdims=True)
    k, K = cost
    zz = np.einsum("ni,nj->nij", Zr, Zr).reshape(len(Zr), -1)
    fv = np.real(np.einsum("ni,ij,nj->n", zz.conj(), K, zz))
    w = cp.Variable(len(Zr), nonneg=True)
    cons = []
    for a in range(2):
        for b in range(2):
            col = Zr[:, a] * Zr[:, b].conj()
            cons.append(col.real @ w == rho[a, b].real)
            cons.append(col.imag @ w == rho[a, b].imag)
    prob = cp.Problem(cp.Minimize(fv @ w), cons)
    prob.solve(solver=cp.CLARABEL)
    assert abs(prob.value - res["info"]["U_lp_float"]) < 1e-7
    # the certified (repaired) grid upper bound is the LP value up to the repair loss and the
    # interior-point tolerance of CLARABEL (its value is not exact)
    assert abs(res["info"]["upper_grid_float"] - prob.value) < 1e-7
    assert res["info"]["upper_grid_float"] - res["info"]["U_lp_float"] < 1e-12


# ----------------------------------------------------------------------------- rank 3


def test_qutrit_variance():
    rng = np.random.default_rng(11)
    G = rng.standard_normal((3, 3)) + 1j * rng.standard_normal((3, 3))
    rho = G @ G.conj().T
    rho = 0.3 * rho / np.trace(rho).real + 0.7 * np.eye(3) / 3  # lambda_min > 1/9 = h^2 at M = 3
    rho = (rho + rho.conj().T) / 2
    A = np.diag([1.0, 0.0, -1.0]).astype(complex)
    cost = costs.variance_cost(A)
    res = grid_bound(cost, rho, n_rays=6000, refine=True)
    exact = costs.quantum_fisher(rho, A) / 4
    assert res["certified"] and res["lower"] <= exact + 1e-12 and exact <= res["upper"] + 1e-12
    assert res["upper"] - exact < 1e-9
    ck = check(res, cost, rho, full_grid=False)
    assert all(v for k_, v in ck.items() if isinstance(v, bool)), ck


# ----------------------------------------------------------------------------- supplied rays


def test_supplied_rays_cover_checked():
    rho = qubit_rho(0.0, 0.3, 0.1)
    cost = costs.zsq_cost()
    rays = net.box_net(2, 6) / 12.0  # exact floats
    h_true = math.sqrt(float(net.covering_h2_bound(2, 6)))
    res = grid_bound(cost, rho, rays=rays, h=h_true + 0.02)
    assert res["certified"] and res["lower"] <= res["upper"]
    with pytest.raises(GridDomainError, match="could not certify"):
        grid_bound(cost, rho, rays=rays, h=0.5 * h_true)


# ----------------------------------------------------------------------------- the checker catches tampering


def test_checker_detects_tampering():
    rho = qubit_rho(0.1, 0.0, 0.3)
    cost = costs.variance_cost(costs.X)
    res = grid_bound(cost, rho, n_rays=400)
    assert check(res, cost, rho)["all_ok"]
    w = list(res["ensemble"]["weights_exact"])
    w[0] = w[0] + Fraction(1, 10**9)
    res["ensemble"]["weights_exact"] = w
    assert not check(res, cost, rho)["mean_exact"]
    res2 = grid_bound(cost, rho, n_rays=400)
    res2["lower"] = res2["lower"] + 1e-3
    assert not check(res2, cost, rho)["lower_ok"]


# ----------------------------------------------------------------------------- refusals


def test_refusals():
    cost = costs.zsq_cost()
    with pytest.raises(GridDomainError, match="rank 1"):
        grid_bound(cost, np.diag([1.0, 0.0]))
    with pytest.raises(GridDomainError, match="Hermitian"):
        grid_bound(cost, np.array([[0.5, 0.1], [0.0, 0.5]]))
    with pytest.raises(GridDomainError, match="trace"):
        grid_bound(cost, np.diag([0.5, 0.4]))
    with pytest.raises(GridDomainError, match="positive semidefinite"):
        grid_bound(cost, np.array([[1.2, 0.0], [0.0, -0.2]]))
    with pytest.raises(GridDomainError, match="shape"):
        grid_bound((2, np.eye(3)), np.eye(2) / 2)
    with pytest.raises(GridDomainError, match="h must be"):
        grid_bound(cost, np.eye(2) / 2, h=-0.1)
    with pytest.raises(GridDomainError, match="max_rays"):
        grid_bound(cost, np.eye(2) / 2, h=0.01, max_rays=1000)
    with pytest.raises(GridDomainError, match="lip"):
        grid_bound(dict(f=lambda z: 0.0, osc=0.0), np.eye(2) / 2)
    with pytest.raises(GridDomainError, match="support"):
        grid_bound((2, np.kron(np.diag([1.0, 0, 0]), np.eye(3))), np.diag([0.5, 0.5, 0.0]).astype(complex), rays=np.array([[0, 0, 1.0]]), h=0.1)
    with pytest.raises(GridDomainError, match="increase n_rays"):
        grid_bound(cost, np.diag([0.999, 0.001]), n_rays=50)


def test_general_cost_without_enclosure_is_numerical():
    rho = qubit_rho(0.0, 0.0, 0.5)
    f = lambda z: float(abs(z[0]) ** 2)  # noqa: E731  Tr(|0><0| P): affine, roof = 0.75
    res = grid_bound(dict(f=f, osc=1.0, lip=2.0), rho, n_rays=300)
    assert not res["certified"]
    assert abs(res["upper"] - 0.75) < 1e-9
