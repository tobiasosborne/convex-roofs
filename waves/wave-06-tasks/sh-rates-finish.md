# Task: finish `sh-rates` for review (wave 6)

Read `waves/wave-06-tasks/_common.md` first and follow it. Then `waves/wave-06.md` (for context:
this node is the existing statement closest to "standard many-copy theory": rates of a source
that emits blocks of bosons).

You are the author (Claude Opus 5.5). Node: `nodes/sh-rates.tex` (a wave-3 draft in the older
LaTeX node format; it stays `.tex`; macros in `nodes/macros.tex`). It has five statements:
repeated blocks (all four rates of a mixture of condensates lie in one window of width
`ε_N` around the mean entropy), one growing block, formation as a minimum over sources with both
limits named, the other order of limits, and "distillation from copies of `ρ` is not a roof".
A reviewer of the other provider (Astra) will review it when you are done.

Do what `reviews/sh-rates-response.md` lists under "Where to resume", items 1–5, and fill that
file (finding → action, every statement changed):

1. Attack the node as a hostile reader: small and boundary cases; every citation against the
   accepted node or the local source in `refs/` by number; rerun its check under `bin/light`.
2. Make the boson-number exponents consistent with `nodes/bo-limits.tex` (accepted) and cite it
   by statement number.
3. Add "On the circle" (real states on span{00, 11}; `nodes/rb-formation.md` by number) and "On
   the sphere" (`nodes/qb-formation.md`).
4. Make the check script write to `scratch/sh-rates/` unless `--write-runs`.
5. Compile inside a copy (`scratch/sh-rates/main.tex`), not in `nodes/`.

And one addition for this wave: a closing remark, "In the language of sites", that says in the
notation of `waves/wave-06.md` what Statements 1 and 3 are: a source of independent blocks is a
lattice whose sites are the blocks; inside a block the particles are bosons. Two sentences, no
new claims.

May write: `nodes/sh-rates.tex`, `reviews/sh-rates-response.md`, `src/sh-rates/`,
`test/sh-rates/`, `runs/sh-rates/` (only with `--write-runs`), `scratch/sh-rates/`. Nothing else.

Reply as `_common.md` says.
