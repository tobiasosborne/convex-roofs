"""Which affine plane gives the rebit roof at a specified mean?
Run: bin/light -- .venv/bin/python -B src/rebit-astra/table.py
"""

from dataclasses import dataclass
from itertools import combinations

import numpy as np
from scipy.optimize import brentq, linprog, root
from scipy.special import xlogy

TAU = 2 * np.pi
EPS = np.finfo(float).eps
LN2 = np.log(2.0)
LP_TOL = 1e-10
DROP_WEIGHT = 1e-9
GRID = 64
CHECK_TOL = 6e-12


class HarmonicCost:
    """constant + sum(cosine[k-1] cos(k theta) + sine[k-1] sin(k theta))."""

    def __init__(self, constant, cosine, sine):
        cosine = np.asarray(cosine, dtype=float)
        sine = np.asarray(sine, dtype=float)
        if cosine.ndim != 1 or sine.shape != cosine.shape:
            raise ValueError("the two coefficient vectors must have matching shapes")
        if not (np.all(np.isfinite(cosine)) and np.all(np.isfinite(sine))
                and np.isfinite(constant)):
            raise ValueError("coefficients must be finite")
        self.constant = float(constant)
        self.cosine = np.append(cosine, 0) if not cosine.size else cosine.copy()
        self.sine = np.append(sine, 0) if not sine.size else sine.copy()
        self.degree = len(self.cosine)
        self.k = np.arange(1, self.degree + 1)
        amplitudes = np.hypot(self.cosine, self.sine)
        self.bound = abs(self.constant) + amplitudes.sum()
        self.slope_bound = self.k @ amplitudes

    def value(self, theta):
        phases = np.asarray(theta)[..., None] * self.k
        return self.constant + np.cos(phases) @ self.cosine + np.sin(phases) @ self.sine

    def derivative(self, theta):
        phases = np.asarray(theta)[..., None] * self.k
        return np.cos(phases) @ (self.k * self.sine) - np.sin(phases) @ (self.k * self.cosine)

    def curvature(self, plane):
        """The residual has second derivative at least minus this number."""
        amplitudes = np.hypot(self.cosine, self.sine)
        amplitudes[0] = np.hypot(self.cosine[0] - plane[1], self.sine[0] - plane[2])
        return (self.k ** 2) @ amplitudes


class EntropyCost:
    degree = 1  # only used as a scale for the initial grid and floating-point pad
    bound = 1.0
    slope_bound = 1 / LN2  # atanh(t) <= t / sqrt(1 - t²) for 0 <= t < 1

    @staticmethod
    def _small_probability(theta):
        sine = np.sin(theta)
        cosine = np.cos(theta)
        return sine, cosine, sine ** 2 / (2 * (1 + abs(cosine)))

    def value(self, theta):
        _, _, p = self._small_probability(theta)
        return (-xlogy(p, p) - (1 - p) * np.log1p(-p)) / LN2

    def derivative(self, theta):
        sine, cosine = np.sin(theta), np.cos(theta)
        # sin(theta) log |sin(theta)| extends continuously to the poles.
        return np.sign(cosine) * (sine * np.log1p(abs(cosine)) - xlogy(sine, abs(sine))) / LN2

    def curvature(self, plane):
        # f'' = (cos(theta) atanh(cos(theta)) - 1) / ln 2 away from the poles.
        # f' is continuous across both poles, so the integrated bound holds there too.
        return 1 / LN2 + np.hypot(plane[1], plane[2])


COSTS = {
    "sq": HarmonicCost(0.5, [0, 0.5], [0, 0]),
    "c3": HarmonicCost(0, [0, 0, 1], [0, 0, 0]),
    "c4": HarmonicCost(0, [0, 0, 0, 1], [0, 0, 0, 0]),
    "q4": HarmonicCost(0, [0.1, 0.4, 0.5, 0.6], [0, 0.3, -0.2, 0.25]),
    "ent": EntropyCost(),
}


def directions(theta):
    return np.column_stack((np.ones(np.size(theta)), np.cos(theta), np.sin(theta)))


def normalized_angles(theta):
    theta = np.remainder(theta, TAU)
    return np.where(theta == TAU, 0.0, theta)


@dataclass
class Roof:
    value: float
    error: float
    angles: np.ndarray
    weights: np.ndarray
    lower: float
    upper: float
    plane: np.ndarray  # shifted by the verified lower bound on its residual


def fp_pad(cost, plane):
    return 256 * EPS * cost.degree * (1 + cost.bound + np.abs(plane).sum())


def circle_bound(cost, plane, floor):
    """Cover the circle by intervals on which f - plane >= floor, or return a cut."""
    n = max(GRID, 8 * cost.degree)
    h = np.pi / n
    centers = (2 * np.arange(n) + 1) * h
    curvature = cost.curvature(plane)
    pad = fp_pad(cost, plane)
    lowest = np.inf
    while centers.size:
        residual = cost.value(centers) - directions(centers) @ plane
        if residual.min() < floor + pad:
            return None, centers[residual.argmin()]
        slope = cost.derivative(centers) + plane[1] * np.sin(centers) - plane[2] * np.cos(centers)
        lower = residual - h * abs(slope) - (curvature / 2) * h ** 2 - pad
        accepted = lower >= floor
        if accepted.any():
            lowest = min(lowest, lower[accepted].min())
        h /= 2
        # The padding and minimum requested accuracy are kept well above machine epsilon.
        if h < EPS or centers.size > 2_000_000:
            raise ArithmeticError("could not resolve the circle bound at this scale")
        centers = centers[~accepted]
        centers = np.concatenate((centers - h, centers + h))
    return lowest, None


def linear_program(objective, **kw):
    return linprog(objective, method="highs-ds", options={
        "dual_feasibility_tolerance": LP_TOL, "primal_feasibility_tolerance": LP_TOL,
    }, **kw)


def price_contacts(cost, m, plane, angles):
    """Recover positive weights and bracket the roof, with a correction for the mean."""
    angles = normalized_angles(angles)
    target = np.array([1.0, m.real, m.imag])
    basis = directions(angles)
    values = cost.value(angles)
    weights_lp = linear_program(values, A_eq=basis.T, b_eq=target)
    if not weights_lp.success:
        return None, None
    weights = np.maximum(0.0, weights_lp.x)
    weights /= weights.sum()
    full_value = weights @ values
    residual = weights @ basis[:, 1:] - target[1:]
    delta = np.linalg.norm(residual) + 16 * EPS
    # Mix this ensemble with a correcting mean in the closed unit disc.
    fraction = delta / (delta + (1 - abs(m)))
    pad = fp_pad(cost, plane)
    # A globally bounded slope of the roof avoids a loss of accuracy near the rim.
    # See the radial and tangential contact argument in the run README.
    radial_bound = (cost.curvature(np.zeros(3)) + cost.slope_bound) * np.pi ** 2 / 4
    lipschitz = np.hypot(max(cost.bound, radial_bound), cost.slope_bound)
    upper = full_value + min(fraction * (cost.bound - full_value), lipschitz * delta) + pad
    tolerance = CHECK_TOL * (1 + cost.bound) + 4 * pad
    if upper - full_value > max(tolerance, 1e-9 * (1 + cost.bound)):
        return None, None
    wanted = full_value - target @ plane - tolerance
    shift, cut = circle_bound(cost, plane, wanted)
    if cut is not None:
        return None, cut
    plane = plane.copy()
    plane[0] += shift
    lower = target @ plane - pad
    keep = weights >= DROP_WEIGHT
    weights = weights[keep]
    weights /= weights.sum()
    angles = angles[keep]
    value = weights @ values[keep]
    order = np.argsort(angles)
    error = max(abs(value - lower), abs(upper - value))
    return Roof(value, error, angles[order], weights[order], lower, upper, plane), None


def chord_candidate(cost, m, left, right):
    """Polish the normal angle of the chord through m. Its endpoints always realize m."""
    normal_angle = (left + right) / 2

    def chord(phi):
        phi = float(np.asarray(phi).item())
        normal = np.array([np.cos(phi), np.sin(phi)])
        tangent = np.array([-normal[1], normal[0]])
        d = m.real * normal[0] + m.imag * normal[1]
        alpha = np.arccos(np.clip(d, -1.0, 1.0))
        angles = np.array([phi - alpha, phi + alpha])
        values = cost.value(angles)
        slopes = cost.derivative(angles)
        width = 2 * np.sin(alpha)
        along = (values[1] - values[0]) / width
        across = (slopes[0] - slopes[1]) / width
        b = across * normal + along * tangent
        plane = np.array([values.mean() - across * d, *b])
        return slopes.mean() - d * along, plane, angles

    fitted = root(lambda phi: chord(phi)[0], [normal_angle], tol=1e-11)
    _, plane, angles = chord(fitted.x)
    return plane, angles


def triangle_candidate(cost, plane, angles):
    """A plane through three interior contacts is tangent at each angle."""
    def equations(variables):
        a, b, c = variables[:3]
        theta = variables[3:]
        co, si = np.cos(theta), np.sin(theta)
        return np.r_[cost.value(theta) - a - b * co - c * si,
                     cost.derivative(theta) + b * si - c * co]

    fitted = root(equations, np.r_[plane, angles], tol=1e-11)
    return fitted.x[:3], fitted.x[3:]


def polished_candidates(cost, m, plane, support):
    if len(support) == 3:
        distances = [abs(np.sin((r - l) / 2)) for l, r in combinations(support, 2)]
        if min(distances) > 0.07:
            yield triangle_candidate(cost, plane, support)
    pairs = sorted(combinations(support, 2), key=lambda p: -abs(np.sin((p[1] - p[0]) / 2)))
    for left, right in pairs:
        yield chord_candidate(cost, m, left, right)
    if len(support) == 3 and min(distances) <= 0.07:
        yield triangle_candidate(cost, plane, support)


def local_minima(cost, plane, n):
    grid = np.linspace(0, TAU, n + 1)
    def derivative(t):
        return cost.derivative(t) + plane[1] * np.sin(t) - plane[2] * np.cos(t)

    slope = derivative(grid)
    starts = np.flatnonzero((slope[:-1] <= 0) & (slope[1:] >= 0))
    return [brentq(derivative, grid[i], grid[i+1]) for i in starts]


def boundary_result(cost, m):
    phi = float(normalized_angles(np.angle(m)))
    value = cost.value(phi)
    slope = cost.derivative(phi)
    # |u-sin u| <= u²/2 and 1-cos u >= 2u²/pi² for |u| <= pi.
    radial = (cost.curvature(np.zeros(3)) + abs(slope)) * np.pi ** 2 / 4
    co, si = np.cos(phi), np.sin(phi)
    plane = np.array([value - radial, radial * co - slope * si, radial * si + slope * co])
    pad = fp_pad(cost, plane)
    plane[0] -= pad
    lower = plane @ np.array([1, m.real, m.imag]) - pad
    # For radii close to the rim, a radial antipodal pair
    # realizes the radius. The weight opposite phi falls below the CSV threshold.
    upper = value + abs(1 - abs(m)) * cost.bound + pad
    return Roof(value, max(abs(value - lower), upper - value), np.array([phi]),
                np.array([1.0]), lower, upper, plane)


def solve(cost, m):
    """Solve for a HarmonicCost or EntropyCost and a finite mean in the closed disc."""
    if not isinstance(cost, (HarmonicCost, EntropyCost)):
        raise ValueError("supported costs are HarmonicCost and EntropyCost")
    m = complex(m)
    radius = abs(m)
    if not np.isfinite(radius) or radius > 1 + 2 * EPS:
        raise ValueError("mean must lie in the closed unit disc")
    if radius > 1:
        m /= radius  # a represented unit vector can exceed the rim by roundoff
    if radius >= 1 - 64 * EPS:
        return boundary_result(cost, m)
    target = np.array([1.0, m.real, m.imag])
    n = max(GRID, 8 * cost.degree)
    cuts = np.unique(normalized_angles(np.r_[TAU * np.arange(n) / n, np.angle(m)]))
    for _ in range(32):
        basis = directions(cuts)
        dual = linear_program(-target, A_ub=basis, b_ub=cost.value(cuts),
                              bounds=[(None, None)] * 3)
        if not dual.success:
            raise ArithmeticError(dual.message)
        plane = dual.x
        support = cuts[-dual.ineqlin.marginals > 0]
        additional = []
        # The raw finite LP already solves polygons aligned with the grid and affine costs.
        result, cut = price_contacts(cost, m, plane, support)
        if result is not None:
            return result
        if cut is not None:
            additional.append(cut)
        for candidate, contacts in polished_candidates(cost, m, plane, support):
            result, cut = price_contacts(cost, m, candidate, contacts)
            if result is not None:
                return result
            if cut is not None:
                additional.append(cut)
        additional.extend(local_minima(cost, plane, 2 * n))
        updated = np.unique(normalized_angles(np.r_[cuts, additional]))
        if len(updated) == len(cuts):
            break
        cuts = updated
    if (1 - radius) / 2 < DROP_WEIGHT:
        return boundary_result(cost, m)
    raise ArithmeticError(f"exchange did not resolve mean {m!r}")
