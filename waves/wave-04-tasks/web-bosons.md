# Task: interactive page 2, "Bosons on a circle" (Opus)

Read `waves/wave-04-tasks/_common.md` first and follow it (note the register paragraph). Then
`waves/wave-04-tasks/web-roof.md` (the first page's task: every standard, the build, the test discipline
and the single-file contract hold here too), `rebit/web/README.md` and the first page's source
`rebit/web/` (reuse its design, its tokens and its build; keep the family look), the critique of page 1
`reviews/critic-web-roof-r1.md` (learn from it), `rebit/summary.md` (register), and the node
`nodes/rb-bosons.md` (ACCEPT in round 1; its statements are what the page shows) with its data
`runs/rebit/rb-bosons/`.

**The page.** *Bosons on a circle*: the reader chooses `N` (2 to about 24) and a cost (the five examples, or
the coefficients) and a state `m`; the page shows the `(N+1)×(N+1)` matrix `G` of the cheapest `N`-boson
state, against the Toeplitz matrix of the cheapest mixture of real condensates (constant along diagonals:
make the eye see "constant along diagonals" at once); the level `L_N` against the roof as `N` grows; and
for `cos²θ` at `m = 0` the offending state of `bo-gap` as a checkerboard. Everything computed in the page
(a small semidefinite solver in JS is a real job: for `N` up to ~24 a simple projected-gradient or
interior-point method on these tiny matrices is fine; or use the closed forms the node proves where they
exist, and say which). One idea at the top in plain words: *a mixture of condensates is a matrix that is
constant along its diagonals; the bosons can do better exactly because they are allowed matrices that
are not*.

**Build and test** as page 1: source `rebit/web/bosons.html` (+ `rebit/web/js/bosons*.mjs`), the build
writes `print/out/artifacts/rebit-bosons.html` (single file, contract as in the wave brief), and
`test/rebit/web/bosons.test.mjs` runs the page's own functions against `runs/rebit/rb-bosons/levels.json`
and the matrices in `runs/rebit/rb-bosons/exact.json`. Shots desk and phone, light and dark, into
`rebit/web/shots/bosons-*.png`; look at them and improve.

**You may write only:** `rebit/web/bosons.html`, `rebit/web/js/bosons*.mjs`, `rebit/web/build.mjs` (add the
second page; keep page 1 building identically), `rebit/web/README.md` (a section for this page),
`test/rebit/web/bosons.test.mjs`, `rebit/web/shots/bosons-*.png`, `print/out/artifacts/rebit-bosons.html`,
`scratch/rebit-web-bosons/`. Time: about 90 minutes.
