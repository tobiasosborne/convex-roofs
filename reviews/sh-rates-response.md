# sh-rates — author's response (wave 5)

## Unfinished

Not started. The wave paused on 2026-12-09 (orchestrator's instruction) after `al-flow` was finished
for review; `nodes/sh-rates.tex` has **not been touched** in wave 5 and is exactly the wave-3 draft.
Nothing in it has been rechecked by this author.

Where to resume (the task text `waves/wave-05-tasks/finish-al-flow-sh-rates.md`, item 2):

1. Attack the node as a hostile reader: small and boundary cases; every citation against the accepted
   node or the local source in `refs/` by number (Rains' bound cited, not re-derived:
   `refs/rains-1997-separable-superoperators-quant-ph-9707002`); rerun its check under `bin/light`
   (wave-3 output in `runs/sh-rates/check_sh-rates.json`; leads only in `scratch/attack-sh-rates/`,
   unreviewed: `attack.py`, `attack_out.txt`, `stein.py`).
2. Make the boson-number exponents consistent with `bo-limits` (accepted 2026-12-09) and cite it by
   statement number.
3. Add "On the circle" (real states on span{00, 11}, `rb-formation` by number) and "On the sphere"
   (`qb-formation`, accepted, for rank-two two-qubit formation).
4. Make the check script write to `scratch/sh-rates/` unless `--write-runs`.
5. Compile inside the copy `scratch/sh-rates/main.tex`; then fill this file (findings → action, every
   statement changed).
