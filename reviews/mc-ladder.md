# Review of mc-ladder — round 1
Reviewer: Claude Opus 5.5 (author: GPT-6.2 Astra)
Verdict: FIX NEEDED

No statement of the node is false. I checked every proof step, every citation against its local
copy by number, both preprints fetched this wave, and twenty numbers against `runs/`. Three major
issues remain. None of them is an error in a proof. They concern the strength at which two
preprints are cited, prior work the node does not name, and the worked example (c), which does not
do what the task asked.

## Blockers

None.

## Major issues

**M1. Statements 6 and 11: two preprints carry claims that are stated at the strength of
established results.**
- Statement 6 has two zero sets that rest on preprints: "in 2×2 the entire state space has
  `b = 0`", and so `b = 0` on an open set of entangled states. Statement 11 has `b_2 = 0`.
- These rest on Dong–Song–Ye–Adesso–Wang (arXiv:2611.40180v1, dated 30 Nov 2026) and Fang
  (arXiv:2610.00187v1, Sept 2026). Neither has been refereed.
- Dong et al. claim to settle a question open since Wootters 1998: `E_C = E_F` for every two-qubit
  state. Their acknowledgements say the proof of Theorem 1 was developed and checked with
  "OpenAI Codex (GPT-6 Astra)", the model family of this node's author. Agreement between the two
  is therefore weak evidence.
- Fang's Theorem 7 goes through his Theorem 1. That theorem rests on a third preprint, Dong, Gao,
  Ou, Yao, Zhou, arXiv:2606.17729v3, Theorem 3.14 (Fang, p. 3, lines after Eq. (13), and
  Remark 4). That preprint is neither local nor named in the node.
- The node does say "according to this preprint" and "These are cited results". It says so only
  inside the proof of Statement 6. The statement itself lists "all the families below" in one
  register, where Vidal–Dür–Cirac (refereed, 2002) stands next to a three-week-old preprint.
  Statement 11 says "Hence `b_2 = 0` here", with no qualifier. Downstream nodes and the account
  will read the statements, not the proofs.
- **Repair** (wording only):
  - In Statement 6, split the zero set into two parts: (i) proved here or in refereed sources
    (pure, separable, the Gurvits–Barnum ball, Vidal–Dür–Cirac, Matsumoto–Yura); (ii) "cited from
    unrefereed preprints" (Fang Theorem 7: Bell-diagonal states; Dong Theorem 1: all of 2×2).
  - Say once that the answer to "is `b` zero on an open set of entangled states?" is "yes in 2×2,
    if the Dong preprint is right; open in every other dimension".
  - In Statement 11, write "`b_2 = 0`, by Fang, Theorem 7 (preprint; it rests on arXiv:2606.17729,
    Theorem 3.14, not read here), and also by Dong, Theorem 1 (preprint)".
  - Add the dependence on arXiv:2606.17729 to "References fetched" as "not fetched".

  My own evidence is consistent with both preprints but proves nothing (see Checked, items 5–6).

**M2. Prior work: "`T` never outruns the on-site penalty" is strong superadditivity. The node
never says so.**
- For a pure ladder, the ladder identity turns the pointwise inequality
  `s(Ψ) ≥ Σ_j E_F(τ_j)` into `T ≤ Σ_j [S_j − E_F(τ_j)]`. The first inequality is the literature's
  *strong superadditivity* of formation: Audenaert–Braunstein, Eq. (7), local in
  `refs/audenaert-2003-strong-superadditivity-quant-ph-0303045`.
- So the brief's picture of binding ("what correlating Alice's sites gains beyond what it costs on
  site") is the averaged failure of strong superadditivity on copies of `ρ`. Every known zero set
  is proved exactly this way:
  - Vidal–Dür–Cirac, Eq. (16), is the pointwise inequality. Their Eq. (19) is the averaging step
    of the node's Statement 2.
  - Dong, Lemma 2 / Eq. (S23) and Theorem 1, is the same, for a qubit pair.
- The node's "Is this the natural form?" offers "the same plane prices every rung" as its own
  picture. That is Audenaert–Braunstein's dual: their Lemma 1 says strong superadditivity is
  subadditivity of the conjugate function under the Kronecker sum `X₁ ⊠ I + I ⊠ X₂`. Pomeransky
  (local, `refs/pomeransky-2003-strong-additivity-quant-ph-0305056`) shows that strong
  superadditivity for all states is equivalent to additivity for all states.
- None of these three is cited. Statement 2 attributes the free-part argument to Synak-Radtke and
  Horodecki, Eqs. (71)–(73). Those equations are the one-rung concavity step. Vidal–Dür–Cirac,
  Eq. (19), is the closer prior: the same two-block averaging.
- This is the "what is old must be called old" rule, on the subject the task calls embarrassing
  to get wrong.
- **Repair:**
  - Add a remark after Statement 3: the pointwise inequality `T ≤ Σ_j [S_j − Tr(Wτ_j)]` on all
    rays of `V^{⊗n}` is a per-state strong superadditivity. It certifies `b_n = 0` (from the
    identity in Statement 3). It is how Vidal–Dür–Cirac and Dong prove their zero sets. Whether it
    is necessary for `b_n = 0` is open.
  - Cite Audenaert–Braunstein (Eq. (7), Lemma 1), Pomeransky (main result), and Vidal–Dür–Cirac
    Eqs. (16) and (19), with the difference stated: those works treat all states, or a support
    condition; the node gives a per-state identity and equality cases.
  - Reword the novelty sentence in "Status and prior work" accordingly.

**M3. Worked example (c) does not do what the task asked, and its search could not have found
binding.**
- Task item 7(c) asked for "one two-copy example on a larger support where a numerical search is
  run for binding". The node takes a two-qubit Bell-diagonal state. For that state the answer is
  fixed in advance by the cited Fang Theorem 7, and by Dong for every 2×2 state.
- The searched family has one free parameter set: the 15 relative phases of a vector whose
  Bell-word amplitudes are frozen at `√(p_i p_j)`, Pauli-twirled. It contains the mean-field
  preparation (zero phases). A preparation with any other amplitudes is outside it. The node is
  honest about this ("Each trial prepares one orbit of vectors with fixed Bell-word amplitudes"),
  but the section title and the statement title ("Feasible two-copy search …") suggest more.
- As it stands, Statement 11 is a consistency check of a cited theorem, not a search for binding.
- **Repair**, one of:
  - (a) Run an unrestricted two-copy search on a support outside every known zero set. Candidates:
    a rank-2 or rank-3 state of two qutrits whose support meets neither the Vidal–Dür–Cirac
    condition nor the antisymmetric subspace, or the qutrit isotropic state of Fang Section 4,
    where only bounds are known. Use Hughston–Jozsa–Wootters ensembles of `K ≥ r²` atoms, many
    seeds, or the `al-*` solvers. Report the upper bound on `F_2`, two-sided numerical bounds on
    `E_F`, and what lower bound, if any, is available.
  - (b) If that is out of reach this round, retitle Statement 11 as a check on a case with a cited
    answer, keep the unrestricted check (I give one below, which the author may reproduce), and
    list the requested search under "Unresolved / failed" as not done.

## Minor issues and nits

1. **The dial table, last paragraph.** "The on-site excess exceeds the correlation at every nonzero
   dial setting in the table. The inequality for the entire continuous dial follows from
   Statement 9." Statement 9 gives only `excess ≥ T`. Strictness for all `t > 0` is not proved:
   strict excess would mean these preparations are not optimal, and Statement 9 does not exclude
   non-product optimal preparations. Write "at least". My grid (below) finds strict inequality
   numerically for `t ≥ 10⁻³`.
2. **Statement 2, natural form of condition 1.** Polarisation, as in the step "free-decouple",
   gives `M_a M_b† = δ_ab σ` for the coefficient matrices of a basis of `supp τ_j`. Hence
   `supp τ_j = (I ⊗ J)(ψ_σ ⊗ C^k)`, for a Bob isometry `J` and the canonical purification `ψ_σ`
   of `σ = (τ_j)_A`. In words: in a free minimiser each rung is one fixed pure pair, together with
   a register that only Bob holds, and all entanglement between rungs lives in Bob's registers.
   This explains why the counterexample in the QED step has exactly that shape. It also shows that
   Bob's rungs can stay entangled only when `V` contains a two-dimensional subspace of rays with
   one common Alice state that touch `W`. For the house disc and for generic supports there is no
   such subspace. Worth one sentence in the statement.
3. **Statement 3 is best stated as one identity.** For every preparation,
   `nE_F − ∫s dμ = ∫ (T − K) dμ` with `K = Σ_j [S_j − Tr(Wτ_j)] ≥ 0` pointwise, and `K = 0` exactly
   under conditions 1–2. The node has this identity in the step "mean-saving". As the statement
   itself, it gives everything in Statement 3 in one line. It is also the correct form of the
   brief's false lead (see "Who is right").
4. **Statement 1, the choice of leg.** The task asked when the two decompositions differ. Add the
   one-line answer: they agree whenever every rung state `τ_j` is pure (then `S(A_j) = S(B_j)`);
   they can differ only through mixed rungs, as in the Bell-basis example.
5. **Statement 4, QED step, last sentence.** The sequence `⌈n/2⌉` shows that subadditivity alone
   does not make `b_n` monotone. Say plainly that whether `b_n` can decrease in `n` for an actual
   `ρ` is open, and put it in "Unresolved".
6. **Elementary standard.** Statement 6 uses "asymptotic continuity" (Synak-Radtke–Horodecki) and
   "his Bures distance" (Nielsen) without definition. One clause each is enough, for example: the
   Bures distance is `D = 2√(1 − F)` with `F` the fidelity, Nielsen Eq. (10).
7. **Statement 8.** `J` is introduced as "the greatest decrease of Alice's entropy when she learns
   the outcome". Say "of a measurement on `R^n`", and that this is Koashi–Winter's `I←` with the
   measurement on the reference.
8. **Register.** The node is much terser than the house reference (`rebit/summary.md`). Several
   steps compress three arguments into one paragraph: "flag-limit" in Statement 5, the QED step of
   Statement 4, "house-letters". The dial is the one picture, and it would help to show it before
   the table. The opening paragraph mentions `T` before defining it.
9. **"References fetched".** Add the Dong et al. acknowledgement and Fang's dependence on
   arXiv:2606.17729 (see M1).

## Where the node disagrees with the brief: who is right

- **The lead "any atom of a preparation that beats mean field has `T > 0`" (task text, item 3).
  The author is right.**
  - The lead is false as stated. Mix a strictly cheaper preparation half-and-half with an optimal
    product preparation. The mixture is feasible, still saves half the gain, and puts mass 1/2 on
    atoms with `T = 0`.
  - The author's stronger example, an *optimal* preparation with `T = 0` atoms, is also right.
    Flag the two-copy saving state of Statement 5 against a pure product state. The word "both
    pure product" is forced to `T = 0`. Its existence input is Hastings with Shor, through the
    accepted `sh-reference`.
  - The true statement: with saving `g > 0`, `∫T dμ = g + ∫K dμ > g`. The strict inequality holds
    because `∫K = 0` forces `T = 0` almost surely (Statement 2). Moreover `T > K ≥ 0` on a set of
    positive probability.
  - The author's phrase "the precise requirement is that its mean total correlation strictly
    exceed its saving" is a correct *necessary* condition. "Precise" should be read as "the exact
    identity `g = ∫(T − K)dμ`", which is minor 3.
- **The free-part lead (the advisor's two-line argument) is correct.** Both arguments are in the
  node, the advisor's (convexity) and the author's (a supporting plane). Both are right.
- **The lead "product preparations cost exactly `n·E_F`"** is correct as a minimum over product
  preparations. The node rightly notes that an individual product preparation can cost more.
- **Statement 2: Alice's sites become independent while Bob's can stay entangled.** Verified.
  - The polarisation argument is complete. Condition 1 gives
    `Tr_{B_j} |e_a⟩⟨e_b| = δ_ab (τ_j)_A`, so `Tr_{B^n} P_Ψ` splits off `(τ_j)_A`. Iterating over
    `j` gives a product state on `A^n`, so `T = 0`.
  - The counterexample (`ρ = |0⟩⟨0| ⊗ I/2`, Bob in a random Bell basis) is correct. I recomputed it
    independently: mean exactly `ρ^{⊗2}`; Alice's on-site sum 0 and `T = 0`; Bob's `T = 2` bits.
  - Its degenerate look is forced, not accidental (minor 2).

## The two standards

**Elementary.** Undefined on the spot:
- "asymptotic continuity" and "Bures distance" (minor 6);
- "strong superadditivity" is needed and absent (M2);
- "Schmidt rank" is used without a gloss (acceptable: basic quantum mechanics).

Defined adequately: relative entropy (by formula), supporting matrix, rank-one measurement,
entanglement of assistance, "entanglement-breaking" (as a mixture of products), the Frobenius norm,
flags.

**From the Book.**
- Statements 2 and 3 should become one identity, `nE_F − ∫s = ∫(T − K)` with `K ≥ 0` pointwise
  (minor 3). The free part, mean field, the corrected lead and the equality cases then follow in
  one line each.
- Condition 1 has a structural form, "pure pair plus a register only Bob holds" (minor 2).
- The node's "same plane on every rung" should be presented as what it is, the Kronecker-sum plane
  of Audenaert–Braunstein. "Binding" is then the failure of strong superadditivity on copies,
  averaged over a preparation (M2). With that, the node's natural form is one sentence: *`b_n = 0`
  is certified by a single-rung supporting matrix whose sum over rungs lies below the leg entropy
  on `V^{⊗n}`; every known zero set is proved that way.*

## Checked (what I verified and how)

1. **Proofs, step by step.**
   - Statements 1–5 and 7–10 are complete as written.
   - Statement 5's two-copy formula I rederived by hand:
     `b_2(ω_p) = p² b_2(α) + (1−p)² b_2(β) + p(1−p)Δ`. With `F_2 = p²G(2,0) + 2p(1−p)G(1,1) +
     (1−p)²G(0,2)`, the coefficients of `E_F(α)` and `E_F(β)` collapse to `p` and `1 − p`.
   - The rational-`p` limit argument checks: the deviation is at most `|K − mu| log₂ d`, with mean
     at most `√(np(1−p))`.
   - Statement 6's bound `3δ log₂ d + 2g(δ)` is the sum of Winter's two bounds.
   - The dial algebra: `|u| = 1` because `c² = (1 − √(1−s²))/2`, and `⟨u, v⟩ = 2ac = s`.
2. **Citations, opened locally and found by number.**

   | Source | What I found |
   |---|---|
   | Winter, Corollary 4 | Matches: `E_F` gets `δ log d + (1+δ)h(δ/(1+δ))`; `E_C` gets `2δ log d + …`; `d` the smaller dimension. |
   | Nielsen, Eqs. (6), (7), (18), (19) | Eq. (18) is `(5 log d + 4 log d′)D + 2η(D)` for `D ≤ 1/e`, `η(x) = −x log x`, Bures `D`. Matches. |
   | Synak-Radtke–Horodecki, Prop. 4, Eq. (66) | Convex roof of a subextensive, asymptotically continuous function. Matches. |
   | Synak-Radtke–Horodecki, Eqs. (71)–(73) | Mixed and pure roofs agree for `E_F` by concavity. Matches. |
   | Vidal–Dür–Cirac, Theorem, Eqs. (11)–(12), Example 1 (Eqs. (7)–(10)) | Matches, within hypotheses: span{`|ii⟩`} satisfies (11). |
   | Matsumoto–Yura, Theorem 1, Corollary 2 | Cut `A = C^d`, `B = (C^d)^{⊗(d−2)}`, `E_F(ρ^{⊗n}) = n log₂(d−1)`. Matches the node's "one system against the rest". |
   | Gurvits–Barnum, Corollary 3 | `‖A − I/d‖₂² ≤ 1/(d(d−1))`. Matches. |
   | Hayden–Horodecki–Terhal, Theorem 1, Eq. (7) | Matches. |
   | Koashi–Winter, Theorem 1, Eqs. (2)–(3) | Matches. |
   | DiVincenzo et al., Eqs. (1)–(4) | Eq. (2) is the maximum, Eq. (3) the minimum. Matches. |
   | Verstraete–Popp–Cirac, p. 2 | Localisable entanglement: the maximum over local measurements on the other spins. Matches. |
   | Hastings, Theorem 1, Eq. (8); Shor, Theorem 1 | Numbers match. |
   | `rf-duality`, Statement 3 | Supplies `W`. |
   | `sh-reference` | "Derivation from the cited existence result" and companion Statements 1–2 match Statements 5, 7 and 10. |

3. **The two preprints fetched this wave.** I ran `pdftotext` myself on both PDFs.

   | | Dong et al., `refs/dong-2026-two-qubit-cost-2611.40180` | Fang, `refs/fang-2026-depolarization-2610.00187` |
   |---|---|---|
   | Identity | arXiv:2611.40180v1, 30 Nov 2026, 9 pp.; title, authors, abstract as stated. | arXiv:2610.00187v1, 17 Sep 2026, 17 pp. |
   | Theorem used | Theorem 1, Eq. (3): `E_F(ρ_{A₁A′:B₁B′}) ≥ E_F(ρ_{A₁B₁}) + E_F(ρ_{A′B′})` for qubits `A₁, B₁` and finite `A′, B′`. Eqs. (S23)–(S24) as cited; additivity with any partner and `E_C = E_F` derived in Section S1.4. | Theorem 7, Eq. (40): `E_C = E_F = W(2q_max − 1)` for every Bell-diagonal two-qubit state, via Proposition 6 and Lemma 5. |
   | Within hypotheses? | Yes: the node applies it to `ρ ⊗ ρ^{⊗(n−1)}`. | Yes: `H4` is Bell-diagonal, since `P_i/√2` are the Bell vectors up to phase. |
   | Note | AI-assistance note in the acknowledgements (M1). | Depends on arXiv:2606.17729, Theorem 3.14 (M1). |

4. **The author's tests.** `bin/light -- .venv/bin/python -B -m pytest -q -p no:cacheprovider
   test/mc-ladder`: **19 passed in 1.07 s**. They test mathematics:
   - full physical partial traces against the logical shortcut;
   - the exact value `2h(1/5)`;
   - the averaged Pauli orbit against `ρ^{⊗2}`;
   - a finite-difference gradient;
   - refusals.

   I did not rerun `src/mc-ladder/ladder.py`, since it would overwrite `runs/`. One test reruns
   the Bell search and compares it with the record, and it passes.
5. **Independent check 1**, `scratch/review-mc-ladder/check_ladder.py`, output in
   `check_ladder.out`. It shares no code with `src/`. It builds every atom as a physical vector on
   `A₁B₁A₂B₂` (16- or 64-dimensional), checks that the mean equals `ρ^{⊗n}` to `10⁻¹³`, and takes
   full partial traces.
   - Spot checks against `runs/mc-ladder/examples.json`. All 20 table entries (5 rows × free,
     `T`, excess, cost at `s = 0.6`) agree to 6 decimals, for example:

     | Quantity | Mine | `runs/` |
     |---|---|---|
     | Row `t/π = 0.0625` | 1.009838 / 0.010499 / 0.999339 | same |
     | Row `t/π = 0.25` | 1.468996 / 0.216520 / 1.252476 | same |
     | Three copies | 1.4069867808 = `3h(0.1)` | same |
     | Fair-bit swap-sign (cost, free, `T`) | (0.5, 1, 0.5) | same |
     | Bell-diagonal `2E_F` | 1.4438561898 | same |

   - Dense dial, 400 values of `t ∈ [10⁻³, π/4]`: minimum of cost − 2F(s) is 1.3·10⁻⁶ at
     `s = 0.6`, the smallest `t`, so the inequality is strict on the grid. Also positive at
     `s = 0.1, 0.3, 0.9, 0.99`: minima 7.2·10⁻⁶, 3.7·10⁻⁶, 9.1·10⁻⁸, 9.6·10⁻¹⁰. This supports
     minor 1 numerically; it is not a proof.
   - Bob-leg counterexample: mean exact; Alice's free part, `T` and cost are 0; Bob's `T` is 2.000.
   - On Bob's leg along the dial, `T_B = T_A` at every `t`, because the house rungs have
     `S(A_j) = S(B_j)` (minor 4).
6. **Independent check 2**, `scratch/review-mc-ladder/check_dong.py`, output in `check_dong.out`.
   This attacks Dong's Lemma 2 / Eq. (S23) in its smallest case, all four systems qubits, where
   both right-hand terms are exact by Wootters' formula:
   `S(A₁A′) − E_F(ρ_{A₁B₁}) − E_F(ρ_{A′B′})` over pure states of `C^16`, seed 20261211.
   - 5000 random states: minimum gap 0.472.
   - 24 local minimisations (L-BFGS-B, numerical gradient): minimum 4.2·10⁻¹¹ ≥ 0. Seven of the
     24 runs reach the equality cases (≤ 10⁻⁶). No violation found.
   - This supports the preprint in the case that Fang's and Dong's results share. It proves
     nothing.
7. **Independent check 3**, `scratch/review-mc-ladder/check_bell_general.py`, output in
   `check_bell_general.out`. An *unrestricted* two-copy search on the state of H4:
   - atoms `√(ρ^{⊗2})` times the columns of a `K × 16` isometry (every ensemble of `K` atoms
     arises this way), with `K = 16, 24, 32` and five seeds each;
   - Riemannian gradient descent with an analytic gradient (finite-difference check agrees to
     10⁻¹⁰ relative), QR retraction, at most 3000 steps;
   - result: all 15 runs end above the mean-field value `2h(1/5) = 1.4438561898`. They end
     between 9.8·10⁻⁹ and 4.2·10⁻⁵ above it (lowest 1.4438561995, `K = 32`, seed 1), and every
     run approaches it from above. No two-copy preparation cheaper than mean field was found.
     This is consistent with Fang's Theorem 7 and is numerical evidence only.
   - Unlike the author's family, this search lets the amplitudes vary. It still could not
     distinguish binding on a support where the answer is unknown, because none was searched
     (M3).
8. **Not checked.**
   - I did not verify the proofs inside the two preprints, or arXiv:2606.17729, which is not local.
   - I did not run a search on a support where binding is unknown (that is M3's request of the
     author).
   - I did not check `bo-limits` or `fd-ensembles` beyond the statements used.

# Review of mc-ladder — round 2
Reviewer: Claude Opus 5.5 (author: GPT-6.2 Astra)
Verdict: ACCEPT

No blocker remains, and no statement is false. M1, M2 and M3 are resolved, and so are minors 1–9
of round 1. The new material is correct: Statement 3a (both directions), the structure of a free
minimiser, and Statement 12. The minors listed below should be fixed without another round. The
most important is minor 1: the word "certified" overstates the lower half of the qutrit price.

## Round-1 findings

- **M1, resolved.**
  - Statement 6 now separates "direct argument or refereed source" from "conditional on unrefereed
    preprints". Every preprint-dependent sentence, including the 2×2 open-set claim, carries the
    qualifier in the statement itself.
  - Statement 11 carries the qualifier and names arXiv:2606.17729 Theorem 3.14. It also gives an
    independent proof of the one-copy lower bound. I checked that proof:
    `2|det M| = |z₀² − Σ zᵢ²| ≥ 2|z₀|² − 1`, then monotonicity and convexity of `F`, then Jensen.
  - The note on the AI-developed proof appears once, under "References fetched".
  - Fang's dependence is quoted correctly. His Remark 4 cites the constant for Eq. (30), and his
    Eq. (26) uses it. I read Dong–Gao–Ou–Yao–Zhou (local, 30 pp., v3, 25 Jul 2026), Definition
    2.11 (positive off-diagonal scaling) and Theorem 3.14 (a full-rank qubit state σ; a primitive
    σ-reversible generator that is PODS in an eigenbasis of σ; `α₂(L^{(n)}) = α₂(L)`). They match
    the node's plain-words description.
- **M2, resolved.** The node names strong superadditivity and cites, at the equations used:
  Audenaert–Braunstein Eq. (7), Lemma 1, Eqs. (8)–(9); Pomeransky Eqs. (33)–(34) and (46);
  Vidal–Dür–Cirac Eqs. (16) and (19). I checked each number against the local copies. Minor 2
  below adds one attribution.
- **M3, resolved.**
  - Statement 12 sets an unrestricted two-copy search on a full-rank two-qutrit isotropic state.
  - The reasons that no known theorem decides it are right. The support is the whole space, so
    tracing Bob out is the identity on Alice and the Vidal–Dür–Cirac condition fails. The state is
    not antisymmetric and not two-qubit. Fang's interval in Eqs. (65)–(67) and (72) has distinct
    endpoints.
  - The node says plainly "Finding no improvement proves nothing about the global minimum" and
    "Whether `b_2 = 0` at this state is unresolved".
- **Minors 1–9, resolved.** The dial inequality is now non-strict. The register structure is
  stated. The saving identity is in the statement. Mixed rungs are named as the only source of the
  difference between the two legs. "Is `b_n` monotone?" is listed as open. The Bures distance is
  defined and asymptotic continuity glossed. `I←` is named. A figure is added. Provenance is
  recorded.

## What is new, read closely

**(a) Statement 3a: `b_n(ρ) = 0` exactly when `Σ_j W^{(j)} ≤ s` on `V^{⊗n}`. True; both directions
are proved.**
- *Sufficiency:* integrate.
- *Necessity:* take the block supporting plane `H` of `rf-duality` Statement 3.
  - `H ≤ s ≤ Σ_j S_j` on rays, and `Tr(Hρ^{⊗n}) = nE_F`, which is the free roof (Statement 2). So
    `H` and `𝒲` are both supporting planes of the free cost at the full-rank `ρ^{⊗n}`.
  - Both touch, almost surely, every atom of a free-optimal ensemble.
  - The free cost is differentiable on rays. A singular value that opens is `O(|t|)` and
    contributes `o(|t|)`; on the rest of the spectrum a smooth cutoff gives the usual trace
    derivative. So `H − 𝒲` has zero value and zero derivative at each atom, and annihilates it.
  - The atoms span `V^{⊗n}`, so `H = 𝒲`.

  This is a clean proof, and shorter than the contact-equation route.

*Which plane, if not unique.* The question does not arise. The same differentiability argument at
`n = 1` with `rf-duality` Statement 4 makes the one-rung `W` unique, given `Tr(Wρ) = E_F` and
`V = supp ρ`. The node should say so where `W` is introduced (minor 3); "any supporting matrix"
reads as if there were a choice.

*Agreement with the two sibling drafts.* `mc-meanfield` Statement 6 and `mc-fluct` Statement 1
assert the same equivalence for the same normalised matrix. `mc-fluct` writes `H = W + e(W)I`,
`Tr(Hρ) = E_F`, which is the node's `W`. Both prove it by Pomeransky's contact equation on
products of contacts. The three agree.
- `mc-fluct` adds different targets on different sites.
- `mc-meanfield` adds the uniqueness statement and the Holevo–Shirokov example with no
  whole-space witness.

Ownership is not clear: three drafts by one author carry the same numbered theorem. I recommend
that `mc-ladder` Statement 3a own it, as the foundation node, and that the other two cite it and
keep only their additions. That is for the advisor (minor 2).

*Old or new.* The necessity direction is Pomeransky §IV at a fixed state: his Eqs. (39)–(46)
force the block plane to equal `H₁ ⊗ 1 + 1 ⊗ H₂` on the product of the optimal supports. The
siblings say so ("This is Pomeransky's product-witness argument …, rather than a new additivity
theorem"). `mc-ladder` mentions Eq. (46) only in the "Relation to strong superadditivity"
paragraph and in its change log ("One suggested open question has an answer"). That suggests more
novelty than there is. The proof route is new; the statement is Pomeransky's (minor 2).

**(b) A free minimiser is a set of fixed pure pairs times a joint state of Bob's registers.
Correct.**
- Polarisation gives `Tr_{B_j}|e_a⟩⟨e_b| = δ_ab σ`. Writing `e_a = Σ_l √λ_l |l⟩|v_{la}⟩` turns
  this into `⟨v_{mb}|v_{la}⟩ = δ_{ml}δ_{ab}`. Hence `|l⟩|a⟩ ↦ |v_{la}⟩` is an isometry, and `e_a`
  is the canonical purification of `σ` tensored with `|a⟩`.
- The atom lies in the tensor product of its rung supports: the local support projectors commute
  and each fixes it. Undoing Bob's isometries rung by rung leaves the pure pairs times one vector
  on the registers.
- The remark that every ray of a rung support of dimension at least two touches `W` is right:
  such a ray can enter a decomposition of `τ_j`, and both gaps vanish.

**(c) Statement 12.**
- *The upper certificate is exact, and I checked it with my own exact arithmetic* (sympy; no
  shared code). The nine vectors are the Hesse SIC:
  - `Σ Π_v = 3I`, and every distinct overlap is `|⟨v|w⟩|² = 1/4`;
  - each `(I + Π_v)/√6` has Alice spectrum `(2/3, 1/6, 1/6)`, entropy `log₂3 − 1/3`;
  - the equal mixture is exactly `(8/9)Φ + (1/72)(I − Φ)`.

  The author's checker `test/mc-ladder/test_certificate.py` does the same in exact arithmetic and
  verifies `2^k < 3^m < 2^{k+1}`. I verified that inequality with my own integer arithmetic too.
- *The lower plane is cited, and its source is weaker than "refereed result" suggests* (minor 1).
  Terhal–Vollbrecht prove `E(ρ_F) = co R_{1,d−1}(F)` (Theorem 1, Eqs. (21)–(23)). For `d = 3`, two
  steps are "by inspection of the figure": the claim that `R(F) = R₁₂(F)` (their footnote [8]:
  "Instead of a proof by inspection of the figure, one can give an entirely rigorous proof …
  unpublished") and the location of the hull ("Figure 2 indicates …"). Eq. (24) is labelled a
  conjecture for general `d`; at `d = 3` it is the computed hull.
  - What the certificate needs is only `s(ψ) ≥ 3⟨Φ⟩_ψ + log₂3 − 3` for every ray. Since
    `⟨Φ⟩_ψ ≤ (Σ√μᵢ)²/3` for Schmidt weights `μ`, and the line is increasing, this reduces to one
    inequality in two variables:
    `H(μ) ≥ (Σ√μᵢ)² + log₂3 − 3` on the probability simplex.
  - I checked it numerically on a 1200-step grid of the simplex, with refinements from four
    starts. The minimum is 0 to within 10⁻¹⁵, attained at `(1/3, 1/3, 1/3)` and `(2/3, 1/6, 1/6)`.
    It is never negative.
  - **Repair:** state the reduction, and either prove the inequality (a two-variable calculus or
    interval-arithmetic check) or say "the lower plane is Terhal–Vollbrecht's `d = 3` hull,
    established there by inspection of a figure and checked numerically here". Until then the
    one-copy price is exact on the upper side and cited on the lower side, not "certified" in the
    sense of `CLAUDE.md` rule 6. The value is not in doubt.
- *Bounds.*
  - `2[log₂3 − S(ρ)] = 1.4967416652`: I recomputed `S(ρ) = 0.8365916681`.
  - Fang's conditional lower bound, 2.4779088035: I reproduced it from the typeset Eq. (67)
    (page 11 rendered). Middle branch, since `c = 7/9 < c* = 0.80161`. `c₃ = 1/√2`, `z = 1/√8`,
    so Eq. (66) is `2r³ + 15r² − 8 = 0`, root 0.6984944229. Then
    `B₃ = log₂[2d(1+c)/(1 + c + (1−c)r²)²] + 3(1−c)log₂r = 1.2389544018` per copy.
  - Fang's `F(ρ) = 2 max Tr(ρΦ) − 1` (his Eq. (3)), so `c = 7/9` is right.
- *The search* (`src/mc-ladder/frames.py`, `runs/mc-ladder/frames.json`).
  - 21 runs. Every complex amplitude and weight is varied: the rows of `QL` with `Q` a free
    `k × 81` isometry, and conversely every `k`-atom preparation arises this way.
  - The node's 81², by `rf-duality` Statement 5(b), bounds the number of atoms an optimum needs.
  - All 9 table entries agree with the record, and the record's mean errors are ≤ 3.2·10⁻¹⁶.
  - Every non-product run stopped on its step budget. The 6561-atom runs took 24 steps. The
    product start is a critical point (gradient 7·10⁻¹⁶), so product starts never move, as
    `mc-fluct` predicts. The node states the budgets and draws no conclusion from the search, which
    is the right strength.
- *My own short search* (`scratch/review-mc-ladder/check_qutrit.py`, `check_qutrit_search.out`).
  - Hughston–Jozsa–Wootters frames with `K = 81` and `K = 100`; Riemannian descent with an
    analytic gradient; 1500 steps; random and perturbed-product starts; seed 20261211.
  - All six runs ended above mean field, by 0.017 to 0.034 bits. None had converged (gradient
    about 2·10⁻³).
  - This search is weaker than the author's. Like the author's, it finds nothing and proves
    nothing.

**(d) Statements 6 and 11:** see M1 above. Every preprint-dependent sentence is qualified in the
statement.

**(e) Prior work:** see M2 above.

## Minor issues and nits (fix without another round)

1. **Statement 12 and "Certified one-copy price".** The lower plane rests on Terhal–Vollbrecht's
   figure-inspected `d = 3` hull (their footnote [8]). Add the reduction to
   `H(μ) ≥ (Σ√μᵢ)² + log₂3 − 3` and prove it, or mark the lower half "cited, figure-based in the
   source; checked numerically". Reserve "certified" for the exact upper ensemble and the
   logarithm enclosure.
2. **Statement 3a: attribution and ownership.**
   - Say in the statement that the necessity direction is Pomeransky §IV, Eqs. (39)–(46), at a
     fixed state, and that what is new here is the proof route (uniqueness of the free-cost plane).
   - Drop "One suggested open question has an answer" from the change log, or qualify it.
   - Ask the advisor to make 3a the one owner, with `mc-meanfield` 6 and `mc-fluct` 1 citing it.
3. **Statement 2.** State that `W` is unique (normalised by `Tr(Wρ) = E_F`, on `V = supp ρ`), by
   `rf-duality` Statement 4 and the differentiability shown in 3a. Replace "any" accordingly.
4. **Statement 3, step "mean-saving".** "`T > Σ_j k_j`": `k_j` is no longer defined. Write `T > K`.
5. **Figure link.** `runs/mc-ladder/dial.svg` lacks the `../` that every other link in the node
   uses. Check that it renders.
6. **"References fetched", Dong entry.** "A referee from the other provider is examining it" is
   a process remark that will go stale. Remove it, or date it and name where the review lives.
7. **Statement 12, the search paragraph.** Add one sentence: the product preparation is a critical
   point (`mc-fluct` Statement 1), so product starts cannot move, and only the non-product starts
   test anything.

## The two standards (round 2)

**Elementary.** Met. The new notions are defined on the spot: isotropic state, the SIC vectors (as
an explicit list), the Kronecker sum, positive off-diagonal scaling and the logarithmic-Sobolev
constant (in plain words, in "References fetched").

**From the Book.** Met.
- Statement 3's one-line identity `g = ∫(T − K)` together with Statement 3a is now the natural
  form: a single plane on one rung prices every block, and binding is exactly a ray below that
  plane.
- The register structure of Statement 2 explains the counterexample.
- The remaining question of form is ownership, minor 2.

## Checked in round 2

- **Tests.** `bin/light -- .venv/bin/python -B -m pytest -q -p no:cacheprovider test/mc-ladder`:
  **23 passed in 6.7 s.**
- **Sources read by number.**
  - Terhal–Vollbrecht: Eq. (3), Theorem 1, Eqs. (21)–(24), footnote [8].
  - Fang: Eqs. (3), (26), (33), (65)–(67), (71)–(72); Theorem 8; Proposition 12; Remark 4.
  - Dong–Gao–Ou–Yao–Zhou: Definition 2.11, Theorem 3.14.
  - Pomeransky: §IV, Eqs. (33)–(48).
  - `mc-meanfield` Statement 6 and `mc-fluct` Statement 1.
- **My own computations** (in `scratch/review-mc-ladder/`, sharing no code with the author's):
  - `check_qutrit.py exact`: the exact SIC ensemble;
  - `check_qutrit.py numbers`: the integer enclosure, `S(ρ)`, and Fang's `B₃(7/9)`;
  - `check_qutrit.py tv`: the Terhal–Vollbrecht inequality on the simplex;
  - `check_qutrit.py search`: the short two-copy search.

  Outputs are in `check_qutrit_*.out`.
- **Not checked.** I did not verify the proofs inside the three 2026 preprints. I did not rerun
  `src/mc-ladder/frames.py` or `src/mc-ladder/ladder.py`, since they would overwrite `runs/`. I did
  not prove the Terhal–Vollbrecht inequality rigorously.
