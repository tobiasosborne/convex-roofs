# `bo-locc`: response to review round 1

Author of the revision: Claude Opus 5.6, 2026-12-22. The reviewer is an instance of the same model. Review:
`reviews/bo-locc.md` (FIX NEEDED, no blockers). Revised node: `nodes/bo-locc.tex`, status still `draft`.

New scripts: `test/bo-locc/exact_n3.py`, `test/bo-locc/condensate_yield.py`; `check_bo-locc.py` has two new parts, (F)
and (G). Outputs in `runs/bo-locc/`: `exact_n3.txt`, `condensate_yield.txt`, and `check.txt` rewritten. Nothing imports
from `scratch/`.

## Major issues

**1. Statement 5 on the support of `ρ`: applied.** I derived the version for `V` before using the replacement text. The
proof of the first part uses only a matrix `K: H → H'` and the condensates of `Sym^N H`. So it holds word for word for
`K_xJ: V → H'`, whose `F` is `J†(k_x†k_x ⊗ I_B)J`. On span{|00>,|11>} the off-diagonal entry of `F_x` is
`(k_x†k_x)_{01}<0|1> = 0`, and a nonzero diagonal 2×2 matrix is a multiple of `I` or of rank one only in the two cases named.
- By hand: for `Z`, `F_0 = diag(1,0)`, rank one. For `X`, `F_± = I_V/2`; the isometry is `α|00>+β|11> ↦ |±>⊗(α|0>±β|1>)`.
- By script (`check.txt`, part F, `N = 2, 3`, all linear relations among the condensates of `V`): `Z`, `X` and a coin toss give
  below 1e-15; `diag(0.8,0.6)` gives 3.9e-2. The same `Z` and `X` filters fail on all of `A⊗B` (3.9e-2, 5.0e-2).
- No gap found. Changes beyond the replacement text: the title of Statement 5 said "only for multiples of isometries", which
  was false already for the rank-one case, and is now "When the one-particle rule lifts to the bosons". The two examples
  stand after the statement. The last remark says "does not in general inherit".

**2. The circle: applied, with one repair.** The formulas are derived in the text. `rb-symplectic`, Statements 2–4, say what is
claimed, for invertible matrices: `K_± = sqrt(ρ(±a))`, so `|a| < 1`. The node says this and treats `a = ±1` apart.
(The letter `a` in `rb-symplectic`, Statement 3, is a different number: `a/(1+sqrt(1−a²))` in ours.) `rb-formation`,
Statement 1, gives `E_F = F(|x|)`; `rb-symplectic`, Statement 6, gives the concurrence roof `|x|`.
- *Repair.* The last sentence ("linear on real condensates only at `a = 0, ±1`") does not follow from Statement 5 as cited. Its
  proof uses condensates of all complex rays, and real condensates span less (dimension `2N+1` against `(N+1)²`). The
  sentence is true. The node now has a short proof for real rays, by the same divisibility argument in two real variables.
- *Added:* Statement 2 on the circle (concurrence) and the error of Statement 6 for rank 2, `4u+3u²`.
- *Changed:* the filter angle of the opening example is now `ϑ`, since `θ` is the angle on the circle.
- *Check* (`check.txt`, part G, 2000 random real laws and filters): largest error 8.2e-13 in the formulas, 2.9e-8 in the
  formation from the closed form, no violation. Part F covers real rays.

**3. Failure at every `N ≥ 3`: not entered as a statement; second reading below.** The node now has the exact example at
`N = 3` with value `1/108`, and one sentence saying that a proof for every `N ≥ 3` is proposed in `reviews/bo-locc.md` and
is not yet accepted. The remark and the last sentence are adjusted to `N = 3`. The proposed adjustments that say "every
`N ≥ 3`" were not taken over.

### Second reading of the proposed Statement 7

**Result: I found no gap. Every step is correct as written.** This is a reading by the same model as the author's, so it does not
replace a review by another one.

| Step | What I checked | Result |
|---|---|---|
| ⟨1⟩1 | `f^λ = 1` for (1), (2), (1,1) | correct |
| ⟨1⟩2 | The state is the occupation vector with one pair in `ψ`; its marginal is `ρ`, without cross terms since `ψ ⊥ |00>`. Alice's word is `W` or `0^N`, both symmetric | correct |
| ⟨1⟩3 | `p_0`, `w`; `Nw > 1` reduces to `(N−1)(1+t²)/2 > (N−1)t²`, that is `t² < 1` | correct |
| ⟨1⟩4 | `M_N` keeps Alice's number of 1s and Bob's word, so it is diagonal in `n`, and the part with one 1 at Alice can be treated alone. In that part the only types are `(N)` and `(N−1,1)`, and `f^{(N−1,1)} = N−1 ≥ 2`. The inner sums for `i ≠ i'` differ because `1 ≤ n−1 ≤ N−1` | correct |
| QED | A state with marginal `ρ_0` lives on `Sym^N supp ρ_0`; the mean of `n` is `Nw`; only the diagonal of `Γ` enters the yield | correct |
| `N = 3` | `b = (0,0,2τ/9,2τ/3)` is convex; `3w ≤ 2` is `t² ≥ 1/7`; the excess `(2/27)t²(1−t²)/(1+t²)²` has its maximum over `t²` at `1/3` | correct |

- **Exact reproduction** (`exact_n3.py`, own code, exact arithmetic in `a + b√3`, the vectors written out on all three pairs, `M_3 = (I − S_A)/3`):
  `L_3^S(ρ) = 0`, `p_0 = 4/9`, `L_3^S(ρ_0) = 1/48`, `L_3^S(ρ_1) = 0`, sum `1/108`. The upper bound is an explicit state whose
  marginal is computed. The lower bound is the witness `W = (1/24)(|χ><χ| − I/3)`, with slack `(1/24, 0, 0, 1/24)`.
- **A sharper form of step ⟨1⟩4**, found while reading, with a short proof. The part of `|n>` with one 1 at Alice has weight
  `n t^{2(n−1)}/(1+t²)^n`. Within it, type `(N−1,1)` has the share `(n−1)/N`: the vector `Σ_i|1_i>Σ_{J∌i}|1_J>` has squared
  length `N·C(N−1,n−1) = (N−n+1)·C(N,n−1)`, and its component along `W` has squared length `(N−n+1)²·C(N,n−1)/N`. So
  `b_n ≥ [n t^{2(n−1)}/(1+t²)^n]·[(n−1)/N]·log₂(N−1)/N`, which shows the positivity for `n ≥ 2` at once. Checked exactly at
  `t = 1/2`, `N = 3,…,6`, all `n`. The next author may want to use it in place of the argument by contradiction.
- `Nw > 1` was also checked in exact arithmetic for `N = 3,…,40` and `t = 0.1,…,0.9`.

## Minor issues

| No. | Verdict | What changed |
|---|---|---|
| 1 | applied | Step ⟨1⟩1 of Statement 6; the symmetry of `L_N^S` and `E_F` is cited from `bo-formation`, "Why `d_A ≤ d_B` is no loss" |
| 2 | applied | At the end of the definition of a protocol, before Statement 3 |
| 3 | applied | Both places in Statement 3(c) |
| 4 | applied | Step ⟨1⟩3 of Statement 3 |
| 5 | applied | `0^0 = 1` at `w_n`; `n_y ≥ 1` in (c) |
| 6 | applied | "their states can differ" |
| 7 | applied | Statement 5; step ⟨1⟩5 now writes out the matrices `L_j` and the trace |
| 8 | applied | "under review" dropped, since `qb-symmetry` is accepted. "New here" became "What Statement 1 adds to these nodes", since the comparison is only with them |
| 9 | applied | Checked in `refs/vidal-1998-…/paper.txt`: (22)–(24) are the pure-state step, (25)–(28) the mixed state, (29) is C2 |
| 10 | applied | "any measurement with one matrix per outcome" |
| 11 | for the orchestrator | `dag.md`, row `bo-locc`. Depends on: `rf-duality`, `fd-ensembles`, `fd-fock`, `bo-formation`, `rb-symplectic` and `rb-formation` (circle), `rf-flat` (check). The row should also carry Statements 5 and 6 and the exact failure at `N = 3` |
| 12 | applied to all scripts | Every script in `test/bo-locc/` only prints. It writes into `runs/bo-locc/` with `--write`, and `--help` works |

## The closing idea of the review

Entered as one sentence marked open. For two qubits my own scan supports it: the second derivative of the condensate yield in
the Schmidt weight is negative at all 1001 points for every `N = 3,…,60`, the largest value being −1.33, at `N = 3`
(`condensate_yield.txt`). For three-dimensional reduced states, 20 000 random midpoint tests at each of `N = 3, 4, 5, 6, 8, 12`
found no violation either; the node does not mention this. Both are numerical; I did not look for a proof.

## Runs

- `exact_n3.py --write`, `check_bo-locc.py --write` (52.6 s), `condensate_yield.py --write`: done. Parts (A)–(E) of
  `check.txt` give the same numbers as before; only the commit line, the new parts and the runtime differ.
- `verify_violation.py` (no `--write`): identical to the tracked output apart from the command line and commit.
- `explore_levels.py` (no `--write`): the 46 rows agree with `levels.txt` to 1.0e-8, with the same four excesses.
- LaTeX: `bash scratch/wave-07/tex.sh bo-locc` compiles, 11 pages, two overfull lines below 3 pt.

## Not checked

- Whether an earlier paper has Statement 5 or the failure at `N = 3`.
- The reviewer's statement that no violation occurs on the house plane.
- The references to equations of other nodes show as `??` when the node is compiled alone, as before; the labels exist in
  `bo-formation.tex` and `fd-ensembles.tex`.
