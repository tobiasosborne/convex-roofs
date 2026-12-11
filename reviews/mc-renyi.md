# Review of mc-renyi — round 1

Reviewer: GPT-6.2 Astra  
Verdict: **FIX NEEDED**

## Blockers

1. **The product is locally unstable at infinite order.** The grid in Statement 10(ii)(a) includes infinity. The opening, Statement 9's title, the proposed user sentence and the JSON header also allow the reader to take that endpoint. In any $d\ge3$, write $e_{ij}=(|ij\rangle-|ji\rangle)/\sqrt2$ and take

   $$
   \psi(t)=\frac{e_{01}^{\otimes2}+t e_{02}^{\otimes2}+t e_{12}^{\otimes2}}{\sqrt{1+2t^2}} .
   $$

   On the three leg indices $00,11,22$, the numerator's coefficient matrix is one half of a symmetric matrix with zero diagonal and off-diagonal entries $1,t,t$. The characteristic polynomial of that zero-diagonal matrix before the factor $1/2$ is $z^3-(1+2t^2)z-2t^2$. At $z=\sqrt{1+2t^2}$ it is negative for every $t>0$. The normalized state's largest Schmidt probability therefore exceeds $1/4$, arbitrarily close to the product. At $t=0.01$ the cost is 1.99971160518827 bits. Restrict the stiffness theorem to **finite** $1<p<\infty$, modulo the orbit. Its finite limit as $p\to\infty$ is valid. At $d=3$ the finite-order quadratic form has only eigenvalues 0 and 1 in Statement 9's normalization, since $\Lambda^2(R)=0$. The code already returns a null Hessian field at infinity. [mc-fluct, Statement 5](../nodes/mc-fluct.md#p5-s3)

2. **The exported intervals exclude an exactly known answer.** At $d=3,p=0.75$, both ends of the reported binding interval are $5.46229728115577\times10^{-14}$. The certificate proves the answer is **zero**. In `run_twocopy.py`, `up=min(best,2,trial_val)` takes a floating search undershoot, then `min(lo,up)` moves the rigorous endpoint to it. Three-copy output uses the same construction. Use the analytic product/trial costs for the witness bound, the proven inequalities for the opposite bound and analytic identities for exact rows. Keep the floating search result in its own field. Display rounded bounds outward, or label the displayed numbers as approximations. Table 3 takes the **maximum** signed residual, which hides a winning negative residual. Across all six files the largest absolute discrepancy is $1.0443\times10^{-12}$, at $d=8,p=0.75$, just beyond the stated tolerance. Recompute the maximum absolute residual and the most negative residual. A regression test should read the delivered JSON and check exact rows, including the qutrit row above. [Two-copy qutrit data](../runs/mc-renyi/twocopy_d3.json) · [interval exporter](../src/mc-renyi/run_twocopy.py)

3. **The full house symmetry group is irreducible.** Immediately after Statement 3, the phases force a commuting operator to be diagonal on span{00,11}. The local unitary $X\otimes X$ preserves the same support and interchanges its basis vectors, forcing the diagonal entries to agree. The unique invariant state is the flat state, with roof zero. The segment in the node belongs to the subgroup of diagonal phases. Name that subgroup or use the full group to illustrate the lemma. The lemma and its antisymmetric application are correct.

## Major issues

1. **The free-part minimum is exactly $nR_p(\rho)$ for every order and every target.** Statement 2(b)'s proof for product preparations already works with correlated labels. The unrestricted free-part question in 2(d) has a short proof too. For a rung state $\tau$ write $\sigma=\operatorname{Tr}_B\tau$. For any Hermitian $H$, there is a pure decomposition of $\tau$ in which every atom has expectation $h=\operatorname{Tr}\tau H$. Diagonalize $\sqrt\tau(H-hI)\sqrt\tau$ on the support. In the discrete Fourier basis of that eigenbasis, each diagonal entry is the mean of its eigenvalues, zero. The vectors $\sqrt\tau|j\rangle$, normalized with their squared norms as probabilities, give the desired ensemble. For real states one can instead obtain a real zero-diagonal basis by successively taking a unit vector of zero expectation in the remaining traceless compression.

   For $1<p<\infty$ take $H=\sigma^{p-1}\otimes I$. Each atom's Alice marginal $\beta$ satisfies $\operatorname{Tr}\beta\sigma^{p-1}=\operatorname{Tr}\sigma^p$. The matrix Hölder inequality gives $\|\beta\|_p\ge\|\sigma\|_p$, so $S_p(\beta)\le S_p(\sigma)$. Equivalently, apply scalar Hölder in the eigenbasis of $\sigma$, then use Jensen to bound the sum of the $p$-th powers of the diagonal entries of $\beta$ by $\operatorname{Tr}\beta^p$. At infinity take $H=|v\rangle\langle v|\otimes I$ for a top eigenvector of $\sigma$. Hence $R_p(\tau)\le S_p(\sigma)$. Convexity of the roof gives the free-part lower bound on each rung and independent optimal preparations attain its sum. Together with 2(d)'s concavity proof for $p\le1$, this settles the question. The sign of $T_p$ can still be negative.

2. **The infinite-order value is an established result.** Statement 6 and its equality argument are correct for the laboratory $d\ge3$. The two-copy relative entropy of entanglement in Vollbrecht–Werner, Eqs. (69)–(71) and the minimum argument immediately following, is the same $-\log_2[(d-1)/(2d)]$. CSW's proof of Corollary 3, §V, explicitly identifies that relative entropy with the negative logarithm of the maximal product overlap with the support projector, for all $n$. Both sources are already in the node. More directly, Zhu–Chen–Hayashi Eq. (66) gives $d^{-N}\binom dN$ for the two-copy overlap. Set their particle count $N=2$. Their Proposition 21 and Eq. (70) give the entanglement value and credit Vollbrecht–Werner. Keep the short proof and replace the novelty claims at lines 251 and 325. [Vollbrecht–Werner](../refs/vollbrecht-2001-symmetry-quant-ph-0010095/paper.pdf) · [CSW](../refs/christandl-2009-antisymmetric-0910.4151/paper.pdf) · [Zhu–Chen–Hayashi](https://arxiv.org/pdf/1002.2511)

3. **The factor of two is in the printed CSW paper. The node's row is correct for every $d\ge3$.** I read Eq. (15) on PDF page 11 and Lemmas 17–18 on PDF page 21. Eq. (15) prints half of the node's second row. Lemma 18 additionally prints a minus in its last entry where Eq. (15) prints a plus. Correcting only the second row in the LP while leaving its complement untouched would give the wrong third row.

   Here is a dimension-independent check. Write $D=P_-\otimes P_-$, acting on two replicas of a single rung in the CSW calculation. Put $Kx=D(x_{AA'}\otimes\Phi_{BB'})$ for the normalized Bell vector $\Phi$. Expanding the two swaps gives

   $$
   K^\dagger K=\tfrac{d-2}{4d}I+\tfrac14|\Phi\rangle\langle\Phi|.
   $$

   On traceless matrices, identified with vectors orthogonal to $\Phi$, $K$ is a scaled isometry. The adjoint-sector projector is therefore $Q=[4d/(d-2)]K(I-|\Phi\rangle\langle\Phi|)K^\dagger$, of rank $d^2-1$. Lemma 17 prints $2d/(d-2)$, yielding half a projector. For a normalized sector state $\rho_y$ let $t_y=(-1,1/2,0)_y$ be its mean single swap and $s_y=(1,1,-1)_y$ its double swap. Transposing one replica takes the Bell projector to swap divided by $d$, so the true row is

   $$
   \operatorname{Tr}(\rho_y^\Gamma Q)=\frac4{d-2}\left(t_y-\frac{s_y}{d}\right).
   $$

   The first row is $2s_y/[d(d-1)]$, and the last is one minus their sum. At $d=3$ omit the absent column and last row. This supplies the proof missing for $d=6,7,8$, where the author's table comparison was floating point. The printed inequalities can be weaker since half of the correct $Q$ row has moved into its complement. Describe the data as the **corrected** program. A feasible dual proves an upper bound. Calling its objective the exact LP optimum also requires a matching feasible primal. I recovered and checked rational primals for all 18 cases. [Printed Eq. (15)](../scratch/review-mc-renyi/csw-eq15.png) · [printed Lemma 17](../scratch/review-mc-renyi/csw-lemma17.png) · [independent primals](../scratch/review-mc-renyi/checks-results.json)

4. **More of the qutrit curve can be labeled exact.** The node leaves $2<p<p_T(3)$ open. For **two** qutrit rungs, $m_2(p,3)=2$ through $p=4$. In the oriented wedge basis $\Lambda^2 U=(\det U)\bar U$, so independent rung unitaries allow diagonal wedge coefficients $a,b,c\ge0$, with $a^2+b^2+c^2=1$. Write $x=a^2,y=b^2,z=c^2$, $u=xy+yz+zx$, $v=xyz$. Twice the leg amplitude on $00,11,22$ is a zero-diagonal matrix $D_0$ with off-diagonal entries $a,b,c$. Its six other singular values (for twice the amplitude) are $a,a,b,b,c,c$. The characteristic polynomial of $D_0$ is $z'^3-z'-2abc$, so $\operatorname{Tr}D_0^8=2+32v$. Consequently

   $$
   4^4\operatorname{Tr}\sigma^4=2+32v+2(x^4+y^4+z^4)=4-8u+4u^2+40v\le4 .
   $$

   Indeed $u\le1/3$, $9v\le u$ by $1/x+1/y+1/z\ge9$ (boundary by continuity), and the inequality is strict unless $u=0$. The product attains equality. Entropy monotonicity finishes the proof. Thus the qutrit rows at $p=3,4$ can display $[0,0]$, and the fourth moment improves finite-order bounds above 4. This argument concerns two copies. The all-copy $p\le2$ result is older: Matsumoto–Yura Lemma 3 already bounds *purity* by $2^{-n}$ at $d=3$, beyond the wording “for $p=1$” at line 320. CSW Corollary 10 gives the entropy conclusion via that purity floor. [Matsumoto–Yura](../refs/matsumoto-2003-antisymmetric-cost-quant-ph-0306009/paper.pdf)

5. **Update the strength and provenance of the remaining claims.** Two December 2026 manuscripts bear directly on the “open” labels. Ximing Wang's *The antisymmetric Werner state costs one ebit in every dimension*, Theorem 1, claims maximum reduced purity $2^{-n}$ for arbitrary products of antisymmetric supports. Its hypotheses include identical rungs, so it would give $m_n(p,d)=n$ for **every** $p\le2$ and every $d$ here. His *Exact tensor powers of the qutrit determinant*, Theorem 1, claims $\nu_\infty(\Phi^{\otimes(2m+1)})=3^{-m}/2$ for the qutrit Werner–Holevo channel. At three copies it gives $m_3(\infty,3)=\log_2 6$. I checked the statements in the tagged primary PDFs and their applicability. Both are unrefereed and I did not validate the full proofs. Label these as external claims pending verification. I retained copies of both primary PDFs in the review scratch directory. The local certificates are independently valid. Neither manuscript, as applied here, determines the full finite-order onset. [All-dimensions release](https://github.com/vexpaer/justsomepaper/tree/antisymmetric-ququart-exact-cost-v1.10.0/papers/antisymmetric-ququart-exact-cost/all-dimensions) · [qutrit release](https://github.com/vexpaer/justsomepaper/tree/qutrit-werner-holevo-all-tensor-powers-v1.0.0/papers/qutrit-werner-holevo-all-tensor-powers)

6. **Local and global transitions require distinct evidence.** Finite-$p$ curvature agrees with `mc-fluct` Statement 5. For tangent leg amplitude $Y$ the occupied-to-occupied block vanishes by antisymmetry. Eliminating the rank-four occupied block of the density matrix gives total new weight $t^2\ell+O(t^3)$, $\ell=\|P_K Y P_K^B\|_F^2$. The old four probabilities have no linear shift and their shifts sum to $-t^2\ell+O(t^3)$. Thus the entropy coefficient is $p\ell/[(p-1)\ln2]$. Counting entries of a normalized wedge pair surviving the two kernel projections gives fractions 0, $1/2$ or 1. The zero directions are exactly the rotations of the two occupied planes, of real dimension $8(d-2)$. Doubling the coefficient gives the stated least normal **second derivative**. See blocker 1 for the missing mode at $d=3$ and the infinite-order exception.

   The node calls uniform strictness a sketch for $1<p<2$ and for $p\le1$. It can close this directly. Fix an integer $k\ge\max(2,p)$ with finite $p$. At a nearest point of the compact product orbit, the displacement is normal. The polynomial $4^{1-k}-\operatorname{Tr}\sigma^k$ has strictly positive normal quadratic term, uniformly by compactness, with uniformly bounded higher terms. Hence $S_k>2$ in a punctured normal neighborhood, and $S_p\ge S_k$. This works simultaneously for bounded orders and does not assert a finite Hessian at $p\le1$. It proves that cheaper vectors cannot approach the product continuously at a finite onset. The actual equality $p^*=p_T$, the identity of the other global branch, and its overlap immediately after onset are numerical. Exactly at $p_T$ the two candidates tie. Continuity means $p^*$ is the **infimum** of the strictly binding orders. Correct the opening, Statement 10 and the explainer sentence.

   The trial Hessian code drops every eigenvalue of magnitude below $10^{-6}$, including physical modes that vanish at the crossing. At $d=4,p=2$ it reports 30 zeros and a “least nonzero” of 1.442695, whereas the orbit has 15 zero directions and the least normal curvature is approximately zero. At $d=3,p=3$ it finds 16 zeros versus 8 orbit directions. Project out the *known orbit* before taking the least eigenvalue. My independently projected roots were 3.00000000027 and 2.00000000012, respectively. These support the quoted four decimals. Gour–Friedland's von Neumann theorem is unnecessary for this calculation. Gour–Kemp's finite Rényi Theorem 1 provides closer context, but assumes at least one nondegenerate one-copy minimum, whereas both wedges have orbit zero modes here. [Gour–Kemp, Theorem 1](../refs/gour-2016-local-renyi-1601.00982/paper.pdf) · [mc-fluct, Statement 5](../nodes/mc-fluct.md#p5-s3)

7. **Three-copy evidence and data provenance.** The rigorous inequality $b_3\ge(2/3)b_2$ follows by tensoring an actual two-copy minimizer with a one-copy minimizer. Tensoring the *trial* with a single gives $S_p(\Psi_T)+1$. The stored candidate uses $1+\min(2,S_p(\Psi_T))$, whose equality to $1+m_2$ is generally conjectural. Fix line 392 and the table headings. In `placed_trial`, inverse-transposing the three-cycle makes `single0` and `single1` identical. Their vector difference has norm zero at both dimensions. There are four structured calls and three distinct initial vectors including the product. Correct the permutation and test which site is the single. At $d=4,p=3.5$ all five of the author's random starts missed 2.977107999584. My independent search reached it from 4/24 fresh Gaussian starts and all 24 perturbed pair starts. This supports an achieved cost. Equality of global minima at three copies, or a decrease in true per-site binding, cannot be deduced from it. [Three-copy generator](../src/mc-renyi/run_threecopy.py) · [independent runs](../scratch/review-mc-renyi/three-results.json)

8. **Numerical domain and elementary exposition.** The advertised order domain includes finite orders where the evaluator fails on closed-form states. On the exact qutrit product, `search.objective` gives 2.1640425613 at $p=1+2^{-52}$ and raises a logarithm-domain error at $p=1024$. At the former order `trial_cost_closed` gives 2 instead of about 2.918296. Use normalized log-power sums, an expansion or `expm1`/`log1p` near one, and test the analytic products there. `core.to_tensor([1],2,0)` also accepts zero copies. Enforce the advertised dimension checks at supported entry points. Section 8 needs a definition of twirling, of the replica cut and partial transpose, and a worked LP inequality to explain what the rational number guarantees. Define Haar averaging as uniform group averaging, an orbit as the states obtained by the allowed unitaries, and the trial spinodal as its local-stability crossing. Say that `best_vectors.re/im` are **flat** lists reshaped to $k\times k$ in row-major order. Those saved vectors come from rerunning the winning analytic candidate, independently of the winning search iterate. These details matter to an interactive reader. [Run format](../runs/mc-renyi/README.md)

## Minor issues and nits

- Statement 1 holds for an infimum on any nonempty set. A minimum requires attainment. $H_1=-\varphi'(1)$ in the proof.
- In Statement 4(d) explain why a mixed channel input cannot be better. For $p>1$ use convexity of the Schatten norm, including the operator norm at infinity. For $p\le1$ use concavity of the entropy. The numeric range in Statement 5 fills the whole interval by continuity along simple block-diagonal wedges with prescribed $t$.
- A fixed $p\ne1$ counterexample to subadditivity can always be made on two binary rungs. Start from the product of two identical nonuniform, full-support binary laws, and perturb its four probabilities by $\delta(1,-1,-1,1)$. Marginals stay fixed. For finite $p\ne1$ the first derivative of the power sum is $p(q^{p-1}-(1-q)^{p-1})^2\ne0$. Choose the sign increasing joint entropy. At infinity decrease the unique largest entry. This supplies the universal quantifier if intended by Statement 2(c).
- For Statement 8(iv)'s LP inequality $\zeta_2(d)>1/4$ beyond tabled dimensions, the pure $22,22$ distribution has all PPT constraints strictly positive for $d\ge4$, since every entry of the corrected $22$ column is positive. Shift a sufficiently small mass to $1111,1111$ to improve its LP objective.
- The eight random “normal” kicks in Table 4 are generated from the full ray-tangent basis, which includes orbit tangents. The designated minimum-eigenvector finite difference is transverse. Escape the two unescaped vertical bars in Table 4's header.

## The two standards

The one-line group average, the marginal argument for product preparations and the two-swap proof of the infinite-order bound are natural and short. On the flat support one can average independent basis phases and permutations on each rung to obtain the flat state directly. The equal-expectation ensemble in major 1 gives the general free-part statement on the same footing. The elementary exposition breaks at the replica calculation. A reader who follows the singlet example should be able to follow a certificate without already knowing representation theory. At $d=3,n=2$, the only allowed strings are $22,22$ and $211,211$. Their purity coefficients are $1/4$ and zero, and their probabilities sum to one. The stored four dual multipliers are all zero. The product saturates $1/4$. This is an exact certificate a reader can verify on the page.

## Checked

- **Statements 1–5.** The chord argument, mean-field equality, orbit preparation, one-copy bounds and laboratory free-part bound check with the qualifications above. Commutation with diagonal phases and permutations forces a scalar on the wedge. In a product commutant, take matrix entries in all but one factor, use one-factor irreducibility, and repeat. The two-copy and all-copy roof reduction follows. The antiunitary pairing of a skew matrix gives $1+H_p(t)$. At $d=2,3$ it is identically one. At $d=4$ the two disjoint singlets realize the upper endpoint two. In the stated house distribution the joint entropy is $\log_2 3$; $T_3=0$, $T_4=-0.0834$ bits, and $T_\infty=\log_2(3/4)$. Strict decrease of the binary entropy in order gives exactly the claimed $p>3$ sign.
- **Statements 6–8.** For unit leg matrices $X,Y$, the squared product projection is $[1+c-\|X^\dagger Y\|_F^2-\|XY^\dagger\|_F^2]/4$, where $c=|\operatorname{Tr}X^\dagger Y|^2$. Each subtraction is at least $c/d$ by Cauchy–Schwarz, and $c\le1$. The choice $X=Y=I/\sqrt d$ attains $(d-1)/(2d)$. Thus the brief's singular-value lead works for fixed input and the optimization requires this additional argument. For $p=2,d\ge4$, the compressed swap has eigenvalue $-1$ on the nonempty four-form sector. Two such sectors give $+1$ even on the symmetric replica subspace, whereas $\operatorname{Tr}\sigma^2\le\lambda_{\max}\le(d-1)/(2d)<1$ for physical vectors. The brief's unrestricted largest-eigenvalue recipe therefore fails.
- **Trial vector and thresholds.** Its leg matrix is $(d|\Phi\rangle\langle\Phi|-F)/(2\sqrt{k})$. Squaring gives one probability $(d-1)/(2d)$ and $d^2-1$ copies of $1/[2d(d-1)]$. The spectrum is full and its top simple at $d\ge3$, so the criticality argument covers infinity at the trial. A candidate with rung coefficient matrix $I/\sqrt{k}$ has squared product overlap $1/k$ by its singular values. Its finite-order crossing is unique by strict monotonicity, $S_2>2>S_\infty$. My six roots are 4.7823112402, 3.3979451877, 2.9346488241, 2.7024366259, 2.5628716224 and 2.4697046737. Werner–Holevo Eqs. (11)–(13) give 4.7823 for the qutrit trial and report the change of optimum from plots. Grudka et al. Prop. 1, Lemma 1 and Eqs. (5)–(12) give the one-copy bound and sufficient condition, and §III reports numerical pairing at infinity. The strict comparison of $p_T$ and $p_G$ holds. Vollbrecht–Werner Eqs. (38)–(41) are the general roof reduction. Hayden–Winter Theorem III.4 and Cubitt et al. Theorem 1 concern other channels, as indicated in the node. [Werner–Holevo](../refs/werner-2002-counterexample-quant-ph-0203003/paper.pdf) · [Grudka et al.](../refs/grudka-2009-renyi-counterexamples-0911.2515/paper.pdf)
- **Independent two-copy search.** The new code scatters each coefficient into four signed leg entries and differentiates an SVD, using full BFGS. Each $d=3,4$ had 80 starts at each of $1,1.5,2,p_T\pm0.12,p_T\pm0.002,6,\infty$, totaling **1,440**. Seeds are $113119+1000d+i$ for zero-based order index $i$. Equal numbers of starts were complex Gaussian, noisy diagonal, noisy random low rank, and noisy product/trial mixtures. The best cost at each order agreed with the two-candidate envelope within $1.6\times10^{-15}$ bits. At $d=4,p_T-0.002$, 49/80 ended near unit product overlap, 31/80 near $1/6$. At $p_T+0.002$ the counts were 47 and 33, but the latter group won, at 1.999534951075 bits. For $d=3$ the corresponding counts were 47/33 and 45/35. Separate infinite-order runs gave 1.584962500721, 1.415037499279 and 1.321928094887 bits for $d=3,4,5$, with 24 starts in the last dimension. The search did not find a cheaper vector. It does not certify candidate optimality or exclude a narrow intermediate branch. I audited the author's 300 rows and re-evaluated all 24 stored witness vectors, with maximum cost discrepancy $1.2\times10^{-15}$. I did not independently repeat the finite-order search for $d=5,6,7,8$. [Code](../scratch/review-mc-renyi/search.py) · [per-start records](../scratch/review-mc-renyi/search-results.json)
- **Stability and other displayed numbers.** Direct $d=3,4,5$ matrix SVDs at step 0.0004 give least-direction curvature 1.923592929 at $p=4$, against 1.923593388. On $e_{02}^{\otimes2}$, the probabilities occur in pairs $1/4,1/[4(1+h^2)],h^2/[4(1+h^2)]$; 55-digit differences at $h=10^{-8}$ give 4.328085094 and 2.885390082 at $p=1.5,2$. At $p=1.25$ the error is $5.8\times10^{-4}$, consistent with the slowly vanishing $h^{2p-2}$ term. At $d=4,p=6$ the trial costs 1.698036855194 bits, its single sites cost 2 each, its $T_p$ is 2.301963144806, and its pair-plus-single costs 2.698036855194. The $d=7$ first detected grid order 2.5629 really is slightly above the root 2.5628716224. These checks cover Tables 1–8 alongside the certificate, threshold and three-copy checks above. [Independent checks](../scratch/review-mc-renyi/checks.py) · [values](../scratch/review-mc-renyi/checks-results.json)
- **Tests and certificates.** From the repository root, `bin/light -- .venv/bin/python -B -m pytest -p no:cacheprovider -q test/mc-renyi` passed **42/42**. `bin/light -- .venv/bin/python -B src/mc-renyi/check_certificate.py runs/mc-renyi/ppt_lp.json` passed all 18 duals and the three integer-matrix table checks. The checker imports only the standard library and NumPy, with no solver or project imports. My check builds the constraints on ordered strings, derives their entries from swaps, symmetrizes the stored duals, and verifies both sides in rational arithmetic. At $d=4,n=2$, for example, primal masses $1/51$ on $1111,1111$ and $50/51$ on $22,22$ attain the relaxed value $9/34$. Each scratch script gives its reproduction command. I rechecked the three-copy search only at the sensitive $d=4,p=3.5$ point. [Three-copy check](../scratch/review-mc-renyi/three.py)

**Scratch deliverables.** The independent programs are [search.py](../scratch/review-mc-renyi/search.py), [checks.py](../scratch/review-mc-renyi/checks.py) and [three.py](../scratch/review-mc-renyi/three.py). Their outputs are [search-results.json](../scratch/review-mc-renyi/search-results.json), [checks-results.json](../scratch/review-mc-renyi/checks-results.json) and [three-results.json](../scratch/review-mc-renyi/three-results.json). The two rendered CSW pages are [csw-eq15.png](../scratch/review-mc-renyi/csw-eq15.png) and [csw-lemma17.png](../scratch/review-mc-renyi/csw-lemma17.png). The additional primary sources read locally are [Zhu–Chen–Hayashi](../scratch/review-mc-renyi/zhu.pdf), [Wang on purity](../scratch/review-mc-renyi/wang-cost.pdf) and [Wang on the qutrit channel](../scratch/review-mc-renyi/wang-qutrit.pdf).

## Round 2

The normalized moment in Statement 9 is a rational function of the perturbation parameter. Its numerator is polynomial. The uniform strict-minimum proof goes through with that correction. Statement 10 still calls the onset a *least* strictly binding order, although continuity rules out such a least order. The three-copy comparison also needs the hypothesis that the three-copy witness attains the three-copy minimum. Exact replacements and the data audit follow.

**Verdict — ACCEPT WITH LISTED WORDING.** The product-orbit theorem, the analytic bounds and the corrected relaxation survive review. The shipped grid values can feed the explainer at the displayed precision. Its field labels and README require the substitutions below. In particular, a float on an exact row approximates a known formula, a branch-start value can come from a saddle, and a three-copy witness agrees with the best search value without proving the optimum. No recalculation of the delivered grid is needed.

### Checks and limits of the verdict

- **Stability and symmetry.** At the nearest orbit point, choose the phase so the overlap is positive. The derivative of the squared distance annihilates each infinitesimal orbit direction, so the normalized chart in Statement 9 has a unit normal $X$. Write $\ell=\|P_K M_X P_K^B\|_F^2$. The disjoint wedge-entry count gives $\ell\ge1/2$ on that unit sphere. For integer $k\ge2$ the quadratic coefficient of the normalized moment is $-k4^{1-k}\ell$. Its denominator is $(1+\varepsilon^2)^k$. The corrected Taylor estimate is uniform over the normals and all $0<p\le k$ by $S_p\ge S_k$, for fixed $d,k$. There is no common radius for all finite orders: at any fixed positive parameter the displayed family has $S_\infty<2$, so its $S_p$ is below 2 for sufficiently large finite $p$. The finite-order least normal **second derivative** is $p/((p-1)\ln2)$ for $1<p<\infty$. This agrees with Statement 5 of `mc-fluct`, after doubling its quadratic coefficient. The product is unstable at infinity, as the cubic in Statement 9 and Table 9 say. The six `stability` headers state that distinction correctly. The opening and explainer sentence need “modulo its orbit”, and the lower-order explanation needs to specify a quadratic opening. On the house subspace the phase commutant is diagonal, the flip forces equal diagonal entries, and the orbit of $|00\rangle$ averages to the flat state of zero roof. The independent-rung commutant proof is valid.
- **Free part, corrected rows and qutrits.** The Fourier basis gives zero diagonal to $\sqrt\tau(H-\operatorname{Tr}\tau H)\sqrt\tau$ on the support. Hölder with $H=\sigma^{p-1}\otimes I$ bounds every atom's entropy for finite $p>1$; a top eigenvector supplies the test at infinity. Concavity works for $0<p\le1$. Convexity of the roof and the attaining product ensemble finish the equality for the free part at every order. Contracting the two swaps in $K^\dagger K$ gives $((d-2)/(4d))I+|\Phi\rangle\langle\Phi|/4$. Thus the projector on the traceless image has prefactor $4d/(d-2)$, giving the printed node's corrected $Q$ row for every $d\ge3$; the remainder is $D-\Psi-Q$. The factor-two disagreement really is in CSW, as the PDF pages retained in round 1 show. The replica cut, twirl and partial transpose now have on-page definitions. The worked qutrit LP takes one line: the coefficients on the only two allowed strings are $1/4,0$; all four dual multipliers vanish; the product attains $1/4$. The $9/34$ example is an attained **relaxation** optimum. The qutrit fourth-moment proof transcribes correctly: the oriented exterior-square representation permits arbitrary left/right unitaries, the diagonal $3\times3$ block gives $\pi_8=2+32v$, and the other six singular values give the remaining $2(x^4+y^4+z^4)$. The resulting $4-8u+4u^2+40v\le4$ has equality only at a corner. Together with $\lambda_{\max}\le1/3$ this gives both $m_2=2$ through order four and the improved lower bound above four. These arguments stand independently of Wang and Gour–Friedland. Gour–Kemp Theorem 1(b) has the stated nondegeneracy hypothesis.
- **Every endpoint and saved witness.** My independent [audit](../scratch/review-mc-renyi/round2/audit.py) expanded the shipped certificate variables onto individual ordered strings, and checked normalization, every primal constraint, the objective, and the symmetrized dual inequalities using rational arithmetic for all 18 cases. The author's stand-alone checker also finished `ALL OK`, including the integer-operator checks at $d=3,4,5,6$. It imports no solver. Starting with the rational purities and the two trial eigenvalues, I recomputed all 300 two-copy and 42 three-copy rows with 80-digit arithmetic, including flags and witness choices. The maximum absolute endpoint error was $5.71\times10^{-16}$ bits or less. The 22 exact two-copy rows are the 16 finite qutrit rows through four (including $p=0.75$, with both binding ends exactly zero) and the six infinite-order rows. The four exact three-copy rows are $d=3$, $p=0.5,1,1.5,2$. Every one of the 54 printed non-singleton binding brackets rounds outward. At $d=3,p=\infty$ the JSON singleton is `1.584962500721156`, whereas $\log_2 3=1.584962500721156181\ldots$; its two decimal ends do not enclose that exact real number. I reconstructed all 24 `best_vectors` using the documented row-major convention. Direct singular values agreed with their stored costs within $1.4\times10^{-15}$ bits and with their candidate squared product overlaps within $4.2\times10^{-17}$.
- **Exporter and regression.** The optimizer never supplies an endpoint. The three-copy exporter does still compare two floats within $10^{-12}$ and take their minimum. On the delivered grid that guard fired exactly four times, always with both operands already exactly `3.0`. It changed zero delivered values. `test_twocopy_json_intervals` opens all six delivered files. The corresponding three-copy regression opens $d=3,4$; my audit also covers $d=5$. The two-copy code keeps search residuals separate. For reproduction use the reviewed generator tree at `89ad7d6`: for example, the HEAD in `threecopy_d4.json` still contains the old `placed_trial` and five-start code, and the HEAD in `twocopy_d3.json` still uses `min(best,...)`. Those headers recorded the run-time HEAD while revisions were uncommitted.
- **Trial crossing and onset.** My round-one *prose* reversed the first two dimension labels. My saved results pair **3.000000000274101 with $d=3$** and **2.000000000124123 with $d=4$**. In [a new independent calculation](../scratch/review-mc-renyi/round2/crossings.py) I used the two eigenspaces of the trial marginal to differentiate its power sum by divided differences, removed radial, phase and analytic orbit directions, and computed the least Hessian eigenvalue on the complement. Its sign changes gave $3.0000000000,2.0000000000,1.7146567021,1.5886398501,1.5211224002,1.4807171953$ at $d=3,\ldots,8$. All six agree with the author to $2.2\times10^{-8}$ or better. The integer-looking crossings are numerical here. The cost crossings $p_T$ agree independently as well, starting at $4.7823112402$ (Werner–Holevo's 4.7823). The demonstrated upper bound proves strict binding above $p_T$. The first strictly binding order has no minimum in the positive-order domain; $p^*$ is its infimum. Global equality $p^*=p_T$ and the identity of the winning branch near onset remain numerical.
- **Three copies and Wang.** The actual theorem is $m_3\le m_2+1$, hence $b_3\ge(2/3)b_2$. The revised axis permutations put the single wedge on each intended site. I replayed all 72 seeded random and perturbed starts at $d=4,p=3.5$. Exactly **6/48 Gaussian and 24/24 perturbed** starts reached $2.9771079995838705$ within $10^{-9}$. The [individual costs](../scratch/review-mc-renyi/round2/three-starts.json) show the distinction that the aggregates report. Only this three-copy point was replayed in round 2. Both Wang PDFs match the round-one copies byte for byte. The first Theorem 1 explicitly allows arbitrary finite lists $d_i\ge2$; identical rungs are a specialization. The second claims $\nu_\infty(\Phi^{\otimes(2m+1)})=3^{-m}/2$, giving $1/6$ at three copies. Both are marked as external unverified claims. Neither feeds a bound, an exact flag, or a proof here. I checked the statements and applicability, without refereeing the manuscripts.
- **Numerical range.** The qutrit product returns exactly 2 in my tests at $1\pm2^{-52},1024,10^6$, and the trial returns $2.91829583405449$ to 14 digits on either side of one. A remaining extreme-order counterexample to the docstring is `renyi([.25]*4, 1e308) == inf`; the exact answer is 2. The product search objective also returns infinity there. Integer dimension/copy-count guards now reject the old $n=0$ example. Shape validation is partial: `objective(np.ones(10),3,2,2)` accepts 10 reals by broadcasting and returns an 18-component gradient. `from_tensor` checks the entry count and reshapes. Grid callers supply the correct sizes. The entropy cutoff also matters inside the grid's order range. For $(e_{01}^{\otimes2}+10^{-7}e_{02}^{\otimes2})/\sqrt{1+10^{-14}}$ at $p=1/4$, the exact six nonzero Schmidt probabilities give $2.000304122777497\ldots$; the truncated objective gives 2. Thus residuals describe the implemented search objective and cannot certify arbitrary search-vector costs to $10^{-13}$. These limits do not enter the analytic witnesses or bounds.
- **Tests, simplex and rendering.** All **78 tests passed**. I reran the unchanged simplex script against the revised core, redirecting its output to [scratch](../scratch/review-mc-renyi/round2/runs/mc-renyi/d3_simplex.json). All 12 minimizers agreed, including the corner at 4.7823 and centre at 4.8. No reported cost changed by more than $4.45\times10^{-16}$ bits on the $29{,}161$-point grid. The nine generated tables occur verbatim in the node. I ran the strict house `renderDoc` with its index and [HTML](../scratch/review-mc-renyi/round2/mc-renyi.html) in scratch: ten statements, nine numbered data tables plus the field guide, consistent cell counts, 1,144 rendered formulas, zero warnings, unresolved references or math errors. This checked the actual HTML conversion; PDF pagination and the interactive application were outside the review.

### Exact replacements

The substitutions below are literal fragments at their indicated locations. They concern proof text, captions, field descriptions and docstrings. They preserve the numerical fields. [Machine-readable copies](../scratch/review-mc-renyi/round2/wording.json) include the matching generator strings, so regeneration preserves the wording.

#### The finite-order proof and the product orbit

- `nodes/mc-renyi.md`

  **Old** $\operatorname{Tr}\sigma^k$ is a polynomial in $\varepsilon$, with coefficients bounded uniformly over unit $X$.

  **New** $(1+\varepsilon^2)^k\operatorname{Tr}\sigma^k$ is a polynomial in $\varepsilon$ of degree at most $2k$, with coefficients continuous in $X$. For fixed $d,k$, division by $(1+\varepsilon^2)^k$ gives a uniformly bounded third derivative for $|\varepsilon|\le1$ and unit $X$.

- `nodes/mc-renyi.md`

  **Old** for $0<\varepsilon<\frac{k}{2C}$

  **New** for $0<\varepsilon<\min\{1,k/(2C)\}$ with $C>0$ chosen uniformly over the unit normals

- `nodes/mc-renyi.md`

  **Old** At $p\le1$ a new Schmidt component costs more than any quadratic: order $\varepsilon^{2p}$, or $\varepsilon^2\log\frac1{\varepsilon^2}$ at $p=1$.

  **New** Along each fixed unit normal, at least one new Schmidt probability is of order $\varepsilon^2$ by ⟨1⟩2 and ⟨1⟩4. The resulting entropy increase is of order $|\varepsilon|^{2p}$ for $0<p<1$ and $\varepsilon^2\log(1/\varepsilon^2)$ for $p=1$.

- `nodes/mc-renyi.md`

  **Old** a finite order sees the *sum* of the four shifts $\delta_s$, which is negative.

  **New** for $1<p<\infty$ the quadratic term depends on the *sum* of the four shifts $\delta_s$, which is negative along this family.

- `nodes/mc-renyi.md`

  **Old** At every finite order the rung-singlet vector stays a strict local minimum

  **New** At every finite order the rung-singlet vector stays a strict local minimum modulo its orbit

- `nodes/mc-renyi.md`

  **Old** The mean-field point stays a strict local minimum, with stiffness

  **New** At every finite order the mean-field point is a strict local minimum modulo its orbit, with stiffness

- `runs/mc-renyi/twocopy_d*.json`

  **Old** directions that add Schmidt components raise the cost faster than any quadratic

  **New** along a fixed unit normal, Schmidt weight opens at quadratic order and the entropy increase dominates a quadratic

#### Statements 2, 7, 8 and 10

- `nodes/mc-renyi.md`

  **Old** with $q\ne\frac12$; there $T_p=0$

  **New** with $\frac12<q<1$, where $T_p=0$

- `nodes/mc-renyi.md`

  **Old** *Orbit dimension:* the stabiliser contains the pairs $(U,\bar U)$, so the orbit has dimension at most $2d^2-d^2$. The tangent space removes the phase direction, leaving $d^2-1$; the tests confirm the rank.

  **New** *Orbit dimension:* in the real wedge basis the coefficient matrix on the orbit is $\Lambda^2(U_1 U_2^{\mathsf T})/\sqrt{k}$. The unitary $g=U_1 U_2^{\mathsf T}$ runs over $U(d)$. If $\Lambda^2g$ is scalar, all pairwise products of the eigenvalues of $g$ coincide. For $d\ge3$, comparing pairs with a common third index forces all eigenvalues of $g$ to coincide. Thus the stabiliser of the ray in this parametrisation is the scalar $U(1)$, and the orbit of rays has real dimension $d^2-1$.

- `nodes/mc-renyi.md`

  **Old** At $p^*$ itself $m_2=2$.

  **New** If $p^*>0$, continuity gives $m_2(p^*)=2$.

- `nodes/mc-renyi.md`

  **Old** The least $p$ at which the global two-copy minimum falls below 2 is $p^*(d)$.

  **New** The infimum of the orders at which the global two-copy minimum falls below 2 is $p^*(d)$.

- `nodes/mc-renyi.md`

  **Old** It is open for $d=3$ on $4<p<p_T(3)$, and for $d\ge4$ at every finite $p$.

  **New** The two-candidate identity remains unproved here at $d=3$ for all finite $p>4$, and at $d\ge4$ for all finite $p$. The trial proves strict binding for $p>p_T$ even where its global optimality is open.

- `nodes/mc-renyi.md`

  **Old** the purity bounds behind Statement 8, from both sides.

  **New** the 18 optima of the corrected purity relaxation, each bounded from above and attained by a feasible point of the relaxation.

- `nodes/mc-renyi.md`

  **Old** The product of $n$ minimisers attains it. Matsumoto–Yura

  **New** The product of $n$ minimisers attains it. In the corrected programme every allowed string has objective zero except the all-$\mathbf{22}$ string, with objective $2^{-n}$. Thus $\zeta_n(3)=2^{-n}$ as well. Matsumoto–Yura

- `nodes/mc-renyi.md`

  **Old** and bisection to $10^{-7}$

  **New** and Brent’s bracketed root finder with absolute tolerance $10^{-7}$

- `runs/mc-renyi/README.md`

  **Old** Bisection to 10⁻⁷

  **New** Brent’s bracketed root finder with absolute tolerance 10⁻⁷

- `src/mc-renyi/run_trialbranch.py`

  **Old** bisection to 1e-6

  **New** Brent root finding with xtol=1e-7

#### The three-copy inference

- `nodes/mc-renyi.md`

  **Old** So, numerically, three copies bind no more per site than the candidate pairing gives: $m_3=m_2^{\rm cand}+1$, where $m_2^{\rm cand}=\min\{2,S_p(\Psi_T)\}$. It follows that $b_3<b_2$ wherever $b_2>0$, if $m_2=m_2^{\rm cand}$. These are statements about achieved costs; they do not prove that the global minima are equal.

  **New** On this grid the best three-copy cost found agrees, to numerical precision, with $m_2^{\rm cand}+1$, where $m_2^{\rm cand}=\min\{2,S_p(\Psi_T)\}$. If both $m_2=m_2^{\rm cand}$ and $m_3=m_2^{\rm cand}+1$, then $b_3=\frac23b_2$, hence $b_3<b_2$ wherever $b_2>0$. The search supplies evidence for the equalities. The unconditional comparison is $b_3\ge\frac23b_2$.

#### What the exported fields mean

- `runs/mc-renyi/README.md`

  **Old**

  ~~~text
  **Rigorous versus numerical.** In every file, the fields `lower` and `upper` (and the intervals
  built from them) are rigorous:
  ~~~

  **New**

  ~~~text
  **Interpreting the bounds.** Throughout these files, “rigorous” describes the endpoint formulas. The JSON fields `lower` and `upper` and their binding transforms are rounded floating-point evaluations. An `exact` row has a known mathematical value, which can be irrational. Use its formula for an exact value. The non-singleton binding intervals printed in Tables 2 and 5 round outward.
  ~~~

- `runs/mc-renyi/README.md`

  **Old** the exact command (run from the repository root) and the git revision.

  **New** the command (run from the repository root) and the git HEAD observed during the run. The scripts had uncommitted changes. Revision `89ad7d6` contains the reviewed generators and data together.

- `runs/mc-renyi/README.md`

  **Old** the local minimiser reached from the product and from the trial vector. Ψ_T is a critical point, so the trial start stays put.

  **New** the final objective values from the product and trial starts. A stationary starting vector can be returned even when it has a descending direction.

- `nodes/mc-renyi.md`

  **Old** and the exact rows, including $d=3$, $p=0.75$, have binding exactly zero.

  **New** and the qutrit two-copy rows through $p=4$, including $p=0.75$, have binding exactly zero. The exact two-copy rows at $p=\infty$ have positive binding.

- `nodes/mc-renyi.md`

  **Old** the $p$-grid with rigorous lower and upper ends

  **New** the $p$-grid with floating-point evaluations of proved lower and upper bounds

- `nodes/mc-renyi.md`

  **Old** the intervals are now rigorous

  **New** the exported endpoints now evaluate proved formulas independently of the search

- `runs/mc-renyi/twocopy_d*.json`, `src/mc-renyi/run_twocopy.py`

  **Old** lower and upper are rigorous:

  **New** lower and upper are floating-point evaluations of proved bounds:

- `runs/mc-renyi/threecopy_d*.json`, `src/mc-renyi/run_threecopy.py`

  **Old** both rigorous.

  **New** both stored as floating-point evaluations of proved bounds.

- `runs/mc-renyi/trial_branch.json`, `src/mc-renyi/run_trialbranch.py`

  **Old** orbit projected out exactly

  **New** analytic orbit directions projected out numerically

In `nodes/mc-renyi.md` and `runs/mc-renyi/tables.md`, replace these six cells verbatim.

| Old | New |
|---|---|
| 0.2075… (exact) | ≈0.2075 (exact formula) |
| 0.2925… (exact) | ≈0.2925 (exact formula) |
| 0.3390… (exact) | ≈0.3390 (exact formula) |
| 0.3685… (exact) | ≈0.3685 (exact formula) |
| 0.3888… (exact) | ≈0.3888 (exact formula) |
| 0.4037… (exact) | ≈0.4037 (exact formula) |

- `runs/mc-renyi/README.md`

  **Old** `best_found` and everything derived from the search are floating-point search results. They are stored in their own fields and never move an endpoint.

  **New** `best_found` and its residual use the floating-point search objective, which discards probabilities at or below 10⁻¹³ of the largest. Especially for orders below one, the residual gives no error bound on the untruncated entropy of an individual iterate. These search fields never move an endpoint.

- `runs/mc-renyi/threecopy_d*.json`

  **Old** b2_candidate uses min(2, S_p(trial)), which equals the true b_2 only where

  **New** b2_candidate = 1 - min(2, S_p(trial))/2. It equals the true b_2 where

- `src/mc-renyi/run_threecopy.py`

  **Old**

  ~~~text
  b2_candidate uses min(2, S_p(trial)), which equals the "
                        "true b_2 only where
  ~~~

  **New**

  ~~~text
  b2_candidate = 1 - min(2, S_p(trial))/2. It equals the true b_2 where
  ~~~

#### Accuracy and input conventions for the numerical routines

- `nodes/mc-renyi.md`

  **Old** Eigenvalues below $10^{-13}$ of the largest are treated as zero.

  **New** The numerical search discards Schmidt probabilities at or below $10^{-13}$ of the largest. Reported search costs and residuals use this convention. For $p<1$ even a small discarded probability can affect the entropy appreciably. Finite-order tests include $1\pm2^{-52}$ and extend to $10^6$; near the floating-point maximum a finite-order evaluation can overflow. The packed real input of `objective` must be a nonzero vector of length $2k^n$, supplied by the caller.

- `src/mc-renyi/core.py`

  **Old** Numerically stable for every p in (0, inf]:

  **New** Uses two floating-point formulas (very large finite p can overflow):

- `src/mc-renyi/search.py`

  **Old**

  ~~~text
  Every value returned is the cost
  of an explicit vector, hence an upper bound on m_n (numerical: floating point, L-BFGS, stated
  seeds).  It is never a lower bound.
  ~~~

  **New**

  ~~~text
  Each iterate represents an explicit vector. The returned objective uses the numerical eigenvalue cutoff and floating-point arithmetic. The exported witness bounds come from the analytic vectors. Supply a nonzero real vector of length 2*k**n.
  ~~~

- `src/mc-renyi/core.py`

  **Old**

  ~~~text
  Values below 1e-13 of the largest are rounding noise of exact zeros (they would otherwise
      contribute q^p, large for small p); they are dropped.
  ~~~

  **New**

  ~~~text
  Values at or below 1e-13 of the largest are dropped. This removes noise from exact zeros and can also remove genuine positive probabilities, with greater effects at small p.
  ~~~

#### Generated labels and their source strings

- `src/mc-renyi/run_twocopy.py`

  **Old**

  ~~~text
  the local minimum reached from the product start and from the trial
      start
  ~~~

  **New**

  ~~~text
  the final objective values from the product start and the trial
      start
  ~~~

- `src/mc-renyi/run_twocopy.py`

  **Old**

  ~~~text
  directions that add Schmidt components raise the cost faster than "
                                  "any quadratic
  ~~~

  **New**

  ~~~text
  along a fixed unit normal, Schmidt weight opens at quadratic order "
                                  "and the entropy increase dominates a quadratic
  ~~~

- `src/mc-renyi/hessian.py`

  **Old** a direction that adds a new Schmidt component raises

  **New** a fixed unit normal opens a Schmidt probability at quadratic order and raises

- `src/mc-renyi/make_tables.py`, exact nonzero singleton formatter

  **Old** `f"{f(lo, n)}… (exact)"`

  **New** `f"≈{f(lo, n)} (exact formula)"`

I also applied the node substitutions to a scratch copy and ran the strict house converter on that copy. All ten statements and ten tables rendered, with zero math errors, unresolved references or warnings.
