# Task: author the node rb-shape (Astra) — wave 4, vital

Read `waves/wave-04-tasks/_common.md` first and follow it. Then: `nodes/WORKER.md` (node format and
standards; `rb-*` nodes are written in the house Markdown of `print/FORMAT.md`, not LaTeX),
`print/FORMAT.md`, `nodes/rb-toeplitz.md` (the sibling node, drafted today by another delegate and under review: you
may cite it by statement number, marked "rb-toeplitz, not yet reviewed"), `nodes/rf-duality.tex`
(accepted; cite by statement number), `dictionary.tex` § "The rebit", and `explore/rebit/rebit.md`
§§2, 5 (the seed; unchecked). Data you may compare with (read only): `runs/rebit/astra/` (an
independent table) and, if present, `runs/rebit/core/` (the Opus library's tilings).

**The node** `nodes/rb-shape.md` (front matter: `id`, `title`, `status: "draft"`, `depends`):
*The roof as a surface over the disc.* `R_f` is the lower boundary of the convex hull of the curve
`(cos θ, sin θ, f(θ))`. The disc is cut into chords and flat polygons with corners on the circle (and,
where the roof is strictly convex in no direction, nothing else: say exactly what pieces can occur,
including whether an open set of the disc can be covered by a fan of chords through one boundary point,
or by chords that are not straight in any projection — find the truth). State and prove the general
structure for a trigonometric polynomial of degree `k` (how many corners a flat polygon can have; how
many polygons; how the chords vary between them; what happens at `|m| = 1`), then work out `k = 2, 3, 4`
completely: for `k = 2`, all quadratics (parallel chords); for `cos 3θ` and `cos 4θ` the full tiling,
chords outside the flat polygons included, with explicit formulas for the roof there if they exist; and
how the picture changes as the cost changes (as a coefficient passes through a value where a flat
polygon appears, splits or vanishes: describe these transitions for one one-parameter family of
quartics of your choice, with a script that shows it).

**Standards.** Elementary and self-contained; names given once in passing. Hypotheses named H1, H2, …;
structured Lamport-style proofs; constants explicit. End with "What the qubit adds" (one paragraph) and
"Is this the natural form?". Prior work: Sanyal–Sottile–Sturmfels *Orbitopes* is in
`refs/sanyal-2011-orbitopes-0911.5436/` (faces of the convex hull of trigonometric curves); cite only
what you read locally, by number; fetch a missing source into `refs/<firstauthor>-<year>-<short>/` and
list it in `refs/NEW-wave04.md`.

**Check.** `test/rebit/rb-shape/check_rb_shape.py` (header: question, exact command; under `bin/light`;
under two minutes), writing `runs/rebit/rb-shape/*.json`: the tilings of `sq`, `c3`, `c4`, `q4` from your
statements against an independent computation (your own code; do not import from `src/rebit/` or any
other `src/` folder), and the family of quartics. The node's "Check" paragraph names the data file.

**Proposed dictionary entries** at the end, if any.

**You may write only:** `nodes/rb-shape.md`, `test/rebit/rb-shape/`, `runs/rebit/rb-shape/`,
`scratch/rb-shape/`, new folders under `refs/`, and `refs/NEW-wave04.md`.
