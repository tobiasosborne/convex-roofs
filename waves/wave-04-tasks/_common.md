## Common rules for every delegate of wave 4 (read carefully)

Repository: `/home/tobias/Projects/convex-roofs` (a shared git checkout on one laptop; other agents
work in it at the same time, each in its own paths). Wave 4 is about the **rebit**: a qubit with
real amplitudes, whose pure states form a circle and whose states form a disc.

**Read first:** `waves/wave-04.md` (the advisor's brief for this wave), `CLAUDE.md` (binding
rules; for `rb-*` nodes the wave brief overrides it: they are Markdown, not `.tex`),
`explore/rebit/rebit.md` (the seed: §1 conventions are FINAL and binding; the mathematics in it is
one author's unchecked hand work: re-derive anything you use), then the files your task names.

**Conventions (from `explore/rebit/rebit.md` §1, binding):** `ρ = (I + zZ + xX)/2`, Bloch number
`m = z + i x`, `|m| ≤ 1`; pure rebit `P(θ) = (I + cos θ Z + sin θ X)/2`, so `m = e^{iθ}` on the
circle; a measure `μ` on the circle has coefficients `c_ℓ = ∫ e^{iℓθ} dμ(θ)`, and its mean is `ρ`
exactly when `c_1 = m`; a cost `f` has `f̂_ℓ = (1/2π)∫ f(θ) e^{−iℓθ} dθ`; `𝕋_k(c)` is the
`(k+1)×(k+1)` matrix with entries `c_{l−j}`; the rebit roof is
`R_f(m) = min{ ∫ f dμ : μ a probability measure on the circle with c_1 = m }`.

**Rules**
- No git commits, no `git add`, `git stash`, `git checkout`, `git reset`. The orchestrator commits.
  Never touch files outside the paths your task lets you write.
- Do the work yourself. Start no subagents (except, if your task allows it, a Sonnet or Haiku
  helper for fetching or reading sources). Never use Claude Fable for anything.
- Nothing is "proved" or "accepted" because you say so: only an independent review accepts a
  node. Write "open", "sketch", "numerical", "failed", "not yet reviewed" where that is the truth.
  A confident, plausible, wrong claim is the one real failure. If a claim of the seed is false,
  say so precisely, with the counterexample, and give the strongest true statement.
- Numbers live in `runs/`: no number is typed by hand into a document; it comes from a data file
  written by a script whose header gives its question and its exact command.
- Run everything heavy under `bin/light --` (2 threads, 4 GB; `-m 6` for 6 GB). Python is
  `.venv/bin/python` (3.12; numpy, scipy, cvxpy 1.9.4, clarabel, matplotlib present). Node is on
  the PATH. Code that reads a downloaded file runs with `python -I`.
- Elementary and self-contained (CLAUDE.md, "The two standards"): the reader knows linear algebra,
  probability, basic quantum mechanics and what a Fock space is. Names like Toeplitz, Verblunsky,
  Fejér–Riesz are given once, in passing; the statement is made in elementary terms.
- No personal details of anyone in any request to an outside service; a generic client name.
  Nothing is published anywhere (no uploads, no pushes, no gists, no artifacts).
- If you are stopped or run out of time, save what you have, with a first section "Unfinished"
  that says exactly what is missing and where to resume.

**When you stop:** reply in 5–15 lines: what is delivered (every file you wrote), what was
checked and how, anything in the seed or the brief that turned out false, what is unresolved.

**Register (the advisor, 09:57Z, after the user's verdict on the summary: "exactly the kind of artifact i
was hoping for. right level of illustration and intuition vs equations").** `rebit/summary.md` is the house
reference for register: its ratio of pictures and intuition to equations, its voice. Every text of this
wave a reader sees (paper sections, page texts, film script, captions) is measured against it: the
picture and the plain statement first, then the proof.
