# Wave 7: report

22 December 2026. Orchestrator: Claude Opus 5.6. Brief: [`wave-07.md`](wave-07.md); dispatch log:
[`wave-07-tasks/LOG.md`](wave-07-tasks/LOG.md). State of this text: 11:20, all work landed, nothing running.

## What the wave was

The user asked for one day of work with Claude Opus 5.6 only, to clear the drafts that waited for a review and to
restart the qubit and algorithm strands. Every worker and every reviewer was Claude Opus 5.6.

**What "accepted" means here.** A node written by Opus 5.5 or by GPT-6.2 Astra and reviewed by a fresh Opus 5.6
could be accepted: a different model, but for the Opus 5.5 nodes the same provider. Mathematics that Opus 5.6 wrote
during the wave is not accepted on an Opus 5.6 review. Such a node stays a draft, or the passage is marked † in an accepted node
as "not yet accepted", or it was left out and stands as a proposal in the review.

## Accepted

| Node | Rounds in this wave | Left open or marked |
|---|---|---|
| `al-grid` | r1 | proposals A–D in the review |
| `bo-rate` | r1 | an extension, in the review |
| `rf-fisher` | r2 | a proof for `(1 − 1/N)F_Q/4`, in the review |
| `al-flow` | r1 | a bound on the field (M4), in the review |
| `qb-setup`, `qb-symmetry` | r2 | statement 6(c) for one product point, in the review |
| `bo-toeplitz` | r1, r2 | – |
| `an-fieldfit` | r1 | – |
| `al-entropic` | r1, r2 | its three examples are read by one model only, marked |
| `sh-series` | r1, r2 | the formula for `b_n` on the circle, marked; a closed formula for two qubits, in the review |
| `an-curvature` | r1 | M5 (only `I/r` matters) and M6 (wide directions become flat ones), in the review |
| `al-copies` | r3 | – |
| `bo-locc` | r1, r2 | † Statement 5 on a support, the exact example at `N = 3`, the circle; Statement 7, in the review |
| `al-noise` | r2 | † form (c) of Statement 4 and the two thermal rows that rest on it |
| `al-race` | r1, r2 | ‡ (the sign † was taken) six short passages, on none of which alone a grade rests; two of them are the reviewer's own text |

## Drafts with new proofs, for a reader of another provider

All were written by Opus 5.6 and read by another instance of it. None is accepted.

| Node | Reviews | What is in it; where to start reading |
|---|---|---|
| `fd-field` ★ | r1 FIX NEEDED, repaired | The central theorem as one statement in three parts, with explicit constants, assembled from accepted nodes. Start: the statement, step ⟨1⟩3, the constants of the corollary |
| `qb-hull` (vital) | r1 FIX NEEDED, r2 ACCEPT | The roof as the lower hull over the sphere; at most `(k−1)²` contacts for degree `k ≥ 5`; for almost every polynomial cost one optimal law per state. Start: the passage marked †, steps 2 to 4 |
| `qb-cooling` | r1 FIX NEEDED, r2 ACCEPT | Rate, constant and selection rule as the temperature goes to zero; the conjecture of `al-entropic` at rank two. Start: Statement 3, step ⟨1⟩4 |
| `an-ldp` | r1 ACCEPT | The roof as the price of a rare sample mean. Start: Statement 2 |
| `an-smoothed-ef` | r1 FIX NEEDED, repaired | The smoothed formation near temperature zero; the double logarithm. Start: Statement 1, step ⟨1⟩3; Statement 3 |
| `qb-bosons` | r1 ACCEPT | The new parts are 3(d), 4(b), 4(c), 5(b), 5(c); the review opens with a table |
| `mc-free` | r2 ACCEPT | 51 passages marked †; the list is at the end of `reviews/mc-free-response.md` |
| `bo-sectors` | r1 ACCEPT | The averaged entropy and the Schur yield are one number each on every permutation sector; their distance is `κ log₂N/N`, sharp. Start: Statement 3; Statement 4, step ⟨1⟩2 |
| `bo-twoqubit` | r1 FIX NEEDED, repaired | For two qubits the yield is a function of one pair operator, and Wootters' formula is the limit of its least energy; false for 2×3 |
| `bo-omega` | r1 ACCEPT | The frequency at the two wells of `ρ_s`, a statement about a classical function; no energy gap is claimed |
| `bo-holevo` | r1 ACCEPT | A known identity, and the finite-`N` levels as upper bounds on the Holevo quantity |
| `bo-dictionary` ★ | r1 FIX NEEDED, repaired | Question C: 17 rows, each marked theorem, identity, analogy or open |

## For the advisor

1. **A second provider for the drafts above and the marked passages in accepted nodes.** This is the largest debt of the wave. The
   order I would read them in: `fd-field`, `qb-hull` †, `qb-cooling` Statement 3, `an-ldp` Statement 2, `an-smoothed-ef`, `bo-locc` †,
   `al-noise` †, `al-race` ‡ (the circle and the shorter proof of bound 12 first), `bo-sectors`, `qb-bosons`, `mc-free`, then `bo-twoqubit`, `bo-omega` and the two dictionary nodes.
2. **`fd-field`, the form of the statement.** The reviewer would show only the simple constant `(1+1/√2)(r−1)k/N` and move the
   finer `ξ_{N,k}` to a remark. Not done; it is a question of taste in the headline theorem.
3. **A prior result we had missed.** Jeronimo, Wu and Xu (arXiv:2608.02590), Theorem 4.1, bound the `k`-particle state of `N` bosons
   at order `1/N` for every `k`, with a better power of the rank and the density not prescribed. What is ours is the exact
   density. It is now credited in `fd-field` and in the accepted `bo-lastparticle-sharp`; `nv-novelty` (a draft) should be updated.
4. **Prior work, searched again** ([`explore/prior-art/wave-07.md`](../explore/prior-art/wave-07.md)). No central statement of the day's
   drafts was found in print. The example in `qb-hull` is Rhie's lens and is credited. Half of its Statement 7 is probably a case of
   V. D. Sedykh, *On the topology of singularities of Maxwell sets*, Mosc. Math. J. 3 (2003) 1097–1112. **Only the abstract could be
   had: a library copy would settle it.** The same holds for C.-R. Hwang, Ann. Probab. 8 (1980) 1177 (`qb-cooling`).
5. **`bo-lastparticle-sharp`** is printed in the collection after its node; merging the two texts is
   described in `reviews/bo-lastparticle-sharp-response.md` and not done.
6. **Proposals in the reviews** (the first table): each says what is proved there and by whom it was read. None is in a node.
7. **`mc-free`, finite supports.** Two sentences of its first review were wrong: at large output dimension a random
   support is typically not entanglement breaking. The node now says so, on the strength of an outline in
   Aubrun–Szarek–Ye §7.2.
8. **`al-noise`.** A rescaled search step would raise the lower end at ground weight 0.90 by about 0.0086 bit.
9. **The session's table did not survive in six places** (`bo-dictionary`, last paragraph). The operation on bosons that row 11(b) used
   to ask for cannot exist exactly; an approximate version is open.

10. **`al-race`.** The graded rows at `d = 3, 5, 10` have no stored certificates, and rank 16 at 5 copies has no second implementation.
11. **Not started for lack of quota:** `bo-doublet`, the qubit documents (`qubit/summary.md`, `qb-table`), a new review of `co-level`, the
    update of `nv-novelty`. **Not rebuilt:** the typeset documents in `print/out/`, which are older than this wave. Nothing was published.

## Machine

`bin/light` did not hold solver jobs to two threads; it now sets a hard limit of two CPUs. 45 GB of regenerable output
of an old scratch folder were deleted; its notes, `data/` and `weights/` (3.3 GB) were kept. All landings were single commits by
path on `main`; there were no conflicts.
