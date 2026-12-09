# Task: page 2 "Bosons on a circle": fix the clipping at 360 px (Opus)

Read `waves/wave-04-tasks/_common.md` first and follow it. Page 2 is published for the user (the advisor: "excellent:
the fair-coins opening is exactly the summary's register"); change nothing but this fault.

**The fault.** At 360 px (phone), two things are cut off at the right edge of their box: (1) in the readout, the
yield value ("0.0000") and its "at N = 2" note, which also wraps one word per line (see
`rebit/web/shots/bosons-ent-product-read.png`); (2) the last column of the "one diagonal" strip in plate 2 (see
`scratch/rebit-web-bosons/probe-r3/entropy-product.png`). Make both fit at 320, 360 and 390 px in light and dark,
at every `N` the page allows (the strip has `N + 1` entries: wrap it into rows or let it scroll with a visible cue,
whichever reads better), without changing the desktop layout.

**Test.** Add a browser check (under `scratch/rebit-web-bosons/clip/`, Playwright in `.venv`, `bin/light`) that fails
on the current build and passes after: at those widths, no text node inside the readout or the strip extends beyond
its box (compare bounding boxes), for `N` = 2, 8, 24 and the entropy cost at `m = ±1, i`. Rebuild only this page
(`node rebit/web/build.mjs bosons`), rerun `node --test test/rebit/web/bosons.test.mjs test/rebit/web/roof.test.mjs`
and `node print/check/single.mjs`, retake the phone shots, look at them.

**You may write only:** `rebit/web/bosons.html`, `rebit/web/js/bosons-app.mjs`, `rebit/web/js/bosons-view.mjs`,
`rebit/web/shots/bosons-*.png`, `print/out/artifacts/rebit-bosons.html`, `scratch/rebit-web-bosons/`. Time: about
20 minutes.
