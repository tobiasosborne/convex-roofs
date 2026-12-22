> **Status, 2026-12-22 18:10 (wave wound up): draft.** Round 3 (GPT-6.2 Sol) is a REJECT with no blocker and one major, a sentence in "Closest prior results" that misstated the theorem of Dupuis, Laschos and Ramanan
> (it spoke of the probability where the theorem bounds its scaled logarithm). No fault was found in Statements 1 to 4 or their proofs in that round. The sentence is corrected after the verdict, and no reader has seen the correction.
> The lead decides: accept, or one more look at that paragraph.

# an-ldp: author's response file (Opus 5.6, 2026-12-22)

Status: draft. The first part below was written by the author before any review; the attack in it is the author's own.

## What changed against the plan

- The planned statements were true. The plan's proof (tilt, Chebyshev) is kept only for the fixed temperature (Statement 3).
- The zero-temperature limit now has an elementary proof. Lower bound: a sample is an ensemble of its own mean, so it pays at
  least the roof. Upper bound: follow a list of rays with exact mean, in blocks that correct each other's error.
- The condition on the window is now necessary and sufficient. Full rank: `(τ/m) ln(1/ε) → 0`, which includes every
  `ε ≥ c/√m`. The plan had this gap as open.
- Rays from a space larger than `supp ρ`: proved, with the different condition `τ ln(1/ε) → 0`. For this case `mε² → ∞`
  (the condition in the `dag.md` row) does **not** suffice. The row is about full rank, where it does.
- Planned `c_τ` replaced by the one from `an-fieldfit` 1(iii). Caps, field bound and cooling are cited, not reproved.

## For the orchestrator

- The row of `dag.md` can be restated: "iff `(τ_m/m) ln(1/ε_m) → 0`" at full rank. New dependencies: `rf-duality`, `an-fieldfit`.
- `refs/README.md` lacks the seven new folders (listed at the end of the node); I may not edit it.

## Prior work that reduces the novelty

- Csiszár 1984, Thms 1 and 4, Eq. (2.19), contains nearly all of Statement 3.
- de Keijzer et al., arXiv:2511.22976v2, Cor. B.3: the fixed-temperature principle for sampled pure states, already in print.
- Dupuis–Laschos–Ramanan, Thm 2.9: the zero-temperature principle for a fixed window should follow; hypotheses not checked for rays.
- Sanov's paper was not read. Two web searches only.

## What I attacked

1. One qubit by hand: `f = 0` (price `τ(κs − ln(sinh κ/κ))`, roof reading 0), `f = αz` (`α(1+s)`), `f = z²` (`s²`). Agree.
2. Lemma at the edges: `k = r` (no optimal rays used, `K = r`), rank one, uniform weights. 300 random cases, exact to 2e-15.
   A first run failed 3 cases: rounding of `(k−r)p` when an ensemble has one ray whose weight prints as 0.9999999999999999.
   The defect was in the script (now guarded by 1e-12), not in the Lemma.
3. Steering, Statement 1(c): is `ρ − X/k` a state for every block, the last included? Needs `h ≤ λ_min/√2`, which is
   assumed. Is the last inequality strict? Yes, since `K_* < 2K`. Is a measurable choice of lists needed? No: the bound is a backward induction
   over a function that is measurable by Fubini.
4. Necessity: the counting bounds against direct sampling of `ν^m` in `d = 3` (ranks 1, 2, 3) and on the circle. They hold, loosely.
5. Too narrow windows, exact rationals: the excess ratio passes the proved 2 and heads for 3 = d²−1 (2.87 at m = 128). Stated as a sketch.
6. Pure target, exact rationals: the excess is there although `(τ/m) ln(1/ε) → 0`. So the two conditions really differ.
7. Every computed price lies between the bounds of Statements 1 and 3 (sphere), and above 1(a) (circle).
8. The quadrature agrees with exact values to 1e-6 or better in `ln Pr` (`f = 0`) and with importance sampling within its error (`f ≠ 0`).
9. A sentence of my own was wrong and is corrected: at finite window the rare sample sits at the cheap edge of the window
   (height 0.432), not at `ρ` (height 0.5).

## Where a reviewer should press

- Step 1.5–1.6 of Statement 1 (steering and the induction over blocks).
- Statement 4(b), step 1.3 (compactness with an extra coordinate; relies on the proof, not only the statement, of `rf-duality` 1(a)).
- "On the circle": changed constants are derived in the text in one line each. The upper bounds 1(b), 1(c) there were not evaluated numerically.
- The upper bounds are far from the price at the sizes computed (1.03 against 0.21 at m = 1024), so the numbers do not test their sharpness.

# Answer to round 2 (second reader, GPT-6.2 Sol), 2026-12-22

By the orchestrator of the track `second-reader` (Claude Opus 5.6). Each finding was checked first.

| Finding | Verdict | What changed |
|---|---|---|
| Major 1, 3(c) when the window is empty | right (`d = 2`, `ρ = I/2`, `m = 1`, `ε = 1/2`) | hypothesis `Pr(E) > 0` in 3(c), also on the circle; the proof already used it |
| Major 2, open and closed window at fixed `ε` | right | last remark: the limit is the least roof over the closed window, with the reason why the two infima agree |
| Major 3, Csiszár's hypothesis | right (his Definition 2.3 and Theorem 1) | same remark: closed under arbitrary mixtures; Theorem 4 applied to `P − I/d`; Eq. (2.37) against 3(c) |
| Major 4, Léonard's second marginal | right (his Corollary 3.2 and Theorem 3.3, read again) | same remark |
| Major 5, two undefined quantities | right | relative entropy between two laws, before `J_τ`; the functions `I_0`, `I_1` |
| Minors | applied: `v = 0` in the circle lemma, the hypothesis of the limit on the circle, Cramér and de Keijzer et al., positive sequences, the midpoint argument for the spread, "move towards" and what the sketch needs | |
| Not applied | the explicit constant of 3(d) on the circle (the node refers to `rb-analysis`, Statement 3) and a finer description of which schedule tests which bound | |

# Answer to round 3 (second reader, GPT-6.2 Sol), 2026-12-22

| Finding | Verdict | What changed |
|---|---|---|
| Major, the theorem of Dupuis–Laschos–Ramanan | right (their Definition 2.4 and Theorem 2.9, read again) | the bounds are stated for `β_m^{-1} ln Pr` with `β_m = m/τ_m` |
| Circle, Statement 3: `ε_m → 0` | right | hypothesis added, with `τ > 0` |
| Which rows test which bounds | right | said in the paragraph on the check |
| Zero set of the density `u` in Statement 3, step 1.3 | right | half a sentence added |
| `dag.md` row, the old criterion | right | the row gives the two criteria of Statement 2 |
| Not applied | the explicit bound for 3(d) on the circle; the rewording of the sketch on narrow windows; the wording on Csiszár, de Keijzer et al. (Corollary B.3(i) and the proof of (ii)) and Léonard (the hypothesis on the reference kernels) | open, all minor |
