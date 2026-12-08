"""Do the Haar weight law, Born-selected ray law and majorisation criterion agree with the formulas?
Run from the repository root: bin/light -- .venv/bin/python test/sy-count/check_sy-count.py
It writes its output, with parameters and commit, to runs/sy-count/check.txt (quoted by the node).
"""

from itertools import permutations, product
from math import factorial, prod

import numpy as np
from scipy.integrate import quad

SEED = 20261208
DRAWS = 80_000
BATCH = 4_000
ALGEBRA_TOL = 1e-12
Z_TOL = 5.5
GRID = np.linspace(0, 1, 6)
PHASE_GRID = np.linspace(0, 2 * np.pi, 5)


def construct_columns(spectrum, weights):
    """Make Y with the prescribed column norms by successive plane rotations.
    Return None if a requested Rayleigh quotient lies outside the remaining spectrum.
    """
    order = np.argsort(-weights)
    values = spectrum.copy()
    basis = np.eye(len(weights))
    chosen = []
    for weight in weights[order][:-1]:
        if weight > values[0] + ALGEBRA_TOL or weight < values[-1] - ALGEBRA_TOL:
            return None
        index = np.clip(np.searchsorted(-values, -weight, side="right") - 1, 0, len(values) - 2)
        upper, lower = values[index : index + 2]
        fraction = 1.0 if upper == lower else np.clip((weight - lower) / (upper - lower), 0, 1)
        cosine, sine = np.sqrt(fraction), np.sqrt(1 - fraction)
        first, second = basis[:, index], basis[:, index + 1]
        chosen.append(cosine * first + sine * second)
        other = -sine * first + cosine * second
        basis = np.column_stack((basis[:, :index], other, basis[:, index + 2 :]))
        values = np.r_[values[:index], upper + lower - weight, values[index + 2 :]]
    if abs(values[0] - weights[order][-1]) > ALGEBRA_TOL:
        return None
    chosen.append(basis[:, 0])
    rank = np.count_nonzero(spectrum)
    columns = np.column_stack(chosen)[:rank, np.argsort(order)]
    return np.sqrt(spectrum[:rank, None]) * columns


def check_majorisation(rng):
    feasible = rejected = higher_sum = 0
    worst = 0.0
    for spectrum in ([0.7, 0.3], [0.63, 0.37, 0], [0.5, 0.5, 0], [0.5, 0.3, 0.2, 0]):
        s = np.array(spectrum)
        targets = [rng.permutation(s)]
        for _ in range(100):
            targets.append(rng.dirichlet(np.ones(len(s))))
            # Deliberately feasible targets independent of the plane-rotation constructor.
            permutations = np.array([rng.permutation(s) for _ in range(5)])
            targets.append(rng.dirichlet(np.ones(5)) @ permutations)
        if len(s) == 4:
            targets.append(np.array([0.44, 0.42, 0.10, 0.04]))
        for p in targets:
            excess = np.cumsum(np.sort(p)[::-1]) - np.cumsum(s)
            valid = np.max(excess) <= ALGEBRA_TOL
            y = construct_columns(s, p)
            assert (y is not None) == valid, (s, p, excess)
            if y is None:
                rejected += 1
                higher_sum += int(excess[0] <= ALGEBRA_TOL)
                continue
            feasible += 1
            worst = max(worst,
                        np.max(np.abs(np.diag(y.T @ y) - p)),
                        np.max(np.abs(y @ y.T - np.diag(s[s > 0]))))
    assert rejected > 0 and higher_sum > 0 and worst < ALGEBRA_TOL
    print(f"Majorisation: constructed {feasible}, rejected {rejected} "
          f"({higher_sum} first fail beyond k=1); max weight/barycentre error {worst:.3g}")


def area_below(total, left, right, bottom, top):
    """Area in a rectangle below x+y=total by inclusion-exclusion."""
    def corner(x, y):
        return max(total - x - y, 0.0) ** 2 / 2

    return corner(left, bottom) - corner(left, top) - corner(right, bottom) + corner(right, top)


def slice_area(a, height, x_bin, y_bin):
    """Area in the specified weight bins on which height <= p_i <= a-height for all i."""
    left, right = max(x_bin[0], height), min(x_bin[1], a - height)
    bottom, top = max(y_bin[0], height), min(y_bin[1], a - height)
    if left >= right or bottom >= top:
        return 0.0
    upper = area_below(1 - height, left, right, bottom, top)
    lower = area_below(1 - a + height, left, right, bottom, top)
    return max(upper - lower, 0.0)


def three_label_masses(a):
    """Integrate the symmetric tent density in each rectangular bin."""
    b, radius = 1 - a, 2 * a - 1
    bins = list(zip(GRID[:-1], GRID[1:]))
    output = np.empty((len(bins), len(bins)))
    for i, j in product(range(len(bins)), repeat=2):
        def area(height):
            return slice_area(a, height, bins[i], bins[j])

        if radius == 0:
            output[i, j] = 8 * area(0)
            continue
        # [H-L]_+/2 = max(0, min(b, R, p_i, a-p_i for all i)).
        # Its integral counts area of slices from height 0 to min(b,R).
        # The input constants are tenths. Affine bounds cross at a multiple
        # of 1/60 (slope differences 1,2,3); each slice area is quadratic between them.
        cap = min(b, radius)
        knots = np.linspace(0, cap, round(60 * cap) + 1)
        integral = sum((hi - lo) * (area(lo) + 4 * area((lo + hi) / 2) + area(hi)) / 6
                       for lo, hi in zip(knots[:-1], knots[1:]))
        output[i, j] = 2 * integral / (a * b * radius)
    output[output < 1e-14] = 0.0
    return output


def scrooge_masses(a):
    """Wootters Eq. (18), first eigenbasis population, times uniform relative phase."""
    b = 1 - a

    def density(x):
        return 2 / (a * b * (x / a + (1 - x) / b) ** 3)

    mass = [quad(density, lo, hi, epsabs=1e-13, epsrel=1e-13)[0]
            for lo, hi in zip(GRID[:-1], GRID[1:])]
    return np.outer(mass, np.diff(PHASE_GRID) / (2 * np.pi))


def standardised_error(counts, expected):
    np.testing.assert_allclose(expected.sum(), 1, atol=1e-12, rtol=0)
    assert counts.sum() == DRAWS and np.all(counts[expected == 0] == 0)
    keep = (expected > 0) & (expected < 1)
    se = np.sqrt(expected[keep] * (1 - expected[keep]) / DRAWS)
    z = np.max(np.abs(counts[keep] / DRAWS - expected[keep]) / se)
    assert z < Z_TOL, (counts, expected, z)
    return z, se.max()


def haar_unitaries(rng, n, m):
    gaussian = rng.normal(size=(n, m, m)) + 1j * rng.normal(size=(n, m, m))
    q, upper = np.linalg.qr(gaussian)
    diagonal = np.diagonal(upper, axis1=1, axis2=2)
    return q * (diagonal / np.abs(diagonal))[:, None, :]


def check_frame(rng, m, a):
    b = 1 - a
    weight_counts = np.zeros(5 if m == 2 else (5, 5), dtype=int)
    ray_counts = np.zeros((5, 4), dtype=int)
    for start in range(0, DRAWS, BATCH):
        n = min(BATCH, DRAWS - start)
        haar = haar_unitaries(rng, n, m)
        amplitudes = haar[:, :, :2].conj() * np.sqrt([a, b])
        weights = np.sum(np.abs(amplitudes) ** 2, axis=2)
        np.testing.assert_allclose(weights.sum(axis=1), 1, atol=ALGEBRA_TOL, rtol=0)
        assert np.max(weights) <= a + ALGEBRA_TOL
        if m == 2 and a == 0.5:
            np.testing.assert_allclose(weights, 0.5, atol=ALGEBRA_TOL, rtol=0)
        elif m == 2:
            weight_counts += np.histogram(weights[:, 0], bins=GRID)[0]
        elif m == 3:
            weight_counts += np.histogram2d(weights[:, 0], weights[:, 1], bins=(GRID, GRID))[0].astype(int)

        selected = np.sum(np.cumsum(weights, axis=1) < rng.random((n, 1)), axis=1)
        state = amplitudes[np.arange(n), selected]
        population = np.abs(state[:, 0]) ** 2 / weights[np.arange(n), selected]
        phase = np.angle(state[:, 1] * state[:, 0].conj()) % (2 * np.pi)
        ray_counts += np.histogram2d(population, phase, bins=(GRID, PHASE_GRID))[0].astype(int)

    if m == 2 and a > 0.5:
        expected = np.maximum(0, np.minimum(a, GRID[1:]) - np.maximum(b, GRID[:-1])) / (a - b)
        expected[expected < 1e-14] = 0
        weight_result = standardised_error(weight_counts, expected)
    elif m == 3:
        weight_result = standardised_error(weight_counts, three_label_masses(a))
    else:
        weight_result = None
    weight_text = "weights point mass; " if m == 2 else ""
    if weight_result:
        weight_text = f"weights {weight_result[0]:.2f} SE (max SE {weight_result[1]:.5f}); "
    z_ray, se_ray = standardised_error(ray_counts, scrooge_masses(a))
    print(f"m={m}, a={a:.2f}: {weight_text}Scrooge {z_ray:.2f} SE (max SE {se_ray:.5f})")


def independent_z(first, second):
    numerator = first.mean(axis=0) - second.mean(axis=0)
    se = np.sqrt(first.var(axis=0)/len(first) + second.var(axis=0)/len(second))
    result = np.max(np.abs(numerator) / se)
    assert result < Z_TOL, result
    return result


def weight_cells(weights):
    return np.column_stack((np.ones(len(weights)),
                            (weights[:, 0] < .24) & (weights[:, 1] < .34),
                            weights.max(axis=1) < .42))


def orbit_volume(s):
    return prod((upper - s[j]) / (j-i) for i, upper in enumerate(s)
                for j in range(i+1, len(s)) if upper > s[j])


def pattern_integral(rng, s):
    """Integrate coordinate volume by independent uniform proposals in each free gap."""
    m = len(s)
    row = np.broadcast_to(s, (DRAWS, m))
    volume = np.ones(DRAWS)
    weights = np.empty((DRAWS, m))
    for k in range(m, 1, -1):
        gap = row[:, :-1] - row[:, 1:]
        free = gap > 0
        volume *= np.prod(np.where(free, gap, 1), axis=1)
        child = row[:, 1:] + gap * rng.random(gap.shape)
        weights[:, k-1] = row.sum(axis=1) - child.sum(axis=1)
        row = child
    weights[:, 0] = row[:, 0]
    return volume[:, None] * weight_cells(weights) / orbit_volume(s)


def cone_laplace(s, theta):
    """Integrate each translated positive orthant against exp(-theta.p)."""
    total = 0.
    for u in sorted(set(permutations(s))):
        edges = [(i, j) for i in range(len(s)) for j in range(i+1, len(s)) if u[i] != u[j]]
        sign = (-1)**sum(u[i] < u[j] for i, j in edges)
        total += sign * np.exp(-theta @ u) / prod(theta[j] - theta[i] for i, j in edges)
    return total / orbit_volume(s)


def check_orbits(rng):
    worst_volume = worst_laplace = 0.
    for s in ((.5, .3, .2), (.4, .4, .2), (.5, .3, .2, 0), (.4, .4, .2, 0, 0),
              (.4, .3, .2, .1), (.5, .5, 0, 0)):
        s = np.array(s)
        weights = np.concatenate([np.abs(haar_unitaries(rng, BATCH, len(s)))**2 @ s
                                  for _ in range(DRAWS // BATCH)])
        estimate = pattern_integral(rng, s)
        reference = weight_cells(weights)
        # Some cells are certain or impossible for an entire support.
        use = estimate.var(axis=0) + reference.var(axis=0) > 1e-19
        np.testing.assert_allclose(estimate[:, ~use].mean(axis=0),
                                   reference[:, ~use].mean(axis=0), atol=ALGEBRA_TOL)
        worst_volume = max(worst_volume, independent_z(estimate[:, use], reference[:, use]))
        for theta in (2*np.arange(len(s)), np.arange(len(s))**1.5):
            samples = np.exp(-weights @ theta)
            z = abs(samples.mean() - cone_laplace(s, theta)) / (samples.std()/np.sqrt(DRAWS))
            worst_laplace = max(worst_laplace, z)
    assert worst_laplace < Z_TOL
    print(f"Six orbit spectra: interlacing mass/cells {worst_volume:.2f} SE; "
          f"signed Laplace transform {worst_laplace:.2f} SE")


def check_three_levels_and_marginal(rng):
    # For p' = (p - smallest)/gamma, integrate the three-label tent directly
    # or use the uniform simplex cells for a rank-one rescaled spectrum.
    worst_three = worst_marginal = 0.
    for s in (np.array([.52, .28, .20]), np.array([.4, .4, .2]), np.array([.6, .2, .2])):
        weights = np.concatenate([abs(haar_unitaries(rng, BATCH, 3))**2 @ s
                                  for _ in range(DRAWS // BATCH)])
        rescaled = (weights - s[-1])/(1 - 3*s[-1])
        counts = np.histogram2d(rescaled[:, 0], rescaled[:, 1], bins=(GRID, GRID))[0]
        if s[1] == s[2]:
            bins = list(zip(GRID[:-1], GRID[1:]))
            expected = np.array([[2*area_below(1, *horizontal, *vertical)
                                  for vertical in bins] for horizontal in bins])
            expected[expected < 1e-14] = 0
        else:
            expected = three_label_masses(round((s[0] - s[-1])/(1-3*s[-1]), 2))
        worst_three = max(worst_three, standardised_error(counts, expected)[0])

    for s in (np.array([.52, .28, .20]), np.array([.45, .3, .2, .05])):
        weights = np.concatenate([abs(haar_unitaries(rng, BATCH, len(s))[:, 0])**2 @ s
                                  for _ in range(DRAWS // BATCH)])
        grid = np.linspace(s[-1], s[0], 7)
        denominator = [prod(value - np.delete(s, i)) for i, value in enumerate(s)]
        tail = np.sum(np.maximum(s - grid[:, None], 0.)**(len(s)-1)/denominator, axis=1)
        counts = np.histogram(weights, bins=grid)[0]
        worst_marginal = max(worst_marginal, standardised_error(counts, -np.diff(tail))[0])
    print(f"Three-level corollary {worst_three:.2f} SE; one-weight spline {worst_marginal:.2f} SE")


def check_chain(rng, m, a):
    """Integrate the triangle inequalities and compare cells and conditional lengths to Haar."""
    radius = 2*a - 1
    free = m-2 if radius > 0 else m-3
    scale = 1/(factorial(m-1) * 2**free * orbit_volume([a, 1-a] + [0.]*(m-2)))
    integrated = []
    for _ in range(10):
        weights = rng.dirichlet(np.ones(m), size=DRAWS)
        lengths = [weights[:, 0], *rng.random((free, DRAWS))]
        if radius == 0:
            lengths.append(weights[:, -1])
        lengths.append(np.full(DRAWS, radius))
        valid = np.ones(DRAWS, dtype=bool)
        for k in range(1, m):
            lower = np.abs(lengths[k-1] - weights[:, k])
            upper = lengths[k-1] + weights[:, k]
            valid &= (lower <= lengths[k]) & (lengths[k] <= upper)
        integrated.append((scale*valid)[:, None] * weight_cells(weights))
    cells, quartiles = [], []
    for _ in range(DRAWS // BATCH):
        frames = haar_unitaries(rng, BATCH, m)[:, :, :2]
        columns = frames.conj() * np.sqrt([a, 1-a])
        weights = np.sum(abs(columns)**2, axis=2)
        cells.append(weight_cells(weights))
        partial = []
        for k in (2, 3):
            block = columns[:, :k].transpose(0, 2, 1)
            eigen = np.linalg.eigvalsh(block @ block.conj().transpose(0, 2, 1))
            partial.append(eigen[:, 1] - eigen[:, 0])
        length2, length3 = partial
        lower = np.maximum(abs(weights[:, 0] - weights[:, 1]), abs(length3 - weights[:, 2]))
        upper = np.minimum(weights[:, 0] + weights[:, 1], length3 + weights[:, 2])
        assert np.all(upper > lower)
        coordinate = (length2 - lower) / (upper - lower)
        assert np.all((coordinate >= -ALGEBRA_TOL) & (coordinate <= 1 + ALGEBRA_TOL))
        quartiles.append(coordinate[weights[:, 0] < .25] < .25)
    z = independent_z(np.concatenate(cells), np.concatenate(integrated))
    quartiles = np.concatenate(quartiles)
    z_conditional = abs(quartiles.mean() - .25) / np.sqrt(.25*.75/len(quartiles))
    assert z_conditional < Z_TOL
    print(f"Chain m={m}, a={a:.2f}: mass/cells {z:.2f} SE; conditional length {z_conditional:.2f} SE")


def check_qutrit_ray(rng):
    """Integrate Wootters Eq. (18) over a population cell and half of a relative phase."""
    spectrum = np.array([.55, .30, .15])

    def density(y, x):
        populations = np.array([x, y, 1 - x - y])
        return 6 / (np.prod(spectrum) * np.sum(populations/spectrum)**4)

    def strip(x):
        return quad(density, .12, 1-x, args=(x,), epsabs=1e-12)[0]

    expected = .5 * quad(strip, .3, .7, epsabs=1e-12)[0]
    for m in (3, 4, 6):
        count = 0
        for _ in range(DRAWS // BATCH):
            rows = haar_unitaries(rng, BATCH, m)[:, :, :3].conj() * np.sqrt(spectrum)
            weights = np.sum(abs(rows)**2, axis=2)
            selected = np.sum(np.cumsum(weights, axis=1) < rng.random((BATCH, 1)), axis=1)
            rays = rows[np.arange(BATCH), selected] / np.sqrt(weights[np.arange(BATCH), selected, None])
            x, y = abs(rays[:, 0])**2, abs(rays[:, 1])**2
            half_phase = (rays[:, 0].conj()*rays[:, 1]).real > 0
            count += np.count_nonzero((x >= .3) & (x <= .7) & (y >= .12) & half_phase)
        z = abs(count/DRAWS - expected) / np.sqrt(expected*(1-expected)/DRAWS)
        assert z < Z_TOL
        print(f"Qutrit Scrooge m={m}: cell {count/DRAWS:.5f} vs {expected:.5f} ({z:.2f} SE)")


def main():
    rng = np.random.default_rng(SEED)
    print(f"Seed {SEED}; {DRAWS} independent frames per case; cell tolerance {Z_TOL} SE")
    check_majorisation(rng)
    for m, a in [(2, 0.8), (2, 0.5), (3, 0.6), (3, 0.8), (3, 0.5), (5, 0.8)]:
        check_frame(rng, m, a)
    check_orbits(rng)
    for m, a in product((4, 5), (.8, .5)):
        check_chain(rng, m, a)
    check_qutrit_ray(rng)
    check_three_levels_and_marginal(rng)


# Rule 6: the node's Check paragraph quotes RUN_FILE, which this block writes.
RUN_FILE = "runs/sy-count/check.txt"
RUN_COMMAND = "bin/light -- .venv/bin/python test/sy-count/check_sy-count.py"
RUN_PARAMETERS = "seed 20261208; 80,000 Haar frames per case; 800,000 simplex and length proposals per chain case; cell tolerance 5.5 standard errors; algebra tolerance 1e-12"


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
