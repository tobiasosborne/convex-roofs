# sh-rates — author's response (wave 6)

Author: Claude Opus 5.5, 2026-12-11. Task: `waves/wave-06-tasks/sh-rates-finish.md` (items 1–5 of the
wave-5 "Where to resume", plus the closing remark "In the language of sites"). The node
`nodes/sh-rates.tex` is finished for review by Astra. Not yet reviewed; nothing in it is accepted.

## What was done, item by item

1. **Hostile reading.** Every citation was checked against the local source (below); small and
   boundary cases were worked (`N = 1`, `r = 1`, `r_min = 1`, `x = 0` on the disc); the check was
   rerun under `bin/light` and its wave-3 numbers (parts A–D) reproduced exactly; four new checks
   (E–H) were added for the changed steps.
2. **Boson numbers consistent with `bo-limits`** (accepted): the Schur error is now taken on a reader of
   dimension `r_min = min(r_A, r_B)` (`bo-limits` St. 1(c), (d)), the rate of St. 3 uses `bo-formation`'s
   Corollary with `d_A = r_min` (`bo-limits` St. 1(d), steps ⟨1⟩5–⟨1⟩6), and the new **Statement 6**
   (blocks of `n` uses) places the boson numbers of condensate sources beside `bo-limits` St. 2, 4, 5.
3. **On the circle** (`rb-formation` St. 1, 3, 4, "What the qubit adds") and **On the sphere**
   (`qb-formation` St. 1, 2; `bo-limits` "On the sphere") added, for every statement.
4. **Check script** `test/sh-rates/check_sh-rates.py` now writes `scratch/sh-rates/check_sh-rates.json`
   unless given `--write-runs`. It was run once with `--write-runs` so that `runs/sh-rates/` holds the
   numbers the node quotes. A pytest wrapper `test/sh-rates/test_sh_rates.py` (7 tests, about 4 s)
   runs the same checks at reduced sizes.
5. **Compiled** inside `scratch/sh-rates/main.tex` (pdflatex, two passes, no errors, no undefined
   references; three overfull boxes of 21–36 pt remain, cosmetic).

Plus the remark **"In the language of sites"** (two sentences, no new claim).

## Findings → action

| # | Finding (self-found) | Severity | Action |
|---|---|---|---|
| 1 | The draft said Hayden–Horodecki–Terhal's distance `D` *is* the dictionary's `d_B`. False: HHT, after Eq. (3), put `D = 2√(1−F)` with `F` the root fidelity, while `d_B² = 2(1−F)`, so `D = √2·d_B`. Harmless (every condition is "≤ ε for every ε"). | minor (false sentence) | Corrected in "The rates, precisely" and St. 1 step ⟨1⟩1(a); bounds rechecked (`d_B = D/√2 ≤ ε`). |
| 2 | St. 1 step ⟨1⟩2 relied on the first paragraph of the proof of HHT Lemma 1 ("n arbitrarily large"), which argues through closedness of the set of LOCC maps; the node should not rest on that. | minor | New step ⟨2⟩2: repeat a protocol with error `ε/√k` `k` times; root fidelities multiply and `1 − F^k ≤ k(1−F)`. No closedness used. |
| 3 | St. 2 claimed the distillation rate "is reached without any message", but Matsumoto's Lemma 7 ends with `Φ_{f^λ}`, not with the fixed target `Φ_{⌊2^{NR}⌋}` of the definition; converting needs an argument. The same gap made St. 1 step ⟨1⟩5 use a message (Alice announces a group). | minor (gap) | New St. 1 step ⟨2⟩1 of ⟨1⟩5: both parties apply `i ↦ (i mod L, ⌊i/L⌋, flag)` and discard; overlap `mL/K + (K−mL)/(KL) ≥ 1 − L/K`, no message. Eq. (shr-schur) now holds with no message at all; St. 2 step ⟨1⟩1 cites it. Check F confirms the overlap formula for all `L ≤ K ≤ 12` to `7·10⁻¹⁶`. |
| 4 | The upper bound `E_D(ρ_s) ≤ 1 − h₂(p)` was cited from Rains Eq. (47), whose argument uses asymptotic estimates (`≃`); the draft said it was not re-derived. | major for self-containment | Replaced by an elementary proof (St. 5 steps ⟨2⟩2–⟨2⟩5): compare with the separable `σ = ½(|00⟩⟨00| + |11⟩⟨11|)`, which every LOCC map keeps at overlap `≤ 1/K` with `Φ_K`; both states are diagonal in Bell products; a Chebyshev bound on the log-likelihood ratio gives `log₂K/n ≤ 1 − h₂(p) + δ + o(1)`. Rains is kept as the same bound (he notes it is tight when `β₂ = β₃ = 0`, our case). Check E verifies the key inequality in exact rationals for every threshold test, `n ∈ {16, 64, 256}`. |
| 5 | St. 5 said "`E_C` is a roof exactly when `E_C = E_F` on all states" and the remark "Not established" said this is unsettled in the repository. Out of date: `sh-reference.md` (accepted), "Derivation from the cited existence result", gives `ω` with `E_C(ω) ≤ E_F(ω) − Δ/4`, `Δ > 0` (Hastings Thm. 1, Shor Thm. 1, cited there). | statement strengthened | St. 5 now concludes that `E_C` is not a roof either (title changed), marked as resting on the cited Hastings–Shor result through `sh-reference.md`, not re-derived. |
| 6 | Constants used `d_A` (Alice's full dimension, without the ordering `d_A ≤ d_B` that `bo-formation` H1 assumes). True but weaker than what `bo-limits` St. 1(c), (d) allow. | consistency (item 2) | H1 now defines `r_A, r_B, r_min`. St. 1: `ε_N = min{log₂D_N/N, δ_N^S[r_min]}` with explicit bounds (shr-eps); St. 1 step ⟨2⟩1 of ⟨1⟩6 justifies the reader of rank `r_min`. St. 3: rate (shr-limit) with `r_min` in place of `d_A`. St. 2: tails with the rank `k` of `σ` in place of `d_A`. Check G tests this on qutrit sources with `r_min = 2 < d_A = 3`, with type projectors computed independently (eigenspaces of the sum of transpositions): three-row types have probability `< 10⁻¹⁰` and both routes hold. |
| 7 | The draft cited "`bo-formation`, Statement (… its rate bound in u)"; the rate is `bo-formation`'s separate *Corollary (uniform rate)*. | citation | Cited as the Corollary. |
| 8 | St. 1 step ⟨1⟩5 bounded the variance of `log₂f^λ` by `(N log₂d_A)²/4`. | nit | Now `(½ log₂N!)²/4` from `bo-limits` St. 1(a) (independent of the dimensions). |
| 9 | Notation: St. 5 used `q` for the dictionary's `t_*`, clashing with `q_N` and with `bo-limits`' reader dimension `q`. | nit | Renamed `t_*`; the Kullback–Leibler number is `𝖣`. |
| 10 | Boundary case `N = 1` not stated: there is one feasible block, `ρ` itself. | addition | St. 3 last sentence: `q_1(ρ) = q̄_1(ρ) = Q(ρ)`; used in St. 6(iv). |
| 11 | Boundary case `x = 0` on the disc: `E_D = E_C = 0`, so the strict gap needs `0 < |x| < 1`. | precision | Stated in "On the circle" and "On the sphere". |
| 12 | "Is this the natural form?" and the remarks used "minimum" for `q_N`, which is an infimum (attainment not shown). | nit | "infimum". |

Citations checked against the local copies, by number: Matsumoto 2007, Eqs. (5), (7), Lemma 4 (proof),
Lemma 7 (protocol: type measurement by each party, no message), Thms. 5, 9, and the definitions of
probabilistic limsup/liminf (Sec. 2) — as used; Devetak–Winter, the definition of `D_→` before Thm. 10
and Thm. 10 (`D_→(ρ) ≥ H(ρ_B) − H(ρ_AB)`) — as used; HHT Eqs. (3), (6)–(8), Thm. 1, Lemmas 1–2 — as used,
except finding 1; VDC Eqs. (2)–(4), (7), (11)–(12), Example 1, note [13] → ref. [10] = Rains — as used;
Rains, the paragraph after Eq. (6) (separable maps contain one- and two-way LOCC) and Eq. (47) with the
sentence after it — as used. Accepted nodes: `bo-schur` St. 1; `bo-formation` Statement, "Why
`d_A ≤ d_B` is no loss", Corollary; `bo-limits` St. 1(a)–(d), 2, 4, 5, "On the sphere"; `fd-ensembles`
St. 1; `sh-reference` St. 1 step ⟨1⟩1 and `sh-reference.md`; `rf-flat` St. 2; `rb-formation` St. 1, 3, 4;
`qb-formation` St. 1, 2.

## Every statement changed

- **Header / hypotheses.** Depends line rewritten with statement numbers (`bo-limits`, `rb-formation`,
  `qb-formation`, `sh-reference.md` added). H1 defines `r_A, r_B, r_min`; H3 identifies them with the
  ranks of `ρ_A, ρ_B`. New notation `δ_N^S[q]`. The definition of `E_C` names admissible costs and HHT's
  `D = √2·d_B`. Opening paragraph mentions Statement 6.
- **Statement 1.** (shr-schur) now "with no message at all". Window with `δ_N^S[r_min]`; new bound
  (shr-eps): `ε_N ≤ min{r−1, r_min²−1}·log₂(N+1)/N` and `ε_N ≤ log₂(e(1 + min{r, r_min²}/N))`. Proof:
  ⟨1⟩1(a) corrected (finding 1); ⟨1⟩2 split into ⟨2⟩1–⟨2⟩3 with the repetition argument (finding 2);
  ⟨1⟩4 cites that Bob's type agrees (`bo-limits` St. 1(d)); ⟨1⟩5 gains the message-free conversion
  (finding 3) and the variance bound of finding 8; ⟨1⟩6 split into the Schur route (reader of rank
  `r_min`) and the hashing route; new ⟨1⟩8 proves (shr-eps).
- **Statement 2.** Tails (shr-tails) with the rank `k` of `σ` in place of `d_A` (finding 6); step ⟨1⟩1
  justifies "no message" (finding 3); ⟨1⟩3 computes types on the support of `σ` (`bo-limits` St. 1(c)).
  The conclusion (shr-one) is unchanged.
- **Statement 3.** Rate (shr-limit) with `r_min` (findings 6–7), proof step ⟨1⟩3 new; "minimum" →
  "infimum"; new last sentence on `N = 1` (finding 10).
- **Statement 4.** Unchanged in content; `ρ^{-1}` is the inverse on `V`.
- **Statement 5.** Title and last sentence: `E_C` is not a roof (finding 5, cited). `q → t_*`. Upper bound
  on `E_D` now proved elementarily (finding 4); step ⟨1⟩1 also cites `rb-formation` St. 1; step ⟨1⟩2
  also cites VDC Eq. (11) and `rb-formation` St. 4.
- **Statement 6 (new).** Blocks of `n` uses: (i) window `(E_F(ρ^{⊗n}) − q̄_N(ρ^{⊗n}))/n ≤ n⁻¹ log₂(e(1 +
  min{rⁿ, r_min²ⁿ}/N))`; (ii) `E_C = lim_n n⁻¹ lim_N q_N(ρ^{⊗n}) = lim_n n⁻¹ lim_N q̄_N(ρ^{⊗n})` for every
  rate `Q`; (iii) diagonal exponents: `min{log₂r, 2 log₂r_min}` suffices for condensate sources, `log₂r +
  2 log₂r_min` (from `bo-limits` St. 4(i)) for all bosonic blocks; (iv) one boson: `Q(ρ^{⊗n})`, which is
  `n E_C(ρ)` for `Q = E_C` and `n(1 − h₂(p)) < nF(s)` for distillation from `ρ_s`. So the exponential
  boson numbers of `bo-limits` belong to the single Schur reading; repeated-block rates carry their own
  repetition limit. No exponent for condensate sources is shown necessary (open).
- **On the circle / On the sphere** (new). Each statement written out; notable: on the disc `ε_N =
  log₂(N+1)/N` (the hashing route wins over `rb-formation`'s `δ_N^S`); `s_min = 0` and `s^♯ = E_F`
  everywhere on the disc, and `s^♯ = E_F` for **every rank-two two-qubit state** (the `qb-formation`
  minimiser is flat), while example (ii) shows this fails for two qutrits; exponent `1` suffices for
  condensate sources on the disc, against `2` (sufficient) and `2F(|x|)` (necessary) for the Schur level.
- **Check** paragraph: new outputs, parts E–H, data file named. Old numbers A–D unchanged (reproduced).
- **Remarks.** "Closest prior results" mentions the elementary form of Rains' bound and Statement 6;
  "In the language of sites" (new, two sentences); "Is this the natural form?" adds the sphere and
  Statement 6; "Not established here" became **"Unresolved / failed"**, updated (its old item (a) on
  Rains removed, (c) replaced by the citation of `sh-reference.md`; new items on Statement 6 and on
  `E_D` off the diameter). "Proposed dictionary entries" adds `δ_N^S[q]` and `D = √2·d_B`.

## Anything false?

No statement of the wave-3 draft is false. One sentence was (finding 1, a factor `√2`). The wave-6 brief's
reading of this node ("Statement 1 and 3 … a source of independent blocks is a lattice whose sites are the
blocks; inside a block the particles are bosons") is correct as stated and is the remark "In the language
of sites".

## Open (for the reviewer and the advisor)

- Whether non-condensate bosonic blocks are operationally cheaper at finite `N` (`q_N < q̄_N`?).
- Statement 6: necessity of any exponent for condensate sources; behaviour of `q̄_N(ρ^{⊗n})/n` at fixed
  `N ≥ 2` as `n → ∞`.
- `E_D` off the diameter `z = 0` of the disc, and on two-qubit supports other than images of `W`.
- "`E_C` is not a roof" rests on Hastings and Shor through `sh-reference.md` (cited, not re-derived here).

## Files

- `nodes/sh-rates.tex` (the node), `reviews/sh-rates-response.md` (this file).
- `test/sh-rates/check_sh-rates.py` (parts A–H; `--write-runs`), `test/sh-rates/test_sh_rates.py` (new).
- `runs/sh-rates/check_sh-rates.json` (rewritten with `--write-runs`), `scratch/sh-rates/` (compile copy,
  scratch JSON).
