"""Do the lift, partial trace and field test agree on a non-affine qubit cost?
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


def main():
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
