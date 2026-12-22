# Response to the review of bo-lastparticle-sharp, round 1

Reviser: Claude Opus 5.6, 2026-12-22. The review is `reviews/bo-lastparticle-sharp.md` (ACCEPT). Edited:
`nodes/bo-lastparticle-sharp.tex`. The bound, its constants and its range are unchanged.
**The fragment is not merged into `nodes/bo-lastparticle.tex`:** the review says which passages must change and does not
write the new text. The text I would insert is below, unchecked.

## Read this first

The accepted statement is true as far as I can see. Four details of the review are wrong or would do harm:

1. **Minor 1, the missing cap.** The unsimplified bound as printed there has no `min{2, …}`, and the review says it is at
   most the stated one "on every case tested". Without the cap this is false once `u = (r−1)k/N` is large: at `r = 2`,
   `N = k = 3` it is 2.866 against 2. With the cap it is never larger, by the last step of the proof. The node has the cap.
2. **Minor 1, `r = k = 2`.** "`1/m − 1 < d`, so the bound is `4/(N+1)`" fails at `N = 2`, where `1/m − 1 = 1/2 > d = 1/3`
   and the bound is `5/3`, not `4/3`. It holds for `N ≥ 3`, which is what the node says.
3. **Minor 7, the label "Statement 4".** It must stay. `manycopy/paper.md`, `overview/overview.tex`, `nodes/bo-toeplitz.tex`,
   `nodes/mc-meanfield.md` and `nodes/qb-bosons.md` cite the sharpening as Statement 4. If the fragment is placed after the
   energy statement, it is the fourth statement and Statements 1 and 3, cited by `rb-bosons`, keep their numbers.
4. **Minor 0, "no `qb-*` node on two-mode bosons exists yet".** `nodes/qb-bosons.md` now exists as a draft. The fragment
   does not cite it, since it is not accepted.

## Minors (wave 7)

None had been applied before.

- **0. On the circle. Applied**, with both cautions. Recomputed: the comparison with `ε_{N,k}` for all
  `2 ≤ k ≤ N ≤ 2000`, 0.068 against 0.201 at `N = 100`, `k = 2`, and the threshold `N = 7`. The comparison is marked
  numerical. "For bounded `K_k`" was added to "uniformly in `k ≤ N`", since `K_k` changes with `k`.
- **1. The bound before simplification. Applied** as a remark after the proof, with the one-line comparison of two states
  below `tΩ` and the permission to use it as `b`. Corrected as in points 1 and 2 above. The accepted statement was left as
  it is. The capped bound was compared for `r ∈ {2,3,5}`, `N < 400`, all `2 ≤ k ≤ N`.
- **2. Cycling inside the partial trace. Applied.**
- **3. `x_j ∈ [0,1]`. Applied.**
- **4. Natural form. Applied:** the divergent sum, the place `u = 1` of the example, and 1.077 (`4582/7293` in
  `runs/bo-lastparticle/sharp_k.csv`). The figure 1.067 is credited to the reviewer's search. I did not rerun that search.
- **5. Check paragraph. Applied:** 1.077 and 0.789, recomputed from the same file.
- **6. Comparison with `bo-twobody`. Applied.** `e_2 = 2N/(N²−1)` agrees with the exact entries of the file for even `N ≤ 30`.
- **7. Merge. Not done**, see below. The `dag.md` row is the orchestrator's.
- **8. Wording of the statement. Applied.**
- **9. Phase of `L_z`. Applied.**

## Proposed merge into `nodes/bo-lastparticle.tex` (unchecked by a reviewer)

**Where the fragment goes.**
- From `\begin{statement}[4. …]` up to its paragraph "Check": directly before `\begin{remark}[Other decompositions]`.
- Its "Check", headed "Check of Statement 4": directly before `\begin{remark}[Is this the natural form?]`.
- Its last remark, headed "Is Statement 4 the natural form?": directly before `\begin{remark}[Changes after the standards reading]`.
- Dropped: the opening paragraph, H1 and H2 (word for word those of the node) and "Proposed dictionary entries".

**Four replacements.** The first three are the passages of minor 7. In the energy statement, replace

```tex old
in its stated range (at $k=N$ only \eqref{eq:bolp-growing} and the first bound
of the corollary are available). Then
```
with
```tex new
in its stated range (of these, at $k=N$ only \eqref{eq:bolp-growing} and the
first bound of the corollary are available), or the bound
\eqref{eq:bolp-sharp} of Statement~4 below, which holds for every $k\le N$. Then
```

In "Closest prior results", replace

```tex old
($2kd/(N-kd)$ and $2kr/M$), those here are of order $k^2/N$ or $\sqrt{k/N}$; the
exact mean is what is bought.
```
with
```tex new
($2kd/(N-kd)$ and $2kr/M$), those of the first statement are of order $k^2/N$ or
$\sqrt{k/N}$. Statement~4 is linear in $k$ too, $(2+\sqrt2)(r-1)k/N$, and keeps the
exact mean.
```

In "Is this the natural form?", replace

```tex old
Whether
last-particle rounding obeys $e_k\le C\,rk/N$ is the natural open question; it
would make one statement out of two.
```
with
```tex new
Statement~4
settles the shape: last-particle rounding obeys
$e_k\le\min\{2,(2+\sqrt2)(r-1)k/N\}$. The best coefficient is open.
```

The paragraph after it proposes a route to that bound, which is no longer needed. Replace its heading

```tex old
\emph{An idea, not checked.}
```
with
```tex new
\emph{Another route to a linear bound, not checked and no longer needed.}
```

**To update with the merge:** the node's dependency line (`bo-twobody` and `rb-bosons`, both cited in remarks only), the
`dag.md` row, and the references to the file name `bo-lastparticle-sharp` in `overview/overview.tex`, `nodes/bo-toeplitz.tex`
and `nodes/qb-bosons.md`. `rb-bosons`, Statement 8, may then take the smaller error. That is a change to another accepted node.

## Checks after the edits

- `test/bo-lastparticle/check_sharp_k.py`, on a copy that differs only in its output path: 1572 comparisons, no violation,
  and the data rows equal `runs/bo-lastparticle/sharp_k.csv`. `check_examples.py` and `check_bo_lastparticle.py` run
  through; the latter gives the ratios printed in the node.
- New numbers in the text: `scratch/w7-minors/sharp_numbers.py` (`scratch/` is not tracked).
- LaTeX: `nodes/main.tex` with the fragment added compiles without errors or undefined references
  (`scratch/w7-bo-lastparticle-sharp/main.pdf`). The proposed merge, applied to a scratch copy by
  `scratch/w7-minors/try_merge.py`, compiles too (`merged.pdf` there).
