# bo-toeplitz — author's response to the wave-3 attack (wave 5)

Author: Claude Opus 5.5 (the wave-3 author's provider). Attack: `reviews/bo-toeplitz-attack.md`
(Opus, stopped "Unfinished"; it found no false statement and no gap). Every finding is applied or
declined below, the "Unfinished" items are settled, and "On the circle" and "On the sphere" are
added. Status stays `draft`, not yet reviewed.

## Findings → action (one line each)

| Finding | Action |
|---|---|
| M1 — "the cost blur costs order N^{-1/2}" for \|y_Z\| at I/2 was only numerical (N ≤ 30) | **applied, by proof**: new Statement 5. The level is exactly `C(2m+1,m)/2^{2m+1}`, m = ⌊N/2⌋, for every N, with `3/(8√m) ≤ L − R ≤ 1/√(2m)`. Proof: phase averaging gives a Dicke-diagonal LP; order statistics of uniforms show the Dicke energies `c_j` are smallest in the middle; a coin argument gives the odd-N value. Checked in exact rationals for N ≤ 60 |
| S1 — letters with several meanings | **applied** for the local ones: `s = r/(N+r)` removed; `t = η_N`, `t = η̃_N` → `τ`; overlap `s = Tr(P_wP_z)` → `χ`; weights `t_a` → `q_a`; `t = \|z_0\|²` in the Check → `x`. **Declined** for bold **r** (Bloch vector) and the Beta variable `U`: both are the dictionary's own notation (`dictionary.tex`, "The qubit": bold **r** is the Bloch vector and plain r the rank; "Error terms": `ε_N = E m_f(√(1−U))`, `U ~ Beta`), and `U_N`, `U_{N,k}` always carry indices. `b_N` is kept (the plan's name, one index), with a note that it is not the clash table's `b_{N,ℓ}` |
| S2 — the modulus convention silently changes the dictionary's `ε_N` | **applied as instructed**: the dictionary is not edited; the proposed entry ("Modulus convention", after "Oscillation, modulus") is written at the end of the node, saying that statements stay true and quoted values of `ε_N` can only decrease |
| N1 — Berezin–Lieb is on disk (Lieb–Solovej) | **applied**: cited, read locally: introduction p. 2 and Eq. (4) (p. 5). Noted precisely that their form is for `Tr g(ρ)` with `g` convex or concave, and that our unconstrained form needs only positivity of `T_N`, `T_N(1) = I` and a test on condensates |
| N2 — 3 of 427 SDPs flagged inaccurate, not said | **applied** (number from `runs/bo-toeplitz/check.txt`) |
| N3 — "cannot be improved for any r, N" while (bot-twosided) needs N ≥ 2 | **applied**: the lower side `−ε_N` holds for N ≥ 1 by Statement 1; sharpness stated for every N ≥ 1 |
| N4 — `m̂_f` called "the largest mean change of f" | **applied**: "the largest mean of the modulus `m_f` … built from `m_f`, not from `f`" |
| N5 — LNR year not checkable from the local v3 | **applied**: cited as arXiv:1310.2200v3, 2014 (the v3 date on its first page) |
| Positive finding — `a_1` asymptotically sharp | **applied**: added to Statement 3 with a two-line proof (`W = diag(1,−1,…,−1)` gives exactly `2(r−1)/(N+r)`), credited to the attack |
| Unfinished 1 — general qutrit SDP test of the sandwich | **done** (optional, cheap): `test/bo-toeplitz/check_bo_toeplitz_qutrit.py` → `runs/bo-toeplitz/check-qutrit.txt`, r = 3, three random degree-2 costs, three random non-diagonal full-rank states, N = 2, 3, 4; `T_N(f)` built two independent ways (agree to rounding); Husimi mean of the minimiser = σ̃_N; right side against a grid ensemble of `B_N f`; left side against `L^pol_6(σ̃_N)` (weak at these N, said so); Statement 4(i). All pass |
| Unfinished 2 — sample the rounding (bot-round) on a non-minimising Γ | **declined** (optional): the algebra of steps ⟨2⟩1–⟨2⟩3 was rechecked by hand, and the qubit check tests the resulting bound at the minimisers |
| Unfinished 3 — prior-work check partial | **done**: see N1 |

## Self-found issues

| Issue | Action |
|---|---|
| Citations of `bo-lastparticle` by "Statement 1 / Statement 2" and "first proof, step ⟨2⟩1": its statements are unnumbered, and the construction is in the statement "Keep the last particle" and step ⟨1⟩2 of its proof (step ⟨2⟩1 there is a different bound) | applied: cited by title and step; a sentence notes that splitting Γ into pure components first gives the same conditional law of `w` given `z` |
| `rf-continuity`, "Statement 1": unnumbered; the bound used is the part without H3 of its first statement | applied |
| `fd-fock`, "step ⟨2⟩2 of the decomposition proof": made precise ("Finite orthogonal decomposition") | applied |
| Statement titles unnumbered while the text says "Statement 1 … 4" | applied: titles numbered 1–5 |
| Test scripts wrote to `runs/` unconditionally | applied: `scratch/bo-toeplitz/` by default, `--write-runs` for `runs/` |

## Statements changed

- **Statement 3**: added the sharpness of `a_1` (new last sentence and new step ⟨1⟩2). Bounds unchanged.
- **Statement 4(ii)**: "for any r, N" → "for any r and any N ≥ 1", with the reason.
- **Statement 5 (new)**: the level of \|y_Z\| at I/2, exactly, for every N, and its two-sided bound.
- Statements 1 and 2: unchanged in content; only letters renamed and citations corrected.

Nothing in the node turned out false. The dag's "the plan's monotone convergence is false" is
confirmed by Statement 4(i) (both signs for a linear cost at every state other than `I_V/r`) and,
at a fixed full-rank state, by Statement 5 and the check (`|y_Z|` at Bloch vector (0.3, 0, 0.4) has
level below the roof for N ≥ 4, at I/2 above it).

## Added: "On the circle" (our reading, not reviewed separately)

`T_N(f)` needs the cost on the whole sphere (a circle cost fixes one number per diagonal,
`rb-bosons` Statement 3), so at a rebit target the sandwich is the qubit one, with blurred Bloch
number `Nm/(N+2)`; for a linear cost the level minus the roof is `−2 Re(b̄m)/(N+2)`. The circle
separates the two halves. **Blurring the cost** has an exact circle form: lifts of real ensembles
are `D_a 𝕋_N(c) D_a†` (`rb-bosons` Statement 1), so over real ensembles the right side is one SDP in
an (N+1)×(N+1) Toeplitz matrix, `R^ℝ_{B_N f}(m) = min Tr(T_N(f) D_a 𝕋_N(c) D_a†)` (with
`rb-toeplitz` Statement 2); the two meanings of "Toeplitz" meet there. **Blurring the state** has no
circle form for N ≥ 2: no measure on the circle makes real condensates a measurement (the average
is `D_a 𝕋 D_a†`, a multiple of I only if 𝕋 ∝ diag(1/b_{N,j}), not Toeplitz for N ≥ 2; the uniform
average `diag(b_{N,j})` is checked in `runs/bo-toeplitz/check-exact.txt`). Last-particle rounding
also leaves the circle (`rb-bosons` Statement 8), so for a rebit target Statement 2 brackets the
qubit roof, which can be below the rebit roof (`rb-real` Statement 1).

## Added: "On the sphere"

Short: the node's check is the qubit; its quantities at r = 2; Statement 5 lives there; the sphere
has both halves of the sandwich because its condensates do form a measurement.

## Checked, and how

- `bin/light -- .venv/bin/python test/bo-toeplitz/check_bo_toeplitz.py` (to `scratch/`, 28 s): output identical
  to `runs/bo-toeplitz/check.txt` apart from its header; `runs/` left as committed.
- `… check_bo_toeplitz_exact.py --write-runs` (5 s): Statement 5 in exact rationals, N ≤ 60, and the
  circle average. ALL CHECKS PASSED.
- `… check_bo_toeplitz_qutrit.py --write-runs` (19 s): ALL CHECKS PASSED.
- By hand: every step of Statements 1–4 again (the η_N and η̃_N splittings, step ⟨2⟩2–⟨2⟩3 of
  Statement 2, the Beta law, the linear-cost formula), and every step of Statement 5.
- The node compiles inside a copy of `nodes/main.tex` (`scratch/bo-toeplitz/main-bo-toeplitz.tex`);
  one overfull line of 2.8 pt remains (it was 8.7 pt before), no other warnings.

## Unresolved

As in the node's remark: order 1/N without `λ_min` for smooth non-polynomial costs; the best
interpolation between `b_N` and `η_N osc f`. The proposed dictionary entry awaits the orchestrator.
