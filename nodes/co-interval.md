# co-interval — certified two-sided intervals for a roof

## Unfinished (stopped by the orchestrator, 2026-12-08, wave paused)

* **Tables not produced.** `src/co-interval/tables.py` is written (20 HS random states per size,
  seeds 1000·d+i; levels via co-level `method="eig"`; rays 100/1000/10000), but both runs were
  killed at launch; `runs/co-interval/` holds no table. Expected ~45 min per size at load ~140:
  over the 10-minute guideline, needs approval.
* **Done and tested:** `interval.py` (roof_interval, formation_interval, refusals),
  `interval_certify.py` (independent checker), `test/co-interval/`: 45 tests pass in 30 s.
  Exact cases (scratch, numerical record only): bo-gap levels reproduced to the certified margin
  1e-12; c² on ρ_{3/4}: [0.4641, 0.5625036] ∋ 0.5625; E_F(ρ_{3/4}): [0.3003, 0.656062] ∋ 0.656058.
* **Probe (scratch, one NPT 2×3 state, seed 1, load ~140):** L_N^pol(linear entropy) ≈ 0 for
  N = 2,3,4 and 1.0e-4 at N = 5; L_N^S ≈ 0 for N = 2,3,4. co-level 3/43/89/302 s for N = 2..5;
  eig 21 s vs SDP 88 s at N = 3. Ray-mode upper, n = 1000: E_F ≤ 0.7746 (0.7685 with refine,
  220 s); linear entropy ≤ 0.3561 (0.3516 with refine).
* co-grid refuses all random 2×3/3×3 states (net h² ≥ 2.5 vs λ_min ≤ 0.03); the upper side uses
  co-grid's private LP/repair helpers on random rays (see "Adaptation").
* Sections "How it was checked", "Results", "Domain", "Unresolved" are still skeletons.


Status: **draft** (not reviewed). Author: Opus code author, wave 3.

## Statement

For a cost `f` (polynomial `(k, K)`, or general with `osc` and a modulus) and a state `ρ`,

    roof_interval(cost, ρ)          -> L ≤ roof_f(ρ_*) ≤ U
    formation_interval(ρ, d_A, d_B) -> L ≤ E_F(ρ_*)    ≤ U   (bits)

where `ρ_*` is the exact rational state `Herm(ρ̂)/Tr ρ̂` of the float input `ρ̂` (dictionary:
"Certified interval"). The two sides come from the sibling nodes and are re-proved here:

* **Lower.** The level bounds of `co-level`: a one-body field `W` and a number `c` with
  `H_N − dΓ(W)/N − c·I ⪰ 0` on `Sym^N V` give `roof_f(ρ) ≥ L_N^pol(f;ρ) ≥ Tr(Wρ) + c`
  (`bo-lift`, Statement 1 for the first inequality, the easy half of Statement 2 for the second);
  with the Schur yield `M_N` in place of `H_N`, `E_F(ρ) ≥ L_N^S(ρ) ≥ Tr(Wρ) + c` (`bo-formation`,
  eq. (bof-limit)). Also the grid bounds of `co-grid` when its certified net exists:
  `L_W = Tr(Wρ) + min_grid(f − y_W) − m_f(h) − h·spread(W)` (weak duality on a covering grid)
  and `L_A8` (plan item A8, node `al-grid`, **not yet accepted**: reported separately as
  conditional and never used as the certified lower end). For `E_F`, also the trivial `L = 0`.
* **Upper.** The cost of an explicit ensemble whose mean is `ρ_*` (convexity of the roof): from
  `co-grid` (its certified net, or, where the net is refused, its LP and exact repair run on a
  seeded random ray set — see "Adaptation" below).

## What was built

* `src/co-interval/interval.py` — `roof_interval`, `formation_interval`, the input checks and
  refusals, the costs used here (`linear_entropy_cost`, `concurrence_squared_cost`,
  `formation_cost` with the Fannes–Audenaert modulus and a rigorous entropy enclosure), the
  random states and rays.
* `src/co-interval/interval_certify.py` — the independent checker (imports nothing from
  `src/co-level/` or `src/co-grid/`):
  * *level certificates*: the matrix of `H_N − dΓ(W)/N − c·I` (resp. `M_N^- − dΓ(W)/N − c·I`) is
    built **exactly, in integers**, in the basis of unnormalised symmetric vectors
    `m_α = Σ(strings of occupation α)`, whose Gram matrix is `diag(N!/α!)`; matrix elements are
    `⟨m_β|K_{1..k}|m_α⟩ = Σ_γ Σ_{I,J} K_{IJ} (N−k)!/γ!` (`β = γ+occ(I)`, `α = γ+occ(J)`), the
    one-body term likewise, and for the Schur yield
    `⟨m_β|Π_λ^A|m_α⟩ = (f^λ/α!) Σ_π χ^λ(π) [occ(π_A s_0(α)) = β]` with characters from the
    Murnaghan–Nakayama rule and `log2 f^λ` replaced by a rational lower bound `ℓ_λ`
    (interval arithmetic), which can only lower `M_N` since the `Π_λ^A` are orthogonal projectors.
    Positivity is then **proved** by a floating-point Cholesky factorisation with a rigorous
    residual bound (below). `c` is chosen by the checker itself (numerical lowest eigenvalue minus
    a margin `10⁻¹²…10⁻⁴ × ‖M‖`); only `W` is taken from `co-level`.
  * *ensemble upper bounds*: exact rational barycentre `σ` of the returned ensemble; if
    `σ ≠ ρ_*`, an exact `LDL` test finds `t` with `ρ_* − (1−t)σ ⪰ 0`, and
    `roof(ρ_*) ≤ (1−t)·Σ p_i f(P_i) + t·max f`; each `f(P_i)` is replaced by a proved upper bound:
    exact for polynomial costs; for the entropy of entanglement,
    `S(σ_A) ≤ H(diag of σ_A in an exactly unitary rational basis)` (Schur–Horn: the spectrum
    majorises any diagonal; the basis is a product of rational Householder reflections built
    from a numerical eigenbasis), evaluated in interval arithmetic (mpmath `iv`).
* `src/co-interval/tables.py` — the run producing `runs/co-interval/`.
* `test/co-interval/test_certify.py`, `test/co-interval/test_interval.py`.

**The positivity proof (rigorous floating point).** For an integer Hermitian matrix `A`, let `R`
be the real symmetric embedding of `A/2^s` (size `m = 2D`), converted to doubles (relative error
`≤ u = 2⁻⁵³` per entry). With `B = fl(R − εI)`, `L` any lower-triangular double matrix (from
`numpy.linalg.cholesky(B)`), `F = fl(LLᵀ)`, `Rres = fl(B − F)`:

    ‖R_exact − εI − LLᵀ‖_F ≤ ‖Rres‖_F(1+2u) + u/(1−u)·‖diag B‖ + γ_m/(1−γ_m)·‖fl(|L||L|ᵀ)‖_F
                             + u/(1−u)·‖R‖_F + m·2⁻¹⁰⁰⁰  =: τ   (all ×(1+10⁻⁶)),

using only: each entry of a BLAS product is a sum of products in which each term passes through at
most `m` roundings, so `|fl(XY) − XY| ≤ γ_m|X||Y|`, `γ_m = mu/(1−mu)`; and a sum of nonnegative
terms has `fl ≥ (1−γ_m)·exact`. If `τ ≤ ε` then `R_exact = LLᵀ + εI + E` with `‖E‖_op ≤ τ`, so
`R_exact ⪰ 0`. A rational diagonal congruence `≈ diag(√(α!/N!))` balances the `m_α` basis first.

## Adaptation to the sibling modules (what deviates from the shared interface)

* **co-grid refuses every random 2×3 and 3×3 state.** Its certified box net has
  `h² ≤ (r−1)/(2M²)` (here ≥ 2.5 even for the coarsest net, of 6 144 rays at `r = 6` and 589 824
  at `r = 9`), while A8 and `L_W` need `h² < λ_min`, and the 40 states have `λ_min` between
  ~10⁻⁴ and 0.03: covering `CP^{r−1}` that finely needs of order `h^{−2(r−1)}` rays. The upper
  bound needs no covering, so in that case (`budget['grid'] = 'auto'`) `roof_interval` calls
  co-grid's **private** helpers `_solve_lp`, `_refine`, `_repair`, `_ensemble_value`,
  `_ensemble_out` on a seeded random ray set (invariant-measure rays, half replaced by products
  of invariant rays of `A` and `B`, plus the eigenvectors of `ρ` so the LP is feasible). This is
  co-grid's code, not a new solver; it gives an upper bound only, and it depends on private names
  that co-grid may change.
* `co-level` puts a file `certify.py` on `sys.path`; this node's checker is therefore named
  `interval_certify.py` to avoid the module-name clash.

## How it was checked

(filled in below from the test suite; numbers from `runs/co-interval/`)

## Results

(pending the runs)

## Domain of validity

(see `interval.check_state`, `parse_cost`, `_budget`; each refusal has a test)

## Unresolved / failed

(pending)

## Prior work (added 2026-12-13, part D of `waves/introduction-01.md`)

The architecture of a two-sided interval for a roof from many symmetric copies is van Cleemput,
Gühne and Rico (arXiv:2610.37785): a lower bound from the fixed-marginal symmetric programme,
their Eq. (17), with a polynomial below the entropy for `E_F`, their Eq. (22); an upper bound
from a decomposition extracted from the optimiser (their Result 4) and repaired to mean exactly
`ρ` (their Eq. (21)). Their grid error `ϵ` of the finite-grid form, Eq. (23) and Result 5, "is estimated from the polynomial
returned by the solver" (their App. F 1), so their bounds rest on solver output. The
polynomial case is Tóth, Moroder and Gühne (arXiv:1409.3806), Eq. (10). Not found in the
sources read (a partial search, `explore/prior-art/LEDGER.md`, section 4): an interval for `E_F`
of a generic full-rank state with both ends valid by proof, beyond the analytic bounds.

## Proposed dictionary entries

None.

## References fetched

None. Used locally: `refs/winter-2015-tight-continuity-1507.07775` (Lemma 1, the
Fannes–Audenaert bound, credited there to Audenaert and to Petz).
