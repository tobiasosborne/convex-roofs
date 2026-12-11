# Wave 6 report — many copies as a lattice (2026-12-11)

Run by the advisor (Claude Fable 5.2) directly, on the user's order of 2026-12-11: solidify the
many-copy case; deliver an example-driven explainer with interactive demos and a comprehensive
account; Claude and Codex only; the latest Astra model as prover. Brief: `waves/wave-06.md`.
Dispatch log: `waves/wave-06-tasks/LOG.md`. Status lives in `dag.md`; nothing below is "proved"
unless its row says accepted.

## Delivered

| Artifact | Address | Built from | State |
|---|---|---|---|
| Explainer "Copies are sites" (ten sections, twelve demos) | https://claude.ai/artifact/R3iZfvx7qqGBfeD2ci2TEN | `print/out/artifacts/manycopy-explainer.html` (`node manycopy/web/build.mjs`) | v1.0, commit 6f45e3b; two critique rounds (Astra: 6/10, then 8/10 with 27 exact replacements, all applied); 70 tests |
| Account "Many copies as a lattice" (CR 10, 45 pages) | https://claude.ai/artifact/RGD3tgzMq6VagWL7pZoGQ5 | `print/out/artifacts/manycopy-paper.html` (`bin/roofs-pdf manycopy-paper --single --proof`) | v1.2, commit 1211976; two review rounds (Astra: FIX NEEDED, then READY WITH LISTED WORDING, ten replacements applied) |

Both are private to the user. Nothing was pushed; every wave-6 commit is local.

## Nodes

All eight are **accepted**, each reviewed by a model of the other provider.

| Node | Author | Reviewer | What it holds |
|---|---|---|---|
| mc-ladder (vital) | Astra | Opus | the ladder identity; mean field costs `n·E_F`; binding energy; the one-plane test (necessity is Pomeransky's); a certified two-qutrit price, `b_2` open |
| mc-meanfield (vital) | Astra | Opus | mean field at a prescribed one-site mean (mixtures of powers, error `O(1/n)`); the code window; strict failure from Hastings and Shor; a state by formula, conditional on a preprint |
| mc-bosons | Astra | Opus | two Bose spaces; joint yield at most the sum of site yields (Christandl–Mitchison); rate `O(log N/√N)` |
| mc-infinite | Astra | Opus | cost as the least mean entropy density of the infinite ladder, with an almost-sure lower bound |
| mc-renyi | Opus | Astra | the Rényi laboratory on the antisymmetric subspace: strict local minimum modulo orbit at every finite order, binding above `p_T(d)` |
| mc-fluct | Opus | Astra | no downhill quadratic direction at products of contacts, at each fixed number of copies; nothing uniform |
| sh-rates-2 | Astra | Astra/Opus | block sources: window, infima, exponents (restates the rejected `sh-rates`) |
| mc-largen (vital) | Astra | Opus | see below |

Also: the referee's report on the two-qubit preprints (`explore/two-qubit-cost/referee.md`:
checked except for named steps) and an unreviewed exploration of large-N predictions
(`explore/large-n/predictions.md`).

## Against the user's bar

The user, 2026-12-11: "a result that I would claim as new would be an application of rigourous
large-N theory that delivers a nontrivial statement about E_C".

- One statement meets it, narrowly, in the reviewer's words: the flat state on a Haar-random
  half-dimensional support of a qubit times `m` levels has cost at least 0.019953 ebits per copy,
  uniformly in `m`, although its support is spanned by product vectors, so every bound that
  depends on the support alone is zero (`mc-largen`, Statements 1–2). The spectral law is
  Fukuda–Nechita's; the method is the standard relative-entropy bound; a ten times smaller uniform
  constant follows from Wang–Jing–Zhu and the same law. It says nothing about binding.
- No order-one gap between formation and cost is proved. Three ingredients are needed: a one-copy
  lower bound, a block vector that saves an order-one amount, and a way to spread that vector into
  a preparation of the *product* target. The third fails for Haar supports (weight at most
  `1/D²`), which leaves a proved binding of order `1/(D² log D)` and an order-one disjunction.
- The symmetry route (an irreducible group of local unitaries removes the dilution; known,
  Matsumoto–Shimono–Winter) lacks an example with a von Neumann saving. Fixed-count sets of Weyl
  unitaries are closed: two nearly commuting label differences give an input below the Bell
  threshold (pigeonhole exact, merge quality numerical; `reviews/mc-largen-r2.md`). Fixed-label
  Temperley–Lieb supports have vanishing binding.
- Open route named by the reviewer: an irreducible symmetry whose Kraus products are far from
  commuting (orbits of a non-abelian group; Haar intertwiners in a high-multiplicity isotypic
  component), tested against output merges before any proof is attempted.
- The large-N predictions produced no proved statement about `E_C`; prediction 5 is refuted in its
  unrestricted form; prediction 1 (a Page curve for the infimum over sources) is half proved and is
  the nearest target.

## Open, in order of value

1. A covariant family with an order-one von Neumann saving (above), or a proof that binding of
   the flat state on a Haar support tends to zero at a fixed Bell-violating fraction.
2. The Page formula for the infimum over sources (`mc-largen`, Statement 5).
3. `b_2 = 0` for the two-qutrit isotropic state of `mc-ladder`; `E_C(α_d) = 1` beyond `d = 3`.
4. A uniform exclusion angle, and flat contacts that are not square invertible (`mc-fluct`).

## Leads of the advisor found false in this wave

A channel deficit used where a roof deficit is needed (candidate A of `mc-largen`); "a pair of
replica-odd sites beats mean field"; "binding is site-wise replica symmetry breaking" (a tautology);
"rigid against every direction that adds a Schmidt component" (first-order openings only); a finite
stability threshold on the antisymmetric support; mean field as a single power; every atom of a
binding preparation has `T > 0`.

## Not done

The project summary and overview were not updated for this wave. The account's last line calls
`mc-largen` "a draft under review at this revision"; it was accepted after publication. Wave 5 and
the algorithm strand remain parked.

## After the close: the supersymmetry question (2026-12-11, evening)

The user asked whether Efetov's supersymmetry method had been tried on the many-copy problem for
a random support. It had not. Outcome, in order.

**Efetov's method** (`explore/large-n/susy.md`, Opus, unreviewed; and `mc-edge` Statement 4).
At one copy it works exactly: the Legendre form of the entropy turns the minimum into the lower
edge of a random Hamiltonian, the saddle point is free compression, and it reproduces
Belinschi–Collins–Nechita. At two copies the isometry enters at fourth order and no closed saddle
was found. More to the point, the method computes edges (minima), and binding is about the
formation of the flat state, which does not depend on edges. The free-energy route to the
formation was tried and fails (`mc-free`, after Statement 8: one exceptional eigenvalue can
dominate). The method is no longer in use.

**`mc-edge`, accepted** (Astra 6.2; Opus r1 FIX NEEDED, r2 ACCEPT WITH LISTED WORDING). For the
flat state on a Haar-random subspace of `C^k ⊗ C^m`, rank fraction `t`, as `m` grows:

- the formation at each fixed number of copies has a deterministic limit `f_n(k,t)`, the same
  for identical, conjugate and independently drawn copies (Statement 5): the roof of a flat
  state sees only trace moments, and the trace on a tensor product factorises. The
  conjugate-pair mechanism of Hayden–Winter and Hastings lowers the minimum and leaves the
  formation untouched;
- `limsup E_C ≤ inf f_n/n`, so a fixed-block saving in the limit model is binding (Statement 6);
- one-copy formation is strictly above the minimum for `0 < t ≤ 1 − 1/k` (Statement 11);
- the cost has a Gaussian tail around its mean, uniformly in the block length (Statement 13);
- an explicit paired input is cheaper than the Bell input; it gives a violation of additivity
  of the minimum at `k = 183`, `t = 1/10`, where the Bell input gives none, and no violation
  below Alice dimension 183 (Statement 14; about `3.5·10⁻⁵` bit).

Against the bar (the reviewer): nothing outright; Statements 5–6 come closest.

**`mc-free`, draft, not accepted** (Astra 6.3). Part 1 (Statements 1–9, 5a) has review r1 by
Opus: **FIX NEEDED**, no blocker, no statement found false; two majors, both wording. The
revision has **not** been made. Part 2 (Statements 10–16) is **unreviewed**. Claims:

- Part 1: `f_n = n f_1` at every block length for `t ≤ t_P = (1 − √(1 − k⁻²))/2`; for `t ≤ t_F`
  (smaller) `E_C → f_1 > 0` almost surely, uniformly in the block length; qubit values 0.066987
  and 0.045876. The reviewer: Statement 2 is the Vidal–Dür–Cirac theorem; the threshold of
  Statement 3 *is* Fukuda–Nechita's (their Eq. (10.2)), not a coincidence with it; Statement 4
  is that mechanism plus a standard entanglement-breaking certificate. New: the limiting model
  on a space of words, entanglement breaking equals positive partial transpose in the limit,
  and Statement 1. The bar is met in letter, not in spirit: large-N theory only certifies
  entanglement breaking, and `f_1` is not computed.
- Part 2: additivity through `t_I = (2k−1)²/[8k²(k²−1)+(2k−1)²]` (about `2t_P`) by a measurement
  that says at least as much about the other sites as Alice's output; `E_F = E_C` eventually
  almost surely for `k ≥ 3`, `t ≤ 1/(12k²)`; the Bell field and the improved field of `mc-edge`
  Statement 14 have zero defect at `k = 183`; `f_1 = (1−t)log₂k + h₂(t) + O(log k/√k)`.

**Open.** Whether a Haar-random flat state binds at a rank fraction where the Bell input
violates additivity (`t` of order one, `k ≥ 183`). By `mc-edge` Statements 5–6 this is the
deterministic question `inf f_n/n < f_1`; by `mc-free` Statement 5 (under review) it is whether
one field `K` has a positive trace defect `R_K`. No witness was found numerically. The
advisor's reading, unchecked: this is close to the open question of Hayden–Leung–Winter on the
cost of generic states, since the known lower bounds on `E_C` there are of order one while
`f_1` grows like `(1−t)log₂k`.

**To resume.** (1) Send the `mc-free` author (thread `…eb398bf4…`, Astra 6.3) the review
`reviews/mc-free.md` for a revision of Part 1; then r2 with the same reviewer (thread
`…7930b140…`), and a first review of Part 2. (2) Only then another proof round on the open
question. (3) The explainer and the account do not mention any of this.

**Advisor's leads found false here.** "Binding is decided by the minimum off the Bell sector"
(it decides `F_2 ≥ 2m_1`, not binding; formation is above the minimum by an order-one amount);
"Hastings' violation is the diffuson" (the Bell vector is not an eigenvector; the sector is not
invariant); the sector lemma with a dimension-only condition (needs the local dimension:
`mc-edge` Statement 3; the exploration's version of the lemma is false as written); "the
free-energy form of the roof is computable from the limiting spectral density".

Tooling: GPT-6.3 Astra became available on the Codex account at 19:31 UTC on 2026-12-11
(`gpt-6.3-astra`; accepted by `delegate_task` though not yet listed in its catalogue).
