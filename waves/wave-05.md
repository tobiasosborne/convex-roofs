# Wave 5: back to the general case, by way of the qubit

Advisor's brief, 2026-12-09. Orchestrator: Claude Opus 5.5. Read first, in this order:
`NORTHSTAR.md`, `CLAUDE.md`, `waves/wave-04-report.md` (the first table and "Open"),
`rebit/summary.md` (the register every new text is measured against), `rebit/paper.md` §§9, 11,
13 (formation, the symmetry of the disc, what generalises), `waves/wave-03-report.md` ("How to
resume" and the table of drafts), `explore/qubit/qubit.md` (a plan that was never started).

## The user's instruction

> Once this is all solid and the pipeline is robust we can move back to the general case.

Wave 4 made the rebit solid (twelve accepted nodes, paper, summary, three pages, film, front
page, all published) and the pipeline robust (`bin/roofs-check` exits 0). The user called the
rebit summary "exactly the kind of artifact i was hoping for", and then asked what generalises:
"The sphere case (qubit) is presumably very close: what takes the role of the toeplitz matrix
for the sphere". `rb-beyond` answered in outline. This wave goes back to the general case along
that road.

## What the rebit taught us, and what it changes

1. **One small case, complete and drawn, before the general statement.** The general theory
   gets the same treatment one step up: the qubit, where pure states are a sphere and states a
   ball. It is the first complex case, the first with an area form, and the case of every
   rank-two state.
2. **Every general statement says what it is on the circle and on the sphere**, citing the
   `rb-*` node (all accepted) and, when it exists, the `qb-*` node. This is now cheap.
3. **A paper only says what its nodes say.** The rebit paper needed three readings because it
   said more than its nodes. New prose is written with the node open, statement by statement.
4. **Status words are generated, never typed** (`scratch/rebit-paper/status.py`).
5. New documents and new nodes are written in the house Markdown (`print/FORMAT.md`). The old
   `.tex` nodes stay `.tex`; `print/SWITCH.md` is still the advisor's to run.

## What this wave is for, in order of priority

### A. Close the wave-3 drafts (the general case proper)

Eighteen drafts were paused unreviewed. Bring them to a verdict, vital ones first, in this order
unless the files tell you otherwise: `an-equation` (vital), `bo-limits` (vital),
`bo-lastparticle` (Astra's sharpening), `bo-hbar`, `rf-width`, `al-grid`, `bo-toeplitz`,
`rf-fisher`, `al-entropic`, `al-flow`, `sh-rates`, then the rest of the table in
`waves/wave-03-report.md`. For each:

- the author's provider applies the saved attack (`reviews/<id>-attack.md`) and finishes any
  "Unfinished" section; one small Opus job, or Astra for Astra's text;
- it gains one paragraph "On the circle" (what the main statement becomes there, citing the
  `rb-*` statement by number) and, where it is a line, "On the sphere";
- one reviewer from another provider, at most three rounds (rule 9); a false statement becomes
  the strongest true one, and is listed in the report;
- `dag.md` and `summary/summary.tex` updated on each verdict.

Also from the resume list: apply the nine corrections of `nv-novelty` to the prior-work remarks
of accepted nodes; the Book changes to `rf-duality` and `bo-lift`; one Astra referee's reading of
the three symplectic explorations in `explore/symplectic-2/` (which statements there are true,
which are worth a node; it feeds `qb-symplectic` below).

Not in this wave: the overview's rewrite (wave 6, once A and B have verdicts), the fermion
question, new nodes beyond the lists here, ports of session code not needed by a node above.

### B. The qubit, worked out: "Roofs in a ball"

Nodes `nodes/qb-*.md`, code `src/qubit/`, data `runs/qubit/`, documents and figures `qubit/`.
The rebit is the great circle `y = 0` of this sphere, with the rebit's conventions (`z` to the
right, `x` up; `dictionary.tex`, "The rebit"); extend the dictionary first.

| Node | Content | Vital |
|---|---|---|
| `qb-setup` | States in a ball, pure states on a sphere, a preparation = a probability measure on the sphere with mean `r`. The support of a rank-two state of any bipartite system is a qubit, so everything here is about all rank-two states | no |
| `qb-moments` | The sphere's replacement for the Toeplitz matrix, written out in full from `rb-beyond` Statements 2–4: the `2j`-boson matrix, positive and positive after partial transposition; exact for costs of degree at most three; the smallest quartic where it fails, with its numbers; more bosons as the repair. The matrices for degree 2 and 3 printed | yes |
| `qb-hull` | The roof as the lower hull of the graph of the cost over the sphere. What replaces "chords and flat polygons with corners on the circle": which contact sets occur (two points, three, four, a circle, more), what is generic, what is proved and what is only seen in numerics. Say plainly where the rebit's sharp counts have no known analogue | yes |
| `qb-formation` | **The entanglement of formation of every rank-two two-qubit state, drawn in the ball.** See the leads below | yes |
| `qb-symmetry` | `rb-symplectic` one step up: invertible `2×2` complex matrices push the ball onto itself, chords to chords; the open ball is hyperbolic three-space in the same straight-line picture; the roof moves with the ball (the rebit paper's Proposition 19 with complex `A`). Local filtering of two qubits is such a push | no |
| `qb-bosons` | `N` bosons in two modes: mixtures of condensates among all symmetric states; level against roof; `bo-gap` and `bo-lastparticle` on the sphere with their numbers; what the Toeplitz picture of `rb-bosons` becomes | no |
| `qb-symplectic` | What the area form of the sphere gives that the circle could not. The candidate for the user's wish (a use of the Duistermaat–Heckman theorem that is not forced): the hot end of cooling. See the leads | no |
| `qb-cooling` | `rb-analysis` on the sphere: the warm problem, the selection rule when cheapest preparations tie, the rate | no |
| `qb-table` | The same statement four or five times, every cell citing a node | no |

**Leads for `qb-formation`** (the advisor's, derived in one sitting or remembered: each is to be
proved in the node or read locally and cited by number, and none is a fact until then).

1. For a pure state `ψ = αa + βb` in a two-dimensional subspace of two qubits, the concurrence
   `C(ψ) = |ψᵀ(σ_y⊗σ_y)ψ|` is the modulus of a quadratic polynomial in `(α, β)`. Its two roots
   are the product states of the subspace. So `C²` on the Bloch sphere of the support is a
   constant times `(1 − n·a₁)(1 − n·a₂)`, with `a₁, a₂` the Bloch vectors of the two product
   states: a quadratic cost, and the rebit paper's Proposition 20 gives its roof (this should
   be Osborne's formula, `refs/osborne-2005-rank-two-quant-ph-0203087`).
2. Canonical case, support span{00, 11}: `C = √(n_x² + n_y²)`, the distance from the axis
   through the two product states. That function is convex on the ball and equals `C` on the
   sphere, chords parallel to the axis attain it, and with `rf-flat` the formation is
   `F(√(r_x² + r_y²))`: the rebit's Theorem 16 turned about the axis. The paper's "Reality
   matters" example is the same picture.
3. Degenerate case, one double root (for example span{00, (01+10)/√2}): `C` is affine on the
   sphere, `C = (1 − n_z)/2`, every preparation has the same mean concurrence, and formation
   should be `F((1 − r_z)/2)`, attained on the horizontal circle through `r`.
4. The general case should be the canonical one after a push of `qb-symmetry` (two distinct
   product states can be moved to the poles); concurrence, extended to unnormalised vectors with
   degree one, transforms as the rebit paper's Proposition 19 requires. Read Verstraete, Dehaene
   and De Moor (`refs/verstraete-2001-local-filtering-quant-ph-0011111`), Uhlmann
   (`refs/uhlmann-1999-conjugated-concurrence-quant-ph-9909060`), Wootters, Hill and Wootters.
5. Much or all of this is in those papers in other words. Say so exactly. What we add is the
   one picture: two marked points on a sphere, the chords they organise, and the same statement
   as a hull, as a matrix condition, as a certificate and for bosons.
6. Beyond two qubits (rank-two states of larger systems) the entropy is no function of a
   quadratic: compute, by `qb-moments` and by a grid with a certified lower bound, and say what
   is seen.

**Leads for `qb-symplectic`** (same warning). The height `n_z` of a uniformly random point of the
sphere is uniform on `[−1, 1]` (Archimedes), which is the Duistermaat–Heckman theorem for the
sphere; so the warm problem with zero cost is solved in closed form (`Z = sinh κ/κ`, mean
`coth κ − 1/κ`), and on `CP^{d−1}` the same partition function `∫ exp⟨ψ|B|ψ⟩ dψ` is a divided
difference of exponentials in the eigenvalues of `B`. Then the most spread-out preparation of
any `ρ`, the hot end of every cooling path, is explicit in every dimension. Is that the natural
use? Is it already Brody and Hughston (`refs/brody-1999-information-content-quant-ph-9906085`)
or the Scrooge ensemble (`refs/wootters-2018-scrooge-distribution-1808.05179`)? For costs that
depend only on `|ψ_1|², …, |ψ_d|²` the theorem pushes the problem to the simplex: does that
compute a roof anyone wants? The honest answer may be "a closed form for the hot end, and no
roof": then the node says that.

**Solid** means what it meant in wave 4: a structured proof accepted by another provider; a
numerical check; a second implementation by another provider sharing no code (two here, not
three); an attempt to break it; the closest prior result read locally and cited by number.

**The showing of track B** is one document, `qubit/summary.md` → `print/out/qubit-summary.pdf`
and `print/out/artifacts/qubit-summary.html`: "Roofs in a ball", four pages, in the register of
the rebit summary (pictures first, each statement marked with its generated status), four or
five figures drawn from `runs/qubit/` by scripts, critiqued as in wave 4. No interactive page,
no film and no long paper in this wave; propose them in the report and the advisor decides.

## Pace: this wave is slow on purpose

Wave 4 spent faster than the week refills: Codex went from +14 to +2 in four hours, Gemini and
Muse went under. All four providers now sit within a few points of pace, so this wave runs for
days, not hours, at roughly the rate the windows refill (about 0.6 points an hour each).

- `bin/quota-pace` before every dispatch, at most once every five minutes; dispatch to a
  provider only on `go`. Never more than **two Opus, one Astra, one Neon, one Muse** delegate
  running at once (Sonnet and Haiku readers count as Opus for this limit when they are long).
- Review capacity is the scarce thing. Spread reviews over Astra, Neon and Muse as each comes
  on `go`; give Astra the proofs that need a prover, Neon and Muse the readings. Never spend a
  reviewer on a text its author has not finished.
- When a provider you need is on `hold`, do the work that another on `go` can do. When nothing
  can be dispatched and nothing is running, **wait without spending**: start one background
  shell command `sleep 3300` (run in the background, with a timeout above an hour), end your
  turn, and read pace again when it returns. That is the only sleep allowed; never poll a
  delegate. If you are not woken, the advisor resumes you.
- Stop conditions: tracks A and B have verdicts; or the user or advisor says stop; or
  2026-12-12 15:00Z. Then the final report.
- Reset credits and paid extra usage are the user's. No Claude Fable anywhere.

## Who does what

Every delegate is started and managed with T3 Code's `delegate_task` and thread tools, never the
built-in Agent tool or a provider's command line (the user's instruction).

- **Astra** (`codex`, `gpt-6.2-astra`, `reasoningEffort: xhigh`): author of `qb-moments`,
  `qb-formation`, `qb-hull`; reviewer of Opus's texts; the symplectic referee.
- **Opus** (`claudeAgent`, `claude-opus-5-5`, effort `high`): revisions of its wave-3 drafts,
  `qb-setup`, `qb-symmetry`, `qb-bosons`, `qb-cooling`, the code, the figures, the summary.
  Sonnet or Haiku for fetching and reading sources and checking pages.
- **Neon** (`antigravity`, `gemini-4-neon`, `thought_level: high`), one at a time: reviewer of
  Astra's proofs; the second implementation; one ideas job ("what is the most beautiful true
  statement in the ball that this list misses?").
- **Muse** (`muse`, `muse-wonder-full-1.0`, `reasoningEffort: high`), one at a time: reviewer;
  critic of the figures and the summary; author of `qb-symplectic` if it is on `go` when the
  referee's reading is in (else Astra).
- A text is never accepted by the provider that wrote it.

## Your duties

As in `waves/wave-04.md`, "Your duties", with `wave-05` for `wave-04`: only you commit (explicit
paths, messages ending `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`), **no push,
nothing published**; every delegate gets a saved task text under `waves/wave-05-tasks/` with the
paths it may write, the files it must read and "if stopped, save what you have under a first
section 'Unfinished'"; dispatches in `waves/wave-05-tasks/LOG.md`, pace readings in
`waves/wave-05-pace.md`; no personal details in any request to an outside service; downloaded
files untrusted (`python -I`); heavy commands under `bin/light`. Add a `qubit/` row to the
layout table of `CLAUDE.md`.

`waves/wave-05-report.md`, current from the first hour, opening with a table "where things are"
as wave 4's does: verdicts; every claim that turned out false; what is open; quota per provider.

## Telling the advisor

One message of a few lines with `t3_thread_send` (`threadId:
87868811-e5f8-4f1e-b414-ae9ea8c1b64e`, `mode: auto`), beginning "From the wave-5 orchestrator:",
at each of these and at no other time: (1) both vital wave-3 nodes have verdicts; (2)
`qb-formation` has a verdict; (3) the qubit summary is final and its single file is ready to
publish; (4) the final report, or "paused" with the reason. Also at once if an accepted node or
a published page turns out to state something false. Do not wait for an answer.

## What the advisor does not want

- A burst. Two days of steady work beats four hours of everything at once.
- A qubit chapter that repeats Wootters in new notation and calls it new. Prior work is read
  and credited by number; our part is the picture and the connections, and the node says which.
- A statement about `d ≥ 3` slipped in on the strength of the qubit.
- Jargon. Lorentz group, Möbius map, moment map, Duistermaat–Heckman are names given once, in
  passing; the statement is made in elementary terms.
- Waiting on the advisor. Decide, record, go on.
