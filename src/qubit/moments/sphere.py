"""Which degree-N sphere moments pass all partial transposes?
Command from the repository root: bin/light -- .venv/bin/python -B -m pytest -p no:cacheprovider test/qubit/moments
"""
from itertools import product
from math import comb

import cvxpy as cp
import numpy as np


PAULI = {
    "x": np.array([[0, 1], [1, 0]]),
    "y": np.array([[0, -1j], [1j, 0]]),
    "z": np.diag([1, -1]),
}


def _occupation_weights(n):
    return np.sqrt([comb(n, i) for i in range(n + 1)])


def _split(n, cut):
    """Amplitude on block occupation (i,j) in the Dicke vector numbered i+j."""
    i, j = np.indices((cut + 1, n - cut + 1)).reshape(2, -1)
    weights = (_occupation_weights(cut)[i] * _occupation_weights(n - cut)[j]
               / _occupation_weights(n)[i + j])
    return i, j, weights


def _cut_entries(n, cut):
    i, j = np.indices((cut + 1, n - cut + 1)).reshape(2, -1)
    weights = _occupation_weights(cut)[i] * _occupation_weights(n - cut)[j]
    occupations = _occupation_weights(n)
    rows = i[None, :] + j[:, None]
    cols = i[:, None] + j[None, :]
    factors = weights[:, None] * weights[None, :] / (occupations[rows] * occupations[cols])
    return rows, cols, factors


def partial_transpose(state, cut):
    """Partial transpose on the first block in the product of two Dicke bases."""
    state = np.asarray(state)
    if state.ndim != 2 or state.shape[0] != state.shape[1] or not state.size:
        raise ValueError("state must be a nonempty square occupation matrix")
    n = len(state) - 1
    if not isinstance(cut, (int, np.integer)) or not 0 <= cut <= n:
        raise ValueError("cut must be an integer between zero and the particle count")
    rows, cols, factors = _cut_entries(n, cut)
    return state[rows, cols] * factors


def state_from_moments(n, moments):
    """Build Gamma_N from L((x-iy)^k z^h), k,h >= 0, k+h <= N."""
    if not isinstance(n, (int, np.integer)) or n < 1:
        raise ValueError("N must be a positive integer")
    for k in range(n + 1):
        for h in range(n + 1 - k):
            if (k, h) not in moments or not np.isfinite(moments[k, h]):
                raise ValueError(f"missing or nonfinite moment {(k, h)}")
            if k == 0 and np.imag(moments[k, h]) != 0:
                raise ValueError("moments of z alone must be real")
    if moments[0, 0] != 1:
        raise ValueError("a normalised list has mass one")
    weights = _occupation_weights(n)
    state = np.empty((n + 1, n + 1), dtype=complex)
    for i in range(n + 1):
        for j in range(i, n + 1):
            plus = [comb(n-j, p) for p in range(n-j+1)]
            minus = [(-1)**p * comb(i, p) for p in range(i+1)]
            entry = sum(c*moments[j-i, h] for h, c in enumerate(np.convolve(plus, minus)))
            state[i, j] = weights[i]*weights[j]*entry / 2**n
            state[j, i] = state[i, j].conjugate()
    return state


def _append(operator, one_body):
    """Compress operator tensor one_body to the next symmetric subspace."""
    k = len(operator) - 1
    _, _, amplitudes = _split(k + 1, k)
    amplitudes = amplitudes.reshape(k + 1, 2)
    result = np.zeros((k + 2, k + 2), dtype=complex)
    for i, j in product(range(2), repeat=2):
        result[i:i+k+1, j:j+k+1] += (
            one_body[i, j] * operator * amplitudes[:, i, None] * amplitudes[None, :, j])
    return result


def monomial_operator(axes):
    """Dicke-basis symbol for a Cartesian monomial, for example 'xyy' or ''."""
    operator = np.ones((1, 1))
    for axis in axes:
        if axis not in PAULI:
            raise ValueError("a Bloch monomial uses the axes x, y, z")
        operator = _append(operator, PAULI[axis])
    return operator


def lift_operator(operator, n):
    """The unique N-particle symbol with the same condensate energy."""
    operator = np.asarray(operator)
    if (operator.ndim != 2 or operator.shape[0] != operator.shape[1]
            or not operator.size or not isinstance(n, (int, np.integer))
            or n < len(operator) - 1):
        raise ValueError("need a square symbol of degree at most N")
    for _ in range(len(operator) - 1, n):
        operator = _append(operator, np.eye(2))
    return operator


def ppt_minimum(operator, mean, n, tolerance=1e-10, *, return_dual=False):
    """Minimise a Hermitian polynomial cost over symmetric N-boson states, all cuts PPT.

    Input is its ordinary Dicke-basis symbol at any degree <= n. Return the
    objective and diagnostics of the numerical solve, including feasibility residuals.
    """
    if not isinstance(n, (int, np.integer)) or n < 1:
        raise ValueError("N must be a positive integer")
    if not np.isfinite(tolerance) or tolerance <= 0:
        raise ValueError("tolerance must be finite and positive")
    mean = np.asarray(mean)
    if (mean.shape != (3,) or not np.isrealobj(mean) or not np.all(np.isfinite(mean))
            or np.linalg.norm(mean) > 1 + 8*np.finfo(float).eps):
        raise ValueError("mean must be a real three-vector in the unit ball")
    operator = np.asarray(operator)
    if (operator.ndim != 2 or operator.shape[0] != operator.shape[1]
            or not np.all(np.isfinite(operator))
            or not np.allclose(operator, operator.conj().T, atol=1e-14, rtol=0)):
        raise ValueError("cost must be a finite Hermitian matrix")
    cost = lift_operator(operator, n)
    real = not np.any(cost.imag) and mean[1] == 0
    shape = (n + 1, n + 1)
    state = cp.Variable(shape, symmetric=True) if real else cp.Variable(shape, hermitian=True)
    constraints = [state >> 0, cp.trace(state) == 1]
    obs = [lift_operator(pauli, n) for pauli in PAULI.values()]
    mean_constraints = {}
    for idx, observable in enumerate(obs):
        if real and idx == 1:
            continue
        energy = cp.trace(observable.real @ state) if real else cp.real(cp.trace(observable @ state))
        mean_constraints[idx] = energy == mean[idx]
    constraints.extend(mean_constraints.values())
    cut_constraints = []
    for cut in range(1, n // 2 + 1):
        rows, cols, factors = _cut_entries(n, cut)
        entries = state[rows.ravel(), cols.ravel()]
        block = cp.multiply(factors, cp.reshape(entries, rows.shape, order="C"))
        cut_constraints.append(block >> 0)
    constraints.extend(cut_constraints)
    objective = cp.trace(cost.real @ state) if real else cp.real(cp.trace(cost @ state))
    problem = cp.Problem(cp.Minimize(objective), constraints)
    problem.solve(solver="CLARABEL", tol_gap_abs=tolerance, tol_gap_rel=tolerance,
                  tol_feas=tolerance, max_threads=2)
    if problem.status not in (cp.OPTIMAL, cp.OPTIMAL_INACCURATE):
        raise RuntimeError(f"Clarabel returned {problem.status}")
    result = state.value
    moments = [float(np.trace(o @ result).real) for o in obs]
    report = dict(n=int(n), objective=float(problem.value), status=problem.status,
                  trace_error=float(abs(np.trace(result) - 1)),
                  mean_error=float(np.max(np.abs(mean - moments))),
                  cut_min_eigenvalues=[float(np.linalg.eigvalsh(partial_transpose(result, k))[0])
                                       for k in range(n // 2 + 1)])
    if return_dual:
        report["dual"] = dict(slopes={i: -c.dual_value for i, c in mean_constraints.items()},
                              cuts=[c.dual_value for c in cut_constraints])
    return report
