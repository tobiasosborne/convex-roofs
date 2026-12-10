# The algorithm strand: where it stopped (2026-12-10)

The user asked to wind up on 2026-12-10: "create the beautiful typeset artifacts these amazing
results deserve, commit and push all work", "then stop". Nothing is running. Do not restart
without the user's word.

## State

| node | state |
|---|---|
| `al-simplex`, `al-smoothed`, `al-lower`, `al-fast` | accepted |
| `al-copies` | draft; round 2 (Reviewer F): FIX NEEDED, one major |
| `al-noise` | draft; round 1 (Reviewer G): FIX NEEDED, no interval misses |
| `al-race` | draft; second report (partial), not yet reviewed |

The summary for readers is `algorithm/summary.md` (CR 9): `print/out/algorithm-summary.pdf`, and
the single-file page `print/out/artifacts/algorithm-summary.html`, published at
https://claude.ai/artifact/KRCk1LtfWMhosv8WZ2g9uu (republish with that address as `url`).

## What is owed, in order

1. **`al-copies`, round 3 (the last allowed).** The safety check of `src/al-copies/safeguard.py`
   forecasts an arithmetic error 10⁴ to 10⁸ times the recorded one and rejects the winning
   polynomial at ranks 5, 6, 8 and 16; the gold rows replay only with `--archived`. Base the check
   on the error already computed for the native operator, run the default path on the frontier,
   note that the noisy-state widths come from unrounded endpoints (`reviews/al-copies-F.md`,
   "Round 2").
2. **`al-noise`, round 2.** Write the two missing arguments into the node (purity rises with β;
   the version of Statement 4 that `thermal_metric.py` uses, without which the thermal row at 0.90
   is silver); the opening section: one draw per rank, `al-copies` is a draft, a source for the
   bound-entangled sentence (it is `nodes/al-race.md`); cite Gurvits–Barnum; labels; store the
   fields (`reviews/al-noise-G.md`).
3. **`al-race`:** import the prover's remaining tests, then a first review.
4. **The lower end at generic full rank** (`[0.03890, 0.55161]` at `d = 20`): the missing theorem is
   a computable bound on how far a field fitted at thousands of nearly product atoms can dip below
   the cost elsewhere.
5. **The coder** (waits for the Gemini quota): the copy pricing and the noisy-state certificates in
   Rust, as kernels of the package.
6. **The package** (not started): a core in Rust, a front end in Python, the heavy kernels on CPU
   threads or a GPU (`waves/algorithm-01-lower.md`, "What this becomes: a package").
7. **Typesetting the nodes.** `bin/roofs-pdf nodes` fails on the `al` family (558 faults, mostly
   displays too wide for the page, and two PNG figures where the format wants SVG); the old
   `print/out/nodes-al.pdf` predates the algorithm nodes. `summary/summary.tex` (CR 2) does not yet
   cover the algorithm nodes either.
