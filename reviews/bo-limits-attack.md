# Attack on `bo-limits` (wave 3, plan item C6, vital)

Attacker: Claude Opus 5.5 (not the reviewer). Draft read at md5 `5dc694ed…` of
`nodes/bo-limits.tex` (as committed; unchanged in the working copy at the time of reading).
Read: `dictionary.tex`, `reviews/REVIEWER.md`, `waves/wave-03-tasks/_reviewer-common.md`,
`waves/wave-03-tasks/bo-limits.md`, `bo-formation`, `bo-schur`, `bo-lastparticle` (at `HEAD`),
`sh-reference`, Hayden–Horodecki–Terhal (local copy), Mkrtchyan and Matsumoto–Hayashi (local copies),
`test/bo-limits/check_bo-limits.py` and `runs/bo-limits/`.
Own code: `scratch/attack-bo-limits/attack.py`, output `scratch/attack-bo-limits/attack_out.txt`
and `attack_out.json`. It shares nothing with the author's script (methods listed below).

## Summary

**No false main statement, and no gap that matters to the result.** I checked every step of
Statements 1–4 by hand, and the main inequalities numerically. One sentence inside a proof is false,
but harmless. One number in the Check paragraph is mislabelled. The rest are standards issues and
nits. Counts: false 1 (minor, inside a proof), gap 1 (minor), constant 1, standards 3, nit 8.

Answers to the five focus points:

1. **inf_n sup_N = lim_n lim_N (Statement 2).** Correct. For each n, `bo-formation` gives
   sup_N L_N^S(ρ^{⊗n}) = lim_N L_N^S(ρ^{⊗n}) = a_n := E_F(ρ^{⊗n}). Here a_n is subadditive and
   0 ≤ a_n ≤ n log₂d_A, so a_n/n → inf a_n/n (Fekete's lemma, proved inline). HHT Thm. 1, Eq. (7),
   then gives E_C. HHT's E_f (their Eq. (8), a minimum over finite ensembles) equals the
   dictionary's measure roof, because a finite optimal ensemble exists (`sh-reference`,
   St. 1, step ⟨1⟩1, Carathéodory). The other order is also correct: by (bol-fixedN) the terms are
   ≥ 0 and tend to 0, so sup_N inf_n = 0.
2. **(f^λ)² ≤ N! and the fixed-N bound.** Correct. The orthogonality proof is right, including the
   entry computation Σ_π R(π)_{ij} conj(R(π)_{kl}) = (N!/f) δ_{ik}δ_{jl}. I checked exactly for
   N ≤ 40 with Σ f² = N!. The largest log₂f^λ / (½ log₂N!) is 0.8797, 0.9134, 0.9419, 0.9505 at
   N = 10, 20, 30, 40; the first three match the node. Statement 1(a) applies to every state on
   Sym^N V, so (bol-fixedN) needs nothing about the minimiser.
3. **Pure crossover, finite-(n,N) bounds, c₀.** Every line of steps ⟨1⟩3–⟨1⟩6 checks, and
   c₀ = 1 + ½log₂e = 1.7213 is right. Where it comes from:
   - ½ from the 2^{N−1} count of diagrams;
   - ½log₂e from N! ≥ (N/e)^N;
   - ½ from 1+x ≤ 2max(1,x).

   The other steps also check:
   - step ⟨1⟩5: J log₂(N/J) ≤ (N−J)log₂e;
   - step ⟨1⟩6: py ≥ y − (1−p)nS uses y ≤ nS;
   - step ⟨1⟩6: p log₂p ≥ −(1−p)log₂e;
   - step ⟨1⟩3: the case p = 0 is handled.

   T is the spectral subspace of σ_n for the eigenvalue window, so it commutes with σ_n even
   when σ has degenerate eigenvalues. Numerically, both sides of (bol-pure) hold in every case I
   ran. The v_P = 0 bounds min(nS,½log₂N) − c₀ ≤ L ≤ min(nS,½log₂N) also hold for Bell blocks up
   to n = 6 (N ≤ 50) and for Schmidt rank 3 (n ≤ 2, N ≤ 30). The generic lower bound is vacuous
   for a long time (finding S1).
4. **Threshold log₂r + 2log₂r_A, with r_A in place of d_A: justified.** Statement 1(c) is right.
   Its proof is the Schur-lemma argument; the content is that Π_λ^A maps A_0^{⊗N} into itself
   and restricts there to Π_λ^{A_0}.

   I checked it by brute force for a *random, non-coordinate* 2-dimensional A_0 ⊂ ℂ³ at N = 4.
   The type projectors come from Jucys–Murphy eigenvectors, and U^{⊗N†} Π_λ^{ℂ³} U^{⊗N} = Π_λ^{ℂ²}
   holds to 1.2·10⁻¹⁵.

   Since supp ρ ⊆ supp ρ_A ⊗ B (proved in the ∎-step), `bo-formation` can be applied verbatim to ρ
   on A_0 ⊗ B. All three places where it uses d_A carry over to r_A = dim A_0:
   - M_k ≤ log₂ d_A;
   - δ_k^S on Alice's space;
   - orbital entropy ≤ log₂ d_A.

   L_N^S is unchanged by 1(c). For ρ^{⊗n}, supp ρ_A^{⊗n} = A_0^{⊗n} has dimension q = r_A^n. I
   re-derived the arithmetic of steps ⟨1⟩2–⟨1⟩3:
   - θ ≤ R/(N−1);
   - k = ⌊(N−1)/(n²R)⌋ ∈ [1, N−1];
   - the coefficient is ≤ 1/n + 2/n² (note that √((k−1)θ) ≤ 1/n, not 1/n²; the node accounts
     for this correctly);
   - q²/k ≤ 2n²Rq²/(N−1).

   I also checked by brute force that the block bound with this k never exceeds (bol-diag), for
   n ≤ 3, r ∈ {1,2,3}, r_A ∈ {2,3} and 400 values of N each: 0 violations. Step ⟨1⟩4 (the
   threshold, including the boundary case liminf = threshold) is right.
5. **Necessity liminf log₂N/n ≥ 2E_C for every ρ.** Correct, and a one-line corollary of 1(a):
   L_N^S(ρ^{⊗n})/n ≤ log₂N/(2n) for every n and N, then take liminf. It holds for every ρ with no
   hypothesis beyond H1. It is a statement about the Schur yield M_N only; Remark (4) says so
   (see N8 on the title).

## Findings, most severe first

### F1 (false, minor; inside a proof, conclusion unaffected). Statement 4, step ⟨1⟩1
"If r_A = 1 both sides of (bol-diag) vanish." The right side does not vanish. At r_A = 1 it is
(1/2n) log₂(2e(1 + 2n²r^n/(N−1))) ≥ log₂(2e)/(2n) > 0.

Counterexample: n = 1, r = 2, N = 3. The right side is ½log₂(2e·3) = ½log₂(6e) ≈ 2.014.

What is true, and what the step needs: the middle quantity (E_F − L_N^S)/n vanishes, so
(bol-diag) holds trivially. Fix: "If r_A = 1 the middle term of (bol-diag) vanishes, so the
inequality holds."

### F2 (constant). Check paragraph (e): the value "0.36 at n = 10" is the value at n = 9
The script prints `diag[::4][:3]`, which is n = 1, 5, 9, but labels it "n=1,5,10"
(`test/bo-limits/check_bo-limits.py`, l. 343). At N = 1 + n²8^n the true values of the right side
of (bol-diag) are:

| n | 1 | 5 | 9 | 10 |
|---|---|---|---|---|
| bound | 5.0138 | 0.6828 | 0.3596 | **0.3214** |

Fix: report 0.32 at n = 10, or say n = 9, and fix the slice or the label in the script. Rule 6
requires the numbers in the node to come from `runs/`, so the run file must be regenerated.

### G1 (gap, minor). Statement 2, step ⟨1⟩2 cites a step marked "draft argument"
In `sh-reference`, Statement 1 is headed "[Proved here, draft argument]", although the node as a
whole is accepted. The fact used (a finite ensemble attains E_F) is elementary, and step ⟨1⟩1 there
proves it with Carathéodory. Still, either state the three-line argument in place, or cite the
attainment of the roof (`rf-duality`) together with Carathéodory, so that a reviewer does not
have to decide whether a "draft argument" counts as accepted.

### S1 (standards / honesty of the constant). The general pure lower bound is vacuous for a very long time
The node says that at small sizes the lower bound of (bol-pure) is "a statement about large n".
How large: I took t = 1/5 (S_P = 0.7219, v_P = 0.64) at the crossover log₂N = 2nS_P and optimised
over ε.

| n | 10 | 100 | 1000 |
|---|---|---|---|
| best lower bound | −0.63 | 0.20 | 0.49 |

The bound first becomes positive at n = 43, which means N ≈ 2^{2·43·S_P} ≈ 2^{62}, about
5·10¹⁸ bosons. The Chebyshev step is what makes it slow: its tail costs
v_P/(nε²), so the error decays only like n^{−1/3}.

This is not wrong, but the paragraph should say it plainly; the node already admits the Bell
case is O(1). From the Book: a Hoeffding/Chernoff bound on the typical set gives
1 − p ≤ 2exp(−2nε²/ℓ²) with ℓ = log₂(s_max/s_min). The error is then O(√(log n / n)), with no
change to the rest of the proof. That is only an option; it is not needed for correctness.

### S2 (standards: jargon used without definition)
None of the following is defined on the spot or in the dictionary:
- "Plancherel mean", "limit shape" (Check (b), (c)). "Limit shape" also clashes with its standard
  meaning for Young diagrams, the Biane limit shape that Mkrtchyan uses, quoted two paragraphs
  earlier.
- "Schur–Weyl measure", "hook-content formula", "Jacobi–Trudi determinants", "character formula
  with power sums" (Check, closest-results remark).
- "to first order in probability" (Mkrtchyan remark).
- "regularised formation" and "regularisation" in "What fails". This is the node's key sentence
  for the advisor's question, so define it there: "the regularised formation lim_n E_F(ρ^{⊗n})/n".
- "matrix units" (St. 1, step ⟨1⟩1). This is elementary; give a half-line definition.

### S3 (standards). The "honest sentence" oversells Koashi–Winter
"A statement of cost with no exponential overhead exists … E_C = S(ρ_A) − C_cr^{R→A}". The
dictionary entry and `sh-reference` show that C_cr^{R→A} is itself a limit over n uses, since
`sh-reference` only proves the finite-n identity with J(A^n|R^n). The formula avoids bosons, not
the regularisation. Suggested wording: "…exists without bosons, but it is still a limit over n:
Koashi–Winter's …".

### N1 (nit). Wrong dictionary pointer
"This is the dictionary's entry 'cost' made exact." The dictionary entry titled **Cost.** defines
the *cost function* f. The entanglement cost is in the entry "Formation, cost, distillation"; name
that one.

### N2 (nit). Normalisations in HHT's Eq. (6)
HHT use the singlet Ψ⁻ and their own normalisation of the Bures distance, "chosen to agree with
Ref. [8]" (their text below Eq. (3)). The dictionary uses the ebit Φ⁺ and
d_B = min_U ‖√σU − √ρ‖₂. Both are harmless: Ψ⁻ and Φ⁺ differ by a local unitary, and ε is
arbitrary in Eq. (6). Still, "within Bures distance ε" should say "(HHT's normalisation; any
fixed multiple gives the same E_C)".

### N3 (nit). Symbol clashes
- **R**: R = r^n in Statement 4, while the dictionary's R is the reference system, used in the
  same node ("C_cr^{R→A}").
- **a**: the growth rate a (declared), a_n = E_F(ρ^{⊗n}) in Statement 2, and the dictionary's
  two-qubit a = g_tt.
- **q**: dim T in Statements 1(b) and 3, q = r_A^n in Statement 4, and the dictionary's label
  measure q.
- **m**: N mod k, and the number of singlets in the E_C definition.
- **p**: the weight of T, next to the type law p_λ.
- **ε**: Statement 3's window, and HHT's ε in the cost definition.

Rename R to R_n or r^n, and the growth rate to γ, for instance.

### N4 (nit). Header lists an unused equation, omits a used node
The header cites `bo-schur` Eq. (bo-schur-deficit), which no proof step uses (only Check (d)
does). Remark (1) cites `bo-lastparticle` Eq. (bolp-growing), but `bo-lastparticle` is not in
the header. Its working copy is being revised, so check that the label survives.

### N5 (nit). Statement 2, "agree only when E_C(ρ) = 0"
Say "exactly when"; the converse is trivially true.

### N6 (nit / Book). Remark (3), min(r_A, r_B)
This is not hard, and it would sharpen the threshold to log₂r + 2log₂min(r_A,r_B).
- On Sym^N(A⊗B) every vector v satisfies (P_π^A ⊗ P_π^B)v = v.
- So (P_π^A ⊗ I)v = (I ⊗ P_{π⁻¹}^B)v.
- Each Π_λ is a linear combination of permutation operators with coefficients invariant under
  π → π⁻¹, so (Π_λ^A ⊗ I)v = (I ⊗ Π_λ^B)v.
- Hence C_N^A = C_N^B on the bosonic space, and `bo-formation` applies with Bob as the reader.

The combination fact is the standard central-idempotent formula; if it is judged too heavy for the
elementary standard, leave it as a remark. Matsumoto–Hayashi, Lemma 1, as cited, covers only
condensates, and the level minimum ranges over all of Sym^N V. So citing it is not enough for
general Γ, and the remark should say so rather than lean on it.

### N7 (nit). Mkrtchyan's logarithm is natural
"the logarithm of p_λ is −√N H_c": Mkrtchyan's Thm. 1.1 uses ln. In a node where every log is
log₂, say "ln". I checked the rest of the citation against the local copy: his n is our N, his N
is our q, the regime √n/N → c ≠ 1, and the measure P^n_N(λ) = dim E_λ/N^n of Sec. 1. The
Matsumoto–Hayashi Eq. (3) citation matches too: the bound (d²+2d)log(n+d)/(2n) and the
large-deviation lines.

### N8 (nit). The title overclaims slightly
"Cost needs exponentially many bosons" is proved for the Schur yield M_N; Remark (4) leaves other
bosonic observables open. Suggested: "Reading cost with the Schur yield needs exponentially many
bosons", or put the qualifier in the first paragraph.

## The two standards (attacker's view)
- **Elementary:** good apart from S2. The proofs of 1(a) and 1(c) are self-contained Schur-lemma
  arguments, and Fekete's lemma is proved inline.
- **From the Book:** the headline pair inf_n sup_N = E_C, sup_N inf_n = 0, with the single fact
  f^λ ≤ √N!, is the natural form, and the node ends with the required remark.

  Two concrete improvements:
  1. A Chernoff typical set in Statement 3 (S1).
  2. The A/B symmetry (N6), which removes the asymmetry of r_A and makes the threshold symmetric.

  Statement 1(b) is crude (2^{N−1} diagrams), but only an O(1/n) constant is at stake.

## What I checked, and how (own code, `scratch/attack-bo-limits/attack.py`)
Methods differ from the author's:
- f^λ by the Frobenius determinant N!∏(l_i−l_j)/∏l_i!;
- dim U_λ(q) by the Weyl product;
- s_λ(x) by branching one variable at a time (interlacing patterns, exact `Fraction`s), with
  p_λ = f^λ s_λ(x);
- an independent brute force by Jucys–Murphy joint eigenvectors on (ℂ^q)^{⊗N}, which give the
  type projectors.

Results (command: `bin/light -- .venv/bin/python scratch/attack-bo-limits/attack.py`):
- JM brute force against branching Schur, at (q,N) = (2,4), (2,6), (3,4), (4,4) with random
  spectra: max |Δp_λ| = 2.2·10⁻¹⁶.
- 1(a): exact for N ≤ 40; ratios as above.
- 1(b): Σ dim U² = binom(N+q²−1, N) exactly, and both inequalities of (bol-delta) hold for
  q ∈ {1,2,3,5,8,16,64}, N ≤ 30. At q = 1 they are equalities at N = 1.
- 1(c): error 1.2·10⁻¹⁵ (random A_0 ⊂ ℂ³, N = 4).
- Bell block L/n reproduces every number in Check (b) to 6 digits: 0.254135, 0.404286, 0.688805,
  0.842704 (n = 1); 0.734375 (n = 2, N = 40); 0.581658 (n = 3, N = 40); 0.084381, 0.295447,
  0.454618 (n = 4). Both bounds of St. 3 hold there.
- Generic pure blocks: Schmidt (4/5,1/5) and (9/10,1/10) for n ≤ 3, and (1/2,1/3,1/6) for
  n ≤ 3 (q up to 27), N up to 12. These satisfy:
  - 0 ≤ nS − L ≤ δ_N^S;
  - the upper bound min(S, log₂N!/(2Nn));
  - (bol-pure), with ε optimised over a grid.
- (bol-diag) along N = 1 + n²8^n for n = 1..10 (F2). The first n at which it beats the trivial
  bound log₂r_A = 1 is n = 4. So for the two-qubit ρ_s the sufficient statement has content only
  from 65 537 bosons on a 16-dimensional one-boson space; as the node says, no mixed level at
  n ≥ 2 is checkable.
- The author's script was not rerun: its output file `runs/bo-limits/check_bo-limits.txt` is
  dated at commit 56435e2, and I compared every quoted number against it and against my own.
  Apart from F2, the node quotes `runs/` correctly.
