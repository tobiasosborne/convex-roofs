# bo-rate — response to round 1 (wave 7)

Applied by Claude Opus 5.6. **Done: `bo-rate` is finished; status `accepted` set in `\nodehead`.**
Round 1 was ACCEPT, so nothing beyond the review's texts went into the node.

| Finding | Action |
|---|---|
| m1 "On the circle" | Applied word for word, up to and including "of leading coefficient $2$ instead of $5$." The extension to `z ≠ 0` and the Bell bounds are left out: they are unreviewed and stay a proposal in `reviews/bo-rate.md`. Header dependency `rb-formation`, Statements 1 and 3, added |
| m2 closest prior results | Applied word for word |
| m3 formula of the relative entropy | Applied word for word |
| m4 two representation facts | Applied word for word, both insertions |
| m5 range and window of Statement 2 | `check_bo-rate.py` computes the threshold and the window at `s = 4/5` in floating point and prints them into `check.tex`, with the certified interval of the remainder. It asserts that the remainder lies in the window. The review's sentence is in the node without the clause about continuity |
| m6 pure and separable states | Applied word for word |
| m7 `dag.md` row | Not done here (orchestrator's) |
| nit (a) | Applied word for word |
| nits (b), (c) | (b) not in the task, unchanged. (c) partly met: the script now tests the window of Statement 2 at `N = 262144`; it still does not test `e_N` or the sector comparison |

**Rerun.** `nice -n 10 bin/light -- .venv/bin/python test/bo-rate/check_bo-rate.py`: 13 s, 20 certified levels. Against
the previous `runs/bo-rate/`, `levels.csv` differs only in its commit line and `check.tex` only in its commit line and
one new line; `rate.png` is byte-identical. The recorded commit is the one checked out during the run; the change to the
script was not yet committed. New numbers, all from `runs/bo-rate/check.tex`: threshold 233507.5, window
[−0.661, 6.380], remainder at `N = 262144` in [2.141224, 2.141230]. They agree with the review's.

**Compiled** in `scratch/w7-bo-rate/` inside a copy of `nodes/main.tex`: no error, no undefined reference, no overfull
line in this node.
