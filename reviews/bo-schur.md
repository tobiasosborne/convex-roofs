# Review of bo-schur — round 1
Reviewer: Claude Opus 5.5 (Anthropic); author GPT-6.2 Astra (OpenAI)
Verdict: ACCEPT

Every statement in the node is true as stated, and the proof given proves it. The constants are
right. The bosonic passage, where the fixed-group yields leave the bosonic subspace, is handled
correctly. I tried to break all three items on two qubits, qubit–qutrit, qutrit–qubit and
qutrit–qutrit, and on proper subspaces `V`, and could not. The fixes below are minor. Two of them
should still be made before the node is used by `bo-formation`: m2 removes a dependence on a draft
node, and m6 gives a sharper constant for free.

## Blockers
None.

## Major issues
None.

## Minor issues and nits

**m1. Statement 1 does not name `V`** (H1 and eq. `bo-schur-symbol`). `M_N` is defined as a
compression to `Sym^N V`, but H1 defines no `V` (H2 does). Fix: say that for any `V` containing `z`
the value is `⟨z;N|C_N|z;N⟩/N = N^{-1} Σ_λ log₂f^λ Tr(Π_λ^A σ^{⊗N})`, which is what the proof
computes.

**m2. The upper bound `L_N^S ≤ E_F` does not need attainment** (step ⟨1⟩4 of the second proof).
For every law `μ` with mean `ρ`, `Γ_N[μ]` is feasible and `Tr(M_NΓ_N[μ]) ≤ ∫S(ZZ†)dμ` by
statement 1. Taking the infimum gives `L_N^S ≤ E_F`. An eigendecomposition of `ρ` gives a
nonempty feasible set. The citation of `rf-duality` (a draft) for an optimal ensemble can then go.
This matters for the graph: as written, `bo-schur` cannot be accepted before `rf-duality` is
(`dag.md`, head). The node uses no more from `rf-duality` than it states: a finite optimal
ensemble for a continuous cost, H1 with `V = supp ρ`. So this is a simplification, not a defect.

**m3. The representation fact is stated more strongly than it is used, and the citation covers
it only in part.** Matsumoto–Hayashi Eqs. (1)–(2) (local copy, Sec. III A) state the decomposition
for `SU(d)` with equal local dimensions and cite their ref. [20]. They say that `U_n, V_n` are
irreducible and "uniquely correspond" to the Young index. They do not explicitly say that the
permutation actions for different indices are inequivalent, and step ⟨1⟩1 needs exactly that.
No proof in the node uses the unitary group, the irreducibility of `U_λ^A`, or "at most `d_A`
rows". What is used is only this: `A^{⊗N}` splits orthogonally into blocks `U_λ^A ⊗ [λ]` in which
permutations act on `[λ]` alone, irreducibly, and inequivalently for different `λ`. This is
elementary and could be proved on the spot in four lines. The orthogonal complement of an
invariant subspace is invariant, so the space splits into irreducible pieces; group the pieces by
equivalence class. Young diagrams are then only names for the classes, and are needed only to
compute `f^λ`. Either prove this, or say precisely which facts are taken from Schur–Weyl duality.
Step ⟨1⟩1 of the first proof is Schur's lemma; it can be named in passing.

**m4. No example with a nonzero yield.** The `N = 2` example has every `f^λ = 1`, so the reader
never sees a positive yield. Add two qubits at `N = 3`: `(C²)^{⊗3} = 4·[(3)] ⊕ 2·[(2,1)]`, with
`8 = 4·1 + 2·2`. On a Bell condensate each diagram has probability 1/2, so the mean yield is
half an ebit (the node's own Check uses this case). The Check also uses `f = 5, 9` at `N = 6`
without giving the rule. Quote `f^{(N−j,j)} = binom(N,j) − binom(N,j−1)` (dictionary, two-qubit
model) or the hook formula.

**m5. Support of the marginals** (last sentence of step ⟨1⟩3, second proof). "Symmetrising just
those slots already fixes every vector" shows the symmetry. Add that every slot already lies in
`V`, so the marginal lives on `Sym^k V` and not only on `Sym^k(A⊗B)`. Also say once that the
partial trace over the *first* `k` pairs equals the dictionary's `Γ^{(l)}` by symmetry.

**m6. The constant can be the Schmidt rank instead of `d_A`** (statement 1; Book). The state
`σ^{⊗N}` lives on `(supp σ)^{⊗N}`. Its permutation-type decomposition is the restriction of the
one on `A^{⊗N}`, so the same proof gives `0 ≤ S(σ) − ⟨M_N⟩ ≤ N^{-1} log₂ Σ_λ dim U_λ^{(s)}`, where
`s` is the Schmidt rank of `z` (at most `min(d_A, d_B)`). The bound is then symmetric in Alice and
Bob, as entanglement is. Checked: `d_A = 3, d_B = 2`, `N ≤ 5`, 200 random orbitals all within
`δ_N` computed for `d = 2`, with largest ratio 0.995 (`check_rank.py`). At `N = 5` this is 0.717
instead of 1.222.

**m7. Optional remark on the binomial.** `Σ_λ dim U_λ` grows like `N^{d(d+1)/2−1}`, not
`N^{d²−1}`. It equals the number of solutions of `Σa_i + 2Σ_{i<j}b_{ij} = N`, a classical identity
of Littlewood that I verified for `d = 2, N ≤ 8` and `d = 3, N ≤ 6`. So
`Σ_λ dim U_λ ≤ binom(N + d(d+1)/2, N)`. For `d = 2` the two exponents agree. For `d ≥ 3` the
node's bound loses a factor `2(d+1)/(d+2)` in the leading `log N / N` coefficient. This needs no
change: the counting proof in step ⟨1⟩3 is elementary and fine. A one-line remark would help
`bo-rate`.

**m8. Jargon.** "Intertwines" (paragraph on unequal local dimensions) is undefined; say "commutes
with". "Copy coordinates", "copy vector" and "spectators" are informal but readable after "the
dimension of `U_λ^A` counts its copies". Leave them or gloss them once.

**m9. Prior-work remark.** The citation of Eq. (3) is right: the coefficient is
`(d²+2d)/(2n)` on `log(n+d)`, for equal local dimensions and a specified Young index. The paper's
`log` has no stated base; the node writes `log₂`, which is harmless because both sides use the
same base. Lemma 1 is cited for the structure only, as the brief asked. The yield bound is proved
here, not taken from the paper. The identity in eq. `bo-schur-deficit` is standard in the
universal-concentration literature. The node does not claim it is new, and should not.

## The two standards

**Elementary.** Defined on the spot: irreducible action, Young diagram (as a label), `f^λ`, the
block decomposition, compression, `⪰`. Named but not explained: Schur–Weyl duality (see m3; the
proofs do not need it). Undefined: "intertwines" (m8). Implicit: Schur's lemma, proved on the spot
without its name. The `N = 2` example is given, but it shows no yield (m4). No notion that the
argument needs is left undefined, so there is no major issue here.

**From the Book.** The statements are the natural ones, and the proofs are short and clean. I
would change four things:
1. Promote the exact identity `N S(σ) − ⟨C_N⟩ = H(p) + Σ_λ p_λ S(τ_λ)` from the proof into
   statement 1. It is the content, and the bound is a corollary: the missing bits are the
   uncertainty of the type plus the entropy left in Alice's `U` factor.
2. Use the Schmidt rank instead of `d_A` (m6).
3. Drop the attainment (m2).
4. Replace "Schur–Weyl duality" by the elementary decomposition into permutation types (m3).

The node already ends with "Is this the natural form?".

## Checked

- **Reading.** Read `_reviewer-common.md`, `REVIEWER.md`, `CLAUDE.md`, `NORTHSTAR.md`, the
  dictionary entries on Schur sectors, the yield, `L_N^S`, `δ_N^S` and marginals, the `dag.md` rows
  of `bo-schur`, `bo-formation` and `in-mh`, the task brief, the node, `rf-duality` (statement
  "Graph, witnesses and optimal laws"), and Matsumoto–Hayashi Sec. III A (Eqs. (1)–(3), Lemma 1
  and its proof). No silent weakening relative to the brief: all three items are proved as asked,
  and "hence" is made precise as eq. `bo-schur-marginals`. The node does not cite `bo-lift`.
  I did not read `session/` or `plan/drafts/`.
- **Every step by hand.**
  - The deficit identity: block eigenvalues `p_λ t_{λj}/f^λ` with multiplicity `f^λ`.
  - The commutant count `Σ (dim U_λ)² = binom(N + d²−1, N)`: invariant matrices correspond to
    multisets of `N` matrix units.
  - The joint-block form of `Π_λ` under the permutations of each group: the commuting-matrix
    argument with spectators.
  - Irreducibility of `[α]⊗[β]` for the two groups together.
  - The injective map `[α]⊗[β] → [λ]`. `X_{αβ}` is a projector because `Π_λ` commutes with
    `Π_α⊗Π_β`; the contraction with one `U_λ` coordinate respects both groups; its kernel is
    proper and invariant, hence zero.
  - The passage to bosons: `C_{k+l}` commutes with simultaneous pair permutations; the
    fixed-group yields do not preserve `Sym^{k+l}(A⊗B)`; expectations on states supported on
    `Sym^{k+l}V` are unchanged by compression.
  - Superadditivity of `N L_N^S`, the doubling inequality, and `0 ≤ L_N^S ≤ E_F`.
- **Author's script.** `bin/light -- .venv/bin/python test/bo-schur/check_bo-schur.py` runs in
  0.4 s and passes. Its output agrees with the node's Check paragraph:
  - Bell weights at `N = 6`: `[7,25,27,5]/64`.
  - Yield per pair: 0.404285984077.
  - `δ_6 = log₂16/6 = 2/3`.
  - Largest yield discrepancy: 6.106e-16 (node: "below 6.2e-16").
  - Largest block eigenvalue: 6.021e-16 (node: "below 6.1e-16").
- **`scratch/review-bo-schur/sectors.py`.** An independent construction of the permutation-type
  projectors for any `d`: characters by the Murnaghan–Nakayama rule, not the author's two-row
  formula.
- **`check_review.py`** (seed 7; 2 min).
  - For `d = 2, N ≤ 8` and `d = 3, N ≤ 6`: the projectors are idempotent and sum to `I`;
    `Σ dim U² = binom` in every case; `Σ dim U` equals the Littlewood count.
  - Statement 1 for `(d_A, d_B) ∈ {(2,2), (2,3)}` up to `N = 8` and `{(3,2), (3,3)}` up to
    `N = 6`, with 12 random orbitals, a maximally entangled orbital and a product orbital each.
    The yield expectation was cross-checked in the full bipartite space. Every gap lies in
    `[0, δ_N^S]`, and the deficit identity holds to 1e-9. The largest gap/`δ` is 1.000, reached at
    `N = 1, 2` with the Bell orbital: the bound is attained there.
  - Qubit Bell, gap against `δ`: `N = 6`: 0.596 vs 0.667; `N = 8`: 0.499 vs 0.581. The bound is
    reasonably tight.
  - Statement 2, the operator inequality: least eigenvalue ≥ −1e-9 for all splits with
    `k + l ≤ 8` (`d = 2`) and `k + l ≤ 6` (`d = 3`); the three yields commute.
- **`check_bosonic.py`** (seed 11). Random mixed `Γ` on `Sym^N V` for random `V` of dimension
  2, 3 or 4 in two qubits (`N ≤ 5`) and of dimension 2, 3 or 6 in qubit–qutrit (`N ≤ 4`).
  - `Γ^{(k)}` is supported on `Sym^k V`.
  - `k Tr(M_k Γ^{(k)})`, computed with an explicitly compressed `M_k`, equals the expectation of
    `C_k ⊗ I` on `Γ`.
  - Eq. `bo-schur-marginals` holds in every case; the smallest relative slack where the
    right-hand side is positive is 0.69.
  - The node's warnings are real. `C_3 ⊗ I` moves vectors of `Sym^4(AB)` out of it (leakage
    0.41). `C_3` preserves `Sym^3(AB)`. `C_3` moves `Bell^{⊗3}` off its line (orthogonal part
    0.5), the node's own example.
- **`check_levels.py`.** The two-qubit model `ρ_s` on `span{00,11}`, `s ∈ {0.3, 0.6, 0.9}`,
  `N ≤ 40`. `L_N^S` is computed numerically from the dual `max_W Tr(Wρ) + λ_min(M_N − dΓ(W)/N)`
  (Nelder–Mead, 6 restarts). The diagonal `c_{N,n}` was checked against explicit projectors for
  `N ≤ 7`.
  - Superadditivity (`k, l ≤ 20`) and doubling hold to 1e-14.
  - `0 ≤ L_N^S < E_F` (e.g. `s = 0.6`: `L_40 = 0.377 < E_F = 0.469`).
  - In this model `L_N^S` is also nondecreasing in `N`, step by step. The node does not claim
    this.
- **`check_rank.py`** (seed 5). The Schmidt-rank sharpening of m6, as reported there.

Commands, from the repository root, each under `bin/light -- .venv/bin/python`:
`scratch/review-bo-schur/{check_review,check_bosonic,check_levels,check_rank}.py`.
