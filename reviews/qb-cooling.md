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


# Review of qb-cooling — round 3 (second reader, wave 8, 2026-12-22; had not seen the rounds above)
Reviewer: GPT-6.2 Sol  
Verdict: FIX NEEDED

### Blockers

None. All seven numbered statements survive the proof checks below.

### Major issues

1. **Overlapping contact patches double-count mass.** In `src/qubit/cooling/cooling.py`, `warm_patches` rejects a large absolute patch radius and tests the gap on each patch edge, but never checks the separation of contacts (lines 121–146). The node's claimed refusal near line 757 and the test for geometrically oversized patches do not cover this. At `tau=1e-4`, `r=0`, use four contacts `±(sin(a),0,cos(a))`, `±(-sin(a),0,cos(a))` with `a=1e-5`, and the continuous gap `1-max_j n·q_j`, which is quadratic and positive definite near each zero. The patches pass the edge test and are nearly identical in each pair. The mean-zero fit is untilted by inversion symmetry. Independent octant integration of `exp((sin(a)|n_x|+cos(a)|n_z|-1)/tau)` gives a reduced price of `9.2095428375`, while the patch solver returns `8.5163959993`. The error is almost exactly `-log(2)`. Reject pairs of centers at angular separation at most `2*reach*sqrt(2*tau)`, a sufficient condition for possible overlap, or partition the sampled area into disjoint patches. If using the rejection, say “The patch solver requires disjoint patches and rejects overlapping bounding caps.” Regression test the four distinct contacts above.

2. **The band solver truncates by gap before fitting the mean.** In `warm_band` (lines 211–217), dropping every node with `g/tau >= 200` can remove appreciable mass *after* tilting. For `g=z^2`, `tau=1e-4`, `r=(0,0,0.135)`, the documented input requirements hold, and the true fitted height law is a truncated Gaussian of standard deviation about `0.00707` centered at `0.135`. The cutoff drops `|z|>=sqrt(0.02)`, cutting into the Gaussian. The true reduced price is `186.9759524236` and the solver returns `187.4938367115`. For mean height `0.7` the solver raises an error saying the mean is outside the hull, even though it is in the open ball. Keep the finite quadrature nodes and let log-sum-exp handle the final tilted exponent. When the tilt takes the law away from the refined bands, compare refitted prices and moments on a finer rule or use whole-sphere quadrature. Document that a fit requires resolving the *tilted* law.

3. **The claimed refusal of nonfinite costs fails in the cold solvers.** The node (line 757) claims this refusal and tests it only for `warm`. The patch solver forwards NaNs to SVD, which raises `LinAlgError: SVD did not converge`. The band solver silently drops NaNs from the grid and returns a finite price, e.g. `4.8451316563` for `z^2` replaced by NaN on `|z|<0.001`, `tau=1e-4`, `r=0`. Validate the shape and finiteness of every evaluated cost array before use, including the rotated evaluation in `warm`, and raise `ValueError("the cost must be finite at every quadrature point")`. A finite grid only checks sampled points. Add refusal tests for both cold solvers. These three failures are reproducible with `reproduce_solver.py`.

4. **The finite linear-program comparison cites the wrong value and overstates the spherical rate.** In “Prior work,” line 730, Weed's Theorem 1 bounds the *linear objective evaluated at the penalised solution*, not the minimum of the *penalised objective*. Its gap is the minimum over strictly suboptimal vertices and can coexist with ties among optimal vertices. On the two-point probability simplex with costs 0 and 1 and uniform reference, the regularised value is `tau log(2)-tau log(1+exp(-1/tau))`, while the linear objective of the fitted weights is `1/(1+exp(1/tau))`. Even with the negative Shannon entropy convention of Weed, costs `(0,0,1)` on a three-point simplex give penalised value `-tau log(2+exp(-1/tau))`. The comparable spherical mean-cost excess is `alpha tau+o(tau)` by Statement 3(d). The spherical regularised price has the claimed leading order when `alpha>0` and the expansion applies, and an affine cost already contradicts the unqualified assertion. Replace with “Weed, Theorem 1, proves exponential convergence of the unpenalised linear objective at the entropy-penalised minimiser, using the gap between the optimal value and the values of strictly suboptimal vertices. Here, in the cases with footprint exponent $\alpha>0$ covered above, the mean-cost excess is $\alpha\tau+o(\tau)$ and the regularised value has a leading excess of $\alpha\tau\log(1/\tau)$.”

### Minor issues and nits

- **Step 3 ⟨1⟩4, transverse derivative and ball map (lines 305–307).** On the support, $n\cdot e=r\cdot e$ for $e\in E^\perp$. Thus $e\cdot Me=|e|^2-(e\cdot r)^2\ge(1-|r|^2)|e|^2$, which is a direct lower bound and also exhibits the dependence at rank-one boundary. Add “For a ball of radius $a$, take $|T^{-1}G_\tau(\beta^*,0)|\le a/2$ so that the contraction maps the ball to itself.” The two omitted inequalities follow from the hypotheses.
- **Step 4 error term (line 492).** “$O(\sqrt\tau)$ of it” follows an integral equal to zero. Replace with “After dividing the integral in H5(i) by $\sqrt\tau$, the leading odd Gaussian integral is zero and the error is $O(\sqrt\tau)$.”
- **Step 5(a) tube injectivity (line 536).** Local injectivity follows from the displayed derivatives at $t=0$. If there are collisions in arbitrarily thin strips, their two base points have subsequences converging to the same point on the embedded curve, which contradicts local injectivity there. Add this to the compactness argument.
- **Finite-temperature interpretation after Statement 5 (line 581).** The “warm at every temperature” wording suggests that the azimuth marginal is already the rebit law. At $z_0=0$ and small nonzero $x$, the hot limit on the sphere is the tilt from 1(b). Its azimuth mean of $\cos\theta$ is $(3\pi/8)x+O(x^3)$, from $\mathbb E_\nu[\sqrt{1-z^2}]=\pi/4$ and $\mathbb E_\nu[n_x^2]=1/3$. The warm circle law of that prescribed mean has $\mathbb E[\cos\theta]=x$. Replace with “The cost depends only on the height. In the zero-temperature limit the azimuth law is the zero-cost fitted law on the circle at mean $x/\rho_0$.”
- **Scope in the circle comparison (lines 666–669).** Positive-length zero sets can have several arcs or no arcs at all for continuous costs. For example take a positive-measure closed nowhere-dense subset of one arc together with its antipodal copy and set $f$ to the distance to that set at mean zero. Dominated convergence gives the restricted uniform footprint with exponent zero. Replace the circle table entry with “positive-length contact set, $\alpha=0$.” On the sphere, state the two exponents under the hypotheses of Statements 4 and 5. For the edge example, replace “Statement 4 has no hypothesis on where $\mathbf r$ lies” with “Statement 4 allows an interior Bloch mean on the boundary of the contact hull.”
- **Rebit coordinates (line 673).** The displayed cosine-sine pair is the dictionary's $(z,x)$, rather than its $(x,z)$. State the coordinate order and explicitly write $R_f^{\mathbb R}$ when comparing sphere and circle roofs.
- **Transport citations (lines 726–728).** Add “infinitesimally twisted with bounded compactly supported marginal densities” for Carlier–Pegon–Tamanini Theorem 1.1. Nutz–Zhong Theorems 1.9–1.10 assume compact disjoint supports and Lipschitz densities in Assumption 1.1, and give selection relative to a weighted product disintegration on each ray. Aryan–Ghosal Theorem 1.1 describes selection for continuous strictly positive densities on the compact supports. For De March, specify that Theorem 5.5 compares the mean cost of the entropic plan with a particular dual bound built using the concave envelope. Its Eq. (5.7) uses ratios of reference densities as well as weights and Hessian determinants. For Carlier–Malamut–Sylvestre, state that the moment constraint is conditional on the first coordinate in a transport problem with fixed marginals, and that the rate uses their Hölder assumptions.
- **Numerical scope wording (lines 736–759).** The off-axis height test integrates the partition function at the slope returned by the solver, while the axial tests also fit the slope independently. Describe that distinction. The rotated-grid price comparison is a resolution diagnostic. Arbitrarily narrow continuous features can lie between both grids. `laplace_weight` should also check positive definiteness or explicitly require it as a caller precondition, since $\operatorname{diag}(-1,-1)$ has positive determinant.
- **Opening example (line 10).** As stated, six zeros do not guarantee that only the corners are cheapest, or that the warm density concentrates there. Write “A nonnegative price that vanishes exactly at the six corners…”. The curvature-weight interpretation of those spots uses the quadratic hypothesis later in the node.

### The two standards

**Elementary.** The node defines the probability and geometry used by its theorems. In the proof, the contraction argument can be made self-contained by iterating the map and summing the geometric bound on successive differences. “Infinitesimally twisted” in the proposed citation correction means the matrix of mixed derivatives is invertible. No further theory from the prior-work paragraph is used.

**From the Book.** Use the identity $e\cdot Me=|e|^2-(e\cdot r)^2$ to simplify the transverse argument. In 3(d), the fitted law at $\beta$ directly gives the line of slope $\int(f-R_f)p_{1/\beta},d\nu$ supporting the concave value $\psi$ from above. Its two secants give the proof with no differentiation or reference. Steps 4 ⟨1⟩5 and 7 already give a short way to handle zero weights without controlling a divergent slope.

### Checked

### Statement 3, including step ⟨1⟩4

- ⟨1⟩1. The log-density shift is $g/\tau-\alpha L$. Integrating $y$ at the prescribed mean gives $R_f$, and an exponential tilt centered at $r$ adds zero to the entropy of every feasible law.
- ⟨1⟩2. Relative interior gives positive footprint mass a fixed distance into each forward half-space in $E$, uniformly by compactness of the unit sphere of $E$. Hence the log partition function is coercive. Its Hessian is positive definite on $E$ by the spanning condition. Its stationary mean lies in the same affine hull as $r$, and has zero error along $E$. Entropy relative to the resulting fitted probability proves uniqueness.
- ⟨1⟩3. The lower bound at $\beta^*$ and the recovery upper bound squeeze the optimal entropy. The reference tilt of $\kappa_\tau$, normalized, tends weakly to $\mu^*$ and its relative entropy from the fitted law tends to zero. The square-root-density bound gives an $L^1$ error tending to zero.
- ⟨1⟩4, ⟨2⟩1. Weak convergence controls the normalized integrals and first derivatives uniformly on compact parameter sets by a finite net in the sup norm. At the limit point the derivative has blocks $C$ in the tangent directions and $P_{E^\perp}M$ in the perpendicular directions. The positive definite covariance on $E$ and the transverse bound in the nits give invertibility even for an antipodal chord. Solve first for the $E$-projected mean with $d=0$. H5(i), divided by a normalizer bounded away from zero, makes the remaining vector $o(\sqrt\tau)$. The local inverse estimate gives the full exact correction with $d_\tau=o(\sqrt\tau)$. For full $E$ the initial tilt already gives the exact mean. Rank one would break this argument and is excluded by H1.
- ⟨1⟩4, ⟨2⟩2. Convexity of $logint e^{-\beta g}d\nu$ at $\beta$ and $\beta/2$ bounds the mean gap by $2(alphalog 2+o(1))/\beta$. Bounded tilts preserve the bound.
- ⟨1⟩4, ⟨2⟩3. For nonnegative $C^2$ gaps the bound $|g'|^2\le2M_g g$ follows by optimizing the quadratic upper bound along a great circle. The angular push is at most $2|d|$. Its integrated gap increase divided by $\tau$ is $O(|d|/\sqrt\tau+|d|^2/\tau)$.
- ⟨1⟩4, last step. The surface Jacobian of the shift-and-normalize map is $(1+n\cdot d)/|n+d|^3$, so the logarithm contributes $O(|d|)$. Changing variables gives the displayed formula with the stated signs. H5(ii) controls the only term multiplied by $1/\tau$.
- ⟨1⟩5. For full $E$, uniqueness of the Gibbs fit identifies the exact slope with $b_0+\tau\beta_\tau$.
- ⟨1⟩6. Secants at $\lambda\beta$ with $\lambda>1$ and $0<\lambda<1$ squeeze $\betapsi'(\beta)$ to $\alpha$, including $\alpha=0$. Subtracting $\betapsi'(\beta)$ gives the entropy constant.
- Part (e). The larger cost gives a recovery upper bound with the same $D^*$, and the original footprint supplies the matching lower bound and the reference tilt for convergence.

### Statement 4 compared clause by clause with the conjecture in al-entropic

| Conjecture clause | Check at rank two |
| --- | --- |
| Ambient rank and mean | Any support of complex dimension two identifies unitarily with the sphere of rays in $\mathbb C^2$. The invariant laws agree, the eigenvalues are $(1\pm|r|)/2$, and full rank is exactly $|r|<1$. Rank one uses a single ray on its own support. |
| Continuous cost and optimal witness | $H=a_0 I+b_0cdotsigma$ gives $\operatorname{Tr}(HP(n))=a_0+b_0\cdot n$. The optimal witness from rf-duality has zero gap on the declared contact set. |
| Finitely many nondegenerate twice-differentiable contacts | In the dictionary's local complex coordinate $w$ the angle is $2\arctan|w|$. Its differential has length multiplier two, so the Hessian is $4G_j$ up to an orthogonal coordinate change. The conjecture's smoothness implies H6, which only needs the second-order expansion at the contacts. Continuity suffices away from them. |
| Relative entropy weight | In two tangent dimensions, $a_j=(\det(4G_j))^{-1/2}=A_j/2$. This adds the same $\log 2$ to every objective value. The minimising weights are unchanged. The price constant uses the normalized spherical measure and therefore $A_j$. |
| All optimal laws and uniqueness | The projector constraint plus trace agrees exactly with the simplex and mean constraints of $\mathcal W$. Compactness and strict convexity give uniqueness. The derivative of $wlog w$ at zero proves positivity on every feasible contact, and permits forced zeros elsewhere. |
| Weak convergence for every full-rank mean | The all-positive case follows from Statement 3. On proper hull faces the proof lifts the gap at the unused contacts for a recovery trial, and separately retains all contacts for the entropy lower bound. No bounded field correction is required on such faces. |
| Creased example and added conclusions | Near a contact the active branch is $k_j(1-n\cdot q_j)/2$, giving $G_j=(k_j/2)I$ and $A_j=1/k_j$. Branch changes away from the contact are allowed. The $\pm x$ pair gets $k_y/(k_x+k_y)$ at the centre for symmetric pairs. The conjecture is about selection. Statement 4 additionally supplies the price and mean-cost terms. The subsequent smooth-manifold analogue in al-entropic is a separate assertion, partly addressed by Statement 5. |

- ⟨1⟩1. In angle coordinates scaling the two tangent axes by $\sqrt\tau$ gives the normalized Gaussian mass $(2\pi)/(4pisqrt{\det G_j})$. Away from the contact discs a strictly positive gap gives an exponential tail.
- ⟨1⟩2. Every $e\in E^\perp$ annihilates each $q_j-r$. The $\sqrt\tau$ term is an odd linear Gaussian moment. A shift by $o(\sqrt\tau)$ changes the quadratic term by $o(\tau)$ after averaging. The Peano remainders divided by $\tau$ are dominated by a quadratic polynomial times the same Gaussian. Thus both parts of H5 hold even with only H6.
- ⟨1⟩3–4. A feasible positive combination implies relative interior. Entropy is strictly convex, and moving toward any feasible vector that charges another contact reduces entropy by a positive coefficient times $epsilonlogepsilon$ at its zero entry.
- ⟨1⟩5. Raising the gap away from the active contacts only gives the upper bound. For the lower bound, a partition by nearest contact gives the discrete entropy by Jensen's inequality, with each unnormalized cell mass tending to $A_j$. Every subsequential cell-weight limit is feasible by concentration and preserves the mean. It must give the unique minimum.
- Error term. For a cubic remainder the exponential difference is bounded using $|e^{-a}-e^{-b}|\le |a-b|e^{-\min(a,b)}$. This gives $O(\sqrt\tau)$ for the tilted partition functions and their first derivatives, and $O(\tau)$ for the transverse first moment because its leading term is odd. The inverse estimate gives $d=O(\tau)$, leading to $O(\sqrt\tau)$ in the reduced objective and $O(\tau^{3/2})$ in price. This uses full active support, as stated.

### Statement 5 and the independent numerical check

- ⟨1⟩1. A unit-speed tangent and its crossing normal give the Jacobian $\cos t-arkappasin t$. The $C^2$ expansion is uniform on the finite compact union, with a positive lower bound on $\gamma$. Integrating the normal Gaussian with normalized area yields $1/\sqrt{8pigamma}$ per unit arclength. The isolated wells contribute $O(\tau)$ to the unscaled measure, and the rest has exponential decay.
- ⟨1⟩2. A connected embedded closed curve in an affine plane and on the sphere covers the corresponding circle. A union of disjoint such curves in one plane therefore consists of one circle. The odd normal first moment gives H5(i) when there are no isolated contacts. Global $C^2$ gives H5(ii), and full $E$ needs neither. H7 makes H4 hold because the density is positive on all of $\Gamma$.
- ⟨1⟩3. Isolated contacts off the plane can give an order $\sqrt\tau$ transverse error after the footprint rescaling, so this case genuinely needs a different recovery trial. A smooth nonnegative bump equal to zero near $\Gamma$ and positive at the finite extra contacts removes that contribution in the trial. A law supported on $\Gamma$ keeps the cold value unchanged, and the footprint is identical. Statement 3(e) transfers the expansion and limit back to the original cost.
- Part (b). Jensen in the height gives the cold roof and its supporting slope. On the height-$z_0$ circle the crossing derivative of the height has magnitude $\rho_0$, so $\gamma=2\rho_0^2$. The circumference cancels that radius in the footprint, giving total mass $sqrtpi/2$. The fitted azimuth is the rebit law at the rescaled mean. At $x=0$ the uniform law follows with $k=0$.

I integrated in height and azimuth, using $d\nu=dz,d\theta/(4\pi)$, and solved the finite-temperature moment equations directly. For a graph $z_c(\theta)$ with $g=a(\theta)(z-z_c)^2+o((z-z_c)^2)$ at fixed azimuth, this gives the limiting density $sqrtpi/(4pisqrt a)$ per unit azimuth independently of the tube proof. For a defining function $H$ of the curve and $g=F H^2$, the sphere metric gives $|\nabla_{S^2}H|=|H_z|,|dmathbf c/d\theta|$ along the graph. Thus the two densities coincide with $\gamma=2F|\nabla_{S^2}H|^2$.

- Nonplanar case, $g=(z-0.31(x^2-y^2)-0.14xy)^2(1+0.55x)$, $r=(0.11,0.08,0.025)$. The defining equation is $z=c(\theta)(1-z^2)$ with a single smooth root in $(-1,1)$ and positive height derivative there. The four axial azimuths give pairs at opposite heights of magnitude about $0.285$, whose tetrahedron strictly contains $r$. The limiting footprint mass is $0.8653232364$ and $D^*=0.2221857468$. At $\tau=10^{-7}$, the reduced price constant is $0.2221857432$, the gap over $\tau$ is $0.5000000035$, and the second moment of $x$ is $0.5166593479$ versus limit $0.5166593901$.
- Planar case with an isolated pole, $g=z^2(1-z)(1+0.65x)(1+0.25z)$, $r=(0.22,-0.17,0)$. The equator curvature is positive, the pole is a nondegenerate isolated contact, and this mean is in the open equatorial disc. At $\tau=10^{-7}$ the reduced price constant is $0.2152299008$ versus $D^*=0.2152308932$, the gap over $\tau$ is $0.5000008536$, and the second moment of $x$ is $0.5199042166$ versus limit $0.5199043472$. The mass in $z>0.8$ drops from $8.59\times10^{-4}$ at $\tau=10^{-3}$ to $3.32\times10^{-8}$ at $\tau=10^{-8}$.
- For the node's height-square example with $r=(0.5,0,0.5)$, the mass and $D^*$ are $0.8862269255$ and $0.4887201041$. At $\tau=10^{-7}$ the reduced price constant differs by $3.07\times10^{-8}$ and the gap over $\tau$ is $0.4999999693$.
- Temperatures were $10^{-3},10^{-5},10^{-7},10^{-8}$, with no random sampling. Doubling quadrature orders from $(96,24)$ to $(192,48)$ changed the reported quantities by at most $1.1\times10^{-13}$. The largest mean residual was below $6\times10^{-15}$. Command `bin/light -- .venv/bin/python -B scratch/second-reader/qb-cooling/check_curves.py`.

### Statements 1, 2, 6, 7 and the scope examples

- **1(a), Gibbs law and differentials.** The log partition gradient is the mean and its derivative is $\operatorname{Cov}(\mathbf n)/\tau$, positive definite because the Gibbs law is everywhere positive. Differentiating the dual value cancels the slope-variation terms. In the matrix convention $\operatorname{Tr}(\sigma_isigma_j)=2\delta_{ij}$ and $\Delta=\boldsymboldeltacdot\boldsymbolsigma/2$ produce exactly the displayed vector Hessian. The operator spread is $2|b_\tau|$, and $\lambda_{\min}=(1-|r|)/2$ gives line 103.
- **1(b), affine cost.** Uniform height gives the partition $\sinh k/k$, the tilted mean is $\coth k-1/k$, and the derivative is a strictly positive variance. The intercept and affine term cancel in the fitted density at the shifted slope. At $r=0$ the law is uniform.
- **1(c), axial case.** Rotation invariance with uniqueness forces an axial field. Integrating out the angle gives the uniform height law. Completing the square gives the truncated Gaussian for $z^2$ and the error-function value at the centre.
- **2, first bound.** The angular cap shrinks the mean by $s$ and has mass $1-s$. Blurring a preparation of $r/s$ gives exactly $r$. The amount of extra mixing before blurring is $|r|(1-s)/(s(1-|r|))$, including the equality case $s=|r|$. Cap concentration gives the entropy term.
- **2, constants and sharpness.** Opposite geodesic directions cancel the linear term in the cost. The radial Haar weight $\sin t$ is proportional to $t$ times a decreasing factor, so its average of $t^2$ is at most $h^2/2$. With $h=\sqrt\tau$, $(1-s)/s<\tau/3$ and $\log4+2\log((1/2)/\sin(1/2))<3/2$. Quadratic antipodal contacts and the two linear pole wells attain the two leading coefficients.
- **6, octahedron.** Nonnegativity and the six zeros give the roof's zero hull. At $e_x$ the quadratic gap is $c n_y^2+b n_z^2$, giving $A_x=1/(4\sqrt{bc})$. Each product $w_+w_-=t^2A^2$ together with the pair's prescribed difference gives the weights. The normalization is strictly increasing from $\sum|r_i|$ to infinity. For $(1,4,9)$ the widths are $(1/24,1/12,1/8)$, the central constant is $\log2$, and the six given noncentral weights satisfy the mean, normalization, and common $t^2=189/80$. On the specified face only the three positive contacts can contribute.
- **7, circle version.** The same gap identity, entropy comparison and shift-and-normalize recovery work with the ambient plane and arc-length Jacobian. Rescaling the angular coordinate gives each $A_j=(2pigamma_j)^{-1/2}$. The transverse first moment is odd for a chord, and the same Peano estimate controls the push. Lifting inactive wells and partitioning into nearest-contact arcs proves the price on open polygon sides. The accepted rb-analysis Statement 4 covers the polygon interior price and the unique chord and side limits. The new price at those latter means is genuinely additional.
- **Scope examples.** For the two circles in al-entropic the boundary mean forces the two farthest east points, and the normal height and azimuth scales are respectively $\sqrt\tau$ and $\tau^{1/4}$. The linked upper and lower bounds reproduce exponent $3/4$. For the equator and north pole every optimal law at positive height $s$ assigns exactly $s$ to the pole. The al-entropic mixed example proves the rate for a related two-pole cost, and the node labels its one-pole calculation numerical. For the degenerate coupled well, split $u+v^2$ from $v$ after rescaling, giving $ \mathbb E[e^{\lambda u}]=e^{\lambda^2/4}\mathbb E[e^{-\lambda v^2}]$. The derivative at zero is strictly negative. The support and scale claimed for the counterexample to dropping H5(i) follow. For the crossing example, azimuth integration gives $e^{-a/2}I_0(a/2)$ and the range $\sqrt\taull1-|z|\ll1$ gives $L/(2sqrtpi)$ in the mass over $\sqrt\tau$. At positive distance from the poles the mass is $O(\sqrt\tau)$, and symmetry gives the two equal limiting weights. The cited rb-analysis oscillating-wells construction indeed yields distinct limits by using two phase subsequences of the sublevel widths.
- **Independent finite-contact numbers.** The separate script uses a disjoint cube-face quadrature of the whole sphere and a shifted uniform angular quadrature on the circle. At $\tau=10^{-7}$ it finds the following reduced price minus its predicted constant: octahedron centre $-1.0000\times10^{-7}$, noncentral $-9.6361\times10^{-8}$, and face $-1.6229\times10^{-6}$. The symmetric creased example has constant $0.9808292537$ and $\pm x$ mass $0.6666666667$. The circle triangle side gives constant error $-1.2552\times10^{-6}$ and third-contact mass $1.4201\times10^{-7}$. Command `bin/light -- .venv/bin/python -B scratch/second-reader/qb-cooling/check_points.py`.

### Dependencies, prior work and replay

- In `dag.md`, qb-setup, rf-duality, al-flow, an-fieldfit, al-entropic and rb-analysis are each accepted. I checked qb-setup 1, rf-duality 3 and 3(a), al-flow's cap lemma (i), 1(a,c,d), 2(b,e) and the concluding remark, an-fieldfit 1(ii,iii) and 2, al-entropic 3(a,c,d,e(i)), 4(c,d), 5(b), the open conjecture and the two examples after 4, and rb-analysis 1 ⟨1⟩1 and 2–4. Their support, positivity or interior hypotheses hold where used. The sphere's angle uses half-angle sine for projector distance, and thermal logarithms are natural throughout.
- I read the relevant local theorem and equation passages in De Bortoli–Desolneux (Theorem 1 and §3.1.2 Proposition 6), Ievlev (introduction), Carlier–Pegon–Tamanini (Theorem 1.1 and Corollary 2.4), Nutz–Zhong (Theorems 1.9–1.10), Aryan–Ghosal (Theorem 1.1), Gwozdz (Theorem 1.2), De March (Theorem 5.5 and Eq. (5.7)), Carlier–Malamut–Sylvestre (Propositions 5.1 and 5.3) and Weed (Definition 1 and Theorem 1). The comparison with older fixed-marginal results is supportable with the corrections above. Hwang's article landing pages were available but the original text was inaccessible, so the specific manifold claim remains checked through the two local secondary sources. [Project Euclid](https://doi.org/10.1214/aop/1176994579) and [JSTOR](https://www.jstor.org/stable/2243019).
- The repository command `bin/light -- .venv/bin/python -B -m pytest -p no:cacheprovider test/qubit/cooling` passed all 17 tests. Its one warning came from deliberate division by zero in the refusal test. The tests include genuine closed forms and independent axial integration, but generally exercise moderate, well-resolved examples.
- Replayed `study.py` and all three invocations of `attack.py` into scratch using `replay.py`. All 1,125 numeric JSON entries matched the tracked runs exactly. The random seeds 11 and 12 produce 10 two-contact, 7 three-contact and 1 four-contact test, and 6 unresolved trials. The worst reduced constant errors are $3.603\times10^{-4}$ and $3.565\times10^{-5}$ at the two temperatures. The reported worst mean-cost coefficient error at $10^{-7}$ is below $1.44\times10^{-6}$. The replay does not certify the inferred contacts or verify positivity off the grids. The separate scripts above use no code from the node for their numerical predictions.


# Review of qb-cooling — round 4 (second reader, wave 8, 2026-12-22; had read round 3 and the answer to it)
Reviewer: GPT-6.2 Sol  
Verdict: FIX NEEDED

### Blockers

None. All seven numbered statements survive the proof checks below.

### Major issues

1. **Overlapping contact patches double-count mass.** In `src/qubit/cooling/cooling.py`, `warm_patches` rejects a large absolute patch radius and tests the gap on each patch edge, but never checks the separation of contacts (lines 121–146). The node's claimed refusal near line 757 and the test for geometrically oversized patches do not cover this. At `tau=1e-4`, `r=0`, use four contacts `±(sin(a),0,cos(a))`, `±(-sin(a),0,cos(a))` with `a=1e-5`, and the continuous gap `1-max_j n·q_j`, which is quadratic and positive definite near each zero. The patches pass the edge test and are nearly identical in each pair. The mean-zero fit is untilted by inversion symmetry. Independent octant integration of `exp((sin(a)|n_x|+cos(a)|n_z|-1)/tau)` gives a reduced price of `9.2095428375`, while the patch solver returns `8.5163959993`. The error is almost exactly `-log(2)`. Reject pairs of centers at angular separation at most `2*reach*sqrt(2*tau)`, a sufficient condition for possible overlap, or partition the sampled area into disjoint patches. If using the rejection, say “The patch solver requires disjoint patches and rejects overlapping bounding caps.” Regression test the four distinct contacts above.

2. **The band solver truncates by gap before fitting the mean.** In `warm_band` (lines 211–217), dropping every node with `g/tau >= 200` can remove appreciable mass *after* tilting. For `g=z^2`, `tau=1e-4`, `r=(0,0,0.135)`, the documented input requirements hold, and the true fitted height law is a truncated Gaussian of standard deviation about `0.00707` centered at `0.135`. The cutoff drops `|z|>=sqrt(0.02)`, cutting into the Gaussian. The true reduced price is `186.9759524236` and the solver returns `187.4938367115`. For mean height `0.7` the solver raises an error saying the mean is outside the hull, even though it is in the open ball. Keep the finite quadrature nodes and let log-sum-exp handle the final tilted exponent. When the tilt takes the law away from the refined bands, compare refitted prices and moments on a finer rule or use whole-sphere quadrature. Document that a fit requires resolving the *tilted* law.

3. **The claimed refusal of nonfinite costs fails in the cold solvers.** The node (line 757) claims this refusal and tests it only for `warm`. The patch solver forwards NaNs to SVD, which raises `LinAlgError: SVD did not converge`. The band solver silently drops NaNs from the grid and returns a finite price, e.g. `4.8451316563` for `z^2` replaced by NaN on `|z|<0.001`, `tau=1e-4`, `r=0`. Validate the shape and finiteness of every evaluated cost array before use, including the rotated evaluation in `warm`, and raise `ValueError("the cost must be finite at every quadrature point")`. A finite grid only checks sampled points. Add refusal tests for both cold solvers. These three failures are reproducible with `reproduce_solver.py`.

4. **The finite linear-program comparison cites the wrong value and overstates the spherical rate.** In “Prior work,” line 730, Weed's Theorem 1 bounds the *linear objective evaluated at the penalised solution*, not the minimum of the *penalised objective*. Its gap is the minimum over strictly suboptimal vertices and can coexist with ties among optimal vertices. On the two-point probability simplex with costs 0 and 1 and uniform reference, the regularised value is `tau log(2)-tau log(1+exp(-1/tau))`, while the linear objective of the fitted weights is `1/(1+exp(1/tau))`. Even with the negative Shannon entropy convention of Weed, costs `(0,0,1)` on a three-point simplex give penalised value `-tau log(2+exp(-1/tau))`. The comparable spherical mean-cost excess is `alpha tau+o(tau)` by Statement 3(d). The spherical regularised price has the claimed leading order when `alpha>0` and the expansion applies, and an affine cost already contradicts the unqualified assertion. Replace with “Weed, Theorem 1, proves exponential convergence of the unpenalised linear objective at the entropy-penalised minimiser, using the gap between the optimal value and the values of strictly suboptimal vertices. Here, in the cases with footprint exponent $\alpha>0$ covered above, the mean-cost excess is $\alpha\tau+o(\tau)$ and the regularised value has a leading excess of $\alpha\tau\log(1/\tau)$.”

### Minor issues and nits

- **Step 3 ⟨1⟩4, transverse derivative and ball map (lines 305–307).** On the support, $n\cdot e=r\cdot e$ for $e\in E^\perp$. Thus $e\cdot Me=|e|^2-(e\cdot r)^2\ge(1-|r|^2)|e|^2$, which is a direct lower bound and also exhibits the dependence at rank-one boundary. Add “For a ball of radius $a$, take $|T^{-1}G_\tau(\beta^*,0)|\le a/2$ so that the contraction maps the ball to itself.” The two omitted inequalities follow from the hypotheses.
- **Step 4 error term (line 492).** “$O(\sqrt\tau)$ of it” follows an integral equal to zero. Replace with “After dividing the integral in H5(i) by $\sqrt\tau$, the leading odd Gaussian integral is zero and the error is $O(\sqrt\tau)$.”
- **Step 5(a) tube injectivity (line 536).** Local injectivity follows from the displayed derivatives at $t=0$. If there are collisions in arbitrarily thin strips, their two base points have subsequences converging to the same point on the embedded curve, which contradicts local injectivity there. Add this to the compactness argument.
- **Finite-temperature interpretation after Statement 5 (line 581).** The “warm at every temperature” wording suggests that the azimuth marginal is already the rebit law. At $z_0=0$ and small nonzero $x$, the hot limit on the sphere is the tilt from 1(b). Its azimuth mean of $\cos\theta$ is $(3\pi/8)x+O(x^3)$, from $\mathbb E_\nu[\sqrt{1-z^2}]=\pi/4$ and $\mathbb E_\nu[n_x^2]=1/3$. The warm circle law of that prescribed mean has $\mathbb E[\cos\theta]=x$. Replace with “The cost depends only on the height. In the zero-temperature limit the azimuth law is the zero-cost fitted law on the circle at mean $x/\rho_0$.”
- **Scope in the circle comparison (lines 666–669).** Positive-length zero sets can have several arcs or no arcs at all for continuous costs. For example take a positive-measure closed nowhere-dense subset of one arc together with its antipodal copy and set $f$ to the distance to that set at mean zero. Dominated convergence gives the restricted uniform footprint with exponent zero. Replace the circle table entry with “positive-length contact set, $\alpha=0$.” On the sphere, state the two exponents under the hypotheses of Statements 4 and 5. For the edge example, replace “Statement 4 has no hypothesis on where $\mathbf r$ lies” with “Statement 4 allows an interior Bloch mean on the boundary of the contact hull.”
- **Rebit coordinates (line 673).** The displayed cosine-sine pair is the dictionary's $(z,x)$, rather than its $(x,z)$. State the coordinate order and explicitly write $R_f^{\mathbb R}$ when comparing sphere and circle roofs.
- **Transport citations (lines 726–728).** Add “infinitesimally twisted with bounded compactly supported marginal densities” for Carlier–Pegon–Tamanini Theorem 1.1. Nutz–Zhong Theorems 1.9–1.10 assume compact disjoint supports and Lipschitz densities in Assumption 1.1, and give selection relative to a weighted product disintegration on each ray. Aryan–Ghosal Theorem 1.1 describes selection for continuous strictly positive densities on the compact supports. For De March, specify that Theorem 5.5 compares the mean cost of the entropic plan with a particular dual bound built using the concave envelope. Its Eq. (5.7) uses ratios of reference densities as well as weights and Hessian determinants. For Carlier–Malamut–Sylvestre, state that the moment constraint is conditional on the first coordinate in a transport problem with fixed marginals, and that the rate uses their Hölder assumptions.
- **Numerical scope wording (lines 736–759).** The off-axis height test integrates the partition function at the slope returned by the solver, while the axial tests also fit the slope independently. Describe that distinction. The rotated-grid price comparison is a resolution diagnostic. Arbitrarily narrow continuous features can lie between both grids. `laplace_weight` should also check positive definiteness or explicitly require it as a caller precondition, since $\operatorname{diag}(-1,-1)$ has positive determinant.
- **Opening example (line 10).** As stated, six zeros do not guarantee that only the corners are cheapest, or that the warm density concentrates there. Write “A nonnegative price that vanishes exactly at the six corners…”. The curvature-weight interpretation of those spots uses the quadratic hypothesis later in the node.

### The two standards

**Elementary.** The node defines the probability and geometry used by its theorems. In the proof, the contraction argument can be made self-contained by iterating the map and summing the geometric bound on successive differences. “Infinitesimally twisted” in the proposed citation correction means the matrix of mixed derivatives is invertible. No further theory from the prior-work paragraph is used.

**From the Book.** Use the identity $e\cdot Me=|e|^2-(e\cdot r)^2$ to simplify the transverse argument. In 3(d), the fitted law at $\beta$ directly gives the line of slope $\int(f-R_f)p_{1/\beta},d\nu$ supporting the concave value $\psi$ from above. Its two secants give the proof with no differentiation or reference. Steps 4 ⟨1⟩5 and 7 already give a short way to handle zero weights without controlling a divergent slope.

### Checked

### Statement 3, including step ⟨1⟩4

- ⟨1⟩1. The log-density shift is $g/\tau-\alpha L$. Integrating $y$ at the prescribed mean gives $R_f$, and an exponential tilt centered at $r$ adds zero to the entropy of every feasible law.
- ⟨1⟩2. Relative interior gives positive footprint mass a fixed distance into each forward half-space in $E$, uniformly by compactness of the unit sphere of $E$. Hence the log partition function is coercive. Its Hessian is positive definite on $E$ by the spanning condition. Its stationary mean lies in the same affine hull as $r$, and has zero error along $E$. Entropy relative to the resulting fitted probability proves uniqueness.
- ⟨1⟩3. The lower bound at $\beta^*$ and the recovery upper bound squeeze the optimal entropy. The reference tilt of $\kappa_\tau$, normalized, tends weakly to $\mu^*$ and its relative entropy from the fitted law tends to zero. The square-root-density bound gives an $L^1$ error tending to zero.
- ⟨1⟩4, ⟨2⟩1. Weak convergence controls the normalized integrals and first derivatives uniformly on compact parameter sets by a finite net in the sup norm. At the limit point the derivative has blocks $C$ in the tangent directions and $P_{E^\perp}M$ in the perpendicular directions. The positive definite covariance on $E$ and the transverse bound in the nits give invertibility even for an antipodal chord. Solve first for the $E$-projected mean with $d=0$. H5(i), divided by a normalizer bounded away from zero, makes the remaining vector $o(\sqrt\tau)$. The local inverse estimate gives the full exact correction with $d_\tau=o(\sqrt\tau)$. For full $E$ the initial tilt already gives the exact mean. Rank one would break this argument and is excluded by H1.
- ⟨1⟩4, ⟨2⟩2. Convexity of $logint e^{-\beta g}d\nu$ at $\beta$ and $\beta/2$ bounds the mean gap by $2(alphalog 2+o(1))/\beta$. Bounded tilts preserve the bound.
- ⟨1⟩4, ⟨2⟩3. For nonnegative $C^2$ gaps the bound $|g'|^2\le2M_g g$ follows by optimizing the quadratic upper bound along a great circle. The angular push is at most $2|d|$. Its integrated gap increase divided by $\tau$ is $O(|d|/\sqrt\tau+|d|^2/\tau)$.
- ⟨1⟩4, last step. The surface Jacobian of the shift-and-normalize map is $(1+n\cdot d)/|n+d|^3$, so the logarithm contributes $O(|d|)$. Changing variables gives the displayed formula with the stated signs. H5(ii) controls the only term multiplied by $1/\tau$.
- ⟨1⟩5. For full $E$, uniqueness of the Gibbs fit identifies the exact slope with $b_0+\tau\beta_\tau$.
- ⟨1⟩6. Secants at $\lambda\beta$ with $\lambda>1$ and $0<\lambda<1$ squeeze $\betapsi'(\beta)$ to $\alpha$, including $\alpha=0$. Subtracting $\betapsi'(\beta)$ gives the entropy constant.
- Part (e). The larger cost gives a recovery upper bound with the same $D^*$, and the original footprint supplies the matching lower bound and the reference tilt for convergence.

### Statement 4 compared clause by clause with the conjecture in al-entropic

| Conjecture clause | Check at rank two |
| --- | --- |
| Ambient rank and mean | Any support of complex dimension two identifies unitarily with the sphere of rays in $\mathbb C^2$. The invariant laws agree, the eigenvalues are $(1\pm|r|)/2$, and full rank is exactly $|r|<1$. Rank one uses a single ray on its own support. |
| Continuous cost and optimal witness | $H=a_0 I+b_0cdotsigma$ gives $\operatorname{Tr}(HP(n))=a_0+b_0\cdot n$. The optimal witness from rf-duality has zero gap on the declared contact set. |
| Finitely many nondegenerate twice-differentiable contacts | In the dictionary's local complex coordinate $w$ the angle is $2\arctan|w|$. Its differential has length multiplier two, so the Hessian is $4G_j$ up to an orthogonal coordinate change. The conjecture's smoothness implies H6, which only needs the second-order expansion at the contacts. Continuity suffices away from them. |
| Relative entropy weight | In two tangent dimensions, $a_j=(\det(4G_j))^{-1/2}=A_j/2$. This adds the same $\log 2$ to every objective value. The minimising weights are unchanged. The price constant uses the normalized spherical measure and therefore $A_j$. |
| All optimal laws and uniqueness | The projector constraint plus trace agrees exactly with the simplex and mean constraints of $\mathcal W$. Compactness and strict convexity give uniqueness. The derivative of $wlog w$ at zero proves positivity on every feasible contact, and permits forced zeros elsewhere. |
| Weak convergence for every full-rank mean | The all-positive case follows from Statement 3. On proper hull faces the proof lifts the gap at the unused contacts for a recovery trial, and separately retains all contacts for the entropy lower bound. No bounded field correction is required on such faces. |
| Creased example and added conclusions | Near a contact the active branch is $k_j(1-n\cdot q_j)/2$, giving $G_j=(k_j/2)I$ and $A_j=1/k_j$. Branch changes away from the contact are allowed. The $\pm x$ pair gets $k_y/(k_x+k_y)$ at the centre for symmetric pairs. The conjecture is about selection. Statement 4 additionally supplies the price and mean-cost terms. The subsequent smooth-manifold analogue in al-entropic is a separate assertion, partly addressed by Statement 5. |

- ⟨1⟩1. In angle coordinates scaling the two tangent axes by $\sqrt\tau$ gives the normalized Gaussian mass $(2\pi)/(4pisqrt{\det G_j})$. Away from the contact discs a strictly positive gap gives an exponential tail.
- ⟨1⟩2. Every $e\in E^\perp$ annihilates each $q_j-r$. The $\sqrt\tau$ term is an odd linear Gaussian moment. A shift by $o(\sqrt\tau)$ changes the quadratic term by $o(\tau)$ after averaging. The Peano remainders divided by $\tau$ are dominated by a quadratic polynomial times the same Gaussian. Thus both parts of H5 hold even with only H6.
- ⟨1⟩3–4. A feasible positive combination implies relative interior. Entropy is strictly convex, and moving toward any feasible vector that charges another contact reduces entropy by a positive coefficient times $epsilonlogepsilon$ at its zero entry.
- ⟨1⟩5. Raising the gap away from the active contacts only gives the upper bound. For the lower bound, a partition by nearest contact gives the discrete entropy by Jensen's inequality, with each unnormalized cell mass tending to $A_j$. Every subsequential cell-weight limit is feasible by concentration and preserves the mean. It must give the unique minimum.
- Error term. For a cubic remainder the exponential difference is bounded using $|e^{-a}-e^{-b}|\le |a-b|e^{-\min(a,b)}$. This gives $O(\sqrt\tau)$ for the tilted partition functions and their first derivatives, and $O(\tau)$ for the transverse first moment because its leading term is odd. The inverse estimate gives $d=O(\tau)$, leading to $O(\sqrt\tau)$ in the reduced objective and $O(\tau^{3/2})$ in price. This uses full active support, as stated.

### Statement 5 and the independent numerical check

- ⟨1⟩1. A unit-speed tangent and its crossing normal give the Jacobian $\cos t-arkappasin t$. The $C^2$ expansion is uniform on the finite compact union, with a positive lower bound on $\gamma$. Integrating the normal Gaussian with normalized area yields $1/\sqrt{8pigamma}$ per unit arclength. The isolated wells contribute $O(\tau)$ to the unscaled measure, and the rest has exponential decay.
- ⟨1⟩2. A connected embedded closed curve in an affine plane and on the sphere covers the corresponding circle. A union of disjoint such curves in one plane therefore consists of one circle. The odd normal first moment gives H5(i) when there are no isolated contacts. Global $C^2$ gives H5(ii), and full $E$ needs neither. H7 makes H4 hold because the density is positive on all of $\Gamma$.
- ⟨1⟩3. Isolated contacts off the plane can give an order $\sqrt\tau$ transverse error after the footprint rescaling, so this case genuinely needs a different recovery trial. A smooth nonnegative bump equal to zero near $\Gamma$ and positive at the finite extra contacts removes that contribution in the trial. A law supported on $\Gamma$ keeps the cold value unchanged, and the footprint is identical. Statement 3(e) transfers the expansion and limit back to the original cost.
- Part (b). Jensen in the height gives the cold roof and its supporting slope. On the height-$z_0$ circle the crossing derivative of the height has magnitude $\rho_0$, so $\gamma=2\rho_0^2$. The circumference cancels that radius in the footprint, giving total mass $sqrtpi/2$. The fitted azimuth is the rebit law at the rescaled mean. At $x=0$ the uniform law follows with $k=0$.

I integrated in height and azimuth, using $d\nu=dz,d\theta/(4\pi)$, and solved the finite-temperature moment equations directly. For a graph $z_c(\theta)$ with $g=a(\theta)(z-z_c)^2+o((z-z_c)^2)$ at fixed azimuth, this gives the limiting density $sqrtpi/(4pisqrt a)$ per unit azimuth independently of the tube proof. For a defining function $H$ of the curve and $g=F H^2$, the sphere metric gives $|\nabla_{S^2}H|=|H_z|,|dmathbf c/d\theta|$ along the graph. Thus the two densities coincide with $\gamma=2F|\nabla_{S^2}H|^2$.

- Nonplanar case, $g=(z-0.31(x^2-y^2)-0.14xy)^2(1+0.55x)$, $r=(0.11,0.08,0.025)$. The defining equation is $z=c(\theta)(1-z^2)$ with a single smooth root in $(-1,1)$ and positive height derivative there. The four axial azimuths give pairs at opposite heights of magnitude about $0.285$, whose tetrahedron strictly contains $r$. The limiting footprint mass is $0.8653232364$ and $D^*=0.2221857468$. At $\tau=10^{-7}$, the reduced price constant is $0.2221857432$, the gap over $\tau$ is $0.5000000035$, and the second moment of $x$ is $0.5166593479$ versus limit $0.5166593901$.
- Planar case with an isolated pole, $g=z^2(1-z)(1+0.65x)(1+0.25z)$, $r=(0.22,-0.17,0)$. The equator curvature is positive, the pole is a nondegenerate isolated contact, and this mean is in the open equatorial disc. At $\tau=10^{-7}$ the reduced price constant is $0.2152299008$ versus $D^*=0.2152308932$, the gap over $\tau$ is $0.5000008536$, and the second moment of $x$ is $0.5199042166$ versus limit $0.5199043472$. The mass in $z>0.8$ drops from $8.59\times10^{-4}$ at $\tau=10^{-3}$ to $3.32\times10^{-8}$ at $\tau=10^{-8}$.
- For the node's height-square example with $r=(0.5,0,0.5)$, the mass and $D^*$ are $0.8862269255$ and $0.4887201041$. At $\tau=10^{-7}$ the reduced price constant differs by $3.07\times10^{-8}$ and the gap over $\tau$ is $0.4999999693$.
- Temperatures were $10^{-3},10^{-5},10^{-7},10^{-8}$, with no random sampling. Doubling quadrature orders from $(96,24)$ to $(192,48)$ changed the reported quantities by at most $1.1\times10^{-13}$. The largest mean residual was below $6\times10^{-15}$. Command `bin/light -- .venv/bin/python -B scratch/second-reader/qb-cooling/check_curves.py`.

### Statements 1, 2, 6, 7 and the scope examples

- **1(a), Gibbs law and differentials.** The log partition gradient is the mean and its derivative is $\operatorname{Cov}(\mathbf n)/\tau$, positive definite because the Gibbs law is everywhere positive. Differentiating the dual value cancels the slope-variation terms. In the matrix convention $\operatorname{Tr}(\sigma_isigma_j)=2\delta_{ij}$ and $\Delta=\boldsymboldeltacdot\boldsymbolsigma/2$ produce exactly the displayed vector Hessian. The operator spread is $2|b_\tau|$, and $\lambda_{\min}=(1-|r|)/2$ gives line 103.
- **1(b), affine cost.** Uniform height gives the partition $\sinh k/k$, the tilted mean is $\coth k-1/k$, and the derivative is a strictly positive variance. The intercept and affine term cancel in the fitted density at the shifted slope. At $r=0$ the law is uniform.
- **1(c), axial case.** Rotation invariance with uniqueness forces an axial field. Integrating out the angle gives the uniform height law. Completing the square gives the truncated Gaussian for $z^2$ and the error-function value at the centre.
- **2, first bound.** The angular cap shrinks the mean by $s$ and has mass $1-s$. Blurring a preparation of $r/s$ gives exactly $r$. The amount of extra mixing before blurring is $|r|(1-s)/(s(1-|r|))$, including the equality case $s=|r|$. Cap concentration gives the entropy term.
- **2, constants and sharpness.** Opposite geodesic directions cancel the linear term in the cost. The radial Haar weight $\sin t$ is proportional to $t$ times a decreasing factor, so its average of $t^2$ is at most $h^2/2$. With $h=\sqrt\tau$, $(1-s)/s<\tau/3$ and $\log4+2\log((1/2)/\sin(1/2))<3/2$. Quadratic antipodal contacts and the two linear pole wells attain the two leading coefficients.
- **6, octahedron.** Nonnegativity and the six zeros give the roof's zero hull. At $e_x$ the quadratic gap is $c n_y^2+b n_z^2$, giving $A_x=1/(4\sqrt{bc})$. Each product $w_+w_-=t^2A^2$ together with the pair's prescribed difference gives the weights. The normalization is strictly increasing from $\sum|r_i|$ to infinity. For $(1,4,9)$ the widths are $(1/24,1/12,1/8)$, the central constant is $\log2$, and the six given noncentral weights satisfy the mean, normalization, and common $t^2=189/80$. On the specified face only the three positive contacts can contribute.
- **7, circle version.** The same gap identity, entropy comparison and shift-and-normalize recovery work with the ambient plane and arc-length Jacobian. Rescaling the angular coordinate gives each $A_j=(2pigamma_j)^{-1/2}$. The transverse first moment is odd for a chord, and the same Peano estimate controls the push. Lifting inactive wells and partitioning into nearest-contact arcs proves the price on open polygon sides. The accepted rb-analysis Statement 4 covers the polygon interior price and the unique chord and side limits. The new price at those latter means is genuinely additional.
- **Scope examples.** For the two circles in al-entropic the boundary mean forces the two farthest east points, and the normal height and azimuth scales are respectively $\sqrt\tau$ and $\tau^{1/4}$. The linked upper and lower bounds reproduce exponent $3/4$. For the equator and north pole every optimal law at positive height $s$ assigns exactly $s$ to the pole. The al-entropic mixed example proves the rate for a related two-pole cost, and the node labels its one-pole calculation numerical. For the degenerate coupled well, split $u+v^2$ from $v$ after rescaling, giving $ \mathbb E[e^{\lambda u}]=e^{\lambda^2/4}\mathbb E[e^{-\lambda v^2}]$. The derivative at zero is strictly negative. The support and scale claimed for the counterexample to dropping H5(i) follow. For the crossing example, azimuth integration gives $e^{-a/2}I_0(a/2)$ and the range $\sqrt\taull1-|z|\ll1$ gives $L/(2sqrtpi)$ in the mass over $\sqrt\tau$. At positive distance from the poles the mass is $O(\sqrt\tau)$, and symmetry gives the two equal limiting weights. The cited rb-analysis oscillating-wells construction indeed yields distinct limits by using two phase subsequences of the sublevel widths.
- **Independent finite-contact numbers.** The separate script uses a disjoint cube-face quadrature of the whole sphere and a shifted uniform angular quadrature on the circle. At $\tau=10^{-7}$ it finds the following reduced price minus its predicted constant: octahedron centre $-1.0000\times10^{-7}$, noncentral $-9.6361\times10^{-8}$, and face $-1.6229\times10^{-6}$. The symmetric creased example has constant $0.9808292537$ and $\pm x$ mass $0.6666666667$. The circle triangle side gives constant error $-1.2552\times10^{-6}$ and third-contact mass $1.4201\times10^{-7}$. Command `bin/light -- .venv/bin/python -B scratch/second-reader/qb-cooling/check_points.py`.

### Dependencies, prior work and replay

- In `dag.md`, qb-setup, rf-duality, al-flow, an-fieldfit, al-entropic and rb-analysis are each accepted. I checked qb-setup 1, rf-duality 3 and 3(a), al-flow's cap lemma (i), 1(a,c,d), 2(b,e) and the concluding remark, an-fieldfit 1(ii,iii) and 2, al-entropic 3(a,c,d,e(i)), 4(c,d), 5(b), the open conjecture and the two examples after 4, and rb-analysis 1 ⟨1⟩1 and 2–4. Their support, positivity or interior hypotheses hold where used. The sphere's angle uses half-angle sine for projector distance, and thermal logarithms are natural throughout.
- I read the relevant local theorem and equation passages in De Bortoli–Desolneux (Theorem 1 and §3.1.2 Proposition 6), Ievlev (introduction), Carlier–Pegon–Tamanini (Theorem 1.1 and Corollary 2.4), Nutz–Zhong (Theorems 1.9–1.10), Aryan–Ghosal (Theorem 1.1), Gwozdz (Theorem 1.2), De March (Theorem 5.5 and Eq. (5.7)), Carlier–Malamut–Sylvestre (Propositions 5.1 and 5.3) and Weed (Definition 1 and Theorem 1). The comparison with older fixed-marginal results is supportable with the corrections above. Hwang's article landing pages were available but the original text was inaccessible, so the specific manifold claim remains checked through the two local secondary sources. [Project Euclid](https://doi.org/10.1214/aop/1176994579) and [JSTOR](https://www.jstor.org/stable/2243019).
- The repository command `bin/light -- .venv/bin/python -B -m pytest -p no:cacheprovider test/qubit/cooling` passed all 17 tests. Its one warning came from deliberate division by zero in the refusal test. The tests include genuine closed forms and independent axial integration, but generally exercise moderate, well-resolved examples.
- Replayed `study.py` and all three invocations of `attack.py` into scratch using `replay.py`. All 1,125 numeric JSON entries matched the tracked runs exactly. The random seeds 11 and 12 produce 10 two-contact, 7 three-contact and 1 four-contact test, and 6 unresolved trials. The worst reduced constant errors are $3.603\times10^{-4}$ and $3.565\times10^{-5}$ at the two temperatures. The reported worst mean-cost coefficient error at $10^{-7}$ is below $1.44\times10^{-6}$. The replay does not certify the inferred contacts or verify positivity off the grids. The separate scripts above use no code from the node for their numerical predictions.
