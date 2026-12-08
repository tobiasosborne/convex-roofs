# Task: revise the accepted node `bo-lastparticle` to meet the two standards — wave 2

Read `waves/wave-02-tasks/_author-common.md` first and follow it (you are the author for this
revision, a fresh Claude Opus 5.5; the node was written by GPT-6.2 Astra).

`nodes/bo-lastparticle.tex` was **accepted** (`reviews/bo-lastparticle.md`); its mathematics is not in
question. A further reader who had not seen it read it for the two standards only:
`reviews/bo-lastparticle-standards.md` — **Standards: FIXES NEEDED**. Act on it.

1. **Book: pure input first.** State and prove the construction for a unit vector Ψ
   (v(z) = (I ⊗ ⟨z;M|)Ψ, z with density D_M‖v(z)‖², w the ray of v(z)), and get mixed Γ by mixing
   over a pure decomposition, using linearity of both identities and convexity of e_k. Check that the
   law is the same as the accepted one, and that the mixed step is complete (the error bound for a
   mixture must follow from the bounds for the parts: say why). Delete the conditioning machinery
   this makes unnecessary.
2. **Examples.** Work the opening qubit example to its end (w is the mirror image of z; mean squared
   height 1/3 = θ₂; e₂ = 4/3; why one does not measure both qubits, |00⟩). Give the small case of
   Chiribella's bound (one qubit, Bell pair: 1 against 4(1−1/√2)). Check every number yourself and
   add it to `test/bo-lastparticle/`.
3. **One parameter.** Present the bounds with x = r(k−1)/(N−1) as the headline (e_k ≤ 2(x+√x), k ≤ N;
   e_k ≤ 6kx, k < N) **only as a corollary**: keep the sharp forms (`eq:bolp-fixed`,
   `eq:bolp-growing`, with θ_N) as proved statements, because `bo-formation` uses Statement 1 as it
   stands. Keep Statement 1 a statement containing the mean identity and these bounds, and keep every
   `\label`. Verify the corollary's constants.
4. **Closing remark:** add that the third entry of the combined minimum holds only for k < N; state the
   Dicke-state evidence precisely (k = N/2 tested only at N = 8, unless you test more — do so cheaply
   if you can, under `bin/light`). The suggested route to the k/N order goes in as a clearly marked
   idea, not a claim, unless you prove it.
5. Use the dictionary's diamond and trace norms instead of redefining them; remove the stale
   "Proposed dictionary entries" paragraph; apply the line-level repairs where right; keep it lean;
   declined items in a closing "Changes after the standards reading" remark.
6. Do not weaken or change any statement's truth.

Accepted version: `git show HEAD:nodes/bo-lastparticle.tex`. Write only `nodes/bo-lastparticle.tex`,
`test/bo-lastparticle/`, `scratch/bo-lastparticle/`. Compile the node alone without warnings; compile
`nodes/main.tex` in a scratch copy with no undefined references. No commits. Reply in 5–15 lines.
