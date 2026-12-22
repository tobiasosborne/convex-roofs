# Response to the review of qb-formation, round 1

Reviser: Claude Opus 5.6, 2026-12-22 (the author of the node is GPT-6.2 Astra). The review is `reviews/qb-formation.md`
(ACCEPT). No statement was renumbered. Statement 3 now names the partial transpose, as minor 3 asks.

## Read this first

- Nothing in the accepted node was found false, and no minor was found wrong.
- **Two cited papers are missing from `refs/` on this machine:** Hill–Wootters (the folder
  `refs/hill-1997-entanglement-quant-ph-9703041/` that the node names under "References fetched") and Regula–Adesso, which
  was in the same folder. I may not write to `refs/`, so for minors 6 and 7 I fetched both from arXiv (quant-ph/9703041,
  1606.06184) into `scratch/w7-minors/fetched-hill/` and `scratch/w7-minors/fetched-regula/`. `refs/` should get them back.
- **Out of date, not touched:** "Independent provider review and a second provider's implementation remain open", in
  "Reproducing the checks". The review has since taken place, with its own implementation.

## Minors (wave 7)

None had been applied before.

1. **Osborne (25) and (27). Applied** in Prior work, in the opening of "Three larger supports" and at Flag. Read:
   `refs/osborne-2005-rank-two-quant-ph-0203087`, (25)–(27) and the remark after (27). For Ladder the node says only that
   the bound agrees numerically with the upper end of the bracket. Equality needs minor 9, which is not in the node.
2. **Structure of the proofs. Applied.** Step ⟨1⟩1 of Statement 1 is now three steps: laws on the support sphere, the two
   roots, and `S = 0` exactly for `V = a⊗C²` or `C²⊗b`. The text of the justifications is the old one. The first step of
   Statement 2 and the first step of Statement 3 now claim the fact they prove.
3. **Partial transpose in Statement 3. Applied.** The proof says that positivity of `Γ_2` alone is not enough, marked
   numerical and credited to the review. Rechecked on five random supports of my own: with the condition the minimum
   equals `C²` to the six digits printed, without it it is strictly smaller each time (0.2200 against 0.2419, for example).
   [qb-moments] is accepted now, so "draft" was dropped at both places. In this proof it is cited for context only.
4. **Front matter. Applied.** `depends` lists every node cited by statement number: [rb-beyond] 1–2, [rb-formation] 1,
   [rb-closed] 3–4, [rf-flat] 1–2, [rf-ratio] 1, [rb-real] 1, [rb-symplectic] 4 and 6, [rb-toeplitz] 3, [rb-bosons] 1,
   [qb-moments] 1–4. It lists neither `qb-setup` nor `qb-symmetry`. The `dag.md` row names only four of these.
5. **Uhlmann (48)–(52). Applied**, one correction in three sentences. Read: `refs/uhlmann-1999-conjugated-concurrence-quant-ph-9909060`.
   Checked in numbers at overlaps 0.3 and 0.6: `⟨φ_-,Θφ_-⟩ = −a_-`. Formula (51) gives 0.763 on a product ray in the
   printed basis and 0 (to `2e-16`) with `iφ_-`.
6. **Credit for the chords. Applied**, in the introduction and in both entries of Prior work. Hill and Wootters say that `g`
   is constant along the axis and that the state splits into two pure states on the same cylinder. So the parallel chord is
   implied there and not stated, which is what the node now says.
7. **Agreement with Wootters. Applied**, in the review's first form. Hill–Wootters (18)–(20) were read.
8. **"Shortening by". Applied.**
9. **Ladder exactly. Declined for the node.** The review marks it optional and gives only a hint of the proof. See below.
10. **Table column. Applied:** "Certified bracket in bits". `src/qubit/formation/study.py:105` still prints the old heading.
11. **Undefined words. Applied**, all three.

From "The two standards": the sentence that no filter is needed for the general case opens the section on Statement 4, and
"planned" was dropped from "the planned ball symmetry node". Restating Statement 2 through the affine map `L` was not done:
it would rewrite an accepted statement and its proof.

## Proposals (unchecked by a reviewer, not in the node)

**A. Ladder is exact (minor 9).** On this support the pure entropy is `g(z) = H(t)` with `t = (1−z²)/4` and
`H(t) = 1 − Σ_{j≥1} a_j t^j`, `a_j = 1/[2j(2j−1) ln 2]`. Then `g'' = H''(t) z²/4 − H'(t)/2`. With `z² = 1 − 4t`, the
coefficient of `t^{j−1}` in `g''` is

    j [ (j − 1/2) a_j − (j+1) a_{j+1}/4 ] = j/ln 2 · [ 1/(4j) − 1/(8(2j+1)) ] > 0 .

So `g` is convex on `[−1,1]`, and Jensen gives `E_F ≥ g(r_z)`. On the axis two opposite azimuths at height `r_z` attain it.
The I-tangle `q = 1 − t = (3+z²)/4` is convex in `z` too, so `R_q = q(r_z)` there. Hence `E_F = g(r_z) = F(√R_q)` at every
axial target, and Osborne's bound (27) is an equality on the axis of Ladder. At `r_z = 1/3` the value is 0.83316271531
(numerical). The coefficient identity was checked in rationals for `j < 400`.

**B. An exact example for minor 3.** On `span{|00⟩,|11⟩}` take `Γ_2` pure, `a|00⟩ + b(|01⟩+|10⟩)/√2 + a|11⟩` with `b = 1/2`,
`a² = 3/8`. Its mean is `(√3/2, 0, 0)`, so `C² = 3/4`, while its energy is `2b² = 1/2`. The solver returns 0.5 without the
partial-transpose condition and 0.75 with it.

Script for both, and for the numbers above: `scratch/w7-minors/formation_numbers.py` (`scratch/` is not tracked).

## Checks after the edits

- `test/qubit/formation`: 8 passed, with the same solver warning as before the edits.
- `src/qubit/formation/certificate.py`: the three saved brackets are confirmed.
- The node is Markdown and has no `.tex` source. Pandoc and pdflatex typeset it without a TeX error
  (`scratch/w7-qb-formation/`, figure left out). The project's own renderer was not run, since it writes to `print/`.
