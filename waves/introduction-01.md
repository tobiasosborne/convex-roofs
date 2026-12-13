# Brief: the introduction and the prior work, carried into every document

Advisor, 2026-12-13, on the author's word: "all the references are perfect and must be cited
correctly in all the project artifacts" and "Please update all the project artifacts with the
intro, it needs adaptation for the short summary, long paper, readme etc."

Four workers (Claude Opus 5.5), disjoint paths, then one build and one check. Your task message
names your part (A to D). Read `CLAUDE.md` first; its rules bind. This file is the whole brief.

## The two inputs

1. **The introduction**: `overview/introduction/revision.md`. This is the author's own text, in
   his voice, settled with him. It has a personal story, nine numbered points that state the
   structure of the project, an apology paragraph that credits prior work and scopes what may be
   called new, a closing paragraph on why the project exists, and 27 references whose
   bibliographic details are checked.
2. **The prior-art ledger**: `explore/prior-art/LEDGER.md`, with the six readers' reports beside
   it (`measures.md`, `bosons.md`, `algorithm.md`, `manycopy.md`, `views.md`, `synthesis.md`).
   The ledger says which quotations the advisor checked. Everything else in the reports is one
   unreviewed reading: **a lead, not a fact**. Local copies of the sources are in `refs/`
   (untracked; folder names are listed at the end of each report).

## What "adapt" means

The author is particular about his voice. Of an earlier flourish added on his behalf he said:
"this is *not* me at all". So:

- **First-person text is his, verbatim.** Where a document takes a first-person passage from the
  introduction, copy his sentences. You may select and you may cut whole sentences. You do not
  paraphrase him, add to him, or write new first-person sentences. Text you write yourself is in
  the plain impersonal voice the document already has.
- **Proportion.** The README gets a few lines and a pointer. A summary gets a short passage: why
  the document exists, the structure in the nine points as far as they concern it, and the
  credits that concern it. A long paper gets the fuller version. Part A places the introduction
  in full, once, at the front of the project-wide document. Do not paste the full story into
  every document.
- **The nine points are the frame.** Each document should let a reader see which of the nine
  points it carries out, in the document's own notation (`dictionary.tex` binds).
- **The apology sets the ceiling.** No document may claim more than the apology paragraph and
  section 6 of the ledger allow. Never write "new" or "novel" as a bare claim; write what was not
  found and that the search was partial, or use the author's own sentence. Where a document or a
  node now says or implies that something is ours and the ledger says otherwise, correct it.
- **No em dashes**, anywhere you write. En dashes only in number ranges.
- **Nothing is "proved" unless its row in `dag.md` is `accepted`.** You change no status, no
  statement, no proof, no number. You touch prose, prior-work remarks and source lists only. If
  you find that a correct citation would force a change to a statement, stop and report it.

## Citing correctly (CLAUDE.md rules 7 and 8)

- **Read before you cite.** Every citation you add or change is checked by you in the local copy
  under `refs/`, and is given by theorem, equation or section number. If the local copy is
  missing, fetch it (arXiv first) into `refs/<firstauthor>-<year>-<short-title>-<id>/` as
  `paper.pdf` and `paper.txt`; if you cannot, say so in your report and do not cite.
- **Check what is already there.** The readers' remarks of the form "the repo does not cite X"
  are unverified, and some are wrong: `rebit/paper.md` already lists Sanyal-Sottile-Sturmfels,
  Bohnet-Waldraff et al., Eckert et al., Tura et al., Tóth-Moroder-Gühne and Benavides-Riveros
  et al. among its sources. Grep before you add.
- **Bibliographic details.** Use the entries of `overview/introduction/revision.md` exactly for
  the 27 works it lists. For any other work, take journal, volume, pages and year from Crossref
  or the paper's own first page, not from memory and not from a reader's report.
- **Grade honestly.** A prior result is described by what it states, in its own terms, with the
  scale of `explore/prior-art/BRIEF.md` in mind. The author's ruling: Tóth-Moroder-Gühne Eq. (10)
  contains the fixed-marginal optimisation but does not "know" the density-functional reading.
  The same holds for van Cleemput-Gühne-Rico 2026. Tóth-Pitrik 2026 states the reading for one
  cost (the variance). Benavides-Riveros et al. 2020, App. B 2, has it for the two-mode dimer
  without the word roof. Cotar-Friesecke-Pass 2013 is the classical version.
- **Privacy.** Queries to outside services carry public bibliographic terms only.

## Parts

Each worker writes only the paths of its part, plus `scratch/introduction-<letter>/`. No commits.
No subagents. Do not run `bin/roofs-pdf` or `pdflatex` on shared outputs: the build is a separate
step after all four parts are in (parallel builds collide in `print/build/`). You may compile in
your scratch directory to check that your LaTeX or Markdown is well formed.

### A. Front matter and the general case

Paths: `README.md`, `CLAUDE.md` (layout table only), `summary/summary.tex`,
`overview/overview.tex`.

- `overview/overview.tex` ("The entanglement of formation from four points of view") is the
  project-wide document. Give it the introduction in full as its opening, verbatim, set in LaTeX,
  with the references merged into the document's own list. Then see that the four views that
  follow agree with the nine points and the apology, and add the credits each view owes.
- `summary/summary.tex`: a short opening passage as described above. Rewrite the section "What
  is already known" from the ledger, with correct citations. Bring "Where things stand" up to
  `dag.md` where it is behind (wave 6 and the algorithm strand are not in it); statuses come from
  `dag.md` only, numbers from `runs/` or the node files only.
- `README.md`: a few lines from the introduction, a pointer to it, the reading table brought up
  to date (it says "paused after wave 5"; `manycopy/`, `algorithm/` and `explore/prior-art/` are
  newer), and counts of nodes taken from `dag.md` by counting, not from this brief.
- `CLAUDE.md`: add the missing rows to the layout table (`manycopy/`, `algorithm/`, `overview/`,
  `explore/prior-art/`), and correct any row that names a path that does not exist. Nothing else.

### B. The rebit and the qubit

Paths: `rebit/paper.md`, `rebit/summary.md`, `nodes/rb-*.md`, `nodes/qb-*.md`.

- The rebit is the introduction's running example ("two rebits in a state of rank two"). Open
  both rebit documents accordingly, in proportion.
- Leads to check and, where they hold, cite at the right places: Caves-Fuchs-Rungta 2001,
  Eqs. (3.1) and (3.2), for the closed form in `rb-formation` (the ledger records the advisor's
  check that it restricts correctly to span{00, 11}; redo it); Benavides-Riveros et al. 2020,
  App. B 2, Eqs. (B9) to (B11), for `rb-bosons` (the dimer's one-particle states are the disc);
  Carathéodory-Toeplitz and Sanyal-Sottile-Sturmfels for `rb-toeplitz`; Eckert et al. 2002,
  Tura et al. 2012 and 2018, Bohnet-Waldraff-Braun-Giraud 2016 and 2017 (the truncated moment
  problem) for `qb-moments` and `rb-beyond`; Tóth-Gühne 2009; Oberman-Silvestre 2011;
  Tóth-Pitrik 2026 wherever the variance cost appears. Full list in `views.md`, sections 2 to 4.

### C. The algorithm and many copies

Paths: `algorithm/summary.md`, `nodes/al-*.md`, `nodes/al-*.tex`, `manycopy/paper.md`,
`nodes/mc-*`, `nodes/sh-*`.

- Algorithm leads (`algorithm.md`): Tóth-Moroder-Gühne 2015 for polynomial costs and van
  Cleemput-Gühne-Rico 2026 (arXiv:2610.37785) for the entropy must be credited for the
  architecture of the lower end (a polynomial under the entropy, many symmetric copies with the
  marginal fixed); say exactly what differs here (an eigenvalue of an `N`-boson matrix, a
  minorant error bounded by proof, exact-arithmetic certification, the sizes), and only as far as
  the accepted `al-*` rows support it. Credit the upper end's descent (Audenaert-Verstraete-De
  Moor 2001, Röthlisberger-Lehmann-Loss, Zhu et al. 2025), the dual (Audenaert-Braunstein 2004,
  Eisert-Brandão-Audenaert 2007, Gühne-Reimpell-Werner 2007) and its cutting-plane algorithm
  (Carrijo et al. 2021), and the analytic bounds (Chen-Albeverio-Fei 2005).
- Many-copy leads (`manycopy.md`): Hayden-Horodecki-Terhal 2001; Shor; Matsumoto-Shimono-Winter;
  Hastings; Pomeransky; Christandl-Schuch-Winter 2009, Lemma 8; Gour-Friedland 2011, Thm 5, as
  the nearest published statement to `mc-fluct`; the 2026 preprints the reader lists. The
  section "What is known, what is ours, what is open" of `manycopy/paper.md` is the place where
  the apology's ceiling matters most.

### D. The general nodes and the index of sources

Paths: `nodes/nv-novelty.md`, the prior-work remarks of `nodes/fd-*.tex`, `nodes/rf-*.tex`,
`nodes/bo-*.tex`, `nodes/sy-*.tex`, `nodes/an-*.tex`, `nodes/co-*` (and their `.md` companions),
`refs/README.md`.

- `nodes/nv-novelty.md`: bring it into line with the ledger. Add Tóth-Pitrik 2026 (prior art
  for the variance case of `bo-twobody` and `rf-fisher`), van Cleemput-Gühne-Rico 2026, Schilling
  2018 Eq. (7) and Liebert et al. 2021 Thm 9 (with the difference stated: a hull of a function
  of the one-particle matrix, not the roof as the functional), Audenaert 2004 Thm 1 (monotone
  chain for relaxations), Audenaert-Braunstein 2004 (the dual, before Eisert et al. and Gühne et
  al.), Halvorson 2004 and Shirokov 2008 (measures), Borsoni 2025. Regrade its `bo-lift` row.
  Leads in `bosons.md` section 4, `synthesis.md` section 4, `measures.md` section 4.
- Then make each node's own prior-work remark agree with it. Remarks only.
- `refs/README.md`: index every folder now in `refs/` that the index lacks, in the index's own
  format, with what was located and by whom (reader A to F, or you). Mark duplicates (for
  example the two `vancleemput-2026-*` and the two `doherty-2012-*` folders) and say which one
  is cited; do not delete anything.

## Report

Reply with at most 30 lines: files changed; every citation added or corrected, with the place in
the source you read; every claim you lowered; every lead you could not confirm; anything that
needs the advisor's ruling.
