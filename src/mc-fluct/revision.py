"""Do the finite-block curvature tests, spin probes and flagged thresholds reproduce?
From the repository root: bin/light -- .venv/bin/python -B src/mc-fluct/revision.py
"""
from decimal import Decimal, localcontext
from itertools import product
from pathlib import Path
import json
import subprocess

import numpy as np
from scipy.linalg import null_space
from scipy.optimize import minimize

from fluct import LOG2, amplitude, entropy, formation_slope, haar_instance, house, pair_basis, variation
from check import pair_field, ray_error

ROOT = Path(__file__).resolve().parents[2]
SEED = 611239


def half_hessian(basis, x, field, axes):
    """Real polarization of the finite form on orthonormal directions with zero leakage."""
    diagonal = [variation(basis, x, y, field)[2] for y in axes]
    matrix = np.diag(diagonal)
    for i, u in enumerate(axes):
        for j in range(i):
            direction = (u + axes[j]) / np.sqrt(2)
            combined = variation(basis, x, direction, field)[2]
            matrix[i, j] = matrix[j, i] = combined - (diagonal[i] + diagonal[j]) / 2
    return matrix


def real_axes(vectors):
    return np.concatenate([vectors, 1j * vectors])


def triple_case(label, basis, contacts, field, rng):
    rank = len(basis)
    copies = np.array([np.kron(np.kron(a, b), c) for a, b, c in product(basis, repeat=3)])
    block_basis = pair_basis(basis)
    block_field = pair_field(field)
    total = np.kron(block_field, np.eye(rank)) + np.kron(np.eye(rank**2), field)
    factors = [contacts[i % len(contacts)] for i in range(3)]
    frames = [np.column_stack([a, null_space(a.conj()[None, :])]) for a in factors]
    block_contact = np.kron(*factors[:2])
    last_contact = factors[2]
    x = np.kron(block_contact, last_contact)

    axes, sectors, occupations = [], [], []
    for i, j, k in list(product(range(rank), repeat=3))[1:]:
        axes.append(np.kron(np.kron(frames[0][:, i], frames[1][:, j]), frames[2][:, k]))
        sectors.append((i + j > 0, k > 0))
        occupations.append(sum(index > 0 for index in (i, j, k)))
    axes = real_axes(np.array(axes))
    sectors = np.tile(sectors, (2, 1))
    occupations = np.array(occupations)
    matrix = half_hessian(copies, x, total, axes)
    cross = (sectors[:, None, :] != sectors[None, :, :]).any(axis=2)
    fully_normal = np.tile(occupations >= 2, 2)
    eigenvalues = np.linalg.eigvalsh(matrix)
    normal_minimum = np.linalg.eigvalsh(matrix[np.ix_(fully_normal, fully_normal)])[0]

    errors, margins = [], []
    first = null_space(block_contact.conj()[None, :])
    last = null_space(last_contact.conj()[None, :])
    for _ in range(12):
        shape = (first.shape[1], last.shape[1])
        coeff = rng.normal(size=shape) + 1j * rng.normal(size=shape)
        left, singular, right = np.linalg.svd(coeff / np.linalg.norm(coeff), full_matrices=False)
        z = (first @ (left * singular) @ right @ last.T).ravel()
        bound = 0
        for ell, weight in enumerate(singular**2):
            slices = (
                (block_basis, block_contact, first @ left[:, ell], block_field),
                (basis, last_contact, last @ right[ell], field),
            )
            for local_basis, contact, ray, local_field in slices:
                phases = (variation(local_basis, contact, phase * ray, local_field)[2]
                          for phase in (1, 1j))
                bound += weight * sum(phases) / 2
        margins.append(variation(copies, x, z, total)[2] - bound)
        y = rng.normal(size=len(x)) + 1j * rng.normal(size=len(x))
        y -= x * np.vdot(x, y)
        errors.append(ray_error(copies, x, y / np.linalg.norm(y), total, 1, 1e-4))
    result = dict(
        case=label, rank=rank, real_tangent=len(axes), lowest=eigenvalues[0],
        flat_modes=int(np.sum(abs(eigenvalues) < 1e-9)), normal_minimum=normal_minimum,
        max_cross_block=float(np.max(abs(matrix[cross]))),
        minimum_sampled_GF_margin=min(margins),
        max_fd_error=max(error['quadratic_error'] for error in errors),
    )
    if label == 'house':
        k = 2 * formation_slope(0.6) / 0.6
        expected = np.r_[k * occupations - 2 / LOG2, k * occupations]
        result['closed_matrix_error'] = float(np.max(abs(matrix - np.diag(expected))))
    return result


def spin_basis(j1, j2, J):
    """Highest magnetic-weight recursion, followed by normalized total-spin lowering."""
    a, b, p = map(round, (2*j1, 2*j2, 2*J))
    h = (a + b - p) // 2
    if ((a + b - p) % 2 or min(a, b, p, h) < 0 or h > min(a, b)
            or (a, b, p) != (2*j1, 2*j2, 2*J)):
        raise ValueError("inadmissible angular momenta")
    z = np.zeros((a + 1, b + 1))
    z[0, h] = 1
    for i in range(h):
        ratio = (h-i) * (b-h+i+1) / ((i+1) * (a-i))
        z[i+1, h-i-1] = -np.sqrt(ratio) * z[i, h-i]
    lower_a = np.diag(np.sqrt(np.arange(1, a+1) * np.arange(a, 0, -1)), k=-1)
    lower_b = np.diag(np.sqrt(np.arange(1, b+1) * np.arange(b, 0, -1)), k=-1)
    rows = []
    for _ in range(p + 1):
        z = z / np.linalg.norm(z)
        rows.append(z)
        z = lower_a @ z + z @ lower_b.T
    return np.array(rows)


def multistart(basis, rng, starts):
    r = len(basis)
    lift = basis.reshape(r, -1)

    def evaluate(w):
        raw = w[:r] + 1j * w[r:]
        length = np.linalg.norm(raw)
        x = raw / length
        u, s, vh = np.linalg.svd(amplitude(basis, x), full_matrices=False)
        logs = np.log2(np.maximum(s*s, np.finfo(float).tiny))
        gradient = lift.conj() @ ((u * (-2*s*logs)) @ vh).ravel()
        gradient = (gradient - np.vdot(x, gradient).real*x) / length
        return float(-np.dot(s*s, logs)), np.r_[gradient.real, gradient.imag]

    best = np.inf
    for _ in range(starts):
        result = minimize(evaluate, rng.normal(size=2*r), jac=True, method='BFGS',
                          options={'gtol': 1e-8, 'maxiter': 450})
        best = min(best, result.fun)
    return best


def spin_case(spins, rng, starts=16):
    basis = spin_basis(*spins)
    r = len(basis)
    copies = pair_basis(basis)
    x = np.eye(r*r)[0]
    u, s, vh = np.linalg.svd(copies[0], full_matrices=True)
    live = np.count_nonzero(s > 1e-10)
    tangent = np.eye(r*r)[1:]
    null_blocks = [u[:, live:].conj().T @ y @ vh[live:].conj().T for y in copies[1:]]
    leak_map = np.array(null_blocks).reshape(len(tangent), -1).T
    finite = null_space(leak_map, rcond=1e-10).T if leak_map.size else np.eye(len(tangent))
    axes = real_axes(finite @ tangent)
    matrix = half_hessian(copies, x, np.zeros((r*r, r*r)), axes)
    eigenvalues = np.linalg.eigvalsh(matrix)
    # Rotating either rung's highest weight produces its next magnetic weight.
    orbit = real_axes(np.eye(r*r)[[1, r]])
    orbit_coordinates = (axes.conj() @ orbit.T).real
    orbit_error = max(np.linalg.norm(matrix @ orbit_coordinates, ord=2),
                      np.linalg.norm(orbit_coordinates.T @ orbit_coordinates - np.eye(4), ord=2))

    joint_indices = [i*r + j for i in range(1, r) for j in range(1, r)]
    normal = np.eye(r*r)[joint_indices]
    normal_map = leak_map[:, np.array(joint_indices) - 1]
    normal_kernel = (null_space(normal_map, rcond=1e-10).T if normal_map.size
                     else np.eye(len(normal)))
    normal_axes = real_axes(normal_kernel @ normal)
    normal_minimum = None
    if len(normal_axes):
        change = (axes.conj() @ normal_axes.T).real
        normal_minimum = np.linalg.eigvalsh(change.T @ matrix @ change)[0]

    base_cost = entropy(basis[0])
    best_one = multistart(basis, rng, starts)
    best_two = multistart(copies, rng, starts)
    return dict(
        spins=list(spins), alice=basis.shape[1], bob=basis.shape[2], input=r,
        schmidt_rank=int(np.linalg.matrix_rank(basis[0], tol=1e-10)),
        finite_dimension=len(axes), finite_normal_dimension=len(normal_axes),
        zero_modes=int(np.sum(abs(eigenvalues) < 1e-8)), orbit_residual=orbit_error,
        finite_minimum=eigenvalues[0], normal_minimum=normal_minimum,
        one_contact=base_cost, best_one=best_one, best_two=best_two,
        difference_from_product=best_two - 2*base_cost,
    )


def flags():
    a = np.log(3.)
    threshold = 2*a/(2*a-1)
    field_end = a/(a-1)
    s = np.linspace(0,1,20001)
    def gap(p,s,levels):
        return np.log((1-s)**p+levels**(1-p)*s**p)/((1-p)*LOG2)-s*np.log2(levels)
    orders = [1.5,threshold,2.,4.,10.,field_end,12.]
    # At p* the linear terms cancel. Double precision would obscure the sign at this weight.
    with localcontext() as ctx:
        ctx.prec = 70
        log_three = Decimal(3).ln()
        critical = 2 * log_three / (2 * log_three - 1)
        weight = Decimal('1e-8')
        power_sum = (1 - weight)**critical + Decimal(9)**(1 - critical) * weight**critical
        endpoint_slack = power_sum.ln() / ((1 - critical) * Decimal(2).ln())
        endpoint_slack -= weight * Decimal(9).ln() / Decimal(2).ln()
    return dict(threshold=threshold, field_end=field_end, order_and_min_one_site_slack=[
                [p, float(min(gap(p, s, 3.)))] for p in orders],
                endpoint_two_site_slack=float(endpoint_slack), endpoint_weight=float(weight),
                endpoint_decimal_precision=ctx.prec)


def singular_triple():
    basis = spin_basis(1,1,1)[:2]
    # The first two basis vectors of the spin-1 sector are orthogonal simple wedges sharing one index.
    copies = np.array([np.kron(np.kron(a,b),c) for a,b,c in product(basis,repeat=3)])
    axes = np.eye(8)
    coeff = np.array([variation(copies,axes[0],y,np.zeros((8,8))) for y in axes[1:]])
    expected = [1-2.**(1-i.bit_count()) for i in range(1,8)]
    return dict(leakages=coeff[:,1].tolist(),max_leak_error=max(abs(coeff[:,1]-expected)),
                max_local_finite=max(abs(coeff[[0,1,3],2])))


def main():
    rng = np.random.default_rng(SEED)
    spins = [(0.5,1,0.5),(0.5,1.5,1),(1,1.5,0.5),(1,2,1),(1,1,1),(1,1.5,1.5)]
    report = dict(seed=SEED,source='src/mc-fluct/revision.py',
                  command='bin/light -- .venv/bin/python -B src/mc-fluct/revision.py',
                  commit=subprocess.check_output(['git','-C',str(ROOT),'rev-parse','--short','HEAD'],text=True).strip(),
                  numerical='Double precision except the flagged endpoint (70 decimal digits). Three-rung FD angle 1e-4, 12 random directions per test. '
                            'Spin SVD and relative null space cutoff 1e-10, finite Hessian zero cutoff 1e-8. '
                            '16 random BFGS starts at each copy count, gradient tolerance 1e-8, maxiter 450. '
                            'Flag grid 20001 weights including both endpoints.',
                  three=[triple_case('house',*house(0.6),rng),
                         triple_case('haar',*haar_instance(rng,3),rng)],
                  singular_three=singular_triple(),
                  spin=[spin_case(sp,rng) for sp in spins],flags=flags())
    (ROOT/'runs/mc-fluct/revision.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')


if __name__=='__main__':
    main()
