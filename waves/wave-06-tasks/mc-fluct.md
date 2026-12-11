# Task: author `mc-fluct` (wave 6): is mean field stable? Fluctuations

Read `waves/wave-06-tasks/_common.md` first and follow it. Then `waves/wave-06.md`.

You are the author (GPT-6.2 Astra). Node: `nodes/mc-fluct.md`. Other authors are writing
`mc-ladder`, `mc-meanfield`, `mc-bosons`, `mc-infinite` (Astra) and `mc-renyi` (Opus: the
laboratory, Rényi entropy of order `p` on the antisymmetric subspace) now; use the brief's
notation, read their node files if they exist by the time you need them, and do not edit them.

The user, 2026-12-11, after the brief was written: "a whole bunch of large-N tooling, e.g.
fluctuations, could have bite in this case". This node is that. The advisor's reading, all of it
leads: (i) the product (mean-field) solution of the two-copy problem is a critical point, and the
first question large-N physics asks is whether it is **stable**: the second variation around it,
the normal modes. If it is unstable, binding is proved by a local computation; if it is always
stable, binding can only be a jump to a distant solution (a first-order transition), which would
explain why no explicit violation for the von Neumann entropy has ever been found by
perturbing. (ii) For the von Neumann cost the term `−x log x` has infinite slope at zero, which
should make mean field rigid against every direction that adds a new Schmidt component; for
Rényi order `p > 1` the cost is smooth and mean field can go soft. (iii) There is a theorem in
the literature that looks like (i): Gour and Friedland, "The minimum entropy output of a quantum
channel is locally additive" (arXiv:1105.6122). (iv) There are three large numbers, not two:
particles `N`, copies `n`, and the local dimension `d`, and Hastings' examples live at large `d`,
where random-matrix methods compute limits exactly.

What is wanted, as numbered statements with structured proofs:

1. **The two-copy test function.** `W` an optimal field for `ρ` (`nodes/rf-duality.tex`: the roof
   is `max_W {Tr Wρ + e(W)}`, `e(W) = min_ψ [s(ψ) − ⟨ψ|W|ψ⟩]`, optimal preparations live on the
   contact set where the minimum is attained). On unit vectors of `V ⊗ V` put
   `G(Ψ) = s(Ψ) − ⟨Ψ| W⊗1 + 1⊗W |Ψ⟩ − 2e(W)`. It vanishes at products of contacts. Prove: `G ≥ 0`
   on `V ⊗ V` implies `F_2(ρ) = 2E_F(ρ)`; say whether the converse holds (if `F_2 = 2E_F`, must
   some optimal `W` have `G ≥ 0`? prove or give the gap) and the `n`-copy form. So binding at two
   copies needs a vector with `G < 0`, and the question is where such vectors can be.
2. **Local stability for the von Neumann cost.** First and second variation of `G` at a product
   of contacts `ψ_a ⊗ ψ_b`, along every tangent direction in `V ⊗ V`: the directions that stay
   inside the support of Alice's reduced state (a finite quadratic form; the dag row `bo-hessian`
   has an unreviewed formula) and the directions that add new Schmidt components (a term of order
   `ε² log(1/ε²)` with a sign: compute it). Prove the strongest true statement of the form "every
   product of contacts is a local minimum of `G`", with hypotheses, or exhibit an instability.
   Read Gour–Friedland locally and say exactly what they prove, for which objects, and whether
   our statement (a roof, with the linear term `W`, on a subspace) follows from theirs, extends
   it, or is different. If mean field is locally stable: a quantitative form (a neighbourhood of
   the set of products of contacts, in a stated distance, inside which `G ≥ 0`, with its radius
   in terms of the data), so that any binding vector is at least that far from every mean-field
   one. Then the sentence for the user, exactly as strong as what is proved: binding for the
   entanglement of formation is never a soft instability of mean field; it is a jump.
3. **Smooth costs can go soft.** The same second variation for the Rényi cost of order `p > 1`
   (and for a polynomial cost in general): a criterion, in terms of a finite matrix built at the
   contacts, for an unstable direction, hence a proof of binding by a local computation. Compute
   it on the antisymmetric subspace of `C^d ⊗ C^d` for `d = 3, …, 6`: for which `p` is the product
   minimum locally unstable (call the least such `p` the stability threshold), and compare with
   `mc-renyi`'s two-copy numbers when they exist (`runs/mc-renyi/`): does binding set in where
   stability is lost (continuously), or before it (by a jump)? What happens to the threshold and
   to the stiffness as `p → 1`?
4. **Fluctuations in the particle direction.** At fixed `n`, for a polynomial cost (the Rényi
   cost of integer order after the lift of `bo-lift`): what a Bogoliubov theorem says about the
   `N`-boson level beyond the roof: the next term in `1/N`, the excitation energies as the normal
   modes of Statement 2/3's quadratic form at the contacts. Read
   `refs/nam-2014-collective-excitations-1402.1153` and the dag rows `in-bogoliubov`, `bo-twobody`,
   `bo-omega`, `bo-doublet`, `bo-fluct` (the last three are unproved session material). State
   precisely what is a theorem in the literature under which hypotheses, what transfers to our
   setting (a constraint on the one-particle state, several contacts, no kinetic term), and what
   is conjecture. For two sites: the normal modes of a product of contacts against the union of
   the one-site modes; the shift is the interaction. Do not claim a Bogoliubov theorem for the
   entropy cost: it is not twice differentiable at reduced-rank contacts; say what replaces it.
5. **Fluctuations in the copy direction.** In `ρ^{⊗n}` the collective observables
   `n^{-1/2} Σ_j (X_j − Tr ρX)` have, in the limit, the commutation relations of a free Bose field
   (one oscillator for each pair of distinct levels of `ρ`, classical Gaussians for the rest):
   state it in elementary terms with the smallest example (one qubit rung), cited by theorem
   number from sources you fetch (Goderis–Verbeure–Vets 1989; quantum local asymptotic
   normality, Guţă–Kahn and Kahn–Guţă, on arXiv). Then the honest part: does this field know
   anything about the cost? What is known about the second-order term of `F_n` (for pure states:
   `refs/datta-2014-second-order-asymptotics-1403.2543`, the variance `v` of `bo-limits`
   Statement 3; for mixed states: is anything known beyond `F_n = n·E_C + o(n)`)? Theorem, lead
   or nothing.
6. **The third large number.** Local dimension `d`. Fetch by title and read: Collins and Nechita,
   "Random quantum channels" I and II; Belinschi, Collins and Nechita, "Eigenvectors and
   eigenvalues in a random subspace of a tensor product" and "Almost one bit violation for the
   additivity of the minimum output entropy". State by theorem number what is computed exactly
   as `d → ∞` for a random support (the limiting set of Alice's spectra; the large eigenvalue of
   the pairing vector on a support and its conjugate), and what size of two-copy violation
   follows, for which quantity (the least cost on the support, not yet a roof at a product
   state: say what the step to `b_2(ρ) > 0` needs; `mc-meanfield` treats the flag construction).
   One page. No analogy beyond what the theorems say.
7. "On the circle" (the house family on span{00, 11}: the contacts are explicit
   (`nodes/qb-formation.md`), the second variation of `G` at each product of contacts in closed
   form, checked numerically), "Is this the natural form?", and the other closing sections.

Code (`src/mc-fluct/`, `test/mc-fluct/`, `runs/mc-fluct/`): `G` and its second variation at
products of contacts for the house family and for a few random supports of rank 2 and 3 (optimal
fields from the certified solvers in `src/al-*` or from closed forms), finite differences against
the formulas; the Rényi stability thresholds of Statement 3.

Read: `nodes/rf-duality.tex`, `nodes/qb-formation.md`, `nodes/rb-formation.md`,
`nodes/bo-lift.tex`, `nodes/bo-twobody.tex`, `nodes/bo-limits.tex` (statements),
`nodes/sh-reference.md`, `waves/wave-06-tasks/mc-renyi.md` (what the laboratory computes).

May write: `nodes/mc-fluct.md`, `src/mc-fluct/`, `test/mc-fluct/`, `runs/mc-fluct/`,
`scratch/mc-fluct/`, new folders under `refs/`. Nothing else.

Reply as `_common.md` says.
