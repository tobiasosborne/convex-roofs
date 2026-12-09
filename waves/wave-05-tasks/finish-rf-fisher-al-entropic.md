# Task: finish `rf-fisher` and `al-entropic` for review (wave 5, track A)

Read `waves/wave-05-tasks/_common.md` first and follow it.

You are an Opus author. Two wave-3 drafts by earlier Opus authors, each with an attack that was
stopped "Unfinished" but whose findings are usable. One after the other:

**1. `nodes/rf-fisher.tex`** (Br3: `Var_{Γ_N[μ]}(dΓ(A)/N) = Var_μ(y_A) + N⁻¹ Tr(K_A Γ_2[μ])`; the least
second term over `M(ρ)` is `F_Q(ρ, A)/(4N)`; the session's "separable with both marginals ρ" is
strictly larger than the set of lifts). Attack `reviews/rf-fisher-attack.md`: nothing false; a wrong
`bo-lift` statement number; the space of `K_A` unstated; its two missing checks (Statement 3 by an
SDP of your own; the qutrit PPT question of Statement 2(b)) are optional: do the first if cheap, and
leave the second as an open question in the node if you cannot settle it.

**2. `nodes/al-entropic.tex`** (E3, cooling: `0 ≤ R_τ − R_f ≤ m_f(h) + κ osc f + 2(r−1)τ ln(1/h)`; the
Lipschitz rate; the selection conjecture tagged as such). Attack `reviews/al-entropic-attack.md`
(by hand only): no numbered statement affected; a remark's rate claim false (the qutrit torus
example); wrong `rf-duality` statement numbers; Prokhorov avoidable. Apply all; do the attack's
check (i) (a qubit solver independent of the author's) if cheap.

For both: apply every finding or decline with a reason; add **"On the circle"** (rf-fisher: the rebit
Fisher roof and two-boson noise, citing `rb-closed` and `rb-bosons` by statement number; al-entropic:
`rb-analysis`'s smoothed problem and cooling rate, by statement number, and say exactly where the
circle's ½τ log(1/τ) sits against the general bound) and "On the sphere" where it differs (the qubit
cooling node `qb-cooling` does not exist yet: do not cite it). Write `reviews/<id>-response.md` (finding
→ applied / declined, and every statement changed). Each file must compile inside a copy of
`nodes/main.tex` under `scratch/`; scripts write to `scratch/` unless given `--write-runs`.

Read also: `reviews/REVIEWER.md`, `nodes/rf-duality.tex`, `nodes/rf-ratio.tex`, `nodes/bo-lift.tex`,
`nodes/rb-closed.md`, `nodes/rb-bosons.md`, `nodes/rb-analysis.md`, `dictionary.tex`.

May write: `nodes/rf-fisher.tex`, `nodes/al-entropic.tex`, `reviews/rf-fisher-response.md`,
`reviews/al-entropic-response.md`, `runs/rf-fisher/`, `runs/al-entropic/`, `test/rf-fisher/`,
`test/al-entropic/`, `scratch/rf-fisher/`, `scratch/al-entropic/`. Nothing else.

If time runs short, finish `rf-fisher` completely first. Reply as `_common.md` says.
