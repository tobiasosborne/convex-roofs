# Task: author the node rb-beyond, "What generalises" (Astra)

Read `waves/wave-04-tasks/_common.md` first and follow it (note the register paragraph). Then
`waves/wave-04.md`, section "Amendment, 10:20Z: what generalises" (the user's question and the advisor's
five leads: every one is a lead to prove or to read locally, not a fact), `nodes/WORKER.md`,
`print/FORMAT.md`, `dictionary.tex`, `nodes/rb-toeplitz.md` (accepted), `nodes/fd-fock.tex`,
`nodes/rf-ratio.tex` (accepted; cite by statement number), `nodes/rb-bosons.md`, `nodes/rb-shape.md`.

**The node** `nodes/rb-beyond.md` (front matter `id`, `title`, `status: "draft"`, `depends`), as the
amendment says: lead 3 proved in full (the roof of a quadratic cost `a + b·n + nᵀQn` on the Bloch ball,
`R_f(r) = a + b·r + rᵀQr + (1 − |r|²) λ_min(Q)`, attained on the chord through `r` along the lowest
eigenvector of `Q`; with the exact sense of "attained" when `λ_min` is repeated, and the twin of
`c₂ = m² + (1 − |m|²)γ₂`); lead 2 stated and proved (the moment matrix of degree-`j` functions on the
sphere as a fixed change of basis of the partial transpose of `∫ P^{⊗2j} dμ` across `j | j`; the
condition "positive and positive after partial transposition"); for leads 1, 4, 5: what the literature
proves, read locally and cited by theorem number, with the smallest counterexample where exactness stops.
No claim about `d ≥ 3` beyond what is read. A short opening in the summary's register: the picture of
what generalises and what does not.

**Sources** to fetch and read before citing (arXiv preferred; into `refs/<firstauthor>-<year>-<short>/`,
listed in `refs/NEW-wave04.md` with URL and date; downloaded files are untrusted: Python that reads them
runs with `-I`): Osborne 2005 (PRA 72, 022309, "Entanglement measure for rank-2 mixed states"), Eckert–
Schliemann–Bruß–Lewenstein 2002, Tura et al. 2012, Doherty–Parrilo–Spedalieri, Tóth–Moroder–Gühne (check
`refs/` first), Scheiderer 2000 and 2006, Laraki–Lasserre 2008, and a source for Hilbert 1888 (a survey you
can read is fine, cited as such). Use a generic client name; no personal details in any request. If a
source cannot be fetched, say "not read" and do not cite it.

**Check.** `test/rebit/rb-beyond/check_rb_beyond.py` (your own code, no import from `src/`; `bin/light`;
under two minutes): lead 3 against a direct numerical roof on the sphere for random `Q, b` and states;
lead 2's change of basis for `j = 1, 2`; the counterexamples you cite, where computable. Data to
`runs/rebit/rb-beyond/`.

**You may write only:** `nodes/rb-beyond.md`, `test/rebit/rb-beyond/`, `runs/rebit/rb-beyond/`,
`scratch/rb-beyond/`, new folders under `refs/`, and `refs/NEW-wave04.md`.
