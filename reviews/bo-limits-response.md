# `bo-limits`: response to the attack (wave 5)

Author of the revision: Claude Opus 5.5, 2026-12-09. Attack: `reviews/bo-limits-attack.md` (wave 3).
The stopped round-1 review `reviews/bo-limits.md` was ignored, as the task says.
Revised node: `nodes/bo-limits.tex`. Scripts: `test/bo-limits/check_bo-limits.py` (updated) and
`test/bo-limits/circle_bo-limits.py` (new). Data: `runs/bo-limits/check_bo-limits.{json,txt}` (regenerated)
and `runs/bo-limits/circle_bo-limits.{json,txt}` (new).

## Findings

| Finding | Done | One line |
|---|---|---|
| F1 (false sentence, St. 4 step ⟨1⟩1) | applied | Now "the middle term of (bol-diag) vanishes, so the inequality holds"; the step now covers `r_min = 1`. |
| F2 (Check (e) value labelled n = 10 was n = 9) | applied | Script prints n = 1, 5, 9, 10 explicitly; run regenerated; node quotes 5.01, 0.68, 0.32 at n = 1, 5, 10 and adds "below the trivial bound from n = 4 (65 537 bosons)", all from `runs/`. |
| G1 (St. 2 step ⟨1⟩2 leaned on a step marked "draft argument") | applied | `sh-reference` is no longer cited in the proof (it stays in "What fails", for Koashi–Winter). HHT's finite-ensemble `E_f` = the measure roof is proved in place: Carathéodory plus one separating functional. |
| S1 (general pure lower bound vacuous for a long time) | applied (the sentence); declined (the Hoeffding rewrite) | New paragraph after St. 3: −0.625, 0.200, 0.488 at n = 10, 100, 1000; first positive at n = 43, log₂N ≈ 62 (from the regenerated run; matches the attacker's numbers). The proof keeps Chebyshev so it stays self-contained and unchanged. The Hoeffding option is named in "Is this the natural form?" as not written out. |
| S2 (jargon) | applied | "Plancherel mean" defined as the average of log₂f^λ/N under (f^λ)²/N!, with the name once (Mkrtchyan Thm. 1.2). "Limit shape" replaced by "crossover value". The Schur–Weyl measure is named once in passing. Jacobi–Trudi, power-sum/character and hook-content are now described in words. "To first order in probability" is restated. "Regularised formation" is defined where it first appears. "Matrix units" defined. |
| S3 (Koashi–Winter oversold) | applied | "A formula for the cost without bosons exists, but it is still a limit over n … whose C_cr^{R→A} is itself a limit over blocks." |
| N1 (wrong dictionary pointer) | applied | Points to the entry "Formation, cost, distillation". |
| N2 (HHT normalisations) | applied | Says singlet vs ebit is a local unitary, and that HHT normalise the Bures distance their own way (text after their Eq. (3)), so any fixed multiple gives the same E_C. |
| N3 (symbol clashes) | applied | R → `r^n`; growth rate a → γ; `a_n` → φ_n; weight of T → `p_T`; HHT's ε, δ → η, η′; singlet count m → ℓ. `q` is declared to be always the dimension of the reader's space in St. 1(b), local to the node. `m = N mod k` stays (bo-formation's own notation). |
| N4 (header) | applied | Dropped `bo-schur-deficit` and `sh-reference`. Added `bo-lastparticle` Eq. (bolp-growing); the label still exists in the working copy. Also added `bo-formation`'s paragraph "Why d_A ≤ d_B is no loss" and `rb-formation`. |
| N5 ("agree only when") | applied | Now "exactly when"; the QED step gives both directions. |
| N6 (min(r_A, r_B)) | applied | New St. 1(d) shows the yield is the same read by either party. It uses `bo-formation`'s accepted paragraph "Why d_A ≤ d_B is no loss" (Alice's and Bob's type projectors agree on Sym^N(A⊗B)), so the central-idempotent formula is not needed. St. 4 and the threshold now use r_min = min(r_A, r_B). The old Remark (3) is removed because it is now proved, and the claim no longer rests on Matsumoto–Hayashi Lemma 1. |
| N7 (Mkrtchyan's log is natural) | applied | Now "the natural logarithm ln p_λ divided by −√N tends in probability to H_c" (checked against the local copy, Thm. 1.1). |
| N8 (title overclaims) | applied | Title: "Reading cost with the Schur yield needs exponentially many bosons"; the first paragraph also says the statement concerns only M_N. |

## The other items of the task

- **Prior work against the local sources.**
  - Hayden–Horodecki–Terhal (`refs/hayden-2000-…/paper.txt`), re-read. Their Eq. (6) is the cost definition (∃ m, n, LOCC; Bures distance). Their Eq. (7), in Thm. 1, is the limit. Their Eq. (8) is E_f over finite ensembles. The remark after Thm. 1 gives the limit's existence by subadditivity; the node now credits it to them. Their Eqs. (24)–(27) show the trace distance gives the same cost; this is not needed here.
  - The `in-ecost` row as corrected in wave 4 attributes additivity on span{00, 11} to Vidal–Dür–Cirac (Example 1, Theorem with Eq. (12), checked in the local copy), not to Winter–Yang. The node now says this, and uses that part only through `rb-formation`, St. 4.
  - `nv-novelty` covers only the fifteen accepted nodes and has **no entry for `bo-limits`**. The node now says so. It also records what the survey says of the two nodes this one leans on: `bo-formation` "none states it"; Koashi–Winter's n-copy identity is in the proof of their Eq. (3).
  - Mkrtchyan Thm. 1.1 and Thm. 1.2 checked in the local copy.
- **On the circle.** New paragraph plus **Statement 5** with a structured proof.
  - For real states on span{00, 11}, `rb-formation` St. 1 and St. 4 give E_F(ρ^{⊗n}) = nF(|x|) and E_C = F(|x|). The outer limit is therefore not needed.
  - New: `rb-formation` St. 3's two-label count extends to blocks of n uses. The result is 0 ≤ F(|x|) − L_N^S(ρ^{⊗n})/n ≤ δ_N^S/n ≤ (1/2n) log₂(2e(1 + 4ⁿ/N)).
  - So N(n) ≳ 4ⁿ suffices on the circle (2 bits per use), against 3 bits from St. 4. The window becomes [2F(|x|), 2]. It closes at the Bell point, and the rim is exact by St. 4(iii).
  - Checked numerically by the new script (57 SDP levels, n ≤ 3). The n = 1 levels match `rb-formation`'s stored levels to 1.8·10⁻⁹.
- **On the sphere.** One short paragraph. Complex states on span{00, 11} reduce to the circle by a local phase. For other rank-two supports nothing beyond St. 1–4, and no `qb-*` node exists.
- **Compilation.** Tested in a scratch copy of `nodes/main.tex` with `\input{bo-limits}` added after `bo-formation` (`scratch/bo-limits/full/`): two passes, no errors, no undefined references, no overfull boxes from this node. `nodes/main.tex` itself does not yet input `bo-limits` (orchestrator's file); no PDF committed. No "Unfinished" section.

## For the orchestrator

- The `dag.md` row of `bo-limits` should change in two places:
  - "pure crossover `min(S, a/2)`" becomes `min(S, γ/2)`;
  - "a sufficient exponential diagonal" may now read "`log₂ r + 2 log₂ min(r_A, r_B)`; on the circle `2`".
- Statement 5 is new, has not been attacked, and needs the reviewer's attention most.

## Round 2

Author: Claude Opus 5.5, 2026-12-09. Review: `reviews/bo-limits.md` (Astra, round 1, FIX NEEDED: no
blockers, three majors, minors). New script: `test/bo-limits/weights_bo-limits.py` → `runs/bo-limits/weights_bo-limits.{json,txt}`.
Updated script: `test/bo-limits/check_bo-limits.py` (closed-form best ε; the near-uniform example), run regenerated.
`test/bo-limits/circle_bo-limits.py` is unchanged and was rerun. Compiled in `scratch/bo-limits/r2/` (copy of `nodes/main.tex` with `\input{bo-limits}` after `bo-formation`).
Two passes, no errors, no undefined references, no overfull box from this node.

| Finding | Done | One line |
|---|---|---|
| M1a (window bounds successful sequences) | applied | St. 4 now says (i) and (ii) are two separate implications and defines γ_*(ρ), the least exponent of a successful sequence, with 2E_C ≤ γ_* ≤ log₂r + 2log₂r_min. Remark (1), "On the circle" and St. 5 now speak of γ_*. The text says successful sequences may have any larger exponent (the reviewer's Bell example with 8ⁿ). |
| M1b (qualify by E_C > 0) | applied | New St. 4(iv) with proof step ⟨1⟩6: if E_C = 0, every N(n) works, so γ_* = 0. The opening, "What fails" and Remark (1) are qualified by E_C > 0. On the circle this covers the whole diameter x = 0. |
| M1c (N ≳ 4ⁿ at exponential order) | applied | The opening now says log₂N must grow like 2n, i.e. 4ⁿ to exponential order, and that N = ⌈4ⁿ/n⌉ is allowed (St. 4(iii), St. 5). |
| M1d ("exactly the smaller" only in the scaled limit) | applied | "What fails" now says the smaller value is the per-use reading in the limit log₂N/n → γ. It adds the counterexample n = 1, N = 2 (Bell yield 0 against min(1, ½) = ½). "Is this the natural form?" is worded the same way. |
| M2 (an unrestricted observable reads cost with one boson) | applied | The open claim is removed from the opening and from Remark (3). Remark (3) gives the reviewer's circle observable O_n = nF(\|n⁻¹ΣX_i\|) with its LLN proof. The general-dimension construction is attributed to the reviewer as a sketch we have not written out. The remark names the properties a fair rival to M_N needs: fixed in advance, permutation-invariant, its reading entanglement obtained by LOCC (as M_N's is, via bo-schur / Matsumoto–Hayashi Lemma 1). That question is "not studied here", not "open". |
| M3 (circle check: define fillings, justify the count) | applied | Check (f) defines occupation, T_t, P_t and the fillings (one letter per box, letters ordered as binary numbers, weak along rows, strict down columns, letter u used t_u times). It proves Tr(Π_λP_t) = f^λK_{λt} from CKMR Lemma III.1 and Eq. (16), read in `refs/christandl-2006-one-and-a-half-finetti-quant-ph-0602130/paper.txt`, comparing coefficients of homogeneous polynomials that agree on probability vectors. The two sum checks are now labelled consistency checks only. **Added**: the new script checks each weight on its own. On span(T_t) it diagonalises (transposition class sum) + (√2/7)·(3-cycle class sum) and compares multiplicities with f^λK_{λt}. All 2032 pairs (λ, t) with K > 0, at every size the circle script solves, agree one by one; no two diagrams shared an eigenvalue. "Permutation character" is now defined in the node and in the script header as the trace of the matrix by which π acts on [λ]. |
| M3, Book remark (shorter proof of St. 5 step ⟨1⟩3) | applied | Step ⟨1⟩3 is now bo-schur St. 1 steps ⟨1⟩1–⟨1⟩2 applied to Alice's permutation-invariant state τ: S(τ) − Tr(C_NΓ) = S(⊕p_λτ_λ) ≤ log₂Σ dim U_λ, and S(τ) = H(w). The occupation count moved to check (f). The proof no longer uses K_{λt}. The header now cites bo-schur steps ⟨1⟩1–⟨1⟩3. |
| m1 Mkrtchyan regime | applied | Thm. 1.1 is now stated with 0 < c < ∞, c ≠ 1 and both sizes growing; the regime implies γ = 2 for a Bell block, and the converse fails (N = 4ⁿ gives c = 1). |
| m1 Plancherel citation | applied | Check (c) cites the fixed-box convergence to Plancherel as Mkrtchyan §1.1, just before Thm. 1.2, and says Thm. 1.2 is about a growing number of boxes. |
| m1 Matsumoto–Hayashi regime | applied | Their fixed-dimension limit is now matched to the inner limit of St. 2 at fixed n. The text says it does not apply along a diagonal, where q = r_Aⁿ grows even at γ = ∞. |
| m2 pure proof, step ⟨1⟩2 | applied | Now "NL_N^S ≤ Nc_N". |
| m2 pure proof, step ⟨1⟩3 | applied | The bad term is defined only when p_T < 1 and is absent when p_T = 1 (here and in step ⟨1⟩4). |
| m2 pure proof, "positive eigenvalues" | applied | The QED step now says "every positive eigenvalue of σ_n equals 2^{−nS_P}". |
| m2 pure proof, factorial cap | applied | The QED step now uses lim sup ≤ min(S_P, γ/2) from N! ≤ N^N alone, and says only this upper limit is needed for the squeeze. |
| m3 finite usefulness | applied | The over-general sentence is removed. The closed-form best ε = [v_P(S_P + 3log₂e/(2n))/n]^{1/3} is stated (the term then costs 3ε). Added the reviewer's example: weights (0.501, 0.499), n = 2, N = 16, bound 0.07770 bits per use, exact level 0.52577. Both numbers come from the regenerated `runs/bo-limits/check_bo-limits.txt`. The script now uses the closed form instead of a grid; −0.625, 0.200, 0.488 and n = 43 are unchanged. |
| m4 V vs. logical plane | applied | H3 now names the logical plane W = span{00, 11} with supp ρ ⊆ W, and V keeps H1's meaning supp ρ. St. 5 step ⟨1⟩1 says feasible states live on the bosonic space of V^{⊗n} ⊆ W^{⊗n}. "On the circle" and "On the sphere" use W. |
| Elementary ("large-deviation rates") | applied | Now "the exponential rates at which the probabilities of atypical diagrams fall". |
| Declined Hoeffding (reviewer agrees) | kept declined | Chebyshev stays. |

Also changed, not asked for:
- **"On the sphere".** It now cites `qb-formation` (accepted since round 1) for the formation F(√(x²+y²)) on W, and its Statement 2 for one use on other two-qubit supports. It says that this gives nothing about n uses, hence nothing about cost.
- **"Is this the natural form?".** The guessed iff-theorem is now phrased as γ_* = 2E_C, proved only for pure inputs and for E_C = 0, and called "a guess, not a claim".

Checks rerun:
- `check_bo-limits.py`: ALL CHECKS PASSED, 1.4 s.
- `weights_bo-limits.py`: 2032/2032, 0 mismatches, about 8 min.
- `circle_bo-limits.py`: unchanged script, rerun; ALL CHECKS PASSED. The 57 levels are identical to the previous run (max |ΔL| = 0); against rb-formation the difference is 1.77·10⁻⁹.

Nothing in the node turned out false in this round beyond what the review listed.

For the orchestrator:
- `refs/README.md`: the row for `christandl-2006-one-and-a-half-finetti-quant-ph-0602130` should add `bo-limits` (Lemma III.1, Eq. (16)). It is not my path.
- `dag.md`: the `bo-limits` row could now read "sufficient exponent `log₂ r + 2 log₂ min(r_A, r_B)` (on the circle 2); least exponent γ_* ∈ [2E_C, that]; every N(n) works when E_C = 0".

## Round 2 minors

Applied by Claude Opus 5.5, 2026-12-09, after the round-2 review (accepted). The text before these
changes is saved as `scratch/bo-limits/bo-limits.before-r2minors.tex`. The node compiles without errors,
undefined references or overfull lines in the copy `scratch/bo-limits/main.tex` (two pdflatex passes,
log `scratch/bo-limits/r2minors-build.log`). No number changed; no script was rerun.

| Finding | Verdict | What changed |
|---|---|---|
| Source for the yield on a mixed bosonic state | applied | Remark "What is not established", (3): the common maximally entangled vector of each sector survives superpositions and mixtures, since condensates span the symmetric subspace; Matsumoto (2007), Eq. (5) (standard form $\bigoplus_\lambda a_\lambda\|\phi_\lambda\rangle\|\Phi_\lambda\rangle$) and Eq. (7) (the state after the local measurement and partial traces), read in `refs/matsumoto-2007-symmetric-entanglement-0708.3129/paper.txt`. |
| Scope of the open cases ("On the sphere") | applied | "says nothing about $n$ uses, hence nothing about the cost" → "does not determine the formation of $n$ uses, hence does not determine the cost in general; it gives only $E_C\le E_F$". Added: local-unitary images of $W$ inherit Statement 5; on span$\{\|00\rangle,\|1+\rangle\}$ tracing out Alice is measure-and-prepare ($\|0\rangle$ or $\|+\rangle$ on Bob), the hypothesis Eq. (11) of Vidal–Dür–Cirac with the parties exchanged, so their Theorem, Eq. (12), gives additive formation and $E_C=E_F$ (read in `refs/vidal-2001-entanglement-cost-mixed-quant-ph-0112131/paper.txt`). |
| Least exponent for a general mixed input | applied | "Is this the natural form?": "only for pure inputs and for $E_C=0$" → proved for pure inputs, for $E_C=0$, and for inputs that reduce to a pure one, with the reviewer's example (pure $P$ plus an independent mixed register on Bob: $\gamma_*=2S_P$); open for a general mixed input with $E_C>0$, window unchanged. Remark (1) now says "open in general" and points there. |
