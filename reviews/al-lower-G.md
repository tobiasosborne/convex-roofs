# Review of al-lower (Reviewer G: Statements 9–13, the atom test, the d = 20 intervals) — round 1
Reviewer: Claude Opus 5.5
Verdict: FIX NEEDED

Scope: Statements 9–13 and everything after Statement 8. That covers the loss at the atoms, the
Gibbs minorants, the reduced-matrix tree, the two-copy counterexample, "What survives the atom
test" (the tail minorant `m_k`, the one error charge, the PPT-relative-entropy ceiling), the
finite symmetric preparations and their transport, the intervals in `runs/al-lower/`, and the
replay code (`primal.py`, `design.py`, `marginals.py`, `fitted_price.py`, `atom_checks.py`,
`interface.py`, and the helpers they call in `bounds.py` and `portfolio.py`). Statements 1–8 are
Reviewer F's.

**Summary.** I found no false statement and no broken proof in my part. Every interval I could
test contains the true value:

- **The two headline intervals.** I replayed `[0.03890592, 0.73443095]` at d = 20 with the
  node's own replay, and the stored file came back byte for byte. I then recomputed it with my
  own code, which shares nothing with the node's except the fixture generator. The input is
  prepared exactly. The cost is 0.7344308839, against a stored 0.7344309468. The lower field
  gives 0.0389063414 ± 2·10⁻¹², against a stored 0.0389059265. The smallest eigenvalue of the
  logarithm's argument is 0.456, so the lower end does not depend on any delicate eigenvalue.
- **The rotated isotropic and Werner intervals.** I rebuilt the transported preparations at
  d = 10 and d = 20 myself. Their means match the inputs to 2.4·10⁻¹⁵, and their costs fall
  inside the stored intervals.
- **Inputs with known answers.** 106 intervals from the one-call front end, with no miss:
  - two-qubit states embedded in d = 3, 5, 8 and 20;
  - rotated isotropic and Werner states at d = 3–6, on every branch, given as densities and as
    amplitude factors;
  - pure states;
  - separable mixtures.

**What has to change** is mostly about labels and reading, plus two places where the text draws
the wrong practical conclusion:

- The d = 20 intervals are called certified or verified. They are validated in binary64 under a
  rounding model, by replay code that shares kernels with the search. Under CLAUDE.md rule 6 that
  is not "certified" (M2).
- The reduced-matrix tree is offered as the solver's main lower loop. At d = 3 it makes **no**
  progress in 4095 splits (M3).
- The near-symmetry widths ("above 1.86 bit at 0.1") are an artefact of charging the transport
  modulus. Evaluating the same transported preparation column by column gives widths 17–2400
  times smaller (M4).
- Statements 11–13 cannot be read without the other nodes (M1).

## Blockers

None in my part.

## Major issues

**M1. Statements 9–13 and the sections after them are not self-contained.**

*Where:* throughout my part. Statement 12 is the worst case.

*What:* many notions are used without being defined in the node:
- field, price, `y_W`, `e(W)` (only in `dictionary.tex`);
- atom, leaf, cover;
- "the exact polynomial lift", "contact square", "contact margin", "two-copy ground space",
  "copy-cut";
- condensate (in the proof of Statement 11: "regional validity on every condensate");
- symbol, coisometry, polar coisometry;
- the race words silver and gold;
- names of people and roles: the coder, the lab, the advisor, Muse, "Idea 5", "Idea 8";
- receipt, replay.

The physicist reader of CLAUDE.md cannot parse Statement 12's statement at all. There is also a
notation clash: `D_2` denotes relative entropy in bits in Statement 3 and in the proof of
Statement 11, while `H_2^Renyi` appears in the next section. A reader will take `D_2` for the
Rényi-2 divergence.

*Fix:*
- Add a short "Words used here" paragraph after H1:
  - preparation: weights and pure atoms with mean ρ;
  - field `W`, its expectation `y_W(z) = ⟨z|W|z⟩`, and the price `e(W) = min_z [f(z) − y_W(z)]`;
  - lower bound `tr Wρ + e(W)`;
  - minorant;
  - leaf;
  - the two-copy operator on the symmetric square;
  - gold and silver.
- Restate Statement 12 in those words, for example: "The lowest eigenvector of the two-copy
  operator whose expectation on z⊗z is f(z) need not be close to any z⊗z at which f attains its
  minimum: on a qubit with f = n_y² + a n_z² it has overlap ½ with each."
- Write `D(σ‖τ)` for relative entropy everywhere.
- Replace the names of people and roles with what they refer to: "the solver's preparation",
  "the race's thresholds".

**M2. "Certified" and "verified" are used for numbers that are validated floating point, not
certified in the house sense.**

*Where:*
- "the best replayed interval", "The replay also certifies an obstruction";
- "All eight verified intervals";
- "a rigorous lower bound on the atom loss";
- the Statement 13 intervals.

*What:* CLAUDE.md rule 6 says that a certified number needs exact arithmetic and a checker that
shares no code with the solver. The replay uses binary64 matrix kernels with an assumed
dot-product error model. It runs residual checks: `spec_error`, `defect`, `mm` with `gamma(8n+16)`,
and `norm` = twice the computed Frobenius norm. It uses interval scalars only at the end. The
replay also shares `_log_score`, `prepare`, `mm` and `spec_error` with the search that found the
field.

I read the error accounting line by line and believe it is sound for these sizes:
- Weyl's inequality is used with Frobenius bounds.
- The logarithm's operator-Lipschitz charge is `1/margin`.
- The weight error is `de(2+de)`.
- The polar-frame correction is included.
- The entropy enclosure is taken at the endpoints, or at 1/e where that applies.

My independent long-double recomputation agrees, with margins of order 10⁻⁷ against errors of
order 10⁻¹². So the numbers are not in doubt. The label is.

*Fix:* either
- call these "validated (binary64 with a stated rounding model, replayed)" throughout, and keep
  "certified" for what passes an independent exact or ball-arithmetic checker; or
- add such a checker. For the lower end this is cheap: the margin λ_min(T) = 0.456 makes rigorous
  eigen-enclosures of a 400×400 matrix easy in ball arithmetic (python-flint's `acb_mat`, Rump's
  method). The upper end needs 801 rigorous 20×20 entropy enclosures plus one rigorous
  coisometry residual.

**M3. The reduced-matrix tree (Statement 11) is correct, but as built it does not converge at
any useful size. The node still recommends it as the solver's lower loop.**

*Where:* Statement 11, its QED step ("interleave longest-edge uniform refinement … to guarantee
the rate"), the reference-algorithm paragraph, and "For the coder" item 5 ("Branch on the reduced
matrix with the one-copy affine floor as the baseline at each node").

*What:* the converse is right. On a live leaf the floor is at least `e(W) − log₂ tr T_C`, also on
empty and partly empty leaves, because the argument holds for every pure `z`, inside the leaf or
not. Every stopped tree I ran gave a valid floor: 2 + 4 + 2 fields at d = 2 and 3, five edge
cases at d = 2 with product minimisers and field norm 50, and with and without multiplier cuts.

But the loss is first order in the box radius, the box lives in `n = d² − 1` coordinates, and
the code splits the leaf with the lowest floor, breaking ties first in, first out. While many
leaves tie at the root floor `−λ_max(W)`, which is the usual case, the search is breadth-first,
that is, uniform refinement. Measured:

| Field | Split budget → gap to `e(W)` (bits) |
|---|---|
| d = 2, `αP_Φ` (α = 0.5, 1.5, 3) | 4095 splits → 0.14, 0.18, 0.18; gap ∝ leaves^−0.37 |
| d = 2, random field of norm 1 or 4 | 0.05 reached after 1023–4095 splits (0.051–0.054 at 1023 for norm 4; 0.021–0.030 at 4095 for norm 1) |
| d = 3, `2P_Φ` and a random field | **no improvement at all over the root floor** after 4095 splits, with or without cuts (gap 1.216 and 0.211) |
| d = 2, two-qubit isotropic state, best rank-one field (value 0.5918 = E_F 0.5919) | the tree reaches 0.387 after 4095 splits |

The node's own sufficient count at d = 3 and ε = 0.05 bit is (1 + 6√8/0.0353)^8 ≈ 3·10²¹. At
d = 20 there are 399 coordinates, and the probe in `tree-probe.json` already shows a floor stuck at
−λ_max(W) after seven splits.

*Fix:*
- Report these measurements (or your own) next to Statement 11.
- Say plainly that the tree as built is a d ≤ 2 tool, or a final polish in a region of
  marginals already confined by other means.
- Drop item 5 of "For the coder", or restate it as a research direction.
- Say that the code splits lowest-first with first-in-first-out ties, does not interleave the
  uniform refinement the proof mentions, and prices on the ambient `d·b` space rather than the
  support (the text says "one r-dimensional Hermitian price").

**M4. The near-symmetry results understate what the node's own preparation proves, and the text
draws a conclusion from the understatement.**

*Where:* the paragraph after Statement 13 ("at 0.01 the widths are 0.21469 and 0.22218, and at
0.1 they exceed 1.86 bits"), `design.certificate`, `runs/al-lower/design-noise.json`.

*What:* `certificate` charges the whole template residual
`4√d‖G − √ρ₀‖_F/(e ln 2)`, with the norm doubled in the code, against the formula value. The
transported preparation is an explicit list: 550 columns for isotropic and 201 400 for Werner at
d = 20, and its exact mean is the input. Its cost can be evaluated directly, column by column, the
way `primal_upper` does: per-column entropy enclosures, with the modulus charged only for the
rounding of the coisometry, about 10⁻¹³. I evaluated it numerically, with my own code apart from
the generator `transported`:

| Input (d = 20) | Stored width | Direct cost of the same preparation − stored L |
|---|---:|---:|
| Werner, half trace distance 0.001 | 0.02254 | 0.000030 |
| Werner, 0.01 | 0.22218 | 0.002147 |
| Werner, 0.1 | 2.02128 | 0.116791 |
| isotropic, 0.001 | 0.02190 | 0.000009 |
| isotropic, 0.01 | 0.21468 | 0.000872 |
| isotropic, 0.1 | 1.86128 | 0.064176 |

The direct costs are numerical, but enclosing them is what `primal_upper` already does for 801
columns in 15 s. At 0.1 the node's preparation gives silver for Werner and is 0.014 bit outside
gold for isotropic, not ">1.86 bit".

*Fix:* evaluate the transported list directly, as `primal_upper` does (stream the Werner columns
in batches; this took about a minute here). Keep the modulus only as the fallback when the list
is too long, and restate the near-symmetry paragraph.

## Minor issues

1. **Statement 9 has a cleaner form that also removes an ambiguity.** For a minorant `m ≤ f`,
   write `m̃(z) = min_{C∋z} m_C(z)`. Every certificate of this type satisfies
   `L ≤ R_{m̃}(ρ) ≤ Σ p_i m̃(z_i)` for every preparation: the certificate can never exceed the
   roof of its own minorant. The current form, "`U − L ≥` loss on this preparation", invites
   the reading that a better preparation might evade it. The bound is a ceiling on L, valid for
   all preparations, and is best stated as one. On the 801-atom preparation:
   0.73443095 − 0.27523808 = **0.4592**. So no purity-only certificate exceeds 0.4592 bit on this
   input, whatever the preparation.

   Whether that rules out gold depends on the unknown E_F. Restate "For the coder" item 3
   ("rules out purity-only gold for this preparation") accordingly.
2. **Monotonicity in the replay of the purity obstruction** (`_competitor`). "Concentrated
   towards a vertex" must be the vertex of the **largest** coordinate. Then:
   - along `p(s) = (1−s)p + s e₁`, the entropy is concave with initial slope
     `−log₂ p₁ − H(p) ≤ 0`, so it decreases;
   - the purity has derivative `2(p₁(s) − q(s)) ≥ 0`, so it increases.

   Write these two lines.
3. **Statement 13, step 3.** "Its expectation is 2Π_sym/(d+1)": "its" is the subtracted sum
   `Σ_i P_{u_i}^{⊗2}`, not the remainder. "Reversing i, j cancels their cross term" means the
   cross term between the symmetric and the antisymmetric part. Say so.
4. **Statement 13, prior work (rule 7).** Name the object: a weighted complex projective
   2-design. Name the closest prior construction: the d + 1 mutually unbiased bases built from
   quadratic phases in prime d, which are a 2-design (Klappenecker–Rötteler). Read it locally and
   state the difference: here a prime q ≥ d is truncated to d entries, so any d works. Terhal and
   Vollbrecht already obtain the optimal isotropic decomposition by twirling one vector. What is
   new is a finite twirl that needs only the second moment of a projector.
5. **Statement 12 cites "al-smoothed, Statement 9".** That node is a draft. Mark the citation as
   such.
6. **The record of the 801-atom run.** The node says 500 iterations;
   `scratch/al-lower/coder20-expanded-result.json` says 750. The same file says the solver's
   pricing at termination found a ray with reduced cost −0.479 bit (stationarity residual
   1.2·10⁻³). Report this: it is the clearest sign that the upper end has not settled (see the
   coder's section).
7. **Statement 10.** Name the χ² bound once: `ln tr σ²τ⁻¹` is the Petz Rényi-2 divergence, and
   relative entropy lies below it.
8. **The density front end refuses inputs that are Hermitian only to rounding**
   (`np.array_equal(a, a†)`). Every `KρK†` computed in floating point is refused. This is a
   tested refusal, so it is not an error. But symmetrising and adding `½‖A − A†‖₁` to the
   continuity allowance would make the front end usable on ordinary input.
9. **Statement 11's coordinates.** The text describes orthonormal traceless coordinates and
   gives the leaf count in them. The code uses d − 1 diagonal entries and the real and imaginary
   parts of the off-diagonal entries, with the dependent last diagonal included in the radius.
   I checked that the code's radius formula is a valid Frobenius bound. Say that the count
   refers to the text's coordinates.

## The two standards

**Elementary and self-contained.** Not yet (M1). The proofs are terse to the point of being
puzzles. Each step I checked was right, but several need the reader to supply a known inequality
under a different name: Klein's inequality, Weyl's inequality, polarisation, data processing in
measured form, and the spectral-function gradient. The circle and qubit section covers
Statement 11 (Bloch-ball boxes of radius h have operator radius h/2) and Statement 12 (a qubit
example). For Statements 9, 10 and 13 nothing is said on the circle. One line each would do:
- Statement 13 on the rebit: the real two-design of the circle.
- Statement 9: on a qubit, purity determines the entropy, so the purity-only loss is zero. This
  is worth saying, because it shows the loss is a d ≥ 3 phenomenon.

Measured, proved and cited claims are mostly kept apart. The exceptions are the labels of M2 and
the conclusions in M3 and M4, which are drawn from measurements of a particular implementation.

**From the Book.**
- *Statement 9:* the natural form is minor 1. "A minorant certificate is bounded by the roof of
  the minorant" is one line and needs no leaves.
- *Statement 10:* natural. All three bounds come from one integral formula,
  `D = ∫(1−s) g_{τ+sD}(D,D) ds`, plus one Jensen. Say that once at the top.
- *Statement 11:* the converse is the gem of my part. It is a one-line consequence of Klein's
  inequality (`−tr σ log ω ≥ S(σ)` for every σ) and needs no attainment argument. The
  convergence claims around it should shrink to what was measured.
- *Statement 12:* a clean counterexample. State it in words a physicist can read (M1).
- *Statement 13:* the moment trick is natural and pleasing. The isotropic preparation needs only
  `E P⊗P`, because the atom `bI + (a−b)P` is linear in `P`. Put that sentence first. The
  transport inequality is the right tool for a *bound* when the list is too long. When the list
  is not too long, the direct evaluation is both simpler and sharper (M4).
- *The one error charge:* natural and correct. It is the reason `primal_upper` is cheap.

## Checked

All scripts are in `scratch/review-al-lower-G/`. Each was run with `bin/light` (2 threads, 4 GB)
and states its question and command in its header. I wrote nothing outside that folder and this
file. The replay below rewrote `runs/al-lower/coder20-expanded-interval.json`; `diff` against a
copy taken before shows identical bytes.

- **Tests.** `bin/light -- .venv/bin/python -B -m pytest -q test/al-lower`: 21 passed in 1.19 s.
- **Node replay.** `bin/light -- .venv/bin/python -B src/al-lower/primal.py expanded` took
  14.7 s, and the output is identical to the stored file.
- **Independent d = 20 replay** (`check_d20.py`; only the fixture `wishart` is imported).
  - The sha256 of the factor matches.
  - The singular values of both frames lie within 4·10⁻¹⁵ of 1.
  - `‖GQ(GQ)† − ρ‖_F` = 1.18·10⁻¹⁶ for 401 atoms and 1.21·10⁻¹⁶ for 801. So the 801-atom list
    prepares the same input exactly; it does not depend on the solver's printed atoms.
  - Costs: 1.1251412507 (stored 1.1251412896) and 0.7344308839 (stored 0.7344309468).
  - Lower field: `T = I − t(ZZ†)^Γ` built in long double, with λ_min(T) = 0.45646 and
    λ_max = 1.37677. A posteriori residual 3.6·10⁻¹⁴ and orthogonality defect 5.6·10⁻¹⁴ give
    `tr ρ log₂ T = 0.0389063414 ± 2.0·10⁻¹²`, and `scipy.linalg.logm` agrees. Stored:
    0.0389059265.
  - The feasibility of Statement 3 holds because `ZZ† ⪰ 0` for the stored binary `Z`, so
    `⟨ab|T|ab⟩ ≤ 1`. Over 2000 random product vectors the largest value was 0.930.
- **PPT-relative-entropy ceiling** (`check_pptre.py`). `s* = 0.48294595`; `D(ρ‖ω)` = 0.2165818
  bit (node: ≤ 0.216584); `ω^Γ` has smallest eigenvalue −1.3·10⁻¹⁷ at `s*` and 5·10⁻⁹ at the
  rounded s. I checked the claim that the logarithmic PPT tests are below `D(ρ‖ω)`: `tr ω T ≤ 1`
  because `ω^Γ, Y ⪰ 0`, then the variational bound applies.
- **Statement 10, Statement 11 step 1, and `m_k`** (`check_s10.py`). 6000 pairs at d = 2–6.
  Half have τ with λ_min down to 10⁻¹²; σ is singular in a quarter; 353 pairs lie in the region
  η < 1.
  - All three minorants hold (smallest margins 2.6·10⁻⁶, 2.7·10⁻⁶ and 5·10⁻⁹).
  - All three loss bounds hold, and so does `c(η) − c(−η) ≤ 4η/9`.
  - `g ≤ ‖D‖²/λ_min` holds.
  - `S ≥ −tr σ log T` holds with loss ≤ `log tr T` for `T = τ + hI ⪰ σ`.
  - `m_k ≤ H` for every k.

  By hand I checked the closed form `c(η) = (η + (1−η)ln(1−η))/η²` used in `fitted`, and the
  operator inequality `g_X ≤ a⁻¹g_τ`.
- **Statement 9** (`check_s9_s12.py`).
  - `least_at_purity` is at most the best of 40 SLSQP starts, for d = 3–6 and 12 purities each:
    largest excess 6·10⁻⁷ (solver tolerance), no violation.
  - Minimisers at fixed second and third moments have at most 3 distinct values (24 instances).
  - `H + bq ≥ min_k (log₂ k + b/k)` on 4000 random vectors for each d = 3–5 and
    b ∈ {−2, 0.5, 2, 5, 10}.
  - By hand: the Lagrange, Rolle and arctanh arguments; the quadratic for x; the obstruction
    monotonicity (minor 2).
- **Statement 12** (same script).
  - The eigenvalues of `Y⊗Y + aZ⊗Z` on Sym² are −1+a, 1−a, 1+a (a = 0.2, 0.7).
  - The ground vector is Φ⁺, with squared overlap ½ with both `|±x⟩^{⊗2}`.
  - `f ≥ 0` on 20 000 random squares.
  - The projectors `|zz⟩⟨zz|` span a space of dimension 36 = (dim Sym² ℂ³)². That is
    polarisation: an operator that vanishes on all squares vanishes on Sym².
  - Antisymmetric qutrit pairs have marginal spectrum (½, ½, 0).
- **Statement 13** (`check_s13.py`, `check_design20.py`).
  - The two-design identity, built from my own formulas, holds for d = 2–7 with the node's prime,
    to errors ≤ 1.7·10⁻¹⁶. With q = 4 at d = 4 (not prime) it fails, by 0.05.
  - The whole-basis version holds for d = 2–7.
  - `design.ensemble` reproduces the isotropic or Werner mean and the formula cost to 3.1·10⁻¹⁴,
    for d = 2–6, on all branches (F = 0, below 1/d, the curved branch, both sides of the
    tangent point, F = 1; w = −1 to 1).
  - `ideal_upper` agrees with my formulas.
  - The homogeneous-entropy modulus has a ratio lhs/rhs ≤ 0.559 on 3000 random column sets,
    including columns of Schmidt rank one.
  - At d = 10 and 20 I rebuilt the transported preparation from the stored axes and parameters,
    with my own `ρ₀^{−1/2}`: `‖mean − ρ‖_F ≤ 2.4·10⁻¹⁵`, the costs lie inside the stored intervals,
    and my own twirl lower bounds lie inside too.
  - Transport constant: the gradient computation in singular-value coordinates and the bound
    `max x ln²x = 4/e²`, checked by hand.
- **Trying to break the front end** (`break_interface.py`, with the argument `big` for d = 20).
  106 intervals, 0 misses:
  - two-qubit states of rank 1–4, plus an isotropic two-qubit state, embedded by random local
    isometries in d = 3, 5, 8 and 20, against Wootters;
  - rotated isotropic states at F = 1/(2d), just above 1/d, 0.5, both sides of 4(d−1)/d², and
    0.97, and Werner states at w = −0.99, −0.6, −0.05 and 0.4, for d = 3–6, each as a density
    and as a factor (isotropic with a random right unitary);
  - pure states at d = 3 and 6;
  - full-rank separable mixtures.

  The density path is wide at d = 20 because the square-root charge dominates (rank-one state:
  [0.0959, 0.1238] around 0.0979).
- **The tree** (`check_tree.py`, `check_tree_cuts.py`, `check_tree_edge.py`): numbers in M3.
  `e(W)` was bounded from above by 60 Nelder–Mead starts plus the eigenvectors of W. The converse
  and the leaf count were checked by hand.
- **Atoms against cost** (`atoms_vs_cost.py`). Own Riemannian descent on coisometries, best of 3
  starts, full-rank random states, numerical:

  | d (r = d²) | r+1 atoms | ≈1.5r | ≈2r | 3r | 4r |
  |---|---:|---:|---:|---:|---:|
  | 4 | 0.1939 | 0.1747 | 0.1738 | 0.1729 | 0.1730 |
  | 5 | 0.2224 | 0.1703 | 0.1628 | 0.1576 | 0.1562 |
  | 6 | 0.3184 | 0.2417 | 0.2264 | 0.2177 | 0.2135 |

  At d = 20 the stored data show:
  - all 801 weights lie between 0.00095 and 0.0016, so no atom is idle;
  - every atom has entropy below 1 bit, whereas almost all 401 atoms of the first preparation
    had entropy above 1;
  - the solver's pricing at termination found reduced cost −0.479 (minor 6).
- **Not checked:** the 312 s timing, and the solver runs behind the lab's d = 10 preparations
  (I used their stored losses, which match `atom-loss.json` to every digit quoted).

## For the coder, now

What I would put in a solver today, from Statements 9–13:

1. **Finite symmetric preparations (Statement 13), evaluated directly.**
   - For every square factor at d ≤ 22, fit both templates (principal vector; lowest vector of
     the partial transpose) and build the transported list `G·ρ₀^{−1/2}·A₀`.
   - Enclose its cost column by column with `primal_upper`'s per-column code.
   - Charge the modulus only for the coisometry rounding. At 0.1 trace distance this turns
     ">1.86 bit" into 0.064 (isotropic) and 0.117 (Werner) (M4).
   - *Guards:* the template must be full rank (refuse F ∈ {0, 1} and w = ±1); compute
     `ρ₀^{−1/2}` in closed form, not by inversion; stream the Werner columns in batches of a few
     thousand; keep the modulus bound as the fallback when the list exceeds the time budget.
2. **The one error charge, for every upper endpoint.** Replay `G·polar(frame)`, never the
   solver's printed atoms; charge `4√d(1+err)err/(e ln 2)` once. *Guards:* refuse a frame defect
   ≥ 0.5; include the normalisation error of G.
3. **More atoms on the upper side.**
   - Run 1600 atoms, then more, on the d = 20 full-rank draw.
   - *Why:* the 801-atom run stopped with a pricing ray of reduced cost −0.479 and every weight in
     use, and at d = 4–6 the cost still falls by 0.5–6 % from 2r to 4r atoms.
   - Carathéodory allows up to r² = 160 000 atoms. Expect the upper end to fall further, plausibly
     by 0.05–0.1 bit (a guess, not a measurement).
4. **The atom test (Statement 9), as a ceiling on each lower method before running it.**
   - For a minorant family m, `Σ p_i m(z_i)` on the incumbent preparation is an upper bound on
     every certificate that family can produce, whatever the field (minor 1).
   - Skip any family whose ceiling is below the current L, or within the target width of the
     current U.
   - *Guards:* the ceiling is numerical unless enclosed as `purity_obstruction` does. Recompute
     it whenever the incumbent preparation improves, because it only gets sharper.
5. **Gibbs minorants (Statement 10) only inside pricing with a fixed positive reference.**
   - Prefer the χ² form: at d = 20 its losses are 0.45–0.63 bit, against 15+ for the logarithm
     tangent with grouped references.
   - *Guards:* τ must have a verified λ_min > 0; use `g ≤ ‖D‖²_F/λ_min(τ)` for regional bounds.
6. **The reduced-matrix tree (Statement 11).**
   - Use it only at d = 2, or as a final polish in a region of marginals already confined by
     other means. Not as the main loop at d = 20 (M3).
   - If kept: break heap ties by the largest box, not first in first out; log live leaves and the
     smallest floor; return the minimum of the live floors (always valid).
7. **Two-copy work (Statement 12).** Copy-cut PPT penalties (`−Y^Γ`, `Y ⪰ 0`) are safe to add.
   Do not build a step that assumes the lowest two-copy eigenvector is near a product of copies.
8. **Labels.** Report the d = 20 numbers as "validated (binary64, replayed)" until a ball-arithmetic
   checker that shares no code exists. For the lower end it is a one-afternoon job with
   python-flint (M2).

---

# Round 2 (revision 6f97590; response `reviews/al-lower-G-response.md`)
Reviewer: Claude Opus 5.5
Verdict: **ACCEPT** (minor issues only; they can be fixed without another review)

Scope:
- my round-1 points;
- the new Statements 14 and 15;
- the paragraph "Implementation and field improvement";
- the "Cap L" column of "Nine matched draws" (reproduced at d = 5).

Statement 16 and the high-rank section are Reviewer F's. I did not edit the node or its code and
committed nothing. My scripts are in `scratch/review-al-lower-G/`, run with one BLAS thread under
`bin/light`.

## Round-1 points

| Point | Resolved? | What I checked |
|---|---|---|
| M1 (self-contained) | **Yes**, with two leftovers (minor R2-1) | The new opening paragraphs define field, price, preparation, minorant, cover, leaf, condensate, symbol, lift, contact square, Ritz value, coisometry, receipt, replay, gold and silver. Statement 12's statement now reads in plain terms: the two minimising rays and the overlap ½ of the lowest two-copy eigenvector with each ray squared. Relative entropy is `D(·‖·)` everywhere except one stray clause. |
| M2 (labels) | **Yes**, one leftover title (R2-1) | The opening and every interval now say "validated in binary64 under the stated dot-product error model, with shared code between search and replay". The 0.45920-bit ceiling and the 0.216584 comparison are labelled the same way. No independent exact or ball checker exists; that is now stated, not implied. |
| M3 (tree) | **Yes** | My counts are recorded next to Statement 11: 0.14, 0.18, 0.18 bit at 4095 splits for d = 2; no movement at d = 3 with or without cuts; none at d = 20. The tree is withdrawn as the general loop, and its first-in-first-out ties, ambient pricing and coordinate system are stated. "For the coder" item 3 now limits it to qubits or confined regions. |
| M4 (near-symmetry widths) | **Yes**, the numbers match mine | `runs/al-lower/design-noise.json` now holds the streamed direct evaluation; see the table below. The gram defects (≈1.1·10⁻⁹ Werner, 9.2·10⁻¹⁰ isotropic) and amplitude errors (≈1.5·10⁻⁹, 1.3·10⁻⁹) are charged once through the modulus. I read `direct.direct_upper`: it accumulates the Gram matrix with its error, encloses the batched entropies with the series `log2_enclosed`, and adds the single modulus charge. |
| minor 1 (Statement 9's form) | Yes | `L ≤ R_{m̃}(ρ) ≤ Σ p_i m̃(z_i)` is in the statement. The 0.45920-bit preparation-independent ceiling is stated with the caveat about the unknown E_F. |
| minor 2 (monotonicity) | Yes | The largest-coordinate vertex is used. I checked the purity slope `2[p₁(s) − q(s)]/(1−s)`; it equals my `2Σ p_i(s)(e₁ − p)_i`. |
| minor 3 | Yes | — |
| minor 4 (2-designs, prior work) | Yes | The text names the construction a weighted complex projective 2-design and cites Klappenecker–Rötteler, Construction I and Theorem 3. I did not reread the reference. |
| minor 5 | Yes | "(draft al-smoothed, Statement 9)". |
| minor 6 | Yes | 750 iterations, reduced cost −0.479 and stationarity residual 1.2·10⁻³ are now reported. |
| minor 7 | Yes | — |
| minor 8 (Hermitian part) | Yes | `options={"hermitian_part": True}` accepts a locally rotated d = 3 isotropic density that is not bitwise Hermitian. It returned [0.988236, 0.988296] around the formula value 0.988261, and reported the skew distance 5.1·10⁻¹⁶. |
| minor 9 | Yes | — |

Streamed direct evaluation of the near-symmetry inputs (M4):

| Half trace distance | Isotropic: node (validated, upward) | Isotropic: mine (numerical) | Werner: node | Werner: mine |
|---:|---:|---:|---:|---:|
| 0.001 | 0.0000091 | 0.000009 | 0.0000297 | 0.000030 |
| 0.01 | 0.0008716 | 0.000872 | 0.0021467 | 0.002147 |
| 0.1 | 0.0641763 | 0.064176 | 0.1167909 | 0.116791 |

The stored upper ends also match my direct costs to six digits.

## Statements 14 and 15: line-by-line check

No error found. All steps are filled below.

**Statement 14, part 1 (spectral floor).**
- `½‖P_z − P_c‖₁ = sin∠(c,z)`. Partial trace does not increase the trace norm. A traceless
  Hermitian matrix has operator norm at most half its trace norm. Together these give
  `σ_z ⪯ σ_c + δI`. Operator monotonicity of the logarithm then gives `S(σ_z) ≥ ⟨z,Hz⟩`.
- The multiplier bound uses `⟨z,P_c z⟩ ≥ 1 − δ²` with `μ ≥ 0`. Correct.
- **The supremum over μ is the exact constrained Rayleigh minimum.** The dual of
  "minimise `tr HX` over density matrices with `tr P_c X ≥ 1 − δ²`" is exactly
  `sup_μ [λ_min(H − μP_c) + μ(1 − δ²)]`. Strict feasibility holds for 0 < δ < 1, for example
  `(1−ε)P_c + εI/r`. The extreme-point argument is right: on the range of a rank-k extreme point
  the Hermitian perturbations form a space of dimension k² ≥ 4 > 2, so some perturbation keeps
  both linear equalities and the point is not extreme. Hence the optimum is attained at a pure X.
  The endpoints δ = 0 (μ → ∞) and δ = 1 (μ = 0) are as stated.
- Quadratic variant: `‖X‖_F² ≤ ‖X‖_op‖X‖₁ ≤ 2δ²` for `X = σ_z − σ_c`. Then Statement 10 gives
  `D ≤ g ≤ 2δ²/a` in nats. Correct.

**Statement 14, part 2 (amplitude floor).** I rederived it.
- With `ψ(s) = −s²ln s² + ks²`: `ψ'' = 2(k − 3 − ln s²)` and `ψ' = 2s(k − 1 − ln s²)`.
  So `k = 3 + ln B²` is exactly the value that makes ψ convex and nondecreasing on [0, B].
  The linear extension beyond B keeps `Σψ(s_i(A))` convex in A.
- `s₁(A_z) ≤ s₁ + ‖z − c‖ ≤ s₁ + D`, after aligning the phase so that ⟨c,z⟩ > 0. Here
  `‖z−c‖² = 2 − 2cos θ ≤ 2δ²/(1 + √(1−δ²)) = D²`. So the cap lies in the convex region.
- The gradient of `Σψ(s_i)` is `2·U diag(−s ln s²)R† + 2(k−1)A_c`. The term
  `2(k−1)Re⟨c, z−c⟩ = −(k−1)‖z−c‖²` gives the "−1".
- The radial component of `b − Wc` is `⟨c, b − Wc⟩ = S(σ_c) − y_W(c) = g(c)`; I checked this
  numerically to 7·10⁻¹⁵. The field's quadratic term is at most `λ_max(W)‖z−c‖²`.
- The final formula, including the `max{0, ·}`, follows. The code in `Support.floors` uses
  `(k−1)/ln 2 = 2/ln 2 + 2 log₂ B`. Same thing.

**Statement 15, step 1 (atlas).**
- The pivot is the largest coordinate, so `|u_k| ≤ 1`.
- `(I − P_c)(1,u) = (I − P_c)(0, u − u₀)`, so its norm is at most `‖u − u₀‖ ≤ ‖h_C‖`.
- The denominator is at least `√(1 + Σ min_C|u_k|²)`. The code's `nearest` is that minimum over a
  product of real intervals.
- Discarding boxes disjoint from a unit disk is safe, because those boxes contain no chart point.

**Statement 15, step 2 (count and margin).**
- `2v ≤ J` because `‖b‖² = Σ p log₂²p ≤ 4d/(e ln 2)²`.
- The coefficient is at most `log₂ d + 2‖W‖ + 2/ln 2 = C`, because `k − 1 ≤ 2`.
- `D² ≤ 2δ²` gives a loss of at most `Jδ + 2Cδ² ≤ t` when δ ≤ a(t).
- `N(t)` counts r charts, each refined uniformly until `√n·2^{−L} ≤ a`.
- Lowest-first expansion terminates below any level ℓ < e(W): any box it expands has a floor below
  ℓ, so its depth is bounded, so only finitely many boxes can be expanded. This proves
  convergence. The pruning radii `a(m)` and `a(m − ξ)` are correct.

**Statement 15, step 3 (the constant K).**
- The modified even function has the right properties:
  - `∫₀^α φ̃'' = α φ''(α) + 4α/ln 2 = φ'(α)`; I checked this by hand, and numerically the
    junction mismatch is ≤ 6·10⁻¹² for α from 10⁻⁶ to 0.5;
  - `φ̃'''` agrees at the junction (−4/(α ln 2)).
- Measured suprema on [−2, 2] are at most 0.53 M₁, 0.66 M₂ and 0.41 M₃. The inner `|φ̃'''|` peaks
  at 10.1/(α ln 2), below 25/(α ln 2).
- The derivative formulas are correct:
  - the trace derivatives `φ'^{[1]}` and `2φ'^{[2]}`;
  - `|φ'^{[2]}| ≤ M₃/2`;
  - `Σ|Y_ij||Y_jk||Y_ki| ≤ ‖Y‖_F³`;
  - `‖X'‖ = ‖X''‖ = ‖X'''‖ = √2`;
  - `‖φ'(X)‖_F ≤ √(2d)·M₁`;
  - the field's frequency-two bound 8‖W‖.

  Together they give `K = √2M₃ + 3M₂ + √d M₁ + 8‖W‖` exactly.
- The eigenvalues of X stay outside (−α, α) for t ≤ s_min/4, because
  `2 sin(t/2) ≤ t ≤ s_min/4`. So the trace functional is unchanged along the arc.

**Statement 15, QED (closure and Hessian).**
- The Taylor bound with `(h − Kt)t²/2` is weaker than the true `−Kt³/6` remainder, so it is safe.
  On t ≤ h/(2K) it gives `g ≥ g(c) − b₀t + ht²/4 ≥ g(c) − b₀²/h`.
- The Hessian formula follows from `σ' = J_v`, `σ'' = 2(A_vA_v† − σ_c)`, `y'' = 2⟨v,Wv⟩ − 2y(c)`,
  and the divided-difference derivative of the logarithm. I rederived it.
- The count with anchors and the angular triangle inequality are fine as a conditional
  statement.

**Implementation paragraph.** Interpreting the binary support basis as `polar(G R⁻¹)`, with the
charge `4(defect + ‖G − QR‖/σ_min(R))` in `Support.__init__`, keeps the exact range. Using the
supporting plane at the polar-frame model of each centre, rather than differentiating the
logarithm at 0, is the right way to handle singular centres. Correct as stated.

## Statements 14 and 15: numerical tests

**Floors on random caps** (`check_s14_s15.py`).
- 400 random caps: d = 2–4, r = 2–5, field norms 0.3, 2 and 15, and
  δ ∈ {10⁻³, 0.03, 0.2, 0.6, 0.95}. A third of the caps are centred at a vector of deficient
  Schmidt rank, so the centre's marginal is singular.
- In each cap I compared the floors with g at 300 sampled rays (30 % on the boundary) and at six
  local minimisations inside the cap. No floor was ever above g. The smallest margins
  `min g − floor` were:

  | Floor | Smallest margin |
  |---|---|
  | spectral, multiplier form | 1.4·10⁻³ |
  | quadratic variant | 2.2·10⁻⁵ |
  | amplitude | 3.2·10⁻⁶ |

**Exactness of the supremum over μ** (`check_s14_recheck.py`). On 300 instances, `sup_μ` equals
the exact constrained minimum to 2.7·10⁻¹³. I computed the exact minimum from the interior
eigenvector plus a trust-region solve on 400 sine values. My first, penalty-based primal in
`check_s14_s15.py` simply failed to find the minimum; weak duality was never violated.

**Sine radius** (same script). 0 violations in 20 000 random boxes, with half-widths down to
10⁻⁸, once the sine is computed stably as `‖z − ⟨a,z⟩a‖`. The 7 "violations" in my first script
came from the cancellation in `√(1−cos²)`.

**K, the Hessian and the closure** (`check_s14_s15.py`). 150 random centres at d = 2–3, r = 2–4,
including centres with small s_min.
- `max |g'''|/K` = 0.068, by finite differences on the whole arc t ≤ s_min/4.
- The Hessian formula agrees with second differences to a relative error of 1.2·10⁻⁶.
- 79 closure tests with a positive tangent Hessian, at centres 10⁻³ away from local minima:
  `g ≥ g(c) − b₀²/h` held on 300 sampled rays each, with 0 violations.

**The code on states with known values** (`caps_known.py`). Field and frame from
`cap_benchmark.fit`; nothing written to `runs/`.
- **Two-qubit rank 2 (6 states).** `L ≤ E_F` (Wootters) at every leaf budget 2, 8, 40, 300 and
  3000, and the price floor is below the brute-force price. At 3000 leaves L is within 10⁻⁵ of
  E_F; for example 0.17029 against 0.17030, and 0.43636 against 0.43636.
- **d = 3, rank 2 (4 states) and rank 3 (4 states).** At budgets r, 10r, 300, 3000 and 30 000 the
  price floor never exceeds the brute-force minimum of g over the support rays (20 000 samples
  plus 60 Nelder–Mead runs), and L ≤ U.
  - Rank 2 converges to the brute-force value by 3000 splits, for example −0.00000544 against
    −0.00000544.
  - Rank 3 is at −0.014 to −0.056 after 30 000 splits, against brute-force values −0.0016 to
    −0.0129.

**Reproduction of "Nine matched draws", d = 5** (`repro_caps_d5.py`, `cap_benchmark.run` with the
saved fields and frames). Exactly as stored:

| r | Cap L | Splits | Live leaves | My time |
|---|---:|---:|---:|---:|
| 2 | 1.63613 | 254 | 246 | 0.07 s |
| 3 | 1.32203 | 29 597 | 28 322 | 4.1 s |
| 4 | 0.25056 | 34 996 (stopped) | 35 000 | 5.1 s |

U also matches (1.68146, 1.37201, 1.36374). The stored seconds (0.05, 2.14, 4.43) are of the same
order on a loaded machine.

**Tests.** `pytest test/al-lower`: 30 passed in 2.8 s.

## Minor issues (round 2)

- **R2-1. Leftover wording.**
  - Statement 11's title still says "A certified tree"; make it "validated", or drop the word.
  - Its step 1 still says "where `D_2` here denotes relative entropy in bits" after the formula
    already writes `D(·‖·)`; delete the clause.
  - Its QED step still describes the interleaved uniform refinement and an "r-dimensional
    Hermitian price". The algorithm paragraph corrects both, but the proof should say "the proof
    assumes …; the reference does …".
  - "The lab" (twice in "Implementation and replay") and "the solver's ladder generator" are
    still names of roles.
- **R2-2. The support-cap tree can raise instead of returning its valid floor.**
  `support_caps.price` with `target=None` and a large budget raised
  `ArithmeticError("dyadic chart precision exhausted")`. This happened on one of four d = 3, rank-2
  draws at 30 000 splits. Once the floor has converged to the minimum, lowest-first refinement
  keeps bisecting the same boxes, until a bisection leaves them unchanged in double precision.
  This is not a soundness problem; nothing wrong is returned. But it breaks the promise that every
  stop gives a valid price, and it would end an `options["support_caps"]` call made through the
  front end without a target. *Fix:* on exhaustion, stop splitting that box and return
  `min live floor`; or stop when `incumbent − floor` is below the arithmetic pad.
- **R2-3. Statement 15 says the tree "converges to e(W)"; this holds in exact arithmetic.** In
  binary64 the dyadic depth is limited to about 50 bisections per coordinate (R2-2). Add one
  sentence.
- **R2-4. "Positive-Hessian anchors" and "anchors"** (Statement 15's QED and the table text) are
  not defined. One clause would do: "a stationary candidate ray at which the tangent Hessian is
  verified positive".

## The two standards (round 2)

**Elementary and self-contained.** Much improved. Statements 14 and 15 define every object in
their own words: cap, sine radius, pivot chart, dilation, divided differences, tangent Hessian.
Their proofs are dense but each step is a named elementary fact:
- the singular-value trace inequality;
- Weyl's inequality;
- Taylor's theorem;
- duality for the one-constraint problem, made elementary by the extreme-point argument.

The leftovers are R2-1 and R2-4. The circle and qubit section now covers Statements 9, 10 and 13.
For the support caps a qubit sentence would help the reader: at r = 2 the caps are discs on the
Bloch sphere of the support.

**Measured, proved and cited claims** are now kept apart throughout my part.

**From the Book.** Statement 14 is the natural local object:
- one inequality from operator monotonicity, tight to first order in δ;
- one from a convex function of the singular values, tight to second order at stationary
  centres, with no `log 0` anywhere.

The exact-duality remark (one constraint implies a rank-one optimum) is the kind of fact that
should stay. Statement 15's constant K is honest but heavy. Its role is only the closure, which
improved no leaf in the reported runs. A remark that the amplitude floor already gives the δ²
rate, and that the closure matters only below the floor's mesh, would put it in proportion.

## For the coder, now (round 2 additions)

1. **Support caps at rank 2 and 3.** Use the amplitude floor at every node and the spectral
   multiplier floor at the root. The pair is valid at singular centres. At d = 5, rank 2 reached
   gold in 254 splits.
   - *Guards:* catch chart-precision exhaustion and return the live minimum (R2-2); keep the
     `qerr` charge for the support basis; keep the field exactly Hermitian, as the code requires.
2. **Do not budget for curvature closure.** Anchors improved zero leaves in all reported runs. It
   is a correct but optional floor.
3. **Near-symmetric full-rank inputs.** Always stream the transported design. 550 isotropic
   columns take 0.2 s; 201 400 Werner columns take about 70 s.
