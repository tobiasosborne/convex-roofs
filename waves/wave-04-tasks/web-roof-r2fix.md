# Task: page 1, "The roof on a circle" — the readout fault and a self-check before publication (Opus)

Read `waves/wave-04-tasks/_common.md` first and follow it. Then `rebit/web/README.md` (including "Critique
r1: what changed"), the page source `rebit/web/roof.html`, `rebit/web/js/roof.mjs`, `rebit/web/js/app.mjs`,
and the critique `reviews/critic-web-roof-r1.md`.

The advisor will publish this page as soon as it is right, from `print/out/artifacts/rebit-roof.html` (keep
that path). **The known fault:** the rival readout under the roof value prints two numbers, e.g. "Mixing the
two eigenstates of m instead costs 0.6923, 0.4898 more." (visible in `rebit/web/shots/open-desk-light.png`).
It must say one clear thing (the rival's cost, and how much more it is than the roof), or be cut if it
cannot be made clear in one line. Then go through the page once more as a stranger would, desk and phone,
light and dark, all five costs, the rim of the disc and the centre, and fix any readout, label or number
that is wrong, garbled or misleading. Nothing else: no redesign. Any relative link must resolve inside the
file (the single-file checker `print/check/single.mjs` must pass).

Rebuild with `node rebit/web/build.mjs`; run `node --test test/rebit/web/roof.test.mjs` and
`node print/check/single.mjs print/out/artifacts/rebit-roof.html`; retake the page-1 shots in
`rebit/web/shots/` (the files not named `bosons-*`). Another delegate is adding page 2 to
`rebit/web/build.mjs` right now: do not edit `build.mjs` or any `bosons*` file; if the build is broken by
their work in progress, wait a few minutes and retry.

**You may write only:** `rebit/web/roof.html`, `rebit/web/js/roof.mjs`, `rebit/web/js/app.mjs`,
`rebit/web/README.md` (a short section "Before publication"), `test/rebit/web/roof.test.mjs`,
`rebit/web/shots/` (page-1 files only), `print/out/artifacts/rebit-roof.html`, `scratch/rebit-web/`.
Time: about 30 minutes.
