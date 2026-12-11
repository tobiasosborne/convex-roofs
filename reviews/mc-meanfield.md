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

# Review of mc-meanfield — round 2
Reviewer: Claude Opus 5.5 (author: GPT-6.2 Astra)
Verdict: ACCEPT

Both major issues and all fourteen minors are resolved. Minors 6 and 13 are only partly resolved,
and what remains of them is listed below as nits. I read the new material as closely as in round 1
and found no false sentence. Every claim about a 2026 preprint that I could check against its local
PDF is stated correctly. The tests pass (6 passed, 0.91 s). The saved data and the figure are
exactly what the author's functions produce.

## Round-1 findings

**M1 (preprint status; what is explicit).** Resolved.
- The opening now rests "mean field fails" on Statement 4 alone, through the refereed theorems of
  Hastings and Shor. Statement 4 opens with "Unconditionally".
- The Shou–Gorshkov bullet and Statement 5 are both marked conditional on Thm. 1.1 and
  Props. 4.2–4.3. They say what was read (the statements, the Bell input, the arithmetic of
  (4.15)–(4.19)) and what was not (the §3 estimates).
- The new paragraph "Conditional example and what is explicit" says everything round 1 asked for:
  - the state is given by formula, but its matrices cannot be assembled;
  - its optimal ensemble, `E_F`, `b` and the least dimensions are unknown;
  - the certified saving is stated as a number;
  - the factor `d^{-2}` is forced by the mean constraint (Bell weight `p ≤ 1/d²`).
- The two August papers have been fetched. My check of the sentences about them is under "New
  material".

**M2 (three undefined notions).** Resolved.
- *Strong subadditivity* is stated as `S(XYZ)+S(Y) ≤ S(XY)+S(YZ)`, with the three-copies-of-a-bit
  example. Both sides are 2 bits, as claimed. The step that uses it follows.
- *Vector model* and *matrix model* each get a one-line definition with a two-component and a 2×2
  example.
- *Exchangeable* means invariant under every permutation of the sites. The example is the fair
  mixture of `01` and `10`: it is permutation-invariant and its sites are dependent.

**Minors.**
1. Resolved. Statement 1 now has the single error `min{2,(2+√2)(d²−1)k/n}`. The transfer from
   `bo-lastparticle-sharp` Statement 4 is correct:
   - hypothesis H1 there needs `N ≥ 2` and finite `r`; here `V = C^d⊗C^d`, so `r = d²`, and
     `N = n`;
   - the rounding law has the exact mean, so the purified marginals are a mixture with mean `γ`;
     the constrained case and the zero error at `k = 1` (`e_1 = 0`) follow;
   - the partial trace over the auxiliary copy contracts the trace norm, and
     `|Tr h(A−B)| ≤ ‖h‖_∞‖A−B‖_1`;
   - the case `n = k = 1` is trivial because `f` is then linear.

   Minimising over `γ` gives the unconstrained bound. CKMR's `4d²k/n` is kept only as a comparison.
2. Resolved. The text now calls Statement 1 "a direct consequence" of CKMR and `bo-lastparticle`.
   Raggio–Werner Thm. II.6 (empirical means) is distinguished from a prescribed expected marginal.
   The zero-temperature step is the node's own, and its bound `log d/β` per site is right: entropy
   per site lies in `[0, log d]`.
3. Resolved. The new step `p5-s1` pulls ensembles back along `J`, for one use and for two, with the
   range argument. It cites MSW Thm. 1 for the correspondence.
4. Resolved. "The unique normalised witness `W`" now follows from `rf-duality` Statements 3–4 and
   differentiability. Holevo–Shirokov Prop. 3 is cited for the absence of a witness on the whole
   space, and it is quoted correctly (see "New material").
5. Resolved. The node uses the dictionary names `W`, `e(W) = 0` and `𝒞(W)`, and the isometry is
   now `J` throughout.
6. Partly resolved: MSW Example 5 is credited. The remaining wording point is nit 1.
7. Resolved.
   - `W` is read as the mean-field potential, the Lagrange multiplier for fixing the rung state.
   - The text says "mean field is exact at `n` sites precisely when no block ray costs less than its
     expectation of `Σ_j W_j`".
   - The stronger support condition (entanglement-breaking, antisymmetric, Dong) is separated from
     the minimum-output argument at mixtures of minimisers.
8. Resolved. The "Which truncations" paragraph now says precisely why replicas do not fit
   Statement 1: the reading uses `∫P_Ψ^{⊗L}dμ`, while the constraint fixes `∫P_Ψ dμ`.
9. Resolved. The opening paragraph gives the verdict in three sentences. The conflicting sentence
   about the large parameter is gone.
10. Resolved.
    - The section opens with the identity "invariant Bell vector = constant function on rays".
    - Statement 8 writes `Σ_i a_i b_i` and the constant `1/√s`.
    - The author kept Statement 8 numbered and gave a reason. Demoting it was optional.
11. Resolved. The text now points to the definitions of `d_min, n_min` before FKM Eq. (2.15).
12. Resolved.
    - The test now evaluates `2h₂(η)+128η` itself at 125 digits. I get `386.885390082 η` too.
    - The Finite-checks text calls it a test, not a separate script.
13. Partly resolved: "pressure" is gone. The rest is nit 2.
14. Resolved in the node's front matter. All six missing dependencies are listed, plus
    `in-definetti`. The `dag.md` row is the advisor's: see the end of this review.

## New material

- **Statement 5, the certified number.** I recomputed it from the node's constants:
  - `E = 3·272·350·q(q−1) − 2 = 5268390106224805281791998` with `q = 2^32`, as in Shou–Gorshkov
    (4.19);
  - with `g = 3/(2^35 ln 2)`, `L = 160` and `d = 3·2^E`, `B = g²/(4Ld²) = 2^{−(2E+70)}/[640(ln 2)²]`;
  - `640(ln 2)² = 307.49 < 512`, so `B > 2^{−(2E+79)}`, and
    `2E+79 = 10536780212449610563584075`, as stated;
  - `log₂ B = −10536780212449610563584074.264…`, which matches the node's `−1.05367802124496105636·10^25`
    to all 21 digits, with 0.74 bit to spare over the dyadic bound;
  - the proof of `ln 2 < 3/4` from `e^{3/4} > 1 + 3/4 + 9/32 > 2` is correct.
- **Lovitz–Wu** (local PDF; arXiv v2, 5 Oct 2026).
  - Thm. 4.8 and Cor. 4.9: under `Δ_{k,t} > 0`, for every sufficiently large `M`, the O'Donnell–Wu
    algorithm yields in polynomial time a channel with `H_min(Φ ⊗ Φ̄) < 2H_min(Φ)`.
  - The text extraction drops the conjugation bar in (171), but `Δ_{k,t}` (29) is defined with the
    maximally entangled state, and their §1 (twice, and again in §1.3) says all these constructions use the conjugate pair.
    "With its conjugate" is right.
  - "Output and rank parameters" fits `k` (output dimension) and `t` (the relative dimension of the
    Stinespring subspace).
  - Remark 4.10 says the algorithm has no explicit threshold and that the numerical value comes from
    a separate random tail estimate (Thm. 4.13). The node says exactly this.
  - In passing: their proof of Cor. 4.9 cites "Theorem 4.3", which is their Proposition 4.3. This is
    their typo and does not affect the node.
- **Zhen–Zhu–Chen–Wang** (local PDF; v1, 31 Aug 2026). Thm. 2.1 matches the node:
  - `K ≥ 2` and rational `η > 0` with `log K > 2(3+η)²`;
  - `N' = N + o(N)`, `K` permutations, and a channel `M_{N'−1} → M_K` with a real Stinespring
    form;
  - a deficit at least `(log K − 2(3+η)²)/K` nats;
  - "no explicit numerical value of `N_0`".

  The node renames `η` to `δ` and converts to bits correctly.
- **Holevo–Shirokov Prop. 3** (local text) is quoted correctly: the state
  `ρ = ½|Φ⁺⟩⟨Φ⁺| + ½|01⟩⟨01|` has rank two and no supporting functional. I also checked the claim
  myself with Wootters' formula toward `σ = |10⟩⟨10|`. The ratio `(E_F(ρ) − E_F(ρ_t))/t` is 14.8,
  48.5, 155, 490 and 1551 at `t = 10^{-2}, …, 10^{-6}`. It grows like `t^{-1/2}`, so the slope is
  infinite and no affine minorant touches at `ρ`. The node may keep its "not verified here", or say
  "checked here numerically". Disclosure: the paper says Prop. 3 was obtained with the help of
  Claude Fable 5, a model of my own provider.
- **Dong et al.**
  - The acknowledgement reads "using OpenAI Codex (GPT-6 Astra) to help develop and check the proof
    of Theorem 1". The node's paraphrase is accurate.
  - "Under separate project review" is true: `waves/wave-06-tasks/referee-dong.md` is running
    according to the log, and its report (`explore/two-qubit-cost/referee.md`) does not exist yet.
- **Preprint markers.** I grepped every use of a 2026 source. Leung et al. (l. 296), Lovitz–Wu and
  Zhen et al. (l. 297), Shou–Gorshkov (ll. 298, 313; in the Finite checks "remain conditional"),
  Holevo–Shirokov (l. 417) and Dong et al. (l. 481) are each marked where they are used. The
  bibliography lines are unmarked, which is fine. No other 2026 preprint is used.
- **Figure** `eight-rung-window.svg`.
  - I compared it with my round-1 rebuild (`check_codes.out`), which built the full `4^8` vectors.
    Every 1-, 2- and 3-rung marginal of the code state and of the flattened state is `(I/2)^{⊗k}`
    on the logical rungs, and 14 four-rung marginals differ. Alice's full entropy is 4 and 8 bits.
    The figure shows eight rungs, a shaded window of three, the upper rail as Alice's, and
    "4 bits" and "8 bits". All of this agrees.
  - Its colours are all palette tokens (`--c-ink`, `--c-ink-2`, `--c-accent`, `--c-accent-tint`),
    in League Spartan, with a `viewBox`.
  - The path `runs/…` without `../` follows the rule in `print/FORMAT.md` (relative to the
    repository root) and matches `mc-ladder` and `rb-real`.
- **Code and data.**
  - I read `src/mc-meanfield/check.py` and `test/mc-meanfield/test_checks.py`.
  - The sharp bound is `6(2+√2)/n`, which is `(2+√2)(d²−1)k/n` at `d = k = 2`; at `n = 256` it is
    `0.0800206303681`, as stated. CKMR's bound is `32/n`.
  - Importing the author's functions (without running `main`, which writes `runs/`) reproduces
    every field of `checks.json` and the SVG byte for byte. Both files are unchanged before and
    after my runs (md5).

## Minor issues and nits

1. **MSW attribution, l. 464.** MSW reach Eq. (14) by additivity of the Holevo capacity (their
   Thm. 3) at the equal mixture, then extend it to every mixture of the two minimiser images by
   the roof. They do not use additivity of the minimum output entropy, which is what the sentence
   "give the following conclusion … If a channel `Φ` has additive minimum output entropy …"
   suggests. Suggested: "MSW, Example 5, Eq. (14), prove `E_C = E_F` for every mixture of the two
   minimiser images, through capacity additivity (their Thm. 3). The same follows from additive
   minimum output entropy: …".
2. **Raggio–Werner paragraph, l. 83.** "Inverse temperature", "reference state", "auxiliary space"
   and "equilibrium states" still have no plain clause. One clause would do: "at inverse
   temperature `β` one minimises energy minus entropy`/β`".
3. **Figure, optional.** The two rows are drawn identically. Nothing shows which four rungs receive
   the Hadamards (the non-information positions). Marking them, for example with an open circle,
   would show what differs between the two states while the window stays the same.

## Checked (round 2)

- Every new or changed sentence on Shou–Gorshkov, Lovitz–Wu, Zhen et al., Holevo–Shirokov and Dong
  et al., against the local PDFs and text files.
- The `bo-lastparticle-sharp` hypotheses and Statement 4 against Statement 1.
- My own exact and 80-digit recomputation of `E`, `2E+79`, `log₂ B`, the noise budget and the
  `n = 256` bound: `scratch/review-mc-meanfield/check_round2.py` and `.out`.
- A Wootters-formula check of Holevo–Shirokov Prop. 3 (same script).
- Regeneration of `checks.json` and the SVG from the author's functions.
- `bin/light -- .venv/bin/python -B -m pytest -q -p no:cacheprovider test/mc-meanfield`: 6 passed.

## Not checked

- Shou–Gorshkov §3, Lovitz–Wu's and Zhen et al.'s proofs, and Dong et al.'s Theorem 1. The node
  marks all of these as conditional or cited.
- I did not rebuild the PDF/HTML print of the node, so the figure's rendering is checked only
  against `print/FORMAT.md`'s rules.

**For the advisor (outside the node).**
- The `dag.md` row should say that the unconditional `b ≥ b_2 > 0` is Statement 4, and that the
  specified state of Statement 5 is conditional on Shou–Gorshkov Thm. 1.1 and Props. 4.2–4.3. The
  author's last bullet asks the same.
- The accepted fragment `nodes/bo-lastparticle-sharp.tex` still titles its Statement 4 "draft".
