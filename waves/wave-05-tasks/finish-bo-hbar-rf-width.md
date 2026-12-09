# Task: finish `bo-hbar` and `rf-width` for review (wave 5, track A)

Read `waves/wave-05-tasks/_common.md` first and follow it.

You are an Opus author. Two wave-3 drafts by earlier Opus authors, one after the other:

**1. `nodes/bo-hbar.tex`** (D2: commutator, condensate variance, overlap, coherent-state limit with
`ħ_eff = 1/N`). Attack `reviews/bo-hbar-attack.md`: findings F1–F9, F12 applied; see the paragraph
"Unfinished" at its top (one overfull line; no reread). Do: check that F10, F11 and any other
finding are applied or declined with a reason; reread the whole node; fix the overfull line; add
**"On the circle"** (what each statement becomes for rebit condensates, citing `nodes/rb-bosons.md`
and `nodes/rb-symplectic.md` by statement number: say plainly if the circle has no phase space in
the sense used) and **"On the sphere"** (the qubit: spin coherent states; this is the node's own
first example, so say briefly which statements it illustrates). Remove "Unfinished".

**2. `nodes/rf-width.tex`** (A4: largest spread of mean costs at one average is
`2 min_W ‖f − y_W‖_∞`; bounds with `λ_min`). Attack `reviews/rf-width-attack.md`, found nothing
false; the planned fixes are listed in the paragraph "Unfinished" at its top and none is applied.
Apply them all (prior work Jiao et al. Lemma 10, read locally in
`refs/jiao-2015-minimax-functionals-1406.6956`; the remark on Sukhorukova et al.; the count `r²`
from `rf-duality` Statement 5(b); the rest of the list), or decline with a reason. Add **"On the
circle"** (the rebit: the width at `m`, citing `rb-toeplitz` / `rb-analysis` by statement number;
a worked example with numbers from a script in `runs/rf-width/` if one is cheap) and "On the
sphere" only if it says something the circle does not. Remove "Unfinished".

For each node write `reviews/<id>-response.md`: finding → applied / declined (one line each), and
every statement you changed. Each file must compile inside a copy of `nodes/main.tex` (under
`scratch/`); do not edit `nodes/main.tex`.

Read also: `reviews/REVIEWER.md`, `nodes/rf-duality.tex`, `nodes/fd-fock.tex`, `dictionary.tex`.

May write: `nodes/bo-hbar.tex`, `nodes/rf-width.tex`, `reviews/bo-hbar-response.md`,
`reviews/rf-width-response.md`, `runs/bo-hbar/`, `runs/rf-width/`, `test/bo-hbar/`,
`test/rf-width/`, `scratch/bo-hbar/`, `scratch/rf-width/`. Nothing else.

If time runs short, finish `bo-hbar` completely first. Reply as `_common.md` says.
