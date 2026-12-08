# Convex roofs as a many-body problem

The convex roof of a function `f` on pure states is its cheapest average over all ways of writing
a mixed state `ρ` as a mixture of pure states. The entanglement of formation is one; a quarter of
the quantum Fisher information is another, and that one has a closed formula. This repo asks
which roofs can be computed exactly, how to compute any roof with a certificate, and what the
problem looks like when a mixture of pure states is read as a mixture of Bose condensates.

**Status, 2026-12-08: set up, nothing proved.** The repo starts from an AI research session kept
verbatim in [`session/`](session/README.md). The session is the direction. It is not a result.

| Read | For |
|---|---|
| [`NORTHSTAR.md`](NORTHSTAR.md) | The three questions and what done means (draft, to be ratified) |
| [`summary/summary.pdf`](summary/summary.pdf) | The current state in plain language |
| [`session/README.md`](session/README.md) | The session: reading order, what was re-run, what a first reading found |
| [`dag.md`](dag.md) | The statements to prove, check or refute, with their status |
| [`dictionary.pdf`](dictionary.pdf) | Notation, and how the session's clashing symbols map to it |
| [`CLAUDE.md`](CLAUDE.md) | How work is done here |
| [`explore/measures-on-cpn/report.pdf`](explore/measures-on-cpn/report.pdf) | Survey: probability measures on `CP^n` and what they offer for roofs (15 pages; sources read locally, own derivations unreviewed) |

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
