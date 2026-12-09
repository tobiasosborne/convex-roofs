# al-entropic — author's response (wave 5)

Author: Claude Opus 5.5 (the wave-3 author's provider). Applies `reviews/al-entropic-attack.md`
(an Opus attack by hand, stopped "Unfinished"), does its check (i) (an independent qubit solver),
checks its finding F1 numerically on a qubit, and adds "On the circle" and "On the sphere". Status
stays `draft`, not yet reviewed.

## Findings → action

| # | Finding (attack) | Action |
|---|---|---|
| F1 | False prose: "the free-energy term gives the rate, the relative-entropy term is the selection problem" and "the coefficient is half the number of real directions with quadratic rise" fail when the contact set mixes kinds (qutrit torus + points, by hand) | **applied, and confirmed numerically on a qubit.** Both claims are now restricted to contacts of one kind, where they hold (isolated points: (c),(d) make the relative-entropy term O(τ); the band: it is 0). New paragraph after Statement 4 with the qubit form of the counterexample, `f = min(z², 2(1−|z|))` at Bloch `(0,0,s)`: rate `(½ + s/2)τ ln(1/τ)` (local slopes 0.750, 0.600 at s = 0.5, 0.2 down to τ = 10⁻⁷), free energy only `½τ ln(1/τ)`, north-pole mass → s. The closing remark "Is this the natural form?" and "What is not established" amended. The qutrit torus itself was not computed |
| F2 | Statement 3(c) rests on Prokhorov; the remark's "Riesz" alternative is not enough alone; a finite-dimensional proof exists | applied: 3(c) restated and reproved by the attack's argument (perturbed cost `f − εg`, optimal ensembles of at most r²+1 rays, compactness of finitely many rays and weights). The statement now says: `∫f p_τ → R_f`; every limit point of `∫g p_τ` lies between the least and largest `∫g` over optimal laws; weak limits are optimal; unique optimum ⇒ convergence. "Such limits exist" is dropped (it needs Prokhorov; noted as not used) |
| F3 | `rf-duality` cited as "Statement 1" for attainment, ≤ r² rays, the optimal witness and the contact criterion | applied: attainment → Statement 1(c) (r²+1 rays; the node never needs r²); optimal witness with `e(H)=0` → Statement 3; contact criterion → Statement 3(a). Head, Statement 3 step ⟨2⟩1, Statement 4 (statement and step ⟨1⟩2), Statement 5 step ⟨1⟩3 |
| F4 | Conjecture remark: "the missing step is a proof that K_τ stays bounded" is inaccurate; K_τ is unbounded when the minimiser has a zero weight (three-ray qubit example) | applied: the heuristic now says it needs every `w_i > 0`, gives the example (the conjecture still holds there via 3(c)), and keeps "K_τ bounded" as the missing step only for positive weights; also notes that mixed kinds need a first selection, as on the circle |
| F5 | Statement 2(a) step ⟨1⟩1: "∫q ln q is finite" because q ln q ≥ −1/e is a wrong reason | applied: finite by assumption, well defined because q ln q ≥ −1/e |
| F6 | `D = Rτ − Rf` clashes with D(·‖·); stale labels "3(a) bound", "3(b) bound", "H5 constant"; docstring numbering; opening sentence "twice as large for a corner as for a smooth cost" | applied: excess is `E` in the node, the script and the summary; labels now "4(c) bound", "4(d) bound", "c-minus of 4(d)"; docstring and comments renumbered; opening sentence restricted to isolated (nondegenerate) contacts. The script now writes to `scratch/al-entropic/` unless `--write-runs`; rerun with `--write-runs`: every number identical to wave 3, only labels and the commit hash changed (diff in `scratch/al-entropic/`) |
| F7 | Statement 5(b): "same roof" is wrong as functions | applied: "the same roof value 0 at I/2, the same contacts and the same optimal laws there (their roofs differ as functions)" |
| U(i) | Unfinished: a qubit solver independent of the author's | done: `test/al-entropic/check_al-entropic_w5.py` (below) |
| U(ii) | Unfinished: qutrit solver for phase-invariant costs | not done (not asked); F1 was checked on the qubit instead |
| U | Unfinished: Statement 2(c) never checked numerically | done in the new check (the field is at most 0.21 of the bound) |

## Every statement changed

- **Statement 3(c)**: restated (F2). Stronger in one way (the interval for every continuous `g`, the
  convergence of `∫f p_τ`), weaker in one (existence of weak limits no longer asserted). Same
  consequences for optimality of limits and convergence under uniqueness.
- **Statement 5(b)**: wording only (F7).
- Statements 1, 2, 3(a),(b),(d),(e), 4, 5(a) unchanged. The conjecture unchanged; its heuristic
  corrected (F4).
- **False in wave 3** (prose, no numbered statement): the rate/selection split and the "half the
  number of directions" rule for mixed contact sets (F1). Strongest true form now in the node:
  both hold for contacts of one kind; for mixed kinds the coefficient depends on the state
  (numerical example), with a heuristic formula that `rb-analysis`, Statement 4, proves on the circle.

## Added: "On the circle"

`rb-analysis`, Statement 2 is Statement 2 here with the uniform law on the circle as reference (Gibbs
density, von Mises law at f = 0). Its Statement 3 is Statement 3(a),(d): an arc instead of a cap,
repair by a rim point instead of κ, entropy price `τ log(π/h)` against `2(r−1)τ ln(1/h)` (one real
dimension against 2(r−1)). Rates on the circle: Lipschitz `τ log(1/τ)`, smooth with quadratic contacts
exactly `½τ log(1/τ)`. **Where the circle's ½ sits:** it is the one-direction case of the rule; at
r = 2 the general Lipschitz rate `2τ ln(1/τ)` (sharp) is four times it, the smooth isolated rate
`τ ln(1/τ)` twice it, and it equals the sphere's rate for the band `z²` (contact circle, one rising
direction). The general bounds do not apply verbatim (different reference law; the rebit roof can
exceed the qubit roof, `rb-real` Statement 1). On selection the circle is ahead: `rb-analysis`
Statement 4 proves the two-step selection (first `min Σ w_j/d_j`, which is the rate and depends on m
for mixed orders; then relative entropy to the Laplace widths `A_j`), i.e. the conjecture in one
dimension plus the first stage that F1 shows is needed.

## Added: "On the sphere"

At r = 2 the node is the sphere: rates 2, 1, ½ and (numerically) ½ + s/2 for corner, isolated
quadratic, contact circle and the mixed example. What the sphere adds is contact sets of different
dimension. `qb-cooling` does not exist and is not cited. Nothing for r ≥ 3 from the qubit.

## Checked, and how

- `bin/light -m 6 -- .venv/bin/python test/al-entropic/check_al-entropic_w5.py --write-runs` →
  `runs/al-entropic/al-entropic-w5.txt`, all checks pass, about 20 s. (i) full three-component field,
  two sphere quadratures (4·10⁶ and 10⁷ points), f = 1 − x² at Bloch (0.3, 0.2, 0.4): roof 0.2 from
  `rf-ratio` (= |x̂×r|²; grid dual LP 0.20013), gap `(y−0.2)²+(z−0.4)²`; at τ = 0.1 … 0.002 the bounds of
  2(c), 3(a) (minimised over h), 3(e)(ii), 4(b) both sides hold; local slope of E/τ → 1.002 (r−1 = 1);
  grid errors ≤ 2·10⁻¹⁶, mean residuals ≤ 3·10⁻¹⁵. (ii) the mixed example (above), first by the full
  solver (transverse field 2·10⁻¹⁸), then in one variable with panels graded at the equator and poles.
- `bin/light -- .venv/bin/python test/al-entropic/check_al-entropic.py --write-runs`: failures 0;
  numbers identical to wave 3.
- F2's proof, F4's example (unique optimal law 0.65/0.35, Q_y excluded by its y component) and the
  rates quoted from `rb-analysis` Statements 2–4 re-derived or read line by line.
- The node compiles inside a copy of `nodes/main.tex` (`scratch/al-entropic/main.tex`), no errors.
