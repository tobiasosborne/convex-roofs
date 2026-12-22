# Track `costs`: report

Orchestrator: Claude Opus 5.6. Started 2026-12-22. Last change: 2026-12-22, first landing.
Nothing here is accepted unless a line says so.

## State

| Node | State | Next |
|---|---|---|
| `bk-twocosts` | being written | node text, then one Sol and one Opus review |
| `bk-pairing` | delegated (Opus high) | review |
| `bk-vertices` | delegated (Opus high) | review |

## The open question (goal 2): do `r` pure states suffice for two continuous functions?

Sketches by the orchestrator, no second reader yet. Equivalent form: does every continuous `g: CP^{r-1} -> R^2` take one value on some
orthonormal basis of `C^r`? (Put `g(e) = (f_1, f_2)(sqrt(rho) e / |sqrt(rho) e|)`.)

- **C. Yes when `r` is a prime power.** (sketch) Let `Fl_r` be the set of orthonormal bases up to phases, `W_r` the vectors of `R^r` with sum zero.
  1. There is a continuous map from `r` labelled distinct points of `R^3` to `Fl_r` that respects relabelling. Elementary form (Atiyah 2000, source not
     yet read): `y_j = x_j/|x_j|`; `t_ij = y_j` if `|x_j| >= |x_i|`, else the second point where the ray from `x_i` through `x_j` meets the sphere of radius `|x_i|`,
     divided by `|x_i|`; `p_i` = product over `j != i` of the linear forms on `C^2` vanishing at the ray `t_ij`; then `V -> V (V^dagger V)^(-1/2)`.
     Independence: order by `|x_i|`; if `m` is the last index with nonzero coefficient, `p_m` vanishes at `y_m` to lower order than all earlier `p_i`.
  2. If `g` had no such basis, `e -> (g(e_i) - mean)_i` would map `Fl_r` to `W_r + W_r` without zero, respecting relabelling. Compose with 1.
  3. Blagojevic and Ziegler, arXiv:1202.5504, Theorem 1.2 (read), `d = 3`: for `n` a prime power no such map from configurations in `R^3` exists.
- **Consequence for every rank.** (sketch) A state of rank `r` is a mixture of at most `q` pure states on which both functions are constant, `q` the least prime
  power `>= r`, so fewer than `2r`. Take `rho = V V^dagger` with `V` having `q` columns, extend `g` from `{|Ve| >= eps}` by Tietze, let `eps -> 0`.
- **D. One expectation value and one continuous function: `r` states for every `r`.** (sketch) Induction over the prime factors of `r`, after Akopyan, Avvakumov and
  Karasev, arXiv:1804.03057. Uses, for a prime `p`: an equivariant map `S^{2p-3} -> Fl_p` exists (K-theory of the regular representation), `Fl_p` has no odd
  cohomology, and equivariant self-maps of a free sphere have degree 1 mod `p`. The same three facts prove C again for primes.
- **Still open:** two arbitrary continuous functions, `r = 6, 10, 12, ...` with exactly `r` states. Characteristic classes cannot decide it: on the
  Sylow subgroups of `S_r` the obstruction class vanishes.

Checked numerically (`scratch/bk-costs/`): the map in step 1 on 3000 configurations for each `r = 2..7`, degenerate ones included; equal-value bases for random `g`, 12 of 12 for each `r = 2..7`.

## Prior work

- **M. C. Crabb, J. Jaworowski, "Theorems of Kakutani and Dyson revisited", J. Fixed Point Theory Appl. 5 (2009) 227-236, doi:10.1007/s11784-008-0099-9:
  not obtained.** Closed access, no open copy found. **Please get it.** Its abstract announces "a complex analogue". Nothing is said about priority for `r = 3`, or for C, before it is read.
- S. Basu, B. Kundu, "The index of certain Stiefel manifolds", arXiv:2103.02500, Theorem 5.7 (read): `p` orthogonal vectors of `C^l` with equal values of
  `f: S(C^l) -> R^m` when `l >= (floor(m/2)+1)(p-1)+1`, `p` an odd prime. For `m = 2` that is `l >= 2p-1`; functions need not ignore the phase. Our case is `l = p` with functions of the ray.
