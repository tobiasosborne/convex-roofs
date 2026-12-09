"""Which ensemble does cooling select, and how does its variance measure roof curvature?

From the repository root:
bin/light -- .venv/bin/python -I test/rebit/rb-analysis/check_rb_analysis.py

Writes the five cooling series and a separate numerical check report.
"""
import json
import subprocess
from pathlib import Path

import numpy as np
from scipy.optimize import brentq, linprog, root
from scipy.special import i0e, i1e, logsumexp, xlogy

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "runs/rebit/rb-analysis"
SCRIPT = "test/rebit/rb-analysis/check_rb_analysis.py"
TAU = np.geomspace(1, 1e-3, 12)
MEAN = np.array([0.35, 0.2])


def grid(size, shift=0.0):
    theta = 2 * np.pi * (np.arange(size) + shift) / size
    return theta, np.column_stack((np.cos(theta), np.sin(theta)))


def cost(key, theta):
    if key == "sq":
        return np.cos(theta) ** 2
    if key == "c3":
        return np.cos(3 * theta)
    if key == "c4":
        return np.cos(4 * theta)
    if key == "q4":
        return (0.1 * np.cos(theta) + 0.4 * np.cos(2 * theta)
                + 0.3 * np.sin(2 * theta) + 0.5 * np.cos(3 * theta)
                - 0.2 * np.sin(3 * theta) + 0.6 * np.cos(4 * theta)
                + 0.25 * np.sin(4 * theta))
    if key == "ent":
        # Separate half-angle squares retain accuracy near each endpoint.
        p, q = np.cos(theta / 2) ** 2, np.sin(theta / 2) ** 2
        return -(xlogy(p, p) + xlogy(q, q)) / np.log(2)
    raise ValueError(f"Unknown cost: {key}")


def stats(circle, f, tau, slope):
    # The slope has units of cost. Centre the exponent at its largest value.
    exponent = (circle @ slope - f) / tau
    log_sum = logsumexp(exponent)
    weight = np.exp(exponent - log_sum)
    mean = weight @ circle
    centered = circle - mean
    cov = (centered.T * weight) @ centered
    return -tau * (log_sum - np.log(len(circle))), weight, mean, cov


def fit(circle, f, tau, target, guess):
    if not np.isfinite(tau) or tau <= 0 or np.linalg.norm(target) >= 1:
        raise ValueError("Positive temperature and an interior mean are required")
    # Damped Newton minimises the log partition minus slope times target.
    slope = np.array(guess, dtype=float)
    for _ in range(100):
        a, weight, mean, cov = stats(circle, f, tau, slope)
        grad = mean - target
        if np.linalg.norm(grad) < 3e-13:
            return slope, a, weight, cov
        step = tau * np.linalg.solve(cov, grad)
        for k in range(55):
            trial = slope - step * 0.5 ** k
            trial_a, _, trial_mean, _ = stats(circle, f, tau, trial)
            drop = (trial_a - a) + (trial - slope) @ target
            if (drop >= 0.1 * (grad @ step) * 0.5 ** k
                    or (np.linalg.norm(grad) < 1e-6
                        and np.linalg.norm(trial_mean - target) < np.linalg.norm(grad))):
                slope = trial
                break
        else:
            raise RuntimeError("Newton line search stalled")
    raise RuntimeError("Moment fit did not converge")


def cooling_data(meta):
    theta, circle = grid(14400)
    check_theta, check_circle = grid(28800, shift=0.5)
    angles, _ = grid(720)
    data = dict(meta, mean=MEAN.tolist(), theta=angles.tolist(), tau=TAU.tolist(),
                reference="dtheta/(2*pi); theta in radians; density is relative to this measure",
                parameters="y=a+Re(conj(b)*exp(i*theta)), b=[real,imag]. "
                           "a=-tau*log Z for the zero-intercept field, so density=exp((y-f)/tau).",
                value="regularised roof: a + dot(b, mean)", series={})
    err = dict(mean=0., mass=0., value=0., sample_mean=0., sample_mass=0.,
               variational_identity=0.)
    for key in ["sq", "c3", "c4", "q4", "ent"]:
        f, check_f = cost(key, theta), cost(key, check_theta)
        slope = np.zeros(2)
        rows = []
        for tau in TAU:
            slope, a, weight, _ = fit(circle, f, tau, MEAN, slope)
            val = a + slope @ MEAN
            density = weight[::20] * len(weight)
            energy = weight @ f
            divergence = xlogy(weight, len(weight) * weight).sum()
            err["variational_identity"] = max(err["variational_identity"], abs(val-energy-tau*divergence))
            # Independent, denser quadrature uses the fitted continuous field and its intercept.
            fine_p = np.exp((check_circle @ slope - check_f + a) / tau)
            err["mass"] = max(err["mass"], abs(fine_p.mean() - 1))
            err["mean"] = max(err["mean"], np.linalg.norm(fine_p @ check_circle / len(fine_p) - MEAN))
            check_a, _, _, _ = stats(check_circle, check_f, tau, slope)
            err["value"] = max(err["value"], abs(check_a - a))
            err["sample_mass"] = max(err["sample_mass"], abs(density.mean() - 1))
            err["sample_mean"] = max(err["sample_mean"], np.linalg.norm(density @ circle[::20] / 720 - MEAN))
            rows.append(dict(tau=tau, a=a, b=slope.tolist(), value=val, mean_cost=energy,
                             relative_entropy=divergence, density=density.tolist()))
        for name in ["value", "mean_cost"]:
            assert np.all(np.diff([r[name] for r in rows]) < 0)
        assert np.all(np.diff([r["relative_entropy"] for r in rows]) > 0)
        data["series"][key] = rows
    assert max(err["mean"], err["mass"], err["value"]) < 1e-8
    assert err["variational_identity"] < 1e-10
    # Compare the coldest sampled temperature with a separate grid LP for each cost.
    lp_theta, lp_circle = grid(7200)
    equality = np.vstack((np.ones(len(lp_theta)), lp_circle.T))
    gaps = {}
    for key, rows in data["series"].items():
        solution = linprog(cost(key, lp_theta), A_eq=equality, b_eq=[1., *MEAN],
                           method="highs")
        assert solution.success
        cold = rows[-1]
        # The grid LP bounds the continuum roof from above. On these grids its
        # discretisation error is smaller than the thermal excess in mean cost.
        assert solution.fun <= cold["mean_cost"]
        assert cold["mean_cost"] <= cold["value"]
        gaps[key] = dict(grid_roof=solution.fun, regularised_gap=cold["value"]-solution.fun,
                         mean_cost_gap=cold["mean_cost"]-solution.fun)
    return data, err, gaps


def symmetry_checks(theta, circle):
    zeros = np.zeros(2)
    bessel = []
    for radius in [0., 0.45, 0.99]:
        target = radius * np.array([0.6, -0.8])
        k = brentq(lambda x: i1e(x) / i0e(x) - radius, 0, 100)
        tau = 0.37
        slope, a, _, _ = fit(circle, np.zeros(len(theta)), tau, target, zeros)
        exact_val = tau * (k * radius - np.log(i0e(k)) - k)
        bessel.append(dict(radius=radius, k=k, slope_error=np.linalg.norm(slope-tau*k*np.array([0.6, -0.8])),
                           value_error=abs(a + slope @ target - exact_val)))
    assert max(max(row["slope_error"], row["value_error"]) for row in bessel) < 1e-9
    for target, tau in [([1., 0.], 0.5), ([0., 0.], 0.)]:
        try:
            fit(circle, np.zeros(len(theta)), tau, target, zeros)
        except ValueError:
            continue
        raise AssertionError("Invalid input accepted")
    f = cost("c4", theta)
    # Centre and off-centre in the square. Sectors are quadrants, with tie points far from wells.
    counts = []
    for target in [zeros, MEAN]:
        tau = 1e-4
        _, _, w, _ = fit(circle, f, tau, target, zeros)
        measured = [w[(theta >= j*np.pi/2) & (theta < (j+1)*np.pi/2)].sum() for j in range(4)]
        exact = [(1 + sz*np.sqrt(2)*target[0])*(1 + sx*np.sqrt(2)*target[1])/4
                 for sz, sx in [(1, 1), (-1, 1), (-1, -1), (1, -1)]]
        assert max(abs(np.array(exact)-measured)) < 4e-6
        counts.append(dict(mean=target.tolist(), tau=tau, masses=measured, limiting_masses=exact))
    # Centre of four wells of unequal widths, then unequal orders. Opposite wells have equal mass.
    near_horizontal = np.cos(2*theta) >= 0
    sin2 = np.sin(2*theta) ** 2
    tau = 1e-5
    _, _, w, _ = fit(circle, sin2*(1 + 0.6*np.cos(2*theta)), tau, zeros, zeros)
    horizontal = w[near_horizontal].sum()
    expected = 1 / (1 + np.sqrt(1.6/0.4))
    assert abs(horizontal-expected) < 1e-5
    degenerate = []
    fine_theta, fine_circle = grid(524288)
    fine_horiz = np.cos(2*fine_theta) >= 0
    flat_cost = np.sin(2*fine_theta)**2 * (1 - np.cos(2*fine_theta))
    for t in (1e-2, 1e-4, 1e-6, 1e-8):
        _, w, _, _ = stats(fine_circle, flat_cost, t, zeros)
        degenerate.append(dict(tau=t, horizontal_mass=w[fine_horiz].sum()))
    assert np.all(np.diff([r["horizontal_mass"] for r in degenerate]) > 0)
    assert degenerate[-1]["horizontal_mass"] > 0.99
    # Off centre, some mass must stay in the narrower vertical wells.
    target = np.array([0.15, 0.2])
    limiting = np.array([(1-target[1]+target[0])/2, target[1],
                         (1-target[1]-target[0])/2, 0.])
    sectors = np.floor(fine_theta/(np.pi/2)+0.5).astype(int) % 4
    tau_off = 1e-8
    slope, _, w, _ = fit(fine_circle, flat_cost, tau_off, target, zeros)
    masses = np.bincount(sectors, weights=w, minlength=4)
    assert np.max(abs(masses - limiting)) < 4e-4
    offcentre = dict(tau=tau_off, mean=target.tolist(), masses=masses.tolist(),
                     limiting_masses=limiting.tolist(), slope=slope.tolist())
    # The c4 partition at zero mean is exp(1/tau)*i0e(1/tau) by fourfold symmetry.
    sharp = []
    for t in (1e-2, 1e-3, 1e-4):
        a, _, _, _ = stats(circle, f, t, zeros)
        assert abs(a + 1 + t*np.log(i0e(1/t))) < 1e-13
        constant = (a+1)/t - 0.5*np.log(1/t)
        sharp.append(dict(tau=t, corrected_gap=constant))
    assert abs(sharp[-1]["corrected_gap"] - 0.5*np.log(2*np.pi)) < 2e-5
    return dict(bessel=bessel, square=counts, unequal_widths=dict(tau=tau, horizontal_mass=horizontal,
                limiting_mass=expected), unequal_orders=degenerate, unequal_orders_offcentre=offcentre, sharp_rate=sharp)


def derivative_checks(theta, circle):
    f = cost("q4", theta)
    beta, h = 2.4, 1e-4
    b, _, w, cov = fit(circle, f, 1/beta, MEAN, [0., 0.])
    centered = circle - MEAN
    residual = f - w @ f - centered @ np.linalg.solve(cov, centered.T @ (w * (f - w @ f)))
    laws = []
    for t in (beta-h, beta+h):
        _, _, w1, _ = fit(circle, f, 1/t, MEAN, b)
        laws.append(w1)
    energy_error = abs((laws[1]-laws[0]) @ f / (2*h) + w @ residual**2)
    path_error = np.max(abs((laws[1]-laws[0])/(2*h) + w*residual))*len(w)
    # d b / d m = tau C^{-1}, measured by symmetric changes of the target.
    numerical = []
    for direction in np.eye(2):
        bp = fit(circle, f, 1/beta, MEAN+h*direction, b)[0]
        bm = fit(circle, f, 1/beta, MEAN-h*direction, b)[0]
        numerical.append((bp-bm)/(2*h))
    hessian_error = np.max(abs(np.array(numerical).T - np.linalg.inv(cov)/beta))
    assert energy_error < 1e-8 and path_error < 1e-7 and hessian_error < 1e-6
    # Fixed angle with c4 = -1/2 rises from beta=0 and later falls.
    point = [np.exp(-t/2)/i0e(t) for t in (0., 1., 10.)]
    assert point[0] < point[1] and point[1] > point[2]
    return dict(mean_cost_derivative_error=energy_error, density_derivative_error=path_error,
                hessian_error=hessian_error, pointwise_counterexample=point)


def curvature_checks(theta, circle):
    q, s, p = 0.35, 0.55, 0.63
    delta = np.arccos(q)
    ends = np.array([delta, -delta])
    target = np.array([q, (2*p-1)*np.sin(delta)])
    f = (circle[:, 0]-q)**2 * (1 + s*circle[:, 1])

    def contacts(variables, mean):
        angles = variables[:2]
        prob, bz, bx = variables[2:]
        z, x = np.cos(angles), np.sin(angles)
        height = (z-q)**2*(1+s*x) - bz*z - bx*x
        derivative = -2*x*(z-q)*(1+s*x) + (z-q)**2*s*z + bz*x - bx*z
        return [*derivative, height[0]-height[1],
                (prob*z[0]+(1-prob)*z[1])-mean[0], (prob*x[0]+(1-prob)*x[1])-mean[1]]

    gamma = 2*np.sin(delta)**2 * (1+s*np.sin(ends))
    curvature = 1/(np.sin(delta)**2 * (p/gamma[0]+(1-p)/gamma[1]))
    h = 1e-5
    solutions = []
    for sign in (-1, 1):
        m = target + [sign*h, 0.]
        sol = root(contacts, [*ends, p, 0., 0.], args=(m,), tol=1e-12)
        assert np.max(abs(np.asarray(contacts(sol.x, m)))) < 1e-12
        solutions.append(sol.x)
    derivative = (solutions[1] - solutions[0]) / (2*h)
    slope_error = abs(derivative[3] - curvature)
    angular_error = abs(-derivative[0]/derivative[1] - gamma[1]/gamma[0])
    assert max(slope_error, angular_error) < 1e-8
    rows = []
    for t in (1e-2, 1e-3, 1e-4, 1e-5):
        _, _, _, cov = fit(circle, f, t, target, [0., 0.])
        rows.append(dict(tau=t, inverse_normal_variance=t/cov[0, 0]))
    assert abs(rows[-1]['inverse_normal_variance']/curvature-1) < 2e-4
    # Straddle a genuine C1 seam. A direct linear programme finds the lower hull.
    th, c = grid(12288)
    equality = np.vstack((np.ones(len(th)), c.T))
    step = 0.01
    zz = np.arange(-2, 3)*step + 0.5
    values = []
    for z in zz:
        ans = linprog(cost("c3", th), A_eq=equality, b_eq=[1., z, 0.], method="highs")
        assert ans.success
        values.append(ans.fun)
    exact = np.where(zz <= 0.5, -1., 4*zz**3-3*zz)
    assert np.max(abs(values-exact)) < 1e-6
    one_sided = np.diff(values, n=2)[::2]/step**2
    assert abs(one_sided[0]) < 1e-6 and abs(one_sided[1]-12) < 0.26
    return dict(curvature=curvature, slope_derivative_error=slope_error,
                endpoint_ratio_error=angular_error, thermal=rows,
                cubic_seam=dict(z=zz.tolist(), grid_roofs=values, one_sided_differences=one_sided.tolist()))


def main():
    meta = dict(script=SCRIPT, command="bin/light -- .venv/bin/python -I "+SCRIPT,
                commit=subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, text=True).strip(),
                quadrature="14400 equally spaced angles, checked on a shifted grid of 28800",
                seed=None, status="numerical")
    theta, circle = grid(14400)
    data, errors, gaps = cooling_data(meta)
    report = dict(meta, cooling_errors=errors, gaps_to_grid_roof=gaps, examples=symmetry_checks(theta, circle),
                  derivatives=derivative_checks(theta, circle), curvature=curvature_checks(theta, circle))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "cooling.json").write_text(json.dumps(data, allow_nan=False, separators=(",", ":"))+"\n")
    (OUT / "checks.json").write_text(json.dumps(report, allow_nan=False, indent=2)+"\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
