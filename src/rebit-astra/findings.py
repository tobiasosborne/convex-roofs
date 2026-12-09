"""Do the printed ensembles realize their means, and how do the roofs compare with hand formulas?
Run: bin/light -- .venv/bin/python -B src/rebit-astra/findings.py
"""

import csv
from collections import Counter, defaultdict
from math import cos, pi, sin
from pathlib import Path

import numpy as np
from scipy.special import xlogy


def entropy(p):
    return (-xlogy(p, p) - (1 - p) * np.log1p(-p)) / np.log(2.0)


def circle_cost(key, angles):
    if key == "sq":
        return np.cos(angles) ** 2
    if key in ("c3", "c4"):
        return np.cos(int(key[-1]) * angles)
    if key == "q4":
        return (0.1 * np.cos(angles) + 0.4 * np.cos(2 * angles) + 0.3 * np.sin(2 * angles)
                + 0.5 * np.cos(3 * angles) - 0.2 * np.sin(3 * angles)
                + 0.6 * np.cos(4 * angles) + 0.25 * np.sin(4 * angles))
    # Use the smaller of the two independently computed probabilities.
    small = np.minimum(np.sin(angles / 2) ** 2, np.cos(angles / 2) ** 2)
    return entropy(small)


def hand_value(key, m):
    if key == "sq":
        return m.real ** 2
    if key == "ent":
        x = abs(m.imag)
        s = np.sqrt(max(0, (1 - x) * (1 + x)))
        p = x ** 2 / (2 * (1 + s))
        return entropy(p)
    if key in ("c3", "c4"):
        k = int(key[-1])
        normals = np.exp(2j * np.pi * np.arange(k) / k)
        d = (m * normals.conj()).real.max()
        if d <= np.cos(np.pi / k):
            return -1.0
        if k == 3:
            return 4 * d ** 3 - 3 * d
        return 8 * d ** 4 - 8 * d ** 2 + 1
    return None


def write_findings(directory):
    worst = defaultdict(Counter)
    formula_errors = Counter()
    weakest = {}
    supports = defaultdict(Counter)
    faces = Counter()
    points = set()
    with (directory / "roof.csv").open(newline="") as stream:
        for row in csv.DictReader(stream):
            key, r, j = row["cost"], float(row["r"]), int(row["j"])
            point = (key, r, j)
            if point in points:
                raise ValueError(f"duplicate point {point}")
            points.add(point)
            m = complex(float(row["re_m"]), float(row["im_m"]))
            angle = 2 * pi * j / 48
            if abs(m - r * complex(cos(angle), sin(angle))) > 3e-15:
                raise ValueError(f"incorrect mean for grid point {point}")
            value, estimate = float(row["roof"]), float(row["err_est"])
            angles, p = np.array([s.split(":") for s in row["atoms"].split(";")], dtype=float).T
            if (not np.isfinite(angles).all() or not np.isfinite(p).all()
                    or np.any((angles < 0) | (angles >= 2 * np.pi)) or np.any(p < 1e-9)):
                raise ArithmeticError(f"invalid atoms at {point}")
            hand = hand_value(key, m)
            formula_error = abs(value - hand) if hand is not None else 0
            errors = dict(mean=abs(p @ np.exp(1j * angles) - m), mass=abs(p.sum() - 1),
                          cost=abs(value - p @ circle_cost(key, angles)), est=estimate)
            if (not np.isfinite([*errors.values(), value, formula_error]).all()
                    or formula_error > estimate or errors["cost"] > estimate
                    or errors["mean"] > 1e-9 or errors["mass"] > 1e-13
                    or estimate >= (1e-6 if key == "ent" else 1e-7)):
                raise ArithmeticError(f"row check failed at {point}: {errors}, hand error {formula_error}")
            if estimate > worst[key]["est"]:
                weakest[key] = (r, j)
            for k, err in errors.items():
                worst[key][k] = max(worst[key][k], err)
            formula_errors[key] = max(formula_error, formula_errors[key])
            supports[key][len(p)] += 1
            if key == "q4" and len(p) == 3:
                faces[tuple(np.round(angles, 6))] += 1
    radii = [0.1 * i for i in range(1, 10)] + [.95, .99, 1.]
    expected = {(key, round(r, 2), j) for key in ("sq", "c3", "c4", "q4", "ent")
                for r in [0, *radii] for j in range(48 if r else 1)}
    if points != expected:
        raise ValueError("the table does not match the specified polar grid")
    summary = []
    for key in ("sq", "c3", "c4", "q4", "ent"):
        errors = worst[key]
        formula = f"{formula_errors[key]:.4g}" if key != "q4" else "—"
        r, j = weakest[key]
        summary.append(f"| {key} | {sum(supports[key].values())} | {formula} | {errors['est']:.4g} "
                       f"| {r:g}, {j} | {errors['mean']:.4g} | {errors['cost']:.4g} |")
    table = "\n".join(summary)
    face_lines = "\n".join(f"- {count} rows with angles ({', '.join(f'{v:.6f}' for v in group)})"
                           for group, count in faces.most_common())
    total = sum(sum(c.values()) for c in supports.values())
    (directory / "FINDINGS.md").write_text(f"""# Numerical findings on the rebit disc

The table below comes from rereading all {total} rows of `roof.csv`. The cost discrepancy uses a separate evaluation of the circle costs on the printed atoms. The mean discrepancy is the absolute error of the first complex moment. Every tested closed formula fell within its row's numerical error estimate. The largest mass discrepancy was {max(e["mass"] for e in worst.values()):.4g}.

| Cost | Rows | Maximum error against hand formula | Largest err_est | Its r, j | Maximum mean discrepancy | Maximum cost discrepancy |
|---|---:|---:|---:|---|---:|---:|
{table}

## Independent hand checks

For `sq`, variance gives the lower bound (Re m)². A chord with real coordinate Re m attains it. For entropy write the circle cost as F(|sin θ|), where F(t) = h₂((1 − √(1 − t²))/2). With s = √(1 − t²), differentiation gives F'(t) = t atanh(s)/(s ln 2) and F''(t) = (atanh(s) − s)/(s³ ln 2) on the open interval. Both are positive. Convexity therefore bounds the roof below by F(|Im m|), attained by the chord with imaginary coordinate Im m.

For cos(kθ), take the largest projection d of the mean onto the k directions of maximum cost. The minima form a regular polygon with inradius c = cos(π/k). The hand formula equals −1 for d ≤ c and equals Tₖ(d) outside, where T₃(d) = 4d³ − 3d and T₄(d) = 8d⁴ − 8d² + 1. On [c, 1], each polynomial starts with zero slope and has positive second derivative. Continuing by a constant gives a convex increasing function of d. Composing with the largest of the projections keeps convexity and matches the cost on the circle. Inside the polygon its vertices attain the bound. Outside, hold the maximizing projection fixed. Both endpoints of that chord have the same Tₖ(d) and attain the bound. The CSV calculation used none of these formulas.

## Contacts and degeneracies

At the origin the cubic harmonic requires the three equally weighted minima. No two of them are antipodes. For the fourth harmonic either diagonal of the square of minima realizes the origin, as does any mixture of those two decompositions. A single ensemble in a row therefore understates the contact set. At a pure state even a non-affine quadratic has only one atom. At an affine cost every ensemble is optimal and a supporting plane can touch the whole circle. The seed's unqualified finite contact count in §2 thus requires a nonzero residual polynomial, and its two-atom uniqueness in §5 requires a genuine quadratic and an interior mean.

The generic quartic produced the following repeated three-contact ensembles, grouped by the angles in radians rounded to six decimal places. A common plane is compatible with every listed mean within the corresponding triangle. These are sampled faces. The polar grid cannot establish that the list exhausts all faces.

{face_lines}

## Limits of this check

The numerical brackets are wider than the observed discrepancies against the hand formulas. In particular the pure-state plane can have a large radial slope, which enlarges the floating-point pad, and the solver uses a uniform slope bound to limit the cost of correcting the mean near the rim. Entropy required only a lower bound on its angular second derivative, which remains valid at the two logarithmic singularities by continuity of its first derivative. For the generic quartic the printed ensemble and the independent whole-circle inequality within this method bracket the price. Its comparison with a separately implemented roof algorithm belongs to the project agreement test. Independent review remains open.
""")


if __name__ == "__main__":
    write_findings(Path(__file__).resolve().parents[2] / "runs/rebit/astra")
