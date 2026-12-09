# Task: site front page, the critique's fixes (Sonnet)

Read `waves/wave-04-tasks/_common.md` first and follow it. Then the critique `reviews/critic-site-r1.md` (Neon, 8/10,
CHANGES, one blocking) and the "Site" section of `rebit/web/README.md`. The source is `rebit/web/site.html` with
`rebit/web/js/site*.mjs`; build with `node rebit/web/build.mjs site`.

**Change exactly these:**
1. (blocking) Item 6, the paper: replace "The full account: everything proved, or cited where it is classical." by
   "The full account: the main results proved on the page, the others given a proof idea and cited to the accepted node
   that proves them."
2. Opening: "a soap film on a bent wire ring" becomes "like a soap film on a bent wire ring".
3. Item 4: "any number of bosons" becomes "up to 24 bosons" (check the cap in `rebit/web/js/bosons*.mjs` and use that
   number).
4. One line after "What is here": "New here? Start with the film or the summary; the pages let you try it; the paper and
   the nodes are for checking." Item 1's text: say "bosons (identical particles)" the first time the word appears.
5. In `print/out/site/index.html`, give the summary's and the paper's links different link texts (the summary: "Convex
   roofs on a circle, the summary").
6. On a phone (≤ 560 px) the DARK/LIGHT button sits at the right end of the bar (`margin-left: auto`).

Nothing else. **Check:** `node print/check/single.mjs print/out/artifacts/rebit-site.html`; `node rebit/web/js/site-check.mjs`;
retake the four shots `rebit/web/shots/site-{360,1280}-{light,dark}.png` and look at them. Add two lines to the README's
"Site" section.

**You may write only:** `rebit/web/site.html`, `rebit/web/js/site*.mjs`, `rebit/web/README.md`,
`rebit/web/shots/site-*`, `print/out/site/`, `print/out/artifacts/rebit-site.html`. Time: about 20 minutes.
