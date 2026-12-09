# Wave 4: the rebit, complete, and the pipeline that shows it

Advisor's brief, 2026-12-09. Orchestrator: Claude Opus 5.5. Read first, in this order:
`NORTHSTAR.md` (the section "The example that runs throughout"), `CLAUDE.md` (pace and roster
changed today), `explore/rebit/rebit.md` (the seed: conventions final, mathematics by hand,
nothing checked), `print/REPORT.md` (where typesetting stopped), `design/README.md` and
`design/DESIGN.md`, `waves/wave-03-report.md` (what is parked).

## The user's instruction, 2026-12-09

> please pick up work, and start on two things in parallel: 1. the rebit case. Get this super
> solid, with extraordinary tasteful and elegant visualisations. 2. get the typesetting working,
> I want to see the rebit fully explored and typeset in artifacts, video, paper, summary, etc
> form. Once this is all solid and the pipeline is robust we can move back to the general case.
>
> Please spawn an opus orchestrator, work up to pace on all providers: gemini and muse wonder
> full quota is easy to burn, so only one of each subagent at most at any time

And: "use t3code … use it to manage subagents! otherwise you will have difficulties with
subagents from other providers".

So this wave has two tracks that meet in one set of things the user can look at. **The general
case is parked** (everything listed under "Resume" in `waves/wave-03-report.md`, the fermion
question, the switch of the old `.tex` sources). Do not spend on it, except where a rebit
statement needs an accepted node, which it cites.

## What exists at the end

All about the rebit, all in the design direction `series` without the band, all built by one
command from sources and data in the repo.

| Thing | What it is | Where |
|---|---|---|
| **Paper** | "Convex roofs on a circle": the whole project on the rebit, self-contained, every statement proved in the house format or cited to an accepted node. 20 to 35 pages | `rebit/paper.md` → `print/out/rebit-paper.pdf` and a web page |
| **Summary** | The same in 3 to 4 pages for an MSc physics student, pictures first | `rebit/summary.md` → `print/out/rebit-summary.pdf` and a web page |
| **Nodes** | Each statement as its own node, reviewed by another provider | `nodes/rb-*.md`, rows in `dag.md` |
| **Code and data** | Every number and every picture comes from here | `src/rebit/`, `test/rebit/`, `runs/rebit/` |
| **Figures** | The static pictures, as SVG, made by scripts from `runs/rebit/` | `rebit/figures/` |
| **Interactive pages** | Three, described below, each one self-contained HTML file | `rebit/web/*.html` → `print/out/artifacts/` |
| **Film** | Two to three minutes, the roof on a circle from the first picture to the bosons | `rebit/film/` → `print/out/rebit-film.mp4` |
| **Site** | Paper, summary, pages and film linked from one front page | `print/out/site/` |

Rebit documents are **written in the house Markdown** (`print/FORMAT.md`), not in LaTeX: they are
the first sources native to the new pipeline. `CLAUDE.md` says theory nodes are `.tex`; for
`rb-*` nodes this brief overrides it. The structured-proof rule (rule 5) holds unchanged.

## Order of work: one thread end to end first

Do not build each part to completion in isolation. **First showing** (aim: about two hours):

1. numerics for the five example costs (`cos²θ`, `cos 3θ`, `cos 4θ`, one generic quartic, the
   entropy `h₂((1+cos θ)/2)`), computed three independent ways that agree;
2. three or four figures from those numbers;
3. the summary, with those figures, through Markdown → HTML → PDF with no warning;
4. the first interactive page as one self-contained file.

Commit it, mark it in the report, and send the advisor one short message (see "Telling the
advisor"). Then widen: all nodes, the paper, the other pages, the film, the reviews, the old
documents as a stress test of the pipeline. **Second showing:** paper v1 with every statement
either reviewed or flagged, all figures, all three pages, film v1. **Third:** reviews closed,
the pipeline robust by the definition below, the final report.

## Track 1: the rebit

### Mathematics

Start from `explore/rebit/rebit.md`; its conventions (§1) are final. Its claims are one author's
hand work: re-derive, check numerically, review. Nodes to write (split or merge as the
mathematics asks; a false row becomes a node that says what is true):

| Node | Content | Vital |
|---|---|---|
| `rb-setup` | States in a disc, pure states on a circle, a way of mixing = a probability measure with first Fourier coefficient `m`. The warm-up on the circle: ensembles of `ρ` as real rank-one measurements (`fd-ensembles` specialised; for `I/2` the condition is `Σ w_i e^{iθ_i} = 0`) | no |
| `rb-toeplitz` | The roof of a trigonometric polynomial of degree `k` is one semidefinite programme of size `k+1`; the two classical lemmas proved in full (nonnegative trigonometric polynomial = `\|q\|²`; coefficient sequences of measures = positive Toeplitz matrices); the dual, the contact set as the zeros of `q`, reading the atoms off the kernel; atom counts; no optimal measure has a density. The table "which measures we allow, which programme we get", every rate proved or measured and labelled | yes |
| `rb-shape` | The roof as a surface over the disc: the lower hull of the curve `(cos θ, sin θ, f(θ))`. The disc is cut into chords and flat polygons with corners on the circle; state and prove the general structure for degree `k`, and work out `k = 2, 3, 4` completely, including how the picture changes as the cost changes | yes |
| `rb-schur` | The set of all ensembles of a mixed rebit in Schur (Verblunsky) parameters: the same product of discs for every state; the Poisson measure at its centre and the harmonic extension as its cost | no |
| `rb-closed` | Closed formulas: all quadratics (parallel chords; variance and the Fisher information), `cos 3θ`, `cos 4θ` in full, the entropy cost `F(\|x\|)` | no |
| `rb-real` | Rebit roof against qubit roof: when the roof over real ensembles equals the roof over all rays, with the example where it does not | no |
| `rb-bosons` | Mixtures of real condensates are exactly `D_a 𝕋 D_a†`; level and roof as the same programme over positive matrices and over positive Toeplitz matrices; the matrices for `N = 2, 3, 4` printed; `bo-gap` as a checkerboard; what `fd-fock` becomes on the circle (which operators the real condensates can and cannot tell apart); the level for a quadratic cost at every `m` and every `N` if it has a closed form; last-particle rounding on the circle; the rate at which the level rises to the roof | yes |
| `rb-formation` | The entropy cost is the entanglement of `cos(θ/2)\|00⟩ + sin(θ/2)\|11⟩`; its roof is the entanglement of formation of the real states on span{00, 11}; the levels `L_N^S` here; how fast polynomial truncation converges against how fast the levels do; cost: by `in-ecost` formation is additive on this span, so say exactly what that gives for `E_C` | yes |
| `rb-analysis` | The roof as the largest convex function below `f`: the equation it solves on the disc (zero determinant of the second derivative off the flat pieces, linear along chords), the smoothed problem (Gibbs density with first coefficient `m`; for `f = 0` the von Mises law and a Bessel function), cooling to atoms, the reweighting path | no |
| `rb-symplectic` | What the phase-space view becomes on the circle. The circle is the set of real points of the sphere, not a phase space; if the honest answer is "nothing, and here is why, and here is what the qubit will add", the node says that | no |
| `rb-table` | The same statement four times: one table, every cell citing a node | no |

"Super solid" means, for every statement that reaches the paper:

- a node with a structured proof, **accepted by a reviewer of another provider** (rule 9);
- a numerical check by code in `src/rebit/`, and **an independent implementation by another
  provider that shares no code with it** and agrees (Astra or Neon writes it from the statement
  alone);
- an attempt to break it: smallest cases, degenerate cases (`|m| = 1`, `m = 0`, repeated roots,
  `f̂_k → 0`), random instances;
- the closest prior result read locally and cited by number (rule 7, rule 8).

Leads for prior work, from the advisor's memory and therefore unverified until fetched and read:
Carathéodory–Toeplitz and Fejér–Riesz; Simon, "OPUC on one foot" (arXiv:math/0502485) for
Verblunsky coefficients; the truncated trigonometric moment problem; Sanyal, Sottile and
Sturmfels, "Orbitopes" (the convex hull of the trigonometric moment curve); Candès and
Fernandez-Granda on super-resolution (their dual polynomial is our witness); Pisarenko's method;
Caves, Fuchs and Rungta, "Entanglement of formation of an arbitrary state of two rebits";
real-vector-space quantum theory in general. Much of the single-particle story is classical
moment theory; say so plainly in the paper and say what the roof reading adds.

### Pictures

The user asks for "extraordinary tasteful and elegant visualisations". This is the part where
Opus is the house's best and where its share of quota should go.

- One visual language for print, screen and film: the tokens of `design/` (`series`, no band),
  the existing tools in `design/figures/`, `design/video/`, `design/sound/`, `design/web/`. A
  session that lists a `design`, `dataviz` or `artifact-design` skill loads it before drawing.
- Each picture shows one idea and is exact: drawn from `runs/rebit/` data, never from a sketch.
  Labels sit on the thing they name. No legends where a label will do, no grid that carries no
  meaning, no colour that carries no meaning. Works in print on cream paper and on screen in
  light and dark.
- The pictures that must exist: (1) the curve on the cylinder and its lower hull, the roof as
  the surface you see from below; (2) the disc cut into chords and flat polygons, for each
  example cost; (3) a state, its optimal ensemble on the circle, and the dual polynomial
  `f − y_W − e = |q|²` touching zero exactly at the atoms; (4) the Schur parameters as nested
  discs; (5) the boson matrix: Toeplitz against checkerboard, and the level rising to the roof
  with `N`; (6) the Gibbs density sharpening to atoms as it cools; (7) the entropy cost and the
  entanglement of formation on the disc.
- **Three interactive pages.** *The roof on a circle*: drag the state in the disc, edit the
  Fourier coefficients of the cost or pick an example; the hull, the tiling, the ensemble and
  the dual polynomial all move together. *Bosons on a circle*: choose `N`, see the matrix, the
  Toeplitz condition, the level against the roof, the offending state of `bo-gap`. *Cooling*:
  temperature as a slider, density to atoms. Everything computed in the page, checked against
  `runs/rebit/` by a test that runs the page's own functions in Node.
- **The film**: a script first (one page, in `rebit/film/SCRIPT.md`), then frames rendered
  deterministically from the same drawing code and encoded with `ffmpeg`; captions as `.vtt`;
  sound from `design/sound/` if it adds something, silence if not. A master at 1080p and a copy
  under 12 MB.
- **Taste is reviewed like a proof.** Each picture, page and film cut is looked at, as PNG
  frames, by a critic from another provider who is told to be hard on it (Muse for the
  different eye, Neon, or Astra), at most three rounds. The critic's brief asks: what is the
  one idea, is anything on the page not serving it, what would a reader misread.

## Track 2: typesetting

Finish `waves/typeset-01.md` from where `print/REPORT.md` stopped, with the rebit documents as
the first customers and the old documents (dictionary, summary, plan, overview, the node
collection) as the stress test.

The advisor's rulings on the four waiting decisions: (1) a wide display extends into the outer
margin; if it still does not fit it may be scaled, to no less than 85%, with a line in the
build report; below that the build fails and the source gets a line break. Edit
`design/DESIGN.md` §6 to say this. (2) Map U+203E to U+00AF in the renderer's output; no
fallback maths face. (3) Document numbers: the renderer's (plan CR 5, overview CR 6); the rebit
paper and summary take the next two. Correct `print/FORMAT.md`. (4) Fix the converter's table
parser for cells that contain `\|`.

New work the rebit needs: native Markdown nodes and documents (no `.tex` behind them); figures
(SVG in both media, with numbered captions and references); an interactive figure on the web
that becomes its static picture in print; the film on the web and a still with its address in
print; the self-contained single-file build of a page.

**Robust** means all of this, checked by one command `bin/roofs-check` that exits non-zero
otherwise:

- `bin/roofs-pdf --all` from a clean checkout builds every document with no warning, no
  fallback font, no unresolved reference, no display scaled without a report line;
- built twice, the pages are the same image for image;
- converter tests, renderer tests and the fidelity check pass, and the fidelity check covers the
  native Markdown documents (formula for formula against the source);
- every page of the rebit paper and summary has been looked at as an image by a page checker
  (a cheap model is right for this) and its findings are fixed or listed;
- `print/README.md` says how to build everything in ten lines;
- `print/SWITCH.md` is complete and has been run on a copy of the repo. **Do not run it on the
  repo.** The advisor does that.

**The single-file pages** in `print/out/artifacts/` are published by the advisor, not by you or
any delegate. Build them to this contract: one `.html` file; a `<title>` of two to four words;
every colour a custom property on `:root`, redefined for dark under
`@media (prefers-color-scheme: dark)` guarded by `:root:not([data-theme="light"])` and again
under `:root[data-theme="dark"]`; an explicit background on `body`; scripts inline, or from
`cdnjs.cloudflare.com`, `cdn.jsdelivr.net/npm/` or `unpkg.com` with an exact version; no other
external resource except Google Fonts stylesheets (house fonts go inline as WOFF2); usable at
phone width with a 16 px gutter and no sideways scroll; under 16 MB. Besides the three
interactive pages, build the summary and the paper this way too.

## Who does what in this wave

All four providers work to pace; Claude's margin is the scarce one this week (the week is one
day old), so its share goes where Opus is best.

- **Every delegate is started with T3 Code's `delegate_task`** (and steered, read or cancelled
  with the T3 thread and task tools). Never the built-in Agent tool, never another provider's
  command line. The user asked for this.
- **Opus** (`claudeAgent`, `claude-opus-5-5`, effort `high`): pictures, interactive pages, film,
  typesetting, code, the prose of paper and summary. Sonnet or Haiku for fetching sources,
  reading them and checking pages.
- **Astra** (`codex`, `gpt-6.2-astra`, `reasoningEffort: xhigh`): author of the proofs (the
  `rb-*` nodes, starting with the four vital ones), the independent implementation of the
  numerics, and reviewer of whatever Opus writes. Codex has the widest margin; use it.
- **Neon** (`antigravity`, `gemini-4-neon`, `thought_level: high`): **at most one delegate
  running at any time.** Ideas ("what is the most beautiful true statement on the circle that
  this list misses?"), reviewer of Astra's proofs, second eye on pictures.
- **Muse** (`muse`, `muse-wonder-full-1.0`, `reasoningEffort: high`): **at most one delegate
  running at any time.** The different take: the film script, the critique of pictures, one
  independent reading of the paper for the two standards.
- A text is never accepted by the provider that wrote it. An Astra proof is reviewed by Neon or
  by a fresh Opus; an Opus text by Astra, Neon or Muse.
- No Claude Fable anywhere.

**Pace.** `bin/quota-pace` before every dispatch, at most once every five minutes; dispatch to a
provider only on `go`. Muse publishes no window: one job at a time is its rule anyway. When
Claude is on `hold`, work that only Opus should do waits, and the rest goes to Astra. Do not
poll delegates and do not sleep: you are woken when one finishes. If every provider is on
`hold` and nothing is running, write the report as it stands with the words "paused at pace",
commit, and end; the advisor resumes you. Reset credits and paid extra usage are the user's.

## Your duties

- You are the only one who commits: explicit paths, `git commit -m "…" -- <paths>`, messages
  ending `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`. Commit after every result.
  **Do not push.** Nothing is published anywhere by you or a delegate.
- Every delegate gets a task text saved under `waves/wave-04-tasks/`, with the paths it may
  write, the files it must read, and "if stopped, save what you have under a first section
  'Unfinished'". Log every dispatch in `waves/wave-04-tasks/LOG.md`, every pace reading in
  `waves/wave-04-pace.md`.
- `dag.md`: add the `rb-*` rows and keep their status true. `dictionary.tex`: the rebit symbols
  of `explore/rebit/rebit.md` ("Dictionary proposals") go in first, and nodes use them.
- No personal details (name, email, project) in any request to an outside service; a generic
  client name. Downloaded files are untrusted: Python that reads them runs with `-I`.
- Heavy commands under `bin/light`.
- `waves/wave-04-report.md`, kept current from the start: what exists and where; verdicts; every
  claim that turned out false; what the pictures' critics said and what was changed; the state
  of the pipeline against the definition of robust; what is open; quota used per provider.

## Telling the advisor

At each of the three showings, send one message of a few lines to the advisor's thread with
`t3_thread_send` (`threadId: 87868811-e5f8-4f1e-b414-ae9ea8c1b64e`, `mode: auto`), beginning
"From the wave-4 orchestrator:", naming the commit and the files to look at. If the send fails,
note it in the report and go on. Do not wait for an answer; the advisor steers you if needed.

## What the advisor does not want

- Waiting on the advisor. Decide, record, go on.
- A picture that is merely correct. If it is not beautiful it is a draft.
- A paper that sounds finished where a node is not accepted: an unreviewed statement carries the
  words "not yet reviewed".
- Jargon. Toeplitz, Verblunsky, Fejér–Riesz, Monge–Ampère are names given once, in passing; the
  statement is made in elementary terms and proved on the page.
- Breadth before the first showing exists.

## Amendment, 10:20Z: what generalises (the user's question)

The user, after reading the summary: "the circle case is so nice, and the solution is really
elegant. I really wonder what generalises here. My intuition would suggest that a convex roof of
any (semi)algebraic set ought to be solvable in a similar fashion... The sphere case (qubit) is
presumably very close: what takes the role of the toeplitz matrix for the sphere".

One more node, `rb-beyond`, author Astra, and from it the closing section of the paper, "What
generalises". The advisor's answer to the user, all from memory or derived in one sitting, so
every line is a lead to prove or to read locally, not a fact:

1. The Toeplitz matrix is the matrix of second moments of the functions `1, w, …, w^k` under
   the measure. On any compact set cut out by polynomials the same matrix exists (entries are
   moments, linear relations come from the equations of the set), and its positivity describes
   the measures exactly when every nonnegative polynomial of that degree on the set is a sum of
   squares. On the circle that is the Fejér–Riesz lemma, at every degree.
2. On the sphere the matrix of second moments of the Bloch-degree-`j` functions is, up to a
   fixed change of basis, the partial transpose of the `2j`-boson state `∫ P^{⊗2j} dμ` across
   `j | j`. So the sphere's Toeplitz condition is: positive, and positive after partial
   transposition. Mixed monomials in `ψ` and `ψ̄` are the antiparticles of `fd-fock`.
3. Degree 2, proved on the back of an envelope: for `f(n) = a + b·n + nᵀQn` on the Bloch sphere,
   the second moment is `C = rrᵀ + (1 − |r|²)D` with `D ⪰ 0`, `Tr D = 1` (the twin of
   `c₂ = m² + (1 − |m|²)γ₂`), so `R_f(r) = a + b·r + rᵀQr + (1 − |r|²) λ_min(Q)`, attained on
   the chord through `r` along the lowest eigenvector of `Q`. Exactness is "positive partial
   transpose implies separable" for two qubits, or the S-lemma. Prior work to read: Osborne,
   "Entanglement measure for rank-2 mixed states", PRA 72, 022309 (2005), whose tangle formula
   has this shape; `rf-ratio` for the variance.
4. Degree 3 on the sphere should also be exact (symmetric three-qubit states with positive
   partial transpose are separable: Eckert, Schliemann, Bruß, Lewenstein 2002), degree 4 not
   (Tura et al. 2012, symmetric four-qubit entangled states with positive partial transposes).
   Then the fix is more bosons: positive-partial-transpose symmetric extensions (Doherty,
   Parrilo, Spedalieri; this is the relaxation of Tóth, Moroder and Gühne, and Lasserre's
   hierarchy). Scheiderer (2006) is remembered as proving that on a smooth compact surface
   every nonnegative polynomial is a sum of squares with no bound on the degrees, which would
   give a finite exact level for every polynomial cost on a qubit; in dimension three and up
   this fails (Scheiderer 2000), in line with the hardness of formation (Huang 2014).
5. Hilbert 1888 is the boundary: nonnegative = sum of squares at the same degree only in one
   variable, for quadratics, and for quartics in three variables. Laraki and Lasserre 2008
   compute convex envelopes by moments.

The node proves 3 in full, states 2 with proof, and for 4 and 5 says what the literature
proves, read locally and cited by number, with the smallest counterexample where exactness
stops. It makes no claim about `d ≥ 3` beyond what is read.
