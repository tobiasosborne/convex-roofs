## Common rules for every delegate of wave 7 (read carefully)

Repository: `/home/tobiasosborne/Projects/convex-roofs`, one shared git checkout; other delegates work in it at
the same time, each in its own paths. Older briefs say `/home/tobias/...` and "a laptop": read this path instead.

**Read first:** `CLAUDE.md` (binding), your role's brief (`reviews/REVIEWER.md` or `nodes/WORKER.md`),
`dictionary.tex`, the node's row in `dag.md` (`grep '^| <id> ' dag.md`; the file is large), then what your task
names. `NORTHSTAR.md` when you need the purpose.

**Rules**
- No git command that writes (`add`, `commit`, `stash`, `checkout`, `reset`, `worktree`). The orchestrator commits.
  Write only the paths your task allows. Do the work yourself; start no subagents.
- A confident, plausible, wrong claim is the one real failure. Write "open", "sketch", "numerical", "failed", "not
  yet reviewed" where that is the truth. If a statement of the node, of a brief or of this task is false, say so
  precisely with the counterexample, and give the strongest true statement.
- Keep proved, cited and computed apart. Read the local copy in `refs/` before citing, and cite by theorem or
  equation number; nothing from memory. A missing source is fetched into
  `refs/<firstauthor>-<year>-<shortname>-<arxivid>/`, or you say that it was not read. Requests to outside services
  carry no personal or project details. Nothing is published anywhere.
- Every general statement says what it is on the circle (accepted `rb-*` nodes, by statement number).
- Plain words, defined on the spot (`CLAUDE.md`, "The two standards"). No number typed by hand: it comes from `runs/`
  or from a script you name.

**This machine is shared with a Lean build that comes first.**
- Every script, test and LaTeX run: `nice -n 10 bin/light -- <cmd>` (2 threads, 4 GB). Python is `.venv/bin/python`
  (3.12; numpy, scipy, sympy, cvxpy, clarabel, matplotlib, pytest). Always `-B` for pytest.
- Split a slow check into independent parts and run them at the same time, at most two light jobs at once, and only
  one if `uptime` shows a load above 56. Never skip or thin out a check to save time.
- A script you write yourself should finish in about a minute unless a reliable answer needs longer. Ask the
  orchestrator (stop and say so) before anything over ten minutes, 4 GB or 2 threads.
- Disk is tight: keep `scratch/<your dir>/` under 50 MB and leave no large file behind.

Write your output file early and extend it. If you stop before the end, its first section is "Unfinished", saying
what is missing and where to resume.

**When you stop,** reply in 5–15 lines: verdict or what is delivered, every file written, what you checked and
how, what turned out false, what you did not check.
