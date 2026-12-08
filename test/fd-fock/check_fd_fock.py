"""Do the lifted harmonic spaces split orthogonally with the predicted trace and symbol norms?

From the repository root:
    bin/light -- .venv/bin/python test/fd-fock/check_fd_fock.py
It writes its output, with parameters and commit, to runs/fd-fock/check.txt (quoted by the node).
All ranks, null spaces and integrals use exact arithmetic.
"""

from functools import cache
from itertools import combinations_with_replacement, product
from math import comb, factorial, prod

import sympy as sp


def occupations(r, n):
    return [tuple(modes.count(i) for i in range(r))
            for modes in combinations_with_replacement(range(r), n)]


@cache
def interval_moment(a, b):
    """Integral of t**a * (1-t)**b on [0,1], by polynomial integration."""
    return sum((-1)**j * sp.Rational(comb(b, j), a + j + 1)
               for j in range(b + 1))


def population_moment(powers):
    # For a qubit t=(1+n_z)/2 is uniform. For a qutrit the populations
    # are uniform on the triangle, by normalising three independent exponentials.
    if len(powers) == 2:
        return interval_moment(*powers)
    a, b, c = powers
    # Use populations (x, (1-x)y, (1-x)(1-y)); the density is 2(1-x).
    return 2 * interval_moment(a, b + c + 1) * interval_moment(b, c)


def symbol_gram(r, level, units):
    weights = {a: sp.sqrt(factorial(level) // prod(map(factorial, a)))
               for a in occupations(r, level)}
    gram = sp.zeros(len(units))
    for row, (a, b) in enumerate(units):
        for col, (c, d) in enumerate(units):
            # In conjugate(s(|a><b|)) * s(|c><d|), phase integration
            # requires equal counts of z_i and conjugate(z_i) for every i.
            powers = tuple(x + y for x, y in zip(a, d))
            if powers == tuple(x + y for x, y in zip(b, c)):
                gram[row, col] = (weights[a] * weights[b] * weights[c] * weights[d]
                                  * population_moment(powers))
    return gram


def pair_annihilator(r, level, units):
    smaller = list(product(occupations(r, level - 1), repeat=2))
    rows = {unit: row for row, unit in enumerate(smaller)}
    pair = sp.zeros(len(smaller), len(units))
    for col, (a, b) in enumerate(units):
        for i in range(r):
            if a[i] and b[i]:
                left, right = list(a), list(b)
                left[i] -= 1
                right[i] -= 1
                pair[rows[tuple(left), tuple(right)], col] += sp.sqrt(a[i] * b[i])
    return pair


def check_level(r, level):
    basis = occupations(r, level)
    units = list(product(basis, repeat=2))
    gram = symbol_gram(r, level, units)
    rank = gram.rank()
    assert rank == len(units)
    if r == 2:
        # Modulo x*x+y*y+h*h=1, use h to power zero or one.
        bloch_dimension = comb(level + 2, 2) + comb(level + 1, 2)
        assert rank == bloch_dimension == (level + 1)**2

    vectors = pair_annihilator(r, level, units).nullspace()
    assert len(vectors) == len(units) - len(occupations(r, level - 1))**2
    kernel = sp.Matrix.hstack(*vectors)
    # Read the constant off an integrated unit matrix symbol with disjoint modes.
    index = units.index((basis[0], basis[-1]))
    measured = gram[index, index]
    expected = sp.Rational(1, comb(2 * level + r - 1, r - 1) * comb(2 * level, level))
    assert measured == expected
    # This also tests orthogonality to the whole complement, for every kernel vector.
    assert (gram * kernel - measured * kernel).applyfunc(sp.simplify).is_zero_matrix
    print(f"r={r}, degree={level}: symbol rank={rank}, pair-free dimension={len(vectors)}, c={measured}")


def check_adjoint():
    # N=2, f=(1+i)(n_x+i n_y)^2, K=(2+i)|00><11|.
    # Integrate the function pairing directly in Bloch height h.
    height = sp.symbols("h", real=True)
    lhs = sp.integrate((2 - sp.I) * (1 + sp.I) * (1 - height**2)**2 / 4,
                       (height, -1, 1)) / 2

    # Integrate the full operator against f in latitude t and phase q=exp(i phi).
    # In the occupation basis the condensate amplitudes are radial[j] * q**j.
    t = sp.symbols("t", real=True)
    q = sp.symbols("q", nonzero=True)
    radial = [1 - t, sp.sqrt(2 * t * (1 - t)), t]
    f = (1 + sp.I) * 4 * t * (1 - t) * q**2
    toeplitz = sp.zeros(3)
    for i, j in product(range(3), repeat=2):
        integrand = sp.expand(f * radial[i] * radial[j] * q**(i - j))
        toeplitz[i, j] = 3 * sp.integrate(integrand.coeff(q, 0), (t, 0, 1))
    expected_toeplitz = sp.zeros(3)
    expected_toeplitz[0, 2] = 2 * (1 + sp.I) / 5
    assert (toeplitz - expected_toeplitz).applyfunc(sp.simplify).is_zero_matrix
    operator = sp.zeros(3)
    operator[0, 2] = 2 + sp.I
    rhs = sp.expand(sp.trace(operator.H * toeplitz) / 3)
    assert sp.simplify(lhs - rhs) == 0
    print(f"N=2 adjoint: both pairings = {rhs}")


def symmetric_embedding(r, level):
    """Expand each normalised occupation in ordered tensor basis vectors."""
    basis = occupations(r, level)
    indices = {occupation: j for j, occupation in enumerate(basis)}
    entries = {}
    for row, word in enumerate(product(range(r), repeat=level)):
        occupation = tuple(word.count(i) for i in range(r))
        count = factorial(level) // prod(map(factorial, occupation))
        entries[row, indices[occupation]] = 1 / sp.sqrt(count)
    return sp.SparseMatrix(r**level, len(basis), entries)


def last_slot_maps(r, level):
    """Trace the last slot and compress another identity, in symmetric bases."""
    lower = symmetric_embedding(r, level - 1)
    upper = symmetric_embedding(r, level)
    trace = sp.SparseMatrix.zeros(lower.cols**2, upper.cols**2)
    for i in range(r):
        # Rows whose last tensor index is i, expressed in the lower basis.
        slot = lower.T * upper[i::r, :]
        # Matrix units are indexed by (ket, bra), with the bra varying fastest.
        trace += sp.kronecker_product(slot, slot)
    return trace, trace.T  # Tensoring with I and compressing uses the transposed slots.


def check_decomposition(r, max_level):
    # Each block's columns are a basis for a single harmonic degree at this level.
    blocks = [sp.SparseMatrix.eye(1)]
    constants = []
    for level in range(1, max_level + 2):
        trace, lift = last_slot_maps(r, level)
        units = list(product(occupations(r, level), repeat=2))
        assert pair_annihilator(r, level, units) == level * trace

        degree = level - 1
        constant = sp.Rational(r + 2 * degree, level**2)
        harmonic = blocks[-1]
        assert trace * (lift * harmonic) == constant * harmonic
        constants.append(constant)
        if level > max_level:
            break

        raised = [lift * block for block in blocks]
        # On every degree ell the last trace removes one of level - ell lifts.
        for ell, (lower, upper) in enumerate(zip(blocks, raised)):
            lifts = level - ell
            multiplier = sp.Rational(lifts * (r + 2 * ell + lifts - 1), level**2)
            assert trace * upper == multiplier * lower
        raised.append(sp.SparseMatrix.hstack(*trace.nullspace()))
        # Test all pairs of distinct summands in the trace inner product.
        for j, block in enumerate(raised):
            for other in raised[:j]:
                assert (other.T * block).is_zero_matrix
        assert sp.SparseMatrix.hstack(*raised).rank() == len(units)
        blocks = raised

    print(f"r={r}, N=0..{max_level}: orthogonal, full rank; "
          f"trace after one lift (degrees 0..{max_level}) = {', '.join(map(str, constants))}")


def check_qubit():
    height = sp.symbols("h", real=True)
    z_second_moment = sp.integrate(height**2, (height, -1, 1)) / 2
    assert z_second_moment == sp.trace(sp.diag(1, -1)**2) / 6
    print(f"qubit Z: integral of squared symbol = {z_second_moment}")

    for m in (1, 2, 5):
        cost = -height**(2*m)
        assert sp.integrate(cost**2, (height, -1, 1)) / 2 == sp.Rational(1, 4*m + 1)
        assert (cost.subs(height, 1) + cost.subs(height, -1)) / 2 == -1

    # For f=n_z the uniform error is achieved at a pole by rotation symmetry:
    # the smoothed mean Bloch vector is a scalar times the input's Bloch vector.
    t = sp.symbols("t", real=True)  # (1+n_z)/2 at the north-pole input
    radius = sp.Rational(1, 3)
    for level in (1, 3, 64):
        pole_value = (level + 1) * sp.integrate((2*t - 1)*t**level, (t, 0, 1))
        assert pole_value == sp.Rational(level, level + 2)
        assert 1 - pole_value <= 2*radius + 2*(level + 1)*(1 - radius**2)**level


def run_checks():
    for parameters in [(2, 1), (2, 2), (2, 3), (3, 2)]:
        check_level(*parameters)
    check_qubit()
    check_adjoint()
    for r, max_level in [(2, 3), (3, 3), (4, 1)]:
        check_decomposition(r, max_level)


def main():
    run_checks()


# Rule 6: the node's Check paragraph quotes RUN_FILE, which this block writes.
RUN_FILE = "runs/fd-fock/check.txt"
RUN_COMMAND = "bin/light -- .venv/bin/python test/fd-fock/check_fd_fock.py"
RUN_PARAMETERS = "exact arithmetic (no seeds, no tolerances); symbol Gram matrices at r=2 degrees 1-3 and r=3 degree 2; lifted spaces at r=2,3 for N=0..3 and r=4 for N=0,1"


def write_run(run):
    """Call run(), echo what it prints, and write it with its provenance to RUN_FILE."""
    import contextlib
    import io
    import platform
    import subprocess
    import sys
    from datetime import datetime, timezone
    from pathlib import Path

    root = Path(__file__).resolve().parents[2]

    def git(*args):
        return subprocess.run(["git", *args], cwd=root, capture_output=True, text=True).stdout.strip()

    buffer = io.StringIO()
    try:
        with contextlib.redirect_stdout(buffer):
            run()
    finally:
        sys.stdout.write(buffer.getvalue())
    script = Path(__file__).resolve().relative_to(root)
    modified = " (this script differs from that commit)" if git("status", "--porcelain", "--", str(script)) else ""
    versions = ", ".join(f"{name} {sys.modules[name].__version__}"
                         for name in ("numpy", "scipy", "sympy") if name in sys.modules)
    header = [
        f"# question: {__doc__.strip().splitlines()[0]}",
        f"# command (from the repository root): {RUN_COMMAND}",
        f"# parameters: {RUN_PARAMETERS}",
        f"# commit: {git('rev-parse', '--short', 'HEAD')}{modified}",
        f"# written: {datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%MZ')}, "
        f"python {platform.python_version()}" + (f", {versions}" if versions else ""),
        "# the script ran to completion (every assertion in it passed); its output follows",
    ]
    path = root / RUN_FILE
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(header) + "\n" + buffer.getvalue())


if __name__ == "__main__":
    write_run(main)
