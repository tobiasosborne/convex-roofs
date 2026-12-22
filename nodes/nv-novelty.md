# What is already known: prior work for the accepted nodes

Research node *nv-novelty* · wave 3 · draft · brought into line with `explore/prior-art/LEDGER.md` on 2026-12-13 (part D of `waves/introduction-01.md`)

## Statement

For each of the fifteen accepted nodes: the closest prior result, read in its local copy under `refs/`, cited by theorem or equation number, and what the node adds over it, or the plain statement that it adds nothing. Where a node's own prior-work remark is wrong or incomplete, the correction is stated. The two debts of the wave-2 report come first (continuity bounds for roofs; Koashi–Winter and Devetak–Winter), then the main line (`rf-duality` → `fd-fock` → `bo-lift` → `bo-lastparticle` → `bo-formation`), then the other nodes.

The prior-art survey of 2026-12-13 (`explore/prior-art/`, six readers and the advisor's ledger) found sources that this node missed. They are collected in the section *Update from the prior-art survey* below, and the rows and corrections they change are amended in place. The ceiling for every claim of this node is section 6 of the ledger: no priority for any single piece; what was not found is not found in a partial search.

How each claim was checked:

- **[Read]**: the author of this node read the decisive passage in the local `paper.txt` and checked it against the PDF where the text extraction was garbled.
- **[Reader]**: a Sonnet reader located the passage. It is used only for side remarks and was not re-read.
- **[Derived]**: a short computation made here, given in full.

"Not found" always means "not found in the sources listed under *Search* below and in the prior-art survey". Both searches were partial (the survey's readers report rate-limited arXiv and Semantic Scholar queries), so absence is weak evidence. Older text of this node that says "new" is to be read in this sense only.

## Summary

::: {.compact-table}

| Node | Closest prior result (local copy) | What was not found in these sources |
|---|---|---|
| `rf-continuity` | Synak-Radtke–Horodecki 2006, Prop. 4, Eq. (66): $\sqrt{\|\rho-\sigma\|_1}\,\log d$ modulus for the roof of a general asymptotically continuous $f$, by Nielsen's 2000 mechanism (Eqs. (11)–(18)) | Explicit dimension-free constant $\osc f+\operatorname{Lip}f$ in the Bures distance, with no remainder; sharp qubit example |
| `sh-reference` | Koashi–Winter Thm. 1, Eqs. (2)–(3), with the $n$-copy identity in their proof after Eq. (5); Devetak–Winter Eq. (24) | Nothing for Eq. (1) or for $E_C$. Statement 1 is Vollbrecht–Werner Eq. (41) plus a count. Not found: the sector-first penalty and the $n\ge3$ obstruction |
| `rf-duality` | Audenaert–Braunstein 2004, Eqs. (3)–(6) and Prop. 1 (the dual for a general $f$, with the contact condition), then EBA Eq. (23) and GRW Eqs. (5)–(8); Holevo–Shirokov 2026, Thm. 1, Lemma 8, Prop. 3 (attained on the support, width bound, ambient failure, all for $E_F$); measures with barycentre $\rho$: Halvorson 2004, Shirokov 2008 Eq. (10) and Prop. 3; $r^2$ atoms: Uhlmann 1998 Lemma 1 | Attainment on the support with the width bound, for every continuous cost; a cost that needs all $r^2$ rays. Known: the dual, the contact condition, the $r^2$ count, the ambient failure (H–S Prop. 3) |
| `fd-fock` | Aschieri–Ruba–Solovej (thesis ch. 4), Props. 4–5 and 11, Cor. 12 | The particle–antiparticle reading and elementary proofs only |
| `bo-lift` | TMG Eq. (10) (level 1); van Cleemput–Gühne–Rico 2026, Eq. (17), Result 1, App. C (level 1); variance cost: Tóth–Pitrik 2026, SM4, Eqs. (S62)–(S63), (S74), (S77) (level 3, one cost); two-mode dimer: Benavides-Riveros et al. 2020, App. B 2, Eqs. (B9)–(B11) (level 2, one model); the functional: B-R et al. Eqs. (4), (A11), Liebert–Schilling 2021 Eq. (5) (level 1 for the roof); classical: Cotar–Friesecke–Pass Thms. 1.2 and 2.6 (level 3); monotone eigenvalue chain without a marginal: Audenaert 2004 Thm. 1 | The reading for a general polynomial cost; the monotone chain for the exact bosonic level $L_N^{\rm pol}$ (vCGR and TP have it for their own programmes); exactness criterion (Gram certificate) at the unique witness; gap bound |
| `bo-lastparticle` | Lewin–Nam–Rougerie Thms. 2.1–2.2, Chiribella Thm. 3, NOP Thm. 2 (all with shifted mean); classical with exact mean: CFP Prop. 3.2 (from Diaconis–Freedman Thm. 13) | A quantum de Finetti law with mean exactly $\Gamma^{(1)}$, with rates and no $\lambda_{\min}$. An exact-mean repair without a rate is vCGR Eq. (21) |
| `bo-formation` | For the architecture: van Cleemput–Gühne–Rico 2026, Eq. (22), Result 5, Eq. (F4) (a polynomial under the entropy, a $k$-copy Bose-symmetric programme with first marginal $\rho$, converging to $E_F$); for the Schur yield: Matsumoto–Hayashi Lemma 1, Matsumoto 2007 Thms. 5 and 9 | The Schur–Weyl yield as a bosonic energy at fixed one-pair density and the convergence of its levels to $E_F$ |
| `fd-ensembles` | Halvorson Thms. 1–2 (from Tomita), with all measures of barycentre $\rho$ (his §II, Eq. (2) and the sentence after it); Shirokov 2008 Eq. (10); Nielsen Thm. 2; Wootters 2018 | Explicit event formula for Borel laws, $J_\mu$, inverse ray map (node accurate) |
| `bo-gap` | Even case: Benavides-Riveros et al. 2020, Eq. (B10) at half filling; identity: Wang–Mølmer 2002, Eq. (10) | The odd case $-1/N$; uniqueness of minimisers |
| `bo-freebose` | Carusotto–Castin Eqs. (24)–(26); Gottlieb Prop. 3 | Density on output rays; whole-state $1/N$ bound (node accurate) |
| `sy-count` | Olshanski 2013 Cor. 3.2 and Thm. 3.3 ($K=1$, Eq. (1)); Cantarella–Shonkwiler Prop. 18; Nielsen Thm. 3 | Repeated and padded spectra, Gram classes, elementary proof; the rest is known |
| `bo-twobody` | Jeronimo–Wu–Xu Prop. 3.5, Thm. 3.1; variance cost at fixed marginal: Tóth–Pitrik 2026, Eqs. (S61), (S74); classical: CFP Prop. 3.2, Eqs. (3.4)–(3.6) | The fixed-density bound for every quadratic cost; the constant $t(K_2)$, attained at even $N$ |
| `bo-schur` | Matsumoto–Hayashi Eqs. (1)–(3), Lemma 1 | Mean-yield deficit bound; operator superadditivity (elementary) |
| `rf-ratio` | Yu 2013 Eqs. (1), (4), (8) and the text after (12) | General denominator $C$, all optimal laws, contact set (node accurate; no further search) |
| `rf-flat` | Uhlmann 2000 Thm. 1, Cor. 4, Eqs. (32)–(33): value, flatness and composition for every conjugation | Closed-form witness $K_c$, full contact set, every optimal law |

:::

Two draft nodes are added here because the survey found prior art for them:

::: {.compact-table}

| Node | Closest prior result (local copy) | What was not found in these sources |
|---|---|---|
| `rf-fisher` | Statement 2(b): Tóth–Pitrik 2022, Observation 1, Eq. (64), and again Tóth–Pitrik 2026, Eq. (3) with Eq. (2) (the same minimum over separable and over symmetric separable two-particle states; the symmetric form already in Tóth–Petz 2013, Eq. (67)); the strict drop of Statement 2(d) at $s=1/2$: Tóth–Pitrik 2022, Example 5, Eqs. (113)–(116); Statement 3(b): Tóth–Pitrik, Eq. (6), Eqs. (S74), (S77) (two-sided bound and monotone chain for the same cost, over all $N$-particle states with the marginal) | The split of Statement 1; the minimisers of Statement 2(c); the bosonic constant $t/(N-1)$, which is the better one only for some rank-deficient $\rho$, and strictness in 3(b)–(c); in Statement 4, the attainment by a two-boson state and the closed form |
| `fd-fock` | unchanged (Aschieri–Ruba–Solovej, see below) | The two-species Fock space of all degrees was not found by reader B (level 0) |

:::

## Update from the prior-art survey (2026-12-13)

Each item below was read by the author of this update in the local copy named, at the place given. Items marked [Reader] rest on one reader of `explore/prior-art/` and were not read again. Levels are those of `explore/prior-art/BRIEF.md`: 1 formally present but not stated, 2 stated, 3 stated and used.

1. **Tóth–Pitrik 2026** (`refs/toth-2026-qfi-separable-energy-minima-2605.03022`, arXiv v3). The cost is the variance $\mathrm{Var}_P(h)$, whose roof is $F_Q/4$.
   - Abstract: "We develop a general method to bound the minimum energy of spin Hamiltonians over separable states with fixed single-particle reduced density matrices."
   - Eq. (3), in the proof of their Eq. (2) (Theorem 1): the largest $\langle h\otimes h\rangle$ over separable two-particle states with both marginals $\varrho$ equals the largest over symmetric separable ones, and equals $\langle h^2\rangle_\varrho-F_Q/4$. Since $\Tr(K_h\omega)=\langle h^2\rangle_\varrho-\langle h\otimes h\rangle_\omega$ for such $\omega$, this is `rf-fisher`, Statement 2(b).
   - Supplement SM4, Eqs. (S62)–(S63): $F_Q^{(N)}=4[\langle h^2\rangle_\varrho-C_N(\varrho)]$, with $C_N$ the largest mean pair correlation over $D_N(\varrho)$, which "contains all $N$-particle states with the prescribed" marginal (SM3, the text after Eq. (S48)). The text after Eq. (S72): "$\omega_N$ minimizes the energy among states with the same single-particle marginal $\varrho$". Eq. (S74): the error is at most $F_Q/N\le[\lambda_{\max}(h)-\lambda_{\min}(h)]^2/N$; Eq. (S75): the limit is $F_Q$; Eq. (S77): the sequence is monotone in $N$.
   - In this repository's words: for the variance cost, for the ferromagnetic sign and for one-particle states that arise from ground states of their fully connected model, the least energy of $N$ particles at fixed one-particle state tends to the roof, with an error of order $1/N$ and monotonically. Level 3 for this one cost. The minimum there is over all $N$-particle states with the marginal, a larger set than the bosonic states of `bo-lift`; reader F reports that v1 says the optimiser "lies in the symmetric (bosonic) subspace" [Reader]. There is no general cost, no density functional, no $E_F$ and no $E_C$.
   - It is prior art for the variance case of `bo-lift` (the limit), `bo-twobody` (a $1/N$ bound at fixed marginal, with a different constant) and `rf-fisher` (Statements 2(b) and 3(b)).
   - [Derived here, not reviewed; a lead for the reviewer of `rf-fisher`.] The argument of Eqs. (S67)–(S73) uses only that the $N$-particle state is permutation invariant with marginal $\varrho$, provided it is applied not to their ground state but to a permutation-invariant maximiser of the mean pair correlation over $D_N(\varrho)$ (a maximiser exists, and symmetrising a state changes neither the objective nor the marginal; step supplied by the second citation check, `reviews/introduction-01-citations-2.md`, N3). Since bosonic states are among them, it gives $L_N^{\rm pol}(\mathrm{Var}(A);\rho)\ge(1-\tfrac1N)F_Q/4$, with constant $F_Q/(4N)$ in place of `rf-fisher`'s $t/(N-1)$. Neither constant is smaller in every case ($t=0<F_Q/4$ for a pure $\rho$ with $A_V=0$). Nothing in `rf-fisher` changes.
2. **van Cleemput–Gühne–Rico 2026** (`refs/vancleemput-2026-schur-weyl-entanglement-measures-2610.37785`).
   - Eq. (17): the lower bound $\min\Tr(O_P\Omega_k)$ over states $\Omega_k$ on the $k$-copy symmetric subspace with first marginal $\rho$ and positive partial transposes. Result 1: it converges to the roof of a polynomial $P$ of the entanglement spectrum, by the de Finetti theorem for Bose-symmetric states. Appendix C: it is nondecreasing in $k$.
   - Eq. (22), Result 5 and Eq. (F4): with the best polynomial under a continuous spectral function $F$, the bounds converge to its roof, $E_F$ included.
   - Eq. (21): an exact-barycentre repair $\ket{\varphi_j}=\rho^{1/2}\sigma^{-1/2}\sqrt{p_j}\ket{\psi_j}$ of an approximate decomposition, valid when $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$, with no rate.
   - App. D, around Eq. (D1): the symmetric subspace with occupation-number bases and bosonic creation operators, as bookkeeping.
   - Level 1 for the density-functional reading (ledger: none of the words "ground state", "energy", "Hamiltonian", "density functional", "mean field" occurs). It is the architecture of the lower bounds of `bo-lift`, `bo-formation` and the `al-*` nodes. It is prior art for the monotone chain of `bo-lift` in its own programme, and a loose instance of the exact mean of `bo-lastparticle`.
3. **Schilling 2018** (`refs/schilling-2018-pure-ensemble-functional-1812.09291`; J. Chem. Phys. 149, 231102 (2018)), Eq. (7), $F_e\equiv\operatorname{conv}(F_p)$: "the ensemble functional follows instead as the lower convex envelop of the pure functional". **Liebert, Castillo, Labbé and Schilling** (`refs/liebert-2021-excited-states-rdmft-2106.03918`; J. Chem. Theory Comput. 18, 124–140 (2022), from Crossref), Theorem 9 (credited to Schilling), Eq. (32): the same. The difference from `bo-lift`: this is the hull of a function of the one-particle matrix, at fixed $N$, over pure $N$-particle states. The roof is a hull over pure one-particle states of the condensate energy. The two agree only as $N\to\infty$. Neither paper says "roof" [Reader B, nine papers of that group].
4. **Audenaert 2004** (`refs/audenaert-2004-quantum-global-optimisation-quant-ph-0402076`; "There, and Back Again: Quantum Theory and Global Optimisation", Proc. MTNS 2004, arXiv:quant-ph/0402076), Theorem 1: $\lambda_{\max}(P_{q+n}(A\otimes I^{\otimes n}))$ is non-increasing in $n$ and tends to $\max_\rho\Tr(A\rho^{\otimes q})$, by the quantum de Finetti theorem. This is the monotone eigenvalue chain of an $N$-boson matrix converging to a mean-field value, for the relaxations, with no marginal fixed. `bo-lift`'s chain is the same device with the one-particle density fixed.
5. **Audenaert–Braunstein 2004** (`refs/audenaert-2003-strong-superadditivity-quant-ph-0303045`; Commun. Math. Phys. 246, 443–452 (2004)), Eqs. (3)–(6): for a general $f$, $\hat f(\rho)=\sup\{\Tr\rho X:\Tr\Psi X\le f(\Psi)\ \forall\psi\}$ and its conjugate form; Prop. 1(a)(ii): every member of an optimal ensemble is a contact point of an optimal $X$. This is the witness dual of `rf-duality`, three years before EBA and GRW, with the necessity half of the contact criterion. Its Eq. (5) writes "max" over $X$, the global attainment that Holevo–Shirokov refute at rank-deficient states.
6. **Measures with fixed barycentre.** Halvorson 2004 (`refs/halvorson-2003-remote-preparation-ensembles-quant-ph-0310001`; J. Math. Phys. 45, 4920–4931 (2004)), §II, Eq. (2) and the sentence after it: "we consider all measures with barycenter ρ, and not just those with finite support". Shirokov 2008 (`refs/shirokov-2008-space-of-quantum-states-0804.1515`; Izv. Math. 74, 849–882 (2010)), §2.3, Eq. (10): the roof as the infimum "over all probability measures µ supported by pure states with the barycenter ρ"; Prop. 3: it is attained. Level 3 for S1. These are prior art for the measure picture of `fd-ensembles` and `rf-duality`.
7. **Borsoni 2025** (`refs/borsoni-2025-metric-convex-extensions-ot-2512.01722`, arXiv v5), Definition 1.2, Eq. (1.4): the convex roof of a function on the extreme points as an infimum over measures with given barycentre, and a correspondence between convex roofs and Kantorovich optimal transport (abstract). Whether it states the dual was not checked here.
8. **Uhlmann 1998** (`refs/uhlmann-1997-optimal-decompositions-quant-ph-9704017`; Open Syst. Inf. Dyn. 5, 209–228 (1998)), Lemma 1: an optimal decomposition with at least $\operatorname{rank}\omega$ and at most $(\operatorname{rank}\omega)^2$ pure states, for his roof of a concave function, by Carathéodory; the text before it says that his Lemmas 1–3 hold for every unital subalgebra. This is the $r^2$ count of `rf-duality` [reader A also gives Uhlmann's Appendix, Lemma A-1, for the graph hull; not read here].
9. **Cotar–Friesecke–Pass** (`refs/cotar-2013-infinite-body-ot-1307.6540`; Calc. Var. Partial Differ. Equ. 54, 717–742 (2015)). Abstract: the $N$-body problem at fixed one-body marginal "is well approximated by the infinite-body problem"; Thm. 1.2; Thm. 2.6; Prop. 3.2, Eq. (3.2). Unchanged from the main lines below; the ledger grades it level 3 for the classical version of the whole limit.

**What this changes.** Read against the ledger's section 6:

- `bo-lift`: the roof as the limit of the energy at fixed one-particle density is in print for one cost (Tóth–Pitrik), one model (Benavides-Riveros et al.) and the classical case (Cotar–Friesecke–Pass); the fixed-marginal symmetric programme and its monotonicity are in Tóth–Moroder–Gühne and van Cleemput–Gühne–Rico. What was not found is the reading stated for a general cost, the monotone chain for the exact bosonic level, the exactness criterion and the gap bound.
- `bo-formation`: the lower-bound architecture for $E_F$ (a polynomial under the entropy, a fixed-marginal symmetric hierarchy converging to $E_F$) is van Cleemput–Gühne–Rico's. What was not found is the Schur–Weyl yield as a bosonic energy at fixed one-pair density, and its levels' convergence to $E_F$.
- `rf-duality`: the dual and the necessity of the contact condition are Audenaert–Braunstein's; the $r^2$ count is Uhlmann 1998's. What was not found is attainment on the support with the width bound for a general continuous cost, and a cost that needs all $r^2$ rays.
- `rf-fisher`, `bo-twobody`: see item 1.
- `bo-lastparticle`: exact barycentre by a repair is in van Cleemput–Gühne–Rico, Eq. (21), without a rate; the claim narrows to a law with exact mean and explicit rates.
- The many-copy nodes (`mc-*`, `bo-limits`) still have no rows here. The leads are reader D's (`explore/prior-art/manycopy.md`), unverified; their remarks belong to part C of the wave.

## Update of wave 8 (2026-12-22)

Statements here were read in the local copies named. Nothing in this section has been reviewed.

1. **Jeronimo, Wu and Xu 2026** (`refs/jeronimo-2026-argmax-definetti-2608.02590`, arXiv v1), for `bo-lastparticle`, `bo-lastparticle-sharp`, `bo-twobody` and `fd-field`.
   - Theorem 4.1, Eq. (4.1) (announced as Theorem 1.3): for $3\le k\le N$ and $r\ge2$ the state of $k$ out of $N$ bosons is within $4k\sqrt{r-1}/N$, in half the trace norm, of a mixture of condensates. In the trace norm the constant is $8k\sqrt{r-1}/N$. The mean of the mixture is not prescribed.
   - Its power of the rank is better than that of `bo-lastparticle-sharp`, and its constant is smaller from $r=7$ on. So order $1/N$ for every $k$ is not ours. What remains is the exact mean, for which no earlier bound with $k\ge3$ was found.
   - Lemma 3.3 and Proposition 3.5, Eq. (3.17), are the case $k=2$ as an energy: a gap of order $1/(N-1)$ with the worst case over all states. The density is not prescribed.
   - Both nodes carry this credit already. The row of `bo-lastparticle` in the summary table and its section below are to be read with it.
2. **Sekatski et al. 2021** (`refs/sekatski-2020-diqkd-generalized-chsh-2009.01784`), the source missing in wave 3. Eq. (44) and Appendix B.1: the von Neumann entropy is Lipschitz in the angle between two states, with a constant that depends on the dimension. So the question under "Unresolved" has the answer yes, and
   `rf-continuity` applies to $E_F$. Sharper forms are in print: the maximal variance of the surprisal in Reeb and Wolf (arXiv:1304.0036), Theorem 8, and conditional entropies in Tan and Tan (arXiv:2610.25299), Corollary 2.
3. **Entanglement cost.** Five preprints of 15 to 17 December 2026 show that the cost of a state of $n$ pairs is at least $n$ times that of its average one-pair state (Wyderka et al., arXiv:2612.27106, Corollary 4; Mazzola, Renner and Sutter, arXiv:2612.25104, Corollary 3.5; Schmitt, arXiv:2612.24962; Parentin and Ganardi,
   arXiv:2612.27193; Lami et al., arXiv:2612.29274, Theorem 1). Mazzola, Renner and Sutter, Proposition 3.2, also has the contrast with permutation-symmetric states, for which the limit is $E_F$. Any node that speaks of $E_F$ as a limit of energies of many pairs should cite them; `bo-formation` is the first.
   Zhen and Wang (arXiv:2612.35180), Corollary 4, state $E_C=E_F$ for every state of rank two, and Adesso and Fang (arXiv:2612.26557) for every state of a qubit and a qudit. Their proofs were not checked here.
4. **Upper end for bosons.** Tóth and Pitrik (arXiv:2605.03022), Theorem 2 with proof in SM4: the argument bounds the mean of $h\otimes h$ over unequal pairs of any permutation-invariant state of density $\varrho$ by $\langle h^2\rangle_\varrho-\frac{N-1}{N}F_Q/4$. They state it for ground states of one model.
5. **The nodes `bk-*`** have their prior work in `explore/prior-art/wave-08.md`, one section per item, with quotations and searches.

## Corrections to the nodes' own prior-work remarks

These are the findings that change what a node may claim. They are ordered by weight.

1. **`rf-duality`: the ambient counterexample is not first.**
   - Holevo–Shirokov (arXiv:2608.27363, 27 Aug 2026), Prop. 3, Eq. (13), shows that $E_F$ has no global supporting affine functional at the rank-two two-qubit state $\tfrac12\ket{\Phi^+}\bra{\Phi^+}+\tfrac12\ket{01}\bra{01}$. For the natural cost, this refutes the global minorant assumed in Uhlmann's Eq. (35).
   - Their Theorem 1 proves that a supporting functional exists exactly when a one-sided trace-norm Lipschitz bound holds.
   - Their Lemma 8 is the node's witness-width argument for $E_F$.

   The node should cite all three, and present its own example as the shortest instance.
2. **`bo-lift`: the level is the bosonic RDMFT functional.**
   - $L_N^{\rm pol}$ is the ensemble universal functional of bosonic reduced-density-matrix functional theory for the interaction $H_N$ (Benavides-Riveros–Wolff–Marques–Schilling 2020, Eq. (4); Liebert–Schilling 2021, Eq. (5)).
   - Its field dual is that theory's Legendre–Fenchel relation (Eq. (A11)).
   - Benavides-Riveros et al., App. B.2, Eqs. (B9)–(B11), reach the large-$N$ limit for the two-mode dimer: "Due to the convexity of the ensemble functional this implies that F_N in the limit of large N is independent of γ_LR" and "the pure and ensemble functionals coincide in the limit N → ∞". The words "convex envelope of the condensate energy" for this limit are this node's gloss, not their wording (update of 2026-12-13).
   - The classical analogue of the whole B line is Cotar–Friesecke–Pass, Theorems 1.2 and 2.6 and Prop. 3.2.
   - These RDMFT papers define the functional; they do not connect it with a roof. That the level is a bosonic RDMFT functional is a reading made here, correct as mathematics; for the roof reading the RDMFT sources are at level 1 and the dimer at level 2 (ledger, section 2).
   - The closest source with the roof reading itself is Tóth–Pitrik 2026, for the variance cost only (see the update section below).

   Tóth–Moroder–Gühne alone is an incomplete prior-work remark.
3. **`bo-gap`: the even case has a source.**
   - It is Benavides-Riveros et al., Eq. (B10), at $n=N/2$, after the affine change $W/(N(N-1))=\tfrac12+\tfrac12H_N$ derived above.
   - The identity $\dG(Z)^2=NI+N(N-1)H_N$ is Wang–Mølmer's Eq. (10).

   The odd case and uniqueness remain the node's own.
4. **`rf-continuity`: the prior-work remark must be rewritten.**
   - "None is in `refs/`" is no longer true.
   - The mechanism is Nielsen's.
   - A general-$f$ theorem with modulus $\sqrt{\|\rho-\sigma\|_1}\log d$ is Synak-Radtke–Horodecki, Prop. 4.
   - Holevo–Shirokov Prop. 3 shows the same exponent $1/2$ for $E_F$.

   What was not found is the explicit dimension-free Lipschitz constant in the Bures distance and the sharp qubit example.
5. **`sy-count`: the "classical" results now have sources.**
   - The uniform interlacing array is Olshanski, Cor. 3.2.
   - The one-weight B-spline is Olshanski, Thm. 3.3 at $K=1$ (Eq. (1), credited to Okounkov).
   - The polygon picture is Cantarella–Shonkwiler, Prop. 18.

   The node's own contribution narrows to repeated and padded spectra, the Gram classes and the elementary proof.
6. **`rf-flat`: cite the original.** The composition rule at flat leaves and the flat concurrence roof for every conjugation are in Uhlmann 2000 (Thm. 1, Cor. 4, Eqs. (32)–(33)), not only in his 2010 review.
7. **`rf-duality`: a sharper witness width.** [Derived from H–S Lemma 8.] An attained witness on the support has spectral width at most $(\max f-\roof_f(\rho))/\lambda_{\min}$. This never exceeds the node's $\osc f/\lambda_{\min}$. The node's sharpness claim for $\osc f$ is unaffected, because its example has $\roof_f(\rho)=\min f$.
8. **`bo-lastparticle` and `bo-twobody`: add the classical analogue.**
   - The exact-marginal de Finetti approximation is CFP Prop. 3.2, a translation of Diaconis–Freedman's Theorem 13.
   - NOP Thm. 2, Eq. (7), is a third instance of the shifted mean.
   - No quantum source with exact mean and a rate was found. (Update of 2026-12-13: van Cleemput–Gühne–Rico, Eq. (21), repair an approximate decomposition to one with mean exactly $\rho$ when $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$, with no rate.)
9. **`sh-reference`, `fd-ensembles`, `fd-fock`, `bo-freebose`, `bo-schur`, `rf-ratio`, `bo-formation`: remarks accurate.**
   - `sh-reference` may add that the $n$-copy identity is written in Koashi–Winter's proof of Eq. (3).
   - `fd-ensembles` may name the square-root ("pretty good") measurement once a source for it is on disk.
   - Update of 2026-12-13: `fd-ensembles` now owes Halvorson's sentence on all measures and Shirokov 2008 Eq. (10) (update item 6), and `bo-formation` owes van Cleemput–Gühne–Rico (update item 2).
10. **Update of 2026-12-13: `rf-fisher`, `bo-twobody`, `bo-lift` owe Tóth–Pitrik 2026** (update item 1); `rf-duality` owes Audenaert–Braunstein and Uhlmann 1998 (items 5, 8).

## Debt 1: `rf-continuity` against quantitative continuity bounds for roofs

**The node's statement.** For a cost $f$ that is Lipschitz for $\operatorname{dist}$:
$$|\roof_f(\sigma)-\roof_f(\rho)|\le K_f\,d_B(\sigma,\rho)\le K_f\|\sigma-\rho\|_1^{1/2},\qquad K_f=\osc f+\operatorname{Lip}f .$$
No dimension factor appears. The exponent $1/2$ is sharp for the trace norm. The proof applies one list $v$ with $\sum_iv_iv_i^\dagger=I$ to both states, through the columns $\sqrt\sigma v_i$ and $\sqrt\rho v_i$.

**[Read] Nielsen 2000 (quant-ph/9908086, PRA 61, 064301), Eqs. (11)–(19).**

- Purify both states so that their overlap is the fidelity (Uhlmann, Eq. (13)).
- Measure the reference of both purifications with the basis that is optimal for $\sigma$ (Eqs. (11)–(12)).
- Compare the two outcomes with Fannes' inequality (Eqs. (14)–(17)).
- The result is $E(\rho)-E(\sigma)\le(5\log d+4\log d')D+2\eta(D)$ for Bures distance $D\le1/e$ (Eq. (18)), and Eq. (19) without that restriction.

This is the node's mechanism. One preparation is applied to both purifications, and minimising over the unitary freedom turns the purification distance into the Bures distance. It is stated for $E_F$ only.

**[Read] Synak-Radtke and Horodecki (quant-ph/0507126v2; J. Phys. A 39 (2006) L423), Prop. 2, Eqs. (36)–(42), and Prop. 4, Eqs. (61)–(66).**

- **Hypotheses.** A general $f$, "subextensive" ($|f|\le M\log d$, Eq. (37)) and asymptotically continuous ($|f(\varrho)-f(\sigma)|\le K\varepsilon\log d+O(\varepsilon)$ in trace norm, Eq. (36)).
- **Conclusion.** The convex roof satisfies
  $$|\hat f(\varrho)-\hat f(\sigma)|\le K\sqrt{2\varepsilon}\log d_X+O(\sqrt{2\varepsilon}),\qquad\varepsilon=\|\varrho-\sigma\|_1\quad\text{(Eq. (66))}.$$
- **Proof.** Purifications at maximal fidelity (Eqs. (63)–(65)) and the optimal measurement for one state used on the other (Eqs. (38)–(42)).

This is the closest prior result. It is a general-$f$ continuity theorem for roofs, with the trace-norm modulus $\sqrt\varepsilon$ and the same common-measurement proof.

**[Read] Winter 2016 (arXiv:1507.07775, CMP 347), Corollary 4.**

- With $\tfrac12\|\rho-\sigma\|_1\le\epsilon$ and $\delta=\sqrt{\epsilon(2-\epsilon)}$: $|E_F(\rho)-E_F(\sigma)|\le\delta\log d+(1+\delta)h(\delta/(1+\delta))$.
- The proof is the same steering argument, with a POVM on $R$ "applied to $\phi^{ABR}$" (p. 4).
- The bound is tight in $d$.

**[Reader] Shirokov's review** (arXiv:2201.11477v4), Theorem 6, Eq. (50), extends the Nielsen construction (credited there) to classes of functions defined as an infimum over measurements of an entropy-controlled function. Proposition 28, Eq. (200), is the $E_F$ bound in trace norm and fidelity. There is no general lemma for the roof of an arbitrary Lipschitz $f$. Shirokov's 2010 paper, Cor. 2, is qualitative, as the node already says.

**[Read] Holevo–Shirokov 2026 (arXiv:2608.27363), Proposition 3 with Lemma 4, Eq. (16).** At the rank-two two-qubit state of their Eq. (13), $E_F(\rho)-E_F(\rho_t)$ grows like $\sqrt t$ while $\|\rho-\rho_t\|_1$ is of order $t$. So for the most important roof the exponent $1/2$ in the trace norm cannot be improved. The node shows the same with a simpler qubit cost, in step $\langle1\rangle6$.

**What `rf-continuity` adds.**

- **Known before the node:**
  - continuity of roofs;
  - the mechanism of one preparation for both states, through purifications at maximal fidelity (Nielsen 2000; Synak-Radtke–Horodecki 2006);
  - the square-root trace-norm modulus for general $f$ (Synak-Radtke–Horodecki, Eq. (66));
  - the failure of a linear modulus at a rank-deficient state, for $E_F$ (Holevo–Shirokov, Proposition 3).
- **Not found in these sources:**
  - a non-asymptotic inequality with the explicit constant $\osc f+\operatorname{Lip}f$ and no dimension factor and no $O(\cdot)$ remainder, for any Lipschitz cost;
  - its Bures form, which makes it a Lipschitz statement;
  - a qubit cost that shows the exponent $1/2$ is optimal with constant one.

  Synak-Radtke–Horodecki carry a $\log d$ factor because their $f$ is entropy-like and continuous in trace norm. The node's $f$ is Lipschitz on rays. The two hypotheses are different and neither contains the other.

**Correction.** The node's remark says the quantitative literature "is not in `refs/`, so the estimate above is not claimed as new". Both Nielsen and Synak-Radtke–Horodecki are now on disk. The remark should read:

> The mechanism (one preparation for both states, via purifications at maximal fidelity) is Nielsen's, Eqs. (11)–(18), for $E_F$, and Synak-Radtke–Horodecki's, Prop. 4, Eq. (66), for general asymptotically continuous $f$ with modulus $\sqrt{\|\rho-\sigma\|_1}\,\log d$. Not found in these sources: the explicit dimension-free constant for Lipschitz costs, the Bures form, and the sharpness example.

**A lead, not checked.** Holevo–Shirokov (arXiv:2609.12667), footnote 4, state that the von Neumann entropy is Lipschitz for the Bures distance. They cite Sekatski et al. 2021, which is not on disk. If that holds with constant $L$, then $f(\psi)=S(\operatorname{Tr}_B\psi)$ is Lipschitz for $\operatorname{dist}$ with constant at most $\sqrt2L$, because the Bures distance of the marginals is at most $\sqrt2\operatorname{dist}$. The node would then give a Bures-Lipschitz bound for $E_F$ itself, to set against Winter's Corollary 4. This is worth one line in a later revision, after the source is read.

## Debt 2: `sh-reference` against Koashi–Winter and Devetak–Winter

**[Read] Koashi–Winter (quant-ph/0310037v1), Thm. 1, Eqs. (2)–(5) and the proof text after Eq. (5).**

- Theorem 1, Eq. (2), states the one-copy identity $E_F(\rho_{AB})+I^{\leftarrow}(\rho_{AB'})=S(\rho_A)$ when $\rho_{AB'}$ is the complement of $\rho_{AB}$ in a purification. Here $I^{\leftarrow}$ is the Henderson–Vedral quantity, the note's $J(A\mid R)$.
- The proof of Eq. (3), just after Eq. (5), writes the finite-block form verbatim: "$E_f(\rho_{AB}^{\otimes n})+I^{\leftarrow}(\rho_{AB'}^{\otimes n})=S(\rho_A^{\otimes n})=nS(\rho_A)$". The proof then divides by $n$ and lets $n\to\infty$.
- The proof of Eq. (4) uses the remote-preparation fact: a measurement on the purifying system prepares any given pure ensemble.
- The proof of Eq. (5) refines a measurement into rank-one effects and uses concavity of entropy.

`sh-reference.md` Eq. (1) is therefore Koashi–Winter's own displayed identity, and its derivation in the note follows their proof step by step. The note credits "Koashi–Winter, Thm. 1, Eqs. (2)–(5)". That citation is correct. A precise form would add: "the $n$-copy form is written in the proof of Eq. (3)".

**[Read] Devetak–Winter (quant-ph/0304196v2), Eqs. (2)–(4), (23)–(24) and the block limit after (24).**

- Eq. (24): $D^{(1)}(\infty)=\max_M I(X;Q)$. The text after it says the maximising measurement may be taken rank one with at most $d^2$ outcomes, "because a non-extremal POVM cannot be optimal".
- The unnumbered display after (24) gives $D(\infty)=\lim_L D^{(L)}(\infty)$.

The note's Eq. (3) reads $C_{\rm cr}^{R\to A}$ as this regularised $D(\infty)$, with the roles of sender and receiver as the note states them. This is correct.

The rank-one remark after Eq. (24) is the one-copy precursor of the outcome count in `sh-reference.tex`, Statement 1. That statement gives at most $r^{2n}$ outcomes without the symmetry, the same $d^2$ bound applied to the block.

**What `sh-reference` adds.**

- Eq. (1) and the cost formula $E_C=S(\rho_A)-C_{\rm cr}^{R\to A}$ add nothing. They are Koashi–Winter Eqs. (2)–(3) with Devetak–Winter Eq. (24), as the node says.
- Statement 1 is Vollbrecht–Werner Eq. (41) for the copy permutations, plus Carathéodory's theorem in the invariant subspace. The node's "natural form" remark says so. What it adds is only the count $\binom{n+r^2-1}{r^2-1}$ of starting vectors.
- Not found in these sources:
  - Statement 2, the sector-first formula with the exact $k$-pair penalty $k(1-\sum_it_i^2)$;
  - the obstruction for permutation-invariant rank-one effects at $n\ge3$;
  - the round-2 value $\tfrac12+\tfrac14\log_23$ at three copies.

Neither Koashi–Winter nor Devetak–Winter considers a measurement constrained by exchange symmetry.

**Correction.** None needed. The node's prior-work remark is accurate, and the debt is discharged: both papers were read locally and are cited by equation number.

## Main line 1: `rf-duality`

**[Read] Dual formula.**

- Eisert–Brandão–Audenaert (quant-ph/0607167v2), Eq. (23): $\tilde f(\rho)=\sup\{\Tr X\rho:\ \bra\psi X\ket\psi\le f(\psi)\ \forall\psi\}$ for any convex-roof quantity.
- Gühne–Reimpell–Werner (quant-ph/0607163), Eqs. (5)–(8): the convex roof is "the supremum of its affine lower bounds", with $\hat E(W)=\sup_\psi\{\bra\psi W\ket\psi-E(\psi)\}=-e(W)$.

Both are exactly $\roof_f(\rho)=\sup_W\{\Tr W\rho+e(W)\}$. Neither restricts $W$ to the support. Neither states attainment.

**[Read] Attainment on the support, the witness bound, and the ambient failure: Holevo–Shirokov 2026 (arXiv:2608.27363v1, 27 Aug 2026).** The paper is for $E_F$, but its arguments use only the convex-roof structure.

1. **Attainment on the support.** The introduction (`paper.txt` lines 99–107) notes that attainment at any state of full rank on its face follows from Rockafellar's Theorem 23.4: the subdifferential is nonempty in the relative interior. A direct proof is credited to Holevo's ref. [5], which is not on disk.
2. **Theorem 1.** For a subspace $H_0\supseteq\supp\rho$, three statements are equivalent:
   - (i) the one-sided bound $E_F(\rho)-E_F(\sigma)\le C\|\rho-\sigma\|_1$ on states of $H_0$;
   - (ii) a supporting $\Lambda_\rho$ on $H_0$ with spectral width $D(\Lambda_\rho)\le 2C$;
   - (iii) a minimax form of (ii).

   Taking $H_0=\supp\rho$ gives the local, attained dual. Taking $H_0$ the whole space gives the global, ambient one.
3. **Lemma 8.** For a finite-rank $\rho$ with $S(\psi_A)\le C$ on $\supp\rho$, there is an attained local supporting $\Lambda_\rho$ with $D(\Lambda_\rho)\le (C-E_F(\rho))/\lambda_{\min}$. The proof perturbs $\rho$ to $\rho+\lambda_{\min}(\ket\alpha\bra\alpha-\ket\beta\bra\beta)$, where $\alpha,\beta$ are the top and bottom eigenvectors of $\Lambda$. This is the trace argument of `rf-duality` and of Carrijo et al. App. B.
4. **Proposition 3, Eq. (13).** A two-qubit state of rank two, $\rho=\tfrac12\ket{\Phi^+}\bra{\Phi^+}+\tfrac12\ket{01}\bra{01}$, has **no** global supporting affine functional for $E_F$. The proof (Lemma 4, Eq. (16)) shows $C(\rho_t)=\tfrac12-\sqrt{2t}+O(t)$ along $\rho_t=(1-t)\rho+t\ket{10}\bra{10}$, so the one-sided trace-norm derivative is infinite. Corollary 6 extends this to every dimension.
5. **The mechanism.** The introduction (lines 109–113) explains it with $g(x)=-\sqrt{1-x^2}$ on $[-1,1]$. This $g$ has no finite supporting line at $\pm1$. It is the mechanism of `rf-duality`, step $\langle1\rangle6$, which uses the cost $-\sqrt{\Tr QP}$ at a pure state.

**What `rf-duality` adds.**

- Holevo–Shirokov state Theorem 1 and Lemma 8 for $E_F$ only. For an arbitrary continuous cost on a finite-dimensional support, these were not found in these sources:
  - the max formula on the support with both sides attained;
  - the contact criterion for every and for some optimal witness, as an equivalence (the necessity half is Audenaert–Braunstein, Prop. 1(a)(ii), for general $f$; update item 5);
  - the witness bound;
  - extreme laws with linearly independent projectors, and the cost requiring all $r^2$ rays (the count $r^2$ itself is Uhlmann 1998, Lemma 1; update item 8).

  The dual formula itself, for general $f$, is Audenaert–Braunstein 2004, Eqs. (3)–(6) (update item 5).

  For $E_F$ the max formula and its attainment are known (EBA Eq. (23); GRW Eq. (8); Holevo–Shirokov Theorem 1 with Lemma 8).
- The ambient failure of attainment is **known in substance**. Holevo–Shirokov, Proposition 3, gives it for the natural cost $E_F$, at a rank-two two-qubit state. The node's example is an artificial cost at a pure state. It is shorter and shows the same mechanism.
- **[Derived] A sharper width bound.** Lemma 8's argument applies verbatim to any continuous cost $f$ with $M=\max f$ on the support. Let $\Lambda$ be an attained local witness at $\rho$, and set $\sigma=\rho+\lambda_{\min}(\ket\alpha\bra\alpha-\ket\beta\bra\beta)$. Then
  $$M\ \ge\ \roof_f(\sigma)\ \ge\ \Tr\Lambda\sigma\ =\ \roof_f(\rho)+\lambda_{\min}D(\Lambda).$$
  Hence $D(\Lambda)\le(M-\roof_f(\rho))/\lambda_{\min}$. This is at most the node's $\osc f/\lambda_{\min}$, and strictly smaller whenever $\roof_f(\rho)>\min f$. Both bounds agree on the node's extremal example, where $\roof_f(\rho)=\min f=0$. So the node's claim "the constant cannot be improved" is correct as a statement about $\osc f$. The spectral width of an optimal witness, however, obeys the smaller bound with $\max f-\roof_f(\rho)$ in place of $\osc f$.

**Corrections.**

- The node's remark says that step $\langle1\rangle6$ "refutes" Uhlmann's Eq. (35) at rank-deficient states. Holevo–Shirokov 2026, Proposition 3, refuted the same global assertion on 27 August 2026, for $E_F$ itself. They cite Uhlmann's *Roofs and Convexity* as their ref. [17], for the roof structure. The node should cite them as the prior counterexample and keep its own as the shortest instance.
- The remark compares its dual only with Carrijo–Cardoso–Avelar. EBA Eq. (23) and GRW Eqs. (5)–(8) are the standard statements of the same Legendre duality and should be named.

## Main line 2: `fd-fock`

**Closest prior result** (already in the node; the input row `in-berezin`): Aschieri–Ruba–Solovej, Ch. 4 of Aschieri's thesis:

- Prop. 4, Eqs. (2.12)–(2.13): the pair-free sphere decomposition, with the same constant;
- Prop. 5, Eq. (2.16): the ray functions;
- Eqs. (2.6)–(2.8): the finite decomposition;
- Prop. 11, Eq. (4.4), and Cor. 12: the Berezin multipliers and uniform convergence.

The node itself takes the sphere statement as an input. No closer source was searched for in this wave.

**What it adds.** The reading as particles and antiparticles, and elementary proofs of the ray identities. The node says exactly this, and that remark is accurate.

The isometry $\sup_\rho|\roof_f-\roof_g|=\|f-g\|_\infty$ is elementary. Its proof is one line, monotonicity of the minimum. It is the same fact as the cost bound in `rf-continuity`, step $\langle1\rangle4$, and nothing in either node is claimed for it beyond the proof.

## Main line 3: `bo-lift`

**[Read] Tóth–Moroder–Gühne 2015, Eq. (10).** This is the exact polynomial search over symmetric separable $N$-copy states, already cited by the node.

**[Read] Bosonic reduced-density-matrix functional theory (RDMFT).** The node's level $L_N^{\rm pol}(f;\rho)$, the least energy over all $N$-boson states with one-body density $\rho$, is the *ensemble universal functional* of that theory, for the interaction $H_N$. RDMFT is the theory of Gilbert (1975) with Levy's and Lieb's constrained search.

- Benavides-Riveros–Wolff–Marques–Schilling (arXiv:2002.06943; PRL 124, 180603 (2020)):
  - **Eq. (4)** defines $F^{(e)}[\gamma]=\min_{\Gamma\mapsto\gamma}\Tr_N[W\Gamma]$ over ensemble $N$-boson states.
  - **Eq. (A11)** writes the ground-state energy $E(h)=\min_\gamma\{\Tr h\gamma+F[\gamma]\}$ and calls it the Legendre–Fenchel transform of $F$. This is the node's dual with a one-body field (its Eq. `bo-lift-field`).
  - The text before Fig. 2 states that "the corresponding ensemble functionals follow directly as the lower convex envelopes" of the pure ones.
  - **App. B.2, Eqs. (B9)–(B11)**, takes the Bose–Hubbard dimer (two modes, on-site interaction). It shows that as $N\to\infty$ the normalised ensemble functional becomes the convex envelope of its values on condensates: $\lim_N 2F_N^{(e)}/N^2-1=4(\gamma_{LL}-\tfrac12)^2$. This is the node's "roof = limit of the bosonic levels" for one quadratic qubit cost.
- Liebert–Schilling (arXiv:2010.06634; Phys. Rev. Research 3, 013282 (2021)), Eq. (5) and the text after Eq. (6): the constrained search, Gilbert's theorem, and "the ensemble functional would follow as the lower convex envelope of the pure functional".

**[Read] The classical counterpart: Cotar–Friesecke–Pass** (arXiv:1307.6540, "Infinite-body optimal transport with Coulomb cost").

- **Theorem 2.6, Eq. (2.6).** Take the infinite-body problem with prescribed one-body marginal $\mu$. Its value is the least $\int\!\!\int c\,dQ\otimes Q\,d\nu(Q)$ over laws $\nu$ of probability measures $Q$ with $\int Q\,d\nu=\mu$. This is a convex roof of the quadratic functional $Q\mapsto\int c\,dQ\otimes Q$, with probability measures in place of pure states.
- **Theorem 1.2, Eq. (1.20).** The symmetric $N$-body problem with that marginal converges to it.
- **Eqs. (3.4)–(3.6).** For bounded costs the rate is $\|c\|_\infty/N$.

`bo-lift` together with the limit in `fd-field` is the quantum counterpart of this pair of theorems.

**What `bo-lift` adds.**

- In TMG Eq. (10), mixtures of condensates are already exact for a polynomial of degree at most $N$. The node's Statement 1 is that, read as bosons.
- That $L_N^{\rm pol}$ is a lower bound and an RDMFT functional, and that it has a Legendre dual in a one-body field, is the standard structure of bosonic RDMFT (B-R–W–M–S Eqs. (4), (A11); Liebert–Schilling Eq. (5)).
- Not found in these sources:
  - the monotone chain in $N$ for the exact bosonic level $L_N^{\rm pol}$ (the same device is in Audenaert 2004, Thm. 1, without a marginal, in van Cleemput–Gühne–Rico, App. C, for their relaxation, and in Tóth–Pitrik, Eq. (S77), for the variance; update items 1, 2, 4);
  - the exactness criterion $H_N-\dG(W)/N\succeq e(W)$, the Gram certificate, at the unique optimal roof witness;
  - the gap bound (`bo-lift-gap`).

**Correction.** The node's prior-work remark names only TMG. It should say that $L_N^{\rm pol}$ is the bosonic RDMFT ensemble functional of the interaction $H_N$ (Gilbert; Levy–Lieb), and that its dual is the Legendre–Fenchel relation of that theory. It should also say that the classical analogue of "the roof is a mixture-of-products problem, approached by the $N$-body problem at fixed marginal" is Cotar–Friesecke–Pass, Theorems 1.2 and 2.6. What remains not found moves to the exactness criterion and the explicit rates of `bo-lastparticle` and `bo-twobody`. (Update of 2026-12-13: the remark should also name Tóth–Pitrik 2026 for the variance cost and van Cleemput–Gühne–Rico 2026 for the fixed-marginal symmetric programme with $E_F$.)

## Main line 4: `bo-lastparticle`

**The prior results the node names** are Lewin–Nam–Rougerie Thms. 2.1–2.2 and Chiribella Thm. 3, Eq. (13). The node reports them correctly. Both approximate the marginals with a law whose mean is shifted, to $(N\Gamma^{(1)}+I)/(N+r)$ in the case of Lewin–Nam–Rougerie Eq. (2.8).

**[Read] Navascués–Owari–Plenio** (arXiv:0906.2731; PRA 80, 052306), Theorem 2, Eq. (7):
$$\tfrac{N}{N+d}\Lambda_{AB}+\tfrac1{N+d}\Lambda_A\otimes I_B\ \text{is separable}$$
for every state with an $N$-fold Bose-symmetric extension on $B$. The proof (Sec. VI) measures all $N$ copies with the coherent-state measurement and prepares a fresh state. This is the same shifted-mean device as Lewin–Nam–Rougerie, in the separability setting. Only the $A$ marginal is exact; the text before their Corollary 5 says $\tilde\Lambda_A=\Lambda_A$.

**[Reader] Christandl–König–Mitchison–Renner** (quant-ph/0602130), Thm. II.8: $2dk/n$ in half trace norm. There is no control of the mean.

**[Read] The classical analogue with exact mean: Cotar–Friesecke–Pass, Proposition 3.2, Eqs. (3.2)–(3.3).**

- For any symmetric $N$-point law, the law of the empirical measure $\frac1N\sum_i\delta_{\omega_i}$ is a mixture of products.
- Its one-body marginal equals $\gamma_1$ exactly.
- Its two-body marginal is within $1/N$ of $\gamma_2$, by the displayed identity $P_2=\frac{N^2-N}{N^2}\gamma_2+\frac1N(\text{diagonal})$.
- They call it "a translation of Theorem 13 in [DF80]" (Diaconis–Freedman 1980).

Classically, then, the exact mean comes for free: the empirical measure of the sample is unbiased. In the quantum case the Husimi law, from measuring all particles, is biased. The last particle is what removes the bias.

**What `bo-lastparticle` adds.** A quantum de Finetti approximation whose law has mean exactly $\Gamma^{(1)}$, with explicit bounds that do not depend on $\lambda_{\min}$. The fixed-$k$ form $2k(k-1)\theta_N+\dots$ has the same $k(k-1)/N$ shape as the classical Diaconis–Freedman bound. CFP's Eq. (3.8) quotes it as $k(k-1)/N$ ([Reader]; Diaconis–Freedman itself could not be fetched: Project Euclid served a bot challenge, not the PDF).

**Correction.** The node says "we know of no source for last-particle rounding itself, but searched only `refs/`". That stays true after this search: no quantum source with exact mean was found in CKMR, NOP, Lewin–Nam–Rougerie, Chiribella or Jeronimo–Wu–Xu. The remark should add the classical analogue (CFP Prop. 3.2, from Diaconis–Freedman Thm. 13) and NOP Thm. 2 as a third instance of the shifted mean. (Update of 2026-12-13: and van Cleemput–Gühne–Rico, Eq. (21), an exact-mean repair without a rate. Update of 2026-12-22: Jeronimo–Wu–Xu, Theorem 4.1, has order $1/N$ for every $k$ with a better power of the rank, without the exact mean.)

## Main line 5: `bo-formation`

**Prior results** (node, accurate): Matsumoto–Hayashi Lemma 1, and Matsumoto 2007 Thms. 5 and 9, both read by the wave-2 reviewers. The remark "Measuring every particle instead" is Lewin–Nam–Rougerie Eq. (2.8) with a correction. NOP Thm. 2, Eq. (7), is the same correction in the separability literature.

**Search.**

- No paper in this search states $E_F=\lim_N L_N^S$, or uses a Schur–Weyl yield as a bosonic energy at fixed one-pair density.
- TMG's Eq. (10) hierarchy needs a polynomial cost, and the entropy is not one.
- Hayashi–Koashi–Matsumoto–Morikoshi–Winter (quant-ph/0206097) concentrate entanglement by types in a known Schmidt basis. They have no Young diagrams ([Reader]).

**What it adds.** Not found in these sources: the statement with the Schur–Weyl yield as the energy, the convergence of its levels, and the block bound (`bof-block`); the node itself calls its rate an artefact. (Update of 2026-12-13: a different fixed-marginal symmetric hierarchy, with a polynomial under the entropy, converges to $E_F$ in van Cleemput–Gühne–Rico 2026, Result 5, Eq. (F4); update item 2. The architecture is theirs.)

## `fd-ensembles`

**Prior results named by the node** (accurate, read by its author and reviewers): Halvorson Thms. 1–2 (from Tomita); Nielsen Thm. 2; Wootters 2018 Eqs. (7)–(10), (15), (17)–(18).

**[Reader] Kirkpatrick** (quant-ph/0305068) states the Schrödinger–HJW theorem for finite ensembles and orthonormal-basis measurements on the partner. That is a special case of Statement 1. Neither Hughston–Jozsa–Wootters 1993 nor Cassinelli–De Vito–Levrero 1997 is on arXiv, so neither is cited.

**An observation, not from a source.** The effect $M_\mu(B)=\rho^{-1/2}(\int_BP\,d\mu)\rho^{-1/2}$ is what the state-discrimination literature calls the square-root or "pretty good" measurement of the ensemble $\mu$. The original sources (Belavkin; Hausladen–Wootters) are not on disk and are not cited. The name could be given once, in passing, when they are.

**What it adds** (as the node says): the explicit event formula for arbitrary Borel laws, the isometry $J_\mu$, and the inverse ray map with its weights. No correction is needed.

## `bo-gap`

**[Read] Wang–Mølmer** (quant-ph/0106145; Eur. Phys. J. D 18, 385 (2002)), Eq. (10), the multi-line display of two-spin correlations (`paper.txt` lines 140–150 and 75; the number sits at the end of the block): for permutation-symmetric $N$-qubit states, $\langle\sigma_1^\alpha\sigma_2^\alpha\rangle=(4\langle S_\alpha^2\rangle-N)/(N(N-1))$. This is the node's identity $\dG(Z)^2=NI+N(N-1)H_N$. The bound $-1/(N-1)$ follows from $\langle S_z^2\rangle\ge0$. The paper does not state the minimum.

**[Read and Derived] Benavides-Riveros et al. 2020, App. B.2, Eq. (B10).** For the Bose–Hubbard dimer with $W=\sum_jn_j(n_j-1)$:
$$F_N^{(e)}[\gamma_{LL}=n/N,\gamma_{LR}=0]=n^2+(N-n)^2-N .$$
Their argument: the Fock state $\ket{n,N-n}$ is a ground state of $h+W$ for a suitable potential at zero hopping.

- With $J=n_L-n_R=\dG(Z)$, $W=(N^2+J^2)/2-N=N(N-1)(1+H_N)/2$. So $W/(N(N-1))=\tfrac12+\tfrac12H_N$, where $H_N$ is the node's Hamiltonian of $f=y_Z^2$.
- At even $N$ and $n=N/2$, (B10) gives $H_N=-1/(N-1)$.

The **even case of `bo-gap` is therefore (B10) at half filling**, up to the affine change of cost $f\mapsto\tfrac12+\tfrac12f$. (B9)–(B11) also contain the large-$N$ statement that the levels tend to the roof for this cost.

**[Reader] The classical counterpart.** Friesecke–Mendl–Pass–Cotar–Klüppelberg (arXiv:1304.0679), Eq. (25), gives the exact two-site $N$-representable pair law. The reader derived $-1/(N-1)$ from it at $t=\tfrac12$; the paper does not state that number.

**What `bo-gap` adds.**

- The odd case, $-1/N$, attained by the equal mixture of the two middle Dicke states. (B10) does not cover it, because $\tfrac12\ne n/N$ for odd $N$.
- Uniqueness of the minimisers at both parities.

**Correction.**

- The node says "no source for [the identity] is in `refs/`". It is now Wang–Mølmer, Eq. (10).
- The node says the even case is "old in substance". The citable source is Benavides-Riveros et al. (B10).

## `bo-freebose`

**[Read] Carusotto–Castin** (cond-mat/0108042), Eqs. (24)–(26):

- Eq. (26) weights an initial unit vector by $\|\phi(\beta)\|^{2N}$;
- Eq. (25) evolves it in imaginary time.

This is the free thermal state as a mixture of condensates, in coordinates of the *input* ray. The node cites it accurately. Gottlieb, Kurz et al. and McSwiggen are cited accurately too; they were read by the wave-2 reviewer and not re-read here.

**What it adds.** As the node says: the density of the mixture on the output rays, $\propto y_{B^{-1}}^{-(N+r)}$, and the whole-state bound (`bfb-bound`). No further source was searched.

## `sy-count`

**[Read] Olshanski** (arXiv:1302.7116), *Projections of orbital measures, Gelfand–Tsetlin polytopes, and splines*. The weights of a Haar-random ensemble are the diagonal entries $p_i=(USU^\dagger)_{ii}$ of a random matrix on the unitary orbit of $S=\operatorname{diag}(s,0,\dots,0)$.

- **Corollary 3.2.** The eigenvalues of the nested corners map the orbital measure to the *uniform* measure on the Gelfand–Tsetlin (interlacing) polytope. The polytope's volume is $V(X)/\prod_{k<N}k!$. This is the node's interlacing array, and its volume $v(s)=\prod_{s_i>s_j}(s_i-s_j)/(j-i)$, at distinct spectra. The weights are the increments of the row sums.
- **Theorem 3.3 at $K=1$, Eq. (1)** (credited to Okounkov). A single diagonal entry has the B-spline density $M(a;x)=(n-1)\sum_{x_i>a}(x_i-a)^{n-2}/\prod_{r\ne i}(x_i-x_r)$. This is the node's "Corollary for one recorded weight", word for word.

Olshanski requires distinct eigenvalues, the interior $X^0(N)$.

**[Read] Cantarella–Shonkwiler** (arXiv:1310.5924; Ann. Appl. Probab. 26 (2016)), Theorem 13 (Kapovich–Millson; Howard–Manon–Millson; Hitchin) and Proposition 18. For closed polygons with *arbitrary* fixed edge lengths, the standard measure is the following: the diagonal lengths from one vertex are uniform on the fan polytope cut out by triangle inequalities, and the dihedral angles are independent and uniform. This is the node's qubit chain, closed by the extra edge $-\mathbf r$, as the node's own remark observes. The identification of the node's Haar conditional law with their "standard measure" was not checked here.

**Nielsen 1999** (quant-ph/9909020), Thm. 3: the weights $p$ that occur are exactly those majorised by $s$. The node uses this.

**What `sy-count` adds.**

- Repeated and zero-padded spectra, the usual case $m\ge r+2$, where Olshanski's hypothesis fails.
- The Gram-class statement.
- The elementary compression proof.
- The Born-selection Scrooge corollary, which Wootters 2018 and the Goldstein et al. GAP lemma come close to; both are cited by the node.

The node's remark of round 1 calls these descriptions "classical and claimed as known, not new" but names no source.

**Correction.** Cite Olshanski Cor. 3.2 and Thm. 3.3 ($K=1$, Eq. (1)) for the uniform interlacing array and the one-weight spline. Cite Cantarella–Shonkwiler Prop. 18 for the polygon picture.

## `bo-twobody`

**Prior result named** (accurate): Jeronimo–Wu–Xu Prop. 3.5, Fact 3.4 and Thm. 3.1, with the constant $\sqrt{r-1}/(N-1)$ when the approximating mixture may have any first marginal.

**[Read] Classical analogue: Cotar–Friesecke–Pass Prop. 3.2 and Eqs. (3.4)–(3.6).** For a classical symmetric law the de Finetti approximant has exactly the prescribed one-body marginal and two-body error $1/N$. The $N$-body energy at fixed marginal is then within $\|c\|_\infty/N$ of the infinite-body (roof) value.

**What it adds.** The quantum two-body statement at fixed density, with the Jeronimo–Wu–Xu constant. It also adds the observation that the one-body field absorbs the constraint, and the cost-dependent constant $t(K_2)$ with attainment at even $N$. Classically the fixed marginal costs nothing because the empirical measure is unbiased. In the quantum case it costs nothing for a different reason, the one-body field.

**Correction.** The remark "nothing beyond `refs/` was searched" can now name CFP Prop. 3.2 as the classical analogue.

## `bo-schur`

**Prior result named** (accurate): Matsumoto–Hayashi, Eqs. (1)–(3) and Lemma 1.

**[Reader]** Hayashi–Koashi–Matsumoto–Morikoshi–Winter (quant-ph/0206097) is a method-of-types protocol: Lemma 2, Eq. (20), $|P_n|\le(n+1)^d$. It has no Schur–Weyl measurement and no statement about the mean yield.

**What it adds.** As far as these sources go:

- the bound on the mean yield by the spectrum, $\delta_N^S\le N^{-1}\log_2\binom{N+d_A^2-1}{N}$;
- the operator superadditivity $C_{k+l}\succeq C_k\otimes I+I\otimes C_l$.

The second is elementary: when $\lambda$ restricted to $S_k\times S_l$ contains the pair $(\mu,\nu)$, $f^\lambda\ge f^\mu f^\nu$. It is not claimed as deep. The node's remark is accurate.

## `rf-ratio`

**[Read] Yu 2013** (arXiv:1302.5311):

- Eq. (4): the minimum of the mean variance is the quantum Fisher information divided by four.
- Eq. (8): the optimal ensemble.
- The paragraph after Eq. (12): uniqueness "as long as the unitary matrix that diagonalizes $Y_H$ is unique".

The node's comparison is accurate.

**What it adds.** As far as `refs/` shows, and as the node says: the general positive denominator $C$, every optimal law rather than only $r$-atom ones, and the full contact set. No further source was searched; a targeted search for ratio costs $y_B-y_A^2/y_C$ is left open.

## `rf-flat`

**[Read] Uhlmann 2000** (quant-ph/9909060; PRA 62, 032307), *Fidelity and concurrence of conjugated states*. This is the original source for the node's two ingredients, for every conjugation $\Theta$ and in every dimension.

- **Eq. (7) and Theorem 1, Eq. (11).** The value of the roof: $C_\Theta(\rho)=\min\sum_k|\langle\phi_k|\Theta|\phi_k\rangle|=\max\{0,\lambda_1-\sum_{j>1}\lambda_j\}$. Theorem 2 adds that $C_\Theta$ is the largest convex function with these pure-state values.
- **Corollary 4.** Flatness: $C_\Theta$ is constant on the leaves of a convex foliation.
- **The text after Corollary 4, Eqs. (32)–(33).** The composition rule at flat leaves: $f(C_\Theta)$ is a roof, convex when $f$ is convex and increasing. Their example is the Hill–Wootters function, which makes $\rho\mapsto f_{HW}(C_\Theta(\rho))$ a convex roof "for every conjugation in every Hilbert space".

**[Reader] Audenaert–Verstraete–De Moor** (quant-ph/0006128), Thm. 2: the two-qubit concurrence value and the optimal cardinality, by a primal minimisation over $T$. There is no dual, no witness and no contact set.

**What `rf-flat` adds.** As far as these sources go:

- the closed-form witness $K_c$;
- the full contact set;
- the characterisation of *every* optimal law, for the concurrence and for formation;
- Statement 1 for an arbitrary continuous cost with a flat optimal law.

Uhlmann 2000 has the value, the flatness and the composition rule for conjugations.

**Correction.** The node's remark cites Uhlmann's 2010 review (Def. 2.1b, Eq. (5); Props. 4.1–4.2, Eq. (52)) for the composition rule and the flat roof. The original is Uhlmann 2000, Theorem 1, Corollary 4 and Eqs. (32)–(33). The "natural form" remark extends Statement 2 to every complex symmetric $J$. For that extension Uhlmann 2000 already gives the value and the flatness, so only the witness and the contact set would be unfound there.

## Search

The prior-art survey of 2026-12-13 searched again, by topic, with six readers; its searches are listed in section 5 of each report under `explore/prior-art/`, and its conclusions in `explore/prior-art/LEDGER.md`. The update section above rests on that survey and on the local copies named there.

The search of this node (wave 3):

**What was searched.**

- arXiv listings and the arXiv API, by author (Shirokov; Holevo–Shirokov; Cotar–Friesecke) and by keyword:
  - convex roof together with continuity or Lipschitz;
  - de Finetti with a fixed or one-body marginal;
  - bosonic functional theory;
  - entanglement of formation together with symmetric extension or de Finetti.
- The reference lists of the papers found.

Every fetch used the client name `generic-fetch/1.0` and no personal details.

**Not fetched.**

- Diaconis–Freedman 1980: Project Euclid served a bot challenge. It is cited only through CFP.
- Hughston–Jozsa–Wootters 1993 and Cassinelli–De Vito–Levrero 1997: neither is on arXiv.
- Sekatski et al. 2021: needed to settle the lead on Lipschitz entropy below. (Fetched and read in wave 8, see the update.)

## Unresolved

- **Entropy and `rf-continuity`.** Is $\psi\mapsto S(\operatorname{Tr}_B\psi)$ Lipschitz for $\operatorname{dist}$? If so, `rf-continuity` would cover $E_F$. The source to read is Sekatski et al. 2021, cited by Holevo–Shirokov 2609.12667, footnote 4. **Answered in wave 8: yes**, see the update, item 2.
- **The qubit chain in `sy-count`.** Does its Haar conditional law equal Cantarella–Shonkwiler's standard measure? Plausible, not checked.
- **Searches not yet made.** A targeted search for the ratio cost of `rf-ratio`, and for the exactness criterion of `bo-lift` in the RDMFT and sum-of-squares literature.
- **The rest of the bosonic RDMFT literature.** Only two papers were read. The Gilbert and Lieb originals and the Levy–Lieb theory for bosons are still to be read. A further reader should check whether the large-$N$ limit of the ensemble functional is proved in general there. If it is, `fd-field` is affected.

## Proposed dictionary entries

None.

## References fetched

Each folder holds `paper.pdf`, `paper.txt` (`pdftotext -layout`) and `abstract.txt`. The fetch script is `scratch/nv-novelty/bin/fetch.sh`. The readers' notes, with line numbers, are `scratch/nv-novelty/reader-{continuity,bosons,convexity}.md`.

**Decisive passages read by this node's author:**

- `nielsen-1999-continuity-entanglement-quant-ph-9908086`
- `winter-2015-tight-continuity-1507.07775`
- `synak-2005-asymptotic-continuity-quant-ph-0507126`
- `holevo-2026-supporting-affine-eof-2608.27363`
- `holevo-2026-log-sobolev-eof-2609.12667` (footnote 4 only)
- `eisert-2006-quantitative-witnesses-quant-ph-0607167`
- `guhne-2006-estimating-measures-quant-ph-0607163`
- `benavides-2020-rdmft-bosons-2002.06943`
- `liebert-2020-functional-theory-bec-2010.06634`
- `cotar-2013-infinite-body-ot-1307.6540`
- `navascues-2009-symmetric-extensions-0906.2731`
- `wang-2001-pairwise-symmetric-quant-ph-0106145`
- `olshanski-2013-orbital-splines-1302.7116`
- `cantarella-2013-equilateral-polygons-1310.5924`
- `uhlmann-1999-conjugated-concurrence-quant-ph-9909060`

**Read by a Sonnet reader only:**

- `shirokov-2022-continuity-composite-2201.11477`
- `shirokov-2024-average-output-entropy-2404.07978`
- `shirokov-2026-moreau-yosida-eof-2609.30246`
- `christandl-2006-one-and-a-half-definetti-quant-ph-0602130`
- `friesecke-2013-n-density-representability-1304.0679`
- `lewin-2017-levy-lieb-semiclassical-1706.02199`
- `hayashi-2002-concentration-exponents-quant-ph-0206097`
- `audenaert-2000-variational-eof-quant-ph-0006128`
- `kirkpatrick-2003-schrodinger-hjw-quant-ph-0305068`

**Fetch failed:** `diaconis-1980-finite-exchangeable/`, which holds only `NOTE.txt`.

**This checkout (2026-12-13).** Many of the folders above are absent from the present `refs/`, which is untracked. For the update, five were fetched again from arXiv into the same folder names: `nielsen-1999-continuity-entanglement-quant-ph-9908086`, `synak-2005-asymptotic-continuity-quant-ph-0507126`, `wang-2001-pairwise-symmetric-quant-ph-0106145`, `olshanski-2013-orbital-splines-1302.7116`, `cantarella-2013-equilateral-polygons-1310.5924`. Some folders are present under other names: `benavides-riveros-2020-bosonic-rdmft-2002.06943` (was `benavides-2020-rdmft-bosons-2002.06943`), `liebert-2021-functional-theory-bosons-2010.06634` (was `liebert-2020-functional-theory-bec-2010.06634`), `uhlmann-2000-conjugated-states-quant-ph-9909060` (was `uhlmann-1999-conjugated-concurrence-quant-ph-9909060`), `christandl-2006-one-and-a-half-definetti-quant-ph-0602130`, `friesecke-2013-n-density-representability-ot-1304.0679`.

**Read for the update of 2026-12-13** (the passages are given in the update section): `toth-2026-qfi-separable-energy-minima-2605.03022`, `vancleemput-2026-schur-weyl-entanglement-measures-2610.37785`, `schilling-2018-pure-ensemble-functional-1812.09291`, `liebert-2021-excited-states-rdmft-2106.03918`, `audenaert-2004-quantum-global-optimisation-quant-ph-0402076`, `audenaert-2003-strong-superadditivity-quant-ph-0303045`, `halvorson-2003-remote-preparation-ensembles-quant-ph-0310001`, `shirokov-2008-space-of-quantum-states-0804.1515`, `borsoni-2025-metric-convex-extensions-ot-2512.01722`, `uhlmann-1997-optimal-decompositions-quant-ph-9704017`, `cotar-2013-infinite-body-ot-1307.6540`, `benavides-riveros-2020-bosonic-rdmft-2002.06943`, `holevo-2026-supporting-affine-eof-2608.27363`.

## Is this the natural form?

A list per node is what the task asks for. The corrections point to a more useful form: three outside frameworks that already contain much of the project.

- **Convex analysis of $E_F$** (Holevo–Shirokov 2026). It contains `rf-duality` and the boundary behaviour in `rf-continuity`.
- **Bosonic reduced-density-matrix functional theory, and its classical twin, multi-marginal transport at a fixed marginal** (Cotar–Friesecke–Pass). Between them they contain the frame of `bo-lift`, `bo-lastparticle` and `bo-twobody`.
- **Orbital measures and Gelfand–Tsetlin polytopes** (Olshanski). It contains `sy-count`.

Each node's remark should name its framework once. What the node may then call not found (in a partial search) is what is left over: an explicit constant, an exact mean, a criterion, or a case such as odd $N$ or repeated spectra.
