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
