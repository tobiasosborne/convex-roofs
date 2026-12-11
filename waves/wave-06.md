# Wave 6: many copies as a lattice

Advisor's brief (Claude Fable 5.2), 2026-12-11. The user, the same day, after rereading the whole
project: the mathematics of one copy is "more or less settled"; "one lacking picture is the more
direct connection to the quantum Shannon side"; "the many copy case feels very suspiciously to me
like a quantum field theory lurking in the background ... the case of a bipartite state led us to a
0+1 QFT. Many copies feels pretty much like a second dimension"; "Hastings counterexample could be
interpreted as saying that large-N limit is *not* mean field (for certain systems)"; and the order:
"I first want to solidify the many copy case. Can you run our project loop on this direction. Our
desired output is a standard set of artifacts: an example-driven explainer with plenty of
interactive demos, a comprehensive account of the results. use only claude and codex this session
... latest astra model is prover of choice."

The advisor runs this wave directly (no orchestrator): dispatches, commits, publishes. Providers
this wave: **Claude and Codex only.** Authors of proofs: GPT-6.2 Astra (`xhigh`). Code, figures,
pages, documents, and the reviews of Astra's nodes: Claude Opus 5.5 (`high`). Reviews of Opus's
nodes: Astra. Wave 5 and the algorithm strand stay parked.

## The picture to make solid

One copy gave a system with no space: `N` bosons in `r` modes, `ħ = 1/N`, classical configurations
the pure states. The proposal: **copies are sites, not particles.**

- `ρ` is a state of `A ⊗ B` with support `V`, rank `r`. Entropies in bits. `s(ψ)` is the entropy
  of Alice's reduced state of the pure state `ψ` (the entropy of entanglement).
- `n` copies are `n` **sites** `j = 1, …, n`. Site `j` carries the pair `A_j B_j` (a **rung**). A
  pure state `Ψ` of `V^{⊗n}` is a state of a **two-leg ladder**: Alice's leg `A^n = A_1 … A_n`,
  Bob's leg `B^n`. Its cost is the entanglement between the legs, `s(Ψ) = S(A^n)_Ψ`.
- A **preparation** of `ρ^{⊗n}` is a probability measure `μ` on the pure states of `V^{⊗n}` with
  mean `ρ^{⊗n}`. `F_n(ρ) = E_F(ρ^{⊗n})` is the least mean cost; `E_C(ρ) = lim F_n/n = inf F_n/n`
  (`in-ecost`). A **product preparation** has every atom a product over sites (the labels may be
  correlated). It is the mean-field ansatz.
- For a pure `Ψ` on the ladder put `S_j(Ψ) = S(A_j)_Ψ` and `T(Ψ) = Σ_j S_j(Ψ) − S(A^n)_Ψ ≥ 0`, the
  **total correlation** among Alice's sites. Then, trivially,

  `F_n(ρ) = min over preparations μ of ρ^{⊗n} of ∫ [ Σ_j S_j − T ] dμ`.     (I)

- The advisor's two-line argument, to be checked: the **free part** alone has minimum exactly
  `n·E_F(ρ)`, attained on product preparations. (The rung-`j` reduced states `τ_x` of the atoms
  average to `ρ`; `S(A_j) ≥ E_F(τ_x)` by concavity of the entropy; `Σ_x p_x E_F(τ_x) ≥ E_F(ρ)` by
  convexity of the roof.)
- So `b(ρ) = E_F(ρ) − E_C(ρ) ≥ 0` is a **binding energy per site**: what correlating Alice's sites
  gains (`T`) beyond what it costs in the on-site term. **Mean field is exact iff formation is
  additive on copies of `ρ`.** `b_n(ρ) = E_F(ρ) − F_n(ρ)/n`, `b = sup_n b_n`.
- Hastings 2008 with Shor 2003, in the form with identical copies already in the accepted
  `nodes/sh-reference.md` ("Derivation from the cited existence result"): there is `ω` with
  `E_C(ω) ≤ E_F(ω) − Δ/4`, `Δ > 0`. So mean field fails on a complete graph of sites.
- Why this looks impossible: on a complete graph mean field is a theorem whenever the energy per
  site is a function of few-site marginals (Fannes–Spohn–Verbeure 1980; Raggio–Werner 1989; the
  finite de Finetti theorems). The interaction `−T` is among all sites at once and of order `n`.
- Two parameters with two roles: `N` (particles, `ħ = 1/N`; mean field exact: `bo-formation`,
  `bo-lastparticle`) and `n` (volume). `bo-limits` (accepted) is the statement that the limits do
  not commute, with the double-scaling parameter `log₂N / n`.
- Two Bose systems, one inside the other: `Sym^N(V)^{⊗n}` (`N` bosons at each site; `n·r` modes;
  an ordinary lattice Bose field; classical configurations `(CP^{r−1})^n`, the product states)
  inside `Sym^N(V^{⊗n})` (each boson is a whole chain; `r^n` modes; the system of `bo-limits`).
- Infinite volume: the quasi-local algebra of the lattice, the product state `ρ^{⊗∞}`, its
  representation, preparations as measurements in the commutant (Bratteli–Robinson, vol. 1,
  ch. 2.3 and 4.1–4.2: to be read locally), `nodes/fd-ensembles.tex` as the finite case.
- The wave-2 negative result (`sh-reference`: the `n` purified copies are not usefully a
  condensate) treated copies as identical particles. It does not touch sites, which have labels.

Everything above except what cites an accepted node is the advisor's expectation, not a result.
A lead that is false is reported as false, with the counterexample and the strongest true statement.

## Nodes

New family `mc-*` ("many copies"), in the house Markdown (`print/FORMAT.md`; models
`nodes/rb-*.md`, `nodes/qb-formation.md`), code `src/mc-<x>/`, tests `test/mc-<x>/`, data
`runs/mc-<x>/`. Notation above is binding for all of them.

| id | content | author | reviewer |
|---|---|---|---|
| `mc-ladder` (**vital**) | The setup; identity (I); the free part and its equality cases; product preparations cost exactly `n·E_F`; `b_n`, `b`: bounds, monotonicity along multiples, continuity (what is known, read locally), where `b = 0` is known; preparations symmetric under permutations of sites; the three-leg form with the purifying leg (Koashi–Winter, from `sh-reference`): cost as the least entanglement per rung that a measurement of the third leg can leave; worked examples (the house family on span{00, 11}; the swap-sign example of `sh-reference`; one non-trivial two-copy computation) | Astra | Opus |
| `mc-meanfield` (**vital**) | The mean-field theorem on the complete graph in elementary form with its proof and explicit error (sources read locally); exactly which hypothesis the cost breaks, with a quantitative example (states whose few-site marginals are all nearly product while `T` is of order `n`); the exact failure (Hastings and Shor read locally, the identical-copies construction with constants; what is known about how large the system must be and how small `Δ` is); the known additive cases re-derived as "no binding possible", and a general criterion if there is one; the lead "vector against matrix" (Hastings' input is the singlet of the channel with its conjugate) judged: theorem, analogy or nothing | Astra | Opus |
| `mc-bosons` | The two nested Bose systems: the inclusion and the dimension counts; the site-wise level (least mean of the Schur yield of `A^n` over states of `Sym^N(V)^{⊗n}` whose one-row state is `ρ^{⊗n}`): does it tend to `n·E_F`, with what rate (a several-site form of `bo-lastparticle`), or what is true; the operator form of `S(A_1A_2) ≤ S(A_1) + S(A_2)` for the yield observables (Kronecker coefficients; `refs/christandl-2004-spectra-quant-ph-0409016`), i.e. an interaction operator whose mean on condensates is `T` up to an explicit error; the classical field limit of the site-wise system; `bo-limits` restated as volume against `ħ` | Astra | Opus |
| `mc-infinite` | Infinite volume in the sense of Bratteli and Robinson: the algebra, `ρ^{⊗∞}`, its representation (factor, type: cited), preparations of `ρ^{⊗∞}` against the commutant with `fd-ensembles` as the finite case; **`E_C` as the least mean of an entropy density over preparations of `ρ^{⊗∞}`: defined carefully, then proved, or replaced by what is true**; what the type of the factor does and does not know about `b` | Astra | Opus |
| `mc-renyi` | **The laboratory.** A cost for which binding is explicit and small: the Rényi entropy of order `p` in place of the von Neumann entropy, on the antisymmetric subspace of `C^d ⊗ C^d` (Grudka–Horodecki–Pankowski 2010, arXiv:0911.2515; Werner–Holevo 2002; for `p = 1`: Yura 2003, Christandl–Schuch–Winter 2012: all to be fetched and read). Lemma: at a state invariant under a group of local unitaries acting irreducibly on `V`, the roof is the minimum of the cost on `V` (Vollbrecht–Werner, local). Then `b_2` as a function of `p` and `d`, computed with certificates where possible: where is it zero, where positive, is there a threshold. Code, data, figures-ready tables | Opus | Astra |
| `mc-fluct` (added 2026-12-11, the user: "a whole bunch of large-N tooling, e.g. fluctuations, could have bite in this case") | Is mean field stable: the second variation of the two-copy problem at products of contacts; local stability for the von Neumann cost (against Gour–Friedland 2011, local additivity), so that binding is a jump; smooth costs can go soft (Rényi `p > 1`, threshold compared with `mc-renyi`); fluctuations in the particle direction (Bogoliubov), in the copy direction (collective observables as a free Bose field; second-order terms), and the third large number, local dimension (random supports) | Astra | Opus |
| `sh-rates` (existing draft) | Finished from `reviews/sh-rates-response.md`, consistent with the accepted `bo-limits`; then reviewed | Opus | Astra |

Review: `reviews/REVIEWER.md`, at most three rounds (three only for the vital two). A node is
accepted only by a reviewer of the other provider.

## Artifacts (after the nodes have verdicts)

Home `manycopy/`. Register: `rebit/summary.md` (the user: "exactly the kind of artifact i was
hoping for").

1. **The explainer** (`manycopy/web/`): example-driven, many interactive demos, built like
   `rebit/web/` into single files in `print/out/artifacts/`. Every demo computes what it shows and
   says which node proves it. Candidates: the ladder and identity (I) on two copies of the house
   family, with a dial that entangles the two rungs; the swap sign that costs half a bit ("copies
   are sites, not particles"); mean field on a complete graph, exact for a pair interaction and
   failing for the entropic one; the laboratory (binding against `p` and `d`); volume against `ħ`
   (the crossover `min(S, γ/2)` of `bo-limits`); the flag construction from two states to
   identical copies.
2. **The account** (`manycopy/paper.md`, CR 10, built by `bin/roofs-pdf`): every result of the
   family with proofs or pointers to the accepted nodes, what is cited, what is open, what failed.
3. `dag.md`, `NORTHSTAR.md`, `summary/` brought up to date; `waves/wave-06-report.md`.

Only the advisor commits and publishes. Nothing is pushed without the user's word.
