# Response to the review of *Many copies as a lattice*, round 1

Review: [manycopy-paper.md](manycopy-paper.md) (FIX NEEDED). Revised document: [../manycopy/paper.md](../manycopy/paper.md), version 1.1.
Build: `bin/light -- bin/roofs-pdf manycopy-paper --single --proof`. Result: 44 pages, 0 warnings, 0 unresolved formulas; tex2md 74 files with 0 errors, without `--skip-md`; the single file passes rules 1–9. `status.py` reports every cited node accepted (in-ecost is a literature input). `numbers.py` (extended by §9) matches every quoted value to `runs/`.

Before acting, each finding was checked against the accepted node it cites. **None was found false.** Two findings also point to wording in the nodes themselves (noted under B9 and M1).

Verdicts: **applied**, **declined** (with reason), **found false**.

## Blockers

| # | Finding | Verdict | What was done |
|---|---|---|---|
| B1 | Permutation obstruction loses its hypotheses | applied | §1.4 now reads: for reference rank $r\ge2$ and $n\ge3$, a complete rank-one measurement cannot have every effect individually invariant under every permutation; a permutation can still permute recorded labels (sh-reference, "Derivation of the obstruction"). |
| B2 | Local formation plane is wrong at $x<0$; pure rim states included | applied | The house paragraph after Theorem 13 opens "Let the house state be **mixed**, $0<c=|x|<1$; change the logical phase so that $x=c$". The three claims (complex tangents, global positivity, numerical radius) are stated separately. |
| B3 | Prop 14 prints eigenvalue 1 at $d=3$ | applied | Times $\{0,\tfrac12\}$ for $d=3$ and $\{0,\tfrac12,1\}$ for $d\ge4$. The orbit minimum, the $3/256$ radius and the instability at $\infty$ are kept. Checked against mc-renyi Statement 9(ii) and the wedge multiplicities in `runs/mc-fluct/checks.json` ($d=3$: 4, 4, 0). |
| B4 | Prop 15's downhill direction belongs to the slack | applied | The title now says "local instability starts". The statement is about the price minus the summed plane, with $H=(\log_2 3)P_v$. The proof idea uses $s=\sin^2t$ and two signed rays of total mass $1/[4(1-s)]$. The text says that below $p_*$ there is no local test and that global binding is not ruled out. |
| B5 | Fluctuation limits: scaling, centring, order of limits | applied | §4.3 is one paragraph. **Bosons:** the factor $N$, fixed excitations, and the $1/N$ example. **Copies:** centred $X$; $X=I$ gives $\sqrt n I$. **Local dimension:** $k,t$ fixed with $m\to\infty$, **Next** $k\to\infty$ giving $h_2(t)$; a positive test gives a positive deficit, magnitudes not identified. The Gaussian and random-channel limits are marked as literature inputs. |
| B6 | Prop 24 bound applied to individual sources | applied | Prop 24 is restated with $q_N\le\bar q_N$ and the display $d\le q_N/n\le\bar q_N/n\le d+\log_2(N!)/(nN)$, with "both infima" throughout. The Bell-product source is given in the tensor-product eigenbasis, at $1-h_2(\tfrac14)/N$, above the target. The rotated value $0.5683704959$ and the two-boson interpolation that attains the target are stated. The proof idea no longer applies the bound to one source. |
| B7 | Support-rank and probability endpoints | applied | (a) Dimensions $9/10$ etc. "in the interior of the disc (on the rim both are one)". (b) Prop 27: $1<r<D_0$ for the flat-with-kernel rule; $D_0>1$ for $\mathrm{II}_1$; positive eigenvalues only; "on a fixed standard Borel label space" restored. (c) Memory example $0<p<1$, given as *an* example; the two-projection reference is for interior states. |
| B8 | A quadratic test cannot settle a flat direction | applied | Thm 13(1): "on each direction with zero leakage the ordinary half second derivative is $\ge0$". The expansion (4.1) now carries $-\sum_i\nu_i\log_2\nu_i$. The $t^4/4$ example has no quadratic logarithm but a $t^4\log(1/|t|)$ term. "If $\ell=0$, $q_0$ decides at second order; when $q_0=0$ higher orders can decide." The radius holds when all factors are stiff or all are square invertible, at fixed $n$. The decay estimate is described as one explicit bound. Flat contacts that are not square invertible (square rank-deficient or rectangular) are open, as is the uniform angle. |
| B9 | At $d=3$ the trial binds with a separable leg | applied | The text says the trial is entangled between the two whole rungs. Each leg's marginal is isotropic with overlap $(d-1)/(2d)$, separable at $d=3$, and binding needs $S_p(\Psi_T)<2$. **Node note:** mc-renyi Statement 7 still says the trial "entangles the sites … along each leg", which is false at $d=3$. That wording should be corrected in the node. |
| B10 | Limit statements read as finite equalities | applied | Prop 22 is titled "The two orders of the joint reading". The joint limits differ when the classical-first value is positive and agree on separable states. 22(3) concerns the joint reader, with the slowly-diverging-$N$ Bell example. In §6.2, "Repeated-block rates approach the mean drawn entropy as block size grows". The $N=1$ coin value $0.210402$ is printed. For a single growing block, the result is the essential infimum/supremum and the endpoint need not be achievable. |

## Major issues

| # | Finding | Verdict | What was done |
|---|---|---|---|
| M1a | Free minimisers: both equality conditions | applied | "all vectors of the support of $\tau_j$ have the same state on $A_j$ **and** $E_F(\tau_j)=\operatorname{Tr}(W\tau_j)$". |
| M1b | Prop 3: strictness of $\int T>g$; half-and-half lead | applied | "Equality would force $K=0$ almost surely; then … $T=0$ almost surely …, a contradiction." The mixed law "retains half the saving and gives positive mass to rays with $T=0$". |
| M1c | Thm 7: the *difference* of the planes vanishes to first order | applied | Rephrased in the proof. |
| M1d | Thm 11: odd volumes | applied | $b_n\ge2\lfloor n/2\rfloor b_2/n$ for $n\ge2$; an unpaired rung gives the odd bound; $b_1=0$. |
| M1e | Thm 25: conditional-tail step is a sketch | applied | The structured proof is printed in full with your argument: the conditioned mean via Prop 27(1), approximation by a vector changed on $[-k,k]$, the window bound with $\delta=\sqrt{\epsilon(2-\epsilon)}$ and Winter's Corollary 4, then $m\to\infty$, $\epsilon\downarrow0$ and reverse Fatou. Checked against mc-infinite Statement 2, final two steps. **Node note:** mc-infinite Statements 2, 3, 4, 7 and 8 still carry the label "*Proved here (draft)*" although the node is accepted. |
| M1f | Ruling 2 (complete or not printed) for other proofs | applied | Theorems 2 and 11 are now "Idea of the proof" paragraphs with the node's statement numbers. Their content is complete, but they are not given as structured proofs. Theorems 7 and 25 keep full structured proofs. |
| M1g | Prop 19: entangled row exists for $n,r\ge2$ | applied | Added, together with the Fock-sector identification. |
| M1h | Prop 26 item 2 stops after the pure bound | applied | Independent optimal one-rung draws attain $E_F$; the restricted bilateral $k$-block laws prove the mixed infimum. |
| M2a | Prop 6: last-particle ray lives on the purified $d^2$ site | applied | The purification lives on purified sites of dimension $d^2$ (Christandl–König–Mitchison–Renner, Lemma II.5). Tracing out gives mixed $\sigma$, and the mixture is of $\sigma^{\otimes k}$. Raggio–Werner is no longer cited for the finite error. |
| M2b | Prop 10: information columns; truncated cost | applied | "$n/2$ rungs on which the codewords take every value (information positions)", Hadamards on the other rungs. The follow-up concerns $\min_\mu\mathbb E_{\mu,J}S(A_J)/k$. |
| M2c | Prop 16: eigenbasis of $\sqrt\tau(H-hI)\sqrt\tau$; separate $p$ ranges | applied | Fourier transform of that eigenbasis; Hölder for $1<p<\infty$, top eigenvector at $\infty$, concavity for $0<p\le1$. |
| M2d | Additivity along products is not stationarity; mix a feasible law, not a ray | applied | §4 says the gradient is a sum of one-rung terms (logarithm of a tensor product plus contact equations). It adds that "additivity along products alone would not give this" and that the Rényi derivative can fail on the house disc. A cheaper *feasible law* is what gets mixed. |
| M3 | Ledger and novelty distinctions (all rows) | applied | The ledger's strength words are defined once in §8 and the status boilerplate on individual pages is cut. *proved* means in an accepted node, *new* the project's own, *old* a published result reproved; the other words are *cited*, *preprint, checked*, *preprint*, *conditional*, *numerical* and *open*. The ledger includes the attributions you list: HHT Thm 1; VDC Example 1; CKMR Lemma II.5; Pomeransky Eqs. (39)–(46); Audenaert–Braunstein "formulate"; the referee sentence for Dong et al.; Fang via Dong–Gao–Ou–Yao–Zhou; Terhal–Vollbrecht kept separate from the $f=8/9$ certificate. Prop 12 is conditional on Shou–Gorshkov, with $0<\eta<1$, $\eta=2^{-128}$, $L=160$. Further attributions: Gour–Friedland and Ruskai–Yard; Vollbrecht–Werner §IV.A and (69)–(71); Grudka–Horodecki–Pankowski $p_G$; Gour–Kemp's non-degenerate hypothesis; Christandl–Schuch–Winter/Matsumoto–Yura apart from the local $p\le4$ proof; both Wang claims; Christandl–Mitchison Eq. (37); Matsumoto Thms 5, 9 and Matsumoto–Hayashi; Devetak–Winter Thm 10; Kingman, Halvorson, Tomita, Araki–Woods/Connes, Koashi–Winter, Matsumoto Thm 2. The user's conjecture is quoted as theirs and given its scope. |
| M4a | $b_n$ bounds, invariances, continuity, relabelling, two deficits | applied | Multiple/floor bounds and invariance under local unitaries and product ancillas are added, with continuity in fixed local dimensions. Relabelling preserves the law of $T$ and equalises the mean $S_j$. After Prop 12 the Bell-input saving and the formation deficit $\Delta$ are distinguished, with Pomeransky's marginals. |
| M4b | Thm 17 reduction; Prop 18 certified bounds; LP for all $d\ge4$; numerical local minimum | applied | One sentence on the invariant-cost flat-state reduction. The certified finite-$p$ bounds feed the bands. The relaxation's optimum exceeds $1/4$ for every $d\ge4$. The trial branch is "numerical", with "squared overlap with the nearest product across the rung cut", and "normal Hessian changes sign near $p_s$". |
| M4c | mc-bosons Statements 4, 5, 8; $\delta_N(d)$ | applied | Exact-row-mean law with the bound $\min\{2,2nrk/N+2\sqrt{2nkr/(N+r)}\}$; limiting lists of rays; antisymmetric zero for $2N\le d$; $\delta_N(d)=N^{-1}\log_2\sum_\lambda\dim U_\lambda\le N^{-1}\log_2\binom{N+d^2-1}N$, including the joint $\delta_N(q^n)$. |
| M4d | Two rate infima, Schur lower bound, exponents | applied | $L_N^S\le q_N\le\bar q_N\le E_F$. The minimum essential supremum is $E_F$ for a constant-cost law. Sufficient exponents: $\min\{\log_2r,2\log_2q\}$ and $\log_2r+2\log_2q$. |
| M4e | Centred-window theorem and open questions | applied | Restored on $[1-m,m]$ for both upper densities; one-sided ordinary limits and $L^1$ convergence for every minimiser; limsup versus liminf. The three open questions are in §8. The reflected pair is labelled a boundary-cost example. |
| M5 | Figure 3 interpolation; Figure 4 labels | applied (in part as proposed) | The caption now reads "points give the proved bracket $1-U(p)/2\le b_2\le1-L(p)/2$ … lines connect sampled points", and markers are on every sampled order. **Declined:** the analytic redraw of the bound curves with their kinks. Figures in this project are drawn only from `runs/` data, and the run stores the bracket at the sampled orders, so the markers and caption carry the qualification. Figure 4 labels moved clear of the dashed edge. "Both parties read their permutation types locally, which match." |
| M6 | Numerical scope and provenance | applied | "less than $1.14\times10^{-13}$ for the implemented search objective, which drops Schmidt weights at or below $10^{-13}$ of the largest". The search reports 12–17 seeded starts per order with the file; the qutrit tolerances are $10^{-8}$ and $10^{-9}$, with seeds 13, 37, 71, 103; the Bell seed is 12062026. 183/182 are channel comparisons, not lower bounds on the size of a binding state. $p_T$ is a numerical root of a closed-form equation. FKM numbers are separately optimised upper bounds on the least number of unitaries and the least matrix size. The last of these was mis-stated as "need" during my page trims and is now corrected. Cited numbers are labelled "(cited)". |

## Minor issues

| Item | Verdict | What was done |
|---|---|---|
| Abstract: $F_n$ vs operational rate; "every statement is proved" | applied | The abstract separates $E_F(\rho^{\otimes n})$ from its rate $E_C$ and ends "proved here or cited to its node; conditional, numerical and open claims are marked". |
| "known constructions require very large matrices"; formula vs array | applied | §5 opening and after Prop 12 ("specified by formula, but its array of entries cannot be stored"). |
| Line 313 failed lead; "as the brief expected"; $D_0>1$ | applied | The single-power lead is under "Leads that failed"; the phrase is gone; $D_0>1$ is stated. |
| Even/odd volumes; "at least $g$"; tiny power is a lower bound | applied | |
| "About $4^n$" is sufficient; "unless" needs positive target and joint reader; disc coordinates | applied | "sufficient exponent"; Prop 24's house paragraph uses $(x,z)$ on the disc with $u=\sqrt{x^2+z^2}$. |
| $E_F$ density vs $E_C$ infimum; completion of the span; weak operator closure | applied | |
| Page breaks (isolated "and", Prop 9, Thm 17) | applied | Rechecked every page of the final build. One new defect (display (4.1) split across pp. 19–20) was found and fixed by setting the display on two aligned lines. |

## The two standards

| Item | Verdict | What was done |
|---|---|---|
| Elementary: definitions table, all six rows | applied, mostly | Defined at first use: marginal, Schmidt weights, purification, rank-one measurement, product preparation, binding, channel before Prop 8, unital, purity, information positions, logical Hadamard, Bell input, critical point, soft mode, slack, projective angle, Frobenius norm, active spaces, $S_p$, Hölder range, singlet, relaxation, symmetric power, condensate, $\delta_N$, $\Phi^\pm$, hashing, type measurement, the operational rates, quasi-local algebra, GNS completion and weak operator limits, standard Borel. Names were deleted where shorter: Fekete, Burnside, "Lagrange multiplier", "cross entropy", "Haar" in the text. **Declined:** a few second-tier items where defining them would only lengthen the page and the statement does not use them (for example cyclic representation and semifinite trace; the type table refers to mc-infinite for these). |
| From the Book: §2.2 opening, §7.1 opening, §8 opening, §4.3 as precise sentences | applied | §2.2 opens with the one-plane sentence; §7.1 opens with the equal-spectrum pair; §8 opens with the contributions; §4.3 is the precise paragraph. |
| From the Book: house statements for 9 and 14–15 | applied | §2.4 contrasts the exact house price $2F(|x|)$; §4.2 gives the house $p=2$ example (mc-fluct Statement 4, step 2). |
| From the Book: §2.1 fair mixture before H3; §3.2 two-flag table; §4/§4.1 reorder; §6.1 open with the Bell input; house row for Prop 20 | declined | Page budget. After restoring the results in M4 and the full Theorem 25 proof, the document sits at the 44-page limit with a nearly full last page. These are reorderings, not corrections, and each costs lines. "The smallest example" next to Prop 20 already gives a house instance. |
| Moving provenance into captions | applied in part | Figures 2–4 and the lab table carry their data paths. |

## Data checks

| Item | Verdict | What was done |
|---|---|---|
| Residual $1.1302\times10^{-13}$ | applied | See M6; `numbers.py` §9 prints it. |
| Fig 3 at $d=3,p=4.125$ ($0.00798$ vs $0.00830$) | applied | See M5. |
| Coin source $N=1$: $0.21040209$ | applied | Printed as $0.210402$; `numbers.py` §9. |
| Rotated eigenbasis $0.5683704959$ | applied | See B6. |

## Notes for the advisor

- **Found false:** none.
- **Error introduced by me in round 1 trims, now fixed:** the FKM sizes were said to be "needed". In the source they are upper bounds on the least sizes.
- **Node wording to fix (not mine to edit):**
  - mc-renyi Statement 7 ("entangles the sites … along each leg").
  - mc-infinite Statements 2, 3, 4, 7, 8 ("*Proved here (draft)*" labels).
- **Pipeline (not edited):** an overlong display wrapped across a page break with no build warning. The build reported "0 warning(s)" while the display (4.1) split as "G" / "n(Ψ(t))=…" over pp. 19–20.
- A renderer spacing quirk remains: "√2,a_ij" on p. 23 has no space after the comma. It is cosmetic.
