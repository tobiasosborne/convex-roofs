# Rebit roofs from affine lower bounds

Run `bin/light -- .venv/bin/python -B src/rebit-astra/table.py` from the repository root. The command writes the CSV, reads it back to check the ensembles and the hand formulas, and writes the findings. Its base commit at launch was `268042dfd909d807a7b73f4f92c295f70a1e92cd`. The worker sources were present as local files in the shared checkout. Generating the CSV took 15.971 seconds with Python 3.12.3, NumPy 2.3.5 and SciPy 1.17.0 under `bin/light`.

- `astra_dual.py` SHA-256 `f9fb61b66f2681f477a1597893aa147094ce3f24c420070e024952b2e6549ee6`
- `table.py` SHA-256 `d82b6738760dd4f62d61831139f3e1a3828f188fbf0eb803aef938f009672e0b`
- `findings.py` SHA-256 `e4a3f23d6c46a04e3d47913722b7b3e857b750bf349a565de7b74a72b92e33e0`

## From a plane to an ensemble

The programme maximises `a + b z + c x` under the sampled inequalities `a + b cos θ + c sin θ ≤ f(θ)`. It begins with 64 equally spaced angles for the five costs and the radial direction of the query. The finite linear programme uses HiGHS dual simplex with primal and dual feasibility tolerances of 1e-10. Its positive multipliers identify a first set of possible contacts. The solver tries the unmodified plane, polishes a three-contact plane by enforcing equality of value and slope, or rotates a two-contact chord through the requested mean until the plane agrees with both endpoint slopes. It solves a small linear programme for the probabilities at these angles. A failed trial supplies further cuts from the circle check or the local minima of the residual. Each row is solved independently. At a pure state the circle point alone realizes the mean.

## How the error is estimated

Write `g = f − a − b cos θ − c sin θ`. An interval of half-width `h` and midpoint `t` has the lower bound

```
g(θ) ≥ g(t) − |g'(t)| h − K h²/2
```

whenever `g'' ≥ −K`. For the polynomial costs, summing the amplitude of each residual harmonic times the square of its frequency gives such a `K`. For entropy, `f' = sin θ atanh(cos θ) / ln 2` and `f'' = (cos θ atanh(cos θ) − 1) / ln 2` away from the poles. The first derivative extends continuously across them, so the lower curvature bound `−1/ln 2` integrates across them too. Adding the length of the affine slope bounds the negative curvature of the residual. All initial intervals cover the full circle. Bisection continues on every unresolved interval until its entire residual meets the requested lower threshold or a violating sample is located. The minimum accepted interval bound shifts the plane's constant to give the lower roof endpoint `L`. The basic stopping scale is 6e-12 times one plus the cost bound, with an additional scale-dependent floating-point pad.

The full weight solution is normalised and has cost `V₀`. If its actual mean differs from the requested interior mean by `δ`, mixing in a fraction `s = δ / (δ + 1 − |m|)` of a correcting ensemble brings the mean to `m`. Its required mean is at most `1 − |m|` away from `m`, hence inside the disc. Bounding its cost by the circle cost bound gives one upper endpoint. The bound on `δ` includes roundoff. At the rim a tangent in the angular direction and a sufficiently large outward radial slope give a global supporting plane, using `1 − cos u ≥ 2u²/π²` for `|u| ≤ π`. An antipodal pair supplies the upper bound when the input lies within 64 machine epsilons of the rim. It also provides a fallback if exchange stalls and the opposite weight is below the output threshold.

A second upper endpoint uses a uniform slope bound to avoid division by a small distance to the rim. Let `M ≥ |f|`, `D ≥ |f'|`, `f'' ≥ −K₀` and `B = (K₀ + D)π²/4`. At any contact θ of an optimal interior plane, its tangential slope is `f'(θ)`. Write its radial slope as `v`. The antipodal constraint gives `v ≥ −M`. There is a second distinct contact since the mean is interior. At that contact, compare the optimal plane with the global supporting plane at θ of radial slope B and the same tangent. Their difference is `(B − v)(1 − cos u) ≥ 0`, so `v ≤ B`. Thus the optimal gradients have length at most `H = hypot(max(M,B), D)`. Applying the optimal plane at the requested interior mean to the ensemble gives `R(m) ≤ V₀ + Hδ`. For entropy, `atanh(t) ≤ t/√(1 − t²)` gives `D = 1/ln 2`. We take the smaller upper endpoint, then add a floating-point pad.

The reported value `V` is the weighted cost of the listed atoms after discarding weights below 1e-09 and renormalising. Its numerical error estimate is `max(|V − L|, |U − V|)`, so any change in price due to dropping atoms is included. The circle enclosure and the mean correction are inequalities in exact arithmetic. The implementation uses double precision with explicit roundoff allowances, so these are numerical error estimates under the repository's standard. No cross-implementation data enters the solve or the checks.
