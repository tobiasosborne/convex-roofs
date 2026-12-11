# Task: author `mc-edge`: the many-copy minimum on a random support as a ground-state energy

Read `waves/wave-06-tasks/_common.md` first and follow it. Then `NORTHSTAR.md` (the user's bar),
`waves/wave-06-report.md`, the accepted node `nodes/mc-largen.md` with its reviews
(`reviews/mc-largen.md`, `reviews/mc-largen-r2.md`), `nodes/mc-ladder.md` (Statement 3a, the
plane criterion), `nodes/mc-meanfield.md`, and `waves/wave-06-tasks/largen-susy.md`.

You are the author and prover (GPT-6.2 Astra). Node: `nodes/mc-edge.md`, with
`src|test|runs/mc-edge`.

## Why this node exists

`mc-largen` ended with one question open (its Statement 11): does the flat state on a
Haar-random subspace bind, `E_F > E_C`, at a fixed rank fraction where the *minimum* entropy
violates additivity? The user, 2026-12-11, on the advisor's remark that `E_C` is "closer to a
ground-state problem in a disordered system than to a Page curve":

> erm, did we try the susy method? that is tailor made for such probs

> yea, efetov

> only astra xhigh is strong enough to prove this

A parallel delegate (Claude Opus) is working out what Efetov's supersymmetry method predicts and
testing it numerically, in `explore/large-n/susy.md` (`src|test|runs/large-n-susy/`). Read that
file when it exists and as it grows; do not edit it. **Your job is the proof.** The physics
method predicts; the theorem must rest on rigorous large-N theory (strong convergence of random
matrices, free probability, concentration), cited by theorem number from a copy read locally.

## Setting

`V ⊂ A ⊗ B`, `dim A = k` fixed, `dim B = m → ∞`, `dim V = D`, `D/(km) → t` fixed; `W` the
Haar-random isometry onto `V`, `P_V = W W†`; the flat state is `P_V/D`. `m_n` is the minimum
entanglement entropy (bits, Alice against Bob) of a unit vector of the `n`-copy support, `F_n`
the formation of the `n`-copy flat state, `E_C = lim F_n/n`. Supports: `V^{⊗n}`, and the
conjugate pair `V ⊗ V̄` of Hayden–Winter and Hastings.

## The advisor's leads (written in one sitting, unreviewed; each may be false or known: check first, and if one is false give the counterexample)

**A. Two exact formulas.** With `S(σ) = min_K [Tr σK + log₂ Tr 2^{−K}]` over Hermitian `K`
(minimum at `K = −log₂σ`) and `T_K = (W^{⊗n})†(K ⊗ 1)W^{⊗n}` for `K` on Alice's `n` sites:

    m_n = min_K [ λ_min(T_K) + log₂ Tr 2^{−K} ],
    F_n = max { tr H : H Hermitian on the support, H ≤ T_K + log₂ Tr 2^{−K}·1 for all K },

`tr` the normalised trace. The second is the plane criterion with the first applied vector by
vector. They hold for every support, random or not; state them in that generality, with the
attainment and compactness statements a later limit needs (how large can an optimal `K` be?).
Mean field is the restriction to sums of one-site `H` and `K`.

**B. Two copies are operators.** A vector of `V ⊗ V̄` is an operator `X = P_V X P_V` on `A ⊗ B`;
its cost is the entropy of the operator-Schmidt coefficients of `X` across Alice against Bob;
rank-one `X` are the product vectors, `X = P_V` the Bell vector, with weight `D/(km)` on
`1_A ⊗ 1_B`. `T_K` acts as `Φ ↦ Σ K_{ab,cd} T_{ac} Φ T_{bd}†`, `T_{ac} = W†(E_{ac} ⊗ 1)W`. The
vectors `X_c = P_V(c ⊗ 1)P_V`, `c` a matrix on `A`, span a sector of dimension at most `k²`
(the "zero-mode sector": the Bell vector and its cousins) that exists for every `V` because
`W†W = 1`. Is this sector exactly where every known violation of additivity of the minimum
lives (Hayden–Winter, Hastings, Belinschi–Collins–Nechita, `mc-largen` Statement 4)?

**C. A small sector cannot bind a flat state.** `mc-largen` Statement 7: an ensemble of the flat
state on a `D₂`-dimensional support puts weight at most `j/D₂` on rays inside a fixed
`j`-dimensional subspace. Wanted, with all constants: for every subspace `L` of the support,

    F(flat) ≥ min { S(Ψ) : Ψ in the support, Ψ ⊥ L } − (explicit error in dim L / D₂ and the local dimensions),

or the correct form of it (the ensemble vectors are not orthogonal to `L`, only mostly so:
weight bound, Markov, continuity of the entropy). Consequence to state: vectors that are cheap
only by leaning on a sector of dimension `o(D₂/log² D₂)` do not lower the formation to leading
order.

**D. The theorem wanted.** With A–C, the binding of the flat state on `V ⊗ V̄` is decided off the
zero-mode sector. Prove one of:

  (i) *the violation has no weight*: almost surely `F_2(V ⊗ V̄) ≥ 2F_1(V) − o(1)` (and the same
      on `V ⊗ V`), although `m_2(V ⊗ V̄) ≤ 2m_1(V) − g(k,t) + o(1)` with the order-one saving
      `g` of `mc-largen` Statement 4; hence the flagged and conjugate constructions of
      `mc-meanfield` Statement 4 give no binding from the Bell vector for these states; or
  (ii) *order-one binding*: a family of cheap vectors that does carry weight (a frame of the
      support, or of a positive fraction of it), with `b ≥ c(k,t) > 0` almost surely and `c`
      explicit.

What (i) needs: a lower bound, uniform over entangled `K` on `A ⊗ A'` in a compact set, on the
lower edge of `T_K` restricted to the complement of the zero-mode sector, by the value of the
limiting free model; that is strong convergence for `T_{ac} ⊗ T̄_{bd}` off the invariant
vectors. Then the same limiting model must be shown additive, or its two-copy value computed.
Candidate theorems, from the advisor's memory and to be verified against the sources (fetch into
`refs/`): Collins–Male (Haar unitaries with deterministic matrices, defining representation);
Bordenave–Collins (tensor products `U_i ⊗ Ū_j` off the invariant vector; matrix coefficients);
Magee–de la Salle and Chen–Garza-Vargas–Tropp–van Handel (tensor representations of growing
dimension); Parraud (tensors of random and deterministic matrices); for the Bell plane alone,
the spectral gap of random quantum channels (Hastings; González-Guillén–Junge–Nechita;
Lancien–Pérez-García). The known obstacle: `T_{ac}` are corners of `U†(E_{ac} ⊗ 1)U` for a
*single* Haar unitary with deterministic matrices beside it, in a tensor representation; say
exactly which theorem covers which part and where each stops. If the needed strong-convergence
statement is not in the literature, isolate it as one named hypothesis, prove the theorem
conditionally on it, prove unconditionally everything that does not need it (for instance the
Bell plane, product-form `K`, a restricted class of `K`, or `k = 2`), and say what a proof of
the hypothesis would take.

**E. One copy.** `E_F(flat_V)` against `m_1(V)`: by A, the limit of `m_1` should be
Belinschi–Collins–Nechita's value (`L_k(a)` in `mc-largen`); the frame of vectors
`P_V(φ ⊗ e)` gives an upper bound near `L_k(t)`. Is `lim E_F(flat_V)` equal to `lim m_1(V)`?
Compute or bound it: the binding `b = E_F − E_C` needs it, and no result on two copies is a
statement about binding without it.

**F. All `n`.** Do `m_n/n` and `F_n/n` converge almost surely, for each fixed `n`, to
deterministic functions of `(k, t)`? Then `E_C(flat_V)` is bounded above by their infimum,
almost surely; say what uniformity in `n` would give equality.

**G. Anything better you find**, including from `explore/large-n/susy.md`.

Work in this order: (1) A, B, C in full: they are exact and everything else stands on them;
(2) numerics before proofs for D and E (the reviewer's advice on `mc-largen`): minimise the
entropy over the complement of the zero-mode sector at `k = 2, 3`, several `t`, growing `m`,
many starts, and compare with `2m_1`; the same on `V ⊗ V`; lower and upper bounds on
`E_F(flat_V)` at small sizes. Let the outcome decide between (i) and (ii); (3) the proof.

## Rules specific to this node

- The headline is a statement about `E_C` or about `E_F − E_C` of the flat states, in the node's
  first paragraph, in plain words, at exactly the strength proved. "No theorem of this kind
  could be proved; here is the strongest true thing and where each route stops" is an
  acceptable result; an inflated one is not.
- Random constructions: the probability space, the sense of the limit, every constant, and which
  cited theorem (by number, from the local copy) supplies each step. Nothing from memory.
  Unrefereed preprints may carry a step only if the statement says so.
- A conditional theorem names its hypothesis in the statement itself, never in a remark.
- Say plainly what the closest prior statement is and what is added (the reviewer will check
  Collins–Fukuda–Nechita on the Bell input for conjugate random channels, Fukuda–Nechita on
  additivity rates, and Matsumoto–Shimono–Winter).
- Numerical support with seeds and tolerances in `runs/mc-edge/`; tests in `test/mc-edge/`.
- No field-theory words in the node without a one-sentence definition; the reader knows none.

**You may write only:** `nodes/mc-edge.md`, `src/mc-edge/`, `test/mc-edge/`, `runs/mc-edge/`,
`scratch/mc-edge/`, and new folders under `refs/`. Do not commit.

Write the node file early (leads and skeleton first) and extend it. When you stop: reply in 5–15
lines: the headline and its strength; which leads are proved, known, false, open; what was
checked and how; what a reviewer should attack first.

## Addendum, 2026-12-11 19:05Z (the user: "so astra is doing the efetov method?")

Yes: the supersymmetry method is **your** route, not only something to read from the parallel
exploration. The brief above asked for the proof by strong convergence and left the method to
the other delegate; that split is withdrawn.

- **Carry out the Efetov calculation yourself** for the lower edge of `T_K`: the exact
  superintegral for the averaged resolvent (ratio of determinants; commuting and anticommuting
  variables), the average over the Haar isometry `W` (Zirnbauer's colour–flavour transformation
  is the form of the method for unitary groups; a Gaussian `W` with the constraint `W†W = 1`
  imposed is another), the reduced integral over a supermatrix of fixed size, its saddle points,
  the zero mode and the massive modes. First at one copy, where the answer is known
  (Belinschi–Collins–Nechita): that calibrates it. Then on `V ⊗ V̄` and `V ⊗ V`, where `W`
  enters at fourth order and the textbook derivation does not apply: say what replaces it
  (a matrix-valued superfield `Φ`, a second decoupling, an integral of Itzykson–Zuber type) and
  how far it can be pushed.
- **Then make it a proof.** Each step of the method is either an exact identity (the
  superintegral representation; the group average) or an asymptotic evaluation that can be made
  rigorous (saddle point with error bounds: Disertori–Pinson–Spencer; Shcherbina and Shcherbina;
  Disertori–Spencer–Zirnbauer are the models, to be read locally). Where a step cannot be made
  rigorous by these means, replace it by a theorem of free probability or strong convergence
  that gives the same output, and say so. The node should show both: the method's derivation,
  marked heuristic where it is, and the theorem with its proof.
- An averaged density of states does not control an edge by itself (an average sees no single
  outlier): say how the edge and the union over `K` are handled (moments or resolvent bounds
  of high order, concentration on the unitary group, a net over `K`).
- The exploration `explore/large-n/susy.md` remains a second, independent derivation and the
  source of numerics; where it and you disagree, say so in the node.
