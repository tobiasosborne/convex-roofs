# Task: rebit summary v1.1 — the revised figures (Opus)

Read `waves/wave-04-tasks/_common.md` first and follow it. Then `waves/wave-04-tasks/summary-1.md` (the
original task: its standards hold, and the orientation rule at its end), your predecessor's source
`rebit/summary.md`, and the figures as they now stand: `rebit/figures/README.md` (section "Critique r1:
what changed"), `rebit/figures/CAPTIONS.md`, the SVGs and `rebit/figures/png/*-light.png`. The figures were
revised after a critique: `roof-hull` is now `cos 3θ` seen from below with a map beside it, `ensemble-dual`
has open atom rings, `tilings` is thinned with a key panel, `entropy-roof` is a disc beside the profile
`F(|x|)`, and there is a new first figure `ensembles.svg` (one state mixed three ways).

**Do.** Bring `rebit/summary.md` into line with the figures: put `ensembles` first (it says what "a way of
mixing" means before any roof), and rewrite every caption so it says exactly what the marks are and what to
see in the figure as it is now (use `CAPTIONS.md` as the source, shortened where the page needs it); fix any
sentence that refers to the old pictures. Keep 3 to 4 pages; keep the honesty rules (`rb-toeplitz` is
**accepted**; `rb-shape` and `rb-bosons` are drafts under review: "not yet reviewed"). Rebuild with
`bin/roofs-pdf rebit-summary` (no warning) and the single file; look at every page as an image and fix what
looks wrong in your source. Another delegate is fixing the pipeline right now (SVG titles in the single file,
`toc:`, figure widths, keep-with-next); if the build breaks because of their work in progress, wait a few
minutes and retry, and report what you saw.

**You may write only:** `rebit/summary.md`, `scratch/rebit-summary/`, and the build outputs
`print/out/rebit-summary*`, `print/out/artifacts/rebit-summary.html`. Time: about 30 minutes.
