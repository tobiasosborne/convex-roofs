# Proposed node graph after wave 1

For the advisor's ruling. `dag.md` itself is unchanged except for the status of `fd-ensembles`.
Line letters and numbers (A1, B6, …) refer to `plan/plan.pdf`, Section 2. **Vital** marks a node
the plan's main line rests on (rule 9 of `CLAUDE.md`: a vital node gets a third review round if
round two still finds a blocker).

Main line (vital, in order): `rf-duality` → `fd-fock` → `bo-lift` → `bo-lastparticle` →
`bo-formation` → `bo-limits`. The warm-up `fd-ensembles` precedes it as the style exemplar; it is not vital, since
`rf-duality` uses only the graph hull (council round 1, M4 and C6).

## Existing rows

| id | proposal | reason |
|---|---|---|
| fd-ensembles | **keep**, statement fixed as A1 (ensembles = rank-one measurements; isometry into $L^2$ of a labelled decomposition; change of weights) | the warm-up; node in review in wave 1; not vital (nothing downstream uses it), but the style exemplar |
| fd-fock | **restate** as B1, both forms: the symbol $s_N$ is a bijection from operators on $\mathrm{Sym}^N V$ onto polynomials of degree $\le N$, uniformly dense in the continuous functions; and $L^2(\nu)$ is the charge-zero, pair-free part of the Fock space over $V\oplus\bar V$, with constants $c_\ell=1/(D_{2\ell}\binom{2\ell}{\ell})$. **Vital** | the thesis' step 3 holds after doubling the modes (council C2); roofs need the uniform norm (council A7) |
| fd-field ★ | **restate** as the pair B4 + B7: the roof is the fixed-density ground energy over condensate mixtures exactly, and over all bosonic states up to $t(K_2)/(N-1)$; finite equality criterion | step 4 of the north star made precise; strict finite gap is a theorem (B5) |
| fd-views ★ | keep | the target |
| sy-dh ★ | **split**: `bo-freebose` (B9) carries the closed form of $Z_1$, the one use of the theorem that is natural and a proof step; `sy-smoothed-ef` and `sy-sectors` are kept but record that their proofs are elementary and the theorem only names the limit law (forced) | plan §5 after the verifiers and council round 1 (C4, M10) |
| in-yu, in-wootters, in-definetti, in-mh, in-ecost, in-msw, in-hsos, in-berezin, in-bogoliubov, in-prior | keep | still inputs; `in-definetti` (ii) is now used only as a cross-check, B6 replaces it on the main line |
| rf-duality | **keep**, statement A2 (+ A3 extreme laws). Depends on nothing (the graph hull). **Vital** | proved in five drafts with the same argument; first node of the main line |
| rf-fisher | **restate** as Br3 (Fisher = least within-condensate noise, $\FQ/(4N)$; note the factor $1/N$) plus the residual identity of `symp` 15 | the separable two-copy formulation is a special case of B4 at $N=2$ |
| rf-thermal | keep, open | untouched in wave 1 |
| rf-moments | keep, open | untouched |
| rf-ratio | **restate** as A5 with the completing-the-square proof | proof now drafted (`meas` 13) |
| rf-rank3 | keep, low priority | no wave-1 progress |
| rf-class ★ | **restate**: classify costs whose roof is saturated ray by ray by a global inequality (A5–A7); first instances `rf-additive`, `rf-flat` | the common mechanism found in `meas`, `symp`, `bos` |
| al-husimi | **merge** into `bo-toeplitz` (B8) | B8 has the two-sided bound with exact mean |
| al-grid | **restate** as A8 (grid LP with explicit lower bound) | proof drafted (`meas` 17) |
| al-gram | **merge** into `bo-lift` (the matrix test of B4 is the Gram certificate) | same object (`bos` bridges) |
| al-entropic | **restate** as E3 (cooling); depends on `an-fieldfit` | drafted |
| al-wells, al-recover, al-average ★ | keep, open | |
| al-flow | **restate** as E4 (exact reweighting path); the transport flow stays a [GUESS] | E4 is exact and elementary |
| co-roof, co-level, co-anneal, co-schur, co-fluct | keep | code nodes, not started |
| bo-lift | **restate** as B4 (exact separable search, strict relaxation, finite equality criterion), with B5 as its example. **Vital** | |
| bo-schur, bo-superadd | **merge** into `bo-schur` = C1 | the same two lemmas in three drafts |
| bo-formation | **keep** as C2, proved through B6 (no $\lambda_{\min}$); the Husimi route of `form` 7 as an alternative. Depends on `bo-lastparticle`. **Vital** | |
| bo-rate | keep, open: the sharp rate of $\mathrm{E_F}-L_N^S$ | survey 2's $\Theta(\log N/N)$ is unreviewed |
| bo-twoqubit | keep | |
| bo-holevo | keep, open | |
| bo-locc | **restate** as C8 (local operations on preparations) and record that no LOCC–ground-state theorem exists | `form` 8 |
| bo-limits | **restate** as C6: the limits do not commute; pure crossover $\min(S,a/2)$; sufficient exponential diagonal. **Vital** | resolved in two drafts |
| bo-dictionary ★ | keep | |
| bo-coherent | **merge** into `sy-hbar` (D2) | |
| bo-fisher | **merge** into `rf-fisher` | |
| bo-hessian, bo-omega, bo-doublet, bo-tunnel, bo-softmode, bo-fluct ★ | keep, open; add to each: the entropy's second derivative diverges at reduced-rank Schmidt contacts (`muse` W3), so harmonic pictures need a boundary analysis there | |
| nv-novelty | keep | |

## New rows

| id | statement (one line) | depends on | source |
|---|---|---|---|
| rf-width | A4: the maximal spread of mean costs at one average is $2\min_W\lVert f-y_W\rVert_\infty$ | rf-duality | `meas` 7 |
| rf-additive | A6: ratio roofs add iff the $X_j$ commute; commutator penalty | rf-ratio | `meas` 14, `symp` 15 |
| rf-flat | A7: flat optimal ensembles and $R_{h\circ c}=h(R_c)$; two-qubit $\mathrm{E_F}$ | rf-duality, in-wootters | `meas` 15 |
| bo-gap | B5: the qubit $y_Z^2$ example, $L_N^{\rm pol}=-1/(N-1)$ for even $N$ (Dicke state), $-1/N$ for odd $N$ (mixture of the two middle Dicke states) | bo-lift | four drafts; verified |
| bo-lastparticle | B6: keep the last particle (with the pure-state draw), exact mean, $O(k^2/N)$ marginal error and the growing-$k$ bound, no $\lambda_{\min}$. **Vital** | fd-fock, in-chiribella | `bos` 6 |
| bo-twobody | B7: $R_f-L_N^{\rm pol}\le t(K_2)/(N-1)$, attained | bo-lift, in-jwx | `bos` 7–8 |
| bo-toeplitz | B8: two-sided bound for continuous costs | bo-lastparticle | `bos` 9 |
| bo-freebose | B9: free-boson thermal states are condensate mixtures; the closed form of $Z_1$ (with the continuous limit at repeated eigenvalues) | fd-fock | `anal` 12, `symp` 11 |
| sh-series | C3: the power-trace series for the entropy, a finite-body observable with error $d_A/((L+1)\ln2)$ | fd-fock | `meas` 12, `anal` 14 |
| sh-rates | C5: three operational rates of a source of independent $N$-boson blocks; $\mathrm{E_F}$ as a two-limit minimum at fixed density | bo-formation, in-matsumoto07, in-devetakwinter | `form` 9, 16 |
| sh-nonadd | C7: non-additivity lives inside one boson; flagged example | bo-limits | `form` 11 |
| sy-hbar | D2: $\hbar_{\rm eff}=1/N$ from commutators and condensate variances | fd-fock | `symp` 14 |
| sy-sectors | D3: sector identity and the lattice formula for the formation operator's density of states | bo-schur | `symp` 8–9, `form` 15 |
| sy-scrooge | D4: random frames give the Scrooge law and an upper bound | fd-ensembles | `meas` 9, `symp` 6 (prior: Goldstein et al.) |
| sy-smoothed-ef | the smoothed formation roof at $I/(ab)$; $k$ is the complex codimension of the product states | an-fieldfit, in-schmidt | `symp` 13 |
| rf-continuity | $\roof_f$ is continuous on all states, across changes of rank | rf-duality | `anal` 2; Bucicovschi–Lebl 2013 Thm. 6.1 (entanglement measures) (council M6) |
| an-fieldfit | the smoothed problem at temperature $\tau>0$: the Gibbs density $p_\tau$ with mean exactly $\rho$ exists and $D^2\roof_\tau=\tau C_{p_\tau\nu}^{-1}$ | rf-duality | `anal` 5 (council M4: removes the cycle al-entropic ↔ an-curvature) |
| an-equation | E1: the roof equation on every face, uniqueness, qutrit counterexample | rf-duality, rf-continuity | `anal` 3–4 |
| an-curvature | E2: $r-1$ curvatures of the smoothed roof are $O(\tau/\lambda_{\min})$ | an-fieldfit | `anal` 5–6 |
| an-ldp | E5: large deviations of sample means priced by the roof, with $\tau_m,\epsilon_m\to0$, $m\epsilon_m^2\to\infty$ | al-entropic, rf-continuity | `anal` 9 |
| in-chiribella | Chiribella 2010, Thm. 3, eq. (13) (measure-and-prepare de Finetti with a spectator) | — | input, read by `bos` |
| in-jwx | Jeronimo–Wu–Xu 2026, Prop. 3.5, eqs. (3.16)–(3.21) | — | input, read by `bos` |
| in-matsumoto07 | Matsumoto 2007, Thms. 5, 9 (entanglement of symmetric states) | — | input, read by `form` |
| in-halvorson | Halvorson 2003, Thms. 1–2 (arbitrary ensembles by remote preparation) | — | prior result for `fd-ensembles` |
| in-devetakwinter | Devetak–Winter, Thm. 10 (hashing bound), used by `sh-rates` | — | input |
| in-schmidt | Christandl et al. 2014 Cor. 5.16 (Schmidt-coefficient law of a uniformly random pure state) | — | input |
