# Task: author the node rb-schur (Astra)

Read `waves/wave-04-tasks/_common.md` first and follow it (note the register paragraph). Then
`nodes/WORKER.md`, `print/FORMAT.md`, `dictionary.tex` (§ "The rebit": the Schur parameters `γ_n`),
`nodes/rb-toeplitz.md` (accepted; cite by statement number), `explore/rebit/rebit.md` §4 (the seed:
Proposition C and its reading, by hand, unchecked; its sign/conjugation convention against the literature is a
`[GUESS]`), and `explore/rebit/ideas-neon.md` candidate 5 (unreviewed).

**The node** `nodes/rb-schur.md`: *Every mixed rebit has the same set of ensembles.* Proposition C (the disc of
admissible `c_n` given `c_1, …, c_{n−1}`; the radius recursion) proved in full; the reading: the Bloch number is
the first parameter `γ₁ = m`, an ensemble is the rest `(γ₂, γ₃, …)` in a product of closed discs, cut at the first
unimodular entry (atoms); so every mixed rebit's set of ensembles is parametrised by the same space. The centre
`γ = (m, 0, 0, …)`: the Poisson (harmonic) measure seen from `m`, exit law of a Brownian motion, cost = the
harmonic extension. The exact relation of `γ_n` to the literature's Verblunsky coefficients (sign, conjugation,
index): fetch B. Simon, "OPUC on one foot", arXiv:math/0502485, into `refs/simon-2005-opuc-one-foot/` (list it in
`refs/NEW-wave04.md`; generic client name; Python reading it runs with `-I`), read it, and cite by number; the
infinite statement is Verblunsky's theorem: cite it, do not reprove it. Neon's candidate 5 (chords and `γ₂`; flat
triangles map onto triangles) if you can prove it. Say plainly why these coordinates are right for the shape of
the set and wrong for the optimisation (cost is not linear in `γ`).

**Standards and check** as every `rb-*` node (structured proofs; "What the qubit adds", "Is this the natural
form?"; `test/rebit/rb-schur/check_rb_schur.py`, own code, `bin/light`, under two minutes; data to
`runs/rebit/rb-schur/`, including what a picture of "nested discs" needs: for `m = 0.35 + 0.2i` and three
ensembles, the discs and the points `γ₂, γ₃, γ₄`).

**You may write only:** `nodes/rb-schur.md`, `test/rebit/rb-schur/`, `runs/rebit/rb-schur/`, `scratch/rb-schur/`,
new folders under `refs/`, and `refs/NEW-wave04.md`.
