# manycopy/web: the explainer "Copies are sites"

One page with ten sections of demos on the many-copy results of wave 6: copies are sites of a two-leg ladder,
preparing them one at a time is mean field, and what a joint preparation saves is a binding energy.
The source is `index.html` with modules in `js/`. The build makes one self-contained file,
`print/out/artifacts/manycopy-explainer.html`, with fonts, data and script inlined.

## Build, test, check

From the repository root:

```sh
node manycopy/web/build.mjs data      # regenerate js/data.mjs from runs/mc-*/ (only when the runs change)
node manycopy/web/build.mjs           # write print/out/artifacts/manycopy-explainer.html
node --test test/manycopy/*.test.mjs  # 62 tests (a bare directory argument fails under node 24)
node print/check/single.mjs print/out/artifacts/manycopy-explainer.html
bin/light -- .venv/bin/python scratch/manycopy-web/final.py   # pictures into manycopy/web/shots/
```

The build needs `.venv/bin/pyftsubset` to subset the fonts. Its warning "FFTM NOT subset" is harmless.
The bundler wraps each module in a function and rewrites only `import { … } from "./x.mjs"` and
`import * as X from "./x.mjs"`. It refuses any other import form, and the page refuses outside URLs.

**Where things live.** Each demo has two modules:

- a maths module with no drawing code (`ladder`, `meanfield`, `plane`, `renyi`, `fluct`, `bosons`, `chain`, `flags`), built on `num.mjs`;
- a view module (`view-*.mjs`) that only draws and handles input.

`data.mjs` is generated: it holds the fields read from the run files, each with its source file and
commit. Nothing on the page is typed by hand, with two exceptions:

- quotations of proved statements;
- the table of literature sizes in §10, quoted from `nodes/mc-meanfield.md` and marked "not computed here".

**Rounding.** A displayed bound is rounded outwards: lower bounds down, upper bounds up
(`down` and `up` in `fmt.mjs`). Exact values carry their formula beside the decimal. Other
decimals are rounded to nearest and marked ≈ where they stand next to a bound.

## The demos

| § | Demo | What it computes, and how | Source |
|---|---|---|---|
| 1 | The ladder | The dial of mc-ladder: two copies of the house state ρ_s, the two middle product atoms rotated into each other by an angle *t* (it opens at *t* = 0, the product preparation). For each atom, the Schmidt weights of a 4×4 real amplitude give the on-site entropies, the leg entropy and *T* = Σ*S_j* − *s*. An atom of weight 0 (at *s* = 1, *t* = π/4) is drawn as an empty box and left out of every average. The averages are compared with the least price 2*F*(*s*). | mc-ladder St. 1–4, 9; `runs/mc-ladder/examples.json` |
| 2 | Sites, not particles | The fair bit read in order (four free product atoms) against reading the swap sign first (½ bit per block). Each atom is shown with its weight beside its price. Entropies are computed from the atoms. | mc-ladder St. 10, sh-reference |
| 3 | Mean field on a complete graph | For *J Z⊗Z* on *n* sites at one-site value *m*: the single product power; the best mixture of powers (a lower convex envelope over magnetisations, also by the dual over breakpoint slopes); the true minimum *J*(*M*² − *n*)/(*n*(*n* − 1)). The prescribed one-site state σ = (I + *mZ*)/2 and the product mixture that attains the envelope are printed under the figure. Then the gap against the proved bound ‖*h*‖·min{2, 6(2 + √2)/*n*}, on a log scale with a separate row for an exact zero. | mc-meanfield St. 1; `runs/mc-meanfield/checks.json` |
| 4 | Same marginals, different correlation | Builds RM(1,3) by GF(2) elimination, then the two eight-rung code states (the second with Hadamards off an information set). Compares the reduced states on any chosen rungs, entry by entry, and gives the entropies of Alice's chosen sites; on the telling four it lists the even-parity words the code shows there. | mc-meanfield St. 2 |
| 5 | The one-rung test, then two rungs | Upper: the least slack over orientations, *H*(μ) − (Σ√μ)² − log₂3 + 3, on the triangle of Schmidt triples for the qutrit isotropic state at *f* = 8/9; its four zeros; the slack along the proof's curve. Lower (Fig. 6b): the two-rung test of Statement 3a. An 81-amplitude real vector cos θ·*c*⊗*c* + sin θ·*y*, with *c* the aligned (2/3, 1/6, 1/6) pair and *y* one of three directions (entangle the rungs, tilt one rung, a seeded random direction orthogonal to *c*⊗*c*). Alice's 9×9 reduced state gives the entropy; the summed plane is 3⟨Φ⊗I⟩ + 3⟨I⊗Φ⟩ + 2(log₂3 − 3). The slack is plotted over 90 angles. | mc-ladder St. 3a, 12; `runs/mc-ladder/frames.json` |
| 6 | The laboratory | Rényi cost on two copies of the antisymmetric state, *d* = 3…8. Closed forms give the rung-singlet product (2 bits), the leg-pair vector *S_p*(Ψ_T) and its threshold *p*_T(*d*) by bisection. The proved lower bound is the certified purity optimum ζ₂ (an exact fraction from `ppt_lp.json`), Hölder above order 2, the qutrit fourth moment, or the exact order-∞ value; from it the binding interval, printed outwards to four decimals. Exact rows print their formula beside the decimal: at order ∞ log₂(2*d*/(*d* − 1)) and 1 − ½ log₂(2*d*/(*d* − 1)); below *p*_T the value 2 and the binding 0, "exactly". The run's searches are drawn as dots. Lower figure: the cost of the family ψ(θ) (Statement 9(iv)), built explicitly from wedges, its Alice spectrum from a Jacobi eigen-solver. | mc-renyi St. 5–9; `runs/mc-renyi/twocopy_d*.json`, `ppt_lp.json`, `trial_branch.json` |
| 7 | Soft or stiff? | mc-fluct's rank-two example: the slack of the two-copy ray √(1 − *s*) *uu* + √*s* *vv*, from its spectrum (1 − *s*, *s*/9 × 9), against the tilt, with log1p/expm1 so that the 10⁻¹¹-bit dip at *p** survives; the tilt slider is logarithmic (10⁻⁴ to π/4) and the edge of the negative region is found by bisection (`softEdge`). Presets: order exactly *p** and order 1. The pair weights of the saving (`pairWeights`) are printed in the caption; the *t*² coefficients of this example and of two antisymmetric rungs against the order; *p** = 2 ln 3/(2 ln 3 − 1), *p*₀, and the wedge radius 3/256. The two-copy exclusion radii are read from the run. | mc-fluct St. 2–5; `runs/mc-fluct/checks.json`, `revision.json` |
| 8 | Two large numbers | The fixed-*N* cap log₂(*N*!)/(2*Nn*) and the crossover min(*S*, γ/2) on the (*n*, log₂*N*) plane. Below the plane, the finite readings at the lattice points of the ray through the ring (`rayPoints`): the proved cap and, for a Bell rung, the proved floor, against the limit γ/2 or *S*. The two-boson distillation rate of a mixed source from 4×4 block spectra; λ* by bisection. The exact *N* = 3 boson row. | bo-limits St. 2–3; sh-rates-2 St. 6(ix); mc-bosons; `runs/mc-bosons/exact.json` |
| 9 | The infinite chain | Upper: reflected and shell pairings of Alice's qubits; the cut pairs of a centred or one-sided window by enumeration, so the entropy density against the radius. Lower (Fig. 13b): three preparations of the same target, the house state at *s* = 0.6 on every rung, whose cost is *F*(0.6) = *h*₂(0.1) ≈ 0.4690: chord rays (each costs exactly *F*, a minimiser), Bell signs (1 per rung) and the §1 dial at *t* = π/4 in blocks of two (0.6262 per rung). Five seeded draws of 240 rungs each, their running densities, the preparation's mean and the cost. | mc-infinite St. 2–3 |
| 10 | Where mean field fails | The flag words and *b*₂ ≥ *p*(1 − *p*)Δ. The exact Shou–Gorshkov exponent and *E* are read as integer digits from the run file (`JSON.parse` would round them). | mc-ladder St. 5; mc-meanfield St. 4–5 |

**Status on the page.**

- Every claim box separates proved, numerical, conditional and open, and names its node and status from `dag.md`.
- The 2026 preprints are marked as not refereed. The two-qubit sentence is the referee sentence of `explore/two-qubit-cost/referee.md`.
- False leads appear where they teach something: §1, §3, §6, §7, §8 and §9.
- Claims that rest on a preprint say so; the Matsumoto–Yura additivity is stated only for its family (the antisymmetric subspace of *d* − 1 systems of dimension *d*, one against the rest).
- The user's conjecture is quoted in §10 and stated at its proved strength.

## The tests (`test/manycopy/`)

- `ladder.test.mjs`
  - the dial reproduces the run's rows at *s* = 0.6 to 1e-12;
  - the mean is preserved;
  - excess ≥ *T*;
  - which atoms are entangled;
  - the partial traces are physical;
  - the fair bit;
  - the refusals.
- `meanfield.test.mjs`
  - the run's energies and bounds;
  - gap ≤ bound for *n* = 2…1024;
  - envelope = dual = brute force for *n* ≤ 10;
  - the eight-rung code: 16 words, weight 4, entropies 4/8, *T* 4/0;
  - all 56 three-rung windows identical;
  - the telling four;
  - RM(2,5) has 65536 words and least nonzero weight 8.
- `plane.test.mjs`
  - the gap ≥ 0 on 180,000 triples, zero only at the four contacts;
  - random matrices against the plane;
  - the price against `frames.json`;
  - the curve.
- `renyi.test.mjs`
  - all 300 two-copy rows (*d* = 3…8) reproduced from closed forms and ζ₂, to 1e-12: trial, both ends, the bound's kind, the exact flag, the binding interval;
  - *p*_T against the run;
  - the explicit product and leg-pair spectra;
  - the order-∞ family against the run;
  - the family stays above two bits near the product at finite order, with a crossing that moves inwards as *p* grows and is at 0 for *p* = ∞;
  - the run's Hessian equals *p*/((*p* − 1) ln 2);
  - the house *T_p* (zero at 3, log₂(3/4) at ∞);
  - the three-copy witness equals the run's `b3_lo` and (2/3) of the two-copy candidate;
  - no cancellation next to order 1.
- `fluct.test.mjs`
  - *p** and *p*₀ against the run;
  - the log1p form against the plain Rényi formula, and the series at small tilt;
  - at *p** the slack is negative only for *t* < 0.004945, by less than 10⁻¹⁰ bits; no soft edge at orders 1 and 1.8; the whole range at order 3;
  - the pair weights;
  - the soft example's coefficient and saving;
  - the slack's signs on a grid; at *p* = 1 it is the binary entropy;
  - the wedge mode counts against the run;
  - the radius 3/256.
- `bosons.test.mjs`
  - the Bell and chord source rates, *F*(½) and λ*;
  - the lattice points of a ray and their finite readings; the cap at the default ring;
  - the fixed-*N* cap against direct summation;
  - the crossover;
  - the *N* = 3 row.
- `chain.test.mjs`
  - both pairings are perfect matchings;
  - reflected windows: centred cuts nothing, one-sided cuts every pair;
  - the shell closed form for *m* = 1…300;
  - the shell densities.
- `ladder.test.mjs` and `meanfield.test.mjs` also check the empty column at *s* = 1, *t* = π/4, the mixture parts and an exact zero gap, and the even-parity words of the telling four.
- `tworung.test.mjs`
  - the base *c*⊗*c* touches the summed plane;
  - Alice's and Bob's entropies agree;
  - the summed plane against an explicit 81×81 matrix;
  - the one-rung direction reproduces the one-rung slack;
  - the slack is not negative on the named families and random seeds 1–20 (a sweep of seeds 1–200 over the same 90 angles, run by hand, found no negative slack; the least away from θ = 0 is 0.0010, at the first angle π/180).
- `prep.test.mjs`
  - every preparation averages to the target;
  - the means per rung, the least is *F*(*s*), *F*(0.6) = *h*₂(0.1);
  - each chord ray costs exactly *F*(*s*);
  - window densities, and draws approach the mean.
- `fmt.test.mjs`
  - directed rounding;
  - §6 prints its intervals outwards (0.1850 and 0.3226 at *d* = 7, *p* = 4);
  - Fig. 8 at order 1;
  - §10 prints its bound rounded down.
- `page.test.mjs`
  - the over-strong sentences of round 1 are gone;
  - the referee sentence verbatim, the preprint conditional, the Matsumoto–Yura scope;
  - §1 opens at zero tilt; every element a view addresses exists once.
- `flags.test.mjs`
  - the flag formula for random inputs;
  - the bound *p*(1 − *p*).
- `build.test.mjs`
  - `data.mjs` equals a fresh `dataModule()`;
  - the built page contains every maths module verbatim;
  - the bundler refuses unknown import forms.

## The look

- Design tokens from `design/`, light and dark (the toggle or the system setting).
- The page has been photographed in light and dark, at desk (1280×800) and phone (390×844) sizes. `manycopy/web/shots/` keeps:
  - the first screen in all four;
  - every section at desk light and phone dark;
  - key states: §1 at *s* = 1, *t* = π/4; §3 antiferromagnet at *m* = 1; §5 a random two-rung direction; §6 at *d* = 5 and order ∞; §7 at *p**; §9 the dial preparation (all desk dark); §4 the telling four (phone dark); §7 at order 1.5, §9 Bell-sign draws, §9 reflected pairs with a one-sided window, tapped (phone light).
- `final.py` also checks:
  - no console error, no outside request, no sideways scroll;
  - every range input changes its readout or caption from the keyboard;
  - the draggable figures (§5 triangle, §8 plane) take arrow keys, in the right direction;
  - the same two figures take a touch drag without scrolling the page. Chromium ignores `touch-action` on SVG shapes, so each handle has an HTML `.grip` over it (`grip()` in `svg.mjs`), and the figure listens;
  - the buttons take Enter and touch.

## Unfinished

Nothing in the task list is missing. Limits worth knowing:

- The arcs in §9 are drawn only up to the end of the current shell; the counts come from the full enumeration.
- The two-copy data embed every run row (about 100 KiB of the 602 KiB page). Thinning them would shrink the page, at the cost of the search dots.
- §5's two-rung test samples three families of vectors; it is a test a reader can run, not a search. The page says that one family is not every ladder and that *b*₂ = 0 for this state stays open.
- §9's draws are finite (240 rungs); the almost-sure limit is the preparation's mean, which the plot shows as a line.
