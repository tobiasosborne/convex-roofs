# Review of sh-reference — round 1
Reviewer: Claude Opus 5.5 (Anthropic)
Verdict: theory node `nodes/sh-reference.tex` ACCEPT (minor fixes only); research note `nodes/sh-reference.md` FIX NEEDED (two major issues, both about framing and tags, none about the mathematics)

Every mathematical claim I checked is true. That covers Statements 1 and 2, the rate remark, Eqs. (1)–(3), the flagged-mixture argument, the Schur size bound and every number in the table. The citations match the local copies by theorem and equation number, and the direction R→A is right. What needs fixing is the answer to the advisor: it calls the condensate reading natural, yet the node's own Statement 2, together with one more elementary fact, shows that the reading is a relabelling and that it fails when taken literally.

## Blockers

None.

## Major issues

1. **The "condensate of n bosons" reading is stated as fact, and the verdict for the advisor ("Yes") goes further than the node's own results allow** (`sh-reference.md`, "What exchange symmetry buys", first paragraph, and "Is this the natural form?").
   - What is true: `Ψ^{⊗n}` lies in `Sym^n(A⊗B⊗R)`. That holds for every product of identical vectors, so it uses nothing bosonic.
   - What the experiment in (1) uses: a measurement on the labelled factors `R_1,…,R_n`, then the cut `A^n : B^n` between labelled particles. Neither is an operation of the Bose system. The Fock space over `A⊗B⊗R` does not split into "R modes" and "AB modes". It would split only if the one-particle space were a direct sum `R ⊕ (A⊗B)`; here it is a tensor product. So "a measurement of the R modes of this condensate" (the advisor's wording) has no meaning without labelled particles.
   - What happens if the reading is taken literally: the reference measurements a Bose system can make are those whose effects commute with every permutation.
     - A rank-one effect `|m⟩⟨m|` commutes with every permutation exactly when `m` spans a one-dimensional representation of `S_n`. So `m` is either symmetric or antisymmetric.
     - These vectors span `Sym^n R ⊕ Λ^n R`, which is smaller than `R^{⊗n}` whenever `n ≥ 3` and `r ≥ 2` (for `r = 2, n = 3`: 4 + 0 < 8). So for `n ≥ 3` no complete rank-one reference measurement is permutation invariant, and (1) cannot be stated with bosonic measurements at all.
     - At `n = 2` the invariant rank-one measurements are exactly "read the swap sign, then refine". By Statement 2 these give ½ bit, not 0, on the fair classical source.
   - Conclusion: the reading is a relabelling, and taken literally it gives the wrong answer at `n = 2` and cannot even be stated at `n ≥ 3`.
   - The note half-says this ("An intrinsic measurement confined to symmetric reference modes would describe a different experiment"; "Covariant conditional preparations can require nonsymmetric rays"), but its verdict still says "Yes".
   - *Fix:*
     - State the three points above plainly, near the top of the note. The invariant-effects fact deserves to be a short statement in the theory node: a complete rank-one reference measurement with permutation-invariant effects exists iff `n ≤ 2` or `r = 1`; at `n = 2` it is exactly Statement 2's sector reading.
     - Restate the verdict. As information theory, yes: Koashi–Winter's identity `E_C = S(ρ_A) − C_cr^{R→A}` is the natural non-exponential form of cost, and its finite-block version (2) follows in three lines from `fd-ensembles`. As a Bose system, no: `n` copies of a purification are `n` distinguishable systems that happen to lie in the symmetric subspace, and the measurements that matter address them one by one.

2. **A conditional sketch of the vital open nodes `bo-formation` (C2) and `bo-limits` (C6) is tagged "[Proved here, conditional on those draft statements]"** (`sh-reference.md`, "Where the two Bose systems meet", third and fourth paragraphs).
   - I checked the argument and it is correct, given the drafts:
     - `bo-schur` Statement 2 (superadditivity) applied to `⌊N/k⌋` groups, with the yield nonnegative.
     - `bo-lastparticle` Statement 1, the fixed-`k` bound with `θ_N = (r^n − 1)/(N + r^n − 1) → 0` at fixed `n, k`.
     - `bo-schur` Statement 1 for `⟨M_k⟩ ≥ S − δ_k^S` on a condensate.
     - The exact barycentre for `∫S dμ ≥ a_n`.
   - The problem is that this is the content of C2 at the input `ρ^{⊗n}` (without its rate) and of the first part of C6. The advisor ruled that C6 waits until `bo-formation` is accepted.
   - Two tags are also wrong:
     - The draft nodes `bo-schur` and `bo-lastparticle` are tagged "[Cited, read locally]", a tag meant for literature that has been read.
     - The dependencies of this paragraph (`bo-lift`, `bo-schur`, `bo-lastparticle`, `rf-duality`) are not in the `dag.md` row of `sh-reference`, which lists only `fd-ensembles` and `in-ecost`.
   - *Fix:*
     - Retag the two paragraphs "[Sketch, conditional on the unreviewed drafts bo-lift, bo-schur, bo-lastparticle]".
     - Say in one sentence that this is C2 applied to `ρ^{⊗n}` and C6, and that it does not replace those nodes.
     - Retag the draft citations.
     - Propose the extra dependencies for the `dag.md` row; the orchestrator makes the edit.

## Minor issues and nits

1. **Theory node, citation of a draft.** Statement 1, step ⟨1⟩1 takes finite attainment from `rf-duality` Statement 1, which is a vital draft under review, and the `dag.md` row does not list it. Either list the dependency (then, under the wave rule, `sh-reference` can be accepted only after `rf-duality` is), or avoid it. Twirling preserves the cost, so covariant measurements reach the infimum to any accuracy. The finite optimum is classical (Carathéodory in the `(r^n)^2`-dimensional space of Hermitian matrices), and one line can prove it here.
2. **Theory node, what Statement 1 does and does not buy.** The count `binom(n + r² − 1, r² − 1)` is of starting rays. The measurement still has up to `b · n!` outcomes, against at most `r^{2n}` for the non-covariant optimum of `rf-duality`. Say this in the statement, not only in the note, so that "polynomially many families" is not read as "a small measurement". Statement 1 is Vollbrecht–Werner (41) for the group `S_n` acting locally, plus Carathéodory in the invariant subspace. The closing remark says so, which is right.
3. **Theory node, closing remark.** "Is this the natural form?" does not say what a better form would be. Proposal: lead the theory node with the finite-block identity (1)–(2). It is the heart of question (j), its proof from `fd-ensembles` takes three lines, and at present it appears only in the note. Then the sector formula (Statement 2), and the invariant-effects fact of Major 1 as its corollary. The `k`-pair formula `k(1 − Σ t_i²)` is the best piece of the node and could be its headline example.
4. **Note, roles in Devetak–Winter.** DW's sender is Alice, who measures and sends; their receiver is Bob, who keeps a quantum system. Here the sender is `R` and the receiver is `A`, which agrees with KW's `C_D^←(ρ_{AB'})` with `B' = R`. Say this mapping in one sentence. Two things DW never write down as such should also be said: `D(∞)` is read as the supremum over communication rates, and the block limit "C(R) = lim C^{(L)}(R), similarly D(∞) = lim D^{(L)}(∞)" is unnumbered text after (24), not a numbered theorem.
5. **Note, obscure sentences.**
   - "with the input supplied as a repeated one-particle preparation"
   - "Separate permutations of the reference slots can change the joint input"
   - "A change to a basis adapted to permutations preserves every measurement if amplitudes between sectors are retained"

   Each needs rewriting or deleting. The note is compressed throughout; a reader without the theory node cannot follow "What exchange symmetry buys".
6. **Note, "$n = n_{\rm uses}$".** Fine by the dictionary, but the note then writes `N` for auxiliary bosons and `n` for copies in the same paragraph. One sentence at the start of "Where the two Bose systems meet" would help.
7. **Note, Schur size bound.** `(f^λ)^2 ≤ N!` follows at once from `Σ_λ (f^λ)^2 = N!`. The Schur-orthogonality argument given is correct but longer than needed, and it uses representation theory without defining it. Quote the dimension count instead, or define it (dictionary, "Schur sectors"). The bound `log₂(N!)/(2N) ≤ log₂(N)/2` and the conclusion `liminf log₂ N(n)/n ≥ 2e` are correct. This repeats a part of `bo-limits` (C6), so mark it as such.
8. **Note, the wave-3 proposal.** The question is right: if reading the global permutation type first costs a positive amount per copy for a separable source, the literal Bose system computes the wrong cost. My numerical upper bounds for the fair two-letter classical source, with the global type read first (local searches, not certified): 0.25 per copy at `n = 2` (exact, Statement 2) and at most 0.896/3 ≈ 0.30 per copy at `n = 3`. This is no evidence that the cost per copy vanishes. Frame the proposal as the test of Major 1.
9. **Check script.** The identity check `cost + info = log₂(dim)` uses `S(ρ_A) = 1`, which holds only for this family. Add a comment.

## The two standards

**Elementary.**
- Defined on the spot, adequately: common randomness ("strings that agree with probability tending to one, counted net of the bits sent"), one-way direction, the per-copy limit, and `J(A|R)` as the largest entropy reduction.
- Named in passing only: the Holevo quantity and Wootters' formula. That is acceptable.
- Used without definition: irreducible unitary representation and `f^λ` (Minor 7; the dictionary covers `f^λ`), and "channel" and "minimum output entropy" in the Hastings–Shor paragraph. Those two enter only through a cited existence statement, which is acceptable if said so.
- No undefined notion carries the argument. The defect is density, not jargon (Minor 5).

**From the Book.**
- The natural statement for question (j) is the finite-block identity `E_F(ρ^{⊗n}) + J(A^n|R^n) = n S(ρ_A)`, with Koashi–Winter's regularised form. The symmetry results are honest corollaries.
- The theory node should lead with that identity and answer the Bose question with the invariant-effects fact (Major 1, Minor 3).
- Statement 2, with its exact `k(1 − Σ t_i²)`, is short, clean and from the Book.
- Statement 1 is Vollbrecht–Werner plus Carathéodory, and should say so in its title.

## Checked

- **Author's script:** `bin/light -- .venv/bin/python test/sh-reference/check_sh-reference.py` passes in 6.4 s. It reproduces every number in the note's table: 0, 0.5, 0.4689955936 and 0.9379911872 bits; `J` = 2, 1.5, 0.5310044064 and 1.0620088128; the random-frame value 1.7887304721 before and after the swap record; and the dimension 10. Output: `scratch/review-sh-reference/author-check.txt`.
- **Independent script** (`scratch/review-sh-reference/review_checks.py`, output in `review_checks.txt`): own purification, own optimiser (L-BFGS over `exp(iH)` frames), Wootters via the concurrence.
  - `n = 1`, three random rank-2 two-qubit states: the search equals Wootters to 8 digits (0.30936326, 0.37873306, 0.23588151).
  - `s = 0.6`: Wootters gives 0.4689955936 = `h₂(0.1)`. The two-copy search gives 0.9379911889, against `2h₂(0.1)` = 0.9379911872. Eq. (2) gives `J` = 1.06200881.
  - Swap sector read first, `n = 2`: `t = (½,½)` gives 0.50000000 and `t = (0.7, 0.3)` gives 0.42000000, both matching `1 − Σt²`. For `t = (0.5, 0.3, 0.2)` the search reaches 0.62010877 (a local optimum; the target is 0.62). The unrestricted value is 0 in every case.
  - Dimension of the permutation-invariant Hermitian matrices against `binom(n + r² − 1, r² − 1)`: (r, n) = (2, 2) gives 10 = 10; (2, 3) gives 20 = 20; (3, 2) gives 45 = 45.
- **The author's attaining basis, evaluated exactly** (`construction_check.py`, `construction_check.txt`). It lies in the recorded swap eigenspaces, and its cost equals `k(1 − Σt²)` to 12 digits in five cases:
  - (½,½), `n = 2`, `k = 1`: 0.5
  - (0.5, 0.3, 0.2), `n = 2`, `k = 1`: 0.62
  - (½,½), `n = 4`, `k = 2`: 1.0
  - (0.6, 0.4), `n = 3`, `k = 1`: 0.48
  - (0.5, 0.3, 0.2), `n = 4`, `k = 2`: 1.24
- **Statement 2 lower bound, by hand.** `|c_a|²` is constant on orbits of the chosen swaps; `H = H(orbit) + E[d]`; averaged over outcomes, `E[d] = k·P(a₁ ≠ a₂)`. Correct. The sector formula and the claim "effects supported individually in sectors sum to `Q_j`" are also correct.
- **Statement 1, by hand.**
  - The twirl is covariant: `U_τ F_{(x,π)} U_τ^† = F_{(x,τπ)}`. Transposition and `ρ_n^{±1/2}` commute with the real permutation matrices.
  - The Carathéodory step is correct, including `Σc_j = 0` from traces.
  - `≥ r^n` outcomes, by rank.
- **Rate remark, by hand:** `a_{k+l} ≤ a_k + a_l`, the bounds `⌊n/k⌋a_k/n ≤ a_k/k`, a remainder of at most `(k/n)log₂ d_A`, and `r^{log₂ n} = n^{log₂ r}`. Correct.
- **Flagged mixture, by hand.**
  - Cross terms on Bob's side vanish because Alice's flags are orthogonal, so concavity gives `E_F(ω) = (E_F(α) + E_F(β))/2`.
  - `E_F(ω^{⊗2}) ≤ 2E_F(ω) − Δ/2` and `E_C(ω) ≤ E_F(ω) − Δ/4`.
  - Product effects give product rays whose marginal ensembles are ensembles of `ω`.

  All correct. Existence of `Δ > 0` rests on the cited Hastings result plus Shor's equivalence, and is stated as existence only. That is the right strength.
- **References, read locally:**
  - Koashi–Winter (quant-ph/0310037v1), Thm. 1: Eq. (2) is `E_f + I^←(ρ_{AB'}) = S(ρ_A)` and Eq. (3) is `E_C + C_D^←(ρ_{AB'}) = S(ρ_A)`. Eqs. (4)–(5) are the two inequalities of the proof. `I^←` maximises over measurements on `B'`, with communication from `B'` to `A`. So R→A is right, and the regularisation is `C_D^← = lim (1/n) I^←(ρ^{⊗n})`, as stated on p. 2.
  - Devetak–Winter (quant-ph/0304196v2): Eqs. (2)–(4) are the definitions (agreement, alphabet bound `2^{c'n}`, `D(R) = C(R) − R`). Eq. (24) is `D^{(1)}(∞) = max I(X;Q)`. The unnumbered "D(∞) = lim D^{(L)}(∞)" follows it (Minor 4).
  - Vollbrecht–Werner (quant-ph/0010095v2), Eqs. (38)–(41): the group-averaged roof `co f = co ε = Z`, as used.
  - Hayden–Horodecki–Terhal, Thm. 1: Eq. (7) is `E_C = lim E_F(ρ^{⊗n})/n` and Eq. (8) is the definition of `E_F`.
  - Hastings, Thm. 1, Eq. (8), and Shor, Thm. 1(i) and (iii): as cited.
- **Use of `fd-ensembles`.** The note uses its Statement 1 (event identity, transposed measurement on the partner) after identifying `u_a ↔ e_a`, and its Statement 2 (finite lists). Nothing beyond what that node states. Finite attainment comes from `rf-duality` (Minor 1).
- **Invariant rank-one effects (Major 1):** `m` must span a one-dimensional subrepresentation of `S_n`, so it lies in `Sym^n R ⊕ Λ^n R`. For `r = 2, n = 3` that is a space of dimension 4 + 0 < 8. Checked by hand.
- I did not read `session/` or `plan/drafts/`.
