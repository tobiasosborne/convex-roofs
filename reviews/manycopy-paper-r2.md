# Many copies as a lattice — second review of CR 10

**READY WITH LISTED WORDING.** Ten literal replacements follow. I reviewed revision `843adee` of the paper at checkout `719640e`, its 44-page PDF, its standalone HTML and the [author’s response](manycopy-paper-response.md). Theorem 25’s printed proof now works, including the conditional-tail bound. The remaining numerical counterexample is in Proposition 24(4). The accounts of finite windows and local stability in §8 also exceed the accepted results.

## Disposition of the round-one blockers

The identifiers follow [the first review](manycopy-paper.md). “Partial” means that the main repair is present and the named replacement is still needed in the account.

| Finding | Status | What the revision actually establishes |
|---|---|---|
| B1 · permutation obstruction | Closed | Page 8 requires reference rank at least two, at least three copies, a complete rank-one measurement and invariance of each individual effect. Permutations may relabel outcomes. This is the obstruction in [sh-reference](../nodes/sh-reference.md). |
| B2 · house plane and pure rim | Closed | Page 21 takes a mixed state with $0<c=|x|<1$ and changes phase to $x=c$. The real and imaginary curvatures, global sign and numerical evaluation of one radius are distinct. At a pure rim point the support line has no tangent rays. [mc-fluct, Statement 9](../nodes/mc-fluct.md) |
| B3 · wedge spectrum | Closed | Proposition 14 itself now has precisely $0,\frac12$ times the common factor at $d=3$. The complex multiplicities of $0,\frac12,1$ are $4,4,0$. The $1$ eigenvalue occurs from $d=4$. The finite-order orbit qualification, the $3/256$ radius for $1\le p\le2$, and the infinite-order instability are correct in the statement. W1 and W2 address separate overstatements in the abstract and the paragraph after its proof. [mc-renyi, Statement 9](../nodes/mc-renyi.md) |
| B4 · slack and signed rays | Closed | Proposition 15 and its title specify local instability. On $(1-s)^{1/2}uu\pm s^{1/2}vv$ the plane rise is exactly $2s\log_2 3$. The slack has a negative quadratic coefficient above $p_*$ and a negative term of order $s^{p_*}$ at equality. Half of the replacement mass $1/[4(1-s)]$ on each sign reproduces exactly the removed $uu$ and $vv$ masses. Below $p_*$ there is no claimed global conclusion. [mc-fluct, Statement 4](../nodes/mc-fluct.md) |
| B5 · three limits | Closed | Page 24 fixes the field and volume, removes the field and contact offset and multiplies by $N$ on fixed finite excitations. The one-excitation example costs $1/N$. The copy fluctuation is centred and tested in the product state. The random-channel test first takes $m\to\infty$ at fixed $k,t$, then $k\to\infty$ at fixed $t$. Positivity transfers without identification of the two deficits. [mc-fluct, Statements 6–8](../nodes/mc-fluct.md) |
| B6 · two infima and the individual source | Partial | Proposition 24 correctly bounds both infima. The upper bound uses a particular random-phase law. The tensor-product Bell eigenbasis, the rotated degenerate basis, and the separately interpolated two-boson law all check. The Bell rate is above target exactly for integer $N\ge2$ (W6). [sh-rates-2, Statement 6(vi)–(ix)](../nodes/sh-rates.tex) |
| B7 · ranks, probabilities and references | Closed | House dimensions $9/10$, $16/20$, $25/35$ apply to the mixed interior and become $1/1$ on the rim. Proposition 27 uses $D_0>1$, $1<r<D_0$ for the flat case with kernel, and positive eigenvalue ratios. $D_0=1$ gives scalars. The label space is fixed standard Borel, the memory example has $0<p<1$, and the deterministic rim preparation needs only a one-dimensional reference. [mc-bosons](../nodes/mc-bosons.md) · [mc-infinite](../nodes/mc-infinite.md) |
| B8 · what the quadratic test decides | Partial | Theorem 13 and §4.1 now get the leakage coefficient, $-\sum\nu_i\log_2\nu_i$, the late-opening weight $t^4/4$, and both alternatives for a fixed-$n$ radius right. The general flat nonsquare case and a uniform radius remain open. The two §8 summaries still drop the distinction between second-order nonnegativity and a neighbourhood theorem (W8, W10). [mc-fluct, Statements 2–3a](../nodes/mc-fluct.md) |
| B9 · qutrit trial with separable legs | Closed | Page 29 conditions the saving on $S_p(\Psi_T)<2$. The vector is entangled across the rung cut. Each leg is isotropic with overlap $(d-1)/(2d)$. At $d=3$ the overlap is $1/3$ and the displayed product twirl gives the marginal. At $d\ge4$ the overlap exceeds $1/d$, the maximum for a product pair by Cauchy–Schwarz. This agrees with the corrected node. [mc-renyi, Statement 7 and interpretation](../nodes/mc-renyi.md) |
| B10 · finite values versus limits | Partial | Both new headings and Propositions 22–23 are correct. At zero classical-first value the two joint limits agree. For a Bell input and subexponentially diverging $N$, the joint reading tends to zero and the column reading to one. The repeated-block limit requires growing $N$. The coin introduction still omits this condition (W5). [mc-bosons, Statement 6](../nodes/mc-bosons.md) · [sh-rates-2, Statements 1–2](../nodes/sh-rates.tex) |

## Theorem 25, pages 38–39

I checked the following implications in the printed order against [mc-infinite, Statement 2](../nodes/mc-infinite.md).

1. On a window, convexity gives $F_m\le\mathbb E E_F(\eta_{[1,m]})\le\mathbb E a_m\le mL$. Reverse Fatou applies to the bounded densities and gives the lower bound on their mean upper limit.
2. Independent optimal pure blocks have product barycentre. A splitting of a draw must fix its rank-one restriction on every finite union of complete blocks. Those unions determine the state. At $t_k=k(k+1)/2$ the independent summands have means $F_i$ and lie in $[0,iL]$. Their weighted means tend to $E_C$ and their normalised variance is at most $2(2k+1)L^2/[3k(k+1)]\le4L^2/(3k)$. Chebyshev and summability at $k=j^2$ give almost-sure convergence there. Monotonicity and the ratio of successive square-subsequence lengths fill the gaps. The remaining $O(k)$ sites have vanishing relative length. W7 records the further window-formation conclusion for the very same draw.
3. For each positive-probability event $C$, Proposition 27(1) represents its conditional barycentre by $Q(C)^{1/2}\Omega/\sqrt{\mu(C)}$. It uses the commutant correspondence independently of Theorem 25. Local perturbations of the product reference vector are dense. A unit approximation with support in $[-k,k]$ has the exact product marginal on $[k+1,m]$. Vector-norm error at most $\epsilon$ bounds half trace distance there uniformly over all $m>k$.
4. Subadditivity and the entropy triangle inequality cost at most $kL$ to drop the prefix. Conditional Jensen on the tail gives its formation as a lower bound. Winter’s Corollary 4 with $\delta=\sqrt{\epsilon(2-\epsilon)}$ costs at most $\delta(m-k)L+(1+\delta)h_2(\delta/(1+\delta))$ since the smaller local dimension has log at most $(m-k)L$. Divide by $m$, send $m\to\infty$ at fixed $k$, then send $\epsilon\downarrow0$. Conditional reverse Fatou gives $\mathbb E[\bar s_A\mid C]\ge E_C$. Choosing $C=\{\bar s_A<E_C\}$ proves the almost-sure bound for every decomposition. [Winter, Corollary 4](../refs/winter-2015-tight-continuity-1507.07775/paper.pdf)
5. At a minimiser the upper density equals $E_C$ almost surely. The bounded positive deviations therefore vanish in mean, and $\mathbb E a_m/m\ge F_m/m\ge E_C$ makes the mean negative deviation no greater. This proves convergence in mean absolute error. An ordinary almost-sure limit is established for the constructed law. The general lower-limit question for positive $E_C$ remains open. The paper correctly cites the node as accepted and its obsolete statement labels are gone.

## Statement and attribution checks

| Statements | Reading against the accepted record |
|---|---|
| 1, 2, 3 | The entropy identity, free and product minima, two equality conditions, strict mean-correlation excess, floor bound and regularised limit agree with mc-ladder 1–4. Theorem 2 is explicitly an idea pointing to 2–3. It proves the two minima by concavity, Jensen and independent optimal draws. W9 narrows the ledger's novelty label. |
| 4, 5 | The half-bit sign-first price and house additivity have the correct scope. The swap computation also appears in sh-reference, and the text credits Vidal–Dür–Cirac for the support theorem. |
| 6, 7 | H3 uses uniform subsets, fixed order and a prescribed one-site mean. Mixtures of powers preserve that mean and carry the stated full-trace-norm error. Theorem 7's two supporting planes coincide because their difference kills a spanning set of contact atoms. The fixed-state necessity is credited to Pomeransky. Audenaert–Braunstein formulate the strong inequality. |
| 8, 9 | The four zero-binding mechanisms agree with their sources. The two-qubit assertion retains the referee's two named unchecked inputs, and Fang's dependence is explicit. For the qutrit, the one-copy certificate and the two-copy lower bounds, search and open minimum are distinguished. |
| 10, 11, 12 | The code construction acts on the complement of an information set. Theorem 11 labels its argument an idea and points to mc-meanfield 4 and mc-ladder 5. The local flags, swapped unlike sectors and odd-block floor give exactly the asserted deficit. Proposition 12's implication is proved, its specified channel conditional on Shou–Gorshkov. FKM's two values are separately optimised **upper** bounds on the least sizes meeting their sufficient condition. [Fukuda–King–Moser, definitions preceding (2.15) and Proposition 3](../refs/fukuda-2009-hastings-0905.3697/paper.pdf) |
| 13, 14, 15 | See B2–B5, B8 and W1–W2. The price at $uu$ itself starts at zero and rises. Only the slack goes downhill. The uniform wedge radius formula comes from mc-fluct 5 with integer moment at least two. |
| 16, 17, 18 | The roof inequality uses separate arguments for $p\le1$, finite $p>1$ and $p=\infty$. The invariant-flat reduction and paired wedge spectrum give the minimum as stated (W3–W4 clarify introductory definitions). For 18 the infinite-order value is cited, positivity above $p_T$ is proved, equality of onset with $p_T$ is numerical, and only the lower side of the three-copy candidate is proved. Wang's two claims remain unverified. |
| 19, 20, 21 | Inclusion and equality cases, fixed-occupation sector, sign of the yield difference, dimension error, joint/column bounds and row-mean-preserving approximation agree with mc-bosons 1–5, 7–8. The comparison of multiplicities is credited to Christandl–Mitchison. |
| 22, 23, 24 | The joint limits, column sum, pure crossover, rate ordering and diagonal sufficient exponents have the stated quantifiers. The essential extremes are thresholds for one growing block. A chosen source can attain the target with two bosons at every volume. See B6, B10, W5–W6. |
| 25, 26, 27 | The proof above establishes the printed statement. The bilateral stationary infimum, half-chain pure/mixed distinction and same-spectrum binding/separable examples match mc-infinite 2–7. The correspondence, classification and old value of the cost are credited to their sources. See B7 and W7. |

## The closing judgment

Both quotations on page 44 are the user's words. The second excerpt starts after “in particular,” in the [dated task brief](../waves/wave-06-tasks/mc-largen.md). The statement that this account has yet to meet the user's large-$N$ standard fits the accepted record. Its three reasons need the precise scopes in W10. Theorem 25 contributes an attaining law and a bound for almost every draw, without determining a new value of the cost. The further node was a **draft under second review** in the [DAG at this revision](../dag.md). No result of that draft is used here as a theorem.

There is a counterexample to the literal “every cost built from windows” within this very account. For even $n$, price a ray by the mean entropy per rung over the disjoint two-rung windows $(1,2),(3,4),\ldots$. Its minimum is $F_2/2$: each pair marginal averages to $\rho^{\otimes2}$, so convexity of formation and $E_F\le S(A)$ give the lower bound, and independent optimal pair preparations attain it. Theorem 11 supplies a state with $F_2/2<E_F$. Uniformly sampling a fixed-size subset, as in mc-meanfield 3, is a different cost.

## Changes the author declined

| Proposed change | Does declining it leave a misleading claim? |
|---|---|
| Put the fair mixture before H3 in §2.1 | No. H3 states the mean constraint and the comparison class before the example. |
| Add the two-flag table in §3.2 | No. All four sectors and probabilities are printed in the idea for Theorem 11. |
| Reorder §4.1 | No. The leakage is defined before the expansion and Theorem 13 separates its conclusions. |
| Lead §6.1 with the Bell input | No. Proposition 22 identifies each reader and limit. W5 concerns the introduction to the following subsection. |
| Add a house row to Proposition 20 | No. The nearby two-Bell-pair example already compares $1/3$ with $5/24$ per row, and Proposition 20 gives the operator inequality. |
| Replot Figure 3 analytically | No. Both extrema of the two shaded bands have markers at the sampled orders, the lower series are marked, and the caption calls lines and band edges joins. At $d=3,p=4.125$ the interpolated top is $0.00798149$ while the analytic bound is $0.00830075$. A certified intermediate value is no longer claimed. |

The retained specialist terminology in the type discussion also leaves its conclusions intact. The different issue in W4 is a definition whose literal text excludes every unitary action.

## Build and independent checks

- I rendered and inspected pages 1–44. The two-line expansion is wholly on page 19. The four figures and captions, continued ledger, and proof endings are legible with no clipped figure or split display. No extracted word extended beyond the alternating text margins by more than two points. The tight comma after the radical on page 23 is cosmetic.
- The author's [number check](../scratch/manycopy-paper/numbers.py) reproduced [the saved output](../scratch/manycopy-paper/numbers.out) byte for byte. The independent [figure audit](../scratch/review-manycopy-paper/r2/audit.out) recomputed all plotted series, including the 11 coin sample sizes, all four laboratory lower curves and both upper series (46 sample entries per dimension), the six threshold-table rows and all five dial rotations. Both new SVGs regenerated byte for byte in memory. The qutrit leg's explicit 12-product mixture agrees to $1.12\times10^{-16}$ in maximum entry error.
- I also rebuilt the correlated two-boson matrices from the Bell and chord rays. The Bell fraction solving the interpolation is $0.5788810946308$. Tensoring preserves the target for $n=1,2,3$; rotating the two equal-eigenvalue words at $n=N=2$ changes $0.5943609378$ to $0.5683704959$. [Independent endpoint check](../scratch/review-manycopy-paper/r2/endpoint.out)
- All 162 tests for the seven accepted node suites passed. The requested `node print/check/single.mjs print/out/artifacts/manycopy-paper.html` passed rules 1–9, including 360/390/1280-pixel light layouts and 360-pixel dark. These checks cover the supplied build. Pagination after the listed replacements remains to be verified on the author's next build. The numerical search checks concern stored results; they do not prove global optimality or independently verify the external preprints. [Node tests](../scratch/review-manycopy-paper/r2/tests.txt) · [HTML check](../scratch/review-manycopy-paper/r2/single.txt)

## Exact replacements

Each old string below occurs exactly once in the reviewed Markdown. All ten ranges are disjoint.

### W1. Abstract, p. 2 (source line 18)

The zero modes in Proposition 14 give distinct rays of the same cost arbitrarily near the product. The qualification also excludes the unstable infinite order.

Old string

```text
in a Rényi laboratory it stays a strict
local minimum while binding sets in by a jump (numerically), and elsewhere a smooth cost goes soft.
```

New string

```text
in the Rényi laboratory the product stays a strict local minimum modulo its orbit at every finite
order, while numerics indicate a jump to a different minimiser. Elsewhere a smooth cost goes soft.
```

### W2. After Proposition 14, p. 23 (source line 717)

The moment proof requires integer $k\ge2$. At $k=1$ the polynomial $1-\operatorname{Tr}\sigma$ is identically zero, so the formula does not supply the advertised $3/16$ radius. The wedge sum as printed has norm $\sqrt{\binom d2}$, and the six-decimal crossings are rounded.

Old string

```text
the normalised *pairing vector* $\sum_{i<j}a_{ij}\otimes a_{ij}$ costs less than
two bits above orders $4.782311$, $3.397945$, $2.934649$, $2.702437$ at $d=3,4,5,6$
(`runs/mc-fluct/checks.json`; the laboratory's trial vector, @sec-renyi). So binding cannot start
softly here at any finite order: the radius is uniform for $1\le p\le k$ at each integer $k$
```

New string

```text
the *pairing vector* proportional to $\sum_{i<j}a_{ij}\otimes a_{ij}$ drops below two
bits above the crossings $p_T(d)\approx4.782311,3.397945,2.934649,2.702437$ for $d=3,4,5,6$
(`runs/mc-fluct/checks.json` and @sec-renyi). The exclusion radius is uniform for $1\le p\le k$ at each integer $k\ge2$
```

### W3. Opening of §5, p. 25 (source line 777)

Section 3.2 gets the Fukuda–King–Moser inequalities right. Keep the introductory claim about the constructions. Only infinite order literally depends on the largest weight alone. At any finite positive order a redistribution of the remaining positive weights can change the entropy.

Old string

```text
Every known binding state for formation needs very large matrices: their dimensions can be written
down (@sec-hastings), and conditionally one state by formula, but not their arrays of entries. To
watch mean field fail on a small ladder, change the price. The *Rényi entropy* of order $p\in(0,\infty]$
of a probability vector $q$ is $H_p(q)=\log_2(\sum_iq_i^p)/(1-p)$, Shannon's at $p=1$ and
$H_\infty(q)=-\log_2\max_iq_i$; large $p$ sees only the largest weight.
```

New string

```text
The known formation counterexamples use very large matrices (@sec-hastings). Proposition 12
conditionally specifies one by formula. To watch mean field fail on a small ladder, change the price.
The *Rényi entropy* of order $p\in(0,\infty]$ of a probability vector $q$ is
$H_p(q)=\log_2(\sum_iq_i^p)/(1-p)$ for finite $p\ne1$, Shannon's at $p=1$, and
$H_\infty(q)=-\log_2\max_iq_i$.
```

### W4. Irreducibility before Theorem 17, p. 26 (source line 810)

Every linear action preserves the zero subspace. This corrects the definition used in the theorem.

Old string

```text
if it maps no proper
subspace into itself
```

New string

```text
if it leaves no nonzero proper subspace invariant
```

### W5. Coin example opening §6.2, pp. 33–34 (source line 1074)

Proposition 23 now names both limits, but the introduction still promises about half a Bell pair from repetitions alone. At $N=1$ even infinitely many repetitions give only $0.21040209$ per pair. The single-block assertions concern a growing sequence.

Old string

```text
Given many independent blocks, Alice and Bob can distil about
half a Bell pair per pair. Given a single block, they do not know which state they got: a guaranteed
yield is $0$, and a preparation that must be right in both cases costs $1$. The three numbers
$0,\tfrac12,1$ are the least, the mean and the largest entanglement that the source draws, and that
holds for every source and every operational rate
```

New string

```text
For independent repetitions the distillation rate per pair tends to $\tfrac12$ as $N$ grows.
For one growing block the distillation supremum is $0$ and the preparation infimum is $1$. These
are the minimum and maximum drawn entropies for this coin. For a general fixed law the two
one-block thresholds are its essential extremes, and the repeated-block rates tend to its mean
```

### W6. Proposition 24(4), p. 36 (source line 1138)

The target is $0.3545789027$. The formula gives $0.1887218755$ at $N=1$, $0.5943609378$ at $N=2$, and increases with $N$. The accepted Statement 6(ix) makes the above-target comparison at two bosons.

Old string

```text
The Bell-product source (the tensor-product eigenbasis of $\Phi^\pm=(|00\rangle\pm|11\rangle)/\sqrt2$,
   each word drawn with its eigenvalue) gives $1-h_2(\tfrac14)/N$ for all $n,N$, above the target.
```

New string

```text
The Bell-product source draws each word of $\Phi^\pm=(|00\rangle\pm|11\rangle)/\sqrt2$ in
   the tensor-product eigenbasis with its eigenvalue as probability. Its distillation rate is
   $1-h_2(\tfrac14)/N$ for all $n,N$, below the target at $N=1$ and above it for $N\ge2$.
```

### W7. Theorem 25, growing-block proof, p. 38 (source line 1217)

The proof as printed proves all claims in Theorem 25. This restores a further conclusion requested in M4e and claimed in the response. The article explicitly mentions both costs for centred windows only. Every pure decomposition of a window retains its pure completed-block factor.

Old string

```text
An unfinished block
adds at most $(k+1)L$.
```

New string

```text
The completed pure blocks factor from the unfinished block, whose Alice entropy and formation
are each between $0$ and $(k+1)L$. Thus on these one-sided windows both costs divided by $m$ tend to
$E_C$ almost surely.
```

### W8. Contributions at the start of §8, p. 42 (source line 1337)

Theorem 13(1) proves second-order nonnegativity generally. A neighbourhood excluding cheaper rays requires the extra alternatives in 13(2).

Old string

```text
local stability at each fixed number of copies
```

New string

```text
absence of downhill quadratic directions at each fixed number of copies
```

### W9. First row of the ledger in §8, p. 42 (source line 1347)

The row otherwise labels all three statements new apart from the value of the cost. The product upper bound, subadditivity, and the reformulation of additivity in Proposition 3 are standard; the strict saving and equality tests arise from the ladder analysis.

Old string

```text
proved, new ($E_C$ old)
```

New string

```text
proved; ladder reading and equality cases new
```

### W10. Final paragraph of §8, p. 44 (source line 1405)

The accepted results specify the averaging, the class of costs and the strength of the stability test. The status given here is the one at the reviewed revision. The user’s quotation and the judgment against that bar stand.

Old string

```text
Mean field with a rate is exact for every cost built from
windows of a fixed number of rungs (Proposition 6, and the truncated cost after Proposition 10), and
such costs are blind to binding. Local stability is proved at each fixed number of copies, with
nothing uniform in that number (Theorem 13). The infinite-volume formula (Theorem 25) restates $E_C$
and gives no value of it. The work continues in `nodes/mc-largen.md`, which is open.
```

New string

```text
Proposition 6 controls uniformly averaged fixed-order linear interactions by mixtures of powers.
The fixed-size random-subset entropy after Proposition 10 tends at its minimum to $E_F$, even
when $E_C<E_F$. Theorem 13 excludes downhill quadratic directions at fixed $n$; its exclusion
angle needs extra hypotheses and has no proved uniform bound. Theorem 25 adds an attaining
preparation and an almost-sure bound without computing a new value of $E_C$. The large-$N$
question continues in `nodes/mc-largen.md`, a draft under review at this revision.
```

