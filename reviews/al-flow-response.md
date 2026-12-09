# al-flow — author's response (wave 5)

Author: Claude Opus 5.5 (the wave-3 author's provider). No saved attack existed (the wave-3 attack was
cancelled); the scratch in `scratch/attack-al-flow/` was used only as leads. This is the author's own
hostile reading, then the fixes, "On the circle" and "On the sphere". Status stays `draft`, not yet
reviewed. The wave paused on 2026-12-09 before review; the node carries a remark "Unfinished".

## What was attacked, and how

- Every step of the Lemma and Statements 1–2 rederived by hand: the cap measure `h^{2(r−1)}`, the
  Lipschitz bound for `y_W`, the trace bound `λ_max(W) − Tr(Wρ) ≥ λ_min s(W)`, the growth bound of
  Statement 1 step ⟨1⟩2, the implicit-function argument, the path formula and its projection
  identity, the discrete-step identity, the certificate `𝒢 ≤ −ζ(β)/β`, the field bound `B(τ)` (with
  `h = λ_min/2 ≤ 1`), the Lipschitz optimisation `h = 2(r−1)τ/L`, the limits, the formula
  `β W'_β = C⁻¹ Cov(P, g_W)` and the concavity of `Ψ(β) = β R_{1/β}`. No false statement found.
- Citations checked against the local sources: Wainwright–Jordan Sec. 3.5, Prop. 2, Eqs. (3.41a,b),
  Thm. 1 (`refs/wainwright-2008-exponential-families`); Brody–Hughston Eqs. (11)–(13), (16);
  Eberle–Niethammer–Schlichting Eqs. (1.1)–(1.3), Thm. 3.4 (existence), Thm. 4.8 (exponential decay
  under a log-Sobolev inequality). All correct. The project citations were not (A1, A2 below).
- Check rerun: `test/al-flow/check_al-flow.py` passes; every wave-3 number in the node reproduced
  exactly (deterministic). Wave-3 attacker scripts rerun under `bin/light`: `caps.py` (cap measure,
  r = 2..5, Monte Carlo) and `run_kink.py` (rank 3, non-smooth cost, roof 0, own simplex quadrature
  sharing no code with the check): output identical to the saved files
  (`scratch/al-flow/caps_rerun.txt`, `scratch/al-flow/kink_r3_rerun.txt`). Not rerun: the rank-4 and
  generic-qutrit scripts (their saved outputs agree with the node, unreproduced here).

## Findings → action

| # | Finding | Action |
|---|---|---|
| A1 | `rf-duality` cited as "first Statement (dual formula; gap identity of its proof, step ⟨1⟩4; the bound 0 ≤ MI − H ≤ (osc f/λ_min) I)". In the accepted `rf-duality`, Statement 1 is the roof as a convex function; the dual formula is Statement 3(c) (proved in its step ⟨1⟩4), the bound is Statement 3(d) | fixed: head, Statement 2 steps ⟨1⟩1 and ⟨1⟩5, and the prior-work remark now cite Statement 3(c) and 3(d) |
| A2 | Statement 2(e) cites "`bo-lift`, proof of the second Statement, step ⟨1⟩4" for uniqueness of the optimal witness. That step does not exist (`bo-lift` Statement 2's proof has steps ⟨1⟩1–⟨1⟩3). The fact is `rf-duality`, Statement 4, whose hypothesis is exactly H3 (the dictionary's "Witness" entry cites the same) | fixed: Statement 2(e) step ⟨1⟩5 and the head cite `rf-duality`, Statement 4; `bo-lift` dropped from the dependencies |
| A3 | H2 says `m_f` "may be taken ≤ osc f", but the second form of `B(τ)` uses `m_f ≤ osc f` | fixed: H2 now takes `m_f ≤ osc f`, noting `min(m_f, osc f)` is again a modulus |
| A4 | Statement 1(d) gives only `dE/dβ ≤ 0`; `rb-analysis`, Statement 5, gives strict decrease on the circle | strengthened: `V(β) = 0` at one β exactly when `f = y_A` on all rays; then the path stands still and every law in `𝓜(ρ)` costs `Tr(Aρ) = R_f(ρ)`; otherwise the mean cost decreases strictly. Proof added to step ⟨1⟩7 (continuity, `p_β > 0`, Lemma (i)) |
| A5 | Statement 1(e) restricted to `β ≥ 0`; the proof uses nothing about the sign | widened to every real β (proof unchanged) |
| A6 | Lemma (i) duplicates `al-entropic`, Statement 1(a) (draft) | noted in the Lemma, kept so the node stands alone |
| A7 | The check script wrote to `runs/` unconditionally | now writes to `scratch/al-flow/` unless `--write-runs`; rerun with `--write-runs` (identical numbers; only the commit hash and timing changed) |

## Every statement changed

- **Statement 1(d)**: strengthened (A4). **Statement 1(e)**: widened to all real β (A5).
- **H2**: made explicit (A3).
- Lemma, Statement 1(a)–(c), Statement 2(a)–(e): statements unchanged; citations corrected (A1, A2).
- Nothing in wave 3 was false as mathematics; two citations pointed to the wrong place (A1, A2).

## Added

- **On the circle.** `rb-analysis`, Statement 2 = Statement 1(a); Statement 5 = Statements 1(c),(d) and
  2(a); Statement 3 gives the rate through the regularised value. Not on the circle: 1(e) as a
  variational statement, the certificate 𝒢, the field bound. The proofs here carry over to the circle
  with `2(r−1)τ ln(1/h)` replaced by `τ ln(π/2h)` (arc of measure `2 arcsin(h)/π`): stated as part of
  this draft, **not yet reviewed**. The opening example on the circle (rebit roof `z₀²`), and the
  remark that the circle's path is not the sphere's path restricted (measure zero; `rb-real`,
  Statement 1 for roofs).
- **On the sphere.** r = 2 as it stands; the Lipschitz rate `2τ[1 + ln(L/2τ)]`, twice the circle's
  coefficient. No `qb-*` node on cooling yet.
- **Check, circle part** (`test/al-flow/check_al-flow.py`, section (5)): rebit mean `0.4 + 0.3i`,
  `cos²θ`, 2¹⁶ angles; tail-free `E(β_i) − E(β_{i+1})` against `∫V` to relative 2.8e-10, and
  `βE(β) = 0.50004` at β = 10⁴ (numerical, `runs/al-flow/check.txt`). The sphere gives 0.49999.

## Open

- Review by another provider. The circle transfer (above). No lower bound on `E`; convergence of
  `W_β` without H3 and of `p_β ν` itself; the transport flow (all as stated in the node).
