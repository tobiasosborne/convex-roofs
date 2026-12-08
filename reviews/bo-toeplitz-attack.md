# Attack on bo-toeplitz (wave 3) — Claude Opus 5.5, 2026-12-08

## Unfinished
Stopped by the orchestrator at ~11:50Z (wave paused). Missing:
- A general (non-diagonal, non-phase-invariant) SDP test of the sandwich on a qutrit. Only diagonal states with costs f = g(Tr P Q0) were tested, where the level and the roof are exact (below).
- A test of the rounding bound (bot-round) on a non-minimising Γ by sampling last-particle rounding. Only the algebra was checked.
- The prior-work check is partial. `refs/lieb-2012-bloch-coherent-1208.3632` (Lieb–Solovej) does state the Berezin–Lieb inequalities on disk, in the introduction and at Eq. (4); see N1. I did not check this further.

## Summary
**No false statement found. No gap in Statements 1–4.** Kinds: false 0, gap 0 (one unproved remark, M1, is easy to close), constant 0, standards 2, nits 5.

## Findings

**M1 (gap, minor: an unqualified claim in a remark).** The final remark "Is this the natural form?" says the cost blur "costs order N^{-1/2}" for |y_Z| at I/2. The node supports this only numerically, for N ≤ 30 (the Remark says so; the final remark does not). It is easy to prove:
- L is an average of the Dicke entries c_j = E|2t−1|, t ~ Beta(N−j+1, j+1).
- The middle Dicke state (or, for odd N, the mix of the two middle ones) is feasible.
- So L = min_j c_j once c_j is shown to be smallest at the middle.

I checked "minimised at the middle, unimodal, and = C(N+1,N/2)/2^{N+1} for even N" in exact rationals for N ≤ 60 (`scratch/attack-bo-toeplitz/absZ_middle.py`). Fix: either prove that one-variable fact, or qualify the claim as numerical.

**S1 (standards).** Several letters carry more than one meaning:
- s is both r/(N+r) (Statement 2, step ⟨1⟩2) and Tr(P_w P_z) (step ⟨2⟩2); s_N is also the symbol.
- t is η_N, the population |z_0|^2 in the Check, and the weights t_a.
- Bold **r** is the Bloch vector, while r is the rank.
- b_N sits next to the dictionary's Berezin eigenvalue b_{N,ℓ}.
- U is both a Beta variable and U_N / U_{N,k}.

Rename the local s, t and **r**.

**S2 (standards).** The modulus convention (replace m_f by min{m_f, osc f}) silently changes the dictionary's ε_N. The node proposes this convention. The dictionary must adopt it before ε_N in other nodes can be read the same way.

**N1 (nit, prior work).** The Remark says Berezin–Lieb has "no source on disk". In fact Lieb–Solovej 2012 (`refs/lieb-2012-bloch-coherent-1208.3632`) states it in the introduction and at Eq. (4), for Bloch coherent states. Cite it as the closest prior result for the unconstrained case.

**N2 (nit).** The author's run reports "flagged inaccurate by the solver: 3" of 427 SDPs. The Check paragraph omits this.

**N3 (nit).** Statement 4(ii) says the bound "cannot be improved for any r, N". Eq. (bot-twosided) assumes N ≥ 2; the lower side alone holds for N ≥ 1. Say so.

**N4 (nit).** The definition of m̂_f is called "the largest mean change of f". It is an upper bound built from m_f, not from f.

**N5 (nit).** The year "Lewin–Nam–Rougerie (2014)" cannot be checked from the local arXiv v3.

## Positive finding (constant)
The constant a_k of Statement 3 is asymptotically sharp at k = 1. Take W = diag(1, −1, …, −1). Then the largest |Tr((T_N(y_W) − H_N)Γ)| is exactly 2(r−1)/(N+r), and its ratio to a_1 tends to 1: 0.997 at N = 1000, r = 10 (`exact_moments.out`).

## Checked (own code, shares nothing with test/bo-toeplitz)

**Statement 1 (exact moment formula; r = 2, 3, 4 and N = 1..4).** I recomputed:
- T_N(1) = I (exact rationals);
- T_N(y_W) = (dΓ(W) + Tr W·I)/(N+r) for random complex W (error ≤ 4.4e-16);
- the Husimi mean (NΓ^(1) + I)/(N+r) for random complex Γ (error ≤ 1.7e-16);
- the Berezin eigenvalue N/(N+r) at ℓ = 1, which matches Aschieri Prop. 11, Eq. (4.4) (read locally).

The normalisation of T_N agrees with the dictionary. LNR Thm 2.2, Eq. (2.8) at k = 1 gives (1 + Nγ)/(N+d), and I read it locally. Script: `exact_moments.py`.

**Statements 1, 2 and 4 on r = 2, 3, 4 (`qutrit_lp.py`).** The test covers:
- 8 costs g(t1): ±dist, ±t1, ±|t1 − 1/2|, ±t1^2;
- N from 1 to 20;
- diagonal ρ with a from 1e-6 to 0.999999.

Both sides are exact on this family. The level is the lower convex envelope of the Dicke entries c_j (by phase averaging). The roof is the convex envelope of g at a. Results:
- Worst slacks: −2e-31 (equality for the linear costs) for the sandwich and for the left side of the shifted bound; ≥ +2e-7 for −ε_N; ≥ −1e-31 for min{b_N, η_N osc}.
- max (L − roof)/ε_N = 1.0000, reached as a → 1.
- max (roof − L)/bound = 0.71.
- B_N f_−(Q0) equals the closed form with Gamma functions to 10 digits for r = 2, 3, 4.
- The limit ratios are √π/2 = 0.886 at r = 2, then 0.940 (r = 3) and 0.959 (r = 4).

**Statement 3 (`poly_stmt3.py`).** Tested on ±t1^2 and ±t1^3, r = 2, 3, 4, N up to 20. Every bound holds:
- largest ratio 0.89 for |T − H| and for ‖B_N f − f‖∞ against a_k κ;
- largest ratio 0.31 for roof − L against the upper bound;
- a_k ≤ 2rk/N in every case.

**Proofs re-derived by hand.** All of these hold: Beta(N+1, r−1) in step ⟨1⟩5, η_N and η̃_N in the convex splittings, D_{N−1}/D_N = 1 − θ_N, step ⟨2⟩3, and the limit in (ii).

**Author's script.** It passes, and all its numbers match the Check paragraph. Rerunning it rewrote `runs/` with a new commit hash, so I restored the original bytes. `git status` is clean for `runs/bo-toeplitz`.
