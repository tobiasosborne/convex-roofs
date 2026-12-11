# Task: author `mc-renyi`, the laboratory (wave 6)

Read `waves/wave-06-tasks/_common.md` first and follow it. Then `waves/wave-06.md`.

You are the author (Claude Opus 5.5). Node: `nodes/mc-renyi.md`, code `src/mc-renyi/`, tests
`test/mc-renyi/`, data `runs/mc-renyi/`. A reviewer of the other provider (Astra) will check it.

Why. For the entanglement of formation itself no explicit state with binding (`b > 0`, i.e.
formation not additive on copies) is known: Hastings' proof is by random choice in very high
dimension. The explainer the user wants needs a case where failure of mean field can be **seen and
computed**. The advisor's lead: replace the von Neumann entropy by the Rényi entropy of order `p`,
`S_p(σ) = (1 − p)^{-1} log₂ Tr σ^p`, as the cost on pure states, and take the support `V` to be the
antisymmetric subspace of `C^d ⊗ C^d`. For the minimum of that cost over the subspace, explicit
violations of additivity are in the literature. Everything below is a lead until you have read the
sources and computed.

Fetch and read (arXiv; generic client name): Grudka–Horodecki–Pankowski 0911.2515 ("Constructive
counterexamples to additivity of minimum output Rényi entropy of quantum channels for all
p > 2"); Werner–Holevo quant-ph/0203003; Yura quant-ph/0306009 (entanglement cost of three-level
antisymmetric states); Christandl–Schuch–Winter 0910.4151 (entanglement of the antisymmetric
state); Hayden–Winter 0807.4753; Cubitt–Harrow–Leung–Montanaro–Winter 0712.3628. Local already:
`refs/vollbrecht-2001-symmetry-quant-ph-0010095`, `refs/terhal-2000-isotropic-quant-ph-0005062`.

What is wanted:

1. **The cost and its roof.** `f_p(ψ) = S_p(Tr_B P_ψ)`, its roof `R_p(ρ)`, and the many-copy
   quantities of the brief with `f_p` for `s`: `F_n^{(p)}`, `b_n^{(p)}`. Which properties of the
   brief survive for `p ≠ 1` (additivity of `f_p` on product pure states: yes; the free-part
   argument used concavity of the entropy and `S(A_j) ≥ E_F(τ)`: does it hold for `S_p`, which is
   not concave for `p > 1`? If not, what replaces identity (I) and the mean-field value: say
   exactly; the mean-field value is in any case the least cost over product preparations, which
   you should prove equals `n·R_p(ρ)` or correct).
2. **Symmetry lemma.** If a compact group of local unitaries `g_A ⊗ g_B` preserves `V` and acts
   irreducibly on it, the only invariant state on `V` is the flat one, `ρ_V = P_V / dim V`, and
   `R_f(ρ_V) = min_{ψ ∈ V} f(ψ)` for every continuous cost invariant under the group. Proof
   (average any ray over the group); closest prior statement in Vollbrecht–Werner by equation
   number. Consequence: for the flat state on the antisymmetric subspace (the antisymmetric
   Werner state) the roof at `n` copies is the least cost over `V^{⊗n}`, so non-additivity of the
   least output Rényi entropy of the channel "antisymmetric pair, trace out one half" is exactly
   `b_n^{(p)} > 0`. Check that `V^{⊗n}` is irreducible under the product group.
3. **One copy.** The least and the full range of `f_p` on the antisymmetric subspace for each
   `d` (for `d = 3` every vector is `u ∧ v` and the cost is constant: 1 bit for every `p`).
4. **Two copies: the computation.** For `d = 3, 4, 5, 6` (further if it fits under `bin/light`)
   and a grid of `p` in `(0, 6]` including `p = 1, 2` and the limit `p → ∞` (largest eigenvalue):
   (a) the trial vector of the literature and its cost in closed form, checked numerically;
   (b) a numerical search for the least cost over `V ⊗ V` (many starts, stated seeds; exploit the
   symmetry `U ⊗ U ⊗ W ⊗ W` to cut the search); (c) lower bounds where they can be proved (for
   `p = 2` the least of `−log₂ Tr σ²` is a largest-eigenvalue problem for a fixed operator on two
   copies of the vector: do it exactly; for `p = ∞` the largest Schmidt coefficient is a largest
   singular value problem: exactly; for integer `p` the symmetric-copies floor of
   `nodes/al-lower.md` Statement 16 or of `nodes/al-copies.md` Statement 7 may apply). Output:
   `b_2^{(p)}(d)` as an interval per grid point; the curve in `p` at each `d`; **where is it zero,
   where positive, is there a threshold `p*(d)`, what happens at `p = 1`** (for `d = 3`, Yura's
   theorem says the cost is additive at `p = 1`: reproduce `F_2 = 2` numerically as a check).
5. **Three copies** if it fits, at `d = 3` or 4: does binding grow per site (`b_3` against `b_2`)?
6. **What the binding state looks like.** For one `(d, p)` with clear binding: the best vector
   found, its `S_j` and `T` in the brief's sense (with the Rényi caveat of item 1), its symmetry,
   a description a physicist would recognise (which pairs are entangled with which).
7. Data files that an interactive page can load directly (`runs/mc-renyi/*.json`: grids of `d`,
   `p`, lower and upper ends, the trial value, the best vector for a few points), with a README of
   their fields.
8. The node in the house Markdown with the closing sections. Say plainly which statements are
   proved here, which are cited, which are numerical.

Tests: closed forms first (`d = 3` one copy; product vectors; the trial vector), refusals outside
the domain, under two minutes.

May write: `nodes/mc-renyi.md`, `src/mc-renyi/`, `test/mc-renyi/`, `runs/mc-renyi/`,
`scratch/mc-renyi/`, new folders under `refs/`. Nothing else.

Reply as `_common.md` says.
