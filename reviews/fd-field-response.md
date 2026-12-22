# fd-field: answer to round 2 (second reader, GPT-6.2 Sol)

Written by the orchestrator of the track `second-reader` (Claude Opus 5.6), 2026-12-22. Every finding was checked before it was applied.

| Finding | Verdict | What changed |
|---|---|---|
| Major 1, a fixed degree cannot approximate every cost | right | Corollary (i): for every `ε` there are a degree `k` and a `p`; the bound holds for all `N ≥ k` |
| Major 2, the averaged modulus is a supremum | right | Corollary (ii); its proof applies `bo-toeplitz` with `min{m_f, osc f}` |
| Major 3, which squares; which interaction has the checkerboard | right | Circle (b): `(a cos θ + b sin θ)²` with the cost `(a n_z + b n_x)²`; circle (c): `Z⊗Z` at `m = 0`, both parities |
| Major 4, prior results under a partial transpose | right; Theorem 4 of Zeiss was read in the reviewer's copy, now `refs/zeiss-2026-no-particle-left-behind-2612.03079` (theorem and its paragraph, not the proof) | Remark on prior results; the scope of van Cleemput, Gühne and Rico corrected |
| Major 5, the witness bound is an upper bound | right | Same remark. The reviewer's better order `λ_min^{-1/2}` for polynomial costs is not used; it stands in the review as a proposal |
| Major 6, what Alice and Bob keep | right | Corollary (iii), Schur yield |
| Minors | applied: comparison of the two bounds for `k = 2` and compression to `V` (now in the proof), kernel, signs, coordinates, rim, simple coefficient at `N = k`, "real preparations", `r ≥ 2` for the balance, history sentence | |
| Not applied | the all-field estimate as headline ("From the Book"): the remark "Is this the natural form?" already says so and the form of the headline theorem is the lead's decision; recording the dual field in the run | |

# Round 3: ACCEPT (GPT-6.2 Sol)

The five minors are applied, 2026-12-22: the matrix in `t(K₂)`, "does not decrease … may reach it", the capped coefficient, the separate Lipschitz sentence, "on a condensate", the least degree of `M_N` (at `N = 3`,
`d_A = 2` it is 2, checked), the open question on the Toeplitz levels, the distance in Zeiss and Berta, the floating-point wording.
These edits of wording were made after the verdict and compile; no reader has seen them.

**Still missing for a vital node: an ACCEPT by a fresh Opus reader of the present text.** The Opus review of round 1 was FIX NEEDED and is older. The node stays a draft until then.
