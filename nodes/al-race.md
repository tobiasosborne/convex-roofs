---
id: "al-race"
title: "Lower bounds for the entanglement of formation, raced"
status: "accepted"
depends: "[al-simplex]{.node}, [al-fast]{.node}, [al-lower]{.node}, [al-copies]{.node}, [rf-continuity]{.node}"
source: "nodes/al-race.md"
---

Numbers are *validated in double precision* (see "The rounding rule"), not certified. Lower ends are
displayed rounded down, upper ends rounded up. The history of this file is at its end.

*Status.* Accepted on 2026-12-22 after two rounds of review (`reviews/al-race.md`), except the passages marked ‡. Those were written on
that day by Claude Opus 5.6, and no other model has read them: the argument for bound 1 in its present wording, the written
argument for the smaller constant in bound 7, the projection in `caf`, the section on the circle, the table of fields and the shorter proof of
bound 12. No grade rests on them alone. Bound 1 is a known inequality, and an earlier version of this file had another proof of it. The step in bound 7 was in the
code since 2026-12-10 and gives the rank-2 rows; both reviews checked it. The race never uses the projection in `caf`.

## Statement

For a state `ρ` of two parties of `d` levels each, return an interval `[L, U]` containing the
entanglement of formation `E_F(ρ)`. `U` is the cost of an explicit ensemble found by the Rust
solver `al-fast`, rechecked here. `L` is the largest value among a portfolio of lower bounds,
each a proved inequality evaluated with floating-point allowances subtracted. A number that is
not proved is labelled "search" and never becomes `L`. Bounds 11 and 12 rest on
`nodes/al-copies.md`, accepted 2026-12-22.

Words used below. A *pure state* `ψ` of the pair is a unit vector, read as a `d × d` matrix `Ψ`;
its *reduced state* is `σ = ΨΨ†`, whose eigenvalues (the *Schmidt probabilities*) are the squares
of the singular values of `Ψ`; its *entanglement* is the entropy `S(ψ)` of that probability
vector, in bits (`log₂` throughout). An *ensemble* of `ρ` is a list of weights `p_i` and pure states `ψ_i` with
`Σ p_i ψ_iψ_i† = ρ`; its cost is `Σ p_i S(ψ_i)`, and `E_F(ρ)` is the least cost. The smallest
example: two qubits, where `E_F` is known in closed form (Wootters).

## The scoreboard

<!-- TABLES:counts -->

| d | Instances | Gold | Silver or better | Violations | Gold with `L = 0` | Silver or better with `L = 0` | Gold without al-copies | Silver or better without al-copies |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 26 | 24 | 26 | 0 | 4 | 7 | 23 | 26 |
| 5 | 28 | 19 | 26 | 0 | 1 | 5 | 19 | 25 |
| 10 | 30 | 21 | 25 | 0 | 1 | 3 | 18 | 22 |
| 20 | 31 | 20 | 25 | 0 | 1 | 2 | 17 | 20 |

<!-- /TABLES:counts -->

A grade says only that the interval is short. Where `U` itself is small it is reached with `L = 0`; the
two columns "with `L = 0`" count those instances. The last two columns leave out the members from
al-copies and its upper end for white noise. By name:

<!-- TABLES:rest -->

d = 3. Gold with L = 0: iso_rot-d3-t0.1, random-d3-r9, noise-d3-p0.2, thermal-d3-b0.5. Silver only, with L = 0: werner_rot-d3-f-0.2, random-d3-r8, filtered-d3-s1.0. Grade lower without al-copies: noise-d3-p0.9.

d = 5. Gold with L = 0: thermal-d5-b0.5. Silver only, with L = 0: iso_rot-d5-t0.1, werner_rot-d5-f-0.2, random-d5-r25, noise-d5-p0.2. Grade lower without al-copies: noise-d5-p0.9.

d = 10. Gold with L = 0: thermal-d10-b0.5. Silver only, with L = 0: iso_rot-d10-t0.1, werner_rot-d10-f-0.2. Grade lower without al-copies: filtered-d10-s0.3, filtered-d10-s1.0, noise-d10-p0.5, noise-d10-p0.9, thermal-d10-b8.0.

d = 20. Gold with L = 0: thermal-d20-b0.5. Silver only, with L = 0: werner_rot-d20-f-0.2. Grade lower without al-copies: random-d20-r8, random-d20-r16, filtered-d20-s0.3, filtered-d20-s1.0, noise-d20-p0.2, noise-d20-p0.5, noise-d20-p0.9.

<!-- /TABLES:rest -->

### At `d = 20`

Gold: `U − L` is at most 0.05 bit or 2 % of `U`. Silver: at most 0.2 bit or 10 %. The marks on `U` and the
names under "L from" are explained under "Results" and "The portfolio".

<!-- TABLES:d20 -->

| Instance | Rank | L | U | Exact | Gap | Grade | L from | Best floor (family) |
|---|---:|---:|---:|---:|---:|:-:|---|---|
| iso_rot-d20-t0.1 | 400 | 0.2940 | 0.2941* | 0.2940 | 0.0000 | gold | frame_iso | 0.0024 (topk_4) |
| iso_rot-d20-t0.5 | 400 | 2.0799 | 2.0800* | 2.0800 | 0.0000 | gold | frame_iso | 0.0027 (topk_4) |
| iso_rot-d20-t0.9 | 400 | 3.8735 | 3.8736* | 3.8735 | 0.0000 | gold | frame_iso | 0.0015 (topk_4) |
| werner_rot-d20-f-0.2 | 400 | 0.0814 | 0.0815* | 0.0815 | 0.0000 | gold | frame_werner | 0.0000 (topk_4) |
| werner_rot-d20-f-0.6 | 400 | 0.4689 | 0.4690* | 0.4690 | 0.0000 | gold | frame_werner+ | 0.0000 (topk_4) |
| werner_rot-d20-f-1.0 | 190 | 0.9999 | 1.0001§ | 1.0000 | 0.0001 | gold | frame_werner | 0.0001 (topk_4) |
| iso_pert-d20-e0.001 | 400 | 2.0762 | 2.0763* | – | 0.0000 | gold | caf | 0.0026 (topk_4) |
| werner_pert-d20-e0.001 | 400 | 0.4674 | 0.4675* | – | 0.0000 | gold | frame_werner | 0.0000 (topk_4) |
| iso_pert-d20-e0.01 | 400 | 2.0425 | 2.0434* | – | 0.0008 | gold | caf | 0.0027 (topk_4) |
| werner_pert-d20-e0.01 | 400 | 0.4535 | 0.4553§ | – | 0.0018 | gold | frame_werner | 0.0000 (topk_4) |
| iso_pert-d20-e0.1 | 400 | 1.7062 | 1.7605§ | – | 0.0541 | silver | caf | 0.0048 (topk_4) |
| werner_pert-d20-e0.1 | 400 | 0.3215 | 0.3705§ | – | 0.0489 | gold | frame_werner | 0.0006 (topk_4) |
| random-d20-r2 | 2 | 3.6045 | 3.6051§ | – | 0.0006 | gold | chart_bnb | 0.0011 (tau_quad[4]) |
| random-d20-r4 | 4 | 3.4807 | 3.5029 | – | 0.0220 | gold | moment_floor | 0.0012 (tau_quad[16]) |
| random-d20-r8 | 8 | 3.3700 | 3.4316§ | – | 0.0615 | gold | copies_floor (stored) | 0.0402 (tau_quad[16]) |
| random-d20-r16 | 16 | 3.0808 | 3.3165§ | – | 0.2356 | silver | copies_floor (stored) | 0.1096 (topk_4) |
| random-d20-r32 | 32 | 2.3808 | 3.1178† | – | 0.7369 | – | cubic_floor | 0.0344 (tau_quad[64]) |
| random-d20-r64 | 64 | 1.3168 | 2.7851† | – | 1.4682 | – | copies_floor | 0.0786 (topk_4) |
| random-d20-r400 | 400 | 0.0381 | 0.5616* | – | 0.5234 | – | log_product | 0.0120 (topk_4) |
| blocks-d20-a | 200 | 1.3086 | 1.3093§ | 1.3087 | 0.0005 | gold | locc_blocks | 0.0001 (topk_4) |
| blocks-d20-b | 150 | 2.0122 | 2.0126§ | 2.0122 | 0.0003 | gold | locc_blocks | 0.0002 (topk_4) |
| filtered-d20-s0.3 | 400 | 1.9306 | 1.9764† | – | 0.0457 | gold | rankone | 0.0381 (topk_4) |
| filtered-d20-s1.0 | 400 | 1.4977 | 1.6039 | – | 0.1061 | silver | rankone | 0.0402 (topk_4) |
| ppt-d20 | 24 | 0.2068 | 0.2138§ | – | 0.0068 | gold | locc_blocks | 0.0000 (topk_4) |
| noise-d20-p0.2 | 400 | 0.4339 | 0.5517§ | – | 0.1177 | silver | rankone | 0.0128 (topk_4) |
| noise-d20-p0.5 | 400 | 1.6113 | 1.6931† | – | 0.0817 | silver | rankone | 0.0492 (topk_4) |
| noise-d20-p0.9 | 400 | 3.1559 | 3.1927† | – | 0.0367 | gold | rankone | 0.0921 (topk_4) |
| thermal-d20-b0.5 | 400 | 0.0071 | 0.0493 | – | 0.0422 | gold | log_product | 0.0001 (topk_4) |
| thermal-d20-b2.0 | 400 | 0.3888 | 0.7973 | – | 0.4084 | – | log_product | 0.0026 (topk_4) |
| thermal-d20-b8.0 | 124 | 0.9507 | 1.4299† | – | 0.4791 | – | rankone | 0.0122 (tau_quad[64]) |
| shared-d20-r400 | 400 | 0.0368 | 0.5575 | – | 0.5205 | – | log_product | – |

<!-- /TABLES:d20 -->

31 instances at `d = 20`: 20 gold, 5 more silver, 6 wider; no violations. Round 2 had 19 gold and 6 more
silver, round 1 had 16 gold and 20 silver or better of 30. The change since round 2 is `werner_pert-d20-e0.1`, from silver
to gold. Its `L` is the same. Its `U` fell from 0.3772 to 0.3705 when it was solved again
for the stored ensembles, with the flags of `run_upper_adaptive.py` (adaptive number of atoms), which round 2 had not used on this row. The gap is 0.0489 against the limit 0.05, so this gold is a narrow one.

| Class at `d = 20` | Verdict | Open on which side |
|---|---|---|
| rotated isotropic, rotated Werner | gold (all six) | – |
| near-symmetric, distance `ε` | gold for `ε ≤ 0.05`; at `ε = 0.1` silver for isotropic (gap 0.055) and gold for Werner (0.049); open at `ε = 0.2` | at `0.1`, not separated; `rankone` gives 1.7043 against CAF's 1.7062 on the isotropic one |
| hidden blocks | gold | – |
| random, rank 2, 4, 8 | gold (`chart_bnb`; `moment_floor`; `copies_floor`, rank 8: [3.3700, 3.4316], 1.8 % of `U`) | – |
| random, rank 16 | silver (`copies_floor`, degree 4, 5 copies: [3.0808, 3.3165], 7.1 %) | lower: degree 4 loses 0.108 at the atoms |
| random, rank 32 | wide ([2.3808, 3.1178†], `cubic_floor`) | lower mainly: the cubic loses 0.3 at the atoms; the prover's PPT band test is not imported |
| random, rank 64 | wide ([1.3168, 2.7851†], degree 2 retuned) | lower: degree 2 loses 0.53 at the atoms |
| random, full rank (ours and the shared draw) | wide ([0.0381, 0.5616], [0.0368, 0.5575]) | both: the lower side is capped by the PPT relative entropy; the shared draw's `U` is the coder's settled value |
| local filter of an isotropic state | gold at `s = 0.3` ([1.9306, 1.9764†], `rankone`), silver at `s = 1` ([1.4977, 1.6039]) | lower at `s = 1` |
| bound entangled (PPT tiles) | gold (`[0.2068, 0.2138]`) | – |
| pure state plus white noise, signal weight `0.9, 0.5, 0.2` | gold ([3.1559, 3.1927†]), silver ([1.61138, 1.6931†], 4.8 %), silver ([0.4339, 0.5517], 0.118 bit) | lower at weight 0.5 and 0.2 |
| thermal | gold at `β = 0.5`; wide at `β = 2` ([0.3888, 0.7973]) and `β = 8` ([0.9507, 1.4299†], `rankone`) | lower mainly |

The noise row at signal weight 0.5 has `L = 1.61138` (1.6113 rounded down). An earlier message
gave it as 1.6114.

### Replay

Both ends of every gold and silver row at `d = 20`, recomputed by `src/al-race/replay.py` from the stored
files without a search (section "What was built"):

<!-- TABLES:replay -->

| Instance | Replayed L | Replayed U | Grade | Table L minus replayed L | Replayed U minus table U | Upper end | Certificate | Seconds | kB |
|---|---:|---:|:-:|---:|---:|---|---|---:|---:|
| iso_rot-d20-t0.1 | 0.29400 | 0.29403 | gold | 0 | 0 | symmetric state itself | frame_iso | 0 | 13 |
| iso_rot-d20-t0.5 | 2.07995 | 2.07997 | gold | 0 | 0 | symmetric state itself | frame_iso | 0 | 13 |
| iso_rot-d20-t0.9 | 3.87353 | 3.87354 | gold | 0 | 0 | symmetric state itself | frame_iso | 0 | 13 |
| werner_rot-d20-f-0.2 | 0.08146 | 0.08147 | gold | 0 | 0 | symmetric state itself | frame_werner | 0 | 13 |
| werner_rot-d20-f-0.6 | 0.46899 | 0.46900 | gold | 0 | 0 | symmetric state itself | frame_werner+ | 0 | 13 |
| werner_rot-d20-f-1.0 | 0.99999 | 1.00010 | gold | 0 | 0 | 760 atoms, mean off by 5e-15 | frame_werner | 0 | 596 |
| iso_pert-d20-e0.001 | 2.07621 | 2.07624 | gold | 0 | 0 | transported template, 550 columns | caf | 3 | 7 |
| werner_pert-d20-e0.001 | 0.46744 | 0.46748 | gold | 0 | 0 | transported template, 201400 columns | frame_werner | 36 | 13 |
| iso_pert-d20-e0.01 | 2.04256 | 2.04338 | gold | 0 | 0 | transported template, 550 columns | caf | 0 | 7 |
| werner_pert-d20-e0.01 | 0.45353 | 0.45529 | gold | 0 | 0 | 801 atoms, mean off by 6e-15 | frame_werner | 0 | 802 |
| iso_pert-d20-e0.1 | 1.70629 | 1.76044 | silver | 0 | 0 | 800 atoms, mean off by 7e-15 | caf | 0 | 796 |
| werner_pert-d20-e0.1 | 0.32152 | 0.37048 | gold | 0 | 0 | 801 atoms, mean off by 6e-15 | frame_werner | 0 | 802 |
| random-d20-r2 | 3.60451 | 3.60509 | gold | 0 | 0 | 4 atoms, mean off by 3e-15 | chart_bnb | 2 | 26 |
| random-d20-r4 | 3.48076 | 3.50281 | gold | 0 | 0 | 16 atoms, mean off by 4e-15 | moment_floor | 1 | 52 |
| random-d20-r8 | 3.37008 | 3.43156 | gold | 0 | 0 | 64 atoms, mean off by 4e-15 | copies_floor | 37 | 108 |
| random-d20-r16 | 3.08082 | 3.31641 | silver | 0 | 0 | 256 atoms, mean off by 5e-15 | copies_floor | 135 | 263 |
| blocks-d20-a | 1.30868 | 1.30923 | gold | 0 | 0 | 800 atoms, mean off by 9e-15 | locc_blocks | 1 | 480 |
| blocks-d20-b | 2.01222 | 2.01251 | gold | 0 | 0 | 800 atoms, mean off by 9e-15 | locc_blocks | 1 | 356 |
| filtered-d20-s0.3 | 1.93063 | 1.97660 | gold | 0 | +0.00024 | 800 atoms, mean off by 5e-15 | rankone | 5 | 809 |
| filtered-d20-s1.0 | 1.49770 | 1.61727 | silver | +0.00004 | +0.01338 | 801 atoms, mean off by 9e-15 | rankone | 5 | 809 |
| ppt-d20 | 0.20688 | 0.21373 | gold | 0 | 0 | 96 atoms, mean off by 5e-15 | locc_blocks | 3 | 204 |
| noise-d20-p0.2 | 0.43395 | 0.55165 | silver | 0 | 0 | 801 atoms, mean off by 7e-15 | rankone | 5 | 809 |
| noise-d20-p0.5 | 1.61138 | 1.69331 | silver | 0 | +0.00021 | 800 atoms, mean off by 1e-14 | rankone | 4 | 808 |
| noise-d20-p0.9 | 3.15576 | 3.19285 | gold | +0.00021 | +0.00017 | 801 atoms, mean off by 2e-14 | rankone | 5 | 809 |
| thermal-d20-b0.5 | 0.00712 | 0.04930 | gold | 0 | +0.00002 | 801 atoms, mean off by 5e-15 | log_product | 2 | 836 |

25 rows, 9.5 MB. Graded rows without a stored file: none. Rows whose replayed grade differs from the table's: none. Also stored, for the tests: random-d3-r2, random-d3-r4.

<!-- /TABLES:replay -->

All 25 graded rows replay, and each replayed interval has the grade of the table. Two remarks.

- *What the table has and the files have not.* On `filtered-d20-s1.0` the table's `U = 1.6039` is a run of round 1 whose
  ensemble was not kept. Solving again gave 1.6173, also silver. On `filtered-d20-s0.3`, `noise-d20-p0.5`,
  `noise-d20-p0.9` and `thermal-d20-b0.5` the stored `U` is higher than the table's by at most `2.5·10⁻⁴`, and on
  `noise-d20-p0.9` and `filtered-d20-s1.0` the stored `L` is lower by at most `2.2·10⁻⁴`.
- *What a replay shows.* It uses the same pricing code as the race, without the search. It shows that the
  stored field and ensemble give these numbers. It is not a second implementation. The first reviewer wrote one for part of the rows
  (`reviews/al-race.md`).

## What was built

| Path | What |
|---|---|
| `src/al-race/alrace/xp.py` | the array layer (NumPy now; every kernel batched; the rounding rule) |
| `src/al-race/alrace/core.py` | states, partial transpose, realignment, reduced states, domain checks |
| `src/al-race/alrace/scalar.py` | the isotropic envelope, the Werner function, Wootters' concurrence |
| `src/al-race/alrace/bounds.py` | the closed-form members (bounds 1–8 below) |
| `src/al-race/alrace/chart.py` | small rank: branch and bound on the rays of the support (bound 7) |
| `src/al-race/alrace/sphere.py` | rank two, first version: a field on the Bloch sphere (superseded by `chart.py`) |
| `src/al-race/alrace/logtest.py` | the logarithmic product test with an optimised `Y` (bound 9) |
| `src/al-race/alrace/external.py` | the prover's reference `src/al-lower/interface.py` as a race member (bound 8) |
| `src/al-race/alrace/mtree.py` | the tree on reduced matrices (al-lower Statement 11), a measurement |
| `src/al-race/alrace/bnb.py` | two-copy region branching and copy cuts, a measurement (it does not work) |
| `src/al-race/alrace/presolve.py` | local sectors and hidden blocks, as a local measurement |
| `src/al-race/alrace/race.py` | the race |
| `src/al-race/alrace/copies.py` | many copies: `copies_floor`, `cubic_floor` (bound 11) |
| `src/al-race/alrace/rankone.py` | a dominant pure component (bound 12) |
| `src/al-race/replay.py`, `make_replay.py`, `alrace/replayio.py` | recompute both ends of a stored row without a search; find and store the certificates |
| `src/al-race/alrace/floors.py` | the loss at the atoms, per family of entropy minorants |
| `src/al-race/alrace/upper.py` | runs `al-fast`, rebuilds the mean of its ensemble, rechecks `U` |
| `src/al-race/alrace/suite.py` | the benchmark suite, rebuilt from seeds |
| `test/al-race/test_bounds.py`, `test_members.py` | tests on instances with known answers, the refusals, five replays |
| `runs/al-race/run_upper.py`, `run_race.py` | upper endpoints and the race; outputs `upper.jsonl`, `race-v1-d<d>.jsonl` |
| `runs/al-race/run_floors.py`, `run_caps.py`, `run_logprod.py` | floors, log-test ceilings, optimised log test |
| `runs/al-race/run_growth.py`, `run_mtree.py`, `run_chart_long.py` | the growth curves of the two trees; long ray-chart runs |
| `runs/al-race/run_upper_rows.py`, `run_sweep.py` | upper endpoint against atoms; the near-symmetric sweep |
| `runs/al-race/run_rank16.py`, `run_checks.py` | the rank-16 plan at `d = 5, 10` (`rank16.jsonl`); two comparisons quoted below (`checks.jsonl`, `prover-cmp.jsonl`) |
| `runs/al-race/replay/`, `replay.jsonl` | the stored certificates and ensembles, and what the replay returned |
| `runs/al-race/make_tables.py` | every table of this node, into `runs/al-race/tables.md` |

Every bound is a pure function `bound(state, **options) → Result(value, kind, time, record)`;
the record names the inequality, its source, its hypotheses and how floating point was rounded.
The records of the race (`race-*.jsonl`) do not hold the field or the ensemble, so a row cannot be
checked from them alone.

**Replay.** For the gold and silver rows at `d = 20`, `runs/al-race/replay/<instance>.npz` holds what a
check needs: the field in a stored basis of the support with the nodes and the number of copies, or
the axes with `(b, c)`, or the local unitary; and the ensemble behind the upper end, or the axes and the
parameter of its symmetric template. `src/al-race/replay.py` recomputes both ends from that file and
the seed of the state, with no search. It uses the pricing code of the race, so it is a replay
and not a second implementation. The certificates were found again for this purpose, on ensembles
that were solved again, because the first ones were not kept. The table under "Replay" above gives the result.
For the other rows (every row at `d = 3, 5, 10`, and the wide rows at `d = 20`) nothing is stored: a
lower end from bounds 6, 7, 9, 10, 11 or 12 is checked by running the member again on an ensemble
made by `make_replay.py ensemble`, `run_upper.py` or `run_upper_adaptive.py`. The solver may then return
another ensemble than the one behind the table.

**The rounding rule** (`xp.py`). A proved number here rests on LAPACK eigenvalues and singular
values in binary64. We use the standard backward-error statement (the computed eigenvalues of a
Hermitian `n × n` matrix `A` are the exact ones of `A + E`, `‖E‖₂ ≤ c n u ‖A‖₂`, `u = 2⁻⁵³`) with
Weyl's inequality, and allow `8 n u ‖A‖_F` per eigenvalue. Every eigenvalue and singular
value is moved by its allowance in the direction that weakens the bound. Three things are not
charged: the last evaluation of `ε₂` and of Wootters' formula (about `10⁻¹⁵`; the reviewer saw
`frame_werner` exceed an exact value by `1.2·10⁻¹⁵`), the rounding of the outcome states in
`locc_blocks`, `filter_caf` and `wootters_pairs` (about `10⁻⁷` bit by Winter's bound; an estimate), and the
`10⁻¹⁰` by which `State` lets an input miss positivity. This is an allowance, not interval
arithmetic. The numbers are *validated in double precision* (proved modulo the backward
stability of LAPACK), not *certified* in the sense of `CLAUDE.md` rule 6. The member
`prover_roof` and the final evaluation of `log_product` use the prover's interval scalars on
top of the same LAPACK kernels.

## The portfolio

(Each item: the inequality, why it holds, the source read locally, which costs `f` it holds for,
and its cost at `d = 20`.)

### 1. Conditional entropy

`E_F(ρ) ≥ max(S(ρ_A) − S(ρ), S(ρ_B) − S(ρ), 0)`. *Proved.* ‡ The difference `S(ρ) − S(ρ_A)` (the
conditional entropy) is a concave function of `ρ`; this is the strong subadditivity of the entropy.
On a pure state it equals `−S(ψ)`. So for every ensemble `S(ρ) − S(ρ_A) ≥ −Σ p_i S(ψ_i)`. Entropy only.
Three eigendecompositions.

### 2. Chen, Albeverio and Fei

`E_F(ρ) ≥ co R_m(Λ)`, `Λ = max(‖ρ^Γ‖₁, ‖R(ρ)‖₁)`, `m = min(d_A, d_B)` (Chen, Albeverio, Fei,
PRL 95, 210501 (2005), Theorem, Eqs. (6)–(11); `refs/chen-2005-eof-lower-bound-quant-ph-0511155`, read). Here
`ρ^Γ` is the partial transpose, `ρ` with the two indices of `B` exchanged: entry `(ab, a'b')` moves to
`(ab', a'b)`. A product state stays positive. The Bell state `(|00⟩ + |11⟩)/√2` gets the eigenvalues
`½, ½, ½, −½`, so its trace norm (the sum of their moduli) is 2. `co` is the largest convex function
below a given one. `R(ρ)` is the realigned matrix (entry `(ab, a'b')` moved to
`(aa', bb')`), and `R_m(λ)` the least entropy of a Schmidt probability vector `μ` on `m` entries
with `(Σ√μ_i)² = λ`. The proof (CAF Eq. (10)): for a pure state both trace norms equal
`(Σ√μ_i)²` (CAF Eq. (4)); both norms are convex; `co R_m` is convex and nondecreasing. Entropy
only (another `f` needs its own `R`).

*What we do not take from the source.* CAF's explicit formula, Eq. (12), is stated there as
proved only for `m = 2, 3` ("we have strong evidence for its correctness for arbitrary m"), and
the reduction `R = R_{1,m−1}` of Terhal and Vollbrecht (PRL 85, 2625 (2000), Lemma 2;
`refs/terhal-2000-eof-isotropic-quant-ph-0005062`) rests for `d = 3` on an unpublished proof (their
note [8]). We use neither. We take from Terhal–Vollbrecht only the Lagrange argument after
Lemma 1 (Eqs. (13)–(16)): a minimiser has its nonzero entries in at most two values, solving a
quadratic, Eq. (16). We take the minimum over *all* two-value candidates (every multiplicity
pair `(n, k)`, `n + k ≤ m`, both roots), which is `R_m` itself.

*The envelope, proved here.* `R_m` is nondecreasing on `[1, m]`. Proof: take `λ₁ < λ₂` and a
minimiser `μ` at `λ₂`. Move weight continuously from the smallest nonzero entry of `μ` to the
largest, then from the next, until `μ` becomes `(1, 0, …, 0)`. Each move makes the vector more
ordered (it majorises the previous one), so the entropy does not increase, and `(Σ√μ_i)²`
decreases continuously from `λ₂` to `1`. It passes `λ₁` at some `μ'` with `H(μ') ≤ H(μ)`, so
`R_m(λ₁) ≤ R_m(λ₂)`. ∎ Hence on a grid `1 = l₀ < … < l_K = m`, `R_m ≥ R_m(l_k)` on
`[l_k, l_{k+1}]`, and the lower convex hull of `(1, 0)` and the points `(l_{k+1}, R_m(l_k))` is
a convex, nondecreasing function below `R_m`, hence below `co R_m`. We use `K = 2·10⁵` points
(denser near both ends) and subtract `10⁻¹²`. Against the closed form of the isotropic formation
it is below by at most `4·10⁻⁵` bit at `d = 2 … 20` (test `test_iso_envelope_*`).

*Validation asked for in the brief.* On the isotropic state at `d = 10`, `F = 2/3`, rotated by a
random local unitary, the bound returns `2.0011128` against the exact `2.0011260`; the
conditional entropy gives `0.1938` there (`test_caf_exact_on_rotated_isotropic`).

### 3. Frames: overlaps after a local unitary

For every unitary `V` on `A`, with `Φ_V = vec(V)/√d`:

- isotropic frame: `E_F(ρ) ≥ co R_d(d⟨Φ_V|ρ|Φ_V⟩)` (Terhal–Vollbrecht Lemma 1, after the local
  unitary; they average `ρ` over the local unitaries that fix `Φ`, a *twirl*, which cannot raise `E_F`). Dominated by bound 2, since `d⟨Φ_V|ρ|Φ_V⟩ = tr(ρ^Γ (dP_{Φ_V})^Γ) ≤ ‖ρ^Γ‖₁`, the
  partial transpose of `dP_{Φ_V}` being a rotated swap, of operator norm one. Kept only to
  measure that.
- Werner frame: `E_F(ρ) ≥ ε₂(max(0, −w))`, `w = tr(ρ F_V)`, `F_V = (V⊗1)F(V†⊗1)` the swap rotated
  on `A`, `ε₂(c) = h₂((1 − √(1 − c²))/2)` (Vollbrecht and Werner, PRA 64, 062307 (2001), Eq. (56)
  and the pure-state inequality derived before it, §IV.C; `refs/vollbrecht-2001-symmetry-
  quant-ph-0010095`, read). Since `F_V^Γ = d P_{Φ_V}`, `w = d⟨Φ_V|ρ^Γ|Φ_V⟩`; we minimise it by
  the polar iteration from the lowest eigenvector of `ρ^Γ` and random starts. Any `V` gives a
  valid bound.

**The brief's claim that bound 2 "dominates every twirl-after-alignment bound" holds for the
isotropic twirl and fails for the Werner twirl.** Measured: on rotated Werner states bound 2
gives `0.337` against the exact `1` at `d = 3`, `f = −1`, and `0.0009` against `0.469` at
`d = 20`, `f = −0.6`; the Werner frame is exact there (`test_frame_werner_exact_and_caf_not_on_
rotated_werner`). The prover's `al-lower` Statement 2 says the same.

### 4. Subspace bounds (the support `V` of `ρ`)

- `subspace_overlap`: every pure `ψ ∈ V` has largest Schmidt probability
  `max_{a,b}|⟨ab|ψ⟩|² ≤ max ⟨ab|Π_V|ab⟩ = max ⟨a b̄|Π_V^Γ|a b̄⟩ ≤ λ_max(Π_V^Γ) =: h`, so its
  entropy is at least the least entropy of a probability vector with entries `≤ h`, which is
  that of `(h, …, h, 1 − kh)`, `k = ⌊1/h⌋` (a concave function on a polytope is least at a
  vertex). Any `f` that does not decrease when the probabilities are made more equal (*Schur-concave*).
- `purity2`: `ψ ⊗ ψ` lies in the symmetric square of `V`, and `tr σ_A² = ⟨ψψ|F_A|ψψ⟩` with `F_A`
  the swap of the two `A` factors; so `tr σ_A² ≤ P := λ_max(F_A on Sym²V)` and
  `S(ψ) ≥ −log₂ tr σ_A² ≥ −log₂ P` (Jensen). Matrix elements:
  `⟨v_i v_j|F_A|v_k v_l⟩ = tr(Ψ_i†Ψ_l Ψ_j†Ψ_k)`. Dense, dimension `r(r+1)/2`.

Both need the support. A numerical rank `r` is chosen; the discarded part (with the eigenvalue
allowance) has trace distance `ε` to the kept, renormalised state, and Winter's continuity bound
for `E_F` is subtracted (Winter, CMP 347, 291 (2016), Cor. 4: `½‖ρ − σ‖₁ ≤ ε` implies
`|E_F(ρ) − E_F(σ)| ≤ δ log₂ d + (1 + δ) h₂(δ/(1 + δ))`, `δ = √(ε(2 − ε))`;
`refs/winter-2015-tight-continuity-1507.07775`, read). For an exactly low-rank input this costs
about `10⁻⁵` bit (the square root of the rounding level).

### 5. Continuity from the aligned symmetric state

`E_F(ρ) ≥ E_F(σ) − Winter(½‖ρ − σ‖₁)`, `σ` the isotropic (or Werner) state with the same
overlap in the frame found by bound 3, whose `E_F` is the envelope (or `ε₂`) value.

### 6. Local measurements: hidden blocks and two-qubit sectors

`E_F` does not increase on average under a local measurement whose outcome is kept (it is an
*entanglement monotone*; Vidal,
J. Mod. Opt. 47, 355 (2000), `refs/vidal-1998-entanglement-monotones-quant-ph-9807077`; Bennett
et al., PRA 54, 3824 (1996)). So for complete local projections `{P_k}` on `A`, `{Q_l}` on `B`:
`E_F(ρ) ≥ Σ p_kl E_F(ρ_kl)`, and any bound may be used for each block. It is an equality when
`ρ` is a direct sum over the sector pairs (join the blocks' optimal ensembles).

- `presolve` proposes the sectors: the operators `tr_B[ρ(1⊗X)]` (random `X`) and `ρ_A` are block
  diagonal in the hidden sectors of `A`; their joint eigenbasis and the pattern of nonzero matrix
  elements give the sectors (same on `B`). The tolerance only chooses the measurement; the
  inequality holds for any choice. `locc_blocks` races each block and sums.
- `wootters_pairs`: sectors of two basis vectors on each side; each `2 × 2` block by Wootters
  (PRL 80, 2245 (1998), Eqs. (9)–(10); `refs/wootters-1998-formation-quant-ph-9709029`). Any
  local bases; the race tries the presolve bases, the marginals' eigenbases, then random ones.
- `filter_caf`: a two-outcome local filter `{A, √(1 − A†A)}` on one side, bound 2 on both
  outcomes. Any contraction `A`; the race tries `ρ_A^{−1/2}`-type filters, then random ones.

### 7. Small rank: branch and bound on the rays of the support (`chart_bnb`)

*The bound.* Let `V` be the support of `ρ` (rank `r`) and `W` any Hermitian matrix on `V`. Every
ensemble of `ρ` lives in `V`, so `Σ p_i S(ψ_i) = tr(Wρ) + Σ p_i [S(ψ_i) − ⟨ψ_i|W|ψ_i⟩]`, hence

  `E_F(ρ) ≥ tr(Wρ) + e(W)`, `e(W) = min over unit ψ ∈ V of g(ψ) = S(ψ) − ⟨ψ|W|ψ⟩`.

This is the field bound of al-simplex Statement 12 restricted to the support. We take `W` from
the upper ensemble (`W = Herm(Sρ⁻¹)`, al-simplex Statement 12), for which `tr(Wρ) = U` and
`g = 0` at every atom, so `e(W) ≤ 0` and `−e(W)` is the gap the field leaves. The whole work
is a *proved lower bound on `e(W)`*, a minimisation over the rays of an `r`-dimensional
space, done by branch and bound. There is no relaxation: as the boxes shrink the bound tends
to `tr(Wρ) + e(W)` exactly.

*Charts.* In an orthonormal basis `v_1 … v_r` of `V`, every ray has a representative
`ψ̃ = v_k + Σ_{j≠k} z_j v_j` with `|Re z_j|, |Im z_j| ≤ 1` (take `k` the index of a largest
component). So `r` boxes `[−1, 1]^{2r−2}` cover all rays.

*One box, proved here.* Let the box have centre `ψ_0` and offsets `δ` with `|δ| ≤ D`. Write
`Q = ψ̃ψ̃† = L(δ) + δδ†`, `L(δ) = ψ_0ψ_0† + ψ_0δ† + δψ_0†` (affine in `δ`), and let `σ(X)` be the
reduced state on `A` of `X` (linear). With `S_h(X) = t·S(X/t)` (`t = tr X`) the entropy of
the normalised matrix times its trace, `g(ψ) = [S_h(σ(Q)) − tr(WQ)]/|ψ̃|²`. Fix `η ∈ (0, 1)` and
let `φ_η(y) = −y log₂ y` for `y ≥ η` and `φ_η(y) = y log₂(1/η)` for `y < η` (the chord from `0`,
continued as a straight line to negative `y`). Then:

1. `φ_η` is concave on the whole real line (the slope drops at `η`, from `log₂(1/η)` to
   `log₂(1/η) − 1/ln 2`, and each piece is concave), so `X ↦ tr φ_η(X)` is concave on Hermitian
   matrices, and the function `F_η(X) = t·tr φ_η(X/t)`, `t = tr X` (its *perspective*), is concave and of degree one on
   `{tr X > 0}`, with **no positivity condition**.
2. On positive `X`, `φ_η ≤ −y log₂ y` on `[0, 1]` (a chord lies below a concave function), so
   `F_η(X) ≤ S_h(X)`; and `φ_η ≥ 0` on `[0, 1]`, so `F_η(X) ≥ 0`.
3. Concave and of degree one means superadditive: `F_η(X + Y) ≥ F_η(X) + F_η(Y)`. With
   `Y = σ(δδ†) ≥ 0`: `S_h(σ(Q)) ≥ F_η(σ(Q)) ≥ F_η(σ(L(δ)))`.
4. `−tr(Wδδ†) ≥ −λ_max(W)₊ D²`.

So the numerator is at least `[F_η(σ(L(δ))) − tr(W L(δ))] − λ_max(W)₊D²`.

‡ *A smaller constant once something is known.* Steps 3 and 4 drop `F_η(σ(δδ†)) − tr(Wδδ†)`. Suppose
`e(W) ≥ e₀` is already proved. For the unit vector `u = δ/|δ|` of the support,
`S(u) − ⟨u|W|u⟩ ≥ e(W) ≥ e₀`. Also `F_η(σ(uu†)) ≥ S(u) − dη/(e ln 2)`, because `−y log₂ y − φ_η(y) = y log₂(η/y)` for
`y < η`, which is at most `η/(e ln 2)`, and there are at most `d` eigenvalues (`d` the smaller local dimension). So the
dropped term is at least `|δ|²(e₀ − dη/(e ln 2))`, and `λ_max(W)₊` may be replaced by
`min(λ_max(W)₊, max(0, dη/(e ln 2) − e₀))`. At the start `e₀ = −λ_max(W)₊`, since `S ≥ 0`. Later `e₀` is the smallest lower bound
over the boxes that still cover all rays, which is proved before it is used. This is `e_known` in
`chart.py`.

The bracket is
concave in `δ`, so its minimum over the box is attained at one of the `2^{2r−2}` vertices. We
need only `tr L(δ) > 0` at the vertices (affine, so then on the box). Divide by `|ψ̃|² ∈
[(|ψ_0| − D)², (|ψ_0| + D)²]` with the sign taken into account. Each `η` gives a valid bound;
the box takes the best of `η ∈ {10⁻², 10⁻³, 10⁻⁵, 10⁻⁸}`. If `tr L > 0` fails, the box falls back to
continuity: the normalised rays in it are within trace distance `T ≤ D/|ψ_0|` of the centre, so
`S ≥ S(ψ_0) − T log₂(d − 1) − h₂(T)` (Audenaert–Petz; Winter CMP 2016, Lemma 1; `T ≤ 1 − 1/d`),
and `⟨W⟩` moves by at most `2‖W‖T`.

*Why the error is of second order.* Away from rays whose reduced state is singular, `σ(L)` is
positive and `F_η = S_h` for small `η`. The loss is the dropped `δδ†`, which is `O(D²)`. Near a ray
`ψ_0` whose reduced state has a kernel vector `u`, `u†σ(L)u = 0` exactly (`Ψ_0†u = 0` kills both
linear terms). So the negative eigenvalue of `σ(L)` comes only from the coupling, is `O(D²)`, and
costs `O(D² log(1/η))`. **This matters in practice.** The first version required `σ(L) ≥ 0` at
the vertices and used continuity elsewhere, which is first order in `D` with a logarithm. At
rank 3 the atoms of the upper ensemble sit exactly on such rays: Schmidt probabilities such as
`(0.843, 0.157, 0)` at `d = 3` (a generic 3-dimensional subspace of `C³ ⊗ C³` meets the curve of
Schmidt rank two). On `growth-d3-r3` the first version reached gap `0.18` bit in 240 s; the
present one reaches `10⁻⁴` bit in 18 s.

*Branching.* Keep the boxes in a list, split the ones with the smallest lower bound (512 at a
time) in half along their widest coordinate, and stop when the smallest lower bound reaches a
target, is within tolerance of the best value of `g` seen (box centres and the atoms of the upper
ensemble), or at a time limit. A stopped run still gives a proved bound: the smallest lower bound
over the live boxes.

*Rounding.* Eigenvalues of each `σ(L)` carry the allowance `8 d u ‖σ‖_F`, multiplied by the
largest slope of `φ_η` (`log₂(1/η) + 1/ln 2`, plus one). Other terms carry a relative `10⁻¹²`. The
support is cut at numerical rank `r` with Winter's Cor. 4 for the discarded part, as in bound 4.
Entropy only, but any concave cost of degree one works the same way.

*The rank-two predecessor (`chart2`, `sphere.py`).* An earlier member for rank two covered the
Bloch sphere of the support by triangles and fitted an affine field by a linear programme. It
gives the same numbers (e.g. `random-d10-r2`: `2.49253` against `U = 2.49261`) in about 60 s
where `chart_bnb` needs under a second. It is kept in the code and not raced.

### 8. The prover's reference (`prover_roof`)

`src/al-lower/interface.py`, function `roof` (the prover's code, called and not edited), as one
more member. Its candidates are:

- conditional entropy;
- partial transpose and realignment, with the isotropic envelope at fixed purity;
- an aligned Werner axis;
- the *logarithmic PPT product test*, the `log T` field family of `nodes/al-lower.md`
  Statement 3: `T > 0` with `⟨ab|T|ab⟩ ≤ 1` on products gives `W = log₂ T`.

Scalars are evaluated in interval arithmetic. A verified trace-distance allowance for the
factorisation is subtracted. Equal local dimensions only. Cost at `d = 20`: a few seconds.

### 9. The logarithmic product test with an optimised `Y` (`log_product`)

`E_F(ρ) ≥ tr(ρ log₂(I − Y^Γ))` for every `Y ≥ 0` with `I − Y^Γ > 0` (`nodes/al-lower.md`,
Statement 3; on a product vector `Y^Γ` has the nonnegative expectation of `Y` on `a ⊗ b̄`). The
right side is concave in `Y`. We maximise it by projected gradient ascent with backtracking
(`logtest.py`; the gradient is the partial transpose of the matrix `Z` with
`tr(ρ[log(T + E) − log T]) = tr(ZE)` to first order in `E`, the *Fréchet derivative* of the logarithm at `T`
applied to `ρ`). The final `Y = ZZ†` is then evaluated by the prover's checked evaluator, so the
number reported is the prover's evaluation of our `Y`.

*Measured.* Optimising `Y` properly adds almost nothing over the prover's six steps:

| Instance | Prover's six steps | Optimised `Y` |
|---|---:|---:|
| `random-d10-r100` | 0.03640 | 0.03640 (search value 0.0368) |
| `random-d10-r64` | 0.12358 | 0.12365 |
| `noise-d10-p0.2` | 0.12032 | 0.12032 |
| `thermal-d10-b2.0` | 0.32834 | 0.35805 (the one exception) |

The ascent stops at a point where no projected step improves. Since the objective is concave,
that point is the family's maximum to the optimiser's tolerance. The family is at its ceiling,
not under-optimised. Its ceiling is the relative entropy of entanglement with respect to PPT
states (`reviews/al-lower-F.md`). The table "Logarithmic product test against its ceiling"
below gives the prover's explicit upper bound on that ceiling next to each value.

### 10. The whole-spectrum polynomial floor (`moment_floor`; al-lower Statement 16)

Let `p` be the polynomial of degree `2j` with `p(0) = 0` that matches `−x log₂ x` in value and
slope at `j` positive nodes. Then `p ≤ −x log₂ x` on `x ≥ 0`: the interpolation remainder has
the sign of the derivative of order `2j + 1`, which is positive. So for every pure `ψ` in the
support, `S(ψ) − ⟨ψ|W|ψ⟩ ≥ Σ_n c_n tr σ_ψⁿ − ⟨ψ|W|ψ⟩`, a polynomial of degree `2j` in `ψ` and in
`ψ̄`. Lifted to `N ≥ 2j` symmetric copies of the support, its minimum is at least one smallest
eigenvalue, of a matrix of side `C(r + N − 1, N)`. There is no branching.

- *The code.* Everything numerical is the prover's, imported and not edited: the frame and
  error terms (`support_caps.Support`), the symbols and lift (`moment_caps`,
  `polynomial_price.lift`), and the node fit (`moment_benchmark.propose`).
- *Ours* (`moments.py`): the support and the factor, cut with Winter's Cor. 4 as in bound 4;
  the field (the upper ensemble's witness, moved into the prover's frame); the screen; and the
  sizes. The prover's `moment_price` refuses rank above 4 and sides above 1500. Beyond those we
  run the same steps without the guard.
- *The screen.* The polynomial's loss at the atoms,
  `Σ p_i [S(ψ_i) − Σ_k p(λ_k(ψ_i))]`, floors its gap (Statement 9). It is known before any
  eigenvalue problem, so a degree whose loss already exceeds the room left is not priced.
- *Example.* On `random-d3-r4` it gives `0.4873` against `U = 0.5184` (gold) in 5 s, at degree 8
  and 16 copies (side 969). The tree on rays took 20 minutes for `0.5090`.

**The tree on rays (bound 7) is superseded as a bound wherever bound 10 closes the root.** It
stays useful as an independent certificate of the same quantity, `tr(Wρ) + e(W)`, by a
different method, and as the exact limit when a polynomial's screen fails.

### 11. More copies, better nodes, a refitted field (`copies_floor`, `cubic_floor`; nodes/al-copies.md)

The same bound as 10, `E_F ≥ tr(Wρ) + λ_min(lift_N(Σ c_n M_n) − W)`, with the prover's four
improvements (`nodes/al-copies.md`, accepted; we import `src/al-copies/` and edit nothing):

- *Nodes* (Statement 3). On a given preparation, the best polynomial of degree `2j` below
  `−x log₂ x` interpolates at the `j` Gaussian quadrature nodes of `x dμ`, where `μ` collects the
  atoms' Schmidt probabilities. (These are the `j` points whose weighted sum gives the integral
  of every polynomial of degree below `2j` exactly.) This minimises the loss at the atoms. It does not always win
  after the eigenvalue step. On `random-d20-r4` at 16 copies, the quadrature nodes give 3.4036
  and al-lower's fitted nodes 3.4808, with the same field (`runs/al-race/checks.jsonl`). The race tries both.
- *Field* (Statement 4). For a fixed polynomial and copy number, the best field solves a concave
  problem. The prover proposes fields by maximising the smallest of the tangent planes found so
  far, minus a quadratic term that keeps the steps short (*proximal cutting planes*). Only a fresh
  shifted Cholesky factorisation accepts one. Example: rank 8 at `d = 20` rises from 3.3548 to 3.3618 at 7 copies.
- *Copies above the degree.* Raising `N` is monotone (compression to the symmetric space). The
  last copy can be priced without storing the lift: the packed block-column Cholesky (at rank
  16, side 15 504, 1 GB).
- *Cubic and retuned quadratic.* At rank 17–40 the cubic interpolates at 0, a validated ceiling
  `B` on the Schmidt probabilities in the support, and one double node. At degree 2, the price
  implies a cap on the average purity of every preparation, hence `E_F ≥ −log₂(cap)`.

Ours: the support, the starting field (the upper witness), the atoms, the plan of degree and copy
number by rank under a budget, and the screen. The two implementations of the same eigenvalue
problem (ours of bound 10 through al-lower, this one through al-copies) agree to `6.9·10⁻⁶` on
`random-d3-r4` at 12 copies (`runs/al-race/checks.jsonl`). The difference is in the error terms each charges (test
`test_copies_floor_rank4_matches_moment_floor_and_below_U`).

### 12. A dominant pure component, priced over all pure states (`rankone`; nodes/al-copies.md Statement 9)

Pick local bases `u_i`, `v_i`, a positive vector `b` and a real vector `c`. Put
`ξ = Σ b_i |u_i v_i⟩` and the two local penalties `C_A = Σ c_i |u_i⟩⟨u_i|`,
`C_B = Σ c_i |v_i⟩⟨v_i|`. For every pure `φ`,

`⟨φ|ξ⟩⟨ξ|φ⟩ − ½⟨φ|C_A ⊗ I + I ⊗ C_B|φ⟩ − S(φ) ≤ max over Schmidt probability vectors q of [(b·√q)² − c·q − H(q)]`.

That is the prover's reduction (two linear assignment problems). The prover's `ceiling` bounds
the right side from above by two scalar grids. Averaging over any preparation:

`E_F(ρ) ≥ ⟨ξ|ρ|ξ⟩ − ½ tr(ρ_A C_A) − ½ tr(ρ_B C_B) − K`.

It needs only matrix elements of `ρ`: no support, no rank, no symmetry. So it applies to every
full-rank class.

- *Ours.* The trial axes are the Schmidt axes of the top eigenvector of `ρ` and of the three
  heaviest atoms. The trial fields are the prover's two families, built from that vector's own
  Schmidt spectrum. The fit of `(b, c)` is the prover's exchange (`noise_fit.py`) with this
  state's objective in place of its white-noise formula. Ours too is the allowance for computed
  axes that are not exactly orthonormal (polar factors; at `d = 20` about `10⁻¹³`).
- *A cheap screen.* The coarse ceiling (15 × 12 grid) is itself valid. If even its best value is
  0.25 bit below the incumbent, the member stops.

**Upper end for a pure state with white noise.** If `ρ = (1−e)|ψ⟩⟨ψ| + e I/d²`, detected from the
spectrum, the prover's twirled preparation gives `U = (1 − e − a) S(ψ) + a Φ(X)`. Here `a` is the
signal mass that the noise lets one replace by phase-twirled products or completed diagonals. We
add Winter's modulus for the distance between `ρ` and that form built from the computed top
eigenvector (`≤ 10⁻¹⁴`). It improves `U` only at weak noise. At `e = 0.5, 0.8` al-fast is lower.

### Agreement with the prover's implementation

The prover's reference (`src/al-lower/interface.py`), with its log product test switched off, and our bounds 1, 2 and 3
were run on the same 84 states at `d = 3, 5, 10` (`runs/al-race/run_checks.py`, output `prover-cmp.jsonl`; the log of
round 1 is lost, and these are new runs).

- Conditional entropy, partial transpose and realignment (59 instances): both use the same inequality. The
  prover's value is below ours every time, by at most 1.03 times the allowance it charges for the factorisation of
  the input. That allowance is at most `2.6·10⁻⁵`, `7.8·10⁻⁵` and `3.9·10⁻⁴` bit at `d = 3, 5, 10`.
- Werner axis (24 instances): on 20 of them ours is larger by at most 1.14 times that allowance. On the other four
  it is larger by more, because `frame_werner` searches for the local bases and the reference takes fixed ones:
  `thermal-d5-b2.0` by 0.0254, `random-d3-r4` by 0.0183, `blocks-d10-a` by 0.0098, `blocks-d5-a` by 0.0007.
- On `noise-d3-p0.2` the reference returns the trivial bound 0.

Our `topk` floors agree with the prover's to four decimals (next section).

## The screen: loss at the atoms

(From `explore/lower-bounds/advisor-atom-loss.md`; checked.) If a bound replaces `S` by a
minorant `m ≤ S` and proves `L = tr(Wρ) + (lower bound on min_ψ [m(ψ) − ⟨ψ|W|ψ⟩])`, then for
*every* ensemble, averaging `m(ψ_i) − ⟨ψ_i|W|ψ_i⟩ ≥ (that lower bound)` gives
`Σ p_i m(ψ_i) ≥ L`. So `U − L ≥ Σ p_i [S(ψ_i) − m(ψ_i)]` for the ensemble behind `U`, whatever
the field and the relaxation. With branching into regions `R_k` with minorants `m_k`, the same
holds with the largest `m_k(ψ_i)` among the regions containing `ψ_i`. One reduced state per atom:
seconds. `floors.py` computes it for: `−log₂ q` (`q = tr σ²`); the best line `a − bq`;
the least entropy at fixed purity `S_min(q)`; Muse's Idea 3 (a quadratic minorant tight at a
reference state `τ`, one `τ` for all atoms); the *Gibbs form*, `S(σ) = −tr σ log₂ τ − D(σ‖τ)` with the relative
entropy `D` replaced by its upper bound `(tr(σ τ^{−1/2} σ τ^{−1/2}) − 1)/ln 2` (a `χ²` distance); Muse's Idea 3 with `K` regions (one `τ` per cluster of atoms, each atom taking its best
region: the floor of an ideal branched bound); and the prover's tail minorant `topk_k`
(`nodes/al-lower.md`, "What survives the atom test": keep the `k` largest Schmidt probabilities,
replace the tail by its mass and purity). These are numerical floors, not bounds.

*Check against the prover.* On the same stored ensembles, our `topk` floors at `d = 10` are
`0.0156, 0.0072, 0.0018` (`r = 100`, `k = 1, 2, 4`) and `0.1857, 0.1112, 0.0273` (`r = 8`).
The prover's table gives `.01562, .00718, .00177` and `.18575, .11121, .02735`. They agree.

*The floors say which families to race* (table below; `runs/al-race/floors-d<d>.jsonl`):

- Purity-only minorants (`neglog_q`, `line_q`, `smin_q`) leave `0.1`–`0.5` bit on random states
  at `d = 10` of every rank, so tangent pricing of the purity cannot reach gold there. We built
  `purity2` only as far as low rank, where it is cheap, and did not run large two-copy
  computations at full rank.
- One global `τ` (`tau_quad`) is no better.
- Regions (`tau_quad[K]`) bring the floor under `0.01` at low rank. They do not at rank `≥ 32`
  and `d = 10`: there are too few atoms per region, and the regions are fitted, not covering.
- `topk_4` is about `0.03` or less at every rank at `d = 10`. At `d = 20` it passes only at full
  rank (0.012); at ranks 2–64 it leaves 0.08–0.12 bit. Its pricing over all pure states is not
  built (the prover says the same).

## Branching on reduced-state regions with a two-copy relaxation: measured, does not work

The advisor's second instruction asked for branching on regions of the reduced state
(`tr(σ_A X)` in intervals, enforced by multipliers), with whole-reduced-state minorants (Muse
Idea 3), and for how the number of regions needed for gold grows. We built it at `d = 3, 5`
(`src/al-race/alrace/bnb.py`). The pure-state minimisation `min_ψ m(ψ) − ⟨ψ|W|ψ⟩` with Muse's
quadratic minorant `m` becomes a smallest eigenvalue on the symmetric square of the support
(`ψ ⊗ ψ`, two copies), and a region becomes one-body constraints with multipliers. **All
numbers in this section are search diagnostics without rounding allowances, not bounds.**

| Instance (`U`) | One region | 4 regions | 16 regions | Floor at 16 regions |
|---|---:|---:|---:|---:|
| `random-d3-r4` (0.518) | −0.08 | −1.07 | −1.28 | 0.002 |
| `random-d3-r9` (0.048) | −0.53 | −1.94 | −3.50 | 0.002 |
| `noise-d3-p0.9` (0.751) | −0.006 | −0.149 | −0.181 | 0.004 |

(Regions: k-means of the reduced states of the upper ensemble; `W` and multipliers fitted
jointly by steps along a slope of the concave function being maximised, a *supergradient*. The floor column is `tau_quad[16]` of `floors.py`.) **The value falls as regions are added**, while the floor of
the minorant family falls to about `0.002` bit. Each region gets a reference state `τ` that is
sharper on its own atoms. But the two-copy ground state is not confined to the region by
one-body multipliers, and the sharper quadratic is much more negative away from `τ`. The error of
the relaxation (how far the lowest two-copy eigenvector is from a product `ψ ⊗ ψ`) grows faster
than the floor shrinks. With one region and `τ = tI` and `W` optimised:

- `random-d3-r4` gives `0.185` (`U = 0.518`);
- `random-d5-r8` gives `0.44` (`U = 0.96`);
- `random-d3-r9` gives `−0.008`;
- with `τ = ρ_A` all three are much worse (`−0.66` to `−1.33`).

*Muse Idea 1 (partial-transpose cuts across the two copies).* `(ψ⊗ψ)(ψ⊗ψ)†` has a positive
partial transpose across the copies, so any `Y ≥ 0` gives the valid cut `−tr(Y^{Γ_copy} ·)`.
With 40 cuts fitted to the violating eigenvectors:

| Instance (`U`) | Before cuts | After 40 cuts |
|---|---:|---:|
| `random-d3-r4` (0.518) | 0.180 | 0.210 |
| `noise-d3-p0.9` (0.751) | 0.188 | 0.406 |
| `random-d3-r9` (0.048) | −0.029 | −0.024 |

On `random-d5-r8` the value went from 0.435 to 0.401, because the cut optimiser did not
converge. The cuts help, but are far from gold.

**Conclusion.** The obstacle is the relaxation error, not the minorant. Branching on
reduced-state regions *inside* a two-copy relaxation does not converge as regions are added.
The branching that does converge is on the rays themselves (bound 7): no relaxation, the error
in each box is of second order, and the count of boxes is the growth curve the advisor asked
for (below). Its limit is the dimension `2r − 2` of the space of rays.

## Every bound: source, hypotheses, cost

| Member | Inequality and source | Hypotheses | Cost at `d = 20` (measured) | Costs `f` |
|---|---|---|---|---|
| `cond` | concavity of the conditional entropy, bound 1 | none | three eigensolves, < 0.1 s | entropy |
| `caf` | Chen–Albeverio–Fei Theorem; envelope proved here (bound 2) | none | one 400×400 eigensolve and one SVD, < 1 s | entropy |
| `frame_iso` | Terhal–Vollbrecht Lemma 1 after a local unitary | `d_A = d_B` | polar iterations, seconds; dominated by `caf` | entropy |
| `frame_werner` | Vollbrecht–Werner Eq. (56) after a local unitary | `d_A = d_B` | polar iterations, seconds | entropy |
| `subspace_overlap` | proved here (bound 4) | rank `< d_A d_B` | one 400×400 eigensolve | Schur-concave |
| `purity2` | Jensen on the symmetric square (bound 4) | rank `r`, `r(r+1)/2 ≤ 2100` | `r = 64`: one dense 2080×2080 eigensolve: 3.5 s in round 2, 10.6 s in round 1 | entropy |
| `continuity` | Winter Cor. 4 from the aligned symmetric state | `d_A = d_B` | negligible after the frames | entropy |
| `locc_blocks` | LOCC monotonicity (Vidal 2000) over presolve sectors | none (any measurement is valid) | presolve probes, < 1 s, then each block | any monotone |
| `wootters_pairs` | Wootters Eqs. (9)–(10) on two-level sectors | none | `d²` 4×4 blocks | entropy |
| `filter_caf` | LOCC monotonicity plus `caf` on both outcomes | none | one `caf` per filter | entropy |
| `chart_bnb` | proved here (bound 7) | rank `r`; practical for `r ≤ 3`, borderline at `r = 4` | `r = 2`: under 1 s; `r = 3`: about 10⁴–10⁵ boxes, seconds to a minute | concave, degree one |
| `prover_roof` | `nodes/al-lower.md` Statements 2, 3 (bound 8) | `d_A = d_B`, `d² ≤ 500` | a few seconds | entropy |
| `log_product` | `nodes/al-lower.md` Statement 3, optimised `Y` (bound 9) | `d_A = d_B` | 400×400 eigensolves per step; 10–60 s | entropy |
| `moment_floor` | `nodes/al-lower.md` Statement 16 (bound 10); the copy architecture is Tóth–Moroder–Gühne Eq. (10) and van Cleemput–Gühne–Rico Eqs. (17), (22) | rank `r`, side `C(r+N−1, N)` with `N ≥` degree; `d_A = d_B` | one eigensolve of that side: rank 4 at degree 8, side 969, seconds | entropy (any `f` with a polynomial minorant) |
| `copies_floor` | `nodes/al-copies.md` Statements 1, 3, 4 (bound 11) | as bound 10; plan by rank | rank 4: 5–10 s; rank 8 (degree 6, 8 copies, refit, packed): about 92 s; rank 16 (degree 4, 5 copies, side 15 504): about 270 s, 1 GB | entropy (any `f` with a verified polynomial minorant) |
| `cubic_floor` | `nodes/al-copies.md`, "An odd degree" (bound 11) | rank 17–40; ceiling `B < 1` | rank 32: side 5 984 | entropy |
| `rankone` | `nodes/al-copies.md` Statement 9, two local penalties (bound 12) | `d_A = d_B ≤ 100`; any rank | `d = 20`: 42–90 s with the fit, 6–11 s where the coarse grid stops it; `d = 5`: 9–17 s with the fit | entropy |

Measured but not raced:

- `chart2` (superseded by `chart_bnb`);
- the reduced-matrix tree `mtree` (al-lower Statement 11);
- two-copy region branching and copy cuts `bnb` (both measured below, both negative).

## Results

All tables are generated by `runs/al-race/make_tables.py` from the run records:

- the race: `race-v1-d<d>.jsonl`, `race-v1b-d<d>.jsonl`, `race-v2-d<d>.jsonl`, `rank16.jsonl`;
- the screen: `floors-d<d>.jsonl`;
- the trees: `growth.jsonl`, `mtree.jsonl`, `chart-long.jsonl`;
- the upper endpoints: `upper.jsonl`, `upper-rows.jsonl`, `upper-adaptive.jsonl`, `transport.jsonl`;
- the replay: `replay.jsonl`;
- the later members and checks: `sweep.jsonl`, `caps.jsonl`, `logprod.jsonl`, `moments.jsonl`.

The per-instance tables for all four sizes and the Pareto frontiers are in
`runs/al-race/tables.md`.

How the numbers were put together:

- Round 2: the race ran with a 20-second budget for the cheap members plus a separate budget for
  the al-copies members, at `d = 3, 5, 10, 20` (`race-v2-d<d>.jsonl`). The round-1 records are
  `race-v1-d<d>.jsonl`. Later proved values on the same states are merged as before.
- The adaptive al-fast `U` (marked `†`) was merged after the race. Inside the race the
  heavy members used the earlier `U` only to decide when to stop, so no lower end depends on it.
- The two members added after it (`log_product`, `moment_floor`) were run separately on the same
  states and merged. A larger proved value replaces the raced `L`, and the "L from" column says so.
- The bound-entangled class was raced again (`race-v1b-d<d>.jsonl`) once the polynomial floor
  could run on each presolve block; "(rerun)" marks those rows.
- `U` is the cost of the `al-fast` ensemble, recomputed and rechecked. The mean of the returned
  ensemble is rebuilt and compared with the input in trace norm. Winter's modulus of that
  distance is added to `U`: at most `1.1·10⁻⁴` bit in every run but the two large ones on
  `random-d20-r400`, where the distance is `7.8·10⁻¹¹` and `6.6·10⁻¹¹` and `3.4·10⁻⁴` and `3.1·10⁻⁴` bit (rounded up) are added.
- `U§` marks the cost of an ensemble solved again for the first review and, at `d = 20`, stored.
  "(stored)" under "L from" marks a lower end that came out higher when its field was recomputed from that ensemble.
- `U*` marks a lower checked cost: from a larger `al-fast` run, or, for the near-symmetric
  states, from the transported preparation of al-lower Statement 13 (the prover's
  `direct_upper`, column by column).

Every value of every member was checked against `U` and any known exact value. There were no
violations.

*Failed members.* Since the first review the race writes the error of a member that fails into the record. The
26 instances at `d = 3` were raced again this way (`race-check-d3.jsonl`): no member failed, every `L` agrees
with round 2 to `2·10⁻¹¹`, and the grades are the same. The records at `d = 5, 10, 20` are older. There a member that is
missing may have failed or may not have been tried.

### Pareto frontier at d = 20 (all sizes in `runs/al-race/tables.md`)

<!-- TABLES:pareto20 -->

Each entry: member, mean value over the class instances, mean seconds. A member is listed if no other member is both faster on average and higher on average.

| Class | d | Frontier (member: mean L / mean s) |
|---|---:|---|
| blocks | 20 | locc_blocks: 1.660 / 61 |
| filtered | 20 | cond: 0.000 / 0.024; wootters_pairs: 0.249 / 0.038; frame_iso: 1.536 / 0.063; caf: 1.538 / 0.065; rankone: 1.714 / 77 |
| iso_pert | 20 | cond: 0.000 / 0.042; wootters_pairs: 0.049 / 0.042; caf: 1.942 / 0.094 |
| iso_rot | 20 | cond: 1.016 / 0.032; frame_iso: 2.082 / 0.072; caf: 2.082 / 2.2 |
| noise | 20 | cond: 0.804 / 0.027; frame_iso: 1.402 / 0.063; caf: 1.411 / 0.077; rankone: 1.734 / 83 |
| ppt | 20 | moment_floor: 0.000 / 0.44; log_product: 0.000 / 59; locc_blocks: 0.207 / 1.1e+02 |
| random | 20 | cond: 0.955 / 0.027; subspace_overlap: 1.273 / 0.069; purity2: 2.129 / 0.53; moment_floor: 2.160 / 63 |
| shared | 20 | wootters_pairs: 0.000 / 0.011; cond: 0.000 / 0.016; wootters_bases: 0.000 / 0.018; caf: 0.005 / 0.037; prover_roof: 0.037 / 2.4; log_product: 0.037 / 6.6 |
| thermal | 20 | cond: 0.275 / 0.023; prover_roof: 0.384 / 4.7; log_product: 0.429 / 93 |
| werner_pert | 20 | wootters_bases: 0.000 / 0.024; cond: 0.000 / 0.037; wootters_pairs: 0.000 / 0.039; frame_werner+: 0.307 / 0.066; frame_werner: 0.414 / 0.084 |
| werner_rot | 20 | subspace_overlap: 0.333 / 0.029; frame_werner+: 0.517 / 0.076; frame_werner: 0.517 / 0.097 |

<!-- /TABLES:pareto20 -->

### Growth curve 1: the tree on rays (bound 7)

Random rank-`r` states of `d × d`. For each run: boxes processed until the proved gap first
reached silver, gold, 0.01 and 0.001 bit. The rank-2 and rank-3 rows were run before the
bootstrap of the second-order constant (`e_known` in `chart.py`); the rank-4 and rank-5 rows
also before that, with 300 s each. The long runs below use the final code.

<!-- TABLES:growth -->

| d | r | U | L at stop | Gap at stop | Boxes to silver | to gold | to gap 0.01 | to gap 0.001 | Seconds to gold | Seconds |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 2 | 0.7134 | 0.7130 | 0.0004 | 254 | 1022 | 3070 | 7166 | 0.0 | 0 |
| 4 | 2 | 1.1203 | 1.1199 | 0.0004 | 254 | 1022 | 3070 | 6142 | 0.1 | 0 |
| 5 | 2 | 1.5486 | 1.5479 | 0.0006 | 254 | 1022 | 3070 | 5118 | 0.1 | 0 |
| 6 | 2 | 1.7223 | 1.7217 | 0.0006 | 254 | 1022 | 3070 | 7166 | 0.1 | 0 |
| 3 | 3 | 0.6120 | 0.6111 | 0.0009 | 14845 | 42493 | 100861 | 245245 | 3.2 | 16 |
| 4 | 3 | 1.0601 | 1.0592 | 0.0009 | 15869 | 45565 | 90621 | 173565 | 1.8 | 8 |
| 5 | 3 | 1.3858 | 1.3849 | 0.0009 | 13821 | 37373 | 78333 | 160253 | 2.3 | 12 |
| 6 | 3 | 1.7455 | 1.7445 | 0.0009 | 17917 | 63997 | 151037 | 319997 | 14.6 | 67 |
| 3 | 4 | 0.4841 | 0.3583 | 0.1258 | 598012 | not reached | not reached | not reached | – | 300 |
| 4 | 4 | 0.9275 | 0.6175 | 0.3100 | not reached | not reached | not reached | not reached | – | 300 |
| 5 | 4 | 1.3231 | 0.8784 | 0.4447 | not reached | not reached | not reached | not reached | – | 300 |
| 3 | 5 | 0.2696 | -2.5118 | 2.7815 | not reached | not reached | not reached | not reached | – | 301 |
| 4 | 5 | 0.8552 | -1.6989 | 2.5541 | not reached | not reached | not reached | not reached | – | 301 |

<!-- /TABLES:growth -->

**What the curve says.** The count depends on the rank and hardly on `d`. That fits: the
search space is the `2r − 2` real dimensions of the rays of the support, whatever the size of
the parties. A box costs one `d × d` eigenvalue problem per vertex, `2^{2r−2}` vertices.

| Rank | Boxes to gold |
|---:|---|
| 2 | about 10³ |
| 3 | about 4·10⁴ to 6·10⁴ |
| 4 | silver after 6·10⁵ at `d = 3`; gold not reached in 300 s |
| 5 | far from silver in 300 s |

That is a factor of about 45 per unit of rank between ranks 2 and 3. With the final code (the
bootstrapped constant) and 20 minutes, rank 4 reaches gold at `d = 3`: `random-d3-r4` gives
`L = 0.5090` against `U = 0.5184`, after 2.7·10⁶ boxes. The race had `0.248` there. So the
factor from rank 3 to rank 4 is about 60, and each box costs 4 times more (64 vertices against
16). At `d = 20` rank 2 takes under a second, and rank 3 should take about a minute (measured
at `d = 6`: 15 s; the suite has no rank-3 instance). Rank 4 is a matter of tens of minutes in
NumPy (the long run below), and rank `≥ 5` is out of reach of this bound as built.

The long runs were stopped after the first instance: the polynomial floor (next section)
closes rank 4 at every size in seconds, so the tree on rays is superseded at ranks 3 and 4.
It stays as an independent check at rank 2 and 3.

<!-- TABLES:chartlong -->

| Instance | Rank | L | U | Gap | Grade | Boxes processed | Seconds |
|---|---:|---:|---:|---:|:-:|---:|---:|
| random-d3-r4 | 4 | 0.5090 | 0.5185 | 0.0094 | gold | 2711548 | 1200 |

<!-- /TABLES:chartlong -->

### The polynomial floor across the suite (al-lower Statement 16)

Every instance of numerical rank `≤ 32`, degrees 8, 6, 4, 2 (highest first, stop at gold),
`N ≥` degree copies with side `≤ 2000`, and side `≤ 7000` at rank 9–16. The loss at the atoms
is computed first; a degree whose loss exceeds the silver allowance is not priced.

<!-- TABLES:moments -->

Per instance with numerical rank <= 32: every degree tried (highest first, stop at gold), its loss at the atoms (a floor on its gap), the lifted side, the proved L.

| Instance | Rank | Degree | Loss at atoms | Side | L | U | Gap | Grade | Seconds |
|---|---:|---:|---:|---:|---:|---:|---:|:-:|---:|
| iso_rot-d3-t0.1 | 9 | 4 | 0.0188 | 495 | 0.0000 | 0.0486 | 0.0486 | gold | 10.0 |
| iso_rot-d3-t0.5 | 9 | 4 | 0.0612 | 495 | 0.0000 | 0.6144 | 0.6144 | – | 9.6 |
| iso_rot-d3-t0.5 | 9 | 2 | 0.2858 | – | 0.0000 | 0.6144 | 0.6144 | screened out | 0.1 |
| iso_rot-d3-t0.9 | 9 | 4 | 0.0357 | 1287 | 0.8001 | 1.3850 | 0.5848 | – | 9.8 |
| iso_rot-d3-t0.9 | 9 | 2 | 0.1787 | 1287 | 0.3652 | 1.3850 | 1.0197 | – | 8.0 |
| werner_rot-d3-f-0.2 | 9 | 4 | 0.0217 | 495 | 0.0000 | 0.0815 | 0.0815 | silver | 9.8 |
| werner_rot-d3-f-0.2 | 9 | 2 | 0.0526 | 45 | 0.0000 | 0.0815 | 0.0815 | silver | 8.0 |
| werner_rot-d3-f-0.6 | 9 | 4 | 0.0261 | 1287 | 0.1678 | 0.4690 | 0.3011 | – | 5.1 |
| werner_rot-d3-f-0.6 | 9 | 2 | 0.1837 | 1287 | 0.0774 | 0.4690 | 0.3915 | – | 4.5 |
| werner_rot-d3-f-1.0 | 3 | 8 | 0.0000 | 45 | 0.9999 | 1.0001 | 0.0000 | gold | 0.2 |
| iso_pert-d3-e0.001 | 9 | 4 | 0.0613 | 495 | 0.0000 | 0.6121 | 0.6121 | – | 5.8 |
| iso_pert-d3-e0.001 | 9 | 2 | 0.2852 | – | 0.0000 | 0.6121 | 0.6121 | screened out | 0.0 |
| werner_pert-d3-e0.001 | 9 | 4 | 0.0265 | 1287 | 0.1665 | 0.4672 | 0.3006 | – | 6.6 |
| werner_pert-d3-e0.001 | 9 | 2 | 0.1835 | 1287 | 0.0756 | 0.4672 | 0.3914 | – | 8.7 |
| iso_pert-d3-e0.01 | 9 | 4 | 0.0626 | 495 | 0.0000 | 0.5919 | 0.5919 | – | 13.0 |
| iso_pert-d3-e0.01 | 9 | 2 | 0.2803 | – | 0.0000 | 0.5919 | 0.5919 | screened out | 0.1 |
| werner_pert-d3-e0.01 | 9 | 4 | 0.0277 | 1287 | 0.1473 | 0.4485 | 0.3011 | – | 13.2 |
| werner_pert-d3-e0.01 | 9 | 2 | 0.1819 | 1287 | 0.0578 | 0.4485 | 0.3906 | – | 8.7 |
| iso_pert-d3-e0.1 | 9 | 4 | 0.0651 | 495 | 0.0000 | 0.3994 | 0.3993 | – | 9.5 |
| iso_pert-d3-e0.1 | 9 | 2 | 0.2155 | – | 0.0000 | 0.3994 | 0.3993 | screened out | 0.0 |
| werner_pert-d3-e0.1 | 9 | 4 | 0.0355 | 1287 | 0.0008 | 0.3025 | 0.3016 | – | 6.1 |
| werner_pert-d3-e0.1 | 9 | 2 | 0.1461 | 45 | 0.0000 | 0.3025 | 0.3025 | – | 5.5 |
| random-d3-r2 | 2 | 8 | 0.0080 | 17 | 0.8248 | 0.8405 | 0.0157 | gold | 0.5 |
| random-d3-r4 | 4 | 8 | 0.0069 | 969 | 0.4873 | 0.5185 | 0.0311 | gold | 3.9 |
| random-d3-r8 | 8 | 6 | 0.0168 | 1716 | 0.0000 | 0.1373 | 0.1373 | silver | 112.8 |
| random-d3-r8 | 8 | 4 | 0.0361 | 330 | 0.0000 | 0.1373 | 0.1373 | silver | 24.0 |
| random-d3-r8 | 8 | 2 | 0.0858 | 36 | 0.0000 | 0.1373 | 0.1373 | silver | 22.3 |
| random-d3-r9 | 9 | 4 | 0.0154 | 495 | 0.0000 | 0.0477 | 0.0477 | gold | 5.9 |
| blocks-d3-a | 5 | 8 | 0.0000 | 1820 | 0.1098 | 0.2345 | 0.1246 | silver | 23.0 |
| blocks-d3-a | 5 | 6 | 0.0011 | 1820 | 0.1043 | 0.2345 | 0.1302 | silver | 26.5 |
| blocks-d3-a | 5 | 4 | 0.0186 | 1820 | 0.0856 | 0.2345 | 0.1488 | silver | 26.1 |
| blocks-d3-a | 5 | 2 | 0.0988 | 15 | 0.0000 | 0.2345 | 0.2345 | – | 23.8 |
| filtered-d3-s0.3 | 9 | 4 | 0.0693 | 495 | 0.0000 | 0.5448 | 0.5447 | – | 6.9 |
| filtered-d3-s0.3 | 9 | 2 | 0.2649 | – | 0.0000 | 0.5448 | 0.5447 | screened out | 0.0 |
| filtered-d3-s1.0 | 9 | 4 | 0.0451 | 495 | 0.0000 | 0.1578 | 0.1577 | silver | 7.4 |
| filtered-d3-s1.0 | 9 | 2 | 0.1001 | 45 | 0.0000 | 0.1578 | 0.1577 | silver | 4.9 |
| ppt-d3 | 4 | 8 | 0.0025 | 165 | 0.0000 | 0.2138 | 0.2137 | – | 3.5 |
| ppt-d3 | 4 | 6 | 0.0044 | 969 | 0.2068 | 0.2138 | 0.0068 | gold | 3.5 |
| noise-d3-p0.2 | 9 | 4 | 0.0000 | 495 | 0.0000 | 0.0001 | 0.0000 | gold | 12.0 |
| noise-d3-p0.5 | 9 | 4 | 0.0265 | 495 | 0.0000 | 0.2070 | 0.2070 | – | 12.1 |
| noise-d3-p0.5 | 9 | 2 | 0.1063 | 45 | 0.0000 | 0.2070 | 0.2070 | – | 8.7 |
| noise-d3-p0.9 | 9 | 4 | 0.0507 | 1287 | 0.3598 | 0.7515 | 0.3916 | – | 5.0 |
| noise-d3-p0.9 | 9 | 2 | 0.2125 | – | 0.0000 | 0.7515 | 0.7514 | screened out | 0.0 |
| thermal-d3-b0.5 | 9 | 4 | 0.0027 | 495 | 0.0000 | 0.0062 | 0.0061 | gold | 8.0 |
| thermal-d3-b2.0 | 9 | 4 | 0.0349 | 495 | 0.0000 | 0.2613 | 0.2613 | – | 7.3 |
| thermal-d3-b2.0 | 9 | 2 | 0.1372 | 45 | 0.0000 | 0.2613 | 0.2613 | – | 4.4 |
| thermal-d3-b8.0 | 5 | 8 | 1.2494 | – | 0.0000 | 0.9582 | 0.9582 | screened out | 0.5 |
| thermal-d3-b8.0 | 5 | 6 | 3.0366 | – | 0.0000 | 0.9582 | 0.9582 | screened out | 0.3 |
| thermal-d3-b8.0 | 5 | 4 | 0.0790 | 70 | 0.0000 | 0.9582 | 0.9582 | – | 16.2 |
| thermal-d3-b8.0 | 5 | 2 | 0.2592 | – | 0.0000 | 0.9582 | 0.9582 | screened out | 0.1 |
| iso_rot-d5-t0.1 | 25 | 2 | 0.0651 | 325 | 0.0000 | 0.0904 | 0.0903 | silver | 0.5 |
| iso_rot-d5-t0.5 | 25 | 2 | 0.4732 | – | 0.0000 | 0.9895 | 0.9895 | screened out | 0.1 |
| iso_rot-d5-t0.9 | 25 | 2 | 0.3190 | – | 0.0000 | 2.0553 | 2.0553 | screened out | 0.1 |
| werner_rot-d5-f-0.2 | 25 | 2 | 0.0526 | 325 | 0.0000 | 0.0815 | 0.0815 | silver | 0.5 |
| werner_rot-d5-f-0.6 | 25 | 2 | 0.1837 | 325 | 0.0000 | 0.4690 | 0.4690 | – | 0.5 |
| werner_rot-d5-f-1.0 | 10 | 4 | 0.0000 | 715 | 0.0000 | 1.0001 | 1.0000 | – | 5.0 |
| werner_rot-d5-f-1.0 | 10 | 2 | 0.0001 | 55 | 0.9999 | 1.0001 | 0.0001 | gold | 1.5 |
| iso_pert-d5-e0.001 | 25 | 2 | 0.4725 | – | 0.0000 | 0.9867 | 0.9867 | screened out | 0.1 |
| werner_pert-d5-e0.001 | 25 | 2 | 0.1835 | 325 | 0.0000 | 0.4672 | 0.4672 | – | 0.4 |
| iso_pert-d5-e0.01 | 25 | 2 | 0.4663 | – | 0.0000 | 0.9620 | 0.9620 | screened out | 0.1 |
| werner_pert-d5-e0.01 | 25 | 2 | 0.1823 | 325 | 0.0000 | 0.4525 | 0.4525 | – | 0.5 |
| iso_pert-d5-e0.1 | 25 | 2 | 0.3918 | – | 0.0000 | 0.7337 | 0.7337 | screened out | 0.1 |
| werner_pert-d5-e0.1 | 25 | 2 | 0.1484 | 325 | 0.0000 | 0.3088 | 0.3087 | – | 0.5 |
| random-d5-r2 | 2 | 8 | 0.0109 | 17 | 1.4314 | 1.4438 | 0.0123 | gold | 1.6 |
| random-d5-r4 | 4 | 8 | 0.0148 | 969 | 1.3344 | 1.3595 | 0.0250 | gold | 7.8 |
| random-d5-r8 | 8 | 6 | 0.0395 | 1716 | 0.8348 | 0.9626 | 0.1277 | silver | 67.3 |
| random-d5-r8 | 8 | 4 | 0.0739 | 1716 | 0.8003 | 0.9626 | 0.1622 | silver | 16.7 |
| random-d5-r8 | 8 | 2 | 0.2776 | – | 0.0000 | 0.9626 | 0.9626 | screened out | 0.1 |
| random-d5-r16 | 16 | 2 | 0.2294 | – | 0.0000 | 0.4804 | 0.4803 | screened out | 0.1 |
| random-d5-r25 | 25 | 2 | 0.0828 | 325 | 0.0000 | 0.1273 | 0.1273 | silver | 0.5 |
| blocks-d5-a | 13 | 4 | 0.0246 | 1820 | 0.1234 | 0.5955 | 0.4720 | – | 41.1 |
| blocks-d5-a | 13 | 2 | 0.1824 | 1820 | 0.1529 | 0.5955 | 0.4425 | – | 23.4 |
| blocks-d5-b | 9 | 4 | 0.0151 | 1287 | 0.2351 | 0.5327 | 0.2974 | – | 12.3 |
| blocks-d5-b | 9 | 2 | 0.1360 | 1287 | 0.1299 | 0.5327 | 0.4026 | – | 9.0 |
| filtered-d5-s0.3 | 25 | 2 | 0.4332 | – | 0.0000 | 0.8833 | 0.8833 | screened out | 0.2 |
| filtered-d5-s1.0 | 25 | 2 | 0.2630 | – | 0.0000 | 0.4826 | 0.4825 | screened out | 0.2 |
| ppt-d5 | 4 | 8 | 0.0027 | 969 | 0.2085 | 0.2138 | 0.0052 | gold | 5.9 |
| noise-d5-p0.2 | 25 | 2 | 0.0408 | 325 | 0.0000 | 0.0663 | 0.0663 | silver | 0.6 |
| noise-d5-p0.5 | 25 | 2 | 0.2695 | – | 0.0000 | 0.5859 | 0.5858 | screened out | 0.1 |
| noise-d5-p0.9 | 25 | 2 | 0.3155 | – | 0.0000 | 1.3978 | 1.3978 | screened out | 0.1 |
| thermal-d5-b0.5 | 25 | 2 | 0.0154 | 325 | 0.0000 | 0.0236 | 0.0235 | gold | 0.6 |
| thermal-d5-b2.0 | 25 | 2 | 0.2342 | – | 0.0000 | 0.5109 | 0.5109 | screened out | 0.1 |
| thermal-d5-b8.0 | 17 | 2 | 0.3124 | – | 0.0000 | 0.7188 | 0.7187 | screened out | 0.1 |
| random-d10-r2 | 2 | 8 | 0.0116 | 17 | 2.4780 | 2.4927 | 0.0146 | gold | 1.3 |
| random-d10-r4 | 4 | 8 | 0.0169 | 969 | 2.3736 | 2.4019 | 0.0282 | gold | 3.7 |
| random-d10-r8 | 8 | 6 | 0.0381 | 1716 | 2.1524 | 2.2853 | 0.1328 | silver | 87.3 |
| random-d10-r8 | 8 | 4 | 0.0894 | 1716 | 2.1221 | 2.2853 | 0.1631 | silver | 13.0 |
| random-d10-r8 | 8 | 2 | 0.3127 | – | 0.0000 | 2.2853 | 2.2852 | screened out | 0.1 |
| random-d10-r16 | 16 | 2 | 0.3885 | – | 0.0000 | 2.0078 | 2.0077 | screened out | 0.1 |
| random-d10-r32 | 32 | 2 | 0.4807 | – | 0.0000 | 1.5668 | 1.5668 | screened out | 0.1 |
| ppt-d10 | 12 | 4 | 0.0175 | 1365 | 0.0000 | 0.2138 | 0.2137 | – | 12.6 |
| ppt-d10 | 12 | 2 | 0.1172 | 1365 | 0.0350 | 0.2138 | 0.1786 | silver | 6.0 |
| random-d20-r2 | 2 | 8 | 0.0133 | 17 | 3.5906 | 3.6051 | 0.0144 | gold | 1.0 |
| random-d20-r4 | 4 | 8 | 0.0163 | 969 | 3.4807 | 3.5029 | 0.0220 | gold | 5.4 |
| random-d20-r8 | 8 | 6 | 0.0364 | 1716 | 3.3291 | 3.4316 | 0.1024 | silver | 111.8 |
| random-d20-r8 | 8 | 4 | 0.0926 | 1716 | 3.2937 | 3.4316 | 0.1378 | silver | 21.0 |
| random-d20-r8 | 8 | 2 | 0.3172 | 1716 | 3.0197 | 3.4316 | 0.4118 | – | 20.1 |
| random-d20-r16 | 16 | 2 | 0.3381 | – | 0.0000 | 3.3211 | 3.3210 | screened out | 0.2 |
| random-d20-r32 | 32 | 2 | 0.3994 | – | 0.0000 | 3.1341 | 3.1341 | screened out | 0.5 |
| ppt-d20 | 24 | 2 | 0.1172 | 300 | 0.0000 | 0.2138 | 0.2137 | – | 0.4 |
| random-d5-r16 | 16 | 4 | 0.0777 | 3876 | 0.0000 | 0.4804 | 0.4803 | – | 275.9 |
| blocks-d5-b | 9 | 6 | 0.0019 | 6435 | 0.3202 | 0.5327 | 0.2123 | – | 948.5 |
| random-d10-r16 | 16 | 4 | 0.1024 | 3876 | 1.5522 | 2.0078 | 0.4554 | – | 160.1 |
| random-d20-r16 | 16 | 4 | 0.1081 | 3876 | 2.9657 | 3.3211 | 0.3553 | – | 208.6 |

<!-- /TABLES:moments -->

**Where gold and silver end (bound 10 alone; round 2 moves rank 8 to gold and rank 16 to silver
with bound 11, see the class table).**

- *Gold:* rank `≤ 4` at every size. This covers random states of rank 2 and 4 at `d = 3, 5, 10,
  20` (gaps 0.012–0.031), the rank-4 bound-entangled tiles at `d = 3, 5`, and the antisymmetric
  Werner states.
- *Silver:* rank 8 at `d = 5, 10, 20` (gaps 0.13, 0.13, 0.10 at degree 6). The atom loss at
  degree 6 is 0.04, so gold at rank 8 needs degree 8. At rank 8 that means a symbol with
  `330² ≈ 10⁵` coefficient matrices and a lifted side of 6435, which is hours in this
  implementation, so it was not run.
- *Nothing:* rank 9 and up, whatever the size. Degree 2 is the purity tangent, with an atom
  loss of 0.12–0.48. At rank 16, degree 4 (side 3876, 3–5 minutes) loses 0.08–0.11 at the
  atoms before any pricing; it gives `[2.9657, 3.3211]` at `d = 20` (the race had 2.4621),
  `[1.5522, 2.0078]` at `d = 10`, and zero at `d = 5`. At rank 9 (`blocks-d5-b`), degree 6
  with side 6435 gives `[0.3202, 0.5327]` in 16 minutes, just outside silver. At full rank for
  `d = 3` (rank 9), degree 4 gives at most 0.80 against 1.38.
- *Blocks:* where the presolve splits a state into small blocks, the floor runs per block.
  The bound-entangled tiles at `d = 10, 20` (three and six copies of the rank-4 tile) become
  gold that way, at `[0.2068, 0.2138]`.

The "Grade" column of the table grades by the gap alone, as the brief defines it. States with
`U ≤ 0.05` (for example `iso_rot-d3-t0.1`) are therefore gold with `L = 0`; they are not wins of
the floor. In a few rows the highest degree gives zero while a lower degree with more copies
does not (`ppt-d3`: degree 8 at `N = 8`, side 165, against degree 6 at side 969): the lift order,
not only the degree, decides.

So the frontier is set by the rank, not by `d`: the side `C(r + N − 1, N)` with `N ≥` degree, and
the symbol's `C(r + k − 1, k)²` coefficient matrices (`k` half the degree). Between rank 4 and 8 the
degree needed for gold rises past what the lift can afford.

### Growth curve 2: the tree on reduced matrices (al-lower Statement 11)

The same random states, 120 s each. Leaf prices use the better of the two affine minorants of
`mtree.py` with coordinate multipliers.

<!-- TABLES:mtree -->

| d | r | U | L at stop | Gap at stop | Leaves to silver | to gold | to gap 0.01 | Leaves processed | Seconds |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 2 | 0.0652 | 0.0644 | 0.0008 | 2543 | 6127 | 9711 | 14319 | 1 |
| 2 | 3 | 0.0012 | -0.0031 | 0.0043 | 2543 | 18927 | 217071 | 911855 | 120 |
| 2 | 4 | 0.0738 | 0.0504 | 0.0234 | 4079 | 150511 | not reached | 637423 | 120 |
| 3 | 2 | 0.7134 | 0.6617 | 0.0518 | 85503 | not reached | not reached | 675839 | 120 |
| 3 | 3 | 0.6120 | 0.3015 | 0.3105 | not reached | not reached | not reached | 712191 | 120 |
| 3 | 4 | 0.4841 | 0.0435 | 0.4406 | not reached | not reached | not reached | 559103 | 120 |
| 3 | 9 | 0.1374 | -0.7066 | 0.8439 | not reached | not reached | not reached | 207871 | 120 |
| 4 | 2 | 1.1203 | -0.6203 | 1.7406 | not reached | not reached | not reached | 726015 | 120 |
| 4 | 4 | 0.9275 | -1.1100 | 2.0376 | not reached | not reached | not reached | 557055 | 120 |
| 4 | 16 | 0.0855 | -2.0115 | 2.0969 | not reached | not reached | not reached | 81919 | 120 |

<!-- /TABLES:mtree -->

**What the curve says.** At `d = 2` gold needs 6·10³ leaves (rank 2), 2·10⁴ (rank 3) and
1.5·10⁵ (rank 4). At `d = 3` not even rank 2 reaches gold in 7·10⁵ leaves, where the tree on
rays needs 10³ boxes. At `d = 4` the floor stays far below zero. This confirms Reviewer G's
finding (`reviews/al-lower-G.md`, M3). The tree on reduced matrices is useful at `d = 2`
only. Its loss per leaf is of first order in the leaf size (operator monotone logarithm), or
of second order only where the reduced state is far from singular (Gibbs form). The leaves
live in `d² − 1` dimensions whatever the rank.

### The upper endpoint is not settled at higher rank

`al-fast` with the initial number of atoms `m` raised from its default `2r` (500 iterations):

<!-- TABLES:rows -->

| Instance | U at default (suite run) | U by initial atoms m (atoms returned) |
|---|---:|---|
| random-d5-r8 | 0.9626 | m=16: 0.9626 (19, 0 s); m=32: 0.9626 (32, 0 s); m=64: 0.9626 (64, 0 s); m=128: 0.9626 (128, 0 s) |
| random-d5-r16 | 0.4803 | m=32: 0.4803 (36, 1 s); m=64: 0.4793 (64, 1 s); m=128: 0.4792 (128, 1 s); m=256: 0.4792 (256, 2 s) |
| random-d5-r25 | 0.1273 | m=50: 0.1271 (54, 2 s); m=100: 0.1257 (100, 1 s); m=200: 0.1256 (200, 1 s); m=400: 0.1256 (400, 2 s) |
| random-d10-r16 | 2.0077 | m=32: 2.0077 (36, 1 s); m=64: 2.0022 (68, 1 s); m=128: 2.0020 (127, 1 s); m=256: 2.0019 (254, 1 s) |
| random-d10-r32 | 1.5668 | m=64: 1.5668 (68, 1 s); m=128: 1.5500 (132, 2 s); m=256: 1.5482 (252, 2 s); m=512: 1.5477 (493, 4 s) |
| random-d10-r64 | 0.8728 | m=128: 0.8728 (132, 3 s); m=256: 0.8360 (260, 6 s); m=512: 0.8307 (512, 6 s); m=1024: 0.8298 (1024, 16 s) |
| random-d10-r100 | 0.3419 | m=200: 0.3408 (204, 18 s); m=400: 0.2986 (404, 36 s); m=800: 0.2921 (800, 41 s); m=1600: 0.2906 (1600, 45 s) |
| random-d20-r400 | 0.7272 | m=800: 0.5617 (6278, 1097 s); m=1600: 0.5616 (6189, 2489 s) |

<!-- /TABLES:rows -->

Above rank 8 the cost keeps falling as atoms are added, by up to 15% at `d = 10`, full rank,
from `m = 200` to `m = 1600`.

On the full-rank `d = 20` instance of the suite (`random-d20-r400`, not the coder's draw) the
cost fell from `0.7272` at the default to `0.5617` with 800 starting atoms and `0.5616` with
1600. The solver's pricing grew both runs to about 6200 atoms. So this solver's cost has
settled near `0.5616` here, but that says nothing about the true value. On the advisor's
instruction, no further `d = 20` full-rank upper runs were started: the coder's adaptive-atom
run is the curve for the coder's draw (`runs/al-fast/`). Where a generic instance of rank `≥ 16` is
reported here, its `U` is the lowest cost found, and the table above gives the trend. The
floors of the screen were computed on the default ensembles. They only get sharper as the
ensemble improves (Reviewer G, item 4), so the screen is, if anything, optimistic.

### The logarithmic product test against its ceiling

<!-- TABLES:logcap -->

Ceiling: the prover's explicit D(rho || (1-p) rho + p I/n) >= the PPT relative entropy >= every value of the family T = I - Y^Gamma (reviews/al-lower-F.md).

| Instance | log_product (ours, optimised Y) | prover_roof | Ceiling | U |
|---|---:|---:|---:|---:|
| random-d3-r2 | 0.5609 | 0.6260 | 1.2668 | 0.8405 |
| random-d3-r4 | 0.2233 | 0.2294 | 0.6509 | 0.5185 |
| random-d3-r8 | 0.0458 | 0.0458 | 0.1658 | 0.1373 |
| random-d3-r9 | 0.0142 | 0.0142 | 0.0872 | 0.0477 |
| noise-d3-p0.2 | 0.0000 | – | 0.0001 | 0.0001 |
| noise-d3-p0.5 | 0.1010 | 0.1200 | 0.2098 | 0.2070 |
| noise-d3-p0.9 | 0.5134 | 0.6253 | 1.2090 | 0.7515 |
| thermal-d3-b0.5 | 0.0015 | 0.0015 | 0.0086 | 0.0062 |
| thermal-d3-b2.0 | 0.2432 | 0.2531 | 1.2042 | 0.2613 |
| thermal-d3-b8.0 | 0.9542 | 0.9542 | 1.6951 | 0.9582 |
| random-d5-r2 | 1.1006 | 1.1006 | 2.2035 | 1.4438 |
| random-d5-r4 | 0.7664 | 0.7068 | 1.5738 | 1.3595 |
| random-d5-r8 | 0.3536 | 0.3329 | 0.9704 | 0.9626 |
| random-d5-r16 | 0.1201 | 0.1200 | 0.4066 | 0.4793 |
| random-d5-r25 | 0.0295 | 0.0295 | 0.1580 | 0.1256 |
| noise-d5-p0.2 | 0.0252 | 0.0252 | 0.0596 | 0.0663 |
| noise-d5-p0.5 | 0.3227 | 0.4082 | 0.6188 | 0.5859 |
| noise-d5-p0.9 | 1.0694 | 1.1797 | 2.2392 | 1.3978 |
| thermal-d5-b0.5 | 0.0077 | 0.0077 | 0.0856 | 0.0236 |
| thermal-d5-b2.0 | 0.2566 | 0.2540 | 1.6848 | 0.5109 |
| thermal-d5-b8.0 | 0.5351 | 0.5351 | 2.3639 | 0.7188 |
| random-d10-r2 | 1.9165 | 1.9165 | 3.8649 | 2.4927 |
| random-d10-r4 | 1.4627 | 1.3128 | 2.9653 | 2.4019 |
| random-d10-r8 | 1.1185 | 0.9940 | 2.2716 | 2.2853 |
| random-d10-r16 | 0.7629 | 0.6982 | 1.6388 | 2.0019 |
| random-d10-r32 | 0.4045 | 0.3793 | 0.9748 | 1.5478 |
| random-d10-r64 | 0.1236 | 0.1236 | 0.4593 | 0.8298 |
| random-d10-r100 | 0.0364 | 0.0364 | 0.2158 | 0.2907 |
| noise-d10-p0.2 | 0.1203 | 0.1203 | 0.2484 | 0.2716 |
| noise-d10-p0.5 | 0.7219 | 0.7962 | 1.2614 | 1.1219 |
| noise-d10-p0.9 | 1.9122 | 1.9484 | 3.4863 | 2.3159 |
| thermal-d10-b0.5 | 0.0122 | 0.0122 | 0.1332 | 0.0438 |
| thermal-d10-b2.0 | 0.3580 | 0.3288 | 2.4183 | 0.6979 |
| thermal-d10-b8.0 | 0.8237 | 0.8237 | 4.3557 | 0.9332 |
| random-d20-r2 | 2.9985 | 2.9985 | 4.9194 | 3.6051 |
| random-d20-r4 | 2.1594 | 2.1291 | 4.3011 | 3.5029 |
| random-d20-r8 | 1.2398 | 1.7964 | 3.5736 | 3.4316 |
| random-d20-r16 | 1.4745 | 1.4318 | 2.9011 | 3.3165 |
| random-d20-r32 | 1.0968 | 1.0511 | 2.2635 | 3.1178 |
| random-d20-r64 | 0.7466 | 0.6974 | 1.6231 | 2.7851 |
| random-d20-r400 | 0.0381 | 0.0381 | 0.2193 | 0.5616 |
| noise-d20-p0.2 | 0.2641 | 0.3223 | 0.4666 | 0.5517 |
| noise-d20-p0.5 | 1.1563 | 1.3188 | 1.9114 | 1.6931 |
| noise-d20-p0.9 | 2.7064 | 2.5854 | 4.7282 | 3.1927 |
| thermal-d20-b0.5 | 0.0071 | 0.0071 | 0.1622 | 0.0493 |
| thermal-d20-b2.0 | 0.3888 | 0.3236 | 2.8425 | 0.7973 |
| thermal-d20-b8.0 | 0.8921 | 0.8215 | 5.7580 | 1.4299 |

<!-- /TABLES:logcap -->

### Near-symmetric states at d = 20

Mixtures `(1 − s)ρ_sym + sσ` with `σ = GG†/tr GG†`, `G` a `d² × d²` matrix of independent complex Gaussian
entries (a *Ginibre* matrix), at half trace distance `ε` from a
rotated isotropic state (`t = 0.5`, `F ≈ 0.525`) or a rotated Werner state (`⟨F⟩ = −0.6`).
`U` is from `al-fast`, `L` from the race.

<!-- TABLES:sweep -->

| Class | eps | L | U (transported, Statement 13) | U (al-fast) | Gap | Grade | L from |
|---|---:|---:|---:|---:|---:|:-:|---|
| iso_pert | 0.001 | 2.0762 | 2.0763 | 2.0889 | 0.0000 | gold | caf |
| iso_pert | 0.003 | 2.0687 | 2.0689 | – | 0.0001 | gold | caf |
| iso_pert | 0.01 | 2.0425 | 2.0434 | 2.0562 | 0.0008 | gold | caf |
| iso_pert | 0.03 | 1.9679 | 1.9747 | – | 0.0067 | gold | caf |
| iso_pert | 0.05 | 1.8931 | 1.9109 | – | 0.0177 | gold | caf |
| iso_pert | 0.1 | 1.7062 | 1.7698 | 1.7608 | 0.0545 | silver | caf |
| iso_pert | 0.2 | 1.3332 | 1.5440 | – | 0.2107 | – | caf |
| werner_pert | 0.001 | 0.4674 | 0.4675 | 0.4689 | 0.0000 | gold | frame_werner |
| werner_pert | 0.003 | 0.4643 | 0.4646 | – | 0.0002 | gold | frame_werner |
| werner_pert | 0.01 | 0.4535 | 0.4557 | 0.4554 | 0.0018 | gold | frame_werner |
| werner_pert | 0.03 | 0.4230 | 0.4385 | – | 0.0154 | gold | frame_werner |
| werner_pert | 0.05 | 0.3930 | 0.4300 | – | 0.0370 | gold | frame_werner+ |
| werner_pert | 0.1 | 0.3215 | 0.4382 | 0.3772 | 0.0556 | silver | frame_werner |
| werner_pert | 0.2 | 0.1913 | 0.5417 | – | 0.3503 | – | frame_werner |

<!-- /TABLES:sweep -->

This table is the sweep as it was run, before the first review. At `ε = 0.1` the ensembles were solved again since: `U` is now
0.3705 for the Werner state (gap 0.0489, gold) and 1.7605 for the isotropic one (gap 0.0541, silver). The scoreboard has these values.

### The screen per class (mean floor over the class instances)

::: {.compact-table}

<!-- TABLES:floors -->

| Class | d | neglog_q | line_q | smin_q | tau_quad | tau_quad[16] | tau_quad[64] | topk_1 | topk_2 | topk_4 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| blocks | 3 | 0.091 | 0.055 | 0.000 | 0.098 | 0.017 | – | 0.000 | 0.000 | – |
| filtered | 3 | 0.181 | 0.135 | 0.049 | 0.181 | 0.011 | – | 0.004 | 0.000 | – |
| iso_pert | 3 | 0.260 | 0.190 | 0.084 | 0.260 | 0.009 | – | 0.001 | 0.000 | – |
| iso_rot | 3 | 0.157 | 0.130 | 0.085 | 0.166 | 0.014 | – | 0.000 | 0.000 | – |
| noise | 3 | 0.102 | 0.066 | 0.017 | 0.106 | 0.002 | – | 0.009 | -0.000 | – |
| ppt | 3 | 0.115 | 0.082 | 0.002 | 0.116 | 0.001 | – | 0.001 | 0.000 | – |
| random | 3 | 0.133 | 0.089 | 0.025 | 0.124 | 0.010 | – | 0.009 | 0.000 | – |
| thermal | 3 | 0.133 | 0.097 | 0.046 | 0.021 | 0.001 | – | 0.015 | 0.000 | – |
| werner_pert | 3 | 0.169 | 0.105 | 0.000 | 0.170 | 0.015 | – | 0.000 | 0.000 | – |
| werner_rot | 3 | 0.078 | 0.051 | 0.000 | 0.079 | 0.020 | – | 0.000 | 0.000 | – |
| blocks | 5 | 0.139 | 0.074 | 0.000 | 0.158 | 0.036 | – | 0.000 | 0.000 | 0.000 |
| filtered | 5 | 0.338 | 0.273 | 0.182 | 0.347 | 0.217 | – | 0.015 | 0.007 | 0.000 |
| iso_pert | 5 | 0.443 | 0.360 | 0.265 | 0.444 | 0.379 | – | 0.001 | 0.000 | 0.000 |
| iso_rot | 5 | 0.216 | 0.250 | 0.132 | 0.286 | 0.213 | – | 0.000 | 0.000 | 0.000 |
| noise | 5 | 0.177 | 0.175 | 0.091 | 0.208 | 0.082 | – | 0.040 | 0.014 | 0.000 |
| ppt | 5 | 0.115 | 0.083 | 0.002 | 0.115 | 0.001 | – | 0.001 | 0.000 | 0.000 |
| random | 5 | 0.202 | 0.167 | 0.100 | 0.183 | 0.071 | – | 0.051 | 0.012 | 0.000 |
| thermal | 5 | 0.180 | 0.133 | 0.060 | 0.143 | 0.012 | – | 0.020 | 0.003 | 0.000 |
| werner_pert | 5 | 0.170 | 0.106 | 0.000 | 0.171 | 0.158 | – | 0.000 | 0.000 | 0.000 |
| werner_rot | 5 | 0.078 | 0.051 | 0.001 | 0.079 | 0.073 | – | 0.000 | 0.000 | 0.000 |
| blocks | 10 | 0.248 | 0.323 | 0.130 | 0.379 | 0.235 | 0.067 | 0.000 | 0.000 | 0.000 |
| filtered | 10 | 0.373 | 0.564 | 0.247 | 0.639 | 0.320 | 0.223 | 0.050 | 0.033 | 0.013 |
| iso_pert | 10 | 0.368 | 0.690 | 0.230 | 0.761 | 0.375 | 0.277 | 0.002 | 0.001 | 0.000 |
| iso_rot | 10 | 0.178 | 0.498 | 0.103 | 0.524 | 0.289 | 0.225 | 0.000 | 0.000 | 0.000 |
| noise | 10 | 0.206 | 0.355 | 0.138 | 0.399 | 0.182 | 0.141 | 0.073 | 0.055 | 0.017 |
| ppt | 10 | 0.115 | 0.083 | 0.002 | 0.116 | 0.032 | – | 0.001 | 0.000 | 0.000 |
| random | 10 | 0.351 | 0.332 | 0.275 | 0.324 | 0.239 | 0.184 | 0.138 | 0.069 | 0.018 |
| thermal | 10 | 0.243 | 0.190 | 0.120 | 0.173 | 0.071 | 0.034 | 0.037 | 0.014 | 0.001 |
| werner_pert | 10 | 0.173 | 0.108 | 0.002 | 0.173 | 0.173 | 0.162 | 0.001 | 0.000 | 0.000 |
| werner_rot | 10 | 0.079 | 0.052 | 0.001 | 0.080 | 0.080 | 0.074 | 0.001 | 0.000 | 0.000 |
| blocks | 20 | 0.227 | 0.610 | 0.119 | 0.653 | 0.298 | 0.245 | 0.001 | 0.000 | 0.000 |
| filtered | 20 | 0.303 | 0.942 | 0.219 | 0.991 | 0.294 | 0.277 | 0.095 | 0.073 | 0.039 |
| iso_pert | 20 | 0.261 | 1.115 | 0.161 | 1.163 | 0.366 | 0.347 | 0.006 | 0.005 | 0.003 |
| iso_rot | 20 | 0.171 | 0.831 | 0.100 | 0.853 | 0.375 | 0.357 | 0.004 | 0.003 | 0.002 |
| noise | 20 | 0.233 | 0.665 | 0.176 | 0.703 | 0.240 | 0.227 | 0.098 | 0.081 | 0.051 |
| ppt | 20 | 0.115 | 0.083 | 0.002 | 0.118 | 0.082 | – | 0.001 | 0.000 | 0.000 |
| random | 20 | 0.369 | 0.361 | 0.329 | 0.347 | 0.269 | 0.279 | 0.215 | 0.159 | 0.090 |
| thermal | 20 | 0.281 | 0.251 | 0.203 | 0.288 | 0.134 | 0.103 | 0.081 | 0.026 | 0.006 |
| werner_pert | 20 | 0.184 | 0.117 | 0.011 | 0.186 | 0.186 | 0.181 | 0.007 | 0.000 | 0.000 |
| werner_rot | 20 | 0.080 | 0.053 | 0.002 | 0.082 | 0.080 | 0.075 | 0.002 | 0.000 | 0.000 |

<!-- /TABLES:floors -->

:::

## Domain of validity

- Square or rectangular local dimensions, with `d_A d_B ≤ 400` tested.
- The frames, the continuity bound, the prover's reference and the log test need `d_A = d_B` and refuse otherwise.
- The dimensions must be positive integers, the entries finite, and the input Hermitian, of trace
  one and positive to `10⁻¹⁰` (`State` refuses otherwise; tests `test_state_refuses_bad_input`,
  `test_state_refuses_nan_and_bad_dims`).
- `caf` takes a number `m` of Schmidt probabilities below `min(d_A, d_B)` only if a reduced state has rank at
  most `m`, and refuses it otherwise. ‡ The state is then projected onto the `m` leading eigenvectors of that reduced state. If `t` is the
  weight cut off, half the trace distance to the projected, renormalised state is at most `√t`, and Winter's bound for `√t` is subtracted.
  Before the first review it accepted any `m` and could return a false
  value (0.9049 on a `3 × 3` isotropic state with `E_F ≤ 0.5557`). The race never passed `m`, so no number of
  this node was affected.
- A member that fails inside the race is recorded with its error (`errors` in the record). The
  records of round 2 were made before that, so a member missing there may have failed or not been tried.
- `purity2` refuses a symmetric square above a set size.
- `chart_bnb` takes any rank, but its cost grows as measured above.
- Every `U` rests on an `al-fast` ensemble rechecked here. Every `L` rests on LAPACK backward
  stability (the rounding rule).

## Unresolved / failed

1. **Generic states of rank 32 and 64 at `d = 20` are wide on the lower side; rank 16 is
   silver, rank 8 gold (round 2).**
   - With al-copies (bound 11) the copies floor gives gold at rank 8 and silver at rank 16.
     Beyond that, the degree it needs costs too much: the lifted side is `C(r + N − 1, N)` with
     `N ≥` degree.
   - The tree on rays (bound 7) scales with the rank as measured.
   - The relaxations (two-copy purity, log test) have floors or ceilings well above the
     tolerance.
2. **Generic full-rank states are open on both sides.**
   - The lower side is capped by the PPT relative entropy.
   - On our draw the upper side fell with more atoms. On the shared draw it has settled near
     0.557: the coder's 12 800-atom run, checked here.
3. **Branching on reduced-state regions failed, inside a two-copy relaxation and as a one-copy
   tree** (sections above).
4. **The bound-entangled class (`ppt`) is closed, but only because it has rank 4 per block.**
   The realignment alone gives 0.012 against `U = 0.214`; the polynomial floor gives 0.2068. A
   bound-entangled state of high rank per block would be open.
5. **The near-symmetric edge is not mapped on the upper side beyond `ε = 0.1`.**
   - The transported preparation of al-lower Statement 13 is evaluated column by column with
     the prover's `direct_upper`. Its fitted template degrades with `ε`.
   - At `ε = 0.1`, `al-fast` is better on the Werner side (0.3705 against 0.4382).
   - At `ε = 0.2` only the transported value was computed (no new heavy runs), so the 0.35-bit
     Werner gap there may be mostly on the upper side.
   - Our widths at `ε = 0.1` (0.0542 isotropic, 0.0490 Werner) are below Reviewer G's 0.064
     and 0.117. Theirs are different draws, so this does not compare methods.
6. **The member `chart_bnb` runs in NumPy** at about 4·10³ boxes per second at rank 4. A
   compiled kernel would gain perhaps ten times. That would move the rank-4 boundary, not the
   rank-5 one.
7. **Round 2 raced every member inside the race** (`race-v2`), except two sets of values
   merged afterwards: the earlier separate runs (`moments.jsonl`, `logprod.jsonl`,
   `chart-long.jsonl`), and the adaptive `U`.
8. **What the counts rest on.** Bounds 10, 11 and 12 rest on `nodes/al-lower.md` and
   `nodes/al-copies.md`, both accepted. Without the members from al-copies the counts (gold / silver
   or better) are 23/26, 19/25, 18/22 and 17/20 at `d = 3, 5, 10, 20`.
9. **What cannot be replayed.** Only the gold and silver rows at `d = 20` have stored certificates
   (section "Replay"). For the other rows only the numbers and the seeds are kept, and a new run is needed: every
   row at `d = 3, 5, 10` (the files of `random-d3-r2` and `random-d3-r4` are there for the tests) and the six wide rows at
   `d = 20`. The table's `U = 1.6039` on `filtered-d20-s1.0` is not reproduced by the stored ensemble (1.6173).

## For the advisor

### Round 2 (partial): the scoreboard at `d = 20`

31 instances: 30 from the suite plus the shared full-rank draw. **20 gold, 5 more silver, 6
wide, no violation** (19 and 6 before the ensembles were solved again). Round 1 had 16 gold and 20 silver or better of 30. Validated in double
precision.

- *New gold:*
  - random rank 8: `copies_floor`, degree 6, 8 copies, refitted field, [3.3700, 3.4316];
  - filtered `s = 0.3`: `rankone`, [1.9306, 1.9764†];
  - noise at signal weight 0.9: `rankone`, [3.1559, 3.1927†];
  - Werner state perturbed by `ε = 0.1` (since the first review, by a better `U`): `frame_werner`, [0.3215, 0.3705].
- *New silver:*
  - random rank 16: [3.0808, 3.3165];
  - filtered `s = 1`: [1.4977, 1.6039];
  - noise at signal weight 0.5: [1.61138, 1.6931†];
  - noise at signal weight 0.2: [0.4339, 0.5517].
- *Wide:*
  - random rank 32 and 64, lower side; the cubic and the retuned quadratic lose 0.3 and 0.5 at
    the atoms;
  - both full-rank random draws, both sides as before;
  - thermal at `β = 2, 8`, lower side. At `β = 2` `rankone` gives nothing; at `β = 8` it gives
    0.9507 against `U = 1.4299`.
- *Other sizes* (same race): `d = 10` 21 gold, 25 silver or better of 30; `d = 5` 19 and 26 of
  28; `d = 3` 24 and 26 of 26.
- *Where `rankone` stops working:* heavy noise at small `d`. At `d = 3`, signal weight 0.5, it
  gives nothing; CAF gives 0.1015 and the Werner frame 0.1200. At `d = 10`, weight 0.2, it gives 0.1427 against
  `U = 0.2716`. It does not help on generic or thermal states with a flat spectrum.

### Round 2: not done

- *Upper ends.*
  - The adaptive al-fast `U` was computed only at `d = 20`, for random rank 32 and 64, noise,
    thermal at `β = 2, 8`, and filtered.
  - It was merged after the race instead of being fed to it, because its runs did not write the
    file the race loads.
  - Thermal at `β = 2` and filtered at `s = 1` came out higher than before, so their earlier `U`
    stays.
- *Imports and budget.*
  - The prover's PPT band, star test and compressed corrections (`ppt.py`, `cuts.py`,
    `compress.py`) are not imported. These give their rank-64 value.
  - Neither is the matrix-free application for sides beyond 15 504.
  - At `d = 5, 10` the rank-16 copies plan was left out of the race on an estimate of 700 s. It was run
    for the first review (`runs/al-race/rank16.jsonl`): `random-d5-r16` rises from 0.1201 to
    0.2404 (`U = 0.4793`) in 281 s and `random-d10-r16` from 1.5522 to 1.7256 (`U = 2.0019`) in 210 s. The gaps
    are 0.239 and 0.277, so both rows stay wide and no count changes. The degree-4 polynomial alone loses 0.081 and 0.109 at the atoms.
- *Nodes.* The prover's quadrature nodes lost to al-lower's fitted nodes after the eigenvalue step
  on our rank-4 draw (rank 8 was run with the fitted nodes only). The race tries both at rank `≤ 6` and only the fitted nodes
  above; this was not studied further.

### The three most promising next bounds

1. **Degree 4 at rank 32.** The PPT band and star tests (`src/al-copies/ppt.py`) are not the route
   there: on the prover's draw they give 1.882 and 1.877, and 2.073 and 2.070 after the purity retune
   (`runs/al-copies/retuned.json`), below the cubic's 2.375 on the same draw (`nodes/al-copies.md`). On our state the cubic gives 2.3808. It loses 0.308 at the atoms of the ensemble with cost 3.1341, so this cubic can
   reach at most 2.826 there. Silver needs 2.806. Degree 4 needs a matrix of side `C(35, 4) = 52 360`, which has not been
   tried. At rank 64 the band is the best of the prover's tests (1.380 on that draw), and every
   method of degree 2 stays wide there.
2. **`rankone` with several dominant components, and for non-white noise** (the prover's round
   5, `waves/algorithm-01-round5.md`). This is the natural next step for the filtered, thermal
   and heavy-noise states, where one rank-one field is not enough.
3. **A lower method beyond PPT for full rank.** The upper side of the shared draw has settled near
   0.557 (the coder's run). The lower side is capped at about 0.22 by every partial-transpose
   method, so the gap is now on the lower side.

**Not recommended:** more two-copy region branching, the reduced-matrix tree at `d ≥ 3`, or
optimising the log test further (all measured above).

## On the circle

‡ Take `cos(θ/2)|00⟩ + sin(θ/2)|11⟩`. The states mixed from these form the disc with Bloch vector
`(z, x)`. The cost on the circle is `f(θ) = h₂((1 + cos θ)/2)`, and the roof is
`E_F = h₂((1 + √(1 − x²))/2)` (`nodes/rb-formation.md`, Statement 1). The race ends at once here:

- Bound 2 is exact on the whole disc. The partial transpose has trace norm `1 + |x|`, and `co R₂` at that
  value is the roof.
- Bound 12 is exact inside the disc. With `ξ = b(|00⟩ ± |11⟩)` and equal penalties, the field is
  `b²(1 ± sin θ)` minus a constant. With `b²` equal to the slope of the roof at `|x|` this is the tangent to the roof.
- Bound 1 gives `h₂((1 + z)/2) − h₂((1 + r)/2)` with `r² = z² + x²`. It is exact on the circle and on the axis
  `x = 0`, and lower elsewhere, by up to 0.202 bit.
- The upper end is attained by the two points of the circle at the same height `x`.

(Checked on 60 random points of the disc and, for the last number of bound 1, on a grid:
`runs/al-race/fields.py`. Bound 2 as coded is below the roof by at most `10⁻⁵`, the step of its envelope.)
On this disc the interval closes. The gaps in the tables come from larger systems.

## Is this the natural form?

‡ Partly. All bounds but one are a single inequality,

`E_F(ρ) ≥ tr(Wρ) + min over pure ψ in the support of ρ of [S(ψ) − ⟨ψ|W|ψ⟩]`,

with different fields `W` and different ways to bound the minimum from below. Every ensemble of `ρ` consists of vectors in its support, so
the minimum is needed only there. Bounds 2, 3, 6, 8, 9 and 12 hold for every pure `ψ` when their fields are defined on the whole space.

| Bound | Field `W` | Why the minimum is known |
|---|---|---|
| 1 | `log₂ ρ − log₂ ρ_A ⊗ 1` | at least 0: the relative entropy does not grow when `B` is discarded |
| 2, 3 | `sZ^Γ − c` with `‖Z‖ ≤ 1` (or the same for `R`), or a rotated swap | at least 0: `(s, c)` is a tangent of the envelope |
| 4 | a constant | the least entropy in the support |
| 6 | `Σ K†W_K K` over the outcomes, `K` the local operator of the outcome (a projection for blocks) | at least 0, from the fields `W_K` of the outcomes, each with minimum at least 0 |
| 7 | from the upper ensemble | branch and bound on the rays |
| 8, 9 | `log₂ T` | at least 0, by the test of `T` on product vectors (bound 8 also tries 1, 2 and 3) |
| 10, 11 | from the upper ensemble, refitted | one eigenvalue on `N` copies |
| 12 | `|ξ⟩⟨ξ|` minus local penalties | a maximum over Schmidt probability vectors |

Bound 5, by continuity, stands apart. A better node would state the inequality once and list for each
member its field and its price. The scoreboard would then belong with the data.

‡ Bound 12 has a shorter proof than two assignment problems. Let `Φ` be the matrix of `φ` in the chosen bases,
`Φ = U√q V†`, and `D_ik = (|U_ik|² + |V_ik|²)/2`, a matrix with nonnegative entries whose rows and columns sum to one. Then
`|Σ b_i Φ_ii| ≤ Σ b_i D_ik √q_k` for `b ≥ 0`, and the penalty is `Σ c_i D_ik q_k`. The resulting bound is convex in `D`, so its
maximum over such matrices is at a permutation, and a permutation only relabels `q`. (The reviewer's proof;
al-copies Statement 9 is the reviewed one.)

## References fetched

None: every source used was already in `refs/`.

## History of this file

- *Round 1 (2026-12-10).* The closed-form members, the presolve and the race; the suite at
  `d = 3, 5, 10, 20`; the screen by the loss at the atoms; the branch and bound on the rays of the support
  and its growth curve; the polynomial floor of al-lower Statement 16; the measurements asked for after
  `nodes/al-lower.md` (reduced-matrix tree, upper end against atoms, log product test against its
  ceiling, near-symmetric sweep). Records `race-v1-d<d>.jsonl`, `race-v1b-d<d>.jsonl`.
- *Round 2 (2026-12-10, partial).* The three members from `nodes/al-copies.md` (`copies_floor`,
  `cubic_floor`, `rankone`) in the race, with a budget of their own (900 s per instance at `d = 20`, 600 s
  below) that is no longer spent once an instance is gold. The adaptive al-fast for the flagged classes at `d = 20` only. The
  shared draw `shared-d20-r400` with the coder's stored run. The prover's twirled preparation as an upper
  end for the noise class. Records `race-v2-d<d>.jsonl`. What was left out: "Round 2: not done".
- *After the first review (2026-12-22, `reviews/al-race.md`, answer in `reviews/al-race-response.md`).* Stored
  certificates and ensembles for the gold and silver rows at `d = 20`, and their replay; the option `m` of `caf`
  closed; errors recorded; wrong running times and the `rankone` figure at `d = 3` corrected from the records;
  al-copies among the dependencies; the rank-16 plan at `d = 5, 10`; one grade raised by a better `U` (`werner_pert-d20-e0.1`); the sections on the circle and on the
  natural form; the scoreboard moved to the front. Accepted after the second review, whose repairs R1 to R6 are in the text. R7, a refusal of an `m`
  that is not an integer and lies above the local dimension, is not done; such an `m` only weakens the bound.
