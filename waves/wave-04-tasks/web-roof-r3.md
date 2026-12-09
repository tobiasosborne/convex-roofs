# Task: page 1, "The roof on a circle" — the two blocking changes of critique round 2 (Opus) — final round

Read `waves/wave-04-tasks/_common.md` first and follow it. Then the critique `reviews/critic-web-roof-r2.md`
(Muse, 8/10: two blocking changes, then ACCEPT), `rebit/web/README.md`, and the page source
(`rebit/web/roof.html`, `rebit/web/js/roof.mjs`, `rebit/web/js/app.mjs`).

**Do exactly the two blocking changes**, and nothing else that is not a one-line fix of the same kind:
(1) `cos 4θ` at the centre (and wherever the supporting plane touches more points than the mixture uses):
mark every contact point, the unused ones as hollow dots, and make the captions of plates 3–4 say the truth
(the plane touches at these points; the mixture uses some of them; many mixtures tie); (2) a click or tap
outside the disc (radius > 1) is ignored and the state stays where it was. Rebuild (`node rebit/web/build.mjs`),
run `node --test test/rebit/web/roof.test.mjs` and `node print/check/single.mjs
print/out/artifacts/rebit-roof.html`, retake the page-1 shots (files not named `bosons-*`), look at them.
Add a line to `rebit/web/README.md` ("Critique r2: what changed"). This is the final round; the advisor
republishes from `print/out/artifacts/rebit-roof.html`. Another delegate is working on page 2 in the same
folder: do not touch `build.mjs` or any `bosons*` file.

**You may write only:** `rebit/web/roof.html`, `rebit/web/js/roof.mjs`, `rebit/web/js/app.mjs`,
`rebit/web/README.md`, `test/rebit/web/roof.test.mjs`, `rebit/web/shots/` (page-1 files only),
`print/out/artifacts/rebit-roof.html`, `scratch/rebit-web/`. Time: about 20 minutes.
