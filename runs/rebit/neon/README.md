# Rebit convex roof — Neon geometric curve implementation

## Method

We compute the rebit convex roof $R_f(m)$ directly from the geometry of the 3D space curve
$\Gamma(\theta) = (\cos\theta, \sin\theta, f(\theta))$, with no convex-hull library, no
LP/SDP/general optimisation solver, and no closed formula for any roof. Dependencies are
restricted to `numpy` and `scipy.optimize.brentq` (1D scalar root finder).

By Carathéodory's theorem in the plane, every interior point $m = z + i x$ ($|m| < 1$) attains
$R_f(m)$ on either a **chord** (2 atoms) or a **triangle** (3 atoms) whose planar convex hull
contains $m$; on the boundary $|m| = 1$, the unique ensemble is the point mass at
$\theta = \arg(m)$ with value $f(\theta)$ and error $0$.

For each interior point $m$:

1. **Global + local chord search (`_solve_best_chord` in `src/rebit-neon/solver.py`).**
   Every chord through $m$ is parameterised uniformly by its direction angle $\alpha \in [0, \pi)$,
   which gives exact endpoints $\theta_1 = \alpha + \arcsin d$, $\theta_2 = \alpha + \pi - \arcsin d$
   (with $d = \operatorname{Im}(m e^{-i\alpha})$), weights $p_{1,2} = \frac{1}{2} \pm \frac{\operatorname{Re}(m e^{-i\alpha})}{2\sqrt{1 - d^2}}$,
   and derivative
   $H'(\alpha) = 2 p_1 p_2\bigl[f'(\theta_1) + f'(\theta_2) + \frac{d}{\sqrt{1 - d^2}}(f(\theta_1) - f(\theta_2))\bigr]$.
   This avoids the $O((1 - |m|)^{-1})$ angular compression near $|m| = 0.99$. We evaluate $H$ and
   $H'$ on `n_alpha = 512` directions, refine every discrete local minimum and upward crossing of
   $H'$ via `brentq` on $H'(\alpha) = 0$ (with golden-section search as a derivative-free
   safeguard), and construct the exact bitangent plane $y_{\text{chord}}$ at $(\theta_1^*, \theta_2^*)$.
   If the verifier certifies $\min_\theta(f - y_{\text{chord}}) \ge -10^{-11}$, the chord is
   globally optimal and we stop.
2. **Coarse global triangle search (`_coarse_triangle_search`).**
   Otherwise, we find the exact minimum over all $\binom{G}{3}$ triangles containing $m$ on a
   $G = 1009$-point uniform circle grid (prime, so never accidentally aligned with $\pi/3$ or
   $\pi/4$) by geometric vertex swapping: starting from a triangle straddling $m$, fit the plane
   $y$ through the 3 vertices, find the grid point minimising $f - y$, and swap it into the
   triangle while keeping $m$ inside. Each swap strictly decreases the height (or the plane tilt
   when $m$ lies on an edge) and terminates when $y \le f$ on all $G$ grid points.
3. **Continuous tritangent refinement + self-healing (`_refine_triangle`).**
   Given the coarse triangle, we iteratively fit its interpolating plane $y$ and move each of the
   3 vertices to the exact local minimum of $f(\theta) - y(\theta)$ (`brentq` on $f' - y' = 0$
   plus golden-section safeguard), damping only if $m$ would exit the triangle. Because the plane
   interpolates $f$ near tangency, the plane error is $O(\epsilon^2)$ and refinement converges
   quadratically in ~3 iterations. Finally, the adaptive verifier checks the resulting plane; if
   any violation below $-10^{-11}$ is found anywhere on $[0, 2\pi)$, the violating angle is
   swapped into the triangle and refined again (self-healing loop).

## Why the search cannot miss the optimum, and how `err_est` is obtained

A finite initial grid (`n_alpha = 512`, `n_grid = 1009`) could in principle miss a narrow dip
smaller than the grid spacing. To eliminate silent misses, **every interior output is verified**
by an adaptive interval branch-and-bound checker (`verify_supporting_plane` in
`src/rebit-neon/verify.py`) that computes a lower bound $g_{\min}^{\mathrm{LB}} \le \min_{\theta \in [0, 2\pi)} (f(\theta) - y(\theta))$:

- For each interval $[u, v] \subset [0, 2\pi)$ (starting from `n_init_verifier = 512` intervals
  with `0` and `pi` as exact nodes for `ent`), we compute exact interval bounds on $f''(\theta)$
  (uniform Fourier bound $\sum n^2 \sqrt{a_n^2 + b_n^2}$ for trigonometric polynomials; exact
  monotonicity of $f''(\theta) = -\cos\theta \log_2|\tan(\theta/2)| - 1/\ln 2$ in
  $\operatorname{dist}(\theta, \pi\mathbb{Z})$ for `ent`).
- Wherever $f'' - \|b\| \ge 0$ (which automatically holds on small intervals around the
  `ent` cusps $\theta \in \{0, \pi\}$ where $f'' \to +\infty$), $g = f - y$ is convex on $[u, v]$,
  so the intersection of the endpoint tangents is a valid lower bound.
- Elsewhere, with finite upper bound $K = \max(0, \sup_{[u,v]} f'' + \|b\|)$, the quadratic
  underestimator $\ell(\theta) + \frac{K}{2}(\theta - u)(\theta - v)$ yields an exact closed-form
  lower bound on $[u, v]$.
- Active intervals with lower bound below $\text{UB} - \text{cert\_tol}$ (`cert_tol = 1e-13`) are
  bisected until $\text{UB} - g_{\min}^{\mathrm{LB}} \le 10^{-13}$.

For every probability measure $\mu$ with $c_1(\mu) = m$,
$$y(m) + g_{\min}^{\mathrm{LB}} \;\le\; \int f\,d\mu \;\le\; H(m),$$
so the reported `err_est` is
$$\text{err\_est} = \max\bigl(0,\; -g_{\min}^{\mathrm{LB}}\bigr) + |H(m) - y(m)| + 10^{-14}\bigl(1 + |H(m)| + \|b\|\bigr).$$
Because all arithmetic is IEEE-754 `float64`, these bounds are **numerical** (not exact-arithmetic
certified). In addition, `test_convexity_and_self_healing_on_high_degree_cost` verifies that even
from a deliberately coarse initial search (`n_alpha = 17, n_grid = 19`), the self-healing loop
recovers the exact optimum to $< 10^{-11}$.

## Parameters, command, commit, and runtime

All numbers below come from `runs/rebit/neon/run_meta.json` and `runs/rebit/neon/analysis.json`.

- **Git commit (`git rev-parse HEAD`):** `2979a3fc3cd810e96a1bd788caa71a7826f6def2`
- **Generation command:** `bin/light -- .venv/bin/python src/rebit-neon/run_roof.py`
- **Analysis command:** `bin/light -- .venv/bin/python src/rebit-neon/analyze_table.py`
- **Test command:** `bin/light -- .venv/bin/pytest test/rebit-neon` (31 passed in 8.55 s)
- **Parameters:** `n_alpha = 512`, `n_grid = 1009`, `n_init_verifier = 512`, `cert_tol = 1e-13`, `weight_drop_tol = 1e-9`
- **Total runtime:** `34.15 s` for `2885` rows (`577` points $\times$ `5` costs), `0` unconverged verifications.

| cost | pts | time (s) | bdry / chord / tri | max `err_est` | worst plane viol. (B&B) | worst 100k-grid viol. (sample) | max diff vs closed formula |
|---|---:|---:|---:|---:|---:|---:|---:|
| `sq` | 577 | 1.79 | 48 / 529 / 0 | `1.339e-13` | `9.642e-14` | `1.088e-31` | `9.992e-16` |
| `c3` | 577 | 7.12 | 48 / 237 / 292 | `1.956e-13` | `9.794e-14` | `0.000e+00` | `3.844e-15` |
| `c4` | 577 | 7.90 | 48 / 205 / 324 | `2.546e-13` | `9.556e-14` | `8.882e-16` | `4.607e-15` |
| `q4` | 577 | 12.46 | 48 / 208 / 321 | `2.737e-13` | `1.051e-13` | `0.000e+00` | — |
| `ent` | 577 | 4.87 | 48 / 529 / 0 | `1.165e-13` | `9.151e-14` | `8.077e-31` | `7.772e-16` |

Across all 2,885 rows (`analysis.json`):
- Weight-sum error $\le 1.11 \times 10^{-15}$.
- Mean reconstruction error $|\sum_i p_i e^{i\theta_i} - m| \le 5.46 \times 10^{-15}$.
- Value reconstruction error $|\sum_i p_i f(\theta_i) - \text{roof}| \le 1.87 \times 10^{-14}$.
- All error bounds are $\le 2.74 \times 10^{-13}$, roughly six orders of magnitude tighter than the
  `1e-7` / `1e-6` agreement targets.

## Domain of validity

`solve_rebit_roof(cost, m)` accepts finite complex $m$ with $|m| \le 1$ (roundoff tolerance
$10^{-12}$ on the unit circle) and any $C^1$ `CostFunction` supplying sound interval bounds on
$f''$. Inputs with $|m| > 1 + 10^{-12}$, non-finite $m$, non-numeric $m$, non-positive Fourier
frequencies, or invalid intervals raise `ValueError` / `TypeError` (tested in
`test/rebit-neon/test_rebit_neon.py`).
