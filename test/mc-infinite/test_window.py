"""Do finite matrices and pair counts give the window identities in mc-infinite?

From /home/tobias/Projects/convex-roofs run
bin/light -- .venv/bin/python -I -B -m pytest -q -p no:cacheprovider test/mc-infinite
All comparisons are exact. No sampled cases or numerical tolerances.
"""

from itertools import product

from sympy import I, Matrix, Rational, eye, kronecker_product, sqrt, zeros


def test_reference_effect_uses_transpose_in_purification_basis():
    # Physical dimension three and reference dimension two, with complex effects.
    weights = [Rational(1, 4), Rational(3, 4)]
    purification = Matrix([sqrt(weights[0]), 0, 0, sqrt(weights[1]), 0, 0])
    outcome_ray = Matrix([1, I]) / sqrt(2)
    effect = outcome_ray * outcome_ray.H
    support_sqrt = Matrix.diag(*[sqrt(weight) for weight in weights])
    for event in [effect, eye(2) - effect]:
        expected = zeros(3)
        expected[:2, :2] = support_sqrt * event.T * support_sqrt
        for row, col in product(range(3), repeat=2):
            matrix_unit = zeros(3)
            matrix_unit[row, col] = 1
            joint = kronecker_product(matrix_unit, event)
            measured = (purification.H * joint * purification)[0]
            assert measured == (matrix_unit * expected).trace()


def test_reflected_pairs_have_flat_windows_and_product_barycentre():
    # Each 2x2 coefficient matrix orders a positive site first, its partner second.
    bell_matrices = (
        eye(2), Matrix.diag(1, -1), Matrix([[0, 1], [1, 0]]),
        Matrix([[0, 1], [-1, 0]]),
    )
    for size in (1, 2):
        window_dim = 2**size
        mean = zeros(window_dim**2)
        words = list(product(bell_matrices, repeat=size))
        for word in words:
            amplitude = kronecker_product(*word) / sqrt(window_dim)
            assert amplitude * amplitude.H == eye(window_dim) / window_dim
            full_vector = amplitude.reshape(window_dim**2, 1)
            mean += full_vector * full_vector.H / len(words)
        assert mean == eye(window_dim**2) / window_dim**2


def test_stationary_block_pairing_counts_exactly_the_cut_bells():
    for half_length in range(1, 6):
        period = 2 * half_length
        for offset in range(period):
            for length in range(1, 4 * period + 1):
                window = range(offset, offset + length)
                cut = 0
                for site in window:
                    partner = site + half_length if site % period < half_length else site - half_length
                    cut += partner not in window
                assert cut <= 2 * half_length
                if length <= half_length:
                    assert cut == length
