# Brief: what of the synthesis is already known

Advisor, 2026-12-13. Six independent readers (Claude Sonnet 5.5), one topic each. This file is the
whole brief; your task message names your topic (A to F).

## Why

The author of this project is writing its introduction (`overview/introduction/revision.md`).
He wants to add a paragraph that says, honestly: these ideas have been around for some time, I
claim no real priority, and the synthesis still seems to me to be new. Before that paragraph is
written we need to know exactly what is in the literature. Your job is to find out, for your
topic, **what has been stated before, by whom, where, and in what words**. You are not asked to
defend the project's novelty. A finding that something is known is as useful as a finding that it
is not, and more useful if we had missed it.

## The synthesis under test

The project (`NORTHSTAR.md`) joins three things. Every reader tests all six claims below against
the sources of their own topic, and reports any source that connects two or more of them.

- **S1. Measures.** A convex roof `R_f(ρ) = min { ∫ f dμ : ∫ P_ψ dμ = ρ }` is a linear programme
  over probability measures `μ` on the pure states `CP^{d-1}` with fixed barycentre `ρ`; its dual
  is a search over operators `W` with `tr(Wρ) + e ≤ f` on pure states (witnesses).
- **S2. Bosons.** Functions on `CP^{d-1}` are observables of a system of bosons (degree `N` in
  `ψ` and `N` in `ψ̄` is an `N`-boson operator; all degrees together, a part of a Fock space with
  two kinds of boson); a measure `μ` is a mixture of condensates `|ψ⟩⟨ψ|^{⊗N}`.
- **S3. Density functional.** The roof is the lowest energy of the bosons **with the one-particle
  density matrix held fixed at `ρ`**: for a polynomial cost of degree `N` exactly at some finite
  `N`-like level, for the entropy in the limit of many bosons, with error of order `1/N`. In the
  language of physics: the roof is the (ensemble, Levy-Lieb or Valone type) universal functional
  of a bosonic reduced-density-matrix functional theory, in its mean-field limit.
- **S4. Entanglement.** S3 for the entanglement of formation `E_F` in particular, and the
  entanglement cost `E_C` as a further limit over copies (a lattice of such systems).
- **S5. Algorithm.** A computation of `E_F` that returns an interval `[L, U]` valid by proof: `U`
  from an explicit ensemble, `L` from a dual operator or from the lowest eigenvalue of an
  `N`-boson matrix, for generic states of full rank in dimensions like 20 by 20.
- **S6. The chain.** S1, S2, S3 (and S4 or S5) stated together in one source.

## What counts as "known". Read this twice.

The author has ruled on one case, and it sets the standard:

> "The Tóth, Moroder [Gühne] thing is *not* what I would call 'knowing' the DFT style thing."

Tóth-Moroder-Gühne 2015, Eq. (10), writes the roof of a polynomial as a minimum of `tr(Lω)` over
symmetric separable (in practice PPT) states `ω` of `N` copies with fixed marginal. Rewritten, that
is an optimisation over bosonic states with a fixed one-particle density matrix. But the paper does
not say so, does not call it a ground-state or density-functional problem, and does not use that
reading. So it is **level 1** below, not level 2. Grade every prior result on this scale and never
round up:

| Level | Meaning |
|---|---|
| 0 | Not found after the listed searches. |
| 1 | **Formally present.** The same mathematical object appears, and a reader who already knows the identification can recognise it. The source does not state the identification. |
| 2 | **Stated.** The source says the identification in words or as a numbered statement (quote it). |
| 3 | **Stated and used.** The source states it and derives results or methods from it. |

For each of S1 to S6, and for each row of your topic, give the highest level found, the source,
and **the sentence or equation, quoted exactly, with its location** (theorem, equation, section,
page). A level 2 or 3 without a quotation is not accepted. If the nearest source speaks another
language (optimal transport, moment problems, Choquet theory, RDMFT, de Finetti theorems, mean
field theory, geometric quantisation), say which, and say what a reader would have to supply to
get from it to the claim.

Never write "new" or "novel". Write "no statement found at level 2 or above; searches: …" and
list the searches (engine, query, date). Absence in your searches is weak evidence; say how weak.

## Where to start in the repo

- `NORTHSTAR.md`: the target. `dag.md`: every node with its one-line statement and status. Only
  rows marked `accepted` are established; `draft` rows are unreviewed.
- `nodes/nv-novelty.md`: an earlier prior-work table for fifteen nodes (a draft, wave 3). It is
  your starting point and it is **not trusted**: re-check what you rely on, and say where you
  disagree with it. Note that it files Tóth-Moroder-Gühne and the bosonic RDMFT papers as "closest
  prior result" for `bo-lift`; under the scale above, decide what level each actually reaches.
- `explore/measures-on-cpn/`, `explore/measures-on-cpn-2/` (`report.tex`, `sources.md`),
  `explore/symplectic-2/`, `explore/large-n/`, `explore/lower-bounds/`, `explore/two-qubit-cost/`:
  earlier surveys, same caveat.
- `refs/README.md`: an index of sources the project has used, with folder names and what was
  located in each. **The local copies are absent in this checkout** (`refs/` holds only the
  index). So fetch what you need again, from arXiv first.
- The node files themselves (`nodes/<id>.tex` or `.md`) for the exact statement you are
  comparing against, and the summaries `rebit/summary.md`, `qubit/summary.md`,
  `manycopy/paper.md`, `algorithm/summary.md`.

## Rules

1. **Read before you cite.** A claim about a paper is flagged `[read]` (you read the passage in
   the fetched full text; give the location), `[abstract]` (abstract or metadata only) or
   `[memory]` (not fetched; a lead for someone else). Only `[read]` supports a level 2 or 3.
   The leads listed for your topic are from the advisor's memory and are unverified: several may
   be misattributed or may not exist. Verify each or mark it not found.
2. **Search forwards as well as backwards.** For the key papers of your topic, look at who cites
   them (Semantic Scholar, Google Scholar, arXiv listing, INSPIRE, the Scite and Consensus tools
   if you have them) and look for work after 2020. The claim most at risk is one made recently
   in a neighbouring community (quantum chemistry, mathematical physics, optimisation).
3. **Save what you fetch** under `refs/<firstauthor>-<year>-<short-title>-<arxiv id>/` as
   `paper.pdf`, `paper.txt` (`pdftotext -layout`) and `abstract.txt`, as `refs/README.md`
   describes. `refs/` is untracked. Do not edit `refs/README.md`; list your new folders at the
   end of your report instead. If another reader has already created a folder, use it.
4. **Privacy.** Queries to outside services contain only public bibliographic terms. Do not send
   text from this repository, its name or the author's unpublished narrative. Searching for
   published papers by author name is fine.
5. **Write only** `explore/prior-art/<your file>.md`, new folders under `refs/`, and
   `scratch/prior-art-<your letter>/`. Edit nothing else. No commits. Do not start subagents.
   Run anything heavy under `bin/light --`.
6. **Do not evaluate the introduction's prose.** Only its claims.
7. No em dashes in your report.

## Deliverable

One file, at most about 400 lines, with these sections:

1. **Verdicts.** A table with one row per claim S1 to S6 as seen from your topic: highest level
   found, source, location, the quotation.
2. **Topic table.** One row per item of your topic: the repo's statement (node id) | closest
   prior statement, with location and quotation | level | what, if anything, the repo's
   statement has beyond it | flag (`[read]`, `[abstract]`, `[memory]`).
3. **Connections found.** Every source that links two or more of S1 to S5, whatever its topic.
   This is the section the author most wants.
4. **Corrections.** Where `nodes/nv-novelty.md`, a node's own remark or the introduction's
   reference list is wrong or incomplete.
5. **Searches.** The queries run, where, with what result; the leads not verified.
6. **New local sources.** Folders you added under `refs/`.
7. **One paragraph for the author**: what he can and cannot say about priority in your topic,
   in plain words.

## Topics

### A. Measures (`measures.md`)

Ensembles as measures with barycentre `ρ`; the roof as a linear programme (finite, semi-infinite,
infinite) and its witness dual; the roof as largest convex function below `f` or as a convex
hull; optimal ensembles with finitely many points; moment problems; on the circle, Toeplitz
matrices and Carathéodory-Fejér. Nodes: `fd-ensembles`, `rf-duality`, `rf-continuity`,
`rb-setup`, `rb-toeplitz`, `rb-shape`, `rb-schur`, `an-equation`. Leads: Schrödinger 1936;
Hughston-Jozsa-Wootters 1993; Halvorson 2004; Choquet theory (Alfsen; Phelps); Uhlmann 1998,
2010; Audenaert-Braunstein 2004; Brandão 2005; Eisert-Brandão-Audenaert 2007;
Gühne-Reimpell-Werner 2007; Carrijo-Cardoso-Avelar 2021; Lasserre's moment hierarchy;
Holevo-Shirokov; Osborne, "Convex hulls of varieties and entanglement measures based on the roof
construction" (quant-ph/0402055) and Verstraete-Dehaene-De Moor or others on roofs as hulls.
State exactly what quant-ph/0402055 already contains of S1.

### B. Bosons and density functionals (`bosons.md`)

Functions on pure states as boson observables; symmetric extensions and de Finetti theorems with
a fixed marginal; bosonic RDMFT and its universal functional; the mean-field limit of the
constrained ground-state energy. Nodes: `fd-fock`, `bo-lift`, `bo-gap`, `bo-lastparticle`,
`bo-twobody`, `bo-formation`, `bo-limits`, `bo-freebose`, `bo-schur`, `rb-bosons`, `qb-moments`.
Leads: Tóth-Moroder-Gühne 2015; Doherty-Parrilo-Spedalieri; Benavides-Riveros, Wolff, Marques,
Schilling 2020; Liebert-Schilling 2021 and later papers of Schilling's group (look for any that
mention convex roofs, entanglement measures, or the `N → ∞` limit of the functional); Schilling
2018 on the convex-roof form of the fermionic functional ("Communication: Relating the pure and
ensemble density matrix functional"); Levy 1979; Valone 1980; Lieb 1983; Lewin-Nam-Rougerie;
Chiribella 2011; Christandl-König-Mitchison-Renner; Cotar-Friesecke-Pass (classical `N`
-representability and the infinite-marginal limit); Raggio-Werner 1989; Fannes-Spohn-Verbeure
1980; Berezin 1975, Lieb 1973 (coherent-state symbols); Aschieri-Ruba-Solovej. The central
question: **has anyone stated that a convex roof, or `E_F`, is a bosonic ground-state energy at
fixed one-particle density matrix, or a mean-field limit of one?** Look hard at the RDMFT
literature, which does say that the *pure-to-ensemble* relaxation of its own functional is a
convex roof or a convex hull; say precisely what that statement is and how it differs from S3
(there the roof is taken *of* a functional of the 1-RDM; in S3 the roof *is* the functional, for
an interaction built from `f`).

### C. Algorithms and certified bounds (`algorithm.md`)

Every method that computes or bounds `E_F` or a general roof; which give a rigorous interval;
at what sizes. Nodes: `al-simplex`, `al-smoothed`, `al-lower`, `al-fast` (accepted) and the
drafts `al-copies`, `al-noise`, `al-race`; `algorithm/summary.md`,
`waves/algorithm-01-report.md`. Leads: Życzkowski 1999; Audenaert-Verstraete-De Moor 2001;
Röthlisberger-Lehmann-Loss (libCreme, 2009 and 2012); Ryu-Lee-Sim; Tóth-Moroder-Gühne 2015;
Carrijo et al. 2021; Chen-Albeverio-Fei 2005 (lower bounds); Berta-Fawzi-Tomamichel and
Fawzi-Fawzi (SDP hierarchies for entanglement measures, 2021 onwards); Wang-Jing-Zhu or Zhu et
al. 2024-2026 on computing `E_F` or `E_C`; Huang 2014 (hardness); exchange and column-generation
methods for semi-infinite programmes. Establish the largest system for which anyone reports a
two-sided certified interval for `E_F` of a generic full-rank state, and whether any prior
method takes its lower bound from a many-boson (symmetric-extension) eigenvalue problem.

### D. Many copies (`manycopy.md`)

`E_C` as the regularised `E_F`; additivity and its failure; many copies read as a lattice or
mean-field problem; binding energy between copies; free-probability or random-matrix treatments
of roofs and of minimum output entropy. Nodes: all `mc-*`, `sh-reference`, `sh-rates-2`,
`bo-limits`; `manycopy/paper.md`. Leads: Hayden-Horodecki-Terhal 2001; Vidal-Dür-Cirac 2002;
Shor 2004; Hastings 2009; Matsumoto-Shimono-Winter 2004; Koashi-Winter 2004; Pomeransky 2003;
Fukuda-Nechita; Belinschi-Collins-Nechita; Aubrun-Szarek-Werner; Brandão-Harrow;
Christandl-Schuch-Winter (antisymmetric states); Yura 2003; any paper that treats the copies as
sites of a lattice model or speaks of an interaction or binding between copies.

### E. Other views, closed forms and the two examples (`views.md`)

Symplectic and geometric views (ensembles and moment maps; measures on orbits; Scrooge
distribution; geometric quantum mechanics, Brody-Hughston, and the "geometric quantum state" of
Anza-Crutchfield); the analysis view (convex envelope as an obstacle problem,
Oberman-Silvestre); closed formulas (Wootters 1998; Uhlmann 2000 on conjugations;
Terhal-Vollbrecht; Vollbrecht-Werner; Yu 2013; Tóth-Petz). The rebit: Caves-Fuchs-Rungta 2001,
"Entanglement of formation of an arbitrary state of two rebits", and anything treating roofs on
a disc by Fourier or Toeplitz methods. The qubit: symmetric PPT states of three qubits being
separable (Eckert et al. 2002) and the four-qubit counterexamples (Tura et al. 2012,
Augusiak et al.), against the repo's statement that the moment matrix on the sphere is exact up
to degree three and fails at four. Nodes: all `rb-*`, `qb-*`, `sy-count`, `rf-ratio`, `rf-flat`,
`rf-fisher`, `an-equation`; `rebit/summary.md`, `qubit/summary.md`, `explore/symplectic-2/`.

### F. The synthesis itself (`synthesis.md`)

No topic table of nodes. Your whole job is section 3: hunt for any source, in any community,
that reaches level 2 or 3 on **S3, S4 or S6**. Work by citation graph rather than by keyword
alone: papers that cite both a convex-roof paper (Bennett et al. 1996, Uhlmann 1998, Wootters
1998, Tóth-Moroder-Gühne 2015) and a mean-field, de Finetti or RDMFT paper (Raggio-Werner,
Lewin-Nam-Rougerie, Benavides-Riveros et al. 2020, Liebert-Schilling 2021, Cotar-Friesecke-Pass);
papers citing Tóth-Moroder-Gühne from outside quantum information; papers by Schilling,
Benavides-Riveros, Liebert, Gross, Christandl, Walter, Lewin, Rougerie, Nam, Friesecke, Brandão,
Harrow, Navascués, Winter, Werner, Keyl, Matsumoto, Hayashi, Gühne, Tóth that touch both sides.
Search phrases in several dialects: "convex roof" with "ground state", "mean field",
"Hartree", "Bose-Einstein condensate", "reduced density matrix functional", "Levy-Lieb",
"constrained search", "N-representability", "optimal transport", "multi-marginal", "de Finetti";
"entanglement of formation" with the same; "quantum optimal transport" with "entanglement";
"symmetric extension" with "ground state energy"; "separability" with "mean-field" and
"Hartree"; polynomial optimisation on the sphere or on projective space read as a bosonic
ground-state problem (Lasserre, Doherty-Wehner, Fang-Fawzi, Brandão-Harrow "product-state
approximations"). Report the three to six sources that come closest, with full quotations, and
for each say which level it reaches and what is still missing. If you find a level 2 or 3
statement, say so in the first line of your report.
