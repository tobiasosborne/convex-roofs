# Convex roofs as a many-body problem

The convex roof of a function `f` on pure states is its cheapest average over all ways of writing
a mixed state `ρ` as a mixture of pure states. The entanglement of formation is one. The thesis
of this repo is that the construction has a natural home, probability measures on the set of pure
states, and that from there it becomes a problem about many bosons. We want those connections
proved, in their most natural form, and from them a plain explanation of the entanglement of
formation from several points of view.

**Status, 2026-12-09: paused after wave 5.** The repo starts from an AI research session kept
verbatim in [`session/`](session/README.md). The session is the direction. It is not a result.
What is established is what [`dag.md`](dag.md) marks `accepted`: a statement with a written proof
or a tested code node that a second model, from another provider where possible, has reviewed.
Nothing here has been refereed by a person.

- **The rebit (one real qubit) is finished.** Pure states are a circle, states a disc, and the
  roof is the lower hull of a curve drawn over the circle. Twelve accepted nodes (`nodes/rb-*.md`),
  a paper, a four-page summary, three interactive pages and a short film.
- **The general case** has 17 accepted nodes (measures, duality, the lift to bosons, the limits
  for formation and cost) and 16 drafts awaiting a verdict.
- **The qubit** (pure states a sphere, states a ball) is under way: two nodes accepted, three
  drafts, four not started.
- **To resume:** [`waves/wave-05-report.md`](waves/wave-05-report.md), section "Paused 2026-12-09".

| Read | For |
|---|---|
| [`NORTHSTAR.md`](NORTHSTAR.md) | The thesis, the points of view and what done means |
| [`print/out/rebit-summary.pdf`](print/out/rebit-summary.pdf) | The rebit in four pages: the best first thing to read |
| [`print/out/algorithm-summary.pdf`](print/out/algorithm-summary.pdf) | The algorithm in six pages: certified intervals for the entanglement of formation, and where they stand at local dimension 20 |
| [`print/out/rebit-paper.pdf`](print/out/rebit-paper.pdf) | The rebit in full (35 pages), every statement tied to its node |
| [`print/out/artifacts/`](print/out/artifacts/) | Single-file HTML to open in a browser: `rebit-site.html` (front page, with the film), `rebit-roof.html`, `rebit-bosons.html`, `rebit-cooling.html` (interactive), `rebit-summary.html`, `rebit-paper.html`, `algorithm-summary.html` |
| [`print/out/rebit-film.mp4`](print/out/rebit-film.mp4) | The film |
| [`summary/summary.pdf`](summary/summary.pdf) | The state of the general case in plain language |
| [`dag.md`](dag.md) | The statements to prove, check or refute, with their status |
| [`waves/`](waves/) | The brief and the report of each wave of work |
| [`dictionary.pdf`](dictionary.pdf) | Notation, and how the session's clashing symbols map to it |
| [`CLAUDE.md`](CLAUDE.md) | How work is done here |
| [`print/README.md`](print/README.md) | How the documents are built and checked |
| [`session/README.md`](session/README.md) | The session: reading order, what was re-run, what a first reading found |
| [`explore/measures-on-cpn/report.pdf`](explore/measures-on-cpn/report.pdf) | Survey: probability measures on `CP^n` and what they offer for roofs (15 pages; sources read locally, own derivations unreviewed) |
| [`explore/measures-on-cpn-2/report.pdf`](explore/measures-on-cpn-2/report.pdf) | Survey, volume 2: tools from symplectic and algebraic geometry, curvature, transport and representation theory that the session did not use (20 pages; same caveat) |

## Set up and check

```sh
uv venv --python 3.12 .venv && uv pip install --python .venv -r requirements.txt
cd session/package && sha256sum -c --ignore-missing SHA256SUMS      # the session package is intact
pdflatex dictionary.tex                                             # from the repo root
(cd summary && pdflatex summary.tex)
(cd nodes && pdflatex main.tex)
(cd print && npm ci) && bin/roofs-pdf rebit-summary                 # the HTML-first documents; bin/roofs-check checks them all
```

The session's own checks, and what they gave on this machine, are listed in
[`session/README.md`](session/README.md).
