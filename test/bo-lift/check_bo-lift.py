"""Do the lift, partial trace and field test agree on a non-affine qubit cost?
Also: the smallest example (qubit, rho = I/2, f = Tr(ZP)^2, N = 2), where the gap
bound holds with equality and the test fails, and the qutrit example where an
ambient optimal field fails the test although the level is exact. Exact arithmetic.
Run: bin/light -- .venv/bin/python test/bo-lift/check_bo-lift.py
"""

from math import comb

from sympy import Matrix, Rational, diag, eye, kronecker_product, sqrt, zeros


def occupation_basis(n):
    """Columns are normalised Dicke vectors in the labelled tensor product."""
    basis = zeros(2**n, n + 1)
    for word in range(2**n):
        j = word.bit_count()
        basis[word, j] = 1 / sqrt(comb(n, j))
    return basis


def check_preparation(n, law, rho, hamiltonian, basis, field, z_matrix, expected):
    lift = zeros(2**n)
    cost = 0
    for weight, vector in law:
        projector = vector * vector.H
        lift += weight * kronecker_product(*([projector] * n))
        z_mean = (z_matrix * projector).trace()
        cost += weight * (1 - z_mean**2 + (field * projector).trace() + Rational(1, 2))

    # Partial trace in the bit-string basis, retaining the first qubit.
    tail_size = 2 ** (n - 1)
    marginal = Matrix(2, 2, lambda i, j: sum(
        lift[i * tail_size + t, j * tail_size + t] for t in range(tail_size)
    ))
    assert marginal == rho
    energy = (hamiltonian * basis.H * lift * basis).trace()
    assert energy == cost == expected


def smallest_example():
    """Qubit, rho = I/2, f = <Z>^2, N = 2: roof 0, level -1, W_* = 0, gap bound 1."""
    z_matrix = diag(1, -1)
    basis = occupation_basis(2)  # columns |2,0>, |1,1>, |0,2> in bit order
    h2 = basis.H * kronecker_product(z_matrix, z_matrix) * basis
    assert h2 == diag(1, -1, 1)
    dicke = basis[:, 1]
    gamma = dicke * dicke.H
    marginal = Matrix(2, 2, lambda i, j: gamma[2 * i, 2 * j] + gamma[2 * i + 1, 2 * j + 1])
    assert marginal == eye(2) / 2
    energy = (kronecker_product(z_matrix, z_matrix) * gamma).trace()
    assert energy == -1 == min(h2.diagonal())
    # Roof 0: f >= 0 and the equator pair (|0> +- |1>)/sqrt2 has mean I/2 and cost 0.
    pair = [Matrix([1, sign]) / sqrt(2) for sign in (1, -1)]
    assert sum((v * v.H for v in pair), zeros(2)) / 2 == eye(2) / 2
    assert all((z_matrix * v * v.H).trace() == 0 for v in pair)
    # Every traceless field W = aX + bY + cZ != 0 on a grid has a ray with g_W < 0,
    # so e(W) < 0 = e(0) and its dual value e(W) is below the roof.
    grid = [Rational(n, 4) for n in range(-8, 9)]
    checked = 0
    for a in grid:
        for b in grid:
            for c in grid:
                if a == b == c == 0:
                    continue
                if a != 0 or b != 0:
                    norm = sqrt(a**2 + b**2)
                    x, y, z = a / norm, b / norm, 0
                else:
                    z = c / 2 if abs(c) <= 2 else (1 if c > 0 else -1)
                    x, y = sqrt(1 - z**2), 0
                assert (z**2 - (a * x + b * y + c * z)).simplify() < 0
                checked += 1
    gap_bound = 0 - min(h2.diagonal())
    assert gap_bound == 1 == 0 - energy
    return checked


def ambient_example():
    """V' = C^3, rho = |0><0|, f = <Z'>^2: W = 0 is optimal and fails the test, W' passes."""
    zp = diag(0, 1, -1)
    q = diag(0, 1, 1)
    labels = [(0, 0), (0, 1), (0, 2), (1, 1), (2, 2), (1, 2)]
    basis = zeros(9, 6)
    for col, (i, j) in enumerate(labels):
        if i == j:
            basis[3 * i + j, col] = 1
        else:
            basis[3 * i + j, col] = basis[3 * j + i, col] = 1 / sqrt(2)
    h2 = basis.H * kronecker_product(zp, zp) * basis
    assert h2 == diag(0, 0, 0, 1, 1, -1)
    field = -q
    one_body = basis.H * (kronecker_product(field, eye(3)) + kronecker_product(eye(3), field)) * basis / 2
    g2 = h2 - one_body
    assert g2 == diag(0, Rational(1, 2), Rational(1, 2), 2, 2, 0)
    return list(g2.diagonal())


def main():
    checked = smallest_example()
    print(f"Smallest example: H_2 = diag(1,-1,1), Dicke marginal I/2, level -1, roof 0, "
          f"gap bound 1; {checked} traceless fields W != 0 have e(W) < 0.")
    print(f"Ambient qutrit: G_2(0) has eigenvalue -1, G_2(-Q) diagonal {ambient_example()}.")
    x_matrix = Matrix([[0, 1], [1, 0]])
    z_matrix = diag(1, -1)
    field = x_matrix + z_matrix
    rho = diag(Rational(3, 4), Rational(1, 4))
    offset = Rational(1, 2)
    # f = 1 - <Z>^2 + <W> + 1/2. Subtracting <W> costs at least
    # 1/2 on every ray, with equality at either pole.
    kernel = (1 + offset) * eye(4) - kronecker_product(z_matrix, z_matrix)
    kernel += (kronecker_product(field, eye(2)) + kronecker_product(eye(2), field)) / 2
    poles = [(rho[0, 0], Matrix([1, 0])), (rho[1, 1], Matrix([0, 1]))]
    latitude = [(Rational(1, 2), Matrix([sqrt(3), sign]) / 2) for sign in (1, -1)]

    previous = None
    for n in range(2, 5):
        basis = occupation_basis(n)
        # All pairs have equal expectation on the symmetric subspace.
        pair = kronecker_product(kernel, eye(2 ** (n - 2)))
        hamiltonian = basis.H * pair * basis
        total_field = zeros(2**n)
        for i in range(n):
            total_field += kronecker_product(eye(2**i), field, eye(2 ** (n - i - 1)))
        residual = hamiltonian - basis.H * total_field * basis / n - offset * eye(n + 1)
        assert residual.is_diagonal()
        assert min(residual.diagonal()) == 0
        assert sum(value == 0 for value in residual.diagonal()) == 2
        dual = (field * rho).trace() + offset + min(residual.diagonal())
        assert dual == 1
        check_preparation(n, poles, rho, hamiltonian, basis, field, z_matrix, dual)
        check_preparation(n, latitude, rho, hamiltonian, basis, field, z_matrix, Rational(7, 4))

        if previous is not None:
            # Operator equality checks the energy after tracing out one slot for every state.
            lift_previous = kronecker_product(previous, eye(2))
            assert basis.H * lift_previous * basis == hamiltonian
        previous = basis * hamiltonian * basis.H
        print(f"N={n}: residual diagonal {list(residual.diagonal())}, roof=level={dual}, latitude=7/4")


if __name__ == "__main__":
    main()
