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

---

# Round 2 (wave 7): response to `reviews/al-entropic.md`

Applied by Claude Opus 5.6. The status stays `draft`. No numbered statement changed. The proof of Statement 3 gained
two lines (minor 5); everything else is commentary, remarks and the text around the statements.

## M1: confirmed, applied with the proof tightened in two places

**The counterexample is right.** I proved `R_τ − R_f = ¾ τ ln(1/τ) + O(τ)` for `f = (z² − ¼)²` at `(√3/2, 0, 0)` step by
step and compared it with the review's text. Each displayed inequality holds: the tangent bound
`√(¾ − q) ≤ √3/2 − q/√3`; `1 − cos φ ≥ 2φ²/π²`; the square `½q² + √τ q/√3 ≥ −τ/6`; the free energy `½ τ ln(1/τ) + O(τ)`;
the density `πτ^{−3/4}`; the uniqueness of the optimal law. Two steps were too short, and I wrote them out:

- *Lower bound, integral over `z`.* The factor `R^{−1/2} = (1−z²)^{−1/4}` is unbounded at the poles. The text now says that
  it is bounded on `|z| ≤ ¾` and integrable up to the poles, where the exponential is already tiny.
- *Upper bound, choice of `z₀`.* The text now says that `τ` is small, that the means of `y` and `z` are 0, why `z₀` exists
  (the slope of `R` in `|z|` is `−1/√3` at ½) and why the cost is `O(τ)`.

Texts (i)–(iv) are in the node, with these changes of my own:

- (iii) "On the boundary of the hull it is false" is now "it can fail": it does not
  fail at every boundary point. For finitely many nondegenerate contacts, Statement 4(c),(d) give the coefficient `r − 1`,
  which is the heuristic's value, at every `ρ`, on the boundary of the hull too.
- (iv) "the second term also carries part of the rate" is now "can also carry", for the same reason.
- The same false claim stood in two more places. "On the sphere" gave `½` "for a contact circle"; it now names the band
  `z²` at `I/2` and lists the two-circle example with `¾`. "On the circle" called the `½` "the rule"; it now refers to the
  three cases.
- "What is not established" now says for which sets with mixed kinds or curves the rate is proved: the two examples and
  the band.

## Minor issues

| # | Action |
|---|---|
| 1 mixed example | **Proof confirmed and inserted.** Mean, cost, disjoint supports and density of the trial law, and all three pieces of the integral, rederived. The condition `τL ≤ 2` always holds for `τ < 1`, and `τL²` is bounded, so each piece is `O(τ^{(1+s)/2})`. The rate `(½ + s/2) τ ln(1/τ) + O(τ)` is now stated as proved in the text. The limits of the two pole masses stay numerical |
| 2 circle and sphere | Applied; I added the instance `z²(1−z)`, which is `≥ 0` on the sphere and vanishes on the equator and at one pole |
| 3 order-τ part | Applied |
| 4 contact curves | Applied |
| 5 attained values in 3(c) | Applied; the three inequalities rederived |
| 6 explicit circle form | Applied; it agrees with `rb-analysis`, Statement 3, and I rederived the repair weight `R(1−s)/(s(1−R))` and the density `π/h` |
| 7 "twice continuously differentiable" | Applied |
| 8 "infinitesimally twisted" | Applied, glossed from Def. 4.1 of the source. `C^{1,1}` is glossed as "differentiable, with **locally** Lipschitz gradient", which is what Prop. 3.4 assumes; the review had "Lipschitz derivative" |
| 9 missing source | Fetched from arXiv (v1, 31 pages) into `refs/carlier-2022-entropic-ot-rate-2206.03347/`: `paper.pdf`, `paper.txt`. I read Thm. 1.1, Def. 4.1, Prop. 3.4 and Remark 3.5 there, not the rest |
| 10 rank one | Applied, after the paragraph that follows the proof of Statement 3 |
| 11 `dag.md` | Not done here (orchestrator's) |
| 12 line 52.6 pt too wide | Fixed. The line was in "Check (numerical)", at the path of the data file, not in "Closest prior results" |

"The two standards": a clause now explains Laplace's method and lower semicontinuity. The suggested reorganisation around
one principle ("every field gives a lower bound") is declined for this round: the review does not ask for it, and it would
restate the node.

## Checked, and how

- **My own numerics**, `scratch/w7-al-entropic/examples.py` (output `examples.out`; floating point; imports nothing from
  `src/`, `test/` or the reviewer's script; Simpson's rule in the logarithm of the distance to the contact). For
  `τ = 10⁻²` to `10⁻¹²` it computes the lower bound with the proof's field, `R_τ` itself, and the cost of the proof's trial
  law.
  - *Two circles.* `(R_τ − R_f)/τ − ¾ ln(1/τ)` tends to 0.299, between the bounds' 0.191 and 1.291. The local slope is
    0.75000, that of the free energy 0.50000. `(½ − z₀)/√τ` tends to 0.250. The pointwise inequality of the lower bound holds on a grid
    of 2001 × 1001 points for nine values of `τ`.
  - *Mixed example*, `s = 0.2, 0.5, 0.8`: local slopes 0.60000, 0.75000, 0.90000; the three bounds on the pieces hold at
    every `τ`.
- **The node's tests**, rerun without `--write-runs`, so `runs/al-entropic/` is unchanged: `check_al-entropic.py` 0 failures,
  `check_al-entropic_w5.py` all checks passed. The summary, the full output and the wave-5 file differ from `runs/` only
  in commit, command and run-time lines. The outputs are in `scratch/w7-al-entropic/rerun/`.
- **Compiled** in `scratch/w7-al-entropic/` inside a copy of `nodes/main.tex`: no error, no undefined reference, no overfull
  line in this node.

**Not checked.** The conjecture; the heuristic coefficient in the interior of the hull; the qutrit torus. The two examples
now rest on two readings from the same model family (the reviewer, Opus 5.6, and this one, Opus 5.6); a reader from
another provider has not seen them. No tracked test covers the two-circle example, because `test/al-entropic/` was not
mine to change; `examples.py` could be moved there.
