# Task: the film's `make.py --check` must not delete the stills (Sonnet)

Read `waves/wave-04-tasks/_common.md` first and follow it. The last film critique (`reviews/critic-film-r3.md`, "One
existing build issue surfaced") found that `rebit/film/make.py --no-data --check` passes but deletes all 17 saved stills
in `rebit/film/stills/`: the stills cleanup (around line 200) runs before the `--check` branch returns.

**Do:** make `--check` (and any other mode that writes no stills) leave `rebit/film/stills/` untouched; delete old stills
only in a mode that writes new ones. Change nothing else in the film or its output.

**Test in a copy, never in place:** copy `rebit/film/` and what `make.py` reads into `scratch/film-check-fix/` (or run
with a path argument if the script has one), run `--no-data --check` there under `bin/light`, and show the stills before
and after (same 17 files, same checksums). Then run `bin/light -- .venv/bin/python rebit/film/make.py --no-data --check`
in place once and confirm with `sha256sum rebit/film/stills/*.png` before and after that nothing changed. Add one line to
`rebit/film/README.md`.

**You may write only:** `rebit/film/make.py`, `rebit/film/README.md`, `scratch/film-check-fix/`. Time: about 15 minutes.
Reply in 3 lines.
