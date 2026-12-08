# Task: revise the accepted node `fd-fock` to meet the two standards — wave 2

Read `waves/wave-02-tasks/_author-common.md` first and follow it.

`nodes/fd-fock.tex` (yours, GPT-6.2 Astra) was **accepted** by Claude Opus 5.5
(`reviews/fd-fock.md`); its mathematics is not in question. Because it is on the main line, a further
reader from a third provider (Muse) read it for the two standards only:
`reviews/fd-fock-standards.md` — **Standards: FIXES NEEDED**, 28 items on the elementary standard and
5 on the statement from the Book. Act on that review.

**What to do.**
1. **Book shape (§2 of the review), items 1–3 and 5.** Reorganise around the one finite decomposition
   `End(Sym^N V) = ⊕_{ℓ≤N} Λ^{N−ℓ} A_ℓ` (Λ the lift, `A_ℓ` the matrices with `Tr_1 K = 0`), orthogonal
   for the trace inner product, with `s_N` sending each summand onto `H_ℓ` and the polarised identity
   `∫ conj(s_ℓ(K_ℓ)) s_k(K_k) dν = δ_{ℓk} c_ℓ Tr(K_ℓ† K_k)`. **Prove** the orthogonality of the summands
   (for example from `Tr_1 Λ K = c K` when `Tr_1 K = 0`; find and prove the constant) — do not assert it.
   State the roof result as a named corollary (an isometric embedding for the uniform norm, with left
   inverse "restrict to pure states"), put the mean-square counterexample right after it, and move the
   `L²`-density step to just before the completion. Define the harmonic vectors by `Tr_1 K = 0` and give
   "no pair can be annihilated, `(Σ_i a_i b_i)K = 0`" as a displayed, proved equivalence.
2. **Item 4 (the sphere, all charges).** Do not claim it as proved. Either state it precisely as a
   cited literature input (Aschieri–Ruba–Solovej, thesis Ch. 4, Prop. 4, Eqs. (2.12)–(2.13): the measure
   σ on the unit sphere, the `(p,q)` symbol `F_K(z) = ⟨z^{⊗p}|K|z^{⊗q}⟩`, `c_{p,q} = p!q!/((p+q)!D_{p+q})`,
   charge zero recovering ν) — check the equation numbers in `refs/` — and name it as a future node; or
   prove it in house style. The closing remark "Is this the natural form?" must then be earned, as in
   item 5.
3. **Elementary items (§1, items 1–28).** Make every notion the argument needs readable for the stated
   reader: `L²(ν)` in probability language, the norms, density, completeness, `V̄` and
   `u⊗v̄ ↔ |u⟩⟨v|`, the `ℓ = 1` case worked (identity versus swap; traceless matrices) for both hinges
   (`Σ a_i b_i = ℓ Tr_1` and the permutation count giving `c_ℓ`). Use the review's suggested repairs
   where they are right, but **keep the node lean**: a definition is one or two sentences where it is
   used, not a course. Items you judge wrong or not worth the length: say which and why in the closing
   "Changes after the standards reading" remark.
4. Do not weaken or change any statement's truth. Keep `test/fd-fock/check_fd_fock.py` passing and extend
   it to check the orthogonality of the decomposition at `r = 2, 3`, `N ≤ 3`, and the constant in
   `Tr_1 Λ K = c K`.

Write only `nodes/fd-fock.tex`, `test/fd-fock/`, `scratch/fd-fock/`. Compile the node alone in
`scratch/fd-fock/` without warnings. No commits. Reply in 5–15 lines: the new structure, which review
items you applied or declined, the check output.
