# Task: apply the final reading's sentence edits to the rebit paper, verbatim (Sonnet)

Read `waves/wave-04-tasks/_common.md` first and follow it. Then the final reading `reviews/read-paper-3.md` (round 3 of
3, Astra). It lists, under "19 partly resolved" and "Remaining sentence edits", eleven edits: each quotes a sentence of
`rebit/paper.md` and gives its replacement. Two of them (the §14 ledger) are made in the generator
`scratch/rebit-paper/status.py`, not in the paper.

**Do exactly these edits, word for word, and nothing else** — no other rewording, no layout changes:
1. §8/§12, `rb-bosons` Statement 5: replace the quoted sentence by the reviewer's replacement; and "is open" → "remains
   open here" in "An elementary closed form at general $N$ is open."
2. Fig. 1: "their weighted mean is $m$" → "their weighted mean approximates $m$".
3. §1: delete "; every number names its file in `runs/rebit/`".
4. §4: append " for a nonaffine cost, while $y=f$ works for an affine cost" before the period of "At an interior point
   Theorem 2 gives a plane under the curve that touches the roof."
5. §4: "Neither reaches the rim: a density" → "A density".
6. Proposition 17: "by touching tests" → "by touching tests in the open disc".
7. §13: "A double lowest eigenvalue" → "In the open ball, a double lowest eigenvalue".
8. §13: "describes the sphere moments of degree four or five is open" → "... is left open by the cited results".
9. §14: "each value bracketed" → "each interior value bracketed".
10. `status.py`: delete " and its minors were applied" from the generated "Reviewed." sentence.
11. `status.py`: delete the generated sentence "**This paper itself** had two independent readings (both not ready);
    this is its third version, not yet read again." and in its place generate: "**This paper itself** had three
    independent readings by a model from another provider; the third found no false statement once the eleven sentence
    edits it named were made, and they are made here."

Where a quoted sentence spans a line break in the source, match it across the break. If any quoted sentence is not
found, stop and report it; do not improvise.

**Check:** a small script `scratch/rebit-paper/apply-final.py` (run with `python3 -I`) that asserts each old text is
absent and each new text present; `status.py --check` exits 0; rebuild with
`bin/light -- bin/roofs-pdf rebit-paper --single --proof` (no warning; `node print/check/single.mjs
print/out/artifacts/rebit-paper.html` passes); the reader's checker `bin/light -- .venv/bin/python -I
scratch/read-paper-3/check.py` passes; page count still 35.

**You may write only:** `rebit/paper.md`, `scratch/rebit-paper/`, `print/out/rebit-paper*`,
`print/out/artifacts/rebit-paper.html`. Time: about 20 minutes. Reply in 3–6 lines.
