# Convex roofs as a many-body problem

The convex roof of a function `f` on pure states is its cheapest average over all ways of writing
a mixed state `ρ` as a mixture of pure states. The entanglement of formation is one. The thesis
of this repo is that the construction has a natural home, probability measures on the set of pure
states, and that from there it becomes a problem about many bosons. We want those connections
proved, in their most natural form, and from them a plain explanation of the entanglement of
formation from several points of view.

**Status, 2026-12-08: set up, nothing proved.** The repo starts from an AI research session kept
verbatim in [`session/`](session/README.md). The session is the direction. It is not a result.

| Read | For |
|---|---|
| [`NORTHSTAR.md`](NORTHSTAR.md) | The thesis, the points of view and what done means |
| [`waves/`](waves/) | The brief and the report of each wave of work |
| [`summary/summary.pdf`](summary/summary.pdf) | The current state in plain language |
| [`session/README.md`](session/README.md) | The session: reading order, what was re-run, what a first reading found |
| [`dag.md`](dag.md) | The statements to prove, check or refute, with their status |
| [`dictionary.pdf`](dictionary.pdf) | Notation, and how the session's clashing symbols map to it |
| [`CLAUDE.md`](CLAUDE.md) | How work is done here |
| [`explore/measures-on-cpn/report.pdf`](explore/measures-on-cpn/report.pdf) | Survey: probability measures on `CP^n` and what they offer for roofs (15 pages; sources read locally, own derivations unreviewed) |
| [`explore/measures-on-cpn-2/report.pdf`](explore/measures-on-cpn-2/report.pdf) | Survey, volume 2: tools from symplectic and algebraic geometry, curvature, transport and representation theory that the session did not use (20 pages; same caveat) |

## Set up and check

```sh
uv venv --python 3.12 .venv && uv pip install --python .venv -r requirements.txt
cd session/package && sha256sum -c --ignore-missing SHA256SUMS      # the session package is intact
pdflatex dictionary.tex                                             # from the repo root
(cd summary && pdflatex summary.tex)
(cd nodes && pdflatex main.tex)
```

The session's own checks, and what they gave on this machine, are listed in
[`session/README.md`](session/README.md).
