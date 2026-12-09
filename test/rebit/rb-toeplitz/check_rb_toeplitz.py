"""Question: Does the circle moment SDP agree with independent grid LPs, and do
its kernels recover the atoms? Do the sharp restricted-measure examples agree?
Command (from the repository root):
bin/light -- .venv/bin/python test/rebit/rb-toeplitz/check_rb_toeplitz.py
"""

import hashlib
import json
import subprocess
import warnings
from pathlib import Path

import cvxpy as cp
import numpy as np
import scipy
import scs
from scipy.linalg import toeplitz
from scipy.optimize import OptimizeWarning, linear_sum_assignment, linprog

ROOT = Path(__file__).resolve().parents[3]
OUTPUT = ROOT / "runs/rebit/rb-toeplitz/check.json"
SEED = 410276
GRID = 4096
SDP_TOL = 1e-10
LP_TOL = 1e-9
RANK_TOL = 1e-8
VALUE_TOL = 1e-8
ATOM_TOL = 1e-7


def pairs(z):
    return np.stack((np.real(z), np.imag(z)), axis=-1).tolist()


def moments(atoms, weights, k):
    return (np.asarray(atoms)[None, :] ** np.arange(k + 1)[:, None]) @ weights


def sdp(hat, m):
    """Minimise with a real embedding of the Hermitian matrix T[j,l]=c[l-j]."""
    k = len(hat) - 1
    re = cp.Variable(k)
    im = cp.Variable(k)
    row, col = np.indices((k + 1, k + 1))
    offset = np.abs(col - row)
    real = cp.hstack((1.0, re))[offset]
    imag = cp.multiply(np.sign(col - row), cp.hstack((0.0, im))[offset])
    block = cp.bmat([[real, -imag], [imag, real]])
    energy = hat[0].real + 2 * (hat[1:].real @ re - hat[1:].imag @ im)
    prob = cp.Problem(cp.Minimize(energy), [block >> 0, re[0] == m.real, im[0] == m.imag])
    prob.solve(solver="SCS", eps=SDP_TOL, max_iters=100000)
    assert prob.status == cp.OPTIMAL, prob.status
    c = np.r_[1.0, re.value + 1j * im.value]
    return float(prob.value), c, prob.status


def grid_lp(hat, m, size):
    """Minimise in the nonnegative weights of a regular polygon, by HiGHS."""
    theta = 2 * np.pi * np.arange(size) / size
    angles = theta[:, None] * np.arange(1, len(hat))
    values = hat[0].real + 2 * (np.cos(angles) @ hat[1:].real - np.sin(angles) @ hat[1:].imag)
    equalities = np.stack((np.ones(size), np.cos(theta), np.sin(theta)))
    rhs = [1.0, m.real, m.imag]
    with warnings.catch_warnings():
        # SciPy forwards the native HiGHS thread option with this notice.
        warnings.filterwarnings("ignore", message="Unrecognized options detected", category=OptimizeWarning)
        result = linprog(values, A_eq=equalities, b_eq=rhs, method="highs",
                         options={"threads": 2, "primal_feasibility_tolerance": LP_TOL,
                                  "dual_feasibility_tolerance": LP_TOL})
    if result.status == 2:
        return None
    assert result.success, result.message
    residual = float(np.max(np.abs(equalities @ result.x - rhs)))
    assert residual < 5 * LP_TOL, residual
    # A grid dual plane bounds the continuous roof after lowering its height.
    # Endpoints have nonnegative slack up to roundoff. Between them the slack
    # can dip by at most mesh_width^2 * sup |(f-y)''| / 8.
    plane = result.eqlin.marginals
    minimum_sample_slack = float(np.min(values - plane @ equalities))
    curvature = 2 * np.sum(np.arange(1, len(hat)) ** 2 * np.abs(hat[1:]))
    curvature += np.linalg.norm(plane[1:])
    lower = plane @ rhs + minimum_sample_slack - (2 * np.pi / size) ** 2 * curvature / 8
    return float(result.fun), float(lower), residual


def read_atoms(c):
    matrix = toeplitz(c.conj(), c)
    rank = int(np.sum(np.linalg.eigvalsh(matrix) > RANK_TOL))
    assert 0 < rank < len(c)
    coefficients = np.r_[np.linalg.solve(matrix[:rank, :rank], -matrix[:rank, rank]), 1]
    roots = np.polynomial.polynomial.polyroots(coefficients)
    weights = np.linalg.solve(roots[None, :] ** np.arange(rank)[:, None], c[:rank])
    padded = np.pad(coefficients, (0, len(c) - rank - 1))
    return roots, weights, float(np.max(np.abs(matrix @ padded)))


def known_support(c, atoms, weights):
    roots, found_weights, residual = read_atoms(c)
    assert len(roots) == len(atoms)
    distance = np.abs(roots[:, None] - np.array(atoms))
    rows, cols = linear_sum_assignment(distance)
    err_root = float(np.max(distance[rows, cols]))
    err_weight = float(np.max(np.abs(found_weights[rows] - np.asarray(weights)[cols])))
    err_moment = float(np.max(np.abs(moments(roots, found_weights, len(c) - 1) - c)))
    assert max(err_root, err_weight, err_moment, residual) < ATOM_TOL
    return {"roots": pairs(roots), "weights": pairs(found_weights), "max_root_error": err_root,
            "max_weight_error": err_weight, "moment_error": err_moment, "kernel_residual": residual}


def squared_coefficients(poly):
    """Fourier coefficients of |sum_j poly[j] w^j|^2, positive frequencies first."""
    return np.array([np.vdot(poly[:len(poly) - ell], poly[ell:]) for ell in range(len(poly))])


def deterministic_cases():
    # A non-real, three-point support fixes all weights from the mass and the mean.
    atoms = np.exp(1j * np.array([0.24, 2.31, 4.77]))
    weights = np.array([0.19, 0.48, 0.33])
    m = weights @ atoms
    q = np.polynomial.polynomial.polyfromroots(atoms)
    hat = squared_coefficients(q)
    a, b = 0.73, 0.37 - 0.64j
    hat[0] += a
    hat[1] += b.conjugate() / 2
    value, c, status = sdp(hat, m)
    truth = a + (b.conjugate() * m).real
    assert abs(value - truth) < VALUE_TOL
    planted = {"state": pairs(m), "cost": pairs(hat), "sdp": value, "exact_value": truth,
               "status": status, "support_test": known_support(c, atoms, weights),
               "certificate_residual": float(np.max(np.abs(toeplitz(c.conj(), c) @ q)))}
    assert planted["certificate_residual"] < ATOM_TOL

    # Compare singular optimal sequences of different ranks at exactly the same state and cost.
    square = np.exp(1j * (np.pi / 4 + np.arange(4) * np.pi / 2))
    quartic = np.array([0, 0, 0, 0, 0.5], dtype=complex)
    opt, _, status4 = sdp(quartic, 0j)
    assert abs(opt + 1) < VALUE_TOL
    families = []
    for p in (0, 0.1, 0.25, 0.5):
        ws = np.tile([p, 0.5 - p], 2)
        seq = moments(square, ws, 4)
        matrix = toeplitz(seq.conj(), seq)
        slack = float(np.max(np.abs(matrix @ np.array([1, 0, 0, 0, 1]) / np.sqrt(2))))
        assert abs(seq[1]) < 1e-14 and abs(seq[4].real + 1) < 1e-14 and slack < 1e-14
        positive = ws > 0
        families.append({"p": p, "c2": pairs(seq[2]), "cost": seq[4].real, "slack": slack,
                         "rank": int(np.sum(positive)),
                         "recovery": known_support(seq, square[positive], ws[positive])})

    # A pure state, an affine cost, a quadratic with a vanishingly small highest mode.
    boundary = np.exp(2j * np.pi * 33 / GRID)
    quad = np.array([0.5, 0, 0.25], dtype=complex)
    near = np.r_[quad, 0, 0, (1 + 1j) * 1e-8]
    cases = [(quad, boundary, boundary.real ** 2, VALUE_TOL),
             (np.array([0.4, -0.3 + 0.7j]), m, 0.4 + 2 * ((-0.3 + 0.7j) * m).real, VALUE_TOL),
             (near, m, m.real ** 2, VALUE_TOL + 2 * abs(near[-1]))]
    checks = []
    for coeff, state, expected, tolerance in cases:
        got, _, status = sdp(coeff, state)
        assert abs(got - expected) < tolerance, (got, expected)
        checks.append({"state": pairs(state), "cost": pairs(coeff), "sdp": got,
                       "reference": expected, "tolerance": tolerance, "status": status})
    # t has a fourth-order circle zero at w=1 and a reciprocal pair away from the circle.
    factor = np.polynomial.polynomial.polyfromroots([1, 1, 2j])
    repeated = squared_coefficients(factor)
    angles = 2 * np.pi * np.arange(GRID) / GRID
    circle = np.exp(1j * angles)
    reconstructed = np.abs(np.polynomial.polynomial.polyval(circle, factor)) ** 2
    trig = repeated[0].real + 2 * (np.exp(1j * angles[:, None] * np.arange(1, 4)) @ repeated[1:]).real
    factor_error = float(np.max(np.abs(reconstructed - trig)))
    assert factor_error < 1e-12

    # Six grid directions contain all three minima of cos(3 theta).
    cubic = np.array([0, 0, 0, 0.5], dtype=complex)
    triple_cost, _, _ = grid_lp(cubic, 0j, 6)
    pair_costs = (np.cos(3 * angles) + np.cos(3 * (angles + np.pi))) / 2
    pair_error = float(np.max(np.abs(pair_costs)))
    assert abs(triple_cost + 1) < 1e-12 and pair_error < 1e-12
    return {"planted": planted, "square": {"sdp": opt, "status": status4, "families": families},
            "cubic_at_zero": {"six_point_lp": triple_cost, "max_abs_antipodal_cost": pair_error},
            "other_costs": checks, "repeated_root_factor_error": factor_error}


def random_cases():
    rng = np.random.default_rng(SEED)
    result = []
    for k in range(2, 6):
        for _ in range(6):
            frequencies = np.arange(1, k + 1)
            coeff = np.r_[rng.normal(), (rng.normal(size=k) + 1j * rng.normal(size=k)) / frequencies]
            m = 0.92 * np.sqrt(rng.random()) * np.exp(2j * np.pi * rng.random())
            value, seq, status = sdp(coeff, m)
            upper, lower, residual = grid_lp(coeff, m, GRID)
            second = 2 * np.sum(frequencies**2 * np.abs(coeff[1:]))
            oscillation = 4 * np.sum(np.abs(coeff[1:]))
            bound = (2 * np.pi / GRID)**2 / 8 * (second + oscillation / (np.cos(np.pi / GRID) - abs(m)))
            gap = upper - value
            assert -VALUE_TOL <= gap <= bound + VALUE_TOL, (gap, bound)
            assert lower - VALUE_TOL <= value <= upper + VALUE_TOL, (lower, value, upper)
            smallest = float(np.linalg.eigvalsh(toeplitz(seq.conj(), seq))[0])
            assert smallest >= -VALUE_TOL and abs(seq[1] - m) < VALUE_TOL
            result.append({"degree": k, "cost": pairs(coeff), "state": pairs(m), "moments": pairs(seq),
                           "sdp": value, "status": status, "lp": upper, "lp_minus_sdp": gap,
                           "upper_error_bound": bound, "interpolated_grid_lower": lower, "lp_residual": residual,
                           "min_matrix_eigenvalue": smallest})
    return result


def restricted_examples():
    # Minimise the cos^2 cost in degree-M polynomial densities at zero mean.
    # Dropping the mean constraint gives the smallest eigenvalue of the cost
    # matrix. Its extremal vector on the larger parity block has zero first moment.
    data = []
    for size in (4, 9, 18, 33, 64):
        diagonal = np.full(size + 1, 0.5)
        off = np.full(size - 1, 0.25)
        cost = np.diag(diagonal) + np.diag(off, 2) + np.diag(off, -2)
        parity = np.arange(0, size + 1, 2)
        block = cost[np.ix_(parity, parity)]
        eigenvalues, vectors = np.linalg.eigh(block)
        coeff = np.zeros(size + 1)
        coeff[parity] = vectors[:, 0]
        first_moment = np.dot(coeff[1:], coeff[:-1])
        exact = (1 - np.cos(np.pi / (size // 2 + 2))) / 2
        assert abs(eigenvalues[0] - exact) < 1e-14 and first_moment == 0
        assert abs(eigenvalues[0] - np.linalg.eigvalsh(cost)[0]) < 1e-14
        data.append({"M": size, "cost": eigenvalues[0], "formula": exact, "first_moment": first_moment})
    grid_data = []
    for size in (14, 30, 62, 126, 254):
        val, _, _ = grid_lp(np.array([0.5, 0, 0.25]), 0j, size)
        exact = np.sin(np.pi / size)**2
        assert abs(val - exact) < 1e-12
        grid_data.append({"G": size, "cost": val, "formula": exact})
    assert grid_lp(np.array([0, 0, 0.5]), np.exp(1j * np.pi / 8), 8) is None
    return {"cos_squared_density": data, "cos_squared_grid": grid_data, "off_grid_pure_infeasible": True}


def main():
    anchors = deterministic_cases()
    random = random_cases()
    restricted = restricted_examples()
    output = {"question": __doc__.split("Command")[0].strip(), "command": __doc__.splitlines()[-1],
              "code": str(Path(__file__).resolve().relative_to(ROOT)),
              "code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "base_commit": subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, text=True).strip(),
              "numerical": True, "versions": {"numpy": np.__version__, "cvxpy": cp.__version__,
                                              "scipy": scipy.__version__, "scs": scs.__version__},
              "seed": SEED, "grid_size": GRID, "tolerances":
              {"sdp": SDP_TOL, "lp": LP_TOL, "rank": RANK_TOL, "value": VALUE_TOL, "atoms": ATOM_TOL},
              "known": anchors, "random": random, "restricted": restricted,
              "summary": {"random_count": len(random), "max_abs_lp_sdp": max(abs(r["lp_minus_sdp"]) for r in random),
                          "max_lp_mean_or_mass_residual": max(r["lp_residual"] for r in random),
                          "min_sdp_eigenvalue": min(r["min_matrix_eigenvalue"] for r in random),
                          "planted_atom_error": anchors["planted"]["support_test"]["max_root_error"],
                          "random_statuses": sorted({r["status"] for r in random})}}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(output, indent=2, allow_nan=False) + "\n")
    print(json.dumps(output["summary"], indent=2))


if __name__ == "__main__":
    main()
