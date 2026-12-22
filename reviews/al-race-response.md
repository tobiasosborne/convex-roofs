# Response to review r1 of al-race

Author of the revision: Claude Opus 5.6. The reviewer's texts were checked before use; where they were wrong, the entry says so.
Numbers come from `runs/al-race/`, from `src/al-race/replay.py`, or from `scratch/al-race-r2/fields.py`.

## Majors

**1. Replay: adopted, version (b).** `runs/al-race/replay/` holds one file for each of the 25 gold and silver rows at `d = 20` (9.5 MB together, plus two
small files at `d = 3` for the tests): the field or axes of the lower end and the ensemble, or the axes of the symmetric template, of the upper end. `src/al-race/replay.py` recomputes both ends
without a search; the slowest row takes about 2¼ minutes, all but three take under 6 s. All 25 replay with the grade of the table (`runs/al-race/replay.jsonl`, section "Replay" of the node).
The ensembles of round 2 were gone, so they were solved again. For this `al-fast` was built from the unchanged `src/al-fast` in the scratch directory (`cargo build --release --offline`), and
the build was removed afterwards. Consequences: six rows at `d = 20` got a `U` lower by more than `10⁻⁴`, and one grade changed (`werner_pert-d20-e0.1`, silver to gold, gap 0.0489). On `filtered-d20-s1.0` the table's
`U = 1.6039` was not reproduced (1.6173, still silver); the node says so.
For every other row the node now says that nothing is stored (version (a), extended: the reviewer's sentence left out bound 12
with its own axes and the wide rows at `d = 20`). The log of the comparison with the prover's reference was lost, so the comparison was run again
(`runs/al-race/run_checks.py`, `prover-cmp.jsonl`); the figures quoted are the new ones.

**2. Numbers: adopted, after a check against the records.** All six replacements agree with `race-v2-d*.jsonl`. Two refinements: `purity2` took
3.5 s in round 2 and 10.6 s in round 1, and both are named; `rankone` at `d = 20` stops early after 6–11 s in four kinds of row, which the table now says.
The pair 3.4036 / 3.4810 was run again and kept (`runs/al-race/checks.jsonl`): 3.4036 and 3.4808 (the old 3.4810 was a slip or an older run). The two implementations differ by `6.9·10⁻⁶` on `random-d3-r4`.
The longer times in the old text have no run that I could find, so none is named.

**3. What the counts rest on: adopted.** `al-copies` is in `depends`, "under review" is gone, item 8 is replaced. The counts with `L = 0` and without al-copies are now columns
of the table, written by `make_tables.py`; on the round 2 records they agree with the reviewer's, also when the prover's upper end for white
noise is left out together with the lower members. With the new `U` of `werner_pert-d20-e0.1` the row for `d = 20` is 20/25, and 17/20 without al-copies. The instances are listed by name.

**4. Code: adopted.**
- `caf` refuses an `m` below the local ranks. One addition to the reviewer's fix: when `m` is allowed, the state is projected onto the top-`m` local space and Winter's bound is paid for the
  part cut off, so the value stays proved when a rank is only numerical. Tests: `test_caf_refuses_m_below_the_local_ranks`, `test_caf_with_m_on_a_state_of_small_local_rank`.
- Every handler in `race.py` writes the member and its error into `errors`; so does a refused block. `rankone` catches `ArithmeticError` field by field and counts the refusals. Tests:
  `test_failed_member_is_recorded`, `test_rankone_survives_a_refused_field`.
- One size was raced again with this record: `d = 3`, all 26 instances with new ensembles (`race-check-d3.jsonl`). No member failed and no field of
  `rankone` was refused, so its zero on `noise-d3-p0.5` is a true zero. Every `L` agrees with round 2 to `2·10⁻¹¹`, every `U` to `7·10⁻⁵`, and the counts are the same (24 / 26).
  The records at `d = 5, 10, 20` were written before this change and still cannot tell a failed member from one that was not tried.

**5. Missing parts: adopted, one text corrected.** The circle paragraph is right (checked on 60 points); bound 1 loses at most 0.202 there, not only "about 0.2". In "Is this the natural form?" the reviewer's list
(bounds 3, 7–12 are one inequality; 6 and 5 apart) is too short. Bounds 1, 2, 4 and 6 are the same inequality too: bound 1 has the field `log₂ ρ − log₂ ρ_A ⊗ 1`, bound 2 has
`sZ^Γ − c` with `Z` the sign of `ρ^Γ`, bound 4 a constant, bound 6 the sum of the fields of the blocks. Only continuity stands apart. The node gives the table; the fields of 1, 2 and 6 were
tested on random pure states (`fields.py`).

## Minors

1. Rounding rule: adopted.
2. "Certified": replaced by "validated" in the node, `bounds.py`, `copies.py`, `rankone.py`, `sphere.py`, `run_race.py`. The function `certify` keeps its name.
3. `e_known`: the argument is in bound 7, with the constant `dη/(e ln 2)`.
4. Paths: corrected.
5. Largest allowance on `U`: **the reviewer's `1.1·10⁻⁴` is also too small.** The two large runs on `random-d20-r400` in `upper-rows.jsonl`, one of which gives the `U` of the table, carry `3.3·10⁻⁴` and
   `3.1·10⁻⁴` (distances `7.7·10⁻¹¹` and `6.5·10⁻¹¹`; the old text said `2·10⁻¹¹` at most). The node now says both.
6. Tests: the three skips are gone (they read `runs/al-race/replay/`); `cubic_floor`, `filter_caf` and `prover_roof` have direct tests. Both files pass, 55 tests, no skips, run in two halves of 12 and 74 s.
7. Refusals: finite entries, integer dimensions, square dimensions for `continuity`; tested.
8. Tighter ceilings for `rankone`: **not adopted.** No grade changes, and the ceiling is the prover's code, which this node imports and does not edit.
9. Shorter proof for bound 12: adopted as a remark under "Is this the natural form?". I checked it. The reviewed proof stays that of al-copies.

## The parts not imported

- Rank-16 plan at `d = 5, 10`: run (`runs/al-race/rank16.jsonl`). `random-d5-r16` rises from 0.1201 to 0.2404 against `U = 0.4793` (281 s), `random-d10-r16` from 1.5522 to 1.7256 against 2.0019 (210 s). Both stay wide; no count changes.
- Recommendation 1: replaced, with a correction. The reviewer's 1.882 and 1.877 are the PPT band and the star test *before* the purity retune; after it they are 2.073 and 2.070 (`runs/al-copies/retuned.json`). The conclusion
  stands: the cubic gives 2.375 on the same draw. The most the cubic can reach on our state is 2.826 (3.1341 − 0.3084), and silver needs 2.806.

## The two standards

Terms: one clause each for partial transpose (with the Bell state), twirl, entanglement monotone, Schur-concave, perspective, supergradient, proximal cutting planes, Gaussian quadrature, Ginibre matrix, Gibbs form and `χ²`,
Fréchet derivative. "Holevo quantity" and "mutual information" are gone: bound 1 is now the concavity of the conditional entropy.
The scoreboard now comes right after the statement, and the change log is at the end. Nothing else was reordered.
