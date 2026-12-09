# `src/rebit/`: the roof of a cost on the circle of real qubit states

Every rebit number and picture of wave 4 comes from here. Conventions are those of
`explore/rebit/rebit.md` §1: `ρ = (I + zZ + xX)/2`, Bloch number `m = z + ix`, pure state
`P(θ)` at `m = e^{iθ}`, `f̂_ℓ = (1/2π)∫ f e^{-iℓθ} dθ`, and

    R_f(m) = min { Σ p_i f(θ_i) : p_i ≥ 0, Σ p_i = 1, Σ p_i e^{iθ_i} = m }.

## Use

```python
import sys; sys.path.insert(0, "src")
import rebit

rebit.roof("c3", 0.35 + 0.2j)        # -1.0: best of the methods
rebit.roof("c3", 0.35 + 0.2j, "lp")  # one method: "sdp", "lp" or "hull"
s = rebit.solve("q4", 0.3j)          # dict: value, lower, err_est, angles, weights, a, b,
                                     #       best_method, spread, by_method {name: Result}
th, p = rebit.ensemble("c4", 0)      # an optimal real ensemble, at most 3 atoms
w = rebit.witness("q4", 0.3j)        # a, b (y = a + Re(conj(b) e^{iθ})), e = min(f - y),
                                     # t = f - y - e on the circle, t_hat, q with t = |q|²
T = rebit.tiling("q4")               # {"faces": [{"corners": [...]}, ...], "chords": [[θ, θ', ok]]}
th, f = rebit.curve("ent")           # the sampled curve
my = rebit.TrigPoly.from_cos_sin(cos={2: 1, 4: 0.3}, sin={3: 0.1})   # any trigonometric cost
rebit.roof(my, 0.2 - 0.4j)
```

Costs (`rebit.COSTS`, keys `sq`, `c3`, `c4`, `q4`, `ent`): `costs.py`. A `TrigPoly` holds its
Fourier coefficients `(f̂_0, …, f̂_k)` exactly and evaluates `f, f', f''`; `Entropy` is
`h₂((1+cos θ)/2)` with `f, f', f''` in closed form (not a polynomial: no SDP).

## The three methods

| method | file | what it computes | output |
|---|---|---|---|
| `sdp` | `sdp.py` | min of `f̂_0 + 2Re Σ f̂_ℓ c_ℓ` over `c_0 = 1, c_1 = m, 𝕋_k(c) ⪰ 0` (size k+1), and the dual over `(a, b, Q ⪰ 0)` with `f − y = Σ Q`-diagonals (Clarabel, 1e-10) | atoms from the roots of a kernel vector of 𝕋 (Pisarenko), weights from the moments, then Newton on the optimality equations |
| `lp` | `lp.py` | LP over atoms on 2000 angles (HiGHS), 6 rounds of local grids 10× finer around the support | ensemble; dual variables = witness |
| `hull` | `hull.py` | Qhull of 4800 samples of `(cos θ, sin θ, f(θ))`, the lower facet over m, 5 rounds of local hulls 20× finer | the facet's corners and barycentric weights; its plane = witness |

Each method returns a `Result` (`common.py`): `upper` = cost of a real ensemble whose mean is
`m` to 1e-11 (otherwise `nan`), `lower` = `a + Re(conj(b) m) + min_θ(f − y)` for its witness (weak
duality; the minimum is found numerically, not certified). `solve` takes the smallest upper and
the largest lower bound; `err_est` is their difference plus rounding.

`closed.py` holds the seed's closed formulas (quadratics, the flat faces of cos 3θ and cos 4θ,
the entropy `F(|x|)`); nothing computes a roof from it. `twoatom.py` computes the best
two-atom ensemble (a minimum over chords through m).

## Domain

`|m| ≤ 1` (refused beyond `1 + 1e-12`, and non-finite m is refused); `|m| ≥ 1 − 1e-14` is treated
as a pure state, value `f(arg m)`. Costs: a key of `rebit.COSTS` or a `rebit.Cost`; anything else
is refused. `sdp` refuses the entropy. Tests: `test/rebit/` (`bin/light -- .venv/bin/pytest
test/rebit -q`).

## Scripts

- `run_table.py` → `runs/rebit/core/{roof.csv, methods.csv, checks.json, README.md}`
- `run_pictures.py` → `runs/rebit/core/pictures/<cost>.json` (tiling, curve, chosen states)
