# Review of al-race — round 2 (final)
Reviewer: Claude Opus 5.6 (same family as the author of the revision; also the reviewer of round 1)
Verdict: ACCEPT, with the seven repairs below (all minor, word for word; none needs another look)

No statement is false and no interval I checked is wrong. All five majors of round 1 are repaired. The changed grade
(`werner_pert-d20-e0.1`, gold) is confirmed at both ends by my own code. Line numbers refer to commit `1bee6df`.

**Not independent.** I wrote two of the new passages myself in round 1: the circle paragraph and the shorter proof of bound 12.
My "right" on those two is an author's recheck. They need a reader from another provider most.

## Blockers
None.

## Major issues
None. The five of round 1:

1. *Replay*: repaired. Both ends of the 25 graded rows at `d = 20` are stored; the node says that nothing is stored for the other rows. The orchestrator ran the replay; I decoded one file with my own code.
2. *Numbers against the records*: repaired. The new figures I looked up agree with `checks.jsonl`, `rank16.jsonl`, `prover-cmp.jsonl` and `race-check-d3.jsonl`.
3. *What the counts rest on*: repaired. Dependency, columns and names are there.
4. *Code*: repaired. `caf` refuses a small `m`; every handler in `race.py` records its error.
5. *Circle, natural form, terms*: repaired.

**The three points where the author says I was wrong: right on all three.**
- *Largest allowance on `U`.* `upper-rows.jsonl` has `3.32·10⁻⁴` and `3.07·10⁻⁴` on `random-d20-r400`. I had looked only at `upper.jsonl` (`1.04·10⁻⁴`). The next largest is `1.09·10⁻⁴`, so the node's sentence is right.
- *Bounds 1, 2, 4 and 6 belong to the single inequality.* Yes, by the fields given; checked by hand below. My list was too short.
- *Rank-32 figures.* `runs/al-copies/retuned.json` has 1.88240 and 1.87724 as the values *before* the retune, 2.07346 and 2.07001 after. The conclusion is unchanged: the cubic gives 2.375 on that draw.

## Minor issues and nits

**R1. The sweep table contradicts the scoreboard.** Line 1092 still has `werner_pert`, `0.1`: 0.3772, gap 0.0556, *silver*; the scoreboard has 0.3705, 0.0489, *gold*.
The table is generated from the older `sweep.jsonl`. Insert after line 1095 (`<!-- /TABLES:sweep -->`), followed by an empty line:

> This table is the sweep as it was run, before the first review. At `ε = 0.1` the ensembles were solved again since: `U` is now
> 0.3705 for the Werner state (gap 0.0489, gold) and 1.7605 for the isotropic one (gap 0.0541, silver). The scoreboard has these values.

**R2. The minimum is over the support.** For bounds 1, 4, 7, 10 and 11 the minimum is known only over pure states in the support of `ρ`; `log₂ ρ` is not even
defined outside it. This is enough, since every ensemble of `ρ` lives there. Line 1300: "min over pure ψ of" → "min over pure ψ in the support of ρ of". Line 1302: replace by

> with different fields `W` and different ways to bound the minimum from below. Every ensemble of `ρ` consists of vectors in its support, so
> the minimum is needed only there. Bounds 2, 3, 6, 8, 9 and 12 hold for every pure `ψ` when their fields are defined on the whole space.

**R3. The field of bound 6 covers projections only**, but bound 6 includes the filter. Line 1309, first two cells:
"`Σ P_kl W_kl P_kl` over the outcomes" → "`Σ K†W_K K` over the outcomes, `K` the local operator of the outcome (a projection for blocks)"; last cell: "the fields `W_kl` of the blocks" → "the fields `W_K` of the outcomes, each with minimum at least 0".

**R4. The new step in `caf` is only in the code.** Line 1158, after "and refuses it otherwise.", add:

> The state is then projected onto the `m` leading eigenvectors of that reduced state. If `t` is the weight cut off, half the trace distance
> to the projected, renormalised state is at most `√t`, and Winter's bound for `√t` is subtracted.

**R5. Evidence in an untracked file.** Line 1293 cites `scratch/al-race-r2/fields.py`. Copy that file to `runs/al-race/fields.py` and change the path there.
Without this, the loss of evidence of round 1 is repeated.

**R6. `algorithm/summary.md`, lines 143–145, is out of date.** Replace "19 gold, 6 silver and 6 wide" by "20 gold, 5 silver and 6 wide", and
"([al-race]{.node}, not yet reviewed)" by "([al-race]{.node})". `README.md` line 39 and `summary/summary.tex` lines 506 and 717 call the node a draft; they follow the change of status.

**R7. One nit in `caf`.** `m` is checked only when it is below `min(d_A, d_B)`, so `m = 4.5` at `d = 3` is not refused by name. Harmless: a larger `m` can only weaken the bound. Optional.

## The new mathematics, for the mark †

| Lines | Passage | Verdict |
|---|---|---|
| 241–244 | Bound 1 by concavity of `S(ρ) − S(ρ_A)` (rewritten in this revision) | Right. It equals `−S(ψ)` on pure states; concavity then gives `Σ p_i S(ψ_i) ≥ S(ρ_A) − S(ρ)`. |
| 384–391 | The constant `dη/(e ln 2)` in bound 7 | Right. `y log₂(η/y)` is largest at `y = η/e`, with value `η/(e ln 2)`, and at most `d` eigenvalues contribute. `F_η` has degree one, so the factor `\|δ\|²` comes out. In `chart.py` `e₀` is the minimum over all live boxes, which cover every ray, so its use is not circular. |
| 1157–1160, text R4; `bounds.py` 115–133 | `_cut_local_rank` | Right. On a purification the squared overlap with the projected, renormalised state is `1 − t`, so half the trace distance is at most `√t`. The projected state has local rank at most `m`, so `co R_m` applies. The allowance for `t` is in the code. 60 embedded two-qubit states: never above Wootters' value. |
| 1278–1294 | On the circle | Right. `λ = 1 + 2√(p(1−p)) = 1 + \|x\|` gives the roof; the tangent has a finite slope for `\|x\| < 1`; my grid gives 0.20175 for the largest loss of bound 1. (My own text of round 1, edited.) |
| 1296–1316 | The table of fields | Right with R2 and R3. *Bound 1*: `S(ψ) − ⟨W⟩ = D(ψ‖ρ) − D(ψ_A‖ρ_A) ≥ 0`, and `tr Wρ = S(ρ_A) − S(ρ)`. *Bound 2*: `⟨ψ\|Z^Γ\|ψ⟩ = tr(Zψ^Γ) ≤ (Σ√μ_i)²` and `s ≥ 0`. *Bound 4*: immediate. *Bound 6*: `S(ψ) ≥ Σ q_K S(ψ_K) ≥ Σ⟨ψ\|K†W_K K\|ψ⟩`. |
| 1318–1322 | Shorter proof of bound 12 | Right. `\|U_ik V_ik\| ≤ (\|U_ik\|² + \|V_ik\|²)/2`; the square of a nonnegative linear form is convex in `D`; such a matrix is a mixture of permutations; a permutation relabels `q`, so the bound is also attained. (My own proof of round 1.) |

Everything here was read by Opus 5.6 only, as author and as reviewer.

## Sentences that claim more than the records show
One: the sweep table (R1). "No violations" and "not a second implementation" are stated as the records allow. The comparison with
the prover's reference (lines 552–566) agrees with `prover-cmp.jsonl`: largest ratio 1.016 on 59 instances, 1.13 on 20, larger on the four named.
I found no other in the changed text.

## Checked
`nice -n 10 bin/light -- .venv/bin/python -B scratch/review-al-race/r2.py`. Only `suite.build` (the state) is the author's; decoder, frame, mean, cost, overlap, `ε₂` and Winter's bound are mine.

| `werner_pert-d20-e0.1` | Mine | Node |
|---|---|---|
| `U`: 801 atoms, mean off by `7·10⁻¹⁵` in trace norm, cost 0.3704686, with Winter's allowance | 0.370481 | 0.37048 |
| `L`: overlap `−0.469432` in the stored frame, made exactly unitary first | 0.321524 | 0.32152 |
| Gap, limit 0.05 | 0.048956 | 0.0489 |

The margin of 0.001 bit is far above every rounding here. The grade is gold.

**Not checked in this round.** The other 24 stored files with my own decoder; the new `L` of random rank 8 and 16 (3.3700, 3.0808), which raise ends that keep their grade; the tests, the replay and the tables, which the orchestrator ran.
Rank 16 at 5 copies, on which its silver grade rests, still has no second implementation. What round 1 lists as not checked stays so, apart from the comparison with the prover's reference.

---

# Review of al-race — round 1
Reviewer: Claude Opus 5.6 (the author is Opus 5.5: same family)
Verdict: FIX NEEDED

**No interval that I checked is wrong.** I checked 39 of the 115 instances at one end or both, all four sizes, with at
least one member of every class graded gold at `d = 20`. The gold and silver counts follow from the data. What must be
fixed is around the intervals: a sentence that says the records suffice for a replay (they do not), four numbers that
contradict the run records or have no record, a missing dependency, and one option of `caf` that returns a false
"proved" value (never used in the race).

**Statements in the node that are false as written**
1. "the record names … the parameters needed to check it again" (line 84). For most heavy members it does not (Major 1).
2. "At `d = 3`, signal weight 0.5, [`rankone`] gives 0.096 against CAF's 0.120" (line 1131). The record has `rankone` 0,
   CAF 0.1015; the 0.1201 is the Werner frame (Major 2).
3. The running times of `copies_floor` at ranks 8 and 16, `rankone` and `purity2` in the table of bounds (Major 2).
4. "Every quantity is moved by its allowance" (line 90). Three are not (minor 1).
5. "Nodes al-copies … under review" (lines 23, 39, 344, 513, 515, 1104, 1112) is out of date: accepted 2026-12-22.

## Blockers
None.

## Major issues

**1. The intervals cannot be replayed from what is kept.** Line 84. The records of `moment_floor`, `copies_floor`,
`cubic_floor`, `chart_bnb`, `locc_blocks` and `log_product` hold neither the field `W` (or `Y`) nor the atoms it was
fitted to; the first three keep only the polynomial's nodes. `rankone` stores `(b, c)`, but its axes only as a label, and the label "atom 343"
(`noise-d20-p0.9`) or "atom 318" (`filtered-d20-s1.0`) points into an ensemble that is gone. Every ensemble behind a
`U` was written to the untracked `scratch/al-race/`, which no longer exists here; so was `prover-cmp.log`, the only
source for the section "Agreement with the prover's implementation". I had to rebuild `al-fast` and regenerate the ensembles.
They came back (below), so this is a matter of keeping evidence, not of a wrong number.
*Fix.* (a) Replace the end of the sentence at line 84 by:

> the record names the inequality, its source, its hypotheses and how floating point was rounded. It does not hold the
> field or the ensemble. A lower end from bounds 6, 7, 9, 10 and 11 is therefore checked by running the member again on
> an ensemble regenerated by `run_upper.py` or `run_upper_adaptive.py`. For `rankone` the pair `(b, c)` is stored; when its axes are
> those of an atom, that atom must be regenerated too.

(b) Better, and cheap: rerun the gold rows at `d = 20`, and keep in `runs/al-race/replay/` one `.npz` per row with `W`
in the basis of the support, the nodes and `N` (or the axes and `(b, c)`), and the ensemble where it is small. Up to rank 8 the field
is at most 8 × 8. (c) At line 400 replace "(`scratch/al-race/prover-cmp.log`)" by "(the log was not kept; the comparison has to be run
again before these figures are quoted)", or run it into `runs/al-race/`.

**2. Numbers with no run behind them, or against it (rule 6).**

| Where | Node | Record in `race-v2-d*.jsonl` | Replace by |
|---|---|---|---|
| line 1131 | `rankone` 0.096 against CAF's 0.120 at `noise-d3-p0.5` | `rankone` 0.0; CAF 0.1015; Werner frame 0.1201 | "At `d = 3`, signal weight 0.5, it gives nothing; CAF gives 0.1015 and the Werner frame 0.1200." |
| line 513, rank 8 | about 240 s | 91.6 s | "about 92 s" |
| line 513, rank 16 | about 490 s | 269.1 s | "about 270 s" |
| line 515, `d = 20` | 2–3 minutes | 42–89 s where it returns a value, 6–11 s where it stops early | "40–90 s with the fit" |
| line 515, `d = 5` | 20 s | 9–17 s where it returns a value, 1–1.4 s otherwise | "9–17 s" |
| line 504, `purity2` | about 20 s | 3.5 s | "about 4 s" |
| line 349 | 3.4036 with quadrature nodes, `random-d20-r4` | none | keep a run; my own code gives 3.404485, within 0.001 bit |

If the longer times came from an earlier run, name that run. The time for rank 16 matters: see "rank-16 plan" below.

**3. What the scoreboard rests on is not said where the scoreboard stands.**
- `al-copies` is missing from `depends` here and from the row in `dag.md`. Three gold at `d = 20` rest on it (random rank 8,
  filtered `s = 0.3`, noise 0.9) and three at `d = 10`. Without its members the counts are 23/26, 19/25, 18/22 and **16/20** at
  `d = 3, 5, 10, 20`.
- Its Statements 1, 3, 4 and 9 are now accepted, so the word "proved" on bounds 11 and 12 is right today. It was not on 2026-12-10.
- Some grades carry no information about the lower bounds: they hold with `L = 0`.

*Fix.* Add `[al-copies]{.node}` to `depends`. Replace the sentence at line 39 by "Bounds 11 and 12 rest on
`nodes/al-copies.md`, accepted 2026-12-22." Remove "under review" at the other six places. Replace item 8 of
"Unresolved / failed" by:

> 8. **What the counts rest on.** Bounds 10, 11 and 12 rest on `nodes/al-lower.md` and `nodes/al-copies.md`, both
>    accepted. Without the members from al-copies the counts (gold / silver or better) are 23/26, 19/25, 18/22 and 16/20 at
>    `d = 3, 5, 10, 20`.

and add under the table of counts:

> A grade says only that the interval is short. When `U` itself is small it is reached with `L = 0`. That is so for
> four of the 24 gold at `d = 3` and for one gold (thermal, `β = 0.5`) at each of `d = 5, 10, 20`. For silver or better it is so
> for 7, 5, 3 and 2 instances at `d = 3, 5, 10, 20`.

**4. Code: one false value, and failures that leave no trace.**
- `bounds.caf(state, m=…)` accepts an `m` below the local ranks. For a 3 × 3 isotropic state, `caf(state, m=2)` returns 0.9049,
  labelled proved, while `E_F ≤ 0.5557`. Nothing in the race passes `m` that way and no reported number uses it. *Fix:* before
  line 128 compute the ranks of both reduced states and
  `if m is not None and m < min(rank_A, rank_B): raise ValueError("caf: m below the local ranks")`; test the refusal. Or drop the option.
- `race.py` lines 243, 263, 281, 288, 299 and 308 catch `Exception` and drop it; line 216 drops every `ValueError`. Only
  `copies_floor` (line 274) records its error. A member that crashes looks like one that was not tried. `rankone` does crash:
  `ArithmeticError: tangent outside validated range` on every locally rank-deficient 3 × 3 state I gave it, since
  `rankone.py` lines 189 and 209 catch `ValueError` only. *Fix:* catch `(ValueError, ArithmeticError)` there, field by field, and in
  `race.py` append `dict(member=name, error=repr(e))` to the output in every handler. Then rerun one size and list the errors in the node.
  I found no sign in the present data that a grade was lost this way, but the data could not show it.

**5. Three things every node must have are missing (`CLAUDE.md`, "The two standards").** There is no "Is this the natural form?", nothing on
the circle, and many undefined terms (listed under "The two standards"). Text for the first two, to insert before
`## References fetched`:

> ## On the circle
>
> Take $\cos\frac\theta2|00\rangle+\sin\frac\theta2|11\rangle$. The states mixed from these form the disc with Bloch vector
> $(z,x)$. The cost is $f(\theta)=h_2(\frac{1+\cos\theta}2)$, and the roof is $E_F=h_2(\frac{1+\sqrt{1-x^2}}2)$.
> The race ends at once here. The partial transpose has trace norm $1+|x|$, and bound 2 returns the roof itself on the whole disc.
> So does bound 12: with $\xi=b(|00\rangle\pm|11\rangle)$ and a constant penalty, the field is $b^2(1\pm\sin\theta)$ minus a constant.
> With $b^2$ equal to the slope of the roof at $|x|$, this is the tangent to the roof. Bound 1 returns
> $h_2(\frac{1+z}2)-h_2(\frac{1+r}2)$ with $r^2=z^2+x^2$. It is exact on the circle and on the axis $x=0$, and strictly
> lower elsewhere, by up to about 0.2 bit. The upper end is attained by the two points of the circle at the same height $x$.
> Every gap in the tables is therefore an effect of larger systems.
>
> ## Is this the natural form?
>
> Partly. Bounds 3, 7, 8, 9, 10, 11 and 12 are one inequality,
> $E_F(\rho)\ge\operatorname{tr}(W\rho)+\min_\psi[S(\psi)-\langle\psi|W|\psi\rangle]$, with different fields $W$ and different ways to
> bound the minimum from below. A better node would state it once and list, for each member, its field and its price. The bounds
> by a local measurement (6) and by continuity (5) would stand apart. The scoreboard belongs with the data.

I checked the first paragraph on 40 random points of the disc (`circle.py`): bound 2 agrees with the roof to `9·10⁻⁶` (the grid of
its envelope), the tangent field to `2·10⁻¹⁰`, the largest loss of bound 1 was 0.201. The author should check the list in the second against the section headings.

## Minor issues and nits

1. **The rounding rule is overstated.** Line 90, replace "Every quantity is moved by its allowance in the direction that weakens the bound." by:
   > Every eigenvalue and singular value is moved by its allowance in the direction that weakens the bound. Three things are
   > not charged: the last evaluation of `ε₂` and of Wootters' formula (about `10⁻¹⁵`), the rounding of the outcome states in
   > `locc_blocks`, `filter_caf` and `wootters_pairs` (about `10⁻⁷` bit by Winter's bound), and the `10⁻¹⁰` by which `State` lets an
   > input miss positivity.

   I saw the first: `frame_werner` exceeds the exact value by `1.2·10⁻¹⁵` on a two-qubit state, `locc_blocks` by `5·10⁻¹⁶`. No grade is affected. The figure `10⁻⁷` is my estimate.
2. **"Certified" for binary64 numbers.** Node line 357, "a certified ceiling" → "a validated ceiling". Same word in `bounds.py:122, 354`,
   `copies.py:176`, `rankone.py:161`, `sphere.py:1`, `run_race.py:1` → "validated".
3. **A step used and not proved.** Bound 7 uses the improvement by a known value of `E_F` (`e_known` in `chart.py`), which is argued only
   in a code comment. The argument is right; move it into the node.
4. **Paths.** Line 112 and `bounds.py:117`: `refs/chen-2005-eof-quant-ph-0511155` → `refs/chen-2005-eof-lower-bound-quant-ph-0511155`.
   `scalar.py:5`: `refs/terhal-2000-isotropic-…` → `refs/terhal-2000-eof-isotropic-…` (line 122 of the node was corrected while I reviewed).
5. "at most `10⁻⁴` bit" for Winter's allowance on `U`: it is `1.045·10⁻⁴` for `thermal-d20-b8.0`. Write "at most `1.1·10⁻⁴`".
6. "38 tests" (`dag.md`): on a fresh checkout 35 pass and 3 skip, for want of the scratch ensembles. No test calls `cubic_floor`, `filter_caf` or
   `prover_roof` directly. `cubic_floor` supplies the rank-32 row and should have one.
7. **Refusals.** Shape, trace, Hermiticity and positivity are refused. NaN is refused only because LAPACK fails; dimensions `(2., 2.)` pass;
   `continuity` on a rectangular state fails by a shape error. Add three explicit checks.
8. **Free improvement.** The ceilings of `rankone` are valid but loose by 0.004 to 0.020 bit. With mine, noise 0.5 at `d = 20` has
   `L = 1.6179` in place of 1.6113, filtered `s = 1` has 1.5037 in place of 1.4977. No grade changes.
9. **Shorter proof for bound 12.** With `Φ` the matrix of `φ` in the chosen bases and `Φ = U√q V†`, put `D_ik = (|U_ik|² + |V_ik|²)/2`, doubly stochastic up to
   the conjugation of `V`. Then `|Σ b_i Φ_ii| ≤ Σ b_i D_ik √q_k` for `b ≥ 0`, and the penalty is `Σ c_i D_ik q_k`. The bound is convex in
   `D`, so its maximum is at a permutation. This replaces the two assignment problems.

## The parts the report says were not imported

Figures in this section marked (c) are those of `nodes/al-copies.md`, on its own random draws, and not mine.

- **PPT band** (`ppt.py`): no grade can change. At rank 32 it gives 1.88240 (c), below the cubic (2.3808 here). At rank 64 the
  retuned band gives 1.37979 (c) against 1.3168 here. Degree 2 loses 0.5289 at the atoms there, so `L ≤` about 2.30 for this ensemble, and silver needs 2.5065.
- **Star test** (`ppt.py`): no grade changes. 1.87724 (c) at rank 32, 0.93149 (c) at rank 64 before retuning.
- **Compressed corrections** (`compress.py`): negligible. 0.86151 (c) against 0.86005 (c) without them, rank 64.
- **Individual cuts** (`cuts.py`; only its `native` is imported): no grade changes. 1.79475 (c) at rank 32, 0.90571 (c) at rank 64.
- **Matrix-free application beyond side 15,504** (`matrix_free.py`): nothing proved is lost; al-copies does not use its values as lower ends.
- **Rank-16 plan at `d = 5, 10`**: left out on an estimate of 700 s against a budget of 600 s. The same plan took 269 s at `d = 20`. The
  estimate looks too high, and this is the one omission that may cost a grade. Run it.
- **Adaptive `U` only at `d = 20`, merged after the race**: reported correctly. The merge moves one grade, filtered `s = 0.3`, from silver to gold (18 → 19).
- **Quadrature against fitted nodes**: reported correctly as not studied.

It follows that recommendation 1 at line 1155 is too strong. Replace its text by:

> 1. **Degree 4 at rank 32.** The PPT band and star tests (`src/al-copies/ppt.py`) are not the route there: on the prover's draw
>    they give 1.882 and 1.877, below the cubic. The cubic loses 0.31 at the atoms, so it can reach at most about 2.83, and silver
>    needs 2.81. Degree 4 needs side `C(35, 4) = 52 360`, which has not been tried. At rank 64 the band is the best of the
>    prover's tests (1.380), and every degree-2 method stays wide there.

## The two standards

**Elementary.** Used and not defined, here or in the dictionary as far as I found: Holevo quantity, mutual information, entanglement monotone,
Schur-concave, partial transpose (one line is given, no example), twirl, perspective, supergradient and proximal cutting planes, Gaussian quadrature,
Ginibre matrix, Gibbs form and `χ²`, Fréchet derivative. Most need one clause. "Holevo quantity" can go: `S(ρ_A) − S(ρ)` follows from concavity of the conditional entropy.

**From the Book.** The node is a laboratory report of 1170 lines with two rounds on top of each other, and its first page is a change log. The main result, the
table at `d = 20`, starts at line 569. I suggest: the one inequality, the table of members, the scoreboard, what failed; the rest as an appendix. This is advice, not a condition.

**Failures** are reported plainly: region branching, the reduced-matrix tree, the full-rank states and the wide thermal rows are all named as failed or open.
**"Proved", "measured", "search"** are used as rule 6 asks, apart from minor 2. **Hypotheses**: every row of the table carries them; the code matches apart from Major 4 and minor 7.

## Checked

Scripts and outputs are in `scratch/review-al-race/`; each was run as `nice -n 10 bin/light -- .venv/bin/python -B <script>`.

**Upper ends** (`upper_regen.py`; ensembles regenerated with `al-fast`; mean and cost by my own code). Mean within `4·10⁻¹⁴` in trace norm, weights sum to one. Cost, at `d = 20`:
rank 2, 4, 8: 3.605082, 3.502803, 3.431551; tiles 0.213726; filtered 0.3: 1.976544; noise 0.9: 3.192677; thermal 0.5: 0.049055; `iso_pert` and `werner_pert` 0.01: 2.052922, 0.455231;
blocks a: 1.308768; rank 16: 3.316402; rank 32: 3.117667. Smaller sizes: ten more, all equal to the table. The adaptive runs differ from the author's by up to `2·10⁻⁴`.

**Lower ends**, no bound of the author's imported:

| Instance | Method | Node | Mine |
|---|---|---|---|
| six rotated symmetric states, near-symmetric at 0.001, 0.01, 0.1, blocks a and b, all `d = 20`; six smaller | closed forms (`lower_closed.py`) | – | node is never above mine or the exact value, and within `2·10⁻⁵` of mine |
| filtered 0.3; 1.0 (`d = 20`) | own ceiling (`lower_rankone.py`) | 1.930633; 1.497746 | 1.934695; 1.503731 |
| noise 0.9; 0.5 (`d = 20`) | same | 3.155971; 1.611384 | 3.165251; 1.617937 |
| noise 0.9 (`d = 10`; `d = 3`) | same | 2.279087; 0.721885 | 2.293277; 0.729592 |
| random rank 8 (`d = 20`) | own field and lift, 8 copies (`lower_poly.py`) | 3.3690 | 3.365199: gap 0.0664, limit 0.0686, **gold** |
| random rank 4 (`d = 20`) | recorded nodes, own field | 3.48076 | 3.481357 before Winter's allowance |
| random rank 2 (`d = 20`) | own lift; search on the Bloch sphere | 3.60452 | 3.601707; minimum of the search `−2.6·10⁻¹³`, consistent |
| tiles | own lift, recorded nodes | 0.2069 | 0.208601 on one block |
| random `d5-r4`; `d5-r8` | own lift | 1.33445; 0.87527 | 1.334298; 0.793878 (degree 4 only, does not reach the node's value) |
| random rank 16 (`d = 20`) | own lift, 4 copies | 3.0766 at 5 copies | 2.972079 at 4 |

**Attack** (`attack.py`): 70 two-qubit states, plain or embedded, near-pure, nearly separable or with tiny eigenvalues, against Wootters' formula at 60 digits. Nothing above the exact value but the `10⁻¹⁵` of minor 1. `cubic_floor` returned
zero on all of them, so this says nothing about it.

**Counts** (`counts.py`, own merge of the records): 24/26 of 26, 19/26 of 28, 21/25 of 30, 19/25 of 31, as in the node, under the definition in `waves/algorithm-01-lower.md`. No `L > U`, no `L` above an exact value.
`make_tables.py`, run on a copy, gives back `tables.md` and the `d = 20` table.

**Tests**: `bin/light -- .venv/bin/python -B -m pytest test/al-race`: 35 passed, 3 skipped, 83 s. The three pass once the ensembles are regenerated.

**Sources read**: Chen–Albeverio–Fei Eqs. (4), (6)–(12); Terhal–Vollbrecht Lemma 1, Eqs. (13)–(16), note [8]; Vollbrecht–Werner Eqs. (53), (56); Wootters Eqs. (9), (10); Winter Cor. 4. All say what the node says.
**Proofs re-derived**: bounds 1, 4, 7 and the reduction in 12: correct.

**Not checked.** The rank-32 value 2.3808 of `cubic_floor` and the rank-64 value 1.3168 (no grade rests on them); rank 16 at 5 copies, on which its silver grade rests (my 4-copy value has a gap of 0.349, over the limit 0.332); the lower end of
thermal 0.5 (my own test gives 0.0057 against 0.0071; the grade needs only `U`); the upper ends of the near-symmetric states at 0.001, 0.03 and 0.05 and the transported preparations; the shared full-rank draw; the growth, tree, floor and log-ceiling
tables beyond spot reading; the agreement with the prover's reference (no log); Vidal and Bennett et al. as sources.
