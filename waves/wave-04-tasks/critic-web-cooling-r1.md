# Task: hard critique of the interactive page "Cooling", round 1 (Astra)

Read `waves/wave-04-tasks/_common.md` first and follow it (note the register paragraph: the summary
`rebit/summary.md` is the reference for how much picture and plain words a page carries against equations).
Then `waves/wave-04.md` "Pictures" (the standard: "extraordinary tasteful and elegant visualisations"; "a
picture that is merely correct is a draft"), `design/DESIGN.md` §§1–3, 7, 10 (the house design, direction
`series`, no band), `nodes/rb-analysis.md` (accepted after round 1; what the page shows; its data `runs/rebit/rb-analysis/`), and for comparison the accepted
round-3 page 1, `print/out/artifacts/rebit-roof.html`, with its critiques `reviews/critic-web-roof-r1.md` and
`reviews/critic-web-roof-r2.md` (do not repeat what page 1 already settled; do say where page 3 falls short
of it or breaks its conventions).

**What to look at.** The page `print/out/artifacts/rebit-cooling.html` (one self-contained file). Open it in
a headless browser (Playwright is in `.venv`, Chromium is installed; run heavy commands under `bin/light`):
move the state, switch costs (six, including "unequal wells"), slide the temperature, cool slowly and heat, try phone width (360 px) and dark mode, and
save your own PNGs under `scratch/critic-web-cooling/`. Also the author's shots `rebit/web/shots/cooling-*.png`.
The source is `rebit/web/cooling.html` and `rebit/web/js/cooling*.mjs`; the README section "Cooling".

**Be hard on it.** You are the different eye. Answer, for the page as a whole and for each plate: (1) what is
the one idea; (2) is anything on the screen not serving it (remove it); (3) what would a reader misread;
(4) what would make it extraordinary rather than good: be concrete (a specific change of drawing, label,
colour, motion, order, wording); (5) does it hold to the house design, light and dark, desk and phone.
Also: is every number and sentence on the page true (check a few against `runs/rebit/rb-analysis/` and the
node's statements; the author reports the gap closes like ½τ log(1/τ) for the price and τ/2 for the average cost, the latter numerical only: is that what the page says? Check by running code, not by hand). The page's DRAFT mark predates the node's acceptance: note it, do not count it against the page, and is the plain-words text right and enough for an MSc
physics student who has never seen a convex roof?

**Write** `reviews/critic-web-cooling-r1.md`: a score out of 10, then findings numbered and ranked by how much
they matter (each: what, where, why, the change you propose; mark the ones that block), then the three
changes you would make first. Under 1200 words.

**You may write only:** `reviews/critic-web-cooling-r1.md`, `scratch/critic-web-cooling/`. Do not edit the page.
