---
title: "What large-N physics predicts about the cost of many copies"
subtitle: "A dictionary, falsifiable predictions, and their tests (exploration, wave 6)"
date: "2026-12-11 (exploration; not reviewed)"
status: "exploration; nothing here is accepted; every claim carries its own marker"
---

## Unfinished {.unnumbered}

**Added by the advisor, 2026-12-11, after `mc-largen` was accepted.** Prediction 5 in its unrestricted form is refuted: at the qubit half fraction the planar one-copy minimum of a Haar support is zero while the flat state has cost at least 0.019953 ([mc-largen]{.node}, Statements 1–2). Its restriction to the regime where the Bell vector saves an order-one amount is undecided. Its symmetric part is where the question now stands: an irreducible group of local unitaries carries a channel saving to the product target without dilution, but fixed-count sets of Weyl unitaries lose the saving to inputs that are not stabiliser states ([mc-largen]{.node}, Statements 7–9 and its second review).

What is missing: Prediction 5 is untested (Section 6). Prediction 1 is tested only in its
finite-size form. The proof sketches in Section 3 are outlines, not proofs. Nothing here has been
reviewed.

**How to read the markers.**

- **prediction (heuristic)**: derived from large-N lore, not proved;
- **tested numerically (sizes, seeds, tolerance)**: a floating-point check, data in `runs/large-n/`;
- **refuted**: a test came out against it, with the numbers;
- **proved (where)**: only for statements proved in an accepted node, in a cited source read
  locally, or by an elementary argument written out here (marked "elementary, written here; not
  reviewed").

**Files.** Code in `src/large-n/` (`lab_planar.py`, `lab_clusters.py`, `page_house.py`,
`page_mixture.py`, `boson_corrections.py`, `bo_formation_fit.py`). Each script's header gives its
question and its exact command. Data in `runs/large-n/` (one JSON file per script). Tests:
`bin/light -- .venv/bin/python -B -m pytest -q test/large-n` (27 tests, about two seconds). Logs and
the fetch script are in `scratch/large-n/`.

## The picture in one paragraph {.unnumbered}

The many-copy problem has three large numbers: bosons per block `N` (the project's `ħ = 1/N`),
copies `n` (the length of the ladder), and the local dimension `d`. Each is a large-N limit of a
different kind. The bosons are a **vector** limit: one index, a single classical configuration
(a pure state), mean field exact; its finite-size correction is the Gaussian width of a Young
diagram, and we predict and confirm its exact coefficient (Prediction 6a). The local dimension is a
**matrix** (planar) limit: the set of reachable output spectra becomes a deterministic convex set,
and that is where Hastings' counterexample lives. The copies are neither: in the copy direction
the only coherent states that preserve the problem are products, so Yaffe's classical limit there
is mean field, which is exact for every fixed window of rungs and wrong for the cost. What the
high-energy lore does supply in the copy direction is the **replica picture**: the cost is decided
by a contest between a few saddles (in the laboratory, rung singlets against two-site bonds; for
boson blocks, a condensate against a gas with random phases), with first-order switches between
them and finite-size smoothing of order one bit per block. The predictions below are what that says
about `E_C` and about the Rényi laboratory of `mc-renyi`; the first is a new operational reading of
`E_C` (Page's curve for distillation from boson blocks), the others are calibrations.

## 1. Which large-N is which {#sec-which}

Every notion below is defined in a sentence, with its smallest example; the source read locally is
named once.

**Vector model.** Variables carry one index, `x = (x_1, …, x_N)`, and the symmetry rotates that
index (for `N = 2`, rotating the plane). The invariants are built from `x·x`. At large `N` the
invariant `x·x/N` stops fluctuating (a law of large numbers), so one can replace it by a number,
the *collective field*, and solve a one-variable problem (the *Hubbard–Stratonovich* trick:
introduce an auxiliary variable `σ` for `x·x/N` and integrate the `x` out; at large `N` the
`σ`-integral is dominated by one value). **Here:** `N` bosons in the modes of `V` (one boson = one
copy of the support, or of a block). The symmetry is `U(V)` acting on every boson alike; the
classical configurations are condensates `ψ^{⊗N}`, i.e. points of `CP(V)`; `ħ = 1/N`. Mean field is
exact: the Schur yield tends to `E_F` (accepted: `bo-formation`), with an explicit last-particle
rounding (`bo-lastparticle`). This is a vector limit in the sense of Yaffe's abstract (the full
paper could not be obtained; only `refs/yaffe-1982-classical-limits/abstract.txt` is local).

**Yaffe's classical limit.** A quantum theory has a classical limit when there is a group (the
*coherence group*) whose orbit of one state gives *coherent states* that become distinguishable as
`N` grows; the *classical phase space* is that orbit, and the *classical operators* are those whose
coherent-state expectation values determine them in the limit. Yaffe's abstract: "solving the
`N = ∞` theory requires minimizing the classical Hamiltonian". Smallest example: `N` spin-½'s in the
symmetric subspace; coherence group `SU(2)` acting on all spins; coherent states all spins
pointing along one direction; phase space the Bloch sphere; classical operators the averages
`(1/N)Σ σ_j`. **Here:** for bosons, coherence group `U(V)`, phase space `CP(V)`; the Schur yield
`(1/N) log₂ f^λ` is a classical operator (its condensate value is the entropy of entanglement).

**Matrix model and the planar limit.** Variables carry two indices, `X_{ij}`, and the symmetry acts
on both (`X ↦ U X U†`, or `U X W†` for a rectangular matrix). Invariants are traces of products,
`Tr (XX†)^p`, called *single-trace* observables. At large size the eigenvalue distribution of
`XX†` becomes deterministic (for a Gaussian rectangular matrix, the Marchenko–Pastur law), and
averages of products of normalised traces `tr = Tr/size` *factorise*:
`⟨tr A · tr B⟩ = ⟨tr A⟩⟨tr B⟩ + O(1/size²)`. Only
"planar" pairings of indices survive at leading order. The deterministic limit is the *master
field*. Smallest example: a random `2×2` matrix already shows the pairings; the clean statement is
at large size. **Here:** a block vector `Ψ ∈ V^{⊗n}` is a `d_A^n × d_B^n` matrix `M_Ψ` with
`σ_A = M M†`; the cost is the single-trace `−Tr σ_A log σ_A`. The large-size planar limit that
the literature controls is the *local dimension* direction: Belinschi–Collins–Nechita compute the
set of reachable output spectra of a random support exactly (`mc-fluct`, Statement 8, citing
`refs/belinschi-2010-random-subspaces-1008.3099` §5 and `refs/belinschi-2013-one-bit-1305.1567`
Thms. 2.4, 5.2, 6.3).

**Double scaling.** Two parameters are sent to their limits together, holding a combination fixed,
because the separate limits do not commute. In random matrices: size `N → ∞` and coupling
`g → g_c` with a renormalised string coupling `κ` fixed (`refs/difrancesco-1993-2d-gravity-random-matrices-hep-th-9306153`,
§1.4, Eqs. (1.15)–(1.16)). **Here:** bosons `N` and copies `n` with `γ = log₂N/n` fixed
(accepted: `bo-limits`, Statement 3, the crossover `min(S, γ/2)`; `sh-rates-2`, Statement 6).

**Large-N phase transitions.** At infinite `N` a free energy can have a kink or a jump that finite
`N` smooths out. Two kinds matter. (i) A continuous transition where the eigenvalue density of a
unitary matrix opens a gap (Gross–Witten; Wadia: "the thermodynamic computation, unlike the one for
finite N, shows a continuous phase transition", `refs/wadia-1979-n-infinity-phase-transition-1212.2906`,
abstract and line 119 of the text; Gross–Witten itself is behind a paywall and was not fetched).
(ii) A first-order transition forced by a **singlet constraint**: in a gauge theory on a compact
space, Gauss' law allows only states that are invariant under the gauge group `SU(N)` (*singlets*).
"The projection onto the singlet sector introduces effective interactions between the gluons";
the free theory has "precisely one phase transition … of first order … at the Hagedorn
temperature", "smoothed out" at finite `N`; with interactions, "a single first order transition
below the Hagedorn temperature, or … two continuous phase transitions"
(`refs/aharony-2003-hagedorn-deconfinement-hep-th-0310285`, §1, text lines 131–157;
`refs/sundborg-1999-hagedorn-hep-th-9908001`, abstract). The *Hagedorn temperature* is where the
number of singlet states, growing exponentially with energy, makes the partition function diverge:
the low-temperature phase stops existing there (it is that phase's *spinodal*). Smallest example
of a singlet: two spin-½'s in the singlet `(|01⟩ − |10⟩)/√2`, invariant under `U ⊗ U`.

**Replica trick and sums over permutations.** An integer moment of a reduced state is an
expectation on copies: `Tr σ_A^p = ⟨Ψ^{⊗p}| C_A |Ψ^{⊗p}⟩`, where `C_A` cyclically permutes the `p`
copies (*replicas*) of Alice's system. For `p = 2` this is the swap trick: `Tr σ² = ⟨Ψ⊗Ψ|F_{AA'}|Ψ⊗Ψ⟩`.
Averaging over random states turns each such moment into a sum over permutations of the replicas
(Schur's lemma: `∫ U^{⊗2}|0⟩⟨0|^{⊗2}U^{†⊗2} dU = (I + F)/(D² + D)`,
`refs/hayden-2016-random-tensor-networks-1601.01694`, Eq. (2.11)); for a network of random tensors
the sum becomes the partition function of a classical spin model whose spins are permutations, and
the entropy is the energy of the cheapest *domain wall* between two permutations (same source, §2,
Eqs. (2.5)–(2.13)). **Page's curve** is the simplest instance: a random pure state of a system of
dimension `mn` has average entanglement entropy `≈ ln m − m/(2n)` for `m ≤ n`
(`refs/page-1993-average-entropy-gr-qc-9305007`, abstract and Eq. (8)): the smaller of two
dimensions wins, and the switch is a kink at `m = n`, smoothed by `O(1)`. In the replica-wormhole
calculation the same answer is "the minimum over two saddles", `S(R) = min(log k, S_BH)`
(`refs/penington-2019-replica-wormholes-1911.11977`, Eq. (2.7); the purity is the sum of the two
saddles, Eq. (2.15)).

**The three large numbers of this project, sorted.**

| large number | type | what is exact in the limit | where proved |
|---|---|---|---|
| bosons per block `N` | vector | mean field (condensates); correction `((r−1)/2)·log₂N/N` (Prediction 6a) | `bo-formation`, `bo-lastparticle`; correction: this file, numerical |
| copies `n` | none of Yaffe's kinds; replica contests between few saddles | mean field for every fixed window of rungs; **not** for the cost | `mc-meanfield` Statements 1–3 |
| local dimension `d` (or `k`, `m`) | matrix (planar) | reachable output spectra; one-copy minimum; the Bell test | Belinschi–Collins–Nechita (via `mc-fluct` St. 8) |
| `N` and `n` together, `γ = log₂N/n` | double scaling | the pure crossover `min(S, γ/2)` | `bo-limits` St. 3 |

## 2. The dictionary {#sec-dictionary}

Each lead of the advisor is judged: true, true but empty, or false with the counterexample.

### 2.1 The block vector is a matrix {#sec-matrix}

**True as a rewriting.** `Ψ ↦ M_Ψ`, `σ_A = M M†`, the cost and every Rényi moment are
single-trace invariants of `U(A^n) × U(B^n)`. What the planar lore predicts:

- *A typical block vector* (uniformly random unit vector of `V^{⊗n}`): by the same concentration
  that gives Page's curve, Alice's state is close to the normalised partial trace of the projector,
  `(Tr_B P_V / r)^{⊗n}` when `r = dim V` exceeds `d_A`, so its cost is about
  `n·S(Tr_B P_V/r)`, the largest the support allows up to `O(1)`; when `r ≤ d_A`, about
  `n log₂ r − O(1)`. Typical vectors are expensive; optimal ones are atypical. (Heuristic; Page,
  Eq. (8), is the case `n = 1`, `V = A ⊗ B`.)
- *An optimal block vector.* Both known binding mechanisms produce the same shape, a **spike plus a
  flat bulk**: the laboratory's leg-pair vector `Ψ_T` has one Schmidt probability
  `λ* = (d−1)/(2d)` and `d² − 1` equal small ones (`mc-renyi` Statement 7(ii), proved); Hastings'
  Bell test on a random support and its conjugate has one probability `t + (1−t)/k²` and `k² − 1`
  equal ones (Collins–Nechita, via `mc-fluct` Statement 8). In both, the spike is carried by a
  direction invariant under a symmetry (a singlet) and the bulk by everything else. Prediction
  (heuristic): the optimal block vector of a binding state is, on each bonded pair of sites, a spike
  plus a flat bulk, and the block spectrum is the product of these over the pairs (a binomial
  spectrum). Tested at four copies in the laboratory (Section 4.2).
- *What it does not give.* Factorisation and the master field are statements about averages over
  random matrices. The constraint `M ∈ V^{⊗n}` breaks the two-sided unitary symmetry down to the
  local symmetry of `ρ`, and the quantity is a *minimum*, not an average. So the planar lore speaks
  about minimisers only through the shape above; it is not a source of theorems in the copy
  direction.

### 2.2 Why the copy direction is not of vector type {#sec-yaffe}

**True, and the answer to the question asked is "no larger coherence group exists".** In Yaffe's
terms (abstract only), the coherence group of the copy direction is the group of local
symmetries of `ρ` acting site by site, `G^n` (for the laboratory, `U(d)^n` acting by `U_j ⊗ U_j`
on rung `j`), times the permutations of sites. Its coherent states are products over sites. Every
fixed-order observable is classical for it (`mc-meanfield` Statements 1 and 3: de Finetti with a
rate); the block entropy is not (`mc-meanfield` Statement 2: two eight-rung states equal on every
three-rung marginal with total correlations four bits and zero).

- *Is there a coherence group for which the block entropy is classical?* The block entropy is
  invariant under the leg unitaries `U(A^n) × U(B^n)`, so on that group's orbits (the Schmidt
  spectra) it is a classical function. But that group does not preserve the support `V^{⊗n}` or
  the target `ρ^{⊗n}`; the largest group that does is `G^n ⋊ S_n`, whose coherent states are
  products. So the classical limit in the copy direction *is* mean field, and the classical
  minimisation gives `n·E_F`, which is wrong exactly when `b > 0`. The binding vectors are not
  coherent states of `G^n` but **invariant** states of a diagonal subgroup (in the laboratory,
  `Ψ_T` is invariant under `U ⊗ U ⊗ Ū ⊗ Ū` on two sites: a singlet across a pair).
- *Where a genuine classical limit does exist:* the local dimension. With `V ⊂ C^k ⊗ C^m` random of
  relative dimension `t` and `m → ∞`, the set of reachable spectra of Alice's state is a
  deterministic convex set `K_{k,t}` (Belinschi–Collins–Nechita, via `mc-fluct` St. 8); it plays
  the role of the classical phase space, and "minimising the classical Hamiltonian" over it is
  exactly their computation of the limiting minimum `S(x_*)`. On the house example nothing of
  this exists (the dimension is fixed at two).

### 2.3 Replicas with a singlet constraint {#sec-replica}

The lead: at integer `p`, `Tr σ_A^p = ⟨Ψ^{⊗p}| ⊗_j C_j |Ψ^{⊗p}⟩` is a product over sites; each
site's replica space `V^{⊗p}` splits by the symmetry types of the replica permutations (for `p = 2`:
symmetric and antisymmetric under exchanging the two copies of the rung); `Ψ^{⊗p}` is invariant
only under the global replica permutations; mean field is "every site replica-symmetric"; is
binding always a breaking of replica symmetry site by site under the global constraint?

**True, but it is a rewording of "the atoms are not products".** (Elementary, written here; not
reviewed.) The weight of site `j`'s replica type `μ` in `Ψ^{⊗p}` is `Tr[Π_μ τ_j^{⊗p}]`, where
`τ_j` is the rung-`j` reduced state of `Ψ` and `Π_μ` the projector on that type, because the
projector acts on site `j` only. Hence site `j` is replica-symmetric (all weight on the symmetric
type) exactly when `τ_j^{⊗p}` lies in the symmetric subspace, i.e. when `τ_j` is pure, i.e. when
`Ψ = ψ_j ⊗ (rest)`. So: **replica symmetry is broken at site `j` exactly when site `j` is entangled
with the rest of the ladder.** The global constraint (the product of the site types contains the
symmetric type) holds automatically for `Ψ^{⊗p}`. Strongest true statement:

- binding ⇒ replica symmetry broken at some site on a set of atoms of positive probability, at every
  integer `p ≥ 2` (`mc-ladder` Statement 3: a strict saving needs `∫T dμ > 0`, so some atoms are
  not products);
- not conversely: `mc-ladder` Statement 2, counterexample in its last step (Bob's leg in a random
  Bell basis): every atom entangles the sites, `b = 0`.

**Where the replica picture does have content: the energetics of the sectors.** In the laboratory
at `p = 2`, each site's four systems `A_j B_j A'_j B'_j` (rung and its replica) lie in
`Λ² ⊗ Λ² = 22 ⊕ 211 ⊕ 1111` (two rows of two; one row of two over two boxes; a column of four), and
the compressed swap of Alice's replicas takes the values `t = 1/2, 0, −1` there (Christandl–Schuch–Winter
Lemma 7, as used in `mc-renyi` Statement 8). Under exchange of the two replicas, `22` and `1111`
are even and `211` is odd. The product state puts every site in `22` (purity `2^{−n}`). Computed
for the binding vector (`runs/large-n/lab_clusters.json`, field `replica_sectors`): in
`Ψ_T ⊗ Ψ_T` the two sites carry **the same** sector with probability one, with the law
`dim(sector)/k²`; at `d = 3`: `(22,22)` with 2/3, `(211,211)` with 1/3; at `d = 4`: `5/9`, `5/12`,
and `(1111,1111)` with `1/36`; the purity recomputed from these weights equals the closed form.

**A correction to the lead.** The lead says that in `mc-renyi`'s relaxation at `p = 2`, `d ≥ 4`,
"a pair of replica-odd sites beats" mean field. The certified optimum at `d = 4`, `n = 2` puts mass
`1/51` on `(1111, 1111)` and `50/51` on `(22, 22)` (`mc-renyi` Statement 8, worked case). The sector
`1111` is replica-**even** (exchanging two pairs of letters is an even permutation of four). What
beats mean field in the relaxation is a pair of totally antisymmetric sites, each with Alice-swap
value `−1`, whose product is `+1`; replica-odd sites (`211`) have value `0` and never raise the
purity. In the binding vector `Ψ_T` itself, half the weight sits on pairs of replica-odd sites, and
that is what makes `Ψ_T` *worse* than the product at `p = 2`.

**The comparison with Hagedorn, made precise.** Write `Tr σ_A^p = Σ e^{−p K}` with `K = −ln σ_A`
the *entanglement Hamiltonian*: the order `p` is an inverse temperature. The two laboratory phases:

| | product of rung singlets | leg-pair vector `Ψ_T` on each pair |
|---|---|---|
| symmetry | `U(d)` broken to `U(2) × U(d−2)` at each site | a `U(d)` singlet across each pair |
| Alice's spectrum per pair | 4 equal values | one spike `λ*` and `d²−1` equal values |
| metastable for | every finite `p` (`mc-renyi` St. 9, proved) | `p > p_s(d)` (numerical) |

The bulk of `Ψ_T` contributes `(d² − 1)(2d(d−1))^{−p} ≈ d^{2−2p}2^{−p}` to `Tr σ^p`: at `d = ∞` it is
everything for `p < 1` and nothing for `p > 1`. So **in the planar limit the singlet phase has a
Hagedorn point at `p = 1`, the von Neumann order**: above it only the singlet spike counts
(`S_p(Ψ_T) → p/(p−1)`, of order one), at and below it the `d²` bulk counts (`S_1(Ψ_T) → 1 + log₂ d`).
The transition the laboratory sees at `p_T(d)` is not that point; it is a first-order switch between
the two phases, at a place that tends to `p = 2` as `d → ∞` (Prediction 2). The structure "two
spinodals around a first-order line" is shared with the interacting gauge theories of Aharony et
al.; nothing more specific transfers.

What this picture predicts that had not been computed: (i) the transition stays first order in the
planar limit (the two costs `2` and `p/(p−1)` cross at `p = 2` with slopes `0` and `−1`); (ii)
pairs, not larger clusters, win (singlets of more sites carry a larger bulk; the qutrit
three-site singlet costs 4 bits on 3 sites at every order, `runs/large-n/lab_clusters.json`, field
`baryon_qutrit`); (iii) the regularised value is the pair value (Prediction 3); (iv) as `p → 1`
the binding vector's cost grows like `log₂ d`, so the von Neumann binding vanishes with a margin
that grows with `d` (Prediction 4).

### 2.4 Page's curve and the double scaling {#sec-page}

**An exact identity first** (elementary, written here; not reviewed). On a correlated support
(`supp ρ ⊆ span{|i⟩|i⟩}`; the house support span{00, 11} is one) Bob's state of an `N`-boson block
`Γ` is its dephasing `ΔΓ` in the word basis, and the distillation rate of the block is
`C(Γ) = S(ΔΓ) − S(Γ)` (`sh-rates-2` Statement 7). Write `T(X) = Σ_i S(X_i) − S(X)` for the total
correlation among the `N` particles. Dephasing acts particle by particle, so `(ΔΓ)_i = Δ(Γ_i)`, and
subtracting `Σ_i [S(ΔΓ_i) − S(Γ_i)] = N·C(ρ^{⊗n}) = nN·d(ρ)` gives
$$
C(\Gamma)\;=\;nN\,d(\rho)\;+\;\big[\,T(\Gamma)-T(\Delta\Gamma)\,\big],\qquad d(\rho)=S(\rho_B)-S(\rho).
$$
The bracket is the correlation among the bosons that dephasing destroys; it is non-negative by data
processing, which is `sh-rates-2` Statement 6(v) on this support.

**Two saddles.** (a) The *gas*: condensates of `Σ_i √w_i e^{iθ_i} e_i` with independent random
phases over the eigenvectors of `ρ^{⊗n}` (`sh-rates-2` Statement 6(vi)). Its block is the
`N`-particle state of a dilute ideal Bose gas: `S(Γ) ≈ N S(ρ^{⊗n}) − log₂ N!` (the Gibbs factor),
so `T(Γ) ≈ log₂ N!`, while `T(ΔΓ) ≈ 0`. Excess `≈ log₂ N! ≈ γ nN`. (b) The *condensate*: mixtures of
`ψ^{⊗N}` over a formation-optimal ensemble of `ρ^{⊗n}`; excess `≈ nN(E_C − d)` (on the house
example `E_C = E_F = F(|x|)`, which is also the *coherence cost* of the logical qubit:
Winter–Yang, `refs/winter-2015-coherence-resource-theory-1506.07975`, Theorems 6, 8, 9: distillable
coherence is the relative entropy of coherence, the coherence cost is the coherence of formation,
both additive). The dictionary with Penington–Shenker–Stanford–Yang, Eq. (2.7),
`S(R) = min(log k, S_BH)`: the "radiation dimension" `k` is the number `N!` of orderings of the
bosons (the information dephasing destroys in the gas), and `S_BH` is `nN(E_C − d)`.

**Prediction 1** then reads `excess/(nN) → min(γ, E_C − d)`. Interpolating sources (decompose
`ρ = Σ p_k ρ_k` into mixed states, give each use a label, put random phases on some labels and
formation ensembles on others) do not beat it: the `log₂ N!` is paid once per block, and convexity
of `d` and `E_F ≥ d` give `≥ min(E_F, d + γ)` for every such hybrid (elementary, written in
Section 3, item 1). Mixing two whole blocks gains at most one bit per block
(`C(λΓ_1 + (1−λ)Γ_2) ≥ λC(Γ_1) + (1−λ)C(Γ_2) − h_2(λ)`, from concavity of `S` and the mixing bound
`S(Σλ_iX_i) ≤ Σλ_iS(X_i) + H(λ)`), which is the finite-size smoothing of the kink, as for Page.

### 2.5 The planar limit in the local dimension {#sec-planar}

What is **proved** in the literature (all via `mc-fluct` Statement 8 and
`mc-meanfield` Statements 4–5, read there): for a uniformly random support `V_m ⊂ C^k ⊗ C^m` of
dimension `≈ t k m`, as `m → ∞`, the one-copy minimum output entropy tends to `S(x_*)` (BCN
Thms. 2.4, 5.2); the Bell vector of `V_m ⊗ V̄_m` has limiting output `γ = (t + (1−t)/k², (1−t)/k², …)`;
the saving `2S(x_*) − S(γ)` is positive from `k = 183` (BCN Thm. 6.3) and tends to `h_2(t)` as
`k → ∞`. Montanaro, Thm. 3 (`refs/montanaro-2011-weak-multiplicativity-1112.5271`): for random
channels the largest output eigenvalue on `n` uses decays exponentially in `n` with high
probability ("weak multiplicativity"), i.e. the regularised minimum output min-entropy is positive.

What the planar lore **predicts** (Prediction 5): (a) the Bell vector is the two-copy minimiser on
`V ⊗ V̄` as `m → ∞` (planar pairings: the only invariant contraction of a copy with a conjugate
copy is the Bell pairing); (b) on `(V ⊗ V̄)^{⊗n}` products of Bell pairs are optimal ("mean field of
conjugate pairs is exact"), the same structure as Prediction 3 in the laboratory, where `Ψ_T` *is*
the Bell vector of `V ⊗ V̄` (`mc-renyi` St. 7: `Ψ_T = k^{−1/2}Σ e_i ⊗ ē_i`); (c) for the flat state
on a random support the roof tends to the minimum, `E_F(P_V/dim V) → S(x_*)`.

**What converts a channel saving into binding without loss.** If the support has a compact group
of local unitaries acting irreducibly on it, the roof of its flat state *is* the minimum output
entropy, on every number of copies, conjugates included (`mc-renyi` Statement 3(ii)–(iii), proved).
Then the flagged state `ω` of `mc-meanfield` Statement 4 has
`b(ω) ≥ (2 S_min(Φ) − S_min(Φ ⊗ Φ̄))/4 ≥ (2S_min(Φ) − S(\text{Bell output}))/4`, with no loss of the
`1/d²` kind that Statement 5 there suffers. So **an irreducibly covariant channel with an
order-one Bell saving gives an order-one binding energy, by results already accepted.** The
laboratory is such a channel (`U(d)` on `Λ²`), and its Bell saving is positive only for Rényi
orders above `p_T(d)`; at the von Neumann order the singlet bulk (`d² − 1` values) outweighs the
spike (Section 2.3). A design principle follows (heuristic): an irreducibly covariant support whose
one-copy minimisers themselves have a bulk of rank comparable to `√(d² − 1)` is the place to look.
Brannan–Collins construct supports from free orthogonal quantum groups that behave like random ones
(`refs/brannan-2016-highly-entangled-quantum-groups-1612.09598`, abstract and Remark 7, where they
say they cannot yet prove the bound needed for a non-additive example); their symmetry is a quantum
group, not a group of local unitaries, so the symmetry lemma does not apply to them as stated.

### 2.6 Corrections {#sec-corrections}

- *Bosons.* Stirling on the hook formula gives `log₂ f^λ = N·H(λ/N) − ((r−1)/2) log₂ N + O(1)` for a
  Young diagram with `r` rows of distinct lengths `≈ N s_i` (elementary, written here); the
  Schur–Weyl law of `λ/N` concentrates at the Schmidt probabilities with Gaussian width `N^{−1/2}`
  (Keyl–Werner, `refs/keyl-2001-spectrum-quant-ph-0102027`, large deviations), so the linear term
  averages to `O(1/N)`. Hence **Prediction 6a**: `E_F − L_N^S = c·log₂N/N + O(1/N)` with
  `c = (r−1)/2` for distinct Schmidt probabilities, and `c = (r−1)(r+2)/4` when they are all equal
  (then the differences `λ_i − λ_j` are only `√N`). Confirmed exactly for pure states
  (Section 4.3). The accepted rates (`bo-formation`, `mc-bosons`: `O(log N/√N)`) are upper bounds
  that are loose by `√N` at pure states.
- *Copies.* When binding is carried by finite clusters, `F_n − n·E_C` is bounded and periodic
  (period two in the laboratory, if pairs are exact: `F_n − nE_C = (n mod 2)·b_2`); when `b = 0`,
  `F_n = n E_F` exactly. A logarithmic term `(#\text{zero modes}/2)·log n` is what mean-field lore
  gives for *free energies at positive temperature* with a continuous broken symmetry; `F_n` is a
  zero-temperature quantity (an infimum), so no such term is predicted. Heuristic.
- *Double scaling.* Near the kink of Prediction 1, an `O(1)`-bit smoothing per block (Section 2.4),
  i.e. `O(1/(nN))` per use per particle, as in Page's `m/(2n)`.

## 3. Predictions, in order of value × chance {#sec-predictions}

Each item: statement and formula; argument (heuristic); test and outcome (details in Section 4);
what a proof needs; difficulty.

### 1. Page's curve for distillation from boson blocks (about `E_C`)

**Statement.** On a correlated support, with `N(n)` bosons per block of `n` uses and
`log₂N(n)/n → γ`, the infimum over blocks of the distillation rate per use per boson satisfies
$$
\lim_{n\to\infty}\frac{q_{N(n)}(\rho^{\otimes n})}{n}\;=\;\min\big(E_C(\rho),\ d(\rho)+\gamma\big).
$$
Equivalently the excess `T(Γ) − T(ΔΓ)` per use per boson tends to `min(γ, E_C − d)`, and
`E_C − d` is the critical exponent left open by `sh-rates-2`, Statement 6(vii). **On the house
example** (`ρ = (I + xX + zZ)/2` on span{00, 11}): `min(F(|x|), h_2((1+z)/2) − h_2((1+r)/2) + γ)`,
`r = √(x² + z²)`; at `x = 1/2`, `z = 0` the kink is at `γ* = F(1/2) − (1 − h_2(1/4))`
(value in `runs/large-n/page_house.json`, field `critical_exponent_prediction`).

**Argument (heuristic).** Section 2.4: two saddles, gas and condensate; the replica lore (Page;
PSSY Eq. (2.7)) says the answer is the smaller, with no third saddle at leading order. A family
of interpolating sources does no better (elementary, written here): decompose `ρ = Σ_k p_k ρ_k`,
give use `j` a label `k_j`, and on the uses whose label lies in a set `R` use random phases (on the
eigenvectors of `⊗_{j∈R} ρ_{k_j}`), on the others formation ensembles. The gas term pays
`log₂ N!` once per block and saves at most `N·Σ_{j∈R} S(ρ_{k_j})`, so per use per boson the rate is
`Σ_R p_k S(Δρ_k) + Σ_{R^c} p_k E_F(ρ_k) − max(0, Σ_R p_k S(ρ_k) − γ) + o(1)`. If the saving is
active this is `Σ_R p_k d(ρ_k) + Σ_{R^c} p_k E_F(ρ_k) + γ ≥ d(ρ) + γ` (convexity of `d`, and
`E_F ≥ d`); if not, it is `≥ Σ_k p_k E_F(ρ_k) ≥ E_F(ρ)`. The gas formula `log₂ N!` holds while the
bosons are dilute, `γ < S(ρ)`. The kink lies inside that range, because
`E_C − d ≤ S(ρ_B) − d = S(ρ)` (a pure decomposition's average Bob entropy is at most `S(ρ_B)`).

**Test.** Exact convex optimisation on the house example at `x = 1/2`, `z = 0`, sizes `n ≤ 5`,
`N ≤ 64` (Section 4.1). *Outcome:* the finite-size form (two saddles plus an order-one remainder
per block) is consistent with the data; the limit itself is out of reach of exact computation.

**What a proof needs.** The upper bound is proved (`sh-rates-2` Statement 6(vi) and formation).
The lower bound needs: every bosonic block `Γ` with one-particle state `ρ^{⊗n}` has
`T(Γ) − T(ΔΓ) ≥ nN·min(γ, E_C − d) − o(nN)`. Two ingredients look necessary: (i) a *Gibbs-factor
lemma*: a state on `Sym^N(C^D)` whose particles have entropy `S` each has `T(Γ) ≥ min(log₂ N!, N S − log₂ dim Sym^N) − o`;
(ii) a *survival lemma*: correlation surviving dephasing, `T(ΔΓ)`, is paid for at rate one in
`T(Γ)` beyond the formation price. On the house example everything is coherence theory
(incoherent basis = words), where both single-letter formulas are known (Winter–Yang).
**Difficulty:** high for general correlated supports; moderate on the house example, where the
problem is "least relative entropy of coherence of a bosonic state with prescribed one-body
density" and permutation symmetry plus types may make it a large-deviation calculation.

### 2. The laboratory in the planar limit (about the laboratory)

**Statement.** `m_2(p, d) → min(2, p/(p−1))` as `d → ∞`, for every `p > 1`; the threshold
`p_T(d) = 2 + 2/(d ln 2) + O(d^{−2})`; in the planar limit binding holds exactly for `p > 2`, with
`b_2 → (p − 2)/(2(p − 1))`. At `p = 2` the two candidates are degenerate to leading order (purity of
`Ψ_T` is `(1/4)(1 − 2(d−2)/(d(d−1)))`, closed form, `runs/large-n/lab_planar.json`), and the `1/d`
term favours the product. **On the house example:** nothing (two dimensions; `b = 0`, `mc-ladder`
St. 9).

**Argument.** The two-candidate identity `m_2 = min(2, S_p(Ψ_T))` (numerical for `d ≤ 8`,
`mc-renyi` St. 10) and the closed form of `S_p(Ψ_T)`; at large `d` the bulk of `Ψ_T` decouples for
`p > 1`. The expansion of `p_T` is a calculation on the closed form (Section 4.4). **Known
analogue:** the threshold `p = 2` is the same arithmetic as Hayden–Winter, Theorem II.3
(`refs/hayden-2008-renyi-counterexamples-0807.4753`, §II): for random unitary channels with nearly
flat outputs, the Bell input's spike beats the product of two flat outputs exactly when
`2 − 2/p > 1`, i.e. `p > 2`. Here the one-copy outputs are flat of rank two and the spike tends to
`1/2`: `p/(p−1) < 2` is the same inequality. Generic random channels (their §III) violate for
every `p > 1`, because their one-copy minimum grows with the dimension while the laboratory's stays
at one bit.

**Test.** The expansion against the exact root for `d` up to `65536` (Section 4.4): `(p_T − 2)·d`
tends to `2/ln 2`. This checks the calculation, not the two-candidate identity, which is
tested only for `d ≤ 8` (`mc-renyi`).

**What a proof needs.** The two-candidate identity at large `d`: an upper bound on
`Tr σ_A^p` over `V ⊗ V` for integer `p`, where the replica sectors of Section 2.3 give a
finite-dimensional programme whose size does not grow with `d` (the corrected Christandl–Schuch–Winter
programme is the `p = 2` case). **Difficulty:** moderate at integer `p` (the `p = 4` qutrit proof of
`mc-renyi` St. 8(iv) is a model); hard for real `p`.

### 3. Mean field of pairs is exact in the laboratory

**Statement.** `F_n^{(p)}(α_d) = m_n(p, d) = ⌊n/2⌋·min(2, S_p(Ψ_T)) + (n mod 2)`, so the regularised
binding equals the two-copy binding, `b^{(p)}(α_d) = b_2^{(p)}(α_d)`, and `b_n = (2⌊n/2⌋/n)·b_2`.
**On the house example:** `F_n = n E_F` (`mc-ladder` St. 9); pairs and singles cost the same.

**Argument.** Section 2.3: singlets across more than two sites carry larger bulks; planar
pairings. Grudka et al. §III report pairing at `p = ∞` for even numbers of copies (as quoted in
`mc-renyi`).

**Known.** Half of it is proved: `m_{2k} ≤ k·m_2` and `m_3 ≤ m_2 + 1`, so `b^{(p)} ≥ b_2^{(p)}`
(`mc-renyi`, "Three copies"). Two unrefereed manuscripts of X. Wang (external claims in `mc-renyi`,
not verified) would give the equality at `p ≤ 2` for every `d` (purity bound `2^{−n}`) and at
`p = ∞`, `d = 3`, odd `n` (`ν_∞(Φ^{⊗(2m+1)}) = 3^{−m}/2`, i.e. `m_{2m+1} = m·log₂3 + 1`, exactly the
pair value). The open part is `2 < p < ∞`, and `p = ∞` at `d ≥ 4`.

**Test.** `n = 3` (existing, `mc-renyi` Table 5: equals `m_2 + 1` at `d = 3, 4, 5`); `n = 4`, new:
`d = 3` (orders `1, 2, 4, 5, 6, ∞`) and `d = 4` (orders `1, 2, 3, 3.5, 4, 6, ∞`), structured,
perturbed and Gaussian starts, and the full three-dimensional family of four-site singlets
(Section 4.2). *Outcome:* at all thirteen `(d, p)` the best found equals `2·min(2, S_p(Ψ_T))` to
`2e−12` or better, and no larger singlet does better. Consistent; not a proof.

**What a proof needs.** At `p = ∞`: the largest overlap of `P_V^{⊗n}` with a product across the
leg cut, for every `n` (an `n`-copy version of `mc-renyi` St. 6; the Cauchy–Schwarz argument there
pairs naturally). At finite integer `p`: the replica-sector programme of Prediction 2 on `n`
sites, with symmetry reduction to type counts. **Difficulty:** moderate at `p = ∞`, hard otherwise.

### 4. `E_C(α_d) = 1` for every `d` (about `E_C`)

**Statement.** The antisymmetric Werner state costs exactly one ebit for every `d ≥ 3`; no
binding for the von Neumann cost. **On the house example:** the house analogue is `b = 0`, proved.

**Argument.** Predictions 2 and 3 with monotonicity in `p` (`mc-renyi` St. 1): the pair binds only
above `p_T(d) > 2`, the singlet bulk makes `S_1(Ψ_T) ≈ 1 + log₂ d`, and pairs are exact.

**Test.** `n = 4` at `p = 1, 2` for `d = 3, 4` (Section 4.2): the best found is 4 bits, the rung
singlets, and the paired vector is a critical point of higher cost that flows to them when
perturbed. `n ≤ 3` in `mc-renyi`. Consistent.

**Known.** For `d = 3` proved (Yura; Matsumoto–Yura, as cited in `mc-renyi` St. 8(iii)). For
general `d` a known open problem (Christandl–Schuch–Winter prove only lower bounds); an unrefereed
December 2026 manuscript of X. Wang claims the purity bound `2^{−n}` for all `d`, which would settle
it (`mc-renyi`, external claim, not verified). **Difficulty:** whatever Wang's claim is worth; the
planar argument adds only the reason it should be true.

### 5. Planar random supports and covariant ones (about `E_C`)

**Statement.** As `m → ∞` for a uniformly random support `V ⊂ C^k ⊗ C^m` of relative dimension
`t`: (a) the Bell vector minimises the output entropy on `V ⊗ V̄`; (b) products of Bell pairs
minimise on `(V ⊗ V̄)^{⊗n}`; (c) `E_F(P_V/dim V) → S(x_*)`. Consequence, if (a)–(c) hold with a
symmetry turning roofs into minima: `b(ω) = (2S(x_*) − S(γ))/4` per site for the flagged state,
of order a quarter bit at large `k`. **On the house example:** nothing (fixed dimension).

**Argument.** Planar pairings; the laboratory as the covariant version where (a) and (b) are
Predictions 2, 3; roofs = minima under irreducible symmetry (`mc-renyi` St. 3, proved).

**Test.** Not run in this session (Section 6). The cheapest test is (a) at `k = 3`, `m ≤ 12`:
minimise the output entropy over `V ⊗ V̄` from many starts and compare with the Bell vector.

**What a proof needs.** (a) is a statement about minimisers of a random problem at large size:
a free-probability computation of the full reachable set for `Φ ⊗ Φ̄` (BCN do it for `Φ`, Thm. 5.2).
**Difficulty:** hard; the more promising route to an order-one binding is the covariant one of
Section 2.5 (find an irreducibly covariant support with an order-one von Neumann Bell saving).

### 6. Finite-size corrections

**(a) Bosons.** `E_F − L_N^S = c·log₂N/N + O(1/N)`, `c = (r−1)/2` (distinct Schmidt
probabilities) or `(r−1)(r+2)/4` (all equal). **Tested** exactly for pure states (Section 4.3):
**confirmed.** For mixed states the same order is predicted with `r` the Schmidt rank of the
optimal atoms; one data point quoted in `bo-formation` agrees (Section 4.3). **On the house
example:** the optimal atoms are the chord ends, of Schmidt probabilities `(1 ± √(1 − x²))/2`, so
`c = 1/2` for `0 < |x| < 1`, `c = 1` at the Bell state `|x| = 1`, and the gap is zero at `x = 0`
(separable). **Known:** the order `Θ_ρ(log N/N)` for every entangled `ρ` is derived, unreviewed,
in `explore/measures-on-cpn-2/report.tex`, Eq. `(schur-rate)`, with the coefficient left open; the
coefficient is what is new here. **What a proof needs:** for pure states, a second-order Stirling
estimate of the hook formula averaged over the Schur–Weyl law (routine; the flat case needs the
`√N`-scale gaps between rows); for mixed states, a lower bound with the same constant.
**Difficulty:** low (pure), moderate (mixed).

**(b) Copies.** `F_n − n E_C` bounded, period two in the laboratory. **Test:** Section 4.2
(`n = 2, 3, 4`). **Difficulty:** as Prediction 3.

## 4. Tests {#sec-tests}

### 4.1 Page's curve on the house example {#sec-test-page}

**Question.** On the house example at `x = 1/2`, `z = 0` (`E_C = F(1/2)`, `d = 1 − h_2(1/4)`, kink
at `E_C − d`; values in `runs/large-n/page_house.json`), what is the least distillation rate
`q_N(ρ^{⊗n})` over all bosonic blocks? And how does it compare with the two saddles: the
**condensate** (mixtures of `ψ^{⊗N}` over the products of the two chord ends) and the **gas** (the
random-phase source of `sh-rates-2` St. 6(vi))? Scripts `src/large-n/page_house.py` (alternating
minimisation; the inner step is a maximum-entropy problem solved through its dual; stops when the
relative change is below `1e−10`; the one-particle constraint residual is at most `6e−9` on every
row) and `src/large-n/page_mixture.py` (best mixture `λΓ_cond + (1 − λ)Γ_gas`, bounded scalar
search). Data: `runs/large-n/page_house.json`, `runs/large-n/page_mixture.json`. Every reported
optimum is the coherence of an explicit feasible block, so it is an upper bound on `q_N` to the
residual. Columns 4–6 are bits per use per boson. Columns 7–8 are bits per block. Column 9 is the
optimum's excess over `nN·d` divided by the smaller source's excess.

| `n` | `N` | Fock dim. | optimum | condensate | gas | min source − opt. | best mixture − opt. | opt. excess / source excess |
|---|---|---|---|---|---|---|---|---|
| 1 | 2 | 3 | 0.271327 | 0.294565 | 0.324241 | 0.0465 | 0.0104 | 0.780 |
| 1 | 3 | 4 | 0.305061 | 0.334898 | 0.399280 | 0.0895 | 0.0293 | 0.796 |
| 1 | 4 | 5 | 0.321681 | 0.346804 | 0.447687 | 0.1005 | 0.0445 | 0.841 |
| 1 | 6 | 7 | 0.336644 | 0.353377 | 0.507496 | 0.1004 | 0.0665 | 0.898 |
| 1 | 8 | 9 | 0.342823 | 0.354373 | 0.543500 | 0.0924 | 0.0762 | 0.930 |
| 1 | 12 | 13 | 0.347660 | 0.354572 | 0.585084 | 0.0829 | 0.0798 | 0.958 |
| 1 | 16 | 17 | 0.349578 | 0.354579 | 0.608436 | 0.0800 | 0.0795 | 0.970 |
| 1 | 24 | 25 | 0.351308 | 0.354579 | 0.633805 | 0.0785 | 0.0785 | 0.980 |
| 1 | 32 | 33 | 0.352142 | 0.354579 | 0.647364 | 0.0780 | 0.0780 | 0.985 |
| 1 | 64 | 65 | 0.353373 | 0.354579 | 0.669085 | 0.0772 | 0.0772 | 0.993 |
| 2 | 2 | 10 | 0.269368 | 0.294565 | 0.321020 | 0.1008 | 0.0177 | 0.762 |
| 2 | 3 | 20 | 0.303780 | 0.334898 | 0.401286 | 0.1867 | 0.0727 | 0.787 |
| 2 | 4 | 35 | 0.320848 | 0.346804 | 0.455966 | 0.2076 | 0.1271 | 0.836 |
| 2 | 5 | 56 | 0.330390 | 0.351703 | 0.495974 | 0.2131 | 0.1650 | 0.869 |
| 2 | 6 | 84 | 0.336201 | 0.353377 | 0.526707 | 0.2061 | 0.1825 | 0.896 |
| 2 | 8 | 165 | 0.342534 | 0.354373 | 0.571143 | 0.1894 | 0.1849 | 0.929 |
| 2 | 10 | 286 | 0.345688 | 0.354541 | 0.601955 | 0.1771 | 0.1764 | 0.947 |
| 2 | 12 | 455 | 0.347493 | 0.354572 | 0.624695 | 0.1699 | 0.1698 | 0.957 |
| 3 | 2 | 36 | 0.267098 | 0.294565 | 0.305910 | 0.1648 | 0.0389 | 0.740 |
| 3 | 3 | 120 | 0.302316 | 0.334898 | 0.382013 | 0.2932 | 0.1680 | 0.777 |
| 3 | 4 | 330 | 0.319923 | 0.346804 | 0.436548 | 0.3226 | 0.2698 | 0.830 |
| 4 | 2 | 136 | 0.264419 | 0.294565 | 0.290630 | 0.2097 | 0.0547 | 0.743 |
| 5 | 2 | 528 | 0.261197 | 0.294565 | 0.277331 | 0.1613 | 0.0601 | 0.818 |
| 3 | 5 | 792 | 0.329751 | 0.351703 | 0.478027 | 0.3293 | 0.3130 | 0.865 |

**Tested numerically (sizes as listed; `(n, N) = (2, 16)` and `(4, 3)` were started and stopped
for time).** What
the data say:

1. **An order-one remainder per block, never growing with `N`.** The optimum lies below both
   saddles by at most `0.33` bits per block, against blocks of up to `nN = 64` uses. At fixed `n` the
   remainder first rises, then falls and settles: at `n = 1` it is `0.0772` at `N = 64`, so
   `q_N(ρ) = E_C − 0.077/N + …` per use. The ratio in the last column tends to one as `N` grows at
   fixed `n` (0.993 at `n = 1`, `N = 64`).
2. **The switch between saddles is visible at two bosons.** At `N = 2` the condensate is cheaper
   for `n ≤ 3` and the gas for `n ≥ 4`. The optimum's excess over `nN·d` is `0.165, 0.323, 0.470,
   0.606, 0.725` bits for `n = 1, …, 5`; the gas's excess approaches `log₂ 2! = 1` from below
   (`0.886` at `n = 5`, field `excess_random_phase` of `page_mixture.json`; two bosons in the same
   eigenvector reduce it). At two bosons the double-scaling parameter is `γ = 1/(2n)`, so this is
   the finite-size shadow of the kink, not the kink.
3. **Near the switch, mixing the two saddles accounts for most of the gap.** At `N = 2` the best
   mixture is within `0.01`–`0.06` bits per block of the optimum, for every `n ≤ 5`. Far from the
   switch (large `N` at fixed `n`) mixing does not help (`λ → 1`), and the remainder is a correction
   to the condensate itself.

**What this does and does not test.** It supports the finite-size form "two saddles, plus an
order-one remainder per block". It does not test the limit, which needs `n` large at `log₂N/n`
fixed near `E_C − d ≈ 0.17`. That means `N ≈ 2^{0.17 n}`, out of reach of exact computation. No
refutation: nothing in the data is below `nN·d`, and nothing beats the smaller saddle by more than
one bit per block.

### 4.2 Pairs or larger clusters in the laboratory {#sec-test-pairs}

**Question.** Is the least Rényi cost on four copies of the antisymmetric support twice the
two-copy candidate, `m_4(p, d) = 2·min(2, S_p(Ψ_T))`? Script `src/large-n/lab_clusters.py`
(seed 20261211; command and question in its header); data `runs/large-n/lab_clusters.json`, field
`four_copies`. The minimiser is `mc-renyi`'s (`src/mc-renyi/search.py`, imported unchanged), run from
fourteen structured starts (rung singlets; the two pairings `Ψ_T ⊗ Ψ_T`; one pair plus two
singlets; three vectors from the family below; each also perturbed) and from Gaussian starts
(ten at `d = 3`, four at `d = 4`). **Tested numerically:**

| `d` | `p` | best found on four copies | `2·min(2, S_p(Ψ_T))` | best − pair witness |
|---|---|---|---|---|
| 3 | 1 | 4.0000000000 | 4 | −5.0e−13 |
| 3 | 2 | 4.0000000000 | 4 | −4.4e−16 |
| 3 | 4 | 4.0000000000 | 4 | −4.4e−16 |
| 3 | 5 | 3.9567926241 | 3.9567926241 | −8.9e−16 |
| 3 | 6 | 3.8027839955 | 3.8027839955 | −8.9e−16 |
| 3 | ∞ | 3.1699250014 | 3.1699250014 | −1.8e−15 |
| 4 | 1 | 4.0000000000 | 4 | −1.6e−12 |
| 4 | 2 | 4.0000000000 | 4 | −8.9e−16 |
| 4 | 3 | 4.0000000000 | 4 | −8.9e−16 |
| 4 | 3.5 | 3.9542159992 | 3.9542159992 | −1.3e−15 |
| 4 | 4 | 3.7712369461 | 3.7712369461 | −2.2e−15 |
| 4 | 6 | 3.3960737104 | 3.3960737104 | −3.1e−15 |
| 4 | ∞ | 2.8300749986 | 2.8300749986 | −8.9e−16 |

No start went below the pair witness (the negative differences are rounding). The orders straddle
the thresholds `p_T(3) = 4.78` and `p_T(4) = 3.40` (`runs/large-n/lab_planar.json`): below them the
rung singlets win, above them the paired vector, and nothing else appears. At `p = 1` and `p = 2` the
paired vector is a critical point of higher cost (5.837 and 5.170 at `d = 3`), and its perturbation
flows to the singlets. The Gaussian starts are weak at `d = 4` (at `p = 3.5` all four stopped at
4.0); the structured starts carry the evidence there.

**Larger singlets.** (i) The three-dimensional family of four-site vectors invariant under
`U ⊗ U ⊗ Ū ⊗ Ū` (it contains both pairings and their superpositions with the totally
antisymmetric contraction), minimised over its complex coefficients (field `invariant_family`): its
best equals the pair value at `(d, p) = (3, 5), (3, ∞), (4, 4), (4, ∞)`, and at `p = 2` it is
`5.17 > 4` (the family does not contain the singlets). (ii) The qutrit three-site singlet (the
`ε`-contraction, field `baryon_qutrit`): Alice's spectrum is flat, `1/16` on sixteen states, so it
costs 4 bits on three sites at every order, more than the three rung singlets (3 bits). Pairs, not
larger clusters, at these sizes.

**The replica sectors of `Ψ_T ⊗ Ψ_T`** (field `replica_sectors`; two sites, two replicas):

| `d` | `(22,22)` | `(211,211)` | `(1111,1111)` | off-diagonal | purity from sectors | closed form |
|---|---|---|---|---|---|---|
| 3 | 0.666667 | 0.333333 | 0 | ≤ 1e−32 | 0.16666666666666677 | 0.16666666666666669 |
| 4 | 0.555556 | 0.416667 | 0.027778 | ≤ 1e−32 | 0.16666666666666674 | 0.16666666666666669 |
| 5 | 0.5 | 0.45 | 0.05 | ≤ 1e−32 | 0.17499999999999988 | 0.175 |
| 6 | 0.466667 | 0.466667 | 0.066667 | ≤ 1e−32 | 0.18333333333333307 | 0.18333333333333335 |

The two sites always carry the same sector, with probability `dim(sector)/k²` (`k = dim V`); the
tests check this and the resolution of the identity (`test/large-n`).

### 4.3 The boson correction {#sec-test-bosons}

**Question.** For a pure state with Schmidt probabilities `s` (rank `r`), is
`N(S − L_N) = c log₂N + O(1)` with the predicted `c`? Script `src/large-n/boson_corrections.py`
(mpmath, 40 digits; exact Schur–Weyl law from the hook formula and the bialternant; no sampling);
data `runs/large-n/boson_corrections.json`. **Tested numerically; confirmed:** the local slope of
`N(S − L_N)` against `log₂N` between `N/2` and `N`:

| `s` | predicted `c` | slope at `N = 16` | at `N = 256` | at `N = 2048` |
|---|---|---|---|---|
| (0.8, 0.2) | 1/2 | 0.679 | 0.509 | 0.5011 |
| (1/2, 1/2) | 1 | 0.990 | 0.9990 | 0.99988 |
| (0.6, 0.3, 0.1) | 1 | 1.956 | 1.073 | — |
| (1/3, 1/3, 1/3) | 5/2 | 2.582 | 2.4991 | — |

At `(0.8, 0.2)` the deviation halves with each doubling of `N` (an `O(1/N)` correction to the
slope). The qutrit with unequal probabilities approaches slowly, because its smallest gap,
`0.3 − 0.1`, makes the crossover from the flat regime late.

**Comparison with an accepted node.** `nodes/bo-formation.tex` (remark after the rate statement,
lines 332–334) quotes `gap·N/log₂N` of `1.14` at `N = 128` and `1.09` at `N = 2048` for the Bell
condensate. The flat-qubit values here give `1.1379` and `1.0876`
(`runs/large-n/bo_formation_fit.json`, from `src/large-n/bo_formation_fit.py`): the same numbers,
and the drift is the `O(1)` term, `k/log₂N`, on top of `c = 1`. For the mixed state `ρ_{4/5}`
the node quotes `0.81` at `N = 128` and `0.74` at `N = 512`. Solving `c + k/log₂N` through
these two values gives `c = 0.495` (`0.455` to `0.535` across the rounding of the quoted digits),
against the prediction `1/2` for atoms of Schmidt rank two with unequal probabilities. That is
one data point for mixed states, not a test.

### 4.4 The planar threshold {#sec-test-planar}

**Question.** Where does the paired vector's cost `S_p(Ψ_T)` cross 2, and how does the crossing
`p_T(d)` behave as `d` grows? Script `src/large-n/lab_planar.py` (mpmath, 50 digits, bisection);
data `runs/large-n/lab_planar.json`. **Tested numerically** (it is a calculation on a closed form):

| `d` | `p_T(d)` | `(p_T − 2)·d` | `(p_T − 2 − 2/(d ln 2))·d²` | purity of `Ψ_T` | `b_2` at `p = ∞` |
|---|---|---|---|---|---|
| 3 | 4.782311 | 8.346934 | 16.384631 | 0.166667 | 0.207519 |
| 4 | 3.397945 | 5.591781 | 10.825563 | 0.166667 | 0.292481 |
| 8 | 2.469705 | 3.757637 | 6.977978 | 0.196429 | 0.403677 |
| 64 | 2.046235 | 2.959038 | 4.713458 | 0.242312 | 0.488640 |
| 1024 | 2.002822 | 2.889513 | 4.221570 | 0.249512 | 0.499295 |
| 65536 | 2.000044 | 2.885454 | 4.164196 | 0.249992 | 0.499989 |

`2/ln 2 = 2.885390`. So `p_T(d) = 2 + 2/(d ln 2) + c_2/d² + …` with `c_2 ≈ 4.16` (numerical). The
binding at `p = ∞`, `b_2 = 1 − (1/2)log₂(2d/(d−1))`, tends to `1/2`, which is
`(p − 2)/(2(p − 1))` at `p = ∞`. The purity of `Ψ_T` equals the closed form
`(1/4)(1 − 2(d−2)/(d(d−1)))` at every `d` in the file. **Derivation of the leading term**
(elementary, written here): `S_p(Ψ_T) = (1−p)^{−1} log₂[λ*^p + (d²−1)μ^p]` with
`λ* = 1/2 − 1/(2d)` and `μ ≈ 1/(2d²)`; for `p` near 2 the bulk term is `O(d^{−2})`, so
`S_p ≈ (p/(p−1))(1 + 1/(d ln 2))`, and `S_p = 2` gives `p − 2 ≈ 2/(d ln 2)`.

## 5. What is known {#sec-known}

From sources read locally (folders in `refs/`), with the item they bear on.

- **Page's curve** (`page-1993-…`, abstract and Eqs. (8), (10)): for a random pure state on `m × n`,
  `m ≤ n`, the average entropy is conjectured to be `Σ_{k=n+1}^{mn} 1/k − (m−1)/(2n)` (abstract), and is
  `≈ ln m − m/(2n)` for `1 ≪ m ≤ n` (Eq. (8), from Lubkin). The smaller
  side wins, with an order-one smoothing. Prediction 1 is this shape, transplanted.
- **Replica wormholes** (`penington-2019-…`, Eq. (2.7)): `S(R) = min(log k, S_BH)`. Eq. (2.15):
  the purity is a sum over two contributions, and the larger one dominates. This is the source of
  "the answer is the minimum over saddles" in Prediction 1.
- **Random tensor networks** (`hayden-2016-…`, §2, Eqs. (2.5)–(2.13)): Haar averages of replica
  moments become sums over permutations (Eq. (2.11) at two replicas); the entropy is a domain-wall
  energy. This is the replica dictionary of Section 2.3. Their averages are over random states;
  the cost here is a minimum, which is why the dictionary is a heuristic and not a theorem.
- **Singlet constraint and Hagedorn** (`aharony-2003-…`, §1; `sundborg-1999-…`, abstract): Gauss'
  law restricts a gauge theory on a sphere to singlets. The free theory has one first-order
  transition at the Hagedorn temperature, smoothed at finite `N`. With interactions there is
  either one first-order transition below it or two continuous ones. The laboratory's analogue
  (Section 2.3) has the first-order shape; nothing finer transfers.
- **Large-`N` transitions in unitary matrix models** (`wadia-1979-…`, abstract and line 119): a
  continuous transition, absent at finite `N`, where the eigenvalue density opens a gap.
  Gross–Witten was not obtained. The order "third" is not stated in the Wadia text read, so it is
  not claimed here.
- **Double scaling** (`difrancesco-1993-…`, §1.4, Eqs. (1.15)–(1.16)): `N → ∞` and `g → g_c` with
  `κ^{−1} = N(g − g_c)^{(2−γ_str)/2}` fixed. The project's double scaling is `bo-limits` Statement 3
  (accepted) and `sh-rates-2` Statement 6.
- **Rényi counterexamples** (`hayden-2008-renyi-counterexamples-0807.4753`, abstract, §II,
  Theorem II.3): non-additivity of the minimum output Rényi entropy for every `p > 1`, and for
  random unitary channels exactly for `p > 2`. Prediction 2 places the laboratory's planar threshold
  at the second of these, for the same reason (Section 3, item 2).
- **Coherence theory** (`winter-2015-…`): Theorem 6, the distillable coherence equals the relative
  entropy of coherence; Theorem 8, the coherence cost equals the coherence of formation; Theorem 9,
  both are additive. On the house example these are `d(ρ)` and `F(|x|)`, the two ends of
  Prediction 1. This is the reason the house example is the right test bed: both one-shot-free
  formulas are single-letter.
- **Planar random supports**: Belinschi–Collins–Nechita and Collins–Nechita, as read in
  `mc-fluct` Statement 8 (limit `S(x_*)`, the Bell output `γ`, a positive saving from `k = 183`,
  saving → `h_2(t)`); Montanaro (`montanaro-2011-…`, Theorem 3), weak multiplicativity of the
  largest output eigenvalue for random channels; Brannan–Collins (`brannan-2016-…`, Remark 7),
  quantum-group subspaces with random-like entanglement, no non-additivity proved.
- **The antisymmetric laboratory**: `mc-renyi` (accepted, with its own sources), Christandl–Schuch–Winter
  (lower bounds), Yura and Matsumoto–Yura (`d = 3`: `E_C = 1`), Grudka et al. (`p = ∞`, pairing at
  even `n`), and an unrefereed 2026 manuscript of X. Wang claiming the purity bound `2^{−n}` for all
  `d`. These are all as cited in `mc-renyi`; I did not re-read them.
- **Boson corrections**: Keyl–Werner (large deviations of the spectrum estimator, read through
  `mc-renyi` and `explore/measures-on-cpn-2`). The survey `explore/measures-on-cpn-2/report.tex`,
  Eq. `(schur-rate)`, derives `E_F − L_N^S = Θ_ρ(log N/N)` for entangled `ρ` (unreviewed, leading
  coefficient undetermined). `nodes/bo-formation.tex` (remark) observes `log N/N` numerically.
  **What Prediction 6a adds** is the leading coefficient for pure states, `(r−1)/2` or
  `(r−1)(r+2)/4`.
- **Not read, so not used**: Yaffe's full paper (only the abstract is local), Gross–Witten,
  't Hooft, second-order entanglement concentration (Kumagai–Hayashi), and the PSSY sections after
  §2.

## 6. Unresolved / failed {#sec-unresolved}

- **Prediction 1 is not tested where it bites.** The kink needs `n` large with `log₂N/n` fixed. Exact
  optimisation reaches `n ≤ 5` and `N ≤ 64`, where the formation condensate's coherence per boson is
  still far from `E_C`. What the data can test there is the finite-size form, "two saddles and an
  order-one remainder" (Section 4.1). The asymptotic claim remains a heuristic.
- **Prediction 5 (planar random supports) was not tested.** It needs a Bell-versus-search
  comparison on `V ⊗ V̄` at `k = 3` and moderate `m`; I ran out of time.
- **The Hagedorn analogy stays qualitative.** In gauge theory the order of the transition is
  computed from a saddle of an effective action for the Polyakov loop. I found no such effective
  action for the laboratory; the replica-sector programme of `mc-renyi` Statement 8 is the closest
  analogue and gives only bounds.
- **"Is there a coherence group making the block entropy classical?"** The answer given (Section
  2.2) is that no group preserving `ρ^{⊗n}` does more than products. This is an argument about the
  natural groups, not a theorem about all groups.
- **Mixed states in Prediction 6a.** The coefficient `(r−1)/2` with `r` the Schmidt rank of the
  optimal atoms is a guess. The one data point (Section 4.3) agrees, but the inputs carry only two
  digits.
- **Failures in the runs (fixed, recorded for honesty).** The first boson run returned −∞ because
  mpmath's determinant flagged tiny exact determinants as singular; it was replaced by a Leibniz
  determinant. The first Page grid stored the one-body operators densely, and `(n, N) = (6, 2)`
  would have needed about 140 GB; it was stopped before it ran out of memory. The solver now stores
  them sparse, writes after every size, and refuses Fock dimensions above 1200. The values agree
  with the dense version on five sizes to six digits.

## References fetched {.unnumbered}

New folders under `refs/` (each with `paper.pdf`, `paper.txt` from `pdftotext -layout`, and
`abstract.txt`), fetched 2026-12-11 by `scratch/large-n/fetch.sh`:

- `refs/page-1993-average-entropy-gr-qc-9305007/`: D. N. Page, "Average entropy of a subsystem", PRL 71, 1291 (1993). Used: abstract, Eq. (8).
- `refs/sundborg-1999-hagedorn-hep-th-9908001/`: B. Sundborg, "The Hagedorn transition, deconfinement and N=4 SYM theory". Used: abstract.
- `refs/aharony-2003-hagedorn-deconfinement-hep-th-0310285/`: O. Aharony, J. Marsano, S. Minwalla, K. Papadodimas, M. Van Raamsdonk, "The Hagedorn/deconfinement phase transition in weakly coupled large N gauge theories". Used: §1 (text lines 131–157).
- `refs/wadia-1979-n-infinity-phase-transition-1212.2906/`: S. R. Wadia, "A study of U(N) lattice gauge theory in 2-dimensions" (1979 preprint, posted 2012). Used: abstract, line 119.
- `refs/hayden-2016-random-tensor-networks-1601.01694/`: P. Hayden, S. Nezami, X.-L. Qi, N. Thomas, M. Walter, Z. Yang, "Holographic duality from random tensor networks". Used: §2, Eqs. (2.5)–(2.13).
- `refs/penington-2019-replica-wormholes-1911.11977/`: G. Penington, S. Shenker, D. Stanford, Z. Yang, "Replica wormholes and the black hole interior". Used: Eqs. (2.7), (2.15).
- `refs/brannan-2016-highly-entangled-quantum-groups-1612.09598/`: M. Brannan, B. Collins, "Highly entangled, non-random subspaces of tensor products from quantum groups". Used: abstract, Remark 7.
- `refs/montanaro-2011-weak-multiplicativity-1112.5271/`: A. Montanaro, "Weak multiplicativity for random quantum channels". Used: abstract, Theorem 3.
- `refs/difrancesco-1993-2d-gravity-random-matrices-hep-th-9306153/`: P. Di Francesco, P. Ginsparg, J. Zinn-Justin, "2D gravity and random matrices". Used: §1.4, Eqs. (1.15)–(1.16).

Already local and used: `refs/winter-2015-coherence-resource-theory-1506.07975/` (Theorems 6, 8, 9),
`refs/keyl-2001-spectrum-quant-ph-0102027/` (large deviations for the spectrum estimator),
`refs/belinschi-*`, `refs/collins-*` (through `mc-fluct` St. 8), `refs/yaffe-1982-classical-limits/`
(abstract only; the paper is not available). Not obtained: Gross–Witten (Phys. Rev. D 21, 446,
1980, behind a paywall), 't Hooft's planar paper (Nucl. Phys. B 72, 461, 1974), Yaffe's full text.
