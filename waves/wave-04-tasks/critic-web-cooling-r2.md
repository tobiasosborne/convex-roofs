# Task: critique round 2 of the interactive page "Cooling" (Astra)

Read `waves/wave-04-tasks/_common.md` first and follow it. Then your own round-1 critique
`reviews/critic-web-cooling-r1.md` (5/10, four blocking) with your files in `scratch/critic-web-cooling/`, the
author's answer in `rebit/web/README.md` ("Cooling, critique r1: what changed"), and the task the author worked
from, `waves/wave-04-tasks/web-cooling-r2.md`.

**Look at** the rebuilt page `print/out/artifacts/rebit-cooling.html` in a headless browser (Playwright in `.venv`,
Chromium installed; heavy commands under `bin/light`), desk and 360 px phone, light and dark, and the new shots
`rebit/web/shots/cooling-*.png`. Rerun your round-1 probes (copy them into `scratch/critic-web-cooling-r2/` and
adapt where the layout moved; the author's own probes are in `scratch/rebit-web-cooling/`).

**Decide**, finding by finding: is each of your round-1 findings resolved, partly resolved, or not; did the
revision break anything (numbers, links between plates, phone, dark mode, keyboard); is every sentence on the page
true (check a few by running code against `runs/rebit/rb-analysis/`, `runs/rebit/core/roof.csv` and the node `nodes/rb-analysis.md`). The author leaves open: no overlay comparing centred and off-centre wells (a link moves `m` instead); on the phone only the temperature control stays on screen, not the readout: judge whether either matters.

**Write** `reviews/critic-web-cooling-r2.md`: a score out of 10, `ACCEPT` or `CHANGES` on the first line after the
score; each round-1 finding with its state; new findings numbered and ranked, blocking ones marked. This is round
2 of at most 3 (CLAUDE.md rule 9): mark as blocking only what a reader would be misled by or could not use.
Under 900 words.

**You may write only:** `reviews/critic-web-cooling-r2.md`, `scratch/critic-web-cooling-r2/`. Do not edit the page.
