# Review of mc-bosons — round 1
Reviewer: Claude Opus 5.5
Verdict: ACCEPT

No statement of the node was found false. The two qualifications of the brief are correct, and so
is the corrected rounding. Every number checked was reproduced by my own code, which shares nothing
with the author's (`scratch/review-mc-bosons/`). What remains are minor issues: wording at true
strength in Statement 8, two clashes of notation, rates that are left implicit, and a proof in
Statement 7 that is hard to read. They can be fixed without another review.

**What the node relies on from `mc-ladder` (a draft).** Only notation: the total correlation
`T(Ψ) = Σ_j S(A_j) − S(A^n)` (from the brief), the binding `b_n = E_F − F_n/n` (mc-ladder
Statement 3), and a pointer to "the binding question" (Statement 5 of this node). No proof step
of mc-bosons uses a theorem of mc-ladder. The value `F_n = nF(|x|)` on the house disc, used in "On
the circle", is also mc-ladder Statement 9. It follows independently from the accepted bo-limits,
Statement 5 together with `F_n ≤ nE_F` (see m5). The node stands even if mc-ladder were rejected.

## Blockers

None.

## Major issues

None.

## Minor issues and nits

m1. **Statement 8 at its true strength.** Read without the zero lower bound, the run's d = 8
"computation" looks like evidence about additivity. It is not. At each N ≤ 4 the file computes
three things: (i) the pair weight 1/28 of the uniform mixture of alternating `2N`-tensors (a count
of subsets); (ii) that Alice's slot permutations act on one alternating column by their sign, and
by sign^n on n columns, so that only one-dimensional types occur; (iii) the resulting levels, which
are therefore 0. Nothing is minimised: zero is the lower bound, and the construction attains it.
"Through N = 4" is exactly the range 2N ≤ d in which the construction exists, so it is the
theorem's range, not data. The content is a **one-site** fact, `L_N^S(α_d) = 0` for `N ≤ d/2` while
`E_F(α_d) = 1`, lifted to n sites by independent columns. The node does say "The calculation
distinguishes no pair of asymptotic costs", but the sentence "This tests a candidate family for
non-additivity of formation" should go. In its place, say what the fact does show: no
formation bound of the bo-formation type can say anything before `N > d/2`, so any rate must depend
on the dimension (compare `δ_k(q)` in `B_{N,k}`). That is the true and useful content. Also say
that nothing was computed for `N > d/2`, where the alternating construction no longer exists.

m2. **Notation clashes.** (a) The space is calligraphic `𝒦_{N,n}` and the minimum is `K_{N,n}`. In plain
text and in speech they are the same letter. Rename the minimum (for example `Σ_{N,n}`, or
`K^{sum}_{N,n}`). (b) In Statement 7, step p7-s3, `H(p) = Σ_i √(w_i p_i)` is an overlap. Elsewhere
in the node (Statement 2, the exact loss paragraph) `H(p)` is Shannon entropy. Rename the overlap.

m3. **Rates left implicit.** Statement 3 says "explicit rates" but stops at "take `k = ⌊√N⌋` …
both error bounds now vanish". Display the result:
`nE_F − K_{N,n} ≤ n[(q²−1) log₂(⌊√N⌋+1)/⌊√N⌋ + ((1+1/√2)(r−1)+1) log₂q /√N]`, and the same plus
`δ_N(q^n) ≤ (q^{2n}−1) log₂(N+1)/N` for `J`. Then **remark** that at n = 1 this is
`O(log N/√N)` uniformly in the eigenvalues. That improves the cube-root corollary of the accepted
bo-formation (its Eq. (bof-rate), `O((log N/N)^{1/3})`), and the improvement comes only from the
accepted sharpening of bo-lastparticle. It deserves a sentence, and the advisor should know of it.

m4. **Citation precision.** (a) Statement 3, QED: `log₂ binom(s+d²−1, s) ≤ (d²−1) log₂(s+1)` is
in bo-formation, Corollary (uniform rate), step ⟨1⟩1, not in bo-schur, Statement 1, which gives
only the first inequality. (b) "The block argument of bo-formation": name it, as bo-formation
Statement 1, Eq. (bof-block) and step ⟨1⟩4 (the precise bound before the minimum). (c) Statement 3
uses `q` in place of `d_A` through bo-limits, Statement 1(c,d). Say so there, as Statement 2
already does. (d) bo-lastparticle's first statement is unnumbered in its file ("Keep the last
particle"). "Statement 1" is fine, but give the equation (bolp-mean). (e) The resolution of the
identity by condensates is fd-fock, Lemma on finite symbols, Eq. (fdf-moment), or bo-lastparticle,
Eq. (bolp-resolution). Name one equation.

m5. **"On the circle".** "The full-space limit also equals `nF(|x|)` here" has no citation. The
route through accepted nodes only is bo-limits, Statement 5 (`E_C = F(|x|)`), with `F_n ≤ nE_F`.
That gives `nF ≤ F_n ≤ nF`.

m6. **Statement 7, proof p7-s2/p7-s3: readability.** The certificate is correct as far as I can
check, and I reproduced both values to 8 digits by an SDP (below). But the reader is asked to
follow, in about ten sentences: averaging over flips and site exchange, parity blocks, grouping by
`(U, V')`, the affine extension of `D`, the sign rules for `a, b, c`, and an integral comparison of
even and odd parity sums. Two repairs, either is enough. (a) State the certificate first, as one
display: "`D = a + bU + cV'` is diagonal in the logical X basis, `E ⪯ D` on the relevant space,
and every feasible state has `⟨D⟩ = H²`; hence the level is at least `2(1−H²)/9`, and the
constructed vector attains it." Then give the three checks as numbered sub-steps. (b) Or move the
derivation to an appendix, and keep in the statement's proof the duality sentence and the table.
Say also, in one line, why compressing `h/3` to the columns gives `uv/9`: the expected overlap of
two random subsets of sizes `u` and `v` among 3 slots is `uv/3`.

m7. **Statement 4: say why the columns matter.** Step p4-s2 ("the raw joint mean is `ρ̃^{⊗n}`")
uses the fact that the joint marginal of **one particle from each column** equals the one-row
marginal `ρ^{⊗n}`. This holds because each column is symmetric on its own. On the whole-row space
it fails: particles from different rows are not a row. Write that sentence. It is the exact place
where the smaller space is needed, and it explains why the corrected procedure is a
**column-space** theorem. (I checked the general formula
`E⊗P_{z_j} = Σ_S t^{|S|}(1−t)^{n−|S|} Γ_S ⊗ (I/r)^{⊗S^c}` on random states of `𝒦`; see Checked, (c).)

m8. **Statement 2: say why the sandwich needs the columns.** The lower half of the sandwich,
`S(σ) ≥ N Σ_j ⟨M^{(A_j)}⟩`, is false on the whole-row space. At N = 3, n = 2, an Alice-pure
vector of `Sym³(C²⊗C²)` lying in type (2,1) at both sites, times its copy for Bob, lies in
`ℋ_{3,2}`. It has `S(σ) = 0` and `N Σ_j ⟨M_j⟩ = 2` (my run, below). One sentence with this example
would show the reader that the bound `0 ≤ ⟨I⟩ ≤ δ_N(q^n)` is a property of `𝒦` and not of the
operator.

m9. Nits. "All the following comparisons are finite" (Statement 3) means "all quantities are
finite minima". Say that, or drop it. In Statement 4, "At `k = 1` the error is zero" refers to the
true error, not the displayed bound (which is positive at `k = 1`). Say "the left side vanishes at
`k = 1`". In Statement 1, the proof of the creation-operator description is in step s1, but the
statement itself does not mention creation operators. Add half a sentence to the statement:
"`𝒦_{N,n}` is the sector with exactly N bosons at each site of the Fock space over `⊕_j V`."

## Where the node disagrees with the brief: who is right

- *"Which condensates `Ψ^{⊗N}` lie in the smaller space (the product `Ψ`)."* The node is right:
  for `N ≥ 2` precisely the products (the swap test at each site, step s2, is correct). At `N = 1`
  the two spaces coincide, so every row lies there. This is a trivial but true qualification.
- *"A several-site form of the last-particle rounding giving mixtures of product condensates."*
  The node is right that the literal form fails. The column state
  `½ Σ_{ab} (−1)^{ab} |a⟩^{⊗N}|b⟩^{⊗N}` is feasible for `ρ = I/2` (row marginal `I/4`).
  Contracting the other particles against `|+⟩` leaves a row with coefficient matrix of Schmidt
  rank 2: I reproduced this at N = 2, 3 (singular values `(1/√2, 1/√2)`). The corrected procedure
  (measure each whole column with the condensate measurement, then apply the local correction by
  `G = (tρρ̃^{-1})^{1/2}`) is proved. I checked every step: Chiribella, Thm. 3, Eq. (13), read
  locally, is a diamond-norm bound `≤ 2kd/M`, so spectators are allowed; the raw mean is
  `ρ̃^{⊗n}`, which I checked exactly; `G` sends `ρ̃` to `ρ`; and the deficit
  `E(1 − |⟨w,z⟩|²) ≤ 2(1 − Tr G²ρ̃) = 2r/(N+r)`. The displayed rate
  `2nrk/N + 2√(2nkr/(N+r))` follows. It is a square-root rate, worse than the one-site linear
  rate of the sharpening. The node does not claim otherwise.
- *"The site-wise level tends to `n·E_F`."* The advisor was right, for both readers on the column
  space. But the proof does not need Statement 4 at all, because `K_{N,n} = n L_N^S(ρ)` exactly and
  `J` is squeezed by the operator sandwich. The node's proof is the short one.
- *"Does the smaller space avoid the exponential number of bosons?"* For the sum reader, yes: any
  `N(n) → ∞`. For the joint reader, no: the cap of bo-limits, Statement 1(a) applies on every
  state. Its sufficient exponent improves from `log₂ r + 2 log₂ q` to `2 log₂ q`, against the
  necessary `2E_F`. The node is right and says which wins.

## The two standards

**Elementary.** No notion is used undefined. Permutation type, `f^λ`, copy space and Kronecker
coefficient (as multiplicity `g`) are defined on the spot. The `CP^{r−1}` model and the large-spin
limit are named once, in passing. "Diamond norm" is avoided by "even with spectators entangled with
the column", which is enough. The exception in register is Statement 7's proof (m6).

**From the Book.** The natural statement is the opening of Statement 3 with the sandwich of
Statement 2. On the column space, the summed level is **exactly** `n L_N^S(ρ)`, and on every state
the joint reading is within `δ_N(q^n)` of the summed one. So the column Bose system computes mean
field (`nE_F`), the whole-row system computes `F_n`, and **the difference of their limits is
exactly `n b_n`**. The node says this, but only as the last sentence of Statement 3. I would make
it the headline: put the sentence "the two Bose systems differ in the limit by exactly the binding
energy" at the top of the file, beside the 5/24 against 1/3 example. The proof is already the short
one, and Statement 4 is needed only for the classical-field Statement 5. The exact loss formula
`H(p) + Σ p_ν log₂ g_ν` (after Statement 2) is a nice small addition. The novelty paragraph
correctly calls the representation inequality old (Christandl–Mitchison, Eq. (37) and
Proposition 1, which I checked in `refs/`).

## Checked (what I verified and how)

All code is in `scratch/review-mc-bosons/` and shares no code with `src/mc-bosons/`. Characters
are computed by the Murnaghan–Nakayama rule (beta-sets) and dimensions by the hook formula.
`rep.py` checks both against column orthogonality for N ≤ 6. Type projectors are built as dense
matrices `(f/N!) Σ χ(π) P(π)`. Each command is `bin/light -- .venv/bin/python -u -B
scratch/review-mc-bosons/<file>`.

1. **The operator inequality of Statement 2, rebuilt as matrices** (`opineq.py`, `opineq.json`).
   I took two sites of dimensions (2,2) at N = 2, 3, 4, 5, (2,3) at N = 3, 4, and (3,3) at N = 3.
   The summed and joint labelled yields commute (`‖[·,·]‖ ≤ 4.4e-16`). The least eigenvalue of
   `I_{N,2}` is ≥ −8.1e-16 in every case (0 up to rounding), and the largest is 2/3 at N = 3,
   0.7925 at N = 4 and 0.9288 at N = 5. I got the joint block multiplicities `g` exactly, from
   integer traces of products of projectors, and every occurring block has `f^ν ≤ f^{λ_1}f^{λ_2}`.
   My block lists for two qubit sites at N = 2, 3, 4 (4, 6 and 16 blocks) are identical to the
   author's `operator_blocks_a_b_joint_g_dimension_ratio`. I also checked the proof: on a fixed
   tuple of local types, `[ν]` embeds in `⊗_j[λ_j]`, so `f^ν ≤ ∏ f^{λ_j}` on every joint block.
   The condensate bounds follow from the bo-schur deficit (Statement 1, step ⟨1⟩2) with the signs
   as written.
2. **The column-space sandwich** (`columns.py`, `columns_a2.py`, seed 20261211). On `𝒦_{3,2}` with
   `V = C²⊗C²` per site, I used 340 states: random mixed states, products of column condensates
   with skewed Schmidt profiles, superpositions of product condensates, and random pure states.
   The least margin of `S(σ_A) − N Σ_j⟨M_j⟩` was `+1.4e-2`, and of `N⟨M_J⟩ + log₂ Σ dim U^{C⁴} −
   S(σ_A)` it was `+0.49`. Both are ≥ 0 as claimed. On `ℋ_{3,2}` the first inequality fails by 2
   bits (m8).
3. **The numbers 5/24 and 1/3, and the other rim values** (`levels.py`). I computed the type
   probabilities on the condensate from my own projectors, for Bell sites at n = 2. At N = 3 the
   joint value is 0.2083333333 = 5/24 and the sum 0.3333333333 = 1/3. At N = 4 the joint value is
   0.3176691896 = 5/128 + (45/256) log₂3 and the sum 0.5082707033 = 1/16 + (9/32) log₂3. At rim
   population 1/5 and N = 3 the joint value is 0.1621333333 = 304/1875 and the sum
   0.2133333333 = 16/75. At rim population 1/5 and N = 4 the joint value is 0.2569659154 and the
   sum 0.3451284401, which agree with the file's 9112/390625 + (57582/390625) log₂3 and
   16/625 + (126/625) log₂3. The output is in `levels.out`; I stopped the run before its N = 4 SDPs.
   By hand, from the dimensions of the copy spaces: at N = 3 for `C⁴`, (2,1)
   has weight 40/64, so the joint value is (5/8)/3 = 5/24. For `C²` the weight is 1/2, so each
   site gives 1/6. I also derived `Y_3` and `Y_4` of Statement 7 by hand from character sums; they
   agree.
4. **The interior point** `x = 1/2, z = 0, N = 3`, by an SDP (cvxpy/Clarabel, default tolerances)
   on my own logical-word model. The observables are the word diagonals of Alice's projectors (Bob's
   copy kills the off-diagonal entries), and the constraint is the one-row marginal `ρ^{⊗2}`. I got
   `L_3^S(ρ^{⊗2}) = 0.05857105`, `J_{3,2} = 0.05910169`, `K_{3,2} = 0.06366100`. The node's
   rational brackets are `[0.05857105, 0.05857106]` and `[0.05910168, 0.05910169]`, and
   `(3−√5)/12 = 0.06366100`. All agree, and the strict ordering holds. At a second point,
   `x = 0.8, z = 0.3`, I also find `L < J < K` (0.13464803 < 0.13556490 < 0.16690392). At
   `x = z = 0` all three are 0, as stated.
5. **The two counterexamples** (`columns.py` (b)). At N = 1 the spaces coincide, by their
   dimensions. The CZ column state is feasible and leaves a retained row of Schmidt rank 2 at
   N = 2, 3.
6. **The corrected rounding** (`columns.py` (c)). I checked the exact raw mean of the full-column
   measure-and-prepare channel, using `D_N∫P^{⊗N}⊗P dν = (D_N/D_{N+1})Π^{(N+1)}`. On the CZ state
   it equals `ρ̃⊗ρ̃`, and on random states of `𝒦` it matches the subset formula of m7 (N = 2, 3). I
   checked the remaining steps by hand, as listed under "who is right".
7. **The alternating column** (`columns.py` (d)), at `d = 4, N = 2` and `d = 6, N = 3`. The pair
   marginal is supported on `∧²` with one nonzero eigenvalue. Exchanging two pairs fixes the column.
   `Tr(π σ_A)` is the sign of π (for example `(2,1) ↦ −1`, `(3) ↦ +1`). So the levels are 0, as
   stated. I did not build `d = 8` explicitly; that run is the same argument (m1).
8. **The author's run and tests.** `bin/light -- .venv/bin/python -B -m pytest -q test/mc-bosons`
   gives 17 passed in 0.75 s. I re-ran a copy of `src/mc-bosons/check.py` with only its output path
   changed. Its output is identical to `runs/mc-bosons/exact.json` except for the commit field
   (`author_rerun.json`). The tests compute characters by the Frobenius/Vandermonde formula and read
   only the persisted file, so they are independent of the generator, apart from the contract test
   that checks the refusals.
9. **Spot checks of the node against `runs/`** (more than five): 5/24, 1/3, the two N = 4 Bell
   expressions, 304/1875, 16/75, the interior brackets, `(3−√5)/12`, the pair weight 1/28, and the
   ambient dimensions 4/4, 10/9, 20/16, 35/25. The last I also counted in my own run.
10. **Citations, read locally.** Chiribella, Thm. 3, Eq. (13) (diamond norm,
    `≤ 4(1−√(d^{(M−k)}/d^{(M)})) ≤ 2kd/M`) and Eq. (6) at `k = 1` (mean `tX + (1−t)I/r`).
    Christandl–Mitchison, Eqs. (21), (22), (37) and Proposition 1. Christandl–Schuch–Winter,
    Lemma 6 (the alternating extension `P_k/d_k`), Theorem 2 (`E_C ≥ log₂(4/3)`), Eq. (11), and
    Yura's d = 3 remark below it. bo-schur, Statements 1–2. bo-formation, Statement 1 and the
    opening formula for `L_3^S(ρ_s)`. bo-lastparticle-sharp, Statement 4 (`e_k ≤ min{2,
    (2+√2)(r−1)k/N}`, accepted per `dag.md`). bo-limits, Statements 1(a)–(d), 2, 3, 4(i)–(iv) and 5.
    The bound `δ_N(q^n)/n ≤ (1/2n) log₂(2e(1+q^{2n}/N))` follows from 1(b) as written. fd-fock,
    Lemma on finite symbols. Every use is quoted correctly, apart from the misattributions in m4.

**Not checked.** I did not check the Keyl–Werner and Christandl–Doran–Kousidis–Walter pointers in
the novelty paragraph (they carry no weight). I did not check Statement 5's uniform approximation
beyond the kernel computation `(r−1)/(k+r)`, which is right. In Statement 7 I did not check each
sub-claim of the parity argument (the sign rules for `a, b, c`, and maximality of the even–even
average) line by line. Its conclusion agrees with my SDP to 8 digits at that point. I did not run
an SDP over the whole disc at N = 4.
