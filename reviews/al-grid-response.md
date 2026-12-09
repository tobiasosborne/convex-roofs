# al-grid — author's response (wave 5)

Author: Claude Opus 5.5 (the wave-3 author's provider). No attack file exists (the wave-3 attack was
cancelled before it wrote anything), so this is a self-attack: every step reread, the qubit and
qutrit cases rerun, the boundary `h² = λ_min` and Statement 5 checked, and the circle and sphere
readings added. Status stays `draft`, not yet reviewed.

## Findings → action (one line each)

| # | Finding (self-found) | Action |
|---|---|---|
| 1 | Header cited `rf-duality`, Statement "Graph, witnesses and optimal laws", and `rf-continuity`, Statement "Continuity in the state and in the cost": no statements with these titles exist | applied: now `rf-duality` Statement 1(b),(c) and 3(d); `rf-continuity` Statement "The roof is Lipschitz in the Bures distance" and its proof, step ⟨1⟩6 |
| 2 | After Statement 2, the sharp bound `osc f/λ_min` was credited to "`rf-duality` (first statement)"; it is Statement 3(d) | applied |
| 3 | Remark on nearly singular states cited "`rf-continuity` (Statement, Lipschitz case)" | applied: exact title, and the Lipschitz hypothesis it needs stated |
| 4 | Remark on the two qubit roofs cited "`rf-continuity`, first proof"; there is one proof | applied |
| 5 | Statement 1, qubit part: "every λ < h²" includes values no qubit state has when `h² > ½` | applied: `0 ≤ λ < h²`, `λ ≤ ½` (also in step ⟨1⟩3) |
| 6 | Step ⟨1⟩7, ⟨2⟩2 used `s₀² ≤ arcsin(h_j)²` multiplied by `κ_f + 2b` without its sign | applied: H4 now notes `κ_f ≥ 0` (π-periodic second derivative cannot be negative throughout), and the step uses it |
| 7 | Statement 4: "projectors are rational" holds only in the fixed basis of `V` | applied |
| 8 | Carrijo et al. cited as "p. 3, Eqs. (4)–(6)"; (5)–(6) are on p. 4; the global search is their Step 2 (MATLAB GlobalSearch) | applied, read in the local copy |
| 9 | Statement 5: the boundary case `h² = λ_min` (p = ½) was stated but not checked, and the text did not say that what fails is the formula, not a theorem | applied: boundary sentence ("the largest gap any upper bound can have"), "the formula fails; Statement 3(a) stays valid"; the check now tests U − R = osc f at p = ½ |
| 10 | Test bug: the repair of Statement 3(b) used the grid's maximum of `f` in place of `max f` over all rays (Fibonacci grids miss the poles) | applied: true `max f`; result unchanged at the printed precision |
| 11 | Test wrote to `runs/` unconditionally | applied: `scratch/al-grid/` by default, `--write-runs` for `runs/al-grid/` |
| 12 | Statement 1 for `r ≥ 3` was only checked at one diagonal state | applied: 30 random non-diagonal qutrit states with `λ_low > h²`, two chart grids, all feasible |
| 13 | Missing "On the circle" | applied: see below |
| 14 | Missing "On the sphere" | applied: two points the circle does not show |

The dag claim "without `h² < λ_min` the lower end can exceed the upper" is **true** (Statement 5)
but is a statement about the formula of Statement 2(c), whose denominator changes sign; it says
nothing about the roof. Recommended dag wording: "without `h² < λ_min` the formula fails: its lower
end can exceed U (two-pole grid), and at `h² = λ_min` the gap U − R can equal `osc f`".

Nothing in the node turned out false. No statement of the node changed its content except the
range of λ in Statement 1 (item 5) and the added sentences of Statement 5 (item 9).

## Added: "On the circle"

Read with real rays and real symmetric witnesses, the proof goes through unchanged (our reading,
not reviewed separately). For the regular grid of G Bloch angles: covering radius `sin(π/2G)`,
`1 − 2h² = cos(π/G) = r_G` and `λ_min − h² = (r_G − |m|)/2`, so Statement 1 is the feasibility
condition of `rb-toeplitz`, Statement 5, and Statement 2(d) is **exactly** its grid estimate
`((2π/G)²/8)(B + osc f/(r_G − r₀))`, constant included, with `osc f` improvable to `M_G − V_G`.
Two different proofs (primal rounding there, dual steepness here) give the same constant. In its
sharp example (`cos²θ`, `m = 0`, `G = 4j+2`) the a priori bound is `(1 + ½cos(π/G))(π/G)²` against
the true `sin²(π/G)`: too large by a factor tending to 3/2. The density row (`M⁻²`) has no
counterpart here. Check: `test/al-grid/check_al-grid_circle.py` → `runs/al-grid/al-grid-circle.txt`
(four polynomial costs of `src/rebit` at four interior Bloch numbers, G = 6 … 1026, against the
rebit roof of `src/rebit`, i.e. `rb-numerics`; all checks pass).

## Added: "On the sphere"

(1) A grid on the circle has covering radius at least `1/√2` on the sphere (the points `±ŷ`), so
Statement 2 never applies to it, and its value bounds the rebit roof, which can exceed the qubit
roof (`rb-real`, Statement 1 and its opening example); Statement 5's two-pole grid is the smallest
such grid. (2) For the costs of the check the grid value converges faster on the sphere (fitted
orders 3–4 in h, from `runs/al-grid/al-grid-summary.txt`) than on the circle (exact order h² in the
sharp example); the explanation (contact set a whole circle on the sphere, two points on the circle)
is marked as a heuristic.

## Checked, and how

- `bin/light -- .venv/bin/python test/al-grid/check_al-grid.py --write-runs`: ALL CHECKS PASSED
  (7 s); the summary is identical to the wave-3 run except its header line and the new boundary and qutrit lines.
- `bin/light -- .venv/bin/python test/al-grid/check_al-grid_circle.py --write-runs`: ALL CHECKS PASSED (3 s).
- Scratch attack `scratch/al-grid/attack_qutrit.py` (seed 5): four random non-diagonal qutrit
  states with `λ_min > h²` and random quadratic costs on three chart grids: the grid dual's
  steepness is below `b_*`, and every lower end is below the finest grid value. Not a node check.
- By hand: every step of the proof, including the constants of Statement 5 (`U − √2 + √2(1−p)/(½−p)
  > U + √2`), the qutrit ensemble `√(3ρ)u_k`, `κ_f = 16` and `κ_f = 8`, and the circle algebra above.
- The node compiles inside a copy of `nodes/main.tex` (`scratch/al-grid/main-al-grid.tex`), no warnings.

## Unresolved (unchanged, in the node's last remark)

Whether `1/(λ_min − h²)` can become `1/λ_min`; whether some bound on `U − R` uniform in `λ_min`
holds; whether Statement 1's condition is close to necessary for `r ≥ 3`.
