# Task: author the node rb-toeplitz (Astra) — wave 4, vital

Read `waves/wave-04-tasks/_common.md` first and follow it. Then: `nodes/WORKER.md` (node format and
standards; the theory-node rules hold, except that `rb-*` nodes are written in the house Markdown of
`print/FORMAT.md` instead of LaTeX), `print/FORMAT.md` (how to write statements, hypotheses and the
Lamport-style structured proof in Markdown: `::: statement`, `::: proof`, `::: {.step}`, `::: pf`,
`::: {.step .qed}`), `nodes/fd-ensembles.tex` and `nodes/rf-duality.tex` (house style; rf-duality is
accepted and may be cited by statement number), `dictionary.tex`, and `explore/rebit/rebit.md` §§1–3
(the seed; its §1 conventions bind; its proofs are compressed and unchecked).

**The node** `nodes/rb-toeplitz.md` (front matter: `id`, `title`, `status: "draft"`, `depends`):
*The roof of a trigonometric polynomial of degree k is one semidefinite programme of size k+1.*
Its content, from the wave brief: the programme (`explore/rebit/rebit.md` Theorem A); the two classical
lemmas proved in full on the page (a nonnegative trigonometric polynomial of degree ≤ k is `|q|²` with
`q` an algebraic polynomial of degree ≤ k; the coefficient sequences `(1, c_1, …, c_k)` of probability
measures on the circle are exactly those with `𝕋_k(c) ⪰ 0`), with the seed's two risky steps done
carefully (roots on the circle in Fejér–Riesz; closedness and separation in Carathéodory–Toeplitz);
the dual, the contact set as the zeros of `q`, the complementary slackness `𝕋_k(c*) q = 0` and reading
the atoms off the kernel; the atom counts (some optimal ensemble has ≤ 3 atoms; the contact set up to
k points; non-uniqueness, with the `cos 4θ` example); no optimal measure has a density when `f` is not
affine and `|m| < 1`; and the table "which measures we allow, which programme we get", every rate in it
either proved, or measured (by a script of yours) and labelled "numerical", or labelled "open". The seed
labels several rates `[GUESS]`: prove them, measure them, or leave them open; never promote a guess.

**Standards.** Every statement elementary and self-contained, names (Toeplitz, Fejér–Riesz,
Carathéodory) given once in passing. Hypotheses named H1, H2, …; constants explicit. End with
"Is this the natural form?" and "On the circle" is automatic here: instead add "What the qubit adds"
(one paragraph). Prior work: name the closest classical results; cite a source only after reading it
in `refs/` (index `refs/README.md`) by theorem number; fetch a missing source (arXiv preferred) into
`refs/<firstauthor>-<year>-<short>/` and list it in `refs/NEW-wave04.md` (create it if absent) with URL
and date. If you cannot read a source, say "not read" and do not cite it.

**Check.** `test/rebit/rb-toeplitz/check_rb_toeplitz.py` (header: question, exact command), run under
`bin/light`, under two minutes, writing `runs/rebit/rb-toeplitz/*.json`: Theorem A against a direct
linear programme on a fine grid for random trigonometric polynomials of degree 2–5 and random states,
the kernel/atoms reading, the non-uniqueness example, and whatever rates you measure. Write your own
code: do not import from `src/rebit/` or any other implementation in `src/` (another delegate is
writing `src/rebit/` now, and independence matters). The node's "Check" paragraph names the data
file and quotes from it.

**Proposed dictionary entries** at the end, for every symbol not in `dictionary.tex` (the seed's list
is a start; the orchestrator adds them).

**You may write only:** `nodes/rb-toeplitz.md`, `test/rebit/rb-toeplitz/`, `runs/rebit/rb-toeplitz/`,
`scratch/rb-toeplitz/`, new folders under `refs/`, and `refs/NEW-wave04.md`.
