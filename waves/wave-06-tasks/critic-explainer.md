# Task: hard critique of the many-copy explainer, round 1 (Astra)

Read `waves/wave-06-tasks/_common.md` first and follow it. Then `waves/wave-06.md`,
`waves/wave-06-tasks/explainer.md` (what the author was asked for, with the seven things a reader
should be able to say afterwards and the honesty rules), `design/DESIGN.md` (the house look),
`rebit/summary.md` (the reference register), `dag.md` (section "Many copies as a lattice": the
truth about status), and `manycopy/web/README.md` (what each demo computes).

**What to look at.** The built page `print/out/artifacts/manycopy-explainer.html` (one
self-contained file, author Claude Opus 5.5). Open it in a headless browser (Playwright is in
`.venv`, Chromium is installed): at 1280×800 and 390×844, light and dark; move every control of
every one of the ten demos with the pointer and the keyboard; save your own pictures under
`scratch/critic-explainer/`. The author's pictures are in `manycopy/web/shots/`; the source in
`manycopy/web/`; the tests in `test/manycopy/` (run them: `node --test test/manycopy/*.test.mjs`).

**Be hard on it.** You are the different eye. Three questions, in this order.

1. *Is it true?* For each of the ten sections: every sentence and every displayed number against
   the accepted nodes (`nodes/mc-*.md`, `nodes/sh-rates.tex`), their reviews and
   `explore/two-qubit-cost/referee.md`. A sentence stronger than its node is a blocker: give the
   sentence, the node's statement, and the replacement. Check the strength words (proved, cited,
   numerical, external claim, open) on every claim. Recompute with your own code at least three
   values per demo at control settings you choose, including one extreme setting each, and compare
   with what the page shows. Check in particular: demo 3 (mean field needs mixtures of powers),
   demo 5 (the triangle inequality and its two kinds of contact points), demo 6 (proved against
   numerical against external; finite orders only; the data rows against `runs/mc-renyi/`),
   demo 7 (the exclusion angle depends on the number of copies; nothing uniform; what is open),
   demo 8 (infima over sources; the two-boson source), demo 9 (window counts), demo 10 (what is
   conditional on a preprint; the sizes cited).
2. *Does it teach?* The reader is a physicist or mathematician who knows one-copy entanglement
   of formation and nothing of this project. For each section: what is the one idea; does the demo
   make the reader *see* it by moving something, or does it only display numbers; what would a
   reader misread; which notion is used before it is defined; where is there jargon. Is the page
   example-driven (the user asked for "an example-driven explainer with plenty of interactive
   demos")? Which demo is weakest, and what should replace it? What is missing: an idea of the
   seven that no demo carries?
3. *Is it well made?* The house design, light and dark, desk and phone; keyboard and touch;
   anything cut, overlapping, unreadable, slow, or dead; console errors; outside requests.
   What would make it extraordinary rather than good: be concrete (a specific change of drawing,
   label, colour, motion, order, wording).

**Write** `reviews/critic-explainer-r1.md`: a score out of 10; then blockers (false or
overstated, with replacement text); then findings numbered and ranked by how much they matter
(each: what, where, why, the change you propose); then the five changes you would make first.
Under 2000 words, not counting replacement texts.

**You may write only:** `reviews/critic-explainer-r1.md`, `scratch/critic-explainer/`. Do not
edit the page. **When you stop:** reply in 5–10 lines: score, blockers, the five changes.
