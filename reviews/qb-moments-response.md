# Response to the review of qb-moments, round 1

Reviser: Claude Opus 5.6, 2026-12-22 (the author of the node is GPT-6.2 Astra). The review is `reviews/qb-moments.md`
(ACCEPT). No statement was changed, added or renumbered.

## Read this first

Nothing in the accepted node was found false. Three details of the review's own text were not copied as written:

- **Minor 1:** the review gives `min f ≈ 8.65e-5`, from a grid. The critical points of `f` on the meridian give
  `8.6439e-5`, so the node says `8.64e-5`. The ratio `4.3e-4` is unchanged.
- **Minor 3:** the review asks to call the slope of Statement 4 `β`, "as in Statement 3". `β` is already a fixed number
  there (`0.000947845544494`), and the five-copy slope is another one (`0.000947845293`). It is now `β_5`, next to `a_5`.
- **Minor 5:** the review says the floating values are "not informative beyond about 1e-9". The seven-copy value lies
  `4.9e-9` above the certified upper end, so the node says about `5e-9`.

## Minors (wave 7)

None had been applied before.

1. **"Smallest". Applied.** The two sentences left the Q.E.D. step for a remark after the proof, with the review's three
   points. `max f = 58/49` was rechecked exactly (`58/49 − F(s)` has a double root at the pole and no other real root).
   Source of the numbers: `scratch/w7-minors/moments_numbers.py`.
2. **Credit for the impossibility. Applied**, in both places: Prior work, and the Q.E.D. step of Statement 3, which now
   cites steps ⟨1⟩2 and ⟨1⟩4. Read: `refs/tura-2018-diagonal-symmetric-1706.09423`, Example E.1 and Eq. (105). The paper
   calls the state PPT-entangled; it does not print a separate proof of the entanglement there. The node therefore says
   "they present the state as PPT-entangled".
3. **Colliding letters. Applied as far as the review's fix goes.** The slope is `β_5`. The display letters `A`–`J` are
   `g_1`–`g_10` (`g_1`–`g_6` for two copies). The review names three more collisions without giving a new letter:
   `c = √(5/21)` against `c_ℓ`, `d` against `d_ij`, and `s` as parameter and as word index. They are unchanged.
4. **On the circle. Applied**, (a) and (b). The `depends` line now says [rb-bosons] Statement 1, the only one cited.
5. **Solver figures. Applied**, with the number above and the reviewer's `optimal` value at six copies, credited to the review.
6. **Sharper lower end. Declined.** The review calls it harmless, and it is a new constant.
7. **Worked line. Applied:** `m_11 = L(xz) − iL(yz)`.
8. **"Word". Applied**, defined at first use.
9. **Statement 4, step ⟨1⟩2. Applied.** The step cites [rb-beyond], Statement 5, and spells out how it gives `b_2j = R_f`.
   Scheiderer is still credited. The undefined "nonsingular affine real surface" is gone.
10. **A test of the printed displays. Not added:** `test/` is outside this job. Proposal below.

From "The two standards": Sturm's theorem has its one-line meaning. The suggestion to print the displays as averages of
monomials in the entries of `P` was not taken, because it would replace the entries in the moments `m_kh`.

## Proposal (unchecked by a reviewer, not in the node)

`scratch/w7-minors/check_displays.py` reads the four matrices and the sixteen entries out of the text of
`nodes/qb-moments.md` and compares them with tensor products of nine random complex spinors. It could become a test in
`test/qubit/moments/`, which is what nit 10 asks for. `scratch/` is not tracked.

## Checks after the edits

- Printed displays against tensor products (script above): largest error `8.9e-16` over the four matrices.
- `test/qubit/moments`: 10 passed, with the same solver warnings as before the edits.
- `src/qubit/moments/certificate.py`, run on a copy writing to scratch: the output equals `runs/qubit/qb-moments/exact.json`
  except for the checker's own hash, which differs because the copy has another output path.
- The node is Markdown and has no `.tex` source. Pandoc and pdflatex typeset it without a TeX error
  (`scratch/w7-qb-moments/`, figure left out). The project's own renderer was not run, since it writes to `print/`.
