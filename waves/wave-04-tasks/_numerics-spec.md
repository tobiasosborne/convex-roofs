## The numerics of the first showing: the common specification

Three implementations compute the same table, each from this statement alone, sharing no code:
`core` (Opus, `src/rebit/`), `astra` (Astra, `src/rebit-astra/`), `neon` (Neon, `src/rebit-neon/`).
The test `test/rebit/test_agree.py` compares them.

**The problem.** For a real function `f` on the circle and a complex number `m` with `|m| ≤ 1`,

  R_f(m) = min { Σ_i p_i f(θ_i) : p_i ≥ 0, Σ_i p_i = 1, Σ_i p_i e^{iθ_i} = m }

(minimum over finite ensembles on the circle; equivalently over all probability measures `μ` with
`∫ e^{iθ} dμ = m`). Geometrically `R_f` is the lower boundary of the convex hull of the space curve
`θ ↦ (cos θ, sin θ, f(θ))`, read at the point `(Re m, Im m)`. At `|m| = 1`, `R_f(e^{iφ}) = f(φ)`.

**The five costs** (exact; `θ` in radians; `h₂(p) = −p log₂ p − (1−p) log₂(1−p)`, `h₂(0) = h₂(1) = 0`):

| key | f(θ) |
|---|---|
| `sq` | cos²θ |
| `c3` | cos 3θ |
| `c4` | cos 4θ |
| `q4` | 0.1 cos θ + 0.4 cos 2θ + 0.3 sin 2θ + 0.5 cos 3θ − 0.2 sin 3θ + 0.6 cos 4θ + 0.25 sin 4θ |
| `ent` | h₂((1 + cos θ)/2) |

**The points.** `m = r e^{iφ}` with `r ∈ {0, 0.1, 0.2, …, 0.9, 0.95, 0.99, 1}` and
`φ = 2πj/48`, `j = 0, …, 47`; for `r = 0` only `j = 0`. That is 1 + 12·48 = 577 points per cost.

**The output.** `runs/rebit/<impl>/roof.csv`, one row per (cost, point), header line exactly

  cost,r,j,re_m,im_m,roof,err_est,atoms

`roof` with at least 12 significant digits; `err_est` your honest bound or estimate of
|roof − true value| (a number); `atoms` an optimal ensemble as `angle:weight` pairs separated by
`;` (angles in [0, 2π), weights summing to 1, weights < 1e-9 dropped), or empty if your method
does not give one. Next to it `runs/rebit/<impl>/README.md`: the method, its parameters, the exact
command, the commit it ran at (`git rev-parse HEAD`), the run time, and how `err_est` was obtained.

**Agreement asked for:** |difference| ≤ 1e-7 for `sq`, `c3`, `c4`, `q4`; ≤ 1e-6 for `ent`. If your
method cannot reach that, say what it reaches and why; do not hide it.

**Do not use** any closed formula for a roof in the computation (the closed formulas are claims to be
checked, not inputs). You may of course compare against them afterwards and report it.
