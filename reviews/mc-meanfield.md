# Review of mc-meanfield — round 1
Reviewer: Claude Opus 5.5 (author: GPT-6.2 Astra)
Verdict: FIX NEEDED

No statement of the node was found false. Every numbered statement was checked step by step. Every
cited theorem was opened in its local copy. Two statements (2 and 5) and the node's examples for
Statement 1 were rebuilt with my own code. The two major issues are about wording and the strength
at which a result is marked. Neither needs new mathematics. A short round 2 should suffice.

**Statements of `mc-ladder` assumed** (draft, under review elsewhere): Statement 1 (identity (I)),
Statement 2 (free minimum `n·E_F`), Statement 3 (product preparations cost at least `n·E_F`;
definition of `b_n`), Statement 4 (`b = lim b_n = sup b_n ≥ b_2`, `E_C = inf F_n/n` via
Hayden–Horodecki–Terhal), Statement 5 (the flag formula; Statement 4 here re-derives its case
`p = 1/2`) and Statement 7 (averaging a preparation over site permutations). Accepted nodes also
used: `bo-lastparticle` St. 1, `rf-duality` St. 3, `fd-fock` "One particle trace", `bo-formation`
St. 1, `rb-formation`, `qb-formation`.

## Blockers

None.

## Major issues

**M1. The "explicit example" is a cited, unrefereed preprint. The node presents it as settled and
does not say in one place what is explicit and what is not.**
*Where.* The bullet "**A deterministic example is now available**" (line 302). Statement 5's
second paragraph ("For the preceding explicit channel Φ … This is an analytic lower bound for a
specified state"). The `dag.md` row ("the brief's 'no explicit example is known' is out of date").
*What is right.* I opened `refs/shou-2026-constructive-2609.23946/paper.pdf`. It is Shou and
Gorshkov, "A constructive violation of additivity of minimum output von Neumann entropy",
arXiv:2609.23946v2 (24 Sep 2026); the PDF metadata confirms title and authors. Thm. 1.1 is as
quoted: `k = 2^32` outputs, `d = 3·2^5268390106224805281791998` inputs, and Eq. (1.4)
`2H_min(Φ) − H_min(Φ⊗Φ) > 3/17179869184 = 3/2^34`, in natural logarithms (their footnote 1). The
hypothesis H3 needs more than Thm. 1.1: the gap must be witnessed at the Bell input. I checked
that it is. The gap (4.15) is Prop. 4.2 (every one-use output, Eq. (4.4)) combined with Prop. 4.3,
which evaluates `σ12 = (Φ⊗Φ)(|Ω_d⟩⟨Ω_d|)`, Eqs. (4.8)–(4.9). `|Ω_d⟩ = d^{-1/2} Σ_j |j⟩|j⟩` is in
the basis where `F` and the `U_j` are real (§3, Lemma 3.2), which is the `P` of H3. The two uses
are identical, so no flag is needed. I recomputed (4.17), (4.19), the noise budget and `L = 160`.
The conversion in Statement 5 is correct (see "Checked"). The chain "explicit channel → Bell
witness → specified state `ω = W(I/d)W^†` on `C^q ⊗ C^{dq}` → `b_2(ω) > 0`" is therefore
complete, **given** Thm. 1.1.
*What is wrong or missing.*
(a) The node does not say that Thm. 1.1 is taken on trust. The paper is an eleven-week-old preprint
whose proof (moment matching of permutation matrices, an ε-net bound (3.16), a damping term)
neither the author nor I have checked. The node's own Dong et al. paragraph carries exactly that
caveat ("no independent verification here"); Shou–Gorshkov, which overturns a lead of the brief,
needs it more.
(b) What is explicit and what is not is scattered over three places. Explicit: a closed-form
channel and hence a closed-form state `ω`. Not explicit: its matrices can never be written down,
and the optimal ensemble, `E_F(ω)`, `b(ω)` and the least violating dimensions are unknown. The
certified saving is `b_2(ω) ≥ g²/(4Ld²) = 2^(−1.054·10^25)` bits (my computation, `check_bell.out`).
The reader should see this number, which makes "explicit" nominal. The `1/d²` is intrinsic to this
route: the Bell ray has weight at most `1/d²` in any ensemble of `I/d²`.
(c) Shou–Gorshkov §1 says deterministic polynomial-time constructions came first: Lovitz–Wu
arXiv:2608.25961 and Zhen–Zhu–Chen–Wang arXiv:2608.31081, both August 2026 (not fetched). The
correct update to the brief is: "no explicit example was known until August–September 2026; since
then preprints give deterministic constructions and one closed-form channel (Shou–Gorshkov
Thm. 1.1); none is refereed".
*Repair.* Put "conditional on Shou–Gorshkov Thm. 1.1 (preprint; read here: the statement, the
Bell-input form of Props. 4.2–4.3, the parameter arithmetic of (4.15)–(4.19); its §3 estimates not
checked)" into Statement 5's second paragraph and the bullet. Add one paragraph "What is explicit"
with (b) and (c), with the bound's exponent written to a `runs/` file. Adjust the `dag.md` row and
the headline sentence accordingly.

**M2. Elementary standard: three notions are used without being defined on the spot.**
REVIEWER.md makes each one a major issue, though each needs only one line.
- *Strong subadditivity* (Statement 7, step 1). It is the key inequality there ("strong
  subadditivity applied after adjoining the classical record") and is only cited (Ruskai Eq. (3)).
  State `S(XYZ) + S(Y) ≤ S(XY) + S(YZ)`, or the equivalent concavity of `S(a|A)`, which is how it
  is actually used.
- *Vector model* and *matrix model* (§"Vector against matrix"). One sentence each: the variables
  are `N` components of a vector, or the `N²` entries of a matrix, with the symmetry acting on the
  vector index or by conjugation.
- *Exchangeable* ("the exchangeable-state bound", Status paragraph). Say "permutation-invariant".

## Minor issues and nits

1. **Statement 1: a better constant from an accepted node, and one statement instead of two.**
   `bo-lastparticle-sharp` (accepted, `dag.md`; Statement 4 of `nodes/bo-lastparticle-sharp.tex`)
   gives the same exact-mean rounding law with `e_k ≤ min{2, (2+√2)(r−1)k/N}`. Applied as in step 3
   with `r = d²`, `N = n`, the constrained error becomes `‖h‖_∞ (2+√2)(d²−1)k/n`. That is linear in
   `k`, and better than both displayed bounds, including the unconstrained `4d²k/n`. The
   unconstrained statement then follows by minimising over `γ`, since `min_γ f_cvx(γ) = min f`.
   CKMR Thm. II.7 can stay as a cross-check.
2. **Statement 1, "Closest result": call the old old.** The unconstrained finite-`n` bound is a
   two-line corollary of Christandl–König–Mitchison–Renner Thm. II.7, quoted correctly (half trace
   norm, `ε = 2d²k/n`, so `4d²k/n` in the full norm). The constrained bound is CKMR Lemma II.5
   (purification into `Sym^n(C^d⊗C^d)`) followed by `bo-lastparticle`. "Statement 1 gives its
   fixed-`k` finite-size version" reads as a claim of novelty; say it is a direct consequence of
   those two results. On Raggio–Werner (read in the local OCR): Thms. II.3–II.4 are as described.
   The zero-temperature step is the node's own remark, not theirs. The item of theirs nearest to
   fixing a one-site mean is Thm. II.6, the variational problem over empirical means of one-site
   observables. It concerns empirical means, not the expected marginal, and is not the same
   statement; name it and say so. Fannes–Spohn–Verbeure: the abstract says "KMS and the limiting
   Gibbs states", and nothing more can be claimed. The node is honest here.
3. **Statement 5's proof uses `E_F(WσW^†) = min` over input ensembles of `σ` of the mean
   `S(Λ(P_v))`** (every ray in a decomposition lies in the range of `W`; MSW Thm. 1 proof). The
   identity is stated only in the paragraph before the bullets. Make it step 0 of the proof, for
   `ω` and for `ω^{⊗2}` (with `W⊗W`).
4. **Statement 6.** The supporting plane is unique: `rf-duality` Statement 4 gives uniqueness for
   a cost differentiable at every ray, and step 2 proves exactly that for the entropy. Say "the
   plane". The local Holevo–Shirokov 2608.27363 shows that supporting planes on the whole of `A⊗B`
   can fail to exist at degenerate states. One sentence citing it explains why everything here
   lives on `V = supp ρ`, and why Pomeransky's theorem is used only on `V1⊗V2` (his own remark
   before (45)).
5. **Dictionary.** `dictionary.tex` calls the supporting matrix a *witness* `W` with `e(W) = 0`
   and contact set `𝒞(W)`. The node uses `H` and `W_0` for it, and `W` for an isometry. Use the
   dictionary names and rename the isometry (for example `J`).
6. **Statement 7, step 3: attribution.** "Every mixture of the minimiser images has `E_C = E_F`"
   is MSW Example 5, Eq. (14), for *all* unital qubit channels in their normal form, not only
   dephasing. Say the step is theirs. Their Example 6 (depolarising channels, via King) is another
   state-specific case of the same mechanism, if wanted.
7. **Statement 6 as "the general criterion".** At fixed `n` it is an equivalence, so it covers
   every additive case trivially. What it adds is that the certificate is forced to be `Σ_j H_j`
   (Shor §6, Pomeransky §IV). Two suggestions:
   - Read `H` as the mean-field potential, the Lagrange multiplier of the rung constraint. The
     statement then reads "mean field is exact at `n` sites iff no block ray beats the summed
     potential", which is the natural form.
   - Say explicitly that the stronger condition (strong superadditivity on `V`) covers the
     entanglement-breaking, antisymmetric and Dong two-qubit cases, but not the state-specific
     minimum-output-entropy case.
8. **"Which truncations obey Statement 1?"** The last two sentences (replicated preparations,
   "additional constraints") are hard to parse. Either say precisely that the `L`-replica reading
   is linear in `Ψ^{⊗L}` while the constraint fixes only the mean of `P_Ψ`, so the problem is not
   of the form of Statement 1, or cut them.
9. **Opening paragraphs.** Give the verdict on the user's conjecture in one sentence. Suggested:
   "Yes, in this sense: for some states the many-copy energy density is strictly below the
   mean-field value. The reason is that the interaction `−T` is not an average of a fixed few-site
   observable (Statement 2). The gain already appears at two sites, so no large number of sites is
   needed." The sentence "The parameter taken large in this conclusion counts sites" conflicts with
   "already at `n = 2`" (line 509).
10. **§"Vector against matrix".** Open with the verdict ("nothing beyond a representation
    identity"). Write the pair operator as `Σ_i a_i b_i`, as `fd-fock` does. Say that `Ω_s`
    corresponds to the constant function on rays (`Tr P = 1`); that is the plainest way to state
    Statement 8. Consider demoting Statement 8 from a numbered statement. Its content (an identity
    plus Hastings' merging of equal unitary choices) is correct and stated at its true strength.
11. **Fukuda–King–Moser.** The one-use threshold is in the definitions of `d_min`, `n_min` (the
    display whose last line is (2.15)), not in (2.15) itself. Nit.
12. **Finite checks.** The "separate rational-matrix check of Statement 5" is a test in
    `test/mc-meanfield/test_checks.py`, not a separate script. Its noise-budget check compares only
    `388/2^128 < 3/2^35`, not the inequality `2h₂(η) + 4η·32 ≤ 388η`. I checked the latter
    (`386.885η`); add it to the test.
13. **Raggio–Werner paragraph.** Pressure, equilibrium state, inverse temperature and tracial
    reference are statistical-mechanics words a basic-quantum-mechanics reader may not know. Either
    give each a clause or shorten the paragraph to the zero-temperature statement.
14. **`dag.md` row.** Its "depends" list omits `bo-lastparticle`, `rf-duality`, `fd-fock`,
    `bo-limits`, `in-ecost` and `in-msw`, all used by the node (advisor's file).

## The two standards

**Elementary.** Notions used without being defined on the spot: strong subadditivity; vector model
and matrix model; exchangeable (M2). Also borderline: the statistical-mechanics vocabulary of the
Raggio–Werner paragraph (minor 13). Everything else needed is defined where it is used: Reed–Muller
codes as truth tables of low-degree polynomials, parity checks, the finite de Finetti theorem in
words, the convex envelope, trace norms with their factor, channel, minimum output entropy, adjoint,
Choi matrix, Holevo quantity, entanglement-breaking, unital, strong superadditivity, Pinsker's
inequality, Schur yield. "Contact" and "condensate" are dictionary terms. There is no picture. For a
node in the register of `rebit/summary.md`, Statement 2 deserves one: eight rungs, a three-rung
window that looks the same in both states, and Alice's leg as four bits against eight.

**From the Book.** Statement 2 is the best thing in the node. It is short, exact (zero error, not
"within ε") and sharp: exactly the 14 four-rung sets supporting a codeword of weight four tell the
states apart. Statement 5 is the second-best. One first-order perturbation, inserting the Bell ray
with weight `2a − a²`, converts a Bell witness into a certified formation saving with the constant
`g²/(4Ld²)`. The proof is half a page. For Statement 1 I would make the changes of minors 1 and 2:
one constrained statement with the linear constant from `bo-lastparticle-sharp`, and the
unconstrained one as its corollary. For Statements 6–7 I would make the change of minor 7: the
mean-field-potential reading, which turns the list of additive classes into "three ways of proving
that no block ray beats the summed potential".

## Where the node disagrees with the brief's leads: who is right

1. *Mean field at a fixed one-site state with a single power `γ^{⊗n}`* (task, item 1). **The node is
   right; the lead is false.** `h = −Z⊗Z`, `γ = I/2`: the single power gives 0, the mixture of the
   all-0 and all-1 strings gives −1, at every `n`. My SDP over all `n`-qubit states with every Pauli
   marginal fixed to zero gives −1.00000000 for `n = 2…5`. The true limit is the convex envelope
   `f_cvx(γ)`.
2. *"No explicit example is known"* (task, item 3). **The node is right, with the qualifications of
   M1.** The lead was right until August 2026.
3. *"The interaction `−T` is among all sites at once and of order `n`"* as the reason mean field
   fails. **The node refines it correctly.** The cost is linear in the law and nonlinear in each
   conditional ray. Statement 2 shows `T` is invisible to every window of fewer than `D` rungs.
   Statement 3 shows that uniformly sampled fixed-order truncations lose all binding in the limit.
   Positive binding needs no large blocks: `b_2 > 0` suffices, and pairs repeated forever keep it.
4. *Vector against matrix.* **The node is right to give it no theorem.** The lead's premise
   ("matrix models do not have a product-state limit") is contradicted by the only source on disk,
   Yaffe's abstract, which derives classical limits for vector **and** matrix models.
5. *"Random states of a subspace are the obvious candidate"* for Statement 2. **The node's choice is
   better.** Codes give exact equality of marginals with zero error.

## Checked (what I verified and how)

**Proofs, line by line.**
- Statement 1:
  - Step 1: averaging over permutations.
  - Step 2: CKMR Thm. II.7, with its convention `‖A‖ = ½ tr|A|` stated before Thm. II.2, so the
    doubling is right.
  - Step 3: CKMR Lemma II.5, then `bo-lastparticle` St. 1 with `r = d²`, `N = n`. This gives
    exactly the displayed `2k(k−1)(d²−1)/(n+d²−1) + 4d²k(k−1)/(n−1)`, with exact mean. Tracing
    out the auxiliary keeps the mean and contracts the norm.
  - The counterexample, and the slot-order example (`−n/(n−1)`).
- Statement 2, all four steps:
  - the dimension of the Reed–Muller code and its self-duality;
  - minimum weight `2^{m−t}` by the `(u, u+v)` induction;
  - diagonal, uniform marginals below weight `D`;
  - the systematic form and the Hadamards on non-information rungs, giving amplitudes
    `2^{−n/2}(−1)^{(uG)·v}`.
- Statement 3:
  - the informationally complete sign measurement: reconstruction operators `±d_A²B_a`, trace norm
    at most `d_A^{5/2}`;
  - the random-order prefix and the telescoping bound `C(k,2) log₂M/(n−k+1)`;
  - Pinsker in bits; the entropy bound `g_D(v)` (Winter's argument, re-derived);
  - the concavity and convexity steps; `e^S_{n,k} ≥ F_k/k`.
- Statement 4: the flag identity, and the four-sector formula
  `2E_F(ω) − E_F(ω^{⊗2}) = ¼δ(α) + ½Δ + ¼δ(β)`.
- Statement 5, every step:
  - the supporting plane at `I/d` and contacts;
  - `Q_i = Λ*(−log τ_i)` with `S(Λ(P_v)) ≤ ⟨v|Q_i|v⟩`, equality at `v_i`, `Q_i v_i = W_0 v_i`,
    `0 ≤ Q_i ≤ L`;
  - the filtered ensemble has mean `KRK + (2a−a²)P/d² = R`;
  - the constant term `2F`, the linear term `−4aF/d²` (via `Q_{ij}u_{ij} = Hu_{ij}`), and the
    quadratic term at most `2La²/d²`;
  - optimum at `a = g/(2L) ≤ 1`, giving `g²/(2Ld²)`;
  - the noise step (`S_min` cannot decrease; Bell reading increases by at most
    `2h₂(η) + 4η log₂q`);
  - the Choi construction of `W`.
- Statement 6: the integration direction; the contact equation, including at zero singular values
  (`O(t² log t)`); necessity via products of optimal rays spanning `V^{⊗n}`.
- Statement 7: the three mechanisms, each against its source.
- Statement 8: against `fd-fock` "One particle trace in Fock notation" (`(Σ_i a_i b_i)K = ℓ Tr₁K`).
- "On the circle": the house-disc claims.

**Sources opened and found as quoted:**
- CKMR Thm. II.7, Lemma II.5, norm convention.
- Brandão–Harrow Thm. 2, Eq. (74).
- Raggio–Werner Thms. II.3, II.4, II.6 (pp. 984–987, OCR).
- Hastings Thm. 1, Eqs. (6)–(12).
- Shor 2003 Thm. 1 (i) MOE additivity, (iii) `E_F` additivity, §6, §9 for (iii)→(i).
- Pomeransky §IV Theorem, Eqs. (33)–(34), and §III (31). It is state-specific, as the node uses it.
- MSW (quant-ph/0206148, the right paper: "Remarks on additivity of the Holevo channel capacity and
  of the entanglement of formation") Thm. 1 Eq. (7), Thm. 3, Example 5 Eq. (14).
- Vidal–Dür–Cirac theorem, Eqs. (11), (12), (16), (20)–(21).
- Ruskai Eq. (3) (strong subadditivity) and Thm. 3 Eq. (16) (Klein).
- Matsumoto–Yura Lemmas 1–3, Prop. 2, Thm. 1, Cor. 2.
- King Thm. 1 Eq. (6). Shor 2002 Thms. 1–2.
- Fukuda–King–Moser Prop. 3 (`d_min < 3.9·10⁴`, `n_min < 7.8·10³²`, `ΔS_max > 9.5·10⁻⁶`).
- Brandão–Horodecki Thm. I, Eqs. (10)–(12), `c₀ = 1333`.
- Aubrun–Szarek–Werner Thm. 1, Prop. 3.
- Belinschi–Collins–Nechita Thms. 1.2, 6.3 (183).
- Leung–Lovitz–Nechita–Wu v2 Prop. VI.1 (`k = 182`, `477/10⁶`).
- Dong et al. Thm. 1 Eq. (3): located only; its proof not checked.
- Shou–Gorshkov as in M1.
- The Yaffe and Fannes–Spohn–Verbeure abstracts.

**Own code** (`scratch/review-mc-meanfield/`; no code shared with the author; outputs in the
matching `.out` files):
- `check_codes.py` (Statement 2). Builds the codes by the `(u|u+v)` recursion, not by the author's
  monomial truth tables. Builds both eight-rung states as full vectors in `(C²⊗C²)^{⊗8}` (65 536
  amplitudes), with the logical Hadamard as a 4×4 unitary on whole rungs. Results:
  - Every 1-, 2- and 3-rung marginal (whole rungs, `4^k`-dimensional) agrees between the states and
    equals `((|00⟩⟨00|+|11⟩⟨11|)/2)^{⊗k}`; largest entry deviation `1.1·10⁻¹⁶`.
  - Exactly 14 four-rung marginals differ: the supports of the 14 weight-4 codewords. The threshold
    `D = 4` is sharp.
  - Alice: `S(A^8) = 4` and `8`, `Σ_j S(A_j) = 8`, so `T = 4` and `0`.
  - RM(2,5): size 65 536, minimum weight 8, self-dual, every coordinate fair; 2000 random 7-subsets
    (seed 20261211) all project onto; `T = 16`.
- `check_bell.py` (Statement 5). A Pauli channel with `p = (0.55, 0.05, 0.1, 0.3)`, where the roof
  at `I/2`, an optimal ensemble and `W_0 = S_min·I` are exact. Results:
  - the contact identity holds exactly;
  - the inserted ensemble has mean `I/4` for all 21 values `a ∈ [0,1]`;
  - actual mean entropy minus the step-3 bound has maximum `2.2·10⁻¹⁶`, with equality at `a = 0`.
  For a random 3→3 channel (seed 7), the first inequality of step 3 (entropy ≤ cross-entropy
  reading) holds on 200 filtered rays; worst `−7.7·10⁻⁷`. In 60-digit arithmetic:
  - Shou's `n = 1756130035408268427264000` and `3n − 2 = 5268390106224805281791998`; `4k = 2^34`;
  - (4.17) left side `0.8027 > 3/4`;
  - noise budget `386.885η ≤ 388η < g₀/2 = 1.26·10⁻¹⁰`; `L = 160`;
  - `log₂` of the Statement 5 bound `= −1.0537·10^25`.
- `check_graph.py` (Statement 1 examples and `runs/`):
  - complete-graph ZZ densities by full diagonal spectrum (`n ≤ 10`) and by magnetisation (all
    `n`);
  - SDP (cvxpy/Clarabel) for the constrained ferromagnet, `n = 2…5`: −1.00000000 each;
  - slot-ordered example `−n/(n−1)` for `n = 2, 4, 6, 8`.

**Numbers spot-checked against `runs/mc-meanfield/checks.json`, recomputed independently:**
`−1/255` and bound `1/8` at `n = 256`; `−1/63` and `32/63` at `n = 63`; `−1/7` at `n = 8`;
code size 65 536, minimum weight 8, `T = 16` for `m = 5`; `T = 4` for `m = 3`.

**Author's tests and script:**
`bin/light -- .venv/bin/python -B -m pytest -q -p no:cacheprovider test/mc-meanfield` gives
5 passed in 0.9 s. They test mathematics: closed forms, brute-force enumeration through 8 sites, an
independent affine-function construction of the 8-letter code with every 1-, 2- and 3-rung entry,
domain refusals, and exact algebra of the Bell insertion. The script's functions, imported without
writing, reproduce `checks.json` exactly. The data file is unchanged (byte compare).

**Not checked:**
- The proofs inside Shou–Gorshkov §3 and Prop. 4.2 (the ε-net bound (3.16), the trace bound
  (3.15)), Dong et al., Leung et al., BCN, ASW and Brandão–Horodecki. I checked only their
  statements and the parameters quoted.
- The Raggio–Werner proofs (OCR text only; page images not inspected).
- CKMR's own proof.
- The statements of `mc-ladder` (assumed, listed above).
- Fannes–Spohn–Verbeure and Yaffe (abstracts only on disk), and the two August 2026 deterministic
  constructions named in Shou–Gorshkov §1 (not fetched).
