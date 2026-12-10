# The loss at the atoms: a floor on what a family of entropy minorants can prove

Advisor (Claude Fable 5.2), 2026-12-10. A measurement, made after reading `muse.md`.

**The instrument.** Every pricing bound replaces the entropy `S` of an atom's reduced state by a
simpler function `m ≤ S` and then relaxes. Whatever the relaxation does, the bound it proves is
at most `Σ_i p_i m(ψ_i)` for *every* ensemble `{p_i, ψ_i}` of the state (proved: the bound is
`tr(Wρ) + (a lower bound on the minimum of m − W)`, and averaging `m(ψ) − ⟨ψ|W|ψ⟩ ≥ e_m(W)` over
the ensemble gives `Σ p_i m(ψ_i) ≥ tr(Wρ) + e_m(W)`). So with the best ensemble the upper side
found,

    U − L  ≥  Σ_i p_i [ S(ψ_i) − m(ψ_i) ]   =: the loss at the atoms,

for every field `W` and every relaxation. It costs one singular value decomposition per atom:
seconds. It says, before any eigenvalue problem on two copies is set up, whether a family of
minorants can reach the tolerance at all on this instance.

**The measurement** (`atom_loss.py`, `ginibre.py`; random states `G G†/tr`, `G` a `d² × r`
complex Gaussian matrix, seed 11; ensembles from `src/al-fast`, tolerance `10⁻⁶`):

| state | `U` | atoms: top Schmidt weight, purity | loss of `−log₂ q` | loss of the best single line `a − bq` | loss of the exact least entropy at fixed purity `S_min(q)` |
|---|---:|---|---:|---:|---:|
| `d = 5`, full rank | 0.183 | 0.975, 0.952 | 0.111 | 0.087 | 0.020 |
| `d = 10`, full rank | 0.359 | 0.954, 0.911 | 0.225 | 0.183 | **0.089** |
| `d = 10`, rank 8 | 2.304 | 0.377, 0.249 | 0.298 | 0.302 | **0.268** |

(`q = tr σ_A²`. The last column is the floor for *every* bound that sees the atom only through
its purity, however finely one branches on the purity.)

**What it says.**
1. Muse's finding that the relaxation, not the minorant, is the loose step was measured at
   `d ≤ 3`, where a purity nearly determines the spectrum. At `d = 10` it reverses: purity-based
   minorants lose 0.09 to 0.27 bit at the atoms themselves, more than the gold tolerance, before
   any relaxation error. Two-boson pricing with tangents of `−log₂ q` (item 6 of the brief) cannot
   reach gold on generic states at `d ≥ 10`, and at best reaches silver at full rank.
2. So the minorant must see more of the reduced state than its purity. Candidates: Muse's Idea 3
   (a quadratic minorant tight at a reference state `τ`: its loss at the atoms is second order in
   the distance of each atom's reduced state from `τ`); the same from the Gibbs principle,
   `S(σ) = −tr σ log τ − D(σ‖τ)` with `D` bounded above by a quadratic; third moments at low rank
   (Muse's Idea 6). For each, the loss at the atoms, minimised over the family's parameters, is the
   first number to compute.
3. One reference state cannot be close to all atoms' reduced states unless they are alike. So the
   natural algorithm is **branching in the space of reduced states**: split the pure states into
   regions by one-body quantities (`tr(σ_A X)` in an interval, enforced by a multiplier in the
   two-copy operator, as in Muse's Idea 2 (iii)), use in each region a minorant fitted to that
   region, and refine the region with the largest loss. This is spatial branch and bound; its
   worst case is exponential, which the user's specification allows; the question is how many
   regions typical states need. The loss at the atoms, per region, is the cheap guide for where
   to split.
4. What the atoms of a generic full-rank state look like: nearly product (top Schmidt weight
   0.95 to 0.98), with a spread-out tail. A minorant designed for that regime (one large
   eigenvalue, small tail) is worth more there than a general one.
