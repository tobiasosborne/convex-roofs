# Convex roofs as a many-body problem

The convex roof of a function `f` on pure states is its cheapest average over all ways of writing
a mixed state `ρ` as a mixture of pure states. The entanglement of formation is one. The thesis
of this repo is that the construction has a natural home, probability measures on the set of pure
states, and that from there it becomes a problem about many bosons. We want those connections
proved, in their most natural form, and from them a plain explanation of the entanglement of
formation from several points of view.

The project's introduction is the author's account of why it exists, in his words:
[`overview/introduction/revision.md`](overview/introduction/revision.md), also printed at the front
of [`print/out/overview.pdf`](print/out/overview.pdf). Three of its sentences:

> This project is the result. Essentially all the ideas can be understood in terms of a very
> simple running example, that of two rebits in a state of rank two (in the worked example, a real
> mixture supported on the span of $|00\rangle$ and $|11\rangle$). [...] These ideas have been out
> there for some time, and I claim no real priority.

Its nine numbered points state the structure of the project; its apology paragraph credits the
prior work, and [`explore/prior-art/LEDGER.md`](explore/prior-art/LEDGER.md) records what was found
in print and where.

**Status, 2026-12-22.** The repo starts from an AI research session kept verbatim in
[`session/`](session/README.md). The session is the direction. It is not a result. What is
established is what [`dag.md`](dag.md) marks `accepted`: a statement with a written proof or a
tested code node that a second model, from another provider where possible, has reviewed. Nothing
here has been refereed by a person. Counted from the status cells of `dag.md`: 61 `accepted`, 15 `draft`, 22 `open`, 15 `input`, 9 merged into other rows, and two others (`rb-numerics`, code, `done`; `sy-dh`, both candidates decided and the wish open).

- **The rebit (one real qubit) is finished.** Pure states are a circle, states a disc, and the
  roof is the lower hull of a curve drawn over the circle. Twelve accepted nodes (`nodes/rb-*.md`),
  a paper, a four-page summary, three interactive pages and a short film.
- **The general case** has 27 accepted nodes: measures, duality, the lift to bosons, the limits
  for formation and cost, the equation the roof solves, and since wave 7 the rates of the levels, the
  smoothed roof and its curvature, and the Fisher roof.
- **The central theorem** ([`nodes/fd-field.tex`](nodes/fd-field.tex)) is written as one statement, assembled from accepted
  nodes. It is a draft: only the model that wrote it has read it.
- **The qubit** (pure states a sphere, states a ball): four nodes accepted; `qb-bosons`, `qb-hull` and `qb-cooling` are
  complete drafts, read so far only by the model that wrote them.
- **The algorithm** (`nodes/al-*`): ten accepted nodes. Intervals for the
  entanglement of formation at local dimension 20 are validated in double precision, not
  certified; for a generic full-rank state the interval is still wide.
- **Many copies as a lattice** (`nodes/mc-*.md`): eight accepted nodes and one draft.
- **Reviews by one provider.** In wave 7 (2026-12-22, [`waves/wave-07.md`](waves/wave-07.md)) every worker and
  reviewer was Claude Opus 5.6, so nodes written by Opus 5.5 and accepted that day have a reviewer of the
  author's provider. Their rows in `dag.md` say so.
- **Reports:** [`waves/wave-07-report.md`](waves/wave-07-report.md) (22 December 2026),
  [`waves/wave-06-report.md`](waves/wave-06-report.md) (many copies),
  [`waves/algorithm-01-report.md`](waves/algorithm-01-report.md) (the algorithm),
  [`waves/wave-05-report.md`](waves/wave-05-report.md) (the qubit, paused 2026-12-09).

| Read | For |
|---|---|
| [`overview/introduction/revision.md`](overview/introduction/revision.md) | The introduction: why the project exists, its nine points, and the prior work it owes |
| [`NORTHSTAR.md`](NORTHSTAR.md) | The thesis, the points of view and what done means |
| [`print/out/rebit-summary.pdf`](print/out/rebit-summary.pdf) | The rebit in four pages: the best first thing to read |
| [`print/out/overview.pdf`](print/out/overview.pdf) | The introduction in full, then the entanglement of formation from four points of view on one running example |
| [`print/out/algorithm-summary.pdf`](print/out/algorithm-summary.pdf) | The algorithm: intervals for the entanglement of formation, and where they stand at local dimension 20 |
| [`print/out/manycopy-paper.pdf`](print/out/manycopy-paper.pdf) | Many copies read as a ladder of sites: mean field, where it fails, how stable it is |
| [`print/out/rebit-paper.pdf`](print/out/rebit-paper.pdf) | The rebit in full, every statement tied to its node |
| [`print/out/artifacts/`](print/out/artifacts/) | Single-file HTML to open in a browser: `rebit-site.html` (front page, with the film), `rebit-roof.html`, `rebit-bosons.html`, `rebit-cooling.html` (interactive), `rebit-summary.html`, `rebit-paper.html`, `algorithm-summary.html`, `manycopy-explainer.html` (interactive), `manycopy-paper.html` |
| [`print/out/book-notes.pdf`](print/out/book-notes.pdf) | Short proofs about convex roofs (22 December 2026): one definition and a dozen theorems. Notes; nothing in it is accepted |
| [`print/out/rebit-film.mp4`](print/out/rebit-film.mp4) | The film |
| [`summary/summary.pdf`](summary/summary.pdf) | The state of the whole project in plain language, and what is already known |
| [`explore/prior-art/LEDGER.md`](explore/prior-art/LEDGER.md) | What of the synthesis is already in print, by six readers and the advisor's check; the readers' reports beside it |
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
