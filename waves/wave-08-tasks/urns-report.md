# Track `urns`: report

Orchestrator: Claude Opus 5.6, started 2026-12-22, 17:45 local. Nothing below is accepted unless it says so.
Status words: *proof written* (by the orchestrator, no referee yet), *numerical*, *open*, *running*.

## Found so far (18:30)

1. **A better main theorem (proof written, to go into `nodes/bk-urns.md`).** Every state `G` of `N` bosons is an average of
   `Re |u^N><Phi|`, where `u^N` is the condensate nearest to `Phi` and `<Phi|u^N> = 1`. The `u`'s are then one preparation `Psi` of the density `rho` of `G`, and
   for all Hermitian `A` at once `E<A>_Psi^2 <= <Abar^2>_G <= E<A>_Psi^2 + (2/N) E Var_Psi(A)`. For pairs (`N >= 2`):
   `|<A (x) A>_G - E<A>_Psi^2| <= E Var_Psi(A)/(N-1)`. Two urns, the gap, "one ensemble for all squares" and the Fisher bound of `bosons.md` all follow. The roof duality is not used.
2. **The open question is answered: no, for every `N >= 3`** (proof written, to go into `nodes/bk-chords.md`). Take the state whose spin is surely `<= 0` along two axes at a small angle to `+x` and `-x` (`N` even).
   The tests `(x)_+^3` along the two axes force every ensemble into a thin lune through the two poles `±z`, so `E z^2` is close to 1, while the bosons have
   `<Zbar^2>` close to `1/2 + 1/N`. The same state defeats `e^x`. So `N = 2` is the only case where convex `phi, phi''` suffices.
3. **How soon a cost fails, exactly for a class** (proof written). On a qubit, `N` even: the inequality holds for all families of `C^2` functions with `m <= phi'' <= M` if and only if `M/m <= 1 + 2/N`.
   Sufficiency is the chord ensemble. Necessity is second-order perturbation of the state with `J_x = 0`; it also gives a short proof of "only squares" at finite `N`, without the limit of a large spin and without a growth hypothesis.
   For `x^4` it gives failure at every even `N >= 8` (the note had 80).
4. **Dimension 3 and more** (partly numerical). Is there always an ensemble with `Var_G(Abar) >= (1+2/N) Var_Psi<A>` for all `A`? True on a qubit (chords). Numerically true in every case tried at `d = 3`. No proof.

## For track `lean-urns`: which statements are stable

- Stable: the spin identity, the chord theorem, the three-point inequality (*) for two bosons.
- **Changed**: prove item 1 above instead of "nearest condensate plus roof duality". It needs: condensates span the symmetric space; a nearest one exists; first and second variation; one separation of a point from a compact convex
  set in the space of Hermitian matrices. The text will be `nodes/bk-urns.md`, Statements 1 and 2.
- New and elementary: the lune (item 2). For `N = 4` it is a statement about one explicit `5 x 5` example.

## Files

`scratch/bk-urns/` (untracked): `tilt1.py` (second-order criterion against exact diagonalisation), `lune.py` (item 2), `crit.py` (`x^4`), `margin.py`, `margin2.py` (item 4).

## Next

Write both nodes; code and data in `src/bk-urns/`, `test/bk-urns/`, `runs/bk-urns/`; reviews (Sol and Opus for `bk-urns`, one for `bk-chords`).
