"""Question: Which chords and planar faces cover the rebit disc, including at a quartic transition?
Command (repository root): bin/light -- .venv/bin/python -B test/rebit/rb-shape/check_rb_shape.py
Writes runs/rebit/rb-shape/tilings.json. No project solver or prior numerical table is used.
"""
from pathlib import Path
import json
import subprocess

import numpy as np
from scipy.optimize import root
from scipy.spatial import ConvexHull
from sympy import QQ, QQ_I
from sympy.polys.rings import ring

ROOT = Path(__file__).resolve().parents[3]
OUTPUT = ROOT / "runs/rebit/rb-shape/tilings.json"
TAU = 2 * np.pi
MESH = 6144
EPS_HEIGHT = 2e-5
EPS_ANGLE = 4 * TAU / MESH
COMMAND = "bin/light -- .venv/bin/python -B test/rebit/rb-shape/check_rb_shape.py"
# Coefficients of Re sum a_n w^n (twice the positive Fourier coefficient).
Q4 = [0, .1, .4 - .3j, .5 + .2j, .6 - .25j]


def value(coeffs, theta):
    return np.polynomial.polynomial.polyval(np.exp(1j * theta), coeffs).real


def critical_angles(coeffs):
    """Zeros of d/dt Re sum c_j exp(ijt), algebraically, in floating point."""
    derivative = 1j * np.arange(len(coeffs)) * np.asarray(coeffs)
    laurent = np.r_[derivative[:0:-1].conj(), 0, derivative[1:]]
    roots = np.polynomial.polynomial.polyroots(laurent)
    return np.angle(roots[np.abs(np.abs(roots) - 1) < 3e-5]) % TAU


def partner(coeffs, theta):
    n = np.arange(len(coeffs))
    at_point = coeffs * np.exp(1j * n * theta)
    b = [np.dot(n, at_point)]
    for j in range(1, len(n) - 1):
        b.append(2 * np.dot(n[j+1:] - j, at_point[j+1:]))
    angles = np.r_[0., critical_angles(b)]
    delta = angles[np.argmax(value(b, angles))]
    return (theta + delta) % TAU


def fit_triangle(coeffs, guess):
    """Match the values and the three tangents; guesses come from the rim map."""
    deriv = 1j * np.arange(len(coeffs)) * coeffs

    def plane(angles):
        rows = np.stack((np.ones(3), np.cos(angles), np.sin(angles)), axis=1)
        return np.linalg.solve(rows, value(coeffs, angles))

    def error(angles):
        _, b, c = plane(angles)
        return value(deriv, angles) + b * np.sin(angles) - c * np.cos(angles)

    solution = root(error, guess, tol=1e-12)
    angles = np.sort(solution.x % TAU)
    assert np.max(np.abs(error(angles))) < 1e-9
    a, b, c = plane(angles)
    residual = np.array(coeffs, dtype=complex, copy=True)
    residual[0] -= a
    residual[1] -= b - 1j * c
    assert min(value(residual, critical_angles(residual))) > -1e-10
    return angles


def triangle_faces(coeffs, expected):
    angles = TAU * np.arange(512) / 512
    partners = np.array([partner(coeffs, a) for a in angles])
    jumps = np.abs(np.exp(1j * partners) - np.exp(1j * np.roll(partners, -1)))
    faces = []
    for i in np.flatnonzero(jumps > .5):
        triple = fit_triangle(coeffs, [angles[i], partners[i], partners[(i+1) % len(angles)]])
        if all(np.max(abs(triple - seen)) > 1e-7 for seen in faces):
            faces.append(triple)
    assert len(faces) == expected
    return faces


def family_faces(t):
    if t == 0:
        return [TAU * np.arange(4) / 4]
    if abs(t) >= 20:
        return []
    a = abs(t) / (4 + np.sqrt(16 + 12 * abs(t)))
    delta = np.arccos(a)
    rotation = np.pi/2 if t < 0 else 0
    return [np.sort((rotation + s + np.array([-delta, 0, delta])) % TAU)
            for s in (0, np.pi)]


def explicit_chords(key, alpha):
    if key == "sq":
        return (-alpha) % TAU
    n = {"c3": 3, "c4": 4}[key]
    axis = TAU * np.round(alpha * n / TAU) / n
    return (2 * axis - alpha) % TAU


def explicit_height(key, m):
    if key == "sq":
        return m.real**2
    n = {"c3": 3, "c4": 4}[key]
    directions = np.exp(-1j * TAU * np.arange(n) / n)
    u = max((m * directions).real)
    if u <= np.cos(np.pi / n):
        return -1.
    return 4*u**3 - 3*u if n == 3 else 8*u**4 - 8*u**2 + 1


def family_chords(t):
    """Interior probes from the explicit strip and cap formulas."""
    rotation = np.pi/2 if t < 0 else 0
    size = abs(t)
    if size == 0:
        for j in range(4):
            normal = (j + .5) * np.pi/2
            for half_width in np.linspace(.08, .73, 9):
                yield normal - half_width, normal + half_width
        return
    a = min(1., size / (4 + np.sqrt(16 + 12 * size)))
    for fraction in np.linspace(-.9, .9, 17):
        angle = np.arccos(a * fraction)
        yield rotation - angle, rotation + angle
    if size >= 20:
        return
    start = np.sqrt((1 + a) / 2)
    for fraction in np.linspace(.05, .95, 13):
        s = start + fraction * (1 - start)
        beta = .5 * np.arccos(size / (24*s**2 - 4))
        delta = np.arccos(s)
        for sign in (-1, 1):
            for turn in (0, np.pi):
                axis = rotation + turn + sign * beta
                yield axis - delta, axis + delta


def compare(key, coeffs, faces, extra_pairs=()):
    """The independent reference knows just the sampled space curve."""
    theta = TAU * np.arange(MESH) / MESH
    w = np.exp(1j * theta)
    curve = np.column_stack((w.real, w.imag, value(coeffs, theta)))
    hull = ConvexHull(curve)
    lower = hull.equations[:, 2] < -1e-9
    eq = hull.equations[lower]
    facets = hull.simplices[lower]
    slopes = -eq[:, [0, 1, 3]] / eq[:, [2]]
    # An inscribed polygon is triangulated by Qhull. A broad facet has three
    # separated vertices. Record the union of such vertices, and match facets
    # to their predicted polygon (including both triangles of a square).
    ordered = np.sort(facets, axis=1)
    gaps = np.diff(np.column_stack((ordered, ordered[:, 0] + MESH)), axis=1)
    broad = facets[np.min(gaps, axis=1) > 8]
    predicted = [np.exp(1j * np.array(face)) for face in faces]
    broad_count = [0 for _ in faces]
    vertex_error = 0.
    for facet in broad:
        errors = [abs(w[facet, None] - vertices[None, :]).min(axis=1).max()
                  for vertices in predicted]
        assert errors and min(errors) < EPS_ANGLE, (key, theta[facet], errors)
        index = int(np.argmin(errors))
        broad_count[index] += 1
        vertex_error = max(vertex_error, float(errors[index]))
    assert broad_count == [len(face) - 2 for face in faces], (key, broad_count)
    for vertices in predicted:
        distances = abs(vertices[:, None] - w[np.unique(broad)][None, :])
        assert distances.min(axis=1).max() < EPS_ANGLE
        vertex_error = max(vertex_error, float(distances.min(axis=1).max()))

    worst_height = 0.
    worst_contact = 0.
    largest_partner_difference = 0.
    contacts_tested = 0
    probes = []
    named_formula = key in ("sq", "c3", "c4")

    def height(m):
        return slopes @ [m.real, m.imag, 1.]

    for face in faces:
        vertices = np.exp(1j * face)
        err = abs(height(vertices.mean()).max() - value(coeffs, face).mean())
        worst_height = max(worst_height, err)

    for i in range(96):
        alpha = (i + .37) * TAU / 96
        beta = partner(coeffs, alpha)
        if named_formula:
            other = explicit_chords(key, alpha)
            difference = abs(np.exp(1j * beta) - np.exp(1j * other))
            largest_partner_difference = max(largest_partner_difference, difference)
            assert difference < 2e-7, (key, alpha, beta, other)
            beta = other
        ends = np.exp(1j * np.array([alpha, beta]))
        m = ends.mean()
        if abs(m) > .9999:  # very short chords may miss the inscribed sample disc
            continue
        prices = height(m)
        best = prices.argmax()
        exact_chord_cost = value(coeffs, np.array([alpha, beta])).mean()
        worst_height = max(worst_height, abs(prices[best] - exact_chord_cost))
        # Sample facets near an almost horizontal polygon can be ill-conditioned.
        # Test the endpoints on chords separated from every predicted corner.
        away_from_corners = all(abs(ends[:, None] - v).min() > .04 for v in predicted)
        if away_from_corners:
            hits = abs(ends[:, None] - w[facets[best]])
            worst_contact = max(worst_contact, hits.min(axis=1).max(), hits.min(axis=0).max())
            contacts_tested += 1
        probes.append([float(alpha), float(beta), float(exact_chord_cost)])

    extra_count = 0
    for alpha, beta in extra_pairs:
        other = partner(coeffs, alpha)
        difference = abs(np.exp(1j*beta) - np.exp(1j*other))
        largest_partner_difference = max(largest_partner_difference, difference)
        assert difference < 2e-7, (key, alpha, beta, other)
        ends = np.exp(1j * np.array([alpha, beta]))
        trial_cost = value(coeffs, np.array([alpha, beta])).mean()
        worst_height = max(worst_height, abs(height(ends.mean()).max() - trial_cost))
        extra_count += 1

    if named_formula:
        for radius in (0., .3, .7, .9, .995):
            for m in radius * np.exp(1j * (np.arange(43) + .21) * TAU / 43):
                worst_height = max(worst_height, abs(height(m).max() - explicit_height(key, m)))
    assert contacts_tested and worst_contact < .016, (key, worst_contact)
    assert worst_height < EPS_HEIGHT, (key, worst_height)
    return {
        "polygon_angles_radians": [np.asarray(face).tolist() for face in faces],
        "broad_hull_triangles_per_polygon": broad_count,
        "max_polygon_vertex_distance": vertex_error,
        "rulings_angle_angle_midpoint_height": probes,
        "max_height_difference": float(worst_height),
        "chords_checked_against_hull_vertices": contacts_tested,
        "max_chord_vertex_distance": float(worst_contact),
        "additional_explicit_chords": extra_count,
        "max_explicit_partner_difference": largest_partner_difference if named_formula or extra_count else None,
    }


def rational_q4():
    """Finite exact inequalities, independent of all hull and contact computations."""
    ring_v, v = ring("v", QQ_I)
    i = QQ_I(0, 1)
    u = QQ_I(QQ(3, 5), QQ(4, 5))
    v0 = QQ_I(QQ(-4, 5), QQ(3, 5))
    groups = [[u, QQ_I(u.x, -u.y), v0], [v0, -u, QQ_I(u.x, -u.y)]]
    a = [QQ_I(1)/10, QQ_I(4, -3)/10, QQ_I(5, 2)/10, QQ_I(12, -5)/20]
    poly = sum(c * v**n for n, c in enumerate(a, 1))
    planes = [(QQ(-21, 20), QQ(0), QQ(1, 10)), (QQ(-27, 20), QQ(-1), QQ(-9, 10))]

    def chord_cost(m):
        prev, cur = ring_v.one, ring_v(m)
        cost = a[0] * cur
        for c in a[1:]:
            prev, cur = cur, (m - QQ_I(m.x, -m.y) * v) * cur + v * prev
            cost += c * cur
        return cost

    def positive_on_circle(h, threshold):
        # The grid uses exact rational points i^j(1+it)/(1-it), t=l/N.
        # Angular speed <= 2, hence distance to the nearest grid <= 1/N.
        count = 1024
        bound = sum(k * (abs(c.x) + abs(c.y)) for (k,), c in h.items())
        smallest = None
        for ell in range(count + 1):
            t = QQ_I(QQ(ell, count))
            start = (1 + i*t) / (1 - i*t)
            for turn in range(4):
                z = i**turn * start
                sample = h.evaluate(v, z).x
                smallest = sample if smallest is None else min(smallest, sample)
        margin = smallest - bound / count
        assert margin > threshold
        return {"grid_minimum": str(smallest), "slope_bound": str(bound),
                "radius_in_radians_at_most": f"1/{count}", "lower_bound": str(margin),
                "simple_strict_lower_bound": str(threshold)}

    means = [sum(group, QQ_I.zero) / 3 for group in groups]
    data = []
    lower_values = []
    thresholds = [(QQ(1, 3), QQ(1, 200)), (QQ(1, 16), QQ(1, 32))]
    for group, m, (offset, b, c), (pair_min, plane_min) in zip(groups, means, planes, thresholds):
        triangle_cost = sum(poly.evaluate(v, w).x for w in group) / 3
        pair_gap = positive_on_circle(chord_cost(m) - triangle_cost, pair_min)
        witness_gap = positive_on_circle(poly - offset - QQ_I(b, -c) * v, plane_min)
        lower_values.append(offset + b * m.x + c * m.y)
        data.append({"centroid": [str(m.x), str(m.y)], "trial_cost": str(triangle_cost),
                     "all_chords_minus_trial": pair_gap, "cost_minus_plane": witness_gap})
    mid_price = chord_cost(sum(means, QQ_I.zero)/2).evaluate(v, -i).x
    separation = sum(lower_values)/2 - mid_price
    assert separation > 0
    return {"two_centroids": data, "midpoint_chord_cost": str(mid_price),
            "strict_convexity_gap_at_least": str(separation)}


def main():
    examples = {}
    for key, coeffs, n in [("sq", [.5, 0, .5], 0), ("c3", [0, 0, 0, 1], 3),
                           ("c4", [0, 0, 0, 0, 1], 4), ("q4", Q4, 0)]:
        coeffs = np.asarray(coeffs, dtype=complex)
        faces = [(np.pi + TAU * np.arange(n)) / n] if n else []
        if key == "q4":
            faces = triangle_faces(coeffs, expected=2)
        examples[key] = compare(key, coeffs, faces)
    # Test the other low-degree possibilities and a quadratic with affine tilt.
    # A sufficiently small perturbation preserves the simple torsion zeros.
    angle = .31
    tilt = np.array([-.7, .33 - .41j, .7 * np.exp(-2j*angle)])
    end_angles = TAU * (np.arange(24) + .27) / 24
    cubic = np.array([0, 0, 1, .001], dtype=complex)
    quartic = np.array([0, 0, 0, 1, .001], dtype=complex)
    extra_shapes = {
        "rotated_tilted_quadratic": compare("tilt", tilt, [], [(a, 2*angle-a) for a in end_angles]),
        "cubic_without_a_polygon": compare("small cubic", cubic, []),
        "quartic_with_one_triangle": compare("small quartic", quartic, triangle_faces(quartic, 1)),
    }
    family = []
    for t in (-24, -20, -19.5, -4, -.125, 0, .125, 4, 19.5, 20, 24):
        coeffs = np.asarray([0, 0, t, 0, -1], dtype=complex)
        family.append({"t": t, **compare(f"family({t})", coeffs, family_faces(t), family_chords(t))})
    report = {
        "question": __doc__.splitlines()[0], "command": COMMAND,
        "source": str(Path(__file__).relative_to(ROOT)),
        "git_head": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
        "circle_mesh": MESH, "seeds": "deterministic, no random input",
        "tolerances": {"height": EPS_HEIGHT, "broad_facet_vertex_chordal": EPS_ANGLE,
                       "ruling_endpoint_chordal": .016, "explicit_partner_chordal": 2e-7},
        "examples_numerical": examples, "quartic_family_numerical": family,
        "additional_low_degree_cases_numerical": extra_shapes,
        "q4_exact_inequalities": rational_q4(),
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
    for member in family:
        polygons = [len(face) for face in member["polygon_angles_radians"]]
        print(f't={member["t"]:7g}  polygon vertex counts {polygons}')
    print(f"{OUTPUT.relative_to(ROOT)}: {len(examples)} examples, {len(family)} family members")


if __name__ == "__main__":
    main()
