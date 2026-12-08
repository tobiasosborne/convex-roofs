# Review of bo-formation — round 1
Reviewer: Claude Opus 5.5 (Anthropic); author GPT-6.2 Astra (OpenAI)
Verdict: ACCEPT

Every statement in the node is true as stated, and the proof given proves it. I checked each
constant by hand and by script: the block splitting, the factor ½ between the trace-norm distance
and the yield (the midpoint trick), the remainder block, the use of the last-particle bound, and
the choice of `k` in the rate. The node proves the plan's guess with `k − 1` in place of `k` in both
rounding terms, which is stronger, since `k − 1 ≤ k` in each term. Every constant depends only on
`N`, `k`, `r` and `d_A`. There is no `λ_min`, so the claim of uniformity in the eigenvalues holds.
I could not break the bound. The only states where it could fail are two-qubit states at large `N`,
because below `N = 96` its `k = 1` value is already `log₂ d_A ≥ E_F`. On the logical support, for
14 states with `λ_min` down to `5·10⁻⁶` and `N` up to 2048, the true gap is at most 0.069 times the
bound. The node uses no more from any cited node than that node states (details under Checked).
Its acceptance still has to wait for the cited drafts. Two of those citations can be dropped (m1).

## Blockers
None.

## Major issues
None.

## Minor issues and nits

**m1. Cite less.** Proposed fix: make the node depend only on `bo-schur` and `bo-lastparticle`, as
its `dag.md` row does.
- Step ⟨1⟩1 re-proves `0 ≤ L_N^S ≤ E_F`. That is already eq. (bo-schur-formation) of
  `bo-schur`, Statement 2, so cite it.
- `rf-duality` is not needed anywhere. The upper bound holds for every law in `M(ρ)`, so take
  the infimum (as `bo-schur` review m2 points out). In step ⟨2⟩3, `E_F ≤ ∫S dμ` needs only that
  `μ ∈ M(ρ)`. `rf-duality` is a draft at FIX NEEDED.
- `bo-lift`, Statement 1, is stated under its H2, which assumes a polynomial cost. The entropy is
  not one. The node uses only the identity that the lift's marginal is the mean. It already proves
  that in one clause ("tracing out `N−1` factors in `P^{⊗N}` leaves `P`"), so the citation can go.

**m2. Step ⟨1⟩1 is stated at level `N` and used at level `k`.** Steps ⟨2⟩2 and ⟨1⟩2 use it at
level `k` and at level `m`. Say "at every level `n`: `1 ≤ f^λ ≤ d_A^n`, so `0 ≤ M_n ≤ log₂ d_A`".
Also define `‖X‖₁` on the spot: the sum of the singular values, which for Hermitian `X` is the sum
of the absolute eigenvalues. Step ⟨2⟩2 needs exactly that. The dictionary uses `‖·‖₁` in
*Distance* but does not define it.

**m3. Step ⟨1⟩5 skips a line.** The inequality `log₂(k+1)/k ≤ log₂N/t` follows from two facts:
`x ↦ log(1+x)/x` is decreasing on `x > 0`, and `t + 1 ≤ N`. Together they give
`log₂(k+1)/k ≤ log₂(t+1)/t ≤ log₂N/t`. Say this. Everything else in the step checks (see Checked).

**m4. Say where the bounds stop being vacuous, and how loose they are.** For two qubits:
- The block bound, minimised over `k`, equals 1 bit for `N ≤ 95`. It drops below
  `E_F(ρ_s) = 0.7219` only from `N = 300` on.
- The rate (bof-rate) is below 1 bit only from `N = 1001` on, and below `E_F(ρ_s)` from
  `N = 2736` on.
- The node's own numbers show `gap·N/log₂N ≈ 0.81` (N = 128) and `0.74` (N = 512). On my 14 test
  states it stays between 0.15 and 1.16 up to `N = 2048`.

So the true gap behaves like `log N / N`, and `(log N/N)^{1/3}` is an artefact of passing through
the trace norm. The closing remark should say this with the numbers. It currently says only that
the intrinsic part "remains open". Also, the sentence "Minimising the right side ... gives one bit
for N = 2, …, 8" should add that this is the trivial `k = 1` value.

**m5. Treat Alice and Bob symmetrically (Book; optional).** On `Sym^N(A⊗B) = ⊕_λ U_λ^A ⊗ U_λ^B`,
Alice's and Bob's diagrams coincide. So `f^λ ≤ min(d_A,d_B)^N`, and the midpoint factor `log₂ d_A`
can be `log₂ min(d_A,d_B)`. The same holds for `E_F ≤ log₂ min(d_A,d_B)`. Together with `bo-schur`
review m6 (`δ` through the Schmidt rank), the bound becomes symmetric, as entanglement is.

**m6. Two-qubit check: use total spin instead of Matsumoto–Hayashi Appendix C.** The detour
through the sector probability after Eq. (C2), with uniqueness of polynomial coefficients and
continuity at `p = 1/2`, is correct, since I verified the formula independently. It is the least
elementary passage in the node, though. One line does the same job: for qubits, the diagram
`(N−j, j)` is total spin `N/2 − j` with multiplicity `f_j`. The strings of weight `n` span the
`S_z = N/2 − n` eigenspace, and each spin multiplet with `j ≤ min(n, N−n)` contains exactly one
vector of it. Matsumoto–Hayashi say the same thing below their Eq. (2): "in case of spin-½ …
`W_{n,x}` is an eigenspace of the total spin operator". Likewise, "the spin flip" and "the two
nonzero square roots used by Wootters" are undefined. Cite the dictionary's `F(s)` (`in-wootters`)
and the value `h₂(1/5)` instead.

**m7. Opening and terminology.** The opening paragraph gives an `N = 1` example where the yield is
zero. A better smallest example shows a positive yield that falls short of the entropy: a Bell
condensate at `N = 3` has diagrams `(3)` and `(2,1)` with probability ½ each, so it yields 1/6 bit
per pair against 1 bit. That is the gap the limit closes. Second, the node calls `Tr(M_NΓ)` "yield",
"energy" and "cost" in turn. Pick "yield", and say once that it plays the role of the energy in
step 4 of `NORTHSTAR.md`.

**m8. Rule 6 (process).** The numbers in the node are typed from the check script's output. There
is no `runs/bo-formation/`. The script is deterministic, and the numbers reproduce exactly (below).
The orchestrator should decide whether the output goes to `runs/`.

**m9. Remark "Measuring every particle instead".** It is correct. The citations check:
- LNR Eq. (2.7) gives a full trace norm `≤ 4kd/N`, capped at 2 by the triangle inequality, as
  stated just before (2.7).
- LNR Eq. (2.8) at `k = 1` gives the mean `(Nγ + I)/(N + d)`.
- `η_N` is the least weight with `(1−η)ρ̄ ≤ ρ`, because `λ(N+r)/(Nλ+1)` increases in `λ`.

Optional: LNR (2.6) is sharper, `2kd/(N − kd)`.

## The two standards

**Elementary.** The argument itself is elementary and short. Notions used without being defined
on the spot or in `dictionary.tex`:
- the trace norm `‖·‖₁` (used in the argument; m2);
- "spin flip" and "the square roots used by Wootters" (Check; m6);
- "sector probability" (Matsumoto–Hayashi Appendix C) and "Alice's diagonal product state"
  (Check; m6);
- "labelled-particle inequality" (a name for `bo-schur` eq. (bo-schur-operator); give the equation
  number);
- "occupation reversal" (Check; clear from context).

None of these is a gap in the argument: each is either a standard notion or confined to the
Check. Permutation type, `f^λ`, `δ_N^S`, `θ_N`, `Γ_k[μ]`, the Husimi law and `η_N` are all in the
dictionary.

**From the Book.** The statement is right, and it is the natural form of "formation is condensate
physics" in one precise sense: `E_F(ρ)` is the least per-pair permutation yield over *all* `N`-boson
states with one-pair state `ρ`, in the limit. What I would change:

1. **Lead with `E_F(ρ) = sup_N L_N^S(ρ) = lim_N L_N^S(ρ)`.** `bo-schur` eq. (bo-schur-levels)
   makes `N·L_N^S` superadditive, so by Fekete's lemma (one line: write `N = qk + m`) the limit
   exists and equals the supremum. This part needs no rate and no last-particle argument. The node
   then adds only that the supremum reaches `E_F`. It also gives something the node does not
   mention: every `L_N^S` is a lower bound on `E_F` computable by a semidefinite programme of
   dimension `binom(N+r−1, r−1)`. These are lower bounds on formation that converge to it, and a
   reader would want to know this.
2. **Say what the "Hamiltonian" is.** `M_N` is not a few-body operator. For qubit Alice it is a
   function of her total spin `J_A²`, which is a two-body operator. In general it is a function of
   the Casimir operators of the unitary group of `A` acting on Alice's halves, which have body order
   at most `d_A`. One sentence makes the word "energy" honest.
3. **Say the rate is not the truth** (m4). The bound is the natural output of the trace-norm route.
   The numbers point to `Θ(log N/N)`, which is the question for `bo-rate`.

The proof is already about as short as this route allows: superadditivity, last particle, midpoint,
choice of `k`. I see no shorter proof.

## Checked

- **Step ⟨1⟩2.** Iterating `C_{k+l} ⪰ C_k ⊗ I + I ⊗ C_l` gives
  `N·Tr(M_NΓ) ≥ qk·Tr(M_kΓ^{(k)}) + m·Tr(M_mΓ^{(m)})`, with `qk = N − m`. The last term is
  `≥ 0`, which gives `L_N^S ≥ (1 − m/N)Tr(M_kΓ^{(k)})`. The marginals live on `Sym^k V`, so
  compression is harmless.
- **Step ⟨1⟩3.** `bo-lastparticle` eq. (bolp-growing) halved gives
  `½e_k ≤ r(k−1)/(N−1) + √((k−1)θ_N)`, valid for `1 ≤ k ≤ N`, `N ≥ 2`, and mixed `Γ`. Its H1
  (`Γ` on `Sym^N V`, `r = dim V`) matches, and eq. (bolp-mean) gives `μ ∈ M(ρ)` exactly.
  - Midpoint: the difference `X` is supported on `Sym^k V` with `Tr X = 0`, and
    `0 ≤ M_k ≤ log₂ d_A` there, so `|Tr(M_kX)| ≤ (log₂ d_A/2)‖X‖₁`.
  - `bo-schur` Statement 1 at level `k`, integrated against `μ`, gives
    `Tr(M_kΓ_k[μ]) ≥ E_F − δ_k^S`.
- **Step ⟨1⟩4.** `E_F − L ≤ (m/N)E_F + (1 − m/N)(δ + ε log₂ d_A)`, and with `E_F ≤ log₂ d_A`
  this gives (bof-block).
- **Step ⟨1⟩5.**
  - `binom(k+D, D) ≤ (k+1)^D` (an injection into `{0..k}^D`);
  - `t = ((N−1)log₂²N)^{1/3} ∈ [1, N−1]` for `N ≥ 2`, so `k = ⌈t⌉ ∈ [1, N−1]`;
  - `(k−1)/(N−1) < t/(N−1) = u²`, `m/N ≤ u²`, `√((k−1)θ_N) ≤ √(r−1)·u`.
  - The coefficients come out as `D + √(r−1)·log₂ d_A` on `u` and `(r+1)·log₂ d_A` on `u²`, as
    stated.
  - Script `constants.py`: for `r = 1..8`, `d_A = 2..5`, `N = 2..4000`, `k` lies in range and the
    block bound at that `k` is ≤ the rate. The largest ratio is 0.821.
- **Chiribella constant used inside `bo-lastparticle`.** `4(1 − √(D_{M−j}/D_M)) ≤ 2rj/M` for
  `r = 1..8`, `M ≤ 400`, all `j`. The largest ratio is 0.950. By hand: Bernoulli for `r ≥ 3`, and
  `1 − √(1−x) ≤ x` for `r = 2`.
- **Citations, read locally.**
  - LNR Thm. 2.1, Eqs. (2.5)–(2.7), Thm. 2.2, Eq. (2.8): as used.
  - Matsumoto 2007, Eqs. (5), (7), (22), Thms. 5 and 9: as described. (22) gives
    `dim U_{(k−j,j)} = k − 2j + 1`.
  - Matsumoto–Hayashi, Lemma 1, and Appendix C, Eqs. (C1)–(C2): the sector probability matches the
    node's displayed formula for `d = 2`.
  - Wootters, Eqs. (5), (8)–(10): `C(ρ_s) = s`, and `E_F(ρ_s) = h₂(1/5) = 0.72192809`.
- **Author's script.** `bin/light -- .venv/bin/python test/bo-formation/check_bo-formation.py`
  ran in 1.4 s, and every number in the node is reproduced: `L_N^S(ρ_s)` = 0, 0, 0.08128157,
  0.14017740, 0.19938818, 0.24373693, 0.28411188, 0.31628870 for `N = 1..8`; gaps 0.40563939
  (N = 8), 0.14790188, 0.04433675, 0.01297722 (N = 32, 128, 512); bounds 1, 0.92366366 (k = 8),
  0.62166796 (k = 23); constraint error 3.464e-14; primal–dual difference 1.982e-14.
- **Independent script `scratch/review-bo-formation/indep_logical.py`** (3 min 45 s). It imports
  nothing from the author.
  - The diagonal of `M_N` on the logical support was computed two ways: by explicit total-spin
    projectors on 2^N strings for `N ≤ 10`, and by log-gamma arithmetic. The two agree to 1e-12.
  - It maximises the dual over both fields `X` and `Z` (no symmetry assumed) and computes `E_F` from
    Wootters' concurrence of the 4×4 matrix.
  - It reproduces the author's `L_N^S(ρ_s)` to 8 digits at `N = 3, 8, 32, 128, 512`, and the `N = 3`
    closed form 0.0812815729.
  - Stress test: 14 states `(x, z)` on the logical support, including `x = 0.99999`
    (`λ_min = 5·10⁻⁶`), `(0.7071, 0.7071)` (`λ_min = 4.8·10⁻⁶`) and `(0.1, 0.99)`, at
    `N = 128, 256, 512, 1024, 2048`. The dual value is a lower bound on `L`, so `E_F − dual` is an
    upper bound on the gap. Every such upper bound is below both the block bound and the rate. The
    largest ratio to the block bound is 0.069. The gap at `N = 2048` stays ≤ 0.0059 as `λ_min → 0`,
    confirming the uniformity numerically.
- **Random supports, `scratch/review-bo-formation/random_support.py`** (20 s, seed 7). Twelve
  random two-dimensional `V` in `C²⊗C²` with random `ρ` on `V`, `N = 2..6`, `M_N` built from
  explicit tensors:
  - `0 ≤ M_N ≤ 1` held in every case.
  - No dual lower bound on `L_N^S` exceeded `E_F`; the largest value of (dual − `E_F`) was −0.051.
  - The bound itself is trivially true at these `N` (the `k = 1` remark above).
- **Thresholds.** The block bound is below 1 bit from `N = 96`, below `E_F(ρ_s)` from `N = 300`.
  The rate is below 1 bit from `N = 1001`, below `E_F(ρ_s)` from `N = 2736`.

# Check of the standards revision

Reviewer: GPT-6.2 Astra

Verdict: **FIX NEEDED**

Compared the accepted node at `e44d103` with `9eede86`. The limit, block estimate and uniform rate are sound. The required fixes are local to the examples and their interpretation.

## Blockers

None in the theorem or either proof.

## Major issues

1. **Measuring spin alone leaves two ebits in either branch** (lines 4–12). Three Bell pairs are maximally entangled in local dimension 8. Each of Alice's two spin projectors has rank 4. Conditional on either result, Alice's reduced state is the projector divided by 4, with entropy 2. Thus “left with one ebit ... and none” omits a physical operation. After the parties discard their spin factors, their permutation factors have Schmidt ranks 2 and 1, respectively. Their expected retained yield is indeed $1/6$ ebit per pair. State the discard in the opening. The later explanation at lines 44–49 has it. Also restore the accepted operational scope there. Matsumoto (2007), Eqs. (5), (7), applies the extraction to **any** input supported on the pair-symmetric subspace, including mixed states. The revision explicitly explains it only for condensates.
2. **The displayed mixed-state minimum needs a lower bound for all feasible states** (lines 18–30). The proposed vector attains the displayed value. Its feasibility and the floating-point field calculation at $s=4/5$ do not prove optimality for every $0<s<1$. The symbolic script checks the candidate's algebra. An elementary repair works for the full interval. Put $q=Γ_{11}+Γ_{22}$ in the occupation basis indexed from 0. The cost is $2q/9$. Positivity gives $|Γ_{ij}|≤\sqrt{Γ_{ii}Γ_{jj}}$. Apply Cauchy–Schwarz to the two outer links and the arithmetic–geometric mean inequality to the middle link of the tridiagonal $X$ observable. Every feasible state satisfies $3s≤2\sqrt{3q(1-q)}+2q$. The right side increases from 0 to 3 on $0≤q≤3/4$. The positive reversal-symmetric vector attains equality there with $q=2b$. Hence its smaller root gives the minimum, also at the endpoints by direct substitution. This supplies the missing argument without a numerical certification claim. Specify nonnegative *amplitudes* when using the square roots of the weights.
3. **The block threshold is a first crossing** (lines 310–313). For $s=4/5$, the minimum block bound is 0.72063936 at $N=300$, but 0.72329211 at $N=301$, above $E_F=0.72192809$. The remainder $N\bmod k$ prevents monotonicity of the optimised bound. Say “first falls below at 300.” If an eventual threshold is wanted, it is 315. Direct enumeration gives the last exception at 314. For $N≥500$, taking $k=19$ and replacing the remainder by 18 gives a decreasing upper bound already below 0.655 at 500. The uniform-rate threshold 2736 is correct.

## Minor issues and nits

- In the block display at line 115 omit the remainder term when $m=0$, since $M_0$ is undefined. The preceding sentence already stipulates this convention. In the Husimi sketch define the least weight by positivity of the numerator, so the maximally mixed case $η_N=0$ never divides by zero.
- All three equation labels survive. The block and limit remain in Statement 1. The rate now has its own corollary (second statement). Update the rate pointers in `nodes/sh-rates.tex:3` and line 303, and `nodes/bo-rate.tex:350`, to include `bof-rate`. The limit and block pointers in `bo-limits`, the equation references in `bo-locc` and `co-interval`, and the convergence use in `sh-reference` still refer to the claims used.

## The two standards

The block proof now identifies its three losses and proves the limit independently of a rate. The operational definition is easier to follow once the first Bell example states the discard. The logical basis, sector dimensions, semidefinite programme and field lower bound are explained. The dictionary supplies the remaining concepts used in the theorem. The revision grew from 248 to 333 lines. Keep the two examples and the two-line limit argument. The duplicate finite upper bound in Statement 1 and the empty dictionary proposal can go. The requested revision note can precede “Is this the natural form?”. The alternative estimate is explicitly a sketch, and the proposed true rate is explicitly numerical.

## Checked

- **Hypotheses and scope.** Positive local dimensions, support rank, whole-pair symmetry, prescribed marginal, and the ranges $N≥1$ and $1≤k<N$ are preserved. For each condensate the commuting local type measurements have zero weight on mismatched outcomes (Matsumoto–Hayashi, Lemma 1, and `bo-schur` for unequal dimensions). Their projectors therefore agree as vectors on each condensate. Vanishing of the homogeneous occupation polynomial proves spanning. The projectors agree on the entire bosonic space, hence so do the compressed yield observables. The two reductions of a pure orbital have the same nonzero spectrum. Relabelling lets **both** $δ_k^S$ and $d_A^2-1$ use the smaller dimension, as well as the logarithmic factors. This sharpens the explicit convention while covering the original inputs.
- **Proof.** The nonempty compact feasible set has a minimiser. On the symmetric subspace $0≤M_k≤(\log_2d_A)I$. Iteration of `bo-schur-operator` on labelled slots, then taking the expectation and dropping the nonnegative remainder, retains the fraction $1-m/N$. Centring costs at most half the trace norm times $\log_2d_A$. Integrating the one-condensate deficit against the exact-mean law costs at most $δ_k^S$. At fixed $k$, both the rounding cost and $m/N$ vanish. Sending $k$ to infinity now gives the lower limit, and the finite upper bound gives both the upper limit and the supremum. This uses the operator inequality and neither Fekete's lemma nor superadditivity of the levels.
- **Rate and sketch.** With $t=((N-1)\log_2^2 N)^{1/3}$ and $k=\lceil t\rceil$, we have $1≤k≤N-1$, $\log_2(k+1)/k≤u$, and $(k-1)/(N-1)≤u^2$. The coefficients are exactly $d_A^2-1+\sqrt{r-1}\log_2 d_A$ and $(r+1)\log_2 d_A$, also when $N=2$ or a dimension is one. Lewin–Nam–Rougerie (2.5), (2.7), (2.8) give the full-norm error and shifted mean in the sketch. Positivity on the least-eigenvalue mode gives $η_N=(1-rλ_{\min})/(1+Nλ_{\min})$. Mixing increases the half-norm error by at most $η_N$. At fixed state $k$ of order $\sqrt{N\log N}$ gives the stated exponent.
- **Numerics and sources.** Ran both Python scripts in `test/bo-formation/` under `bin/light`. The reported levels at $N=1$ through 8 were 0, 0, 0.08128157, 0.14017740, 0.19938818, 0.24373693, 0.28411188, 0.31628870. At $N=32,128,512$ the gaps were 0.14790188, 0.04433675, 0.01297722. The largest marginal and duality discrepancies were $3.464\times10^{-14}$ and $1.982\times10^{-14}$. The occupation multiplicity follows by counting one fixed weight in each admissible spin multiplet. The local Matsumoto (2007) Eq. (22) gives its spin-space dimension, and Thms. 5 and 9 concern a specified sequence. Wootters (5), (8)–(10) give $E_F=h_2(1/5)$ here.
- My independent `scratch/review-bo-formation-standards-check/independent.py` projects the three-Bell-pair state onto both spin sectors and builds higher-$N$ multiplicities by adding spins one at a time. It gives Bell yields 0.50140331, 0.93776987, 0.99415840 at $N=8,128,2048$. The two minimised bounds at 512 are 0.52027359 (Husimi, $k=30$) and 0.62166796 (last particle, $k=23$). At 2048 they are 0.28652459 and 0.39436867, and at 32768 they are 0.08533453 and 0.15680538. Independent field checks at 77 interior $s$ values agreed with the proposed $N=3$ expression to $10^{-12}$. Rerunning the previous review's fourteen-state sweep gave the quoted scaled dual-gap range 0.152–1.160 across 70 cases. Those are numerical upper bounds on the gaps.

## Orchestrator's action on the check (wave 2, 12:00Z)

Astra's three major items were local and came with their repairs; the orchestrator applied them and
verified: (1) the opening now says that each spin branch still holds two ebits and that the yield is
what remains after the spin factors are discarded; the operational scope (Matsumoto 2007, Eqs. (5), (7):
any state on Sym^N V, mixed or not) is restored; (2) the N = 3 formula now has Astra's optimality proof
(positivity, Cauchy–Schwarz, g(q) = 2√(3q(1−q)) + 2q increasing on [0, 3/4]), checked by
`test/bo-formation/check_n3_bound.py` under `bin/light`; (3) "first falls below at N = 300; above again
at 301; below from 315". The node compiles with its dependencies without warnings. It stays
**accepted** in its revised form. Not applied: the m = 0 convention in the block display, the Husimi
least-weight definition, removing the duplicate finite upper bound (left for a later Book pass).
