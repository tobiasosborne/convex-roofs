"""Do the Haar weight law, Born-selected ray law and majorisation criterion agree with the formulas?
Run from the repository root: bin/light -- .venv/bin/python test/sy-count/check_sy-count.py
"""

from itertools import product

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


def check_frame(rng, m, a):
    b = 1 - a
    weight_counts = np.zeros(5 if m == 2 else (5, 5), dtype=int)
    ray_counts = np.zeros((5, 4), dtype=int)
    for start in range(0, DRAWS, BATCH):
        n = min(BATCH, DRAWS - start)
        gaussian = rng.normal(size=(n, m, m)) + 1j * rng.normal(size=(n, m, m))
        q, upper = np.linalg.qr(gaussian)
        diag = np.diagonal(upper, axis1=1, axis2=2)
        haar = q * (diag / np.abs(diag))[:, None, :]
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


def check_four_label_volume(rng, a):
    """Test the volume under the chain density for m=4 by independent uniform integration."""
    b, radius = 1 - a, 2 * a - 1
    weights = rng.dirichlet(np.ones(4), size=DRAWS)
    p1, p2, p3, p4 = weights.T
    d2 = rng.random(DRAWS)
    d3 = p4 if radius == 0 else rng.random(DRAWS)
    allowed = ((np.abs(p1 - p2) <= d2) & (d2 <= p1 + p2)
               & (np.abs(d2 - p3) <= d3) & (d3 <= d2 + p3)
               & (np.abs(d3 - p4) <= radius) & (radius <= d3 + p4))
    # Uniform p has density 6; each free d has uniform density 1 on [0,1].
    expected = 6 * (a * b) ** 2 / 12 * (2 if radius == 0 else 4 * radius)
    se = np.sqrt(expected * (1 - expected) / DRAWS)
    observed = np.mean(allowed)
    z = abs(observed - expected) / se
    assert z < Z_TOL
    print(f"Four-label chain a={a:.2f}: {observed:.5f} vs {expected:.5f}, SE {se:.5f} ({z:.2f} SE)")


if __name__ == "__main__":
    rng = np.random.default_rng(SEED)
    print(f"Seed {SEED}; {DRAWS} independent frames per case; cell tolerance {Z_TOL} SE")
    check_majorisation(rng)
    for m, a in [(2, 0.8), (2, 0.5), (3, 0.6), (3, 0.8), (3, 0.5), (5, 0.8)]:
        check_frame(rng, m, a)
    for a in [0.8, 0.5]:
        check_four_label_volume(rng, a)
