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
