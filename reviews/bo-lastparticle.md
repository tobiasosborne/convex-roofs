# Review of bo-lastparticle — round 1
Reviewer: Claude Opus 5.5 (Anthropic)
Verdict: ACCEPT

Node `nodes/bo-lastparticle.tex` (working copy of 2026-12-08), check script
`test/bo-lastparticle/check_bo_lastparticle.py`; author GPT-6.2 Astra. Vital. I judged the node
before reading anything in `session/` or `plan/drafts/` (I read neither).

Summary. Every statement in the node is true as stated and is proved by the proof given. The two
exact identities (mean `Γ^(1)`, `E dist² = θ_N`) hold for every input and every measurable choice
of pure decomposition. The fixed-`k` bound is right, with the constants stated. The growing-`k` bound
in the author's sharper form `2r(k−1)/(N−1) + 2√((k−1)θ_N)` is right for every `1 ≤ k ≤ N`,
including `k = N`; it implies the plan's `2rk/(N−1) + 2√(kθ_N)`. I checked the application of
Chiribella's Thm. 3 line by line, re-derived his proof of Eq. (13), and found the hypotheses (full
trace norm, arbitrary ancilla, normalisation `d_+^{(M)} = D_M`, invariant measure `ν`, input on the
symmetric subspace) to match the node's use. The energy consequence is right, with the factor
`min_c ‖K_k − cI‖_op` (half the spectral spread of `K_k`) and no `λ_min`. No numerical test I ran,
random or adversarial, came near either bound. The issues below are presentation, one missing
displayed identity at the crux, and the closing remark, which should say what the numerics show:
the true error looks like order `k/N`, smaller than both bounds.

## Blockers
None.

## Major issues
None.

## Minor issues and nits
1. **The crux deserves a display (⟨1⟩3 ⟨2⟩1).** The step that applies Chiribella's channel bound
   with the last particle as the untouched auxiliary system identifies the joint output with `J_1`
   "by conditioning on `z`, since the auxiliary system still carries its conditional state". This is
   the one place where the whole node meets the cited theorem; write the line out:
   `(id_V ⊗ U_{M,j})(Γ) = ∫ D_M Tr_M[Γ (I_V ⊗ P_z^{⊗M})] ⊗ P_z^{⊗j} dν(z) = ∫ S(z) ⊗ P_z^{⊗j} dν(z) = E[P_w ⊗ P_z^{⊗j}]`,
   using `Tr_M[|Ψ_a⟩⟨Ψ_a| (I_V ⊗ |z;M⟩⟨z;M|)] = |v_a(z)⟩⟨v_a(z)|`, and
   `(id_V ⊗ T_{M,j})(Γ) = Γ^{(j+1)}` by permutation symmetry. Then the phrase "joint measurement rule"
   in ⟨1⟩2 ⟨2⟩1 (never defined; the reader may think of projective measurements only) is no longer
   needed for the proof and can stay as motivation.
2. **Chiribella's notation, once.** Say in ⟨1⟩3 ⟨2⟩1 that Chiribella's `d`, `d_+^{(M)}`, `dϕ`,
   `P_ϕ^{(M)}`, `UMeasPrep_{M,k}`, `Tr_{M−k}` are `r`, `D_M`, `ν`, `D_M P_ϕ^{⊗M}`, `U_{M,j}`, `T_{M,j}`,
   that his trace norm is the full `Tr|A|` (not halved), and that his channel acts on operators on
   `Sym^M V` (which is where both uses put it: `Γ` on `V ⊗ Sym^M V`, and `Γ^{(M)}` on `Sym^M V`).
   Also: the second inequality in Eq. (13) needs `j ≤ M` and `r ≥ 2` (Bernoulli with exponent
   `r/2 ≥ 1`); at `r = 1` the left side is zero. Both are satisfied in the node. (In the arXiv text
   the proof of Thm. 3 is headed "Proof of Theorem 2"; a reader looking it up should be warned.)
3. **Order of definitions.** The diamond norm is used in Eq. (bolp-channel) and defined in the next
   sentence; put the definition first. The definition given ("supremum of the full trace norm of the
   difference of the two joint outputs over all unit input vectors with an arbitrary untouched
   auxiliary system") is correct and matches Chiribella Eq. (9).
4. **What is cited from `bo-lift`.** The energy proof cites "the constrained-search statement of
   `bo-lift`" for both `L_N^pol ≤ R_f` (in that statement) and `L_N^pol = Tr(K_k Γ^{(k)})` (which is
   `bo-lift`'s proof step ⟨1⟩1, not its statement). Cite the step, or derive the identity in one line
   from the dictionary's `H_N`. The header calls `fd-fock` "(draft)"; it is accepted. The node uses
   from `fd-fock` only the symbol `s_k`, which is in the dictionary.
5. **Standard complex Gaussian (⟨1⟩1).** The density `e^{−t}` of `|g_i|²` fixes `E|g_i|² = 1`; say
   so, since "standard" is used both ways in the literature and the dictionary does not fix it.
6. **The check script does not test what is new.** The growing bound is claimed through `k = N`,
   but the script tests `k ≤ 3` and `k = √N`, and `k = N` only at `N = 2`. Extend it to all
   `2 ≤ k ≤ N` for `N ≤ 8` (cheap; my sweep below does it). Also report the ratio to the sharper
   intermediate form `a_{k−1} + 2√((k−1)θ_N)` that the proof actually gives.
7. **Numbers typed into the node.** The figures in "Numerical check" are copied from the script's
   output, not from `runs/` (rule 6). They reproduce exactly (below); either point to the script
   output as their source or move them to `runs/bo-lastparticle/`.
8. **Remark on prior results.** Correct as far as it goes (I checked LNR Eq. (2.8) at `k = 1`:
   mean `(NΓ^{(1)} + I)/(N + r)`, so the pre-image `((N + r)ρ − I)/N` is positive iff
   `(N + r)λ_min ≥ 1`). Add the price paid: LNR Thm. 2.1 and Chiribella Eq. (13) are linear in `k`
   (`2kd/(N − kd)`, `2kr/M`), while the bounds here are `k²/N` or `√(k/N)`; the exact mean is what is
   bought. LNR also note that (2.8) was first derived by Chiribella. State plainly whether the
   last-particle rounding itself is claimed new (rule 7); I know of no source for it, but did not
   search beyond `refs/`.
9. **"Is this the natural form?"** The remark is thin. It should say what the numbers say: on every
   state I tried, `e_k` is of order `k/N` (e.g. middle Dicke states: `N e_k / k ≈ 1` for all `k`
   tested up to `k = N/2`; adversarial pure qubit states at `k = 2`: `N e_2 ≈ 2`). Neither bound has
   that shape: the fixed bound is `O(k²/N)`, the growing bound `O(√(k/N))`. Whether last-particle
   rounding obeys `e_k ≤ C r k/N` is the natural open question, and would make one statement out of
   two. A smaller improvement now: state the bound as one minimum,
   `e_k ≤ min{2, a_{k−1} + 2√((k−1)θ_N), k a_{k−1} + (k−1) a_k + 2k(k−1)θ_N}` with
   `a_j = 4(1 − √(D_{M−j}/D_M)) ≤ 2rj/M`, and give the simplified forms as corollaries.
10. **Nits.** In the statement, "draw a ray `w` from a pure-state decomposition" should say "any
    measurable" there (the proof says it; the bounds hold for each choice, `μ` depends on it). In
    ⟨1⟩4 ⟨2⟩1 "for `k ≤ M`" duplicates the statement's `k < N`. In the energy statement, "either
    right side ... in its stated range" — say that at `k = N` only the growing bound is available.

## The two standards
**Elementary.** Close to the model. Notions beyond the reader's background, and where they are
handled: diamond norm — defined in words on the spot (after its first use, issue 3); measure-and-
prepare operation — described on the spot; Taylor remainder for a tensor power — explained on the
spot (product rule, `∫(1−t)F''`, trace norm multiplicative on tensor products); measurement with a
density / conditional state — the explicit formula for `S(z)` and the dictionary's "Measurement"
entry suffice, but "joint measurement rule" is used as if known (issue 1); measurable choice —
Borel sets are in the dictionary. Undefined and needed: none once issue 1 is fixed. No jargon that
blocks a reader.

**From the Book.** The construction is the right one, and the opening two-qubit example is exactly
the smallest case that shows it. The proofs are short and each step is forced: an exact identity
from the resolution of the identity, one application of the measure-and-prepare bound with the last
particle as ancilla, then either a crude coupling (`√`) or a second-order expansion (`k²`). What I
would change: (a) one combined statement as in issue 9; (b) lead with the exact identities, which
are the real content, and present the two bounds as two ways of turning `E dist² = θ_N` into a
marginal error; (c) the closing remark should name the conjectured `O(rk/N)` form and the evidence.

## Checked
- **Chiribella 2010** (`refs/chiribella-2010-estimation-cloning-1010.1875/paper.txt`): Eq. (1)
  `d_+^{(M)} = binom(d+M−1, M)` (= `D_M`), `dϕ` the normalised invariant measure (= `ν`); Eq. (3)
  resolution of the identity on the symmetric subspace; Eq. (4) the channel; Eq. (9) the diamond
  norm, sup over ancilla and unit vectors in `H_A ⊗ (H^{⊗M})_+`, full trace norm; Thm. 3, Eq. (13).
  I re-derived the proof of the first inequality in (13) (`C = (1 − √(D_{M−k}/D_M)) ρ^{(Ak)} ≥ 0`,
  `Tr D = 2 Tr C`, `‖ρ − ρ̃‖_1 ≤ 4 Tr C`) and the second (`D_{M−k}/D_M = Π_i (1 − k/(M+i)) ≥ (1−k/M)^{d−1}`).
  The node's two uses (ancilla `V`, `j = k−1 ≤ M`; and `Γ^{(M)}` on `Sym^M V`, `j = k ≤ M`) are inside
  the theorem.
- **Every step by hand**: ⟨1⟩1 (diagonal entry `1/D_m` via Gaussian moments); ⟨1⟩2 (the mean via
  (eq. resolution) at `m = M`; `Tr(P_z S(z)) = D_M ⟨z;N|Γ|z;N⟩`, `D_{N−1}/D_N = N/(N+r−1)`);
  ⟨1⟩3 (`‖P^{⊗j} − Q^{⊗j}‖_1 = 2√(1 − s^j) ≤ 2√(j(1−s))`, Jensen); ⟨1⟩4 (`E[F(0)+F'(0)] = Σ J_i − (k−1)A`,
  `k(k−1)` ordered pairs, `‖P−Q‖_1² = 4(1−s)`, weight `1/2`; total `4rk(k−1)/M + 2k(k−1)θ_N`); the
  energy statement (Hölder with trace-zero `X`; `min_c ‖K − cI‖ = (λ_max − λ_min)/2`). The opening
  example (`w = (b̄, ā)`, uniform; two-copy lift `I/3`, distance `4/3`). LNR Eq. (2.8) at `k = 1`.
- **Author's script**: `bin/light -- .venv/bin/python test/bo-lastparticle/check_bo_lastparticle.py`
  (2 s) reproduces every number in the node: 35 states, 60 comparisons, mean error `3.270e-14`,
  squared-distance error `1.477e-14`, refinement `1.635e-10`, worst ratios `0.60050596` (fixed),
  `0.16211232` (plan's growing), `0.25866359` (author's growing, at `N = k = 2`); `N = 64, k = 8`:
  `0.12342780` vs `1.10077457`.
- **Independent implementation** (`scratch/review-bo-lastparticle/lp.py`; shares no code with the
  author's): splitting `Sym^N V → V ⊗ Sym^{N−1} V` built from labelled tensors (checked against
  `√(α_i/N)`), marginals by partial trace of labelled tensors, Gauss–Legendre in populations ×
  uniform phases, arbitrary (non-orthogonal) decompositions `Γ = Σ t_a |Ψ_a⟩⟨Ψ_a|`.
- **Sweep** (`sweep.py`, seed 20261209, output `sweep.out`, 22 min): about 190 states; `r = 2`,
  `N = 2…10` (3 random pure, 2 random rank-3 mixtures with non-orthogonal decompositions, every
  occupation vector, the cat state, a superposition of middle occupations, the maximally mixed
  state) and `r = 3`, `N = 2…6` (random pure and mixed, occupation vectors with all entries ≥ 1,
  cat). Every `k` from 2 to `N`. Largest error in total mass, in the mean `Γ^(1)` (trace norm), in
  `E dist² − θ_N` and in `e_1`: `3.6e-14`. No bound violated. Worst ratios: fixed bound `0.663`
  (`r = 2`; at the cap 2) and `0.779` (`r = 3`, `|2,2,2⟩`, `N = 6`, `k = 5`, at the cap); growing
  bound (author's form) `0.286` (`r = 2`, `N = k = 10`) and `0.243` (`r = 3`); sharper intermediate
  form `a_{k−1} + 2√((k−1)θ_N)`: `0.573` (`N = k = 2`). Quadrature refinement for `r = 3`
  (`nq = 16, 22, 30`): `|2,2,2⟩`, `N = 6`, `k = 5`: `e = 1.5573415`, stable to `3e-8`; random pure
  `N = 5`: `k = 3, 5` stable to `3e-7`.
- **Adversarial search** (`adversary.py`, output `adversary.out`): Nelder–Mead, 3 restarts, on
  pure states and rank-2 mixtures with free decompositions, qubit, `N = 3…10`, `k ∈ {2, 3, N−1, N}`,
  maximising distance/bound; maxima re-evaluated on a fine grid (agree to 4 digits). Worst:
  fixed `0.747` (`N = 10`, `k = 9`, where the bound is its cap 2), growing `0.302` (`N = k = 10`).
  `adversary_large.py` (Powell, 5 starts, pure qubit states, where the fixed bound is below 2):
  `N = 12, k = 2`: `e = 0.168` vs fixed `1.762` (ratio `0.095`), growing `0.918`; `N = 16, k = 2`:
  `e = 0.126` vs fixed `1.302` (`0.096`), growing `0.752`; `N = 12, 16`, `k = 3`: ratios ≤ `0.17`.
  (Stopped by me at `N = 16`; the `N = 20` cases did not run.)
- **Shape of the true error** (`scaling.py`, `scaling.out`; stopped by me after `N = 8`): middle
  Dicke `N = 8`: `N e_k / k = 1.016, 1.016, 0.845` for `k = 2, 3, 4`; the author's `N = 64` values
  give `N e_k/k = 1.000, 1.000, 0.987` for `k = 2, 3, 8`; adversarial maxima at `N = 12, 16` give
  `N e_k / k ≈ 1.0` for `k = 2, 3`. Hence issue 9.
- **Energy statement**: checked against the `bo-gap` example by hand (`K_2 = Z⊗Z` on `Sym²`,
  eigenvalues `1, 1, −1`, factor 1; gap `1/(N−1)` against `4/(N+1) + 16/(N−1)`). No SDP was run; the
  statement follows from the marginal bound by Hölder, which I checked.
- Commands (repo root): `bin/light -- .venv/bin/python scratch/review-bo-lastparticle/{lp,sweep,adversary,adversary_large,scaling}.py`.

# Check of the standards revision

Reviewer: GPT-6.2 Astra

Verdict: **ACCEPT**

Compared the accepted text at `e44d103` with the revision at `9eede86`. The latter was snapshotted during this review. All six equation labels survive. The new corollary follows from the accepted estimates and the proof covers the original class of conditional decompositions.

## Blockers

None.

## Major issues

None.

## Minor issues and nits

- **Repair the downstream pointers.** In `nodes/bo-toeplitz.tex:7` and line 195 the old construction in first proof step ⟨2⟩1 is now in “Other decompositions.” At lines 7, 269 and 274 the polynomial-energy statement, formerly Statement 2, is now the third statement. Its midpoint argument is still step ⟨1⟩2 and its estimate is `bolp-energy`. The trace-norm bound `bolp-fixed` belongs to Statement 1. Cite the title or equation. The resolution used at line 130 still has the same step. The references in `bo-formation`, `bo-limits`, `bo-rate` and `sh-reference` still give the results used. The energy title and one-parameter bounds used by `sh-series` both exist.
- At lines 16–17 and 318 call $4/3$ the **full trace norm** of the difference. The usual trace distance is $2/3$. “Right here by symmetry” at line 20 means that the one-particle mean is correct. Similarly, the measured ray *can* have the wrong mean at line 325. Its imported comparison applies through $j=M$.
- Define the ray at $v=0$ arbitrarily and use the conditional probabilities only at $p>0$. Outcomes with zero density have zero sampling weight. At line 86 take bounded measurable $G$, which covers all uses. In the inherited comparison with Lewin–Nam–Rougerie at line 280, their Eq. (2.6) uses $2kd/(N-kd)$ for $N>2kd$ and 2 otherwise. Their Eq. (2.7), $4kd/N$, gives a linear-in-$k$ comparison throughout.

## The two standards

The pure-state presentation, explicit two-qubit contraction and worked channel example address the standards reader's main requests. The dictionary supplies the notions required in the proof. A plain-language gloss for SWAP (“exchange the two factors”) would help in the example. Keeping the Gaussian resolution proof is reasonable. The file grew from 270 to 367 lines. The extra examples earn their space, but the numerical inventory and the recap of both bounds could be shortened. Placing the revision note before “Is this the natural form?” would leave the mathematical discussion last.

## Checked

- **Construction and hypotheses.** The state assumption moved from H1 into Statement 1. Finite dimension, unit trace, symmetric support, $N\ge2$, the two ranges of $k$, and every energy hypothesis survive. For a fixed decomposition the joint measure of $(a,z)$ in either construction is $t_aD_M\|v_a(z)\|^2d\nu(z)$, and $w=[v_a(z)]$ there. Thus they give the same joint law, including their correlation. A different conditional decomposition can change the law. Its full accepted guarantee now lives in “Other decompositions.” The conditional mean fixes each $J_i$ and the overlap average, which is all the two remainder estimates require.
- **Proof and constants.** Independent coordinate phases kill off-diagonals of the condensate integral. Gaussian radial independence gives diagonal moment $\alpha!/(m!D_m)$. Applying the resolution at $M,N$ gives the correct marginal and overlap $D_M/D_N=N/(N+r-1)$. Compared the auxiliary-system use with Chiribella's local Eqs. (9), (13), including the full norm, and checked the separate $r=1,j=0$ cases. The channel error is $a_{k-1}$ for the retained particle and $a_k$ for the fully prepared marginal when $k<N$. The pure-tensor norm and Jensen give $2\sqrt{(k-1)\theta_N}$. The second derivative has $k(k-1)$ terms and integrated weight $1/2$, giving $2k(k-1)\theta_N$. Adding the linear terms gives $ka_{k-1}+(k-1)a_k$. For a mixture, the defect matrix is the weighted sum of pure defects and every pure defect obeys the same bound. The mean is linear and $e_1=0$.
- The new $x$-corollary follows from $r/(N-1)-\theta_N=(r^2+N-1)/((N-1)(N+r-1))>0$. This gives $2x+2\sqrt{x}$ through $k=N$, and $2kx+4kx=6kx$ through $k=N-1$. The previously displayed weaker growing estimate remains an immediate consequence. In the energy bound, half the spectral spread equals the old minimum over scalar shifts. Compactness, the condensate upper trial, the equal expectations of the Hamiltonian's terms, and centring on the symmetric subspace give the same uniform fixed-degree result as before.
- **Examples.** For the symmetric Bell input the reflected Bloch vector has uniform height on $[-1,1]$, hence mean squared height $1/3$. The two-copy lift is the symmetric identity divided by 3. For $|00\rangle$, measuring both instead gives diagonal $(3/4,1/4)$. In the one-qubit channel test the prepared output minus the unchanged Bell projector is $I/6-2\Phi/3$, with full norm $1<4(1-1/\sqrt2)=1.171573\ldots$. The local Lewin–Nam–Rougerie Eqs. (2.5)–(2.8) give the stated shifted mean.
- **Runs.** Ran `check_bo_lastparticle.py` and `check_examples.py` in `test/bo-lastparticle/` with `bin/light -- .venv/bin/python`. The 35 inputs and 60 interior comparisons reproduced the quoted errors $3.270\times10^{-14},1.477\times10^{-14},1.635\times10^{-10}$, the three ratios $0.60050596,0.16211232,0.25866359$, and $0.12342780$ against $1.10077457$. The symbolic example and rational grid passed. My separate `scratch/review-bo-lastparticle-standards-check/independent.py` contracted labelled tensors of random mixed qubit inputs for every $k\le N=2,3,4,5$ (seed 413). For the five balanced Dicke sizes it compared exact hypergeometric and beta-binomial probabilities. It reproduced every reported scaled error, including the maximum at $k=N-1$ for each size, from 1.353313 to 1.814505. The previous adversarial outputs give $Ne_2$ near 2. The separate `check_sharp_k.py` in the same test directory also ran under `bin/light`, with its CSV redirected to the permitted scratch directory (1,572 comparisons). The wave-3 theorem is outside this verdict.

## Orchestrator's action on the check (wave 2, 12:00Z)

ACCEPT. Applied the wording nits: 4/3 is the full trace norm of the difference (trace distance 2/3);
Husimi rounding "gives the right one-particle mean here, by symmetry". The downstream pointers are
listed in `waves/wave-02-tasks/citation-updates.md`.
