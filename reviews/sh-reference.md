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

# Review of sh-reference (note) — round 2
Reviewer: Claude Opus 5.5 (Anthropic)
Verdict: ACCEPT

Both round-1 majors are fixed. The note now answers question (j) plainly and correctly. As information theory, Koashi–Winter's identity is the natural non-exponential form of cost. As a literal Bose system the answer is "no", and the note proves why: an invariant rank-one reference measurement exists only for `n ≤ 2` or `r = 1`, and at `n = 2` reading the swap sign costs ½ bit on a source whose cost is zero. I found no false statement. Every citation matches the local copy by theorem and equation number, and every number in the note is reproduced. What remains is minor: one value that can be stated exactly instead of as an upper bound, two citation pointers, and wording.

## Round-1 issues concerning the note

| Round 1 | Status | Where it stands now |
|---|---|---|
| Major 1 (condensate reading stated as fact; verdict "Yes") | **fixed** | "Answer to question (j)" (line 16) says "no" near the top and gives the reason (membership in `Sym^n` is generic; `R` is a tensor factor, not a direct summand). "Derivation of the obstruction" (lines 66–68) proves the invariant-effects fact for all `n, r`, with an explicit witness vector. The `n = 2` swap penalty is stated. "Is this the natural form?" now gives the two-part verdict. |
| Major 2 (conditional sketch of C2/C6 tagged as proved) | **fixed** | Retagged "[Sketch, conditional on the bo-lift and bo-lastparticle drafts and the bo-schur statements]". It says "This is C2 (*bo-formation*) applied to `ρ^{⊗n}` without its rate" and assigns the limits to C2 and C6. The size bound is marked "from bo-limits (C6), sketch". The extra `dag.md` dependencies are proposed in "Changes after review round 1". (`bo-schur` has since been accepted, so "the bo-schur statements" is now accurate.) |
| Minor 4 (Devetak–Winter roles, `D(∞)`, unnumbered block limit) | **fixed** | Line 53: sender holds `R`, receiver holds `A`. `D(∞)` is read as `sup_b D(b)`, explicitly as the note's reading. The block limit is called unnumbered text after Eq. (24). Checked against the local PDF (below). |
| Minor 5 (three obscure sentences) | **fixed** | None of the three sentences remains (grep). The section "What exchange symmetry buys" is now readable without the theory node. |
| Minor 6 (`n` versus `N`) | **fixed** | Line 84. |
| Minor 7 (Schur size bound) | **fixed** | It now uses the dimension count `Σ_λ (f^λ)² = N!` and is marked as part of C6. "Irreducible" is defined on the spot at line 88, but it is used earlier, at line 72 (minor 3 below). |
| Minor 8 (frame the wave-3 proposal as the test of Major 1) | **fixed** | "Unresolved / failed" states the global-type question, with the exact two-copy penalty and the three-copy number. The three-copy number can now be made exact (minor 1). |
| Minor 9 (check-script comment) | **fixed** | One comment line was added: `S(ρ_A) = 1` for this family only. |

## Blockers

None.

## Major issues

None.

## Minor issues and nits

1. **The three-copy global-type value is exact, not just an upper bound** ("Unresolved / failed", line 143: "an upper bound of about 0.299 bits per copy. The optimum at three copies could be smaller.").
   - The fair two-letter source has `n = 3` and `r = 2`. Reading the global permutation type has two outcomes, because `Λ³ = 0`. One is the symmetric subspace (dimension 4, probability ½). The other is its complement, the `(2,1)` sector (dimension 4, probability ½). In both, the branch state is the sector projector, divided by 4, carried onto the correlated strings `|a⟩_A|a⟩_B`.
   - *Symmetric branch.* It is spanned by the Dicke vectors of weight `k = 0,…,3`. A pure state `Σ_k c_k |D_k⟩⟩` has entropy `H(|c_k|²) + Σ_k |c_k|² log₂ binom(3,k)`. Averaged over any ensemble of the branch, `|c_k|²` averages to ¼, so `E_F = ½ log₂ 3`. The Dicke basis attains it.
   - *`(2,1)` branch.* Within each weight class, the branch vectors are the `v ∈ C³` with `Σ_i v_i = 0`. Their weights `p_i = |v_i|²` therefore have square roots `√p_i` that form a (possibly degenerate) triangle. Heron's formula then gives `2Σ_{i<j} p_i p_j ≥ Σ_i p_i²`, hence `Σ_i p_i² ≤ ½`, hence `H(p) ≥ −log₂ Σ_i p_i² ≥ 1`. Mixing the two weight classes only adds the entropy of the class label. The three vectors `(e_i − e_j)/√2` attain this, and they sum to `(3/2)` times the projector. So `E_F = 1`.
   - Total for the block: `½·½ log₂ 3 + ½·1 = ½ + ¼ log₂ 3 = 0.8962406252` bits. This equals the round-1 search value 0.89624063, and my own search gives 0.8962406266.
   - Two further facts would help the wave-3 node:
     - At every `n`, the symmetric branch contributes `2^{−n} Σ_k log₂ binom(n,k) → 0`. Any asymptotic penalty must therefore come from the other sectors.
     - The pattern "every vector in sector `(n−j, j)` has string entropy at least `j`" holds at `n = 3, 4, 5`. It fails at `n = 6`, `k = 3`, `j = 2`, where a local search finds 1.786 < 2 (`sector_entropy_probe.txt`). So there is no cheap lower bound of that form.
   - *Fix:* state the exact value with the five-line proof above, or tag it "[Numerical]" and quote it as exact to within the search tolerance.
2. **Pointer of the "[Symmetry obstruction]" paragraph** (line 18). It cites "[Companion, Statements 1–2]". The companion proves only the `n = 2` part (Statement 2, QED step). The `n ≥ 3` obstruction is proved only in this note ("Derivation of the obstruction", lines 66–68). Point to that section. Round 1 also suggested making the obstruction a numbered statement in the theory node; that would give it a proper home.
3. **"Irreducible action of the permutations (a Schur sector)" at line 72 comes before its definition at line 88.** Move the one-sentence definition ("no smaller nonzero subspace preserved by every permutation") to line 72, or cite the dictionary entry "Schur sectors" there.
4. **Devetak–Winter 2003, Thm. 1** (line 62). Theorem 1 of quant-ph/0306078 is the secret-key rate `K^→ ≥ I(X;B) − I(X;E)`. The sentence is about distilling Bell pairs, which is their Theorem 13 (the one-way distillable entanglement `D^→ = lim (1/n) D^{(1)}(ρ^{⊗n})`). Drop Thm. 1, or say that it is the key-rate analogue.
5. **Wootters wording** (line 112). Replace "the two nonzero weights in Wootters' formula" with "the two nonzero λ_i of Wootters' Eq. (10)". The value `C = s` is correct. The restriction `s < 1` belongs to the script's domain, not to the formula.
6. **Restates a dictionary symbol** (line 88). "Write `L_N^S(ρ_n)` for the least mean…" restates the dictionary entry "Schur level minimum" (rule 3). Cite the entry instead.
7. **Scope of the "no"** ("Is this the natural form?"). Add one clause: the "no" concerns the finite-block experiment. Whether recording only the global type, and then refining freely, leaves a per-copy penalty is the open wave-3 question. Lines 16 and 145 imply this, but the closing paragraph is what the advisor will quote.

## The two standards

**Elementary.**
- Defined on the spot:
  - common randomness, the one-way direction and `J(A|R)`;
  - covariant measurement;
  - "irreducible" (but late; minor 3);
  - flagged mixture;
  - the direct sum versus tensor product point.
- Named in passing only: Holevo information, Carathéodory's theorem (a standard named theorem; also used by the accepted theory node), and Wootters' concurrence formula (only in the check).
- "Channel" and "minimum output entropy" appear only inside the cited existence result of Hastings and Shor, which is stated as existence only. That is acceptable.
- No undefined notion carries an argument.

**From the Book.**
- The note now has the right shape. It leads with the finite-block identity (1), whose proof from `fd-ensembles` takes a few lines, and answers the Bose question with a short, complete obstruction: invariant rank-one effects are common eigenvectors of the transpositions, hence symmetric or antisymmetric, and `|10…0⟩ − |01…0⟩` is orthogonal to both kinds.
- I would change two things:
  - Promote the obstruction to a numbered statement in the theory node, as round 1 proposed. It is the cleanest new fact the node has, and it answers "which measurements suffice" most directly.
  - Replace the three-copy upper bound by the exact `½ + ¼ log₂ 3` (minor 1). It turns the wave-3 proposal's first data point into a theorem.
- The note ends with "Is this the natural form?" as required.

## Checked

- **Author's script:** `bin/light -- .venv/bin/python test/sh-reference/check_sh-reference.py` passes in 7.0 s. Output is in `scratch/review-sh-reference-r2/author-check.txt`.
  - Searches: 0 at `s = 0`, `n = 2`; 0.5000000000 with the swap sector first; 0.4689955936 at `s = 0.6`, `n = 1`; 0.9379911872 at `s = 0.6`, `n = 2`. `J` = 2, 1.5, 0.5310044064 and 1.0620088128.
  - Random frame before and after the swap record: 1.5731369530 and 1.7887304721, each unchanged.
  - Dimension 10.
  - Every entry of the note's table and line 131 agrees.
- **Independent script** (`scratch/review-sh-reference-r2/r2_checks.py`; output in `r2_checks.txt`; 1 min 42 s under `bin/light`; shares no code with the author's):
  - **(A) Invariant rank-one effects, by joint eigenspaces of the adjacent swaps for every sign pattern.** This does not use the note's conjugation argument.

    | `(r, n)` | Sign patterns that occur (dimension) | Total |
    |---|---|---|
    | (2, 2) | (+): 3, (−): 1 | 4 of 4 |
    | **(2, 3)** | **(+,+): 4; no other pattern** | **4 of 8** |
    | (2, 4) | 5 | 5 of 16 |
    | (3, 2) | 9 | 9 of 9 |
    | (3, 3) | (+,+): 10, (−,−): 1 | 11 of 27 |

    So mixed sign patterns never occur. A complete invariant rank-one measurement exists exactly at `n ≤ 2`, as the note says. For three qubit references the symmetric span is 4 and the antisymmetric span is 0, out of 8. The witness `|100⟩ − |010⟩` has overlap below `1.2·10⁻¹⁶` with the symmetric subspace.
  - **(B) Global type first, `n = 3`, fair source**, by L-BFGS over isometries in each sector (6 starts per sector, seeds 1 and 2):
    - symmetric branch 0.3962406255 (target ¼ log₂ 3 = 0.3962406252);
    - `(2,1)` branch 0.5000000012 (target ½);
    - total 0.8962406266 against the exact 0.8962406252 (minor 1).
  - **(C) Statement 2, a new case:** `t = (0.7, 0.2, 0.1)`, `n = 3`, swap of slots 1 and 2 read first. The construction evaluates to 0.460000000000 = `1 − Σt²`. The search stopped at 0.533, a local optimum above the proved minimum, so it is consistent with the lower bound.
  - **(D) Size bound:** `Σ_λ (f^λ)² = N!` by the hook-length formula for `N ≤ 10`. `log₂(N!)/(2N) ≤ log₂(N)/2` for `N ≤ 2000`.
  - **(E) Lemma of minor 1**, on 200 000 random `v ⊥ (1,1,1)` in C³: largest `Σp²` = 0.499999999991, least `H` = 1.0000314.
  - **Probe for wave 3** (`sector_entropy_probe.py`, seed 11, 20 Nelder–Mead starts): the per-vector bound `H ≥ j` fails at `n = 6`, `k = 3`, `j = 2` (1.786). This is a heuristic remark only.
- **By hand, every derivation the note gives:**
  - Eq. (1) from the event identity and concavity (rank-one refinement).
  - The GHZ example.
  - Subadditivity `a_{k+l} ≤ a_k + a_l`, and the Fekete step with remainder `≤ j log₂ d_A`.
  - The obstruction: a common eigenvector of all transpositions; conjugate transpositions get the same sign; the witness is orthogonal to the symmetric subspace (negated by a swap) and to the antisymmetric subspace (repeated letter); completeness fails; at `n = 2` the two eigenspaces are complete.
  - The swap example `½` and its attaining basis.
  - The flagged mixture: concavity on Bob's side; `E_F(ω^{⊗2}) ≤ 2E_F(ω) − Δ/2` from the four flag pairs; `E_C ≤ a_2/2`.
  - Product rays imply cost `≥ nE_F`.
  - The conditional sketch: `bo-schur` Statement 2 iterated over `⌊N/k⌋` groups; `|Tr M(Γ−Γ')| ≤ ‖M‖ ‖Γ−Γ'‖₁`; `bo-schur` Statement 1 for the lower bound on mixtures; `bo-lastparticle` Statement 1 (`∫P dμ = Γ^{(1)}`, `e_k → 0` at fixed `k`, with one-particle rank `r^n`).
  - The size bound and `liminf log₂ N(n)/n ≥ 2e`.
  - Wootters for `ρ_s`: `ρ̃ = ρ`, `λ = (1±s)/2`, `C = s`, `E_F = h₂((1−√(1−s²))/2)`, which is `h₂(0.1)` at `s = 0.6`.
- **References, read locally:**
  - **Koashi–Winter** (quant-ph/0310037v1): Thm. 1, Eqs. (2)–(3). The `n`-copy identity `E_f(ρ^{⊗n}) + I^←(ρ^{⊗n}_{AB'}) = nS(ρ_A)` is written in the proof, before (3). Eqs. (4)–(5) and the definitions `I^← = max_{M on B'}[S(ρ_A) − Σ p_x S(ρ_x)]` and `C_D^← = lim (1/n) I^←` match the note.
  - **Devetak–Winter** (quant-ph/0304196v2):
    - Eq. (2) is `Pr(K≠L) ≤ ε`; Eq. (3) is `|K| ≤ 2^{c'n}`; Eq. (4) is `D(R) = C(R) − R`.
    - Eq. (6) is `C(R) = R + D*(R)`.
    - Eqs. (23)–(24): `D^{(1)}(∞) = max I(X;Q)` over measurements on the sender's side.
    - The unnumbered text "C(R) = lim C^{(L)}(R). Similarly D(∞) = lim D^{(L)}(∞)" comes after it, with `1/L` inside `C^{(L)}`.
    - `D(∞)` is never defined explicitly as a supremum, and the note says it reads it that way.
  - **Vollbrecht–Werner** (quant-ph/0010095v2): Eqs. (38)–(41), `ε`, `co f = co ε` and `Z`. These support Statement 1 as described.
  - **Devetak–Winter 2003** (quant-ph/0306078v1): Thm. 1 is the key rate; Thm. 13 is `D^→` (minor 4).
  - **Vidal–Dür–Cirac** (quant-ph/0112131): Example 1 (`V = span{|00⟩,|11⟩}`, Eqs. (7)–(10)), and the unnumbered Theorem with Eq. (12), `E_f(ρ_V ⊗ σ) = E_f(ρ_V) + E_f(σ)`. This justifies the two-copy benchmark.
  - **Wootters** (quant-ph/9709029): Eqs. (5)–(10) as used.
  - Hayden–Horodecki–Terhal, Hastings and Shor were checked in round 1. Those citations are unchanged.
- **Round-1 data the note quotes:** `scratch/review-sh-reference/review_checks.py` uses `default_rng(7)` and 4 starts per sector, and prints 0.89624063, as the note states.
- **Statuses in `dag.md`, at the time of this review:**
  - `bo-schur`: accepted.
  - `bo-formation`: accepted, conditional on `bo-lastparticle`.
  - `bo-lift` and `bo-lastparticle`: draft, in review.
  - The note's conditional tags are correct.
- I did not read `session/` or `plan/drafts/`.
