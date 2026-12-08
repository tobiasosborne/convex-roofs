# Task: prior work, `nv-novelty` — wave 3, researcher

You are the prior-work researcher of the project in `/home/tobias/Projects/convex-roofs` (a shared
checkout; many agents write in it at once). Read first: `waves/wave-03.md` (section "Prior work"),
`CLAUDE.md` (rules 7 and 8: read the local source before citing; cite by theorem or equation number;
nothing from memory), `refs/README.md` (the index of local sources), `dag.md`, `dictionary.tex`, and
the accepted nodes in `nodes/` (fd-ensembles, rf-duality, rf-continuity, fd-fock, bo-lift, bo-gap,
bo-freebose, sy-count, bo-lastparticle, bo-twobody, bo-schur, rf-ratio, rf-flat, sh-reference,
bo-formation), each with its own prior-work remark.

**Deliver** `nodes/nv-novelty.md`: for each accepted node, the closest prior result, fetched into
`refs/<firstauthor>-<year>-<short>-<arxivid>/` and read locally, cited by theorem number, with what
our node adds — or the plain statement that it adds nothing. Start with the two debts of the wave-2
report: (1) quantitative continuity bounds for convex roofs (Nielsen 2000 on continuity of
entanglement of formation; Shirokov's later papers on continuity of convex roofs / of entanglement of
formation, uniform continuity bounds), against `rf-continuity`; (2) Koashi–Winter 2004 and
Devetak–Winter 2004, against `sh-reference`. Then the rest, in the order of the main line. Where a
node's own prior-work remark is wrong or incomplete, say so precisely (that is the most valuable
finding). Use Sonnet or Haiku subagents for fetching and first reading (never Claude Fable); read
the decisive theorem yourself before you write the comparison. arXiv first (`https://arxiv.org/abs/<id>`,
PDFs from `https://arxiv.org/pdf/<id>`); fetches use a generic client name and no personal details
of anyone; if a source is paywalled and has no arXiv version, say so and do not cite it.
**Write only** `nodes/nv-novelty.md`, new folders under `refs/`, `scratch/nv-novelty/`, and you may
**append** entries for the sources you fetched to `refs/README.md` (append only, in its existing
format; do not edit other lines). No git commits, no `git add`. **Reply** in 10–20 lines: per node,
"adds X over Y (Thm. n)" or "adds nothing", the corrections to existing remarks, and the files written.
