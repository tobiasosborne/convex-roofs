# Task: finish `al-flow` and `sh-rates` for review (wave 5, track A)

Read `waves/wave-05-tasks/_common.md` first and follow it.

You are an Opus author. Two wave-3 drafts by earlier Opus authors. Their attacks were cancelled in
wave 3 and left no file (some scratch may remain in `scratch/attack-al-flow/`,
`scratch/attack-sh-rates/`: unreviewed, use only as leads). One after the other:

**1. `nodes/al-flow.tex`** (E4: exact reweighting path `∂_β p = −p(f − Π_p f)`, excess cost
`∫_β^∞ ‖f − Π_p f‖²`, a computable dual-gap certificate, a field bound giving `O((r−1)τ ln(1/τ))` for
Lipschitz costs; the transport flow of the session stays a guess).

**2. `nodes/sh-rates.tex`** (C5: rates of a source of independent `N`-boson blocks, `E_F` as a
two-limit minimum at fixed one-body density; the other order of limits; C9: distillation from copies
of `ρ` is not a roof, for every `s ∈ (0,1)` with exact gap; Rains' bound cited, not re-derived). Since
then `bo-limits` (accepted today) restated the boson-number exponents: make `sh-rates` consistent with
it and cite it by statement number.

For each: attack it yourself first, as a hostile reader (small cases, boundary cases, every citation
against the accepted node or the local source in `refs/` by number; rerun its check under `bin/light`);
fix what is wrong and list every change; add **"On the circle"** (al-flow: `rb-analysis`'s reweighting
path, by statement number; sh-rates: real states on span{00, 11}, `rb-formation` by number) and "On the
sphere" where it differs (`qb-formation`, accepted, may be cited for rank-two two-qubit formation).
Write `reviews/<id>-response.md` (self-found issue → fixed / left open, every statement changed).
Each file must compile inside a copy of `nodes/main.tex` under `scratch/`; scripts write to `scratch/`
unless given `--write-runs`.

Read also: `reviews/REVIEWER.md`, `nodes/rf-duality.tex`, `nodes/al-entropic.tex` (finished today,
not yet reviewed), `nodes/bo-schur.tex`, `nodes/bo-formation.tex`, `nodes/bo-limits.tex`,
`nodes/rb-analysis.md`, `nodes/rb-formation.md`, `dictionary.tex`.

May write: `nodes/al-flow.tex`, `nodes/sh-rates.tex`, `reviews/al-flow-response.md`,
`reviews/sh-rates-response.md`, `runs/al-flow/`, `runs/sh-rates/`, `test/al-flow/`, `test/sh-rates/`,
`scratch/al-flow/`, `scratch/sh-rates/`. Nothing else.

If time runs short, finish `al-flow` completely first. Reply as `_common.md` says.
