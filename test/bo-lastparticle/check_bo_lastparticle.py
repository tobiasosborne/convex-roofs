"""Does keeping the last particle give the exact mean, overlap, and marginal bounds?

From the repository root:
bin/light -- .venv/bin/python test/bo-lastparticle/check_bo_lastparticle.py
"""

from functools import cache
from itertools import product
from math import comb, factorial, prod, sqrt

import numpy as np
from scipy.special import roots_legendre


SEED = 20261208
IDENTITY_TOL = 3e-13
QUADRATURE_TOL = 3e-9


@cache
def occupations(n, r):
    if r == 1:
        return [(n,)]
    return [(j,) + tail for j in range(n, -1, -1) for tail in occupations(n - j, r - 1)]


def multiplicity(occ):
    return factorial(sum(occ)) // prod(factorial(i) for i in occ)


def condensates(rays, k):
    """Rows are normalized occupation coefficients of the k-fold products."""
    basis = np.array(occupations(k, rays.shape[1]))
    factors = np.sqrt([float(multiplicity(a)) for a in basis])
    return np.prod(rays[:, None, :] ** basis[None, :, :], axis=2) * factors


def quadrature(q, r, dicke):
    x, weights = roots_legendre(q)
    x, weights = (1 + x) / 2, weights / 2
    if r == 2 and not dicke:
        phase = np.exp(2j * np.pi * np.arange(2 * q) / (2 * q))
        rays = np.column_stack((np.repeat(np.sqrt(x), len(phase)),
                                (np.sqrt(1 - x)[:, None] * phase).ravel()))
        return rays, np.repeat(weights / len(phase), len(phase))
    # For an occupation state, rotating z's individual phases makes the same
    # rotations on w, up to a global phase. Hence only diagonal lift entries
    # survive phase integration; the distance is phase-independent.
    if r == 2:
        return np.sqrt(np.column_stack((x, 1 - x))), weights
    if r == 3 and dicke:
        u, v = np.meshgrid(x, x, indexing="ij")
        populations = np.stack((u, (1 - u) * v, (1 - u) * (1 - v)), axis=-1)
        # Uniform populations on the triangle, with Jacobian 1-u.
        return np.sqrt(populations.reshape(-1, 3)), (2 * (1 - u) * np.outer(weights, weights)).ravel()
    raise ValueError("This check uses qubits or diagonal qutrit occupation ensembles.")


def conditional_coefficients(components, n, r):
    """Split the remaining particle off each weighted pure input component."""
    basis = {occ: i for i, occ in enumerate(occupations(n, r))}
    partial = occupations(n - 1, r)
    coeff = np.empty((len(partial), r, components.shape[1]), complex)
    for idx, occ in enumerate(partial):
        for i in range(r):
            parent = list(occ)
            parent[i] += 1
            coeff[idx, i] = sqrt(parent[i] / n) * components[basis[tuple(parent)]]
    return coeff.reshape(len(partial), -1)


def round_state(n, r, orders, components, dicke, q):
    rays, weights = quadrature(q, r, dicke)
    coeff = conditional_coefficients(components, n, r)
    dim_measured = len(coeff)
    moments = {k: np.zeros((len(occupations(k, r)),) * 2, complex) for k in orders}
    distance = 0.0
    for start in range(0, len(rays), 2048):
        batch = slice(start, start + 2048)
        z = rays[batch]
        bras = condensates(z, n - 1).conj()
        # v_a includes sqrt(t_a); each branch has mass D_M ||v_a||^2 dnu.
        vectors = (bras @ coeff).reshape(len(z), r, -1)
        for v in vectors.transpose(2, 0, 1):
            norm = np.linalg.norm(v, axis=1)
            w = np.divide(v, norm[:, None], out=np.zeros_like(v), where=norm[:, None] > 0)
            mass = dim_measured * weights[batch] * norm**2
            overlap = abs(np.einsum("zi,zi->z", z.conj(), w)) ** 2
            distance += mass @ (1 - overlap)
            for k, moment in moments.items():
                wk = condensates(w, k)
                if dicke:
                    moment += np.diag(mass @ (abs(wk) ** 2))
                else:
                    moment += wk.T @ (mass[:, None] * wk.conj())
    return moments, distance


def labelled_embedding(n, r):
    """Place occupation vectors in the ordinary labelled tensor-product basis."""
    basis = {occ: j for j, occ in enumerate(occupations(n, r))}
    embed = np.zeros((r**n, len(basis)))
    for i, word in enumerate(product(range(r), repeat=n)):
        occ = tuple(word.count(a) for a in range(r))
        embed[i, basis[occ]] = 1 / sqrt(multiplicity(occ))
    return embed


def exact_marginal(n, r, k, components, dicke):
    if dicke:
        # Draw k particle labels without replacement from each occupation.
        weights = (abs(components) ** 2).sum(axis=1)
        diagonal = []
        for b in occupations(k, r):
            diagonal.append(sum(p * prod(comb(ai, bi) for ai, bi in zip(a, b))
                                for p, a in zip(weights, occupations(n, r)) if p) / comb(n, k))
        return np.diag(diagonal)
    labelled = (labelled_embedding(n, r) @ components).reshape(r**k, -1)
    reduced = labelled @ labelled.conj().T
    embed = labelled_embedding(k, r)
    return embed.T @ reduced @ embed


def cases():
    rng = np.random.default_rng(SEED)
    for n in range(2, 9):
        basis = np.eye(n + 1)
        orders = list(range(1, min(n - 1, 3) + 1))
        excitation_orders = [1, 2] if n == 2 else orders
        yield n, 2, "one excitation", excitation_orders, basis[:, [1]], True
        middle = n // 2
        yield n, 2, "middle Dicke", orders, basis[:, [middle]], True
        if n % 2:
            yield n, 2, "two middle occupations", orders, basis[:, [middle, middle + 1]] / sqrt(2), True
        for rank, name in [(1, "random pure"), (3, "random mixed")]:
            x = rng.normal(size=(n + 1, rank)) + 1j * rng.normal(size=(n + 1, rank))
            yield n, 2, name, orders, x / np.linalg.norm(x), False
    n, r = 4, 3
    basis = occupations(n, r)
    state = np.eye(len(basis))[:, [basis.index((2, 1, 1))]]
    yield n, r, "qutrit occupation (2,1,1)", [1, 2, 3], state, True
    # Both estimates improve on 2 at some of these sizes; k spans up to sqrt(N).
    for n in (16, 36, 64):
        state = np.eye(n + 1)[:, [n // 2]]
        yield n, 2, "middle Dicke", [1, 2, 3, int(sqrt(n))], state, True


def trace_norm(matrix):
    return float(np.sum(abs(np.linalg.eigvalsh(matrix))))


def main():
    mean_error = distance_error = refinement_error = 0.0
    worst = {name: (0.0, "") for name in ("fixed", "growing", "retained")}
    state_count = comparisons = 0
    for n, r, name, orders, components, dicke in cases():
        state_count += 1
        theta = (r - 1) / (n + r - 1)
        coarse, _ = round_state(n, r, orders, components, dicke, 64)
        fine, dist2 = round_state(n, r, orders, components, dicke, 128)
        distance_error = max(distance_error, abs(dist2 - theta))
        for k in orders:
            reference = exact_marginal(n, r, k, components, dicke)
            error = trace_norm(fine[k] - reference)
            refinement_error = max(refinement_error, trace_norm(fine[k] - coarse[k]))
            if k == 1:
                mean_error = max(mean_error, error)
                continue
            if k == n:
                # For the two-boson state (|01>+|10>)/sqrt(2), w is uniform
                # on the sphere and its two-copy moment is I_Sym^2 / 3.
                assert trace_norm(fine[k] - np.eye(3) / 3) < IDENTITY_TOL
                assert abs(error - 4 / 3) < IDENTITY_TOL
                endpoint_bound = 2 * r * (k - 1) / (n - 1) + 2 * sqrt((k - 1) * theta)
                assert error <= endpoint_bound
                if error / endpoint_bound > worst["retained"][0]:
                    worst["retained"] = (error / endpoint_bound, f"r={r}, N=k={n}, {name}")
                print(f"N=k=2: distance={error:.10f} (exact 4/3), retained bound={endpoint_bound:.8f}")
                continue
            comparisons += 1
            bounds = {
                "fixed": min(2, 2 * k * (k - 1) * theta + 4 * r * k * (k - 1) / (n - 1)),
                "growing": 2 * r * k / (n - 1) + 2 * sqrt(k * theta),
                "retained": 2 * r * (k - 1) / (n - 1) + 2 * sqrt((k - 1) * theta),
            }
            dim = comb(n + r - 2, r - 1)  # D_{N-1}
            a_prev, a_k = [4 * (1 - sqrt(comb(n + r - 2 - j, r - 1) / dim))
                           for j in (k - 1, k)]
            refined_fixed = 2 * k * (k - 1) * theta + k * a_prev + (k - 1) * a_k
            assert error <= min(2, refined_fixed) + QUADRATURE_TOL
            for label, bound in bounds.items():
                location = f"r={r}, N={n}, k={k}, {name}"
                assert error <= bound + QUADRATURE_TOL, (label, location, error, bound)
                if error / bound > worst[label][0]:
                    worst[label] = (error / bound, location)
            if n == 64:
                print(f"N=64 k={k}: distance={error:.8f}, bounds "
                      + ", ".join(f"{key}={value:.8f}" for key, value in bounds.items()))
    print(f"seed={SEED}, states={state_count}, interior comparisons at k>=2: {comparisons}")
    print(f"max mean trace error={mean_error:.3e}, squared-distance error={distance_error:.3e}")
    print(f"max lift change on quadrature refinement={refinement_error:.3e}")
    for label, (ratio, location) in worst.items():
        print(f"max distance/{label} bound={ratio:.8f} ({location})")
    assert mean_error <= IDENTITY_TOL and distance_error <= IDENTITY_TOL
    assert refinement_error <= QUADRATURE_TOL


if __name__ == "__main__":
    main()
