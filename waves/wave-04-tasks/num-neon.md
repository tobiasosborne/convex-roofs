# Task: the rebit numerics, independent implementation (Neon) — wave 4

Read `waves/wave-04-tasks/_common.md` first and follow it. Then `waves/wave-04-tasks/_numerics-spec.md`:
it is your whole statement and your output contract.

**Goal.** An implementation of the rebit roof that shares no code and no method with the others,
written from the specification alone, so that agreement means something.

- **Your method: geometry of the curve.** `R_f` is the lower boundary of the convex hull of the
  curve `θ ↦ (cos θ, sin θ, f(θ))`. Compute it *without* a general convex-hull library and without
  an optimisation solver: for a point `m`, the value is attained by an ensemble of at most 3 points
  of the curve (Carathéodory in the plane), so search over chords (2 atoms) and triangles (3 atoms)
  whose planar convex hull contains `m`, minimising the interpolated height, with a coarse global
  search followed by local refinement of the angles (Newton or golden-section; your choice). Show
  in your README why your search cannot miss the optimum at the resolution you use, or say plainly
  that it can and how you tested it (for instance: the lower plane through your optimal atoms must
  lie below the whole curve; check that on a fine grid and report the worst violation).
- Write `src/rebit-neon/` (numpy and scipy.optimize's scalar root finders allowed; no
  `scipy.spatial`, no `cvxpy`, no `scipy.optimize.linprog`; no import from other repo code),
  `runs/rebit/neon/roof.csv` and `runs/rebit/neon/README.md` exactly as the spec says, and a test
  `test/rebit-neon/` (pytest, under two minutes under `bin/light`).
- In `runs/rebit/neon/FINDINGS.md`: anything surprising, and one paragraph answering, from what you
  saw: what is the most beautiful true statement about these roofs on the circle that you would
  want a reader to see in a picture?

**You may write only:** `src/rebit-neon/`, `test/rebit-neon/`, `runs/rebit/neon/`,
`scratch/rebit-neon/`. Do not read `src/rebit/`, `src/rebit-astra/` or the other `runs/rebit/*`
folders: independence is the point.
