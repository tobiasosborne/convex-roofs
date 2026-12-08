# Review of bo-gap — round 1
Reviewer: Claude Opus 5.5 (Anthropic)
Verdict: ACCEPT

The statement is true as stated and the proof proves it. Every step and constant was re-derived by
hand and checked numerically over *all* states on `Sym^N C^2` (not only number-diagonal ones) for
`N ≤ 7`; the author's exact script reproduces the eleven minima for `N = 2,…,12`. Only minor issues
remain.

## Blockers
None.

## Major issues
None.

## Minor issues and nits
1. **Step ⟨2⟩1, wording.** "Changing its mode changes the total occupation" — the total is `N` and
   never changes. Say "changes the occupation vector `(N−j, j)`", which is what makes the
   off-diagonal expectation vanish.
2. **Make the dual visible.** The lower bound of step ⟨1⟩2 is `bo-lift`'s dual formula with the
   field `W = 0`: `L_N^pol ≥ Tr(0·ρ) + λ_low(H_N)`, and it is attained. One sentence saying so ties the
   example to `bo-lift` (the optimal level field is `W = 0`, while the optimal roof witness is also
   `W = 0`, with `e(0) = 0`; the test of `bo-lift` fails because `λ_low(H_N) < 0 = e(0)`). That is the
   cleanest illustration of the criterion of `bo-lift` and costs one line.
3. **Closest prior result.** The remark cites Tóth–Moroder–Gühne eq. (10), which is about the
   condensate (separable) search, not about this example. The substance of the even case is the
   classical fact that `N` exchangeable `±1` outcomes have pair correlation at least `−1/(N−1)`,
   because the mean square of their sum is nonnegative; it is the same one-line argument as the
   node's identity `dΓ(Z)² = N·I + N(N−1)H_N`. Say that the bound is elementary and old in substance
   (the standard finite-exchangeability example); cite a source only after reading it locally
   (none is in `refs/`). The odd case with its forced zero coherence is the part worth stating.
4. **Check paragraph.** It says the script's uniqueness covers "all eleven minimising
   distributions". It covers diagonal states only; uniqueness among all states is the analytic step
   ⟨1⟩3. Say so in one clause.
5. **Proposed dictionary entry** "Dicke vector": the dictionary already has "Dicke states" under
   "Mixture of condensates" (v2). Point to it instead of proposing a new entry.
6. Header: "`bo-lift` for the interpretation" — the node uses from `bo-lift` only the definition of
   `L_N^pol` (dictionary) and the formula for `H_N` (dictionary). Fine; say "no result of `bo-lift` is
   used", which makes the dependency honest.

## The two standards
Elementary: yes. Every notion used is defined on the spot or in `dictionary.tex`: Dicke vectors,
`dΓ`, mode operators `a_i^†a_j`, the one-body density in modes, spectral decomposition and
positivity. No undefined notion.
From the Book: close to it. The whole content is the identity `dΓ(Z)² = N·I + N(N−1)H_N` and the fact
that the smallest square of an integer of the parity of `N` is `0` or `1`; the node says exactly
this in its closing remark. I would put that identity in the statement itself:
`L_N^pol = (s_N − N)/(N(N−1))` with `s_N ∈ {0,1}` the parity of `N`, attained exactly on the states
of least `|dΓ(Z)|` whose marginal is `I/2`. The physical two sentences are good.

## Checked
- Author's script: `bin/light -- .venv/bin/python test/bo-gap/check_bo-gap.py` →
  `N=2..12, exact minima: -1, -1/3, -1/3, -1/5, -1/5, -1/7, -1/7, -1/9, -1/9, -1/11, -1/11`;
  "All 11 diagonal optimisers have the expected occupations, weights and marginal I/2." The
  reduction to diagonal states in the Check paragraph is correct (dephasing in the number basis
  keeps the energy, the diagonal of the marginal, and makes the marginal diagonal; the remaining
  problem is a two-constraint linear programme whose vertices have at most two weights).
- By hand: `Σ_{i≠j} Z_iZ_j = dΓ(Z)² − N`, so `H_N = (dΓ(Z)² − N)/(N(N−1))`; eigenvalue
  `((N−2j)² − N)/(N(N−1))` on `|N−j, j⟩`; least value `−1/(N−1)` (even) and `−1/N` (odd).
  Odd case: `a_0^†a_1|m, m+1⟩ = (m+1)|m+1, m⟩` and `a_0^†a_1|m+1, m⟩ = √(m(m+2))|m+2, m−1⟩`
  (outside the ground space), so the off-diagonal entry of `Γ^(1)` is `(m+1)/N` times the coherence;
  the diagonal forces weight `1/2`. Correct.
- `scratch/review-bo-lift/check_gap.py` (`bin/light -- .venv/bin/python check_gap.py`, seed 3):
  `H_N` built literally as the average of `Z⊗Z` over pairs equals `(dΓ(Z)² − N)/(N(N−1))` for
  `N = 2..7`; ground multiplicity 1 (even) and 2 (odd); a general minimisation over **all** states
  on `Sym^N C^2` with marginal `I/2` (SLSQP over `Γ = CC^†`, 3 starts) returns
  `−1, −1/3, −1/3, −1/5, −1/5, −1/7` to `1e-6`; on the odd ground space a coherence `c = 0.2`
  gives a marginal error `0.133, 0.120, 0.114` for `N = 3, 5, 7`, equal to `(m+1)c/N` as the node
  says.
- Prior: Tóth–Moroder–Gühne (refs/toth-2015-…/paper.txt) eq. (10) is the `N`-copy symmetric fully
  separable search; it does not contain this example. No novelty is claimed for the example.
