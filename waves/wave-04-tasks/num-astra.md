# Task: the rebit numerics, independent implementation (Astra) — wave 4

Read `waves/wave-04-tasks/_common.md` first and follow it. Then `waves/wave-04-tasks/_numerics-spec.md`:
it is your whole statement and your output contract.

**Goal.** An implementation of the rebit roof that shares no code and no method with the others,
written from the specification alone, so that agreement means something.

- **Your method: the dual.** `R_f(m) = max { a + Re(conj(b) m) : a real, b complex,
  f(θ) − a − Re(conj(b) e^{iθ}) ≥ 0 for all θ }` (a linear programme with infinitely many
  constraints). Solve it to high accuracy by an exchange (cutting-plane) method or another method
  of your choice that certifies the constraint on the whole circle (e.g. a fine grid followed by
  local refinement of the minima of `f − y`, with a bound on what the grid can miss from a
  bound on `f''`). Recover an optimal ensemble from the contact points (the minima of `f − y`)
  by a small linear programme in the weights. Do not use a semidefinite programme or a convex-hull
  routine (the other two implementations do).
- Write `src/rebit-astra/` (your code; numpy and scipy allowed; no import from `src/rebit/` or
  any other repo code), `runs/rebit/astra/roof.csv` and `runs/rebit/astra/README.md` exactly as the
  spec says, and a test `test/rebit-astra/` (pytest, under two minutes under `bin/light`) that checks
  your solver on cases you can do by hand (e.g. `f = 1`, `f` affine, `f = cos²θ` at `m = 0`).
- When your table is written, compare it with the closed formulas you can derive yourself, and
  report in `runs/rebit/astra/FINDINGS.md` anything surprising (non-unique optima, degenerate
  points, points where your certificate is weak).

**You may write only:** `src/rebit-astra/`, `test/rebit-astra/`, `runs/rebit/astra/`,
`scratch/rebit-astra/`. Do not read `src/rebit/`, `src/rebit-neon/` or the other `runs/rebit/*`
folders: independence is the point.
