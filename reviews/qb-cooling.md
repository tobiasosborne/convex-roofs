# Review of qb-cooling — round 1
Reviewer: Claude Opus 5.6 (another instance of the author's model; the node stays `draft` whatever is found here)
Verdict: FIX NEEDED

No numbered statement of the node was found false, and the proof of Statement 3 survives re-derivation. Three things
have to be repaired. One sentence is false as written: Statement 4 does not cover the conjecture of `al-entropic`,
because it asks more smoothness than the conjecture does (major 1; the repair is one changed step). Results already
accepted in this repository are not called old (major 2). The new theorem on the circle is true but has no statement
number and no proof (major 3). Exact replacement text is given for each.

## Map for the next reader

"By hand" means that I re-derived it line by line. "Other route" means a different argument or an accepted node giving
the same result. "Own numerics" is `scratch/review-qb-cooling/own_test.py`, which imports nothing from `src/` or `test/`.

| Statement | Old or new | By hand | Other route | Own numerics |
|---|---|---|---|---|
| 1(a) | old: `al-flow` 1(a), `an-fieldfit` 1(ii) and 2 | yes | the covariance in `an-fieldfit` 2 is half of `Cov(n)`; its formula converts to the node's | no |
| 1(b) | old for `f = 0`: `an-fieldfit`, "One qubit" | yes | same formula there | no |
| 1(c) | the `z²` line is old: `al-entropic` 5(a) | yes | same | no |
| paragraph after 1 | old: `al-flow` 1(c), (d), 2(b), (d), (e) | conversion of constants only | — | no |
| 2, first display | **old: `al-entropic` 3(a) at rank two, same formula** | yes | with `h_e = sin(h/2)`, `κ(h_e)` is the node's fraction | no |
| 2, second display | rate old (`al-entropic` 4(c)), constants new | yes; `log 4 + 2 log(½/sin ½) = 1.4703 < 3/2` | — | no |
| 2, both sharpness claims | Lipschitz example old (`al-entropic` 3(e)(i)) | yes | lower bound for smooth costs: `al-entropic` 4(d) | no |
| 3(a), (b) | (a) is the gap identity of `al-entropic` 4(a), rescaled; (b) standard duality, stated for the footprint | yes | — | no |
| 3(c) | new here | yes, every sub-step of ⟨1⟩4 | — | yes, through 4 |
| 3(d), (e) | new here | yes | — | (d): mean cost/τ → 1 and → ½ |
| 4 | rate old (`al-entropic` 4(c), (d)); weights and constant new | yes, with ⟨1⟩5 | gives `α = k_y/(k_x+k_y)`, the answer of `al-entropic` 5(b) | yes, five contacts, one losing its weight |
| 4, error `O(τ^{3/2})` | new here | yes | — | not tested as a rate |
| 5(a) | footprint classical, constrained selection new here | yes | — | no |
| 5(b) | new here | yes | at the centre gives `log(2/√π)`, as `al-entropic` 5(a) | constant only: 0.488720 |
| 6 | new here | yes, both means in exact fractions | — | fractions and constants |
| "What is not covered" | the `¾` example is from `al-entropic`; the `α = ¾` footprint is new | yes | — | 0.58346 and 0.67517 reproduced |
| "On the circle", the display | **new**, beyond `rb-analysis` 4 | yes | — | yes, open side of a triangle |
| Prior work | — | cited places opened, proofs not read | — | — |

## Blockers

None.

## Major issues

**1. Statement 4 does not prove the conjecture of `al-entropic` as that node states it.** The conjecture asks that the
gap be twice differentiable *near the contacts*, with a continuous cost elsewhere. H6 asks for a cost that is twice
continuously differentiable on the whole sphere. The difference matters: `al-entropic`'s own example behind the
conjecture, `f_k = min{k_x dist(·,±x)², k_y dist(·,±y)²}` (its Statement 5(b)), has creases and is outside H6. So
"Statement 4 proves this for the qubit" is false as written. The weights do agree: the dictionary's Hessian is taken in
the coordinate `w`, where the angle is `2 arctan|w|`, so it is `4G_j`, and `a_j = A_j/2`. A common factor does not
change the minimiser, but the node should not use the letter `G_j` for both. The theorem does hold under the weaker
hypothesis, by the node's own Statement 3(e) idea. My numerical test with a creased cost agrees.

*(1a) Replace the first sentence of H6 by:*

> $f$ is continuous on the sphere, and the contact set of a supporting plane at $\mathbf r$ consists of finitely many points $\mathbf q_1,\dots,\mathbf q_N$. Near each of them $f$ is twice continuously differentiable. At each, the $2\times2$ matrix $G_j$ of second derivatives of the gap along unit-speed great circles through $\mathbf q_j$ is positive definite. Put

*(1b) In the last sentence of Statement 4 replace* "and $f$ is three times continuously differentiable" *by* "and $f$ is three times continuously differentiable on the whole sphere".

*(1c) Claim of step ⟨1⟩2:* "The integral condition in [H5]{.usehyp} holds if $E\ne\mathbb R^3$ and $\mathbf r$ is in the hull of the contacts."

*(1d) Claim of step ⟨1⟩4:* "The theorem when all $w_j^*>0$ and $f$ is twice continuously differentiable on the whole sphere."

*(1e) Claim of step ⟨1⟩5:* "The theorem in general." *Replace the first paragraph of its proof by:*

> Let $J$ be the set of $j$ with $w^*_j>0$. Choose a smooth function $\eta$ with values in $[0,1]$ that equals $1$ near each $\mathbf q_j$ with $j\in J$ and vanishes outside a neighbourhood of these points on which $f$ is twice continuously differentiable and which contains no other contact. Put $K=1+\max g$ and $\tilde f=y+\eta g+(1-\eta)K$. This is twice continuously differentiable on the whole sphere. Since $g\le K$, $y\le f\le\tilde f$. The sum $\eta g+(1-\eta)K$ vanishes only where $\eta=1$ and $g=0$, so the contacts of $\tilde f$ are the $\mathbf q_j$ with $j\in J$, with the same $G_j$. The weights $w^*$ give a law of $\tilde f$-cost $R_f(\mathbf r)$, so $R_{\tilde f}(\mathbf r)=R_f(\mathbf r)=y(\mathbf r)$. By step $\langle1\rangle3$ every $w\in\mathcal W$ lives on $J$, so $w^*$ also belongs to $\tilde f$. By step $\langle1\rangle4$ and $R_{f,\tau}\le R_{\tilde f,\tau}$, $\limsup D(p_\tau\nu\Vert\kappa_\tau)\le H_A(w^*)$, with $\kappa_\tau$ the measure of $f$.

The second paragraph of that proof stands; it uses only a continuous cost.

*(1f) In "Prior work", "In this repository", replace the sentences from* "and it states as an open conjecture" *to* "the constant of order $\tau$." *by:*

> and it states as an open conjecture, at every rank, that the limit law minimises $\sum w_j\log(w_j/a_j)$ with $a_j$ the inverse square root of the determinant of the Hessian at the contact. The Hessian there is taken in the dictionary's coordinate and is four times our $G_j$, so $a_j=A_j/2$ and the minimiser is the same. Statement 4 proves the conjecture for the qubit when the second derivatives of the cost are continuous near the contacts (the conjecture asks only that they exist), and it gives the constant of order $\tau$. At higher rank the conjecture is open.

The row in `dag.md` needs the same qualification.

**2. Old results are not called old (`CLAUDE.md`, rule 7).** The first display of Statement 2 is `al-entropic`,
Statement 3(a), at `r = 2`: put `h_e = sin(h/2)`; then `1 − h_e² = s`, `rλ_min = 1 − |r|`, and `κ(h_e)`, the modulus and
the entropy term agree one by one. The Lipschitz example is its Statement 3(e)(i) with the angle in place of the
distance. The rate for smooth costs is its Statement 4(c), (d). The node says none of this, and its header says
`al-entropic` is cited "for comparison and for two examples". Statement 1(a) with both derivatives is `an-fieldfit`,
Statements 1(ii) and 2, which the node never cites. To the question in the task: yes, cite it in place of the proof.

*(2a) Insert after the proof of Statement 2:*

> **What is old here.** The first display is [al-entropic]{.node}, Statement 3(a), at rank two: its cap radius is $\sin(h/2)$ and its $\kappa$ is the fraction beside $\operatorname{osc}f$ here. The example that shows the coefficient $2$ to be sharp is its Statement 3(e)(i), with the angle for the distance. The rate $\tau\log(1/\tau)$ for smooth costs, with other constants, and the matching lower bound at isolated nondegenerate contacts are its Statement 4(c), (d). The proof is repeated because it is short and the second display needs the same blurred law. The explicit constants of the second display are added here.

*(2b) Replace the claim and proof of Statement 1, step ⟨1⟩2, by:* claim "Part (a), the derivatives in $\mathbf r$, and one fact for (c)."; proof:

> The derivatives are [an-fieldfit]{.node}, Statement 2, at rank two. A step $\boldsymbol\delta$ of the mean is the matrix $\frac12\boldsymbol\delta\cdot\boldsymbol\sigma$, and in the inner product $\operatorname{Tr}(XY)$ the covariance of that node is half of $\operatorname{Cov}(\mathbf n)$, so its second derivative is $\tau\,\boldsymbol\delta\cdot\operatorname{Cov}(\mathbf n)^{-1}\boldsymbol\delta$. For (c): the mean of the density with slope $\mathbf b$ has derivative $\operatorname{Cov}(\mathbf n)/\tau$ in $\mathbf b$ (differentiate under the integral), which is positive definite.

*(2c) Add to the proof of step ⟨1⟩3:* "For $f=0$ this is the paragraph “One qubit” of [an-fieldfit]{.node}."

*(2d) In the paragraph after Statement 1, replace the sentence that begins* "Its Statement 2(d) bounds the slope", *its display and the line on $m_f$ by the better accepted bound:*

> The slope stays bounded: [an-fieldfit]{.node}, Statement 1(iii), with $\lambda_{\min}=(1-|\mathbf r|)/2$ and spread $2|\mathbf b_\tau|$, gives
> $$|\mathbf b_\tau|\le\frac2{1-|\mathbf r|}\Big[\operatorname{osc}f+\tau\log\frac4{1-|\mathbf r|}\Big].$$

*and start the next sentence with* "Statement 2(e) of [al-flow]{.node} says".

*(2e) In the header, `depends`:* replace the `al-flow` item by "[al-flow]{.node}, Statements 1(a), (c), (d) and 2(b), (e). [an-fieldfit]{.node}, Statements 1(ii), (iii) and 2." and the `al-entropic` sentence by "[al-entropic]{.node}, Statements 3(a), 3(e)(i) and 4(c), (d), contain the first display of Statement 2, its Lipschitz example and the rate in Statement 4; no proof here uses that node."

**3. "On the circle": the display may stand as a claim of this draft, not in its present form.** I checked the
substitutions one by one and the result is true. But it is a new theorem, stronger than the accepted `rb-analysis`,
Statement 4, which gives on a chord or an open side only the convergence of the law. It stands unnumbered in a
comparison section, and its proof names one replacement where five are needed (the bound that forces concentration, the
derivative in `β`, the area factor, the supporting line and the Gaussian integral are missing).

*(3a) Replace the paragraph from* "Statement 3 and its proof hold on the circle" *through the display and the sentence on the chord check by:*

> ::: {.statement title="7. The circle, at every interior mean"}
>
> Let $f$ be a continuous cost on the circle, $\nu=d\theta/2\pi$ and $|m|<1$. Suppose the contact set of a supporting plane at $m$ consists of finitely many points $u_j=u(\theta_j)$, near which $f$ is twice continuously differentiable, with $g''(\theta_j)>0$. Put $A_j=(2\pi g''(\theta_j))^{-1/2}$, and let $w^*$ minimise $\sum_jw_j\log(w_j/A_j)$ over the weights with $\sum_jw_ju_j=m$. Then the fitted law converges weakly to $\sum_jw_j^*\delta_{\theta_j}$ and
> $$
> R_{f,\tau}(m)=R_f(m)+\tfrac12\tau\log\frac1\tau+\tau\sum_jw^*_j\log\frac{w^*_j}{A_j}+o(\tau).
> $$
>
> :::
>
> ::: proof
>
> The proofs of Statements 3 and 4 hold with the plane for space and these replacements. The fitted law, its uniqueness and its price are [rb-analysis]{.node}, Statement 2. The supporting plane and the rule that a cheapest law lives on the contacts are in the proof of its Statement 1, step $\langle1\rangle1$. The convergence of the mean cost to the roof, used in Statement 4, step $\langle1\rangle5$, is its Statement 3. For Statement 3(d) the direct argument given there in brackets is enough. $E$ is now a line or the plane. If $E$ is a line and $\mathbf e\perp E$, the map $\varphi_{\mathbf d}$, the matrix $T$, the angle bound $2|\mathbf d|$ and the bound on $g\circ\varphi_{\mathbf d}-g$ are unchanged, and $J$ is the factor by which $\varphi_{\mathbf d}$ changes arc length. Near a contact put $\theta=\theta_j+\sqrt\tau\,w$. Then
> $$
> \tau^{-1/2}\int\psi\,e^{-g/\tau}d\nu\to\sum_j\frac{\psi(\theta_j)}{2\pi}\int_{\mathbb R}e^{-\frac12g''(\theta_j)w^2}dw=\sum_jA_j\psi(\theta_j),
> $$
> so $\alpha=\frac12$ and $\kappa=\sum_jA_j\delta_{\theta_j}$. For $\mathbf e\perp E$, $\mathbf e\cdot(u(\theta)-m)=\sqrt\tau\,w\,\mathbf e\cdot u'(\theta_j)+O(\tau w^2)$. The leading term is odd in $w$, so the integral in [H5]{.usehyp} is $o(\sqrt\tau)$. The weights that vanish are treated as in Statement 4, step $\langle1\rangle5$, with arcs for the sets $S_j$.
>
> :::
>
> Inside a contact polygon this is [rb-analysis]{.node}, Statement 4, for quadratic wells. On a chord and on an open side of a polygon that node gives the convergence of the law; the expansion of the price there is new in this node and has the status of this node. For a chord with two unequal wells the check below finds the difference $-3.2\times10^{-6}$ at $\tau=10^{-5}$ (numerical).

*(3b)* The two sentences that follow the display now ("[rb-analysis], Statement 4, states the expansion only …" and "On the other hand …") become: "[rb-analysis]{.node}, Statement 4, on the other hand allows wells of any order and of different orders, which Statement 7 does not." The rest of the paragraph stands.

If the orchestrator wants no seventh statement, the text that may stand instead is: "For quadratic wells on a chord or an
open side of a contact polygon we expect the same expansion of the price as in [rb-analysis]{.node}, Statement 4, from the
proof of Statement 3 with the plane for space. We have checked it numerically on one chord and have not written the proof."

## Minor issues and nits

1. **"What is not covered", second item, stale status.** `al-entropic` is accepted. Replace "as in the similar example of [al-entropic]{.node} after Statement 4 (draft)" by "as in the similar example of [al-entropic]{.node} after Statement 4".
2. **Same item.** With contacts on the equator and the pole only, the height of the mean *is* the weight of the pole. Replace "puts weight at least $s$ on the pole" by "puts weight exactly $s$ on the pole".
3. **"No footprint" misses the smallest smooth case.** Contact curves that cross are excluded by H7 and H3, and the node does not say so. Add before "The remark": "A polynomial can fail too, when contact curves cross. For $f=n_x^2n_y^2$ at the centre the contacts are two great circles that cross at the poles. There $\mathbf b_\tau=0$ by symmetry and $\int e^{-f/\tau}d\nu=\sqrt\tau\,(L/(2\sqrt\pi)+O(1))$, so no power of $\tau$ gives a finite nonzero limit. Away from the poles the mass is only $O(\sqrt\tau)$, so the law tends to half on each pole, and the excess is $\frac12\tau L-\tau\log L+O(\tau)$." I derived this by hand and checked the coefficient: the mass over $\sqrt\tau$ grows by $0.2821$ per unit of $L$ between $\tau=10^{-5}$ and $10^{-9}$, and $1/(2\sqrt\pi)=0.2821$.
4. **Statement 3(e).** Replace "and that $f$ satisfies [H1]–[H4]" by "and that $f$ satisfies [H1]–[H4] with this $y$, $\alpha$ and $\kappa$".
5. **Statement 3, step ⟨2⟩3.** "since its sine is at most $|\mathbf d|$" needs its reason, because $|\mathbf n+\mathbf d|$ can be below one. Add "(law of sines in the triangle with corners $0$, $\mathbf n$, $\mathbf n+\mathbf d$)". Acute holds because $\mathbf n\cdot(\mathbf n+\mathbf d)\ge1-|\mathbf d|>0$.
6. **Statement 3(b).** $E\ne\{0\}$ is used silently. Add at the start of its proof: "$E\ne\{0\}$, since a footprint at one point would force $|\mathbf r|=1$."
7. **Degenerate example.** The bound can be sharpened to a formula: "the best $\lambda$ gives $D^*-\min_\lambda\log\mathbb E\,e^{\lambda u}=0.6752$ at $h=0.4$ (numerical), the constant the solver finds". My value is $0.67517$; the solver has $0.67515$ at $\tau=10^{-8}$. That this lower bound is attained is not proved.
8. **Optional.** Mere existence of the second derivatives at the contacts seems enough for Statement 4: compare with a twice continuously differentiable cost above $f$ that has the same matrices $G_j$. I have only sketched this, so the text in (1f) does not claim it.

## Answers to the questions of the task

**1. Statement 3.** The proof is right. Points I pressed:

- *The push.* $T(\mathbf u,\mathbf e)=C\mathbf u+M\mathbf e$ is injective because $C$ has its range in $E$: pairing with $\mathbf e$ leaves $|\mathbf e|^2=\int(\mathbf n\cdot\mathbf e)^2d\mu^*$. That puts $\mu^*$ on $\pm\mathbf e/|\mathbf e|$, which $\mathbf e\perp E$ and $|\mathbf r|<1$ exclude.
- *The two-stage choice* is needed. From $(\boldsymbol\beta^*,0)$ alone one gets only $\mathbf d_\tau=o(1)$, since weak convergence has no rate. Solving first inside $E$ leaves an error purely across $E$, which H5 makes $o(\sqrt\tau)$, and the contraction estimate passes this to $\mathbf d_\tau$.
- *Order of limits.* The ball $\mathcal B$ is fixed first, then $\tau\to0$. The bound $\int g\,dq=O(\tau)$ is uniform for $\boldsymbol\beta$ in $\mathcal B$. There is no circle.
- *Where the hypotheses enter.* H1: existence, and $|\mathbf r|<1$ in the injectivity of $T$. H2: the identity (a). H3: the lower bound, the limit $q_\tau\to\mu^*$, and $\int g\,dq=O(\tau)$. H4: existence of $\boldsymbol\beta^*$ and $C>0$ on $E$. H5: the size of $\mathbf d_\tau$, and two derivatives for $|g'|\le\sqrt{2M_gg}$.
- *Attempts to break it.* Mean on the relative boundary of the hull: H4 fails, and the rate does change ($\frac34$). Contacts of different dimension: covered only when the footprint alone prepares the mean. Infinite mass: H3 fails (minor 3). A cost that is only continuous: fine for $E=\mathbb R^3$; otherwise it enters through (e).
- *Checkability.* Every hypothesis is verified where the theorem is used: isolated contacts (4), curves (5), octahedron (6). H5 is not necessary in general; the $\alpha=\frac34$ example shows only that it cannot simply be dropped.

**2. Statement 4.** The proof is right, also with zero weights: the upper bound by a dearer cost, the lower bound by
Jensen's inequality on the cells $S_j$ and compactness of the weights. It is not the same assertion as the conjecture;
see major 1. The weights are the same.

**3. Statement 2.** Both constants are right. The coefficient $2$ is sharp by the cone, $1$ by Statement 4. There is no
circle: Statement 4 uses only the first display.

**4. Statements 5 and 6.** Right. For 5(b): $\gamma=2\rho_0^2$, footprint mass $\sqrt\pi/2$. For 6, by hand in fractions:
at $(\frac15,\frac1{10},-\frac3{10})$, $t^2=\frac{189}{80}$, the three roots are $\frac{19}{80},\frac{11}{40},\frac{39}{80}$ with sum one, and the
six weights are those of the node; at the centre $t=2$ and the constant is $\log2$.

**5. On the circle.** True; not in its present form. See major 3.

**6. Statement 1.** Cite `an-fieldfit`. See major 2.

**7. Prior work.** Nothing the node calls new was found in the cited papers. Opened: De Bortoli–Desolneux (introduction,
the paragraph after Theorem 1, Proposition 6), Nutz–Zhong 1.9 and 1.10, Aryan–Ghosal 1.1, Gwozdz 1.2, Weed Theorem 1,
Carlier–Pegon–Tamanini Corollary 2.4. All have a marginal constraint, a finite polytope, or no constraint on the mean,
and the numbers and quotation are right. The text does say that Hwang (1980) is known only second-hand. I searched for no
further literature, so novelty is unchecked beyond these six.

## The two standards

**Elementary.** Weak convergence, support, relative interior, footprint and relative entropy to a finite measure are
defined on the spot. The inverse and implicit function theorems and dominated convergence are used by name; that is the
level of the accepted nodes. No undefined notion found.

**From the Book.** Statement 3 is the right centre: one measure, its rescaled limit, one projection. H5 is the unnatural
part, as the node says itself. With major 1 applied, 3(e) becomes the common tool for creased costs and for lost
contacts, which makes Statement 4 both stronger and shorter to explain.

## Checked

Command, for PART in `smooth`, `min`, `rest`:
`nice -n 10 bin/light -- .venv/bin/python -B scratch/review-qb-cooling/own_test.py PART` (seconds each; output beside it).

*Own test of Statements 3 and 4.* Five contacts with five different non-diagonal wells. Four lie in a tilted plane, the
fifth off it; the mean is inside the quadrilateral. So one parameter of the weights is free, the push across $E$ is
needed, and the fifth contact must lose its weight. "Smooth" is a cost inside H6; "creased" is the minimum of the five
quadratic forms, outside H6 as written. The table gives (excess)/τ − L − H_A(w*).

| τ | smooth | weight error on the four | weight of the fifth | creased |
|---|---|---|---|---|
| 1e-3 | −4.5e-3 | 5.8e-4 | 1.0e-3 | −3.0e-3 |
| 1e-5 | −1.1e-4 | 1.3e-5 | 2.0e-5 | −9.9e-5 |
| 1e-7 | −2.3e-6 | 2.1e-7 | 3.0e-7 | −2.1e-6 |

`H_A(w*) = 0.862588`, while the starting cheapest law has `0.987570`, so the test tells the selected law from another one.
The mean cost over τ is 1.000002 at 1e-7. At τ = 3e-3 the local grids and a whole-sphere grid agree to 8 decimals.

*Own test on the circle.* Three unequal wells, mean on the open side joining two of them: the difference from the
expansion is −4.6e-5 at τ = 1e-5 and −8.0e-7 at 1e-7; the third weight falls to 8.5e-8.

*Spot checks against `runs/qubit/cooling/`.* All nine rows of the node's table, the slopes 0.7502 and 0.7000, the chord
value −3.2e-6, and the counts and largest differences of the random quartics (18 of 24; 10, 7, 1; 3.6e-4 and 3.6e-5)
match the files. I recomputed four of the constants independently: 0.693147, 0.928903, 2.138333, 1.391151.

*Not checked.* The author's 15 tests were not rerun, as the task allowed, and I did not read the solver's code. No own
numerics for Statement 5(a) or for the order `τ^{3/2}`. The proofs in the cited papers were not read. I opened
`reviews/qb-cooling-response.md` only after judging the statements.

# Review of qb-cooling — round 2
Reviewer: Claude Opus 5.6 (the reviewer of round 1; an instance of the author's model)
Verdict: ACCEPT (as a review by this model; the node stays `draft` until another provider has read it)

Read: the changes since `cc57415` and what they rest on. The three major issues of round 1 are closed. No blocker, no
major issue, three wording points. The author's repair of major 1 is stronger than mine: it reaches the conjecture's own
hypothesis, which my text did not.

## Blockers

None.

## Major issues

None.

## What is new, step by step

**1. H5(i), (ii).** The split is sound. Condition (i) is used once, in Statement 3, step ⟨2⟩1, for $\mathbf d_\tau=o(\sqrt\tau)$.
Condition (ii) is used once, in the QED sub-step of ⟨1⟩4, for the last term of $D(\mu_\tau\Vert\kappa_\tau)$. The arguments
there meet its hypotheses: $\mathbf d_\tau\perp E$, $\mathbf d_\tau=o(\sqrt\tau)$, $\boldsymbol\beta_\tau\to\boldsymbol\beta^*$ in $E$.
Condition (ii) is stated for the measure $e^{\boldsymbol\beta_\tau\cdot\mathbf n}\kappa_\tau$ and used for the normalised law; the
mass stays between positive bounds, so a $\limsup\le0$ survives the division. No other step of Statement 3 uses a
derivative of $f$. Step ⟨2⟩3 now proves (ii) for twice continuously differentiable costs from ⟨2⟩2, which needs H3 only.

**2. H6 in the weak form.** The expansion carries every step.

- *H6 itself.* Twice differentiable at $\mathbf q_j$ gives the expansion by Taylor's formula at a point; continuity of the second derivatives is not needed.
- *Step ⟨1⟩1.* It needs $g\ge c|v|^2$ near the contacts and a positive minimum elsewhere. Both hold.
- *Step ⟨1⟩2, (ii).* I re-derived the bound. With $|v'-v|\le Cd$ the quadratic forms differ by at most $C'(|v|d+d^2)$, and the two remainders are each at most $\omega(|v|+Cd)(|v|+Cd)^2$. After scaling, $Cd/\sqrt\tau\le1$ for small $\tau$, the integrand is at most a constant times $(|w|+1)^2e^{-c|w|^2}$, and it tends to $0$ at each $w$ because $\omega(t)\to0$. So the integral is $o(\tau)$, with absolute values, which is more than (ii) asks.
- *Step ⟨1⟩5, continuous $\chi$.* $\chi$ vanishes *near* the charged contacts, so the expansions are the same ones, and $\tilde f=f+\chi$ is continuous with exactly those contacts. That is all of H6. The lower bound uses only Jensen's inequality and Statement 2, for a continuous cost.
- *Last step, remainder $O(|v|^3)$.* Then $\omega(t)=O(t)$ and $d=O(\tau)$. The two parts of the bound are $O(\sqrt\tau\,\tau+\tau^2)$ and $O(\tau^{3/2})$. Divided by $\tau$ they are $O(\sqrt\tau)$, as claimed. In ⟨1⟩1, $|e^{-g/\tau}-e^{-w\cdot G_jw/2}|\le\text{const}\cdot\sqrt\tau\,|w|^3e^{-c|w|^2}$.

*Own test of the weak form* (`scratch/review-qb-cooling/round2.py`, 7 s, nothing imported). Two contacts on a chord, with
$g=|v|^2\big(1+0.8\,\frac{v_z}{|v|}\frac1{1+\log(1/|v|)}\big)$ near both. The remainder is $o(|v|^2)$, larger than any $|v|^{2+\epsilon}$, and odd
across $E$. So the push is needed, and H5(i) holds only by a logarithm. The difference from the predicted constant is
−4.6e-4 at τ = 1e-8, −2.8e-5 at 1e-32 and −1.7e-6 at 1e-128. It falls like $1/\log^2(1/\tau)$: the limit is the one
claimed, and no power of $\tau$ can be promised without more than H6. The node promises none.

**3. The conjecture of `al-entropic` at rank two.** Compared clause by clause:

| Conjecture | Statement 4 at rank two |
|---|---|
| cost continuous (H2 there), gap of an optimal witness with $e(H)=0$ | H1, H2: $y$ is that witness |
| $g_H$ twice differentiable near finitely many contacts | implies the expansion in H6 |
| every contact nondegenerate, $G_i>0$ in the coordinate $w$ | the angle is $2\arctan\lvert w\rvert$, so to first order $v$ is $2w$ up to a rotation; $G_i=4G_j$ up to that rotation, still positive |
| $a_i=(\det G_i)^{-1/2}$ | $(16\det G_j)^{-1/2}=A_j/2$; a common factor adds a constant to the functional on $\sum w_i=1$ |
| $w$ minimises over all optimal laws, $w\ge0$ | the same set $\mathcal W$, zero weights allowed, step ⟨1⟩5 |
| $\rho$ of rank $r$ on its support | $\lvert\mathbf r\rvert<1$ |
| weak convergence of $p_\tau\nu$ | the same |

"Statement 4 contains the whole conjecture at rank two" is right as a claim of this draft. The creased example of
Statement 5(b) there is included, and its limit $k_y/(k_x+k_y)$ comes out.

**4. Statement 7.** True, and the proof is complete. The two inputs of H2 are in `rb-analysis`, Statement 1, step ⟨1⟩1
(second and third sub-steps). A push by $\mathbf d$ in the plane keeps the circle. $T$ maps $E\oplus E^\perp=\mathbb R^2$ to itself
and is injective by the same pairing. The Gaussian integral gives $A_j=(2\pi\gamma_j)^{-1/2}$. The one place in Statement 4
that used a result about the sphere is replaced by `rb-analysis`, Statement 3, which holds for every continuous cost. I
found no further use of the sphere. "What is new in it" states the difference from `rb-analysis`, Statement 4, correctly.

**5. What is old, and the conversions.** The paragraph is right against `al-entropic` 3(a), 3(d), 3(e)(i), 4(c), (d). The
cap radius, the condition $s\ge|\mathbf r|$, $\kappa$ and the entropy term convert as stated. The $Mh^2/4$ step fits the cited proof,
where the modulus enters only through the cap average. From `an-fieldfit`: $\operatorname{Tr}(W\Delta)=\mathbf b_\tau\cdot\boldsymbol\delta$; its
covariance is $\frac12\operatorname{Cov}(\mathbf n)$, which gives $\tau\,\boldsymbol\delta\cdot\operatorname{Cov}(\mathbf n)^{-1}\boldsymbol\delta$; and the spread $2|\mathbf b_\tau|$ gives the slope bound.

**6. Crossing curves.** Right. With $a=(1-t^2)^2/(4\tau)$ the azimuthal average is $e^{-a/2}I_0(a/2)$. The heights with
$1-|t|\gtrsim\sqrt\tau$ give $\frac{2\sqrt\tau}{\sqrt\pi}\cdot\frac L4=\frac{\sqrt\tau L}{2\sqrt\pi}$ up to $O(\sqrt\tau)$. The relative error $O(1/a)$ also
integrates to $O(\sqrt\tau)$, and the rest has $\nu$-mass $O(\sqrt\tau)$. The limit law and the excess follow.

## Minor issues and nits

1. **Statement 2, step ⟨1⟩2.** "In that proof (step ⟨2⟩3)" is ambiguous: the proof of `al-entropic`, Statement 3, has two steps with that number. Write "In that proof (step $\langle1\rangle3$, sub-step $\langle2\rangle3$)".
2. **Header, `depends`.** Statement 1(b) uses the cap lemma of `al-flow`. Write "[al-flow]{.node}, Lemma (i) and Statements 1(a), (c), (d) and 2(b), (e)."
3. **Statement 7, step ⟨1⟩1.** The sentence on (d) can go: Statement 7 says nothing about the mean cost. If it stays, add the missing half, since the brackets give only concavity: "For (d) use also that $\psi'(\beta)$ is the mean cost above the roof ([rb-analysis]{.node}, proof of Statement 5)."

## The two standards

**Elementary.** Nothing new is undefined. **From the Book.** H5(ii) isolates the one place where smoothness mattered, and
Statement 4 now rests on the expansion alone, which is its natural hypothesis.

## Checked

By hand: the six items above. Numerically: the weak form of H6 on the example above; the constants of the two creased
rows from a finite dual problem, 0.980829 and 0.979512, with weights ⅓, ⅓, ⅙, ⅙ at the centre. Compared with
`runs/qubit/cooling/study.json`: the creased and open-side rows, the third weight 1.4e-7, the slope 0.28209 and the
constants 0.67517, 0.58346, 0.67512. Not done: the suite was not rerun, the solver's code and its new guard were not read.

## What a reader from another provider should still look at

Both readings so far are by the author's model, so a shared blind spot is possible. In this order:

1. **Statement 3, step ⟨1⟩4, whole.** In ⟨2⟩1: the uniform convergence of $G_\tau$ with first derivatives, and the passage from an error across $E$ to $\mathbf d_\tau=o(\sqrt\tau)$. Then the formula for $D(\mu_\tau\Vert\kappa_\tau)$ in the QED sub-step. Everything new rests on this.
2. **Statement 4, step ⟨1⟩2 (ii) and step ⟨1⟩5**, and the comparison with the conjecture, since that is the headline claim.
3. **Statement 5(a)**, with a numerical check of their own; there is none but the author's.
4. **Prior work.** Neither reading searched beyond the six papers named in round 1. The place to look is Laplace asymptotics and entropic penalties under *moment* constraints, and low-temperature limits of exponential families. Hwang (1980) should be read in the original.
