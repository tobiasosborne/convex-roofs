# Wave 7: report

22 December 2026. Orchestrator: Claude Opus 5.6. Brief: [`wave-07.md`](wave-07.md); dispatch log:
[`wave-07-tasks/LOG.md`](wave-07-tasks/LOG.md). State of this text: 10:12, with work still running.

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

## Drafts with new proofs, for a reader of another provider

| Node | State |
|---|---|
| `mc-free` | both parts revised after r1; the passages are listed at the end of `reviews/mc-free-response.md` |
| `qb-bosons` | complete; r1 ACCEPT; the new parts are 3(d), 4(b), 4(c), 5(b), 5(c); the review opens with a table |
| `qb-cooling` | first draft: rate, constant and selection rule of the penalised roof on the sphere |
| `an-ldp` | first complete draft: the roof as the price of a rare sample mean |

## For the advisor

1. **A second provider for the marked passages and the four drafts above.** This is the largest debt of the wave. The
   order I would read them in: `qb-cooling` Statement 3, `an-ldp` Statement 2, `bo-locc` †, `al-noise` †, `qb-bosons`, `mc-free`.
2. **`bo-lastparticle-sharp`** is printed in the collection after its node; merging the two texts is
   described in `reviews/bo-lastparticle-sharp-response.md` and not done.
3. **Proposals in the reviews** (the table above): each says what is proved there and by whom it was read. None is in a node.
4. **`mc-free`, finite supports.** Two sentences of its first review were wrong: at large output dimension a random
   support is typically not entanglement breaking. The node now says so, on the strength of an outline in
   Aubrun–Szarek–Ye §7.2.
5. **`al-noise`.** A rescaled search step would raise the lower end at ground weight 0.90 by about 0.0086 bit.

## Machine

`bin/light` did not hold solver jobs to two threads; it now sets a hard limit of two CPUs. 45 GB of regenerable output
of an old scratch folder were deleted; its notes, `data/` and `weights/` (3.3 GB) were kept. All landings were single commits by
path on `main`; there were no conflicts.
