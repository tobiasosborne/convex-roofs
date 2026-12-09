# Task: review round 1 of `bo-hbar` and of `rf-width` (Astra) — wave 5

Read `waves/wave-05-tasks/_common.md` first and follow it. Then `reviews/REVIEWER.md` (format,
verdicts, blocker / major / minor / nit), `CLAUDE.md` "The two standards" and rule 9, `dictionary.tex`.

Two Opus nodes (another provider), one after the other; one review file each.

**1. `nodes/bo-hbar.tex`** (`dag.md` row `bo-hbar`: commutator `[dΓ(A)/N, dΓ(B)/N] = dΓ([A,B])/N²`,
condensate variance, overlap `(1 − dist²)^N`, coherent-state limit with `ħ_eff = 1/N`). History: attack
`reviews/bo-hbar-attack.md`, author's response `reviews/bo-hbar-response.md` (F11 declined: check the
reason). Check: `test/bo-hbar/`, `runs/bo-hbar/` (the script writes to `scratch/` unless given
`--write-runs`). The node says nothing in it is a new theorem (Lieb–Solovej, Nam–Seiringer): check that
against `refs/` by number. Check "On the circle" against `rb-symplectic`, `rb-bosons` by statement number.

**2. `nodes/rf-width.tex`** (`dag.md` row `rf-width`: largest spread of mean costs at one average is
`2 min_W ‖f − y_W‖_∞`; `2λ_min a ≤ −R_{−f}(ρ) − R_f(ρ) ≤ 2a`). History: attack
`reviews/rf-width-attack.md`, response `reviews/rf-width-response.md` (one suggestion declined as not
proved). Check: `test/rf-width/check_rf-width.py`, `test/rf-width/circle_rf-width.py`, `runs/rf-width/`.
Prior work: Jiao et al. Lemma 10 (`refs/jiao-2015-minimax-functionals-1406.6956`), Sukhorukova et al.
On the circle: the width of `cos²θ` is `1 − |m|²`; `cos kθ` widest on a regular `2k`-gon: check both.

For each: are the numbered statements true and proved on the page; break them on small cases with your
own scripts under `scratch/review-bo-hbar/` and `scratch/review-rf-width/` (import nothing from `src/`
or `test/`); rerun the checks under `bin/light`.

**Write** `reviews/bo-hbar.md` and `reviews/rf-width.md`, each in the format of `reviews/REVIEWER.md`
(round 1). Round 1 rule: ACCEPT if only minor issues and nits remain.

**You may write only:** those two files and the two scratch folders. Do not edit the nodes. If time runs
short, finish `bo-hbar` completely first. Reply with each verdict line and the titles of the blockers
and major issues.
