# Review of al-copies (Reviewer F: Statements 1–5, the d = 20 frontier, polynomial cost, smaller calculations) — round 1
Reviewer: Claude Opus 5.5
Verdict: **FIX NEEDED** (no blockers; two majors, neither about the truth of a number)

Scope (node at commit de75c4f):
- Statements 1–5;
- the opening table "Certified intervals at local dimension 20" and "Where the width is lost";
- the sections "Cost of a good polynomial, before constructing its operator" and "What the
  smaller calculations bought";
- the code behind them (`pricing.py`, `nodes.py`, `operators.py`, `stream.py`, `compress.py`,
  `probes.py`, `purity.py`, `cubic.py`, `frontier.py`) and `test/al-copies`.

Statements 6–10 and the full-rank noisy states belong to Reviewer G. I did not judge them.

**In one paragraph.** Every interval I rebuilt is valid for the stated input. Every proof in my
part is correct. In detail:
- I rebuilt the lower ends at ranks 5, 6 and 8 with my own lifted operator. My plain-float
  smallest eigenvalue lies above each stored lower end by exactly that row's recorded arithmetic
  allowance.
- I recomputed all seven upper ends from the stored preparations. Each stored value lies above
  mine by 4–8e-9 (outward rounding).
- I recomputed every entry of the atom-loss table with my own quadrature nodes.
- The three loss columns of "Where the width is lost" add up to the width exactly. I reproduced
  each of them.
- The qubit gap of Statement 2 holds at every (a, N) I tried.
- Statement 3's optimality survives a linear-programming attack. Over the wider class of
  polynomials that a price actually needs, the gain is 0.0011 bit at degree 2 and nothing
  measurable at degrees 4 and 6. So one sentence that calls the quadrature loss "the best
  possible" overstates.
- Both eigenvalue certificates held against 270 fuzzed matrices, including clustered and
  degenerate spectra. A shift above the true lowest eigenvalue never factored.

What needs fixing:
- **M1.** "Certified" is used for binary64-validated numbers, against house rule 6.
- **M2.** The weak-entanglement safeguard keeps the method valid but does not make it usable in a
  solver: the polynomial's coefficients, not the node placement, are the problem. The text
  reports the guard only at the tail where it works.

## Blockers

None.

## Majors

**M1. "Certified" labels binary64-validated numbers.** CLAUDE.md rule 6: a number is *certified*
when exact arithmetic proves an inequality and a checker that shares no code with the solver
confirms it. The node's own "Reproduction and numerical contract" says the enclosures use the
binary64 bounded-dot-product model, with library eigensolvers as proposals. The replay shares
`Support`, `spec_error`, `mm`, `entropy_coeff` and `propose` with the search. Reviewer G raised the
same point on `al-lower` (M2 there), and that node now says "validated".

*Where:*
- the heading "Certified intervals at local dimension 20";
- the figure legend "Certified width";
- the column "certified upper bounds on remaining copy-and-arithmetic loss" (line 30);
- "the certified maximum Schmidt probability was .61767" (line 28);
- "a certified small spectral interval" (line 100);
- "a previously certified smaller-order price" (line 245);
- "certified improvements on elevation" (line 338).

*The numbers themselves are not in doubt:* my independent plain-float reconstruction agrees (see
"Checked").

*Fix:* use "validated (binary64 under the stated rounding model)" throughout, including the
figure. Alternatively, add a ball-arithmetic check of one row. Rank 5 (side 1,820, margin about
0.035 to the next eigenvalue scale) is small enough for a rigorous eigenvalue enclosure in
python-flint.

**M2. The weak-entanglement safeguard: valid, but not sufficient for a solver, and reported
selectively.** I reproduced the stress test with my own binary64 quadrature nodes, evaluated at
150 digits:

| tail t | top node − (1 − t), relative | on-law loss | off-law loss | max coefficient (exact nodes) |
|---|---|---|---|---|
| 1e-2 | 1.1e-16 | 5.78e-5 | 1.2e13 | 1.65e16 |
| 1e-4 | 1.1e-16 | 1.58e-6 (exact nodes: 5.78e-7) | 1.2e23 | 1.63e26 |
| 1e-6 | −1.1e-16 | 1.003e4 (exact nodes: 5.78e-9) | 1.2e33 | 1.63e36 |

The node's numbers are right: 5.78e-5, 5.78e-7 and 5.78e-9; about 10⁴ bits from a node one ulp
off; 1.2e33 on the off-law spectrum. Validity never depends on any of this, since every floor is
validated whatever the nodes. But the proposed safeguard (snap the node, add a guard measure,
replay the loss in high precision) addresses the wrong failure:

1. **Conditioning kills the floor even with perfect nodes.** Without a guard, the degree-8
   coefficients are 1.65e16 already at t = 0.01, and 1.6e36 at 1e-6, with exactly placed nodes.
   The validated lift charges Σ|c_k| × (error of the k-th moment operator). For comparison, the
   rank-5 frontier polynomial has max|c_k| ≈ 5.1e6, and its arithmetic allowance is already
   6.65e-4 bit. Scaled linearly, the unguarded weak-spectrum polynomial would carry an allowance
   of order 10⁶ bits at t = 0.01. Snapping and high-precision replay of the *atom* loss change
   none of this.
2. **The guard is reported only where it works.** The text gives the t = 10⁻⁶ guarded result:
   1.74e-5 on the atom and 0.0217 bit on the off-law spectrum. In the same run
   (`quadrature.json`), the same guard at **t = 0.01 loses 13.0 bits** on that spectrum
   (atom 0.0036), and at t = 10⁻⁴ it loses 0.0506. Report all three.
3. **The loss on the law bounds nothing about the worst ray.** The text says so ("A small on-law
   loss alone supplies no bound on the worst ray"). The safeguard should therefore *test* the
   worst ray before the lift is built.

*Fix (text):* say that, on weakly entangled supports, the danger is a vacuous floor through
coefficient growth and off-law loss. Report the guard at all three tails. *Fix (code and the
"For the coder" item 1):* gate a node set before building the operator:
- (a) the predicted arithmetic allowance Σ|c_k|·e_k must be below a fraction of the width budget;
- (b) the loss must stay within budget on the atoms, on low-price trial rays, and on a fixed set
  of off-law spectra (for example one large value with a uniform tail, at several sizes);
- (c) otherwise fall back to the guarded design, to geometric bins, or to al-lower Statement 9.

The guarded designs keep max|c_k| between 14 and 1.7e5 in the stored runs, which is benign.

## Minors

1. **Statement 3 is right; one sentence about it overstates.**
   - *The proof is correct, including the weight at zero.* Any q of degree ≤ 2j satisfies
     ∫q dμ = w₀q(0) + Σ(w_i/t_i)q(t_i), with w₀ = ∫ℓ₀ dμ ≥ 0 for ℓ₀ = ∏(x − t_i)²/∏t_i². So every
     minorant has ∫q dμ ≤ Σ(w_i/t_i)φ(t_i), and the interpolant attains it.
   - *Name the rule.* This is the Gauss–Radau rule for μ with the fixed node at 0 (the code's
     docstring says so). One sentence in the statement would identify the prior work.
   - *My LP check, pointwise class.* Minimising the integrated loss over polynomials with q ≤ φ on
     a 20,001-point grid of [0, 1] reproduces the quadrature loss to 3e-7 at degrees 2 and 4.
     (At degree 6 the monomial-basis LP was ill-conditioned and returned a worse value.)
   - *The overstatement.* A price only needs tr q(σ) ≤ S(σ) on Schmidt spectra: 20 entries
     summing to one. That class is larger. A cutting-plane LP over spectra with at most three
     distinct values gave a smaller loss on the rank-5 law: degree 2, 0.30220 against 0.30333;
     degree 4 and 6, at most 1e-5 lower, within the residual violation of my search, so not
     established. The degree-2 gain is exactly the chord bound of minor 2.
   - *Fix.* In "Cost of a good polynomial", replace "Statement 3 identifies the best possible
     loss among scalar trace-polynomial minorants" by "… among polynomials below −x log₂x on
     [0, 1]", and add one sentence on the larger class. No conclusion of the section changes:
     degree 4 still misses relative gold everywhere, and the rank-64 quadratic still misses
     silver (gain about 0.003 there).
2. **A free improvement at rank 64 (optional, for the text and the coder).**
   - *The bound.* The retuning bounds E_F by −log₂(purity cap). On spectra of length 20, the
     entropy is at least the chord interpolation of −log₂P between the points P = 1/k,
     k = 1, …, 20. I checked this numerically: minimum gap −3e-15 over 91,041 pool spectra and
     3,000 local searches. I believe it is a known inequality between entropy and index of
     coincidence (Harremoës–Topsøe, 2001). I have not fetched it; please check.
   - *The chain.* The chord is convex and decreasing, so E_F ≥ E[chord(P_i)] ≥ chord(P̄) ≥
     chord(cap).
   - *The gain.* For the validated rank-64 cap 0.391788, this gives 1.37980 against 1.35185, a
     gain of 0.028 bit, at no cost. At rank 32 (cap 0.205398) the retuned value would rise from
     2.28350 to about 2.2872; the cubic already wins there.
3. **Statement 1: say that the a priori estimate is vacuous at every reported level.**
   - *Where it bites.* (2+√2)(r−1)k/N < 2 needs N > 54.6 at (r, k) = (5, 8), N > 68.3 at (6, 8)
     and N > 71.7 at (8, 6). The other branch is larger still. So ε_{k,N} = 2 for every
     frontier row, and the estimate gives nothing there. The tables rest on the exact
     decomposition plus a validated ray replay. Say this in one sentence after the statement.
   - *What I checked.* The proof itself is right. The cited constants match their sources:
     - `bo-lastparticle`, *Keep the last particle*, Eq. (bolp-fixed), with θ_N = (r−1)/(N+r−1)
       and M = N − 1, for k < N.
     - `bo-lastparticle-sharp.tex`, Statement 4, min{2, (2+√2)(r−1)k/N} for k ≤ N.
     - `bo-twobody`, Statement 1, √(r−1)/(N−1) for a law with the prescribed mean, in full trace
       norm.

     The cancellation needs only e₁ = 0, which all three provide.
   - *Two small corrections.* The sharp fragment's statement is still titled "draft" in its
     `.tex`. It was accepted in `reviews/bo-lastparticle-sharp.md` but is not merged and not
     listed in `depends:`. Add it, or cite the review.
4. **Undefined terms (elementary standard).** Define in the opening paragraph:
   - W^{(k)}, the one-body field averaged over the k particles, with ⟨z^{⊗k}, W^{(k)}z^{⊗k}⟩ = y_W(z);
   - Sym^N V and the occupation basis;
   - "condensate" (z^{⊗N});
   - "native" order and "native side" (copy number equal to the degree);
   - "elevate";
   - "atom loss".
5. **Display rounding in "What the smaller calculations bought".** Three lower values are rounded
   up: 1.79476 (record 1.794759), 1.88241 (1.882406) and .90572 (.905718). Round them down, as the
   main table does. All other displayed numbers in my sections match their records and are
   rounded outward correctly. That includes every endpoint, width, percentage and side in the
   frontier table, all fifteen copy-order gains, and all refit gains.
6. **"Each archived preparation uses 2r columns."** The stored frames have 2r + 1 columns (11, 13,
   17, 25, 33, 65, 129). Each is an exact decomposition: Σ cols cols† − ρ ≈ 4e-18, masses sum to
   one.
7. **"Tiny check allowances" is not true at degree eight.** The arithmetic allowance is 6.65e-4
   bit at rank 5 and 1.16e-3 at rank 6: 2.5% of the rank-6 width. At degree four it is about 1e-7.
   Say so, and point the coder at it (see below).
8. **Statement 5, step 2.** "A Frobenius allowance proportional to γ_{16D_N+128N}‖T‖_F²": state
   the constant the code uses, γ_{16D_N+128N}(2‖T‖_F)², or say "at most".
9. **"Where the width is lost".** Add one sentence: the three columns add to the width exactly, by
   the decomposition of Statement 1. They do, to 1e-6, at the five ranks I checked (5–16).

## The two standards

- **Rigorous.** The proofs of Statements 1–5 are complete, and each step checks:
  - *Statement 1:* the identity, and the bound through e₁ = 0 and Hölder against R_k minus its
    midpoint.
  - *Statement 2:* the 2 × 2 compression, Cauchy interlacing and the two inequalities. The
    compression entries match the full lift to 1e-12, and the actual gap is 1.01–38 times the
    bound.
  - *Statement 3:* minor 1.
  - *The integral form of φ − p:* checked to 4e-26 at 150 points, and its derivation through
    interpolation of 1/(x + s) is right.
  - *The cubic:* the remainder sign; the three-point rule; nonnegative weights by the three
    displayed polynomials; the stored node 0.133142 and loss 0.30782 recomputed; ±0.01 in u
    raises the loss. The ceiling λ_max[(QQ†)^Γ] = 0.6176643 lies below the stored 0.6176644.
  - *Statement 4:* the SDP pair, with I_sym/D_N mixed with condensates as a strictly feasible
    primal point, so the dual is attained. The supergradient ρ − γ_u^{(1)}. The proximal step by
    eliminating W.
  - *Statement 5:* compression by J; the coincidence of the spectra of TT† and T†T; the split
    coefficient w_βw_γ/w_α by counting strings.
  - *The packed factor:* the code counts both triangles (factor 3 ≥ √2) and charges
    γ_{32D_N+256}(‖L‖_F² + √D_N(…)) for the earlier products and their replay.

  The overstated "best possible" (minor 1) and the labels (M1) are the only rigour issues.
- **Elementary and self-contained.** The opening paragraph defines preparation, field, price,
  gold and silver. It does not define the copy-side vocabulary (minor 4). Statement 5, step 2 is
  written at the level of the code. The idea "an operator on k particles acts on N particles
  through the split Sym^N ⊂ Sym^k ⊗ Sym^{N−k}" deserves its own first sentence.
- **"Is this the natural form?"** exists and is fair. It could add that Statement 3's natural form
  is a moment problem: the best minorant is read off the Gauss–Radau rule of the ensemble's
  Schmidt measure, so the obstruction table costs one small eigenproblem per degree.

## Checked

All runs used `bin/light -- env OPENBLAS_NUM_THREADS=1`. The scripts are in
`scratch/review-al-copies-F/`, with logs.

| Check | Script | Result |
|---|---|---|
| Lower ends, ranks 5, 6, 8 (own SVD basis, 40-digit Hermite coefficients, trace powers as tr(σᵖσ^q) from σ-power coefficient blocks, own raising, plain `eigvalsh`; stored fields and nodes) | `frontier_rows.py`, `rows.log` | r5 (deg 8, N 12, side 1,820): mine 3.4638589, node 3.4631937, gap 6.652e-4, allowance 6.651e-4. r6 (8, 10, 3,003): 3.4290630 vs 3.4278985, allowance 1.164e-3. r8 (6, 8, 6,435, refitted field): 3.3686759 vs 3.3686472, enclosure error 2.7e-5. Also r5 at N = 8: 3.4427904 vs 3.4421252. |
| Upper ends, all seven ranks | inline, `upper_all.log` | The stored U exceeds my frame cost by 3.7e-9 to 7.7e-9. Each frame reproduces ρ to 4e-18, and L < U everywhere. |
| Atom-loss table, 7 ranks × 4 degrees | `atom_table.py` | All 28 entries reproduced to four decimals. Priced-node losses .017652, .019895, .036744 match the "Atom loss" column. |
| Three loss columns; probe rays | `misc_checks.py` | p − y_W at the stored rays agrees to 1.2e-7. The columns sum to the width at ranks 5–16. |
| Statement 2 | `s2_qubit.py` | a ∈ {.01, .2, .5, .8, .99}, N from 2 to 201: gap/bound ≥ 1.013. b and v match the lift. |
| Statement 3 | `s3_lp.py`, `s3_lp_r5.log` | Minor 1. Chord bound: minimum gap −3e-15. |
| Integral form; cubic; ceiling | `misc_checks.py` | As above. |
| Weak spectra | `weak.py` | M2 table. |
| Eigenvalue certificates | `fuzz_floors.py` | Dense: 150 random, clustered (1e-12) and degenerate Hermitian matrices, max(floor − λ_min) = −1e-7. Packed `certify` with block 7: 120 certified shifts, max(floor − λ_min) = −1e-6. All 60 shifts placed 1e-3 above λ_min failed to factor. |
| Display rounding; copy-order gains; refit gains; sides | inline | Minor 5; all else matches. |
| Tests | `pytest test/al-copies` | 14 passed. |

I did not regenerate the preparations with `frontier.py`, or run any script that writes into
`runs/al-copies/`. I edited nothing outside my paths and made no commit.

## For the coder, now

1. **The frontier stands.** Absolute gold through rank 6, relative gold through rank 8, relative
   silver through rank 16, all valid. Report them as "validated in binary64".
2. **Cheap gains, in order:**
   - (a) At rank 64, replace −log₂(cap) by the chord of −log₂ through P = 1/k: 1.35185 → 1.37980,
     free, once the inequality is cited.
   - (b) At degree 8 the arithmetic allowance is 1e-3 of the width. Evaluate the moment
     coefficients in the scaled variable d·x (as `scalar_coeff` already does) or another
     well-conditioned basis. Rank 6 would gain about 0.001 bit.
   - (c) Refit the field at the final order. At rank 6 the field mismatch, at least .011, is now
     as large as the copy loss.
3. **Before building any lifted operator, gate the polynomial:**
   - the predicted allowance Σ|c_k|·e_k must be within budget;
   - the loss must be within budget on the atoms, on low-price trial rays, and on a fixed set of
     off-law spectra.

   An unguarded Gauss design on a weakly entangled law fails both tests by tens of orders of
   magnitude, even with perfect nodes. The guarded design passes at t = 10⁻⁶ and 10⁻⁴ but loses
   13 bits off-law at t = 10⁻². On weak supports, use geometric bins or al-lower Statement 9.
4. **Do not use ε_{k,N} to choose N at these sizes.** It is 2 (vacuous) until N > 1.7(r−1)k. Use
   the measured elevation gains and a validated ray replay instead.
