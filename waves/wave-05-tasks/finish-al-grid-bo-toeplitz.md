# Task: finish `al-grid` and `bo-toeplitz` for review (wave 5, track A)

Read `waves/wave-05-tasks/_common.md` first and follow it.

You are an Opus author. Two wave-3 drafts by earlier Opus authors, one after the other.

**1. `nodes/al-grid.tex`** (A8: a grid of rays with covering radius `h < √λ_min` brackets the roof,
`U − m_f(h) − h osc f/(λ_min − h²) ≤ R_f ≤ U`; a sharper form; `O(h²)` for smooth costs; a certified
lower end). Its attack in wave 3 was cancelled before it wrote anything, so no attack file exists. Do:
reread the whole node critically as its own attacker (try the qubit and qutrit cases, the boundary
`h² = λ_min`, the claim that without `h² < λ_min` the lower end can exceed the upper; rerun
`test/al-grid/` under `bin/light`); fix what is wrong and list every change. Add **"On the circle"**:
a grid on the circle against `rb-toeplitz` (its grid rates `1/M²`, `1/G²` with statement numbers)
and `rb-numerics`; and **"On the sphere"** only if it says something the circle does not (the
qubit grid of the node's own example).

**2. `nodes/bo-toeplitz.tex`** (B8: exact sandwich `R_f(σ̃_N) ≤ L_N^T ≤ R_{B_N f}`; two-sided bound;
`O(1/N)` for polynomial costs; the plan's monotone convergence is false). Attack
`reviews/bo-toeplitz-attack.md` (stopped "Unfinished", but its findings M1, S1, S2, N1… are
usable): apply every finding or decline with a reason; the attack's three missing tests are optional
(do the general qutrit SDP test of the sandwich if it is cheap). S2 asks the dictionary to adopt a
modulus convention: do not edit `dictionary.tex`; write the proposed entry at the end of the node.
Add **"On the circle"** (the Toeplitz levels for rebit condensates, citing `rb-bosons` by statement
number) and "On the sphere" only if it differs.

For each node write `reviews/<id>-response.md`: finding (or self-found issue) → applied / declined,
one line each, and every statement you changed. Each file must compile inside a copy of
`nodes/main.tex` under `scratch/`; do not edit `nodes/main.tex`. Scripts write to `scratch/` unless
given `--write-runs`.

Read also: `reviews/REVIEWER.md`, `nodes/rf-duality.tex`, `nodes/fd-fock.tex`, `nodes/bo-lift.tex`,
`nodes/bo-lastparticle.tex`, `nodes/rb-toeplitz.md`, `nodes/rb-bosons.md`, `dictionary.tex`.

May write: `nodes/al-grid.tex`, `nodes/bo-toeplitz.tex`, `reviews/al-grid-response.md`,
`reviews/bo-toeplitz-response.md`, `runs/al-grid/`, `runs/bo-toeplitz/`, `test/al-grid/`,
`test/bo-toeplitz/`, `scratch/al-grid/`, `scratch/bo-toeplitz/`. Nothing else.

If time runs short, finish `al-grid` completely first. Reply as `_common.md` says.
