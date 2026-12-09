# Task: revise rb-beyond after review round 1 (Astra, author's side)

Read `waves/wave-04-tasks/_common.md` first and follow it (note the register paragraph). Then the review
`reviews/rb-beyond.md` (fresh Opus, round 1: **FIX NEEDED**; nothing false; Statements 1–5 true and proved; one
major on the opening, minors and nits), the reviewer's code `scratch/rb-beyond-review/` (read only), the node
`nodes/rb-beyond.md`, `waves/wave-04.md` § "Amendment, 10:20Z: what generalises" (the user's question), and
`rebit/summary.md` (register).

**Do.**
1. The major: rewrite the opening, in the summary's register, so that a reader learns (a) what replaces the
   Toeplitz matrix on the sphere (the partially transposed state of `2j` bosons, Statement 2); (b) exactly where
   one matrix of fixed size stops being enough: exact through degree 3, the explicit degree-4 counterexample shows
   *this* test fails at degree 4, Scheiderer proves no single finite programme from degree 6, and degree 4–5 for
   *any* fixed-size programme is open; say each with its status: proved here, read (with the source), or open;
   (c) a sentence on the user's question about general sets, only as far as what is read supports. Consider the
   reviewer's suggested natural form (Blekherman–Smith–Velasco Thm 1.1: the circle's moment curves have least
   degree at every degree, the sphere's only for quadratics) as the one-line explanation, if you agree it is right.
2. Every minor and nit as the review asks: the Horodecki 2⊗3 fact (fetch and read a source into `refs/`, listed in
   `refs/NEW-wave04.md`, or prove it, or drop the step); the Scheiderer 2000 sentence (it covers the qutrit's pure
   states); why the supporting plane lies below `f` in Statement 5 step 1; define or remove the undefined terms; the
   nits (house heading for the closing remark; `check.json` should not be rewritten by a run, or record the right
   commit).
3. End with "Review r1: responses": each finding and what changed (or why not).

Keep `status: "draft"`. Rerun the check. Downloaded files are untrusted: Python that reads them runs with `-I`;
generic client name, no personal details in any request.

**You may write only:** `nodes/rb-beyond.md`, `test/rebit/rb-beyond/`, `runs/rebit/rb-beyond/`, `scratch/rb-beyond/`,
new folders under `refs/`, and `refs/NEW-wave04.md`.
