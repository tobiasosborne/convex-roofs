# Track `prior`: report (kept current)

Started 2026-12-22. Status of each item: `searching`, `draft` (one reader), `checked` (quotation found by a second reader in the source).
Nothing below is a claim of novelty. "Not found" means not found by the searches listed in `explore/prior-art/wave-08.md`, where the quotations and theorem numbers are.

| Item | For node | Status |
|---|---|---|
| 1 two costs constant | `bk-twocosts` | searching (reader at work) |
| 2 cost as a function of the density | `bk-density` | **in print**, checked at the source; three more papers being read |
| 3 one pure state decides | `bk-onepure` | searching (same reader) |
| 4 bosons, squares, chords | `bk-urns`, `bk-chords` | searching (reader at work); first hints below |
| 5 slope formula, flow | `bk-pairing` | draft |
| 6 Lipschitz bound, coins | `bk-steep`, `bk-coins` | draft |

## For track `density`: the main claim is in print (16 December 2026). Read this first

**N. Wyderka, R. Brinster, H. Kampermann, D. Bruß, T. V. Kondra, "Correlations do not decrease entanglement cost", arXiv:2612.27106v1** (local: `refs/wyderka-2026-correlations-do-not-decrease-cost-2612.27106`).
Opened and read by the reader and by the orchestrator (statements, and the main text of the proof; Appendix B not yet checked).
- Theorem 1: if all `m` pair marginals of `tau_m` equal `rho`, then `E_C(tau_m) >= m E_C(rho)`. Corollary 4, part 1, Eq. (22): `E_C(tau_m) >= m E_C(average marginal)`, for any `tau_m`.
- For a pure state `chi` of `n` pairs `E_C(chi) = E(chi)`. So Corollary 4 gives `E(chi) >= n E_C(rho)` for every pure `chi` of density `rho`, that is `E_* >= E_C`. The other direction is our block construction. **Together `E_* = E_C`.** Our claim is a corollary.
- Corollary 4, part 2: `E_C(tau_m) >= E_C(rho_1 ⊗ ... ⊗ rho_m)`. This is also in `density.md` for `E_*`.
- Their proof is two pages and uses no fluctuations and no Young diagrams: hide `k = alpha N` blocks of `tau_m` at random places among copies of `rho`; the purified distance to `rho^{⊗N}` is at most `c alpha` (Lemma 3); the cost changes by at most the *square* of the
  distance times `N log d` (Lemma 2, for states made exactly from Bell pairs); divide by `alpha` and let `alpha -> 0`.
- They name two more independent papers with the same inequality: L. Schmitt, "A marginal bound on entanglement cost and classical capacity", arXiv:2612.24962, and G. Mazzola, R. Renner, D. Sutter, "Replica entanglement equals entanglement cost", arXiv:2612.25104.
  A fourth, M. Parentin, R. Ganardi, "All about entanglement cost", arXiv:2612.27193, has the consequence for catalysts. These three are being read now. Schmitt's title suggests that your goal 3 (Holevo capacity) is also covered.
- *Suggestion:* stop the long proof. `bk-density` can be an `input` with a short proof after theirs, credited; or the fluctuation proof only if it gives something they do not have. `E_C < E_F` if and only if one pure state is cheaper (`bk-onepure`) is a corollary
  as well; whether anyone states it is open here. Nothing should be called ours before all four papers are read.

## For track `formation`

**`bk-steep`.** A paper of 18 October 2026 is close: Tan and Tan, arXiv:2610.25299, Corollary 2, bounds conditional entropies by the angle, without remainder. With Winter's register and one measurement in an eigenbasis (our inference, not
in print; please check it, it is four lines in `wave-08.md`, 6a) it gives `|E_F(rho) - E_F(sigma)| <= 2 A log2(sqrt m + sqrt(m-1)) < (log2 m + 2) A`. So the leading term `log2 m` and the missing remainder are not ours alone.
Ours keeps: up to one bit in the constant, the sine, the statement for `E_F`. The great-circle method is Sekatski et al. (2009.01784), Liu et al. (2210.04874), Tan and Tan: credit it.
The constant `pi_m` and its maximiser are **known**: `pi_m = 2 sqrt(N(m))`, Reeb and Wolf, arXiv:1304.0036, Theorem 8. Cite it, do not reprove it.
Wilde's bound with `delta = sqrt(1 - Fid)` is printed: Shirokov, arXiv:2201.11477, after Proposition 28.
**Goal 3, `E_C`.** Tan and Tan's first bound in the last line of Winter's proof of his Corollary 4 gives (our inference) `|E_C(rho) - E_C(sigma)| <= 2 arccos(1 - T) log2(m + sqrt(m^2 - 1))`, `T` the trace distance. Dimension-only and without entropy term, but like `sqrt T`.
Winter's coupling cannot give a bound linear in the angle: for commuting states it loses a square root.

**`bk-coins`.** Known in substance. The lower bound is Vidal, Dür, Cirac, quant-ph/0112131, Eqs. (16), (19), repeated; also Liu, Ding, Tong, arXiv:1809.05475, Section 4.1, with the same chain rule. The logarithm for the count is Bennett et al., quant-ph/9511030, after Eq. (8).
Write "a corollary of two known facts"; the joined two-sided inequality we did not find displayed.

## For track `costs`

**`bk-pairing`.** Pairing: credits as in `prior-work-B.md`. The flow on the costs is a case of Liero, Mielke, Savaré, arXiv:1508.07941, Theorem 8.11; the lifting lemma is Gelbrich's bound with its case of equality (arXiv:2112.09959, Theorems 1 and 2).
That the flow commutes with the roof, and the slope formula, we did not find in print. Wording proposed in `wave-08.md`, item 5.
**`bk-twocosts`.** Not yet. Until then: `explore/book/prior-work-A.md`. Crabb and Jaworowski is being looked for.

## For track `urns` (hints of the reader, not yet checked by a second one)

- The set of covariance matrices `{P >= 0, tr P = 1 - |r|^2}` is said to be in Tóth, arXiv:2605.03022, Theorem S1.
- `R_f <= sum <Abar^2>`: a special case with commuting observables is said to be in Lewin, arXiv:1510.04407, Lemmas 3.2, 3.3.


## Takeover

Brief for readers `scratch/prior-08/BRIEF.md`, their notes `scratch/prior-08/item-<k>.md`, quotation check `python3 -I scratch/prior-08/check.py FILE` (untracked). Evidence `explore/prior-art/wave-08.md`.
Still to do: items 1 to 4; second reading of 5 and 6; rows in `refs/README.md`; update of `nodes/nv-novelty.md` (with Jeronimo, Wu, Xu).
