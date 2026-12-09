# Five truths the rebit node list misses

Every claim below is tagged `[proved here]`, `[sketch]`, `[numerical]`, or `[guess]`; none has been independently reviewed. Verification scripts (no imports from `src/`) are `scratch/ideas-neon/verify_all.py` and `scratch/ideas-neon/verify_tree.py`.

## 1. Zero-gap bosonic lifting and invisible interactions

**Statement.** For a degree-$k$ trigonometric polynomial $f(\theta)$, let $\mathcal H_k(f)$ be all Hermitian operators $H$ on $k$ two-level bosons with $\langle\theta;k|H|\theta;k\rangle=f(\theta)$ on every real condensate. For every rebit state $m$ and boson number $N\ge k$,
$$
R_f(m) = \max_{H\in\mathcal H_k(f)} L_N^{\mathrm{pol}}(H; m),
$$
where $L_N^{\mathrm{pol}}(H;m)$ minimises the $N$-boson lift of $H$ at fixed one-body density $\rho(m)$. One $H^*(m)\in\mathcal H_k(f)$ attains equality for all $N\ge k$ simultaneously `[proved here]`. In the gauge $G=D_a^{-1}\Gamma D_a^{-\dagger}$, the $k^2$-dimensional space $\mathcal H_k(0)$ of *circle-invisible* $k$-body operators is the Hilbert–Schmidt orthogonal complement of constant-diagonal (Toeplitz) matrices `[proved here]`.

**Why it is beautiful.** It resolves wave 4's central paradox: why `rb-toeplitz` finishes at one $(k+1)\times(k+1)$ programme while `rb-bosons` (`bo-gap`) keeps an $O(1/N)$ gap at every finite $N$. The dual matrix $D$ of `rb-toeplitz` *is* $D_a^\dagger(H-\frac{1}{k}d\Gamma_k(W))D_a$: varying $D$ at fixed diagonal sums adds circle-invisible $y$-interactions that spare real condensates while penalising non-classical states. For `bo-gap` ($f=\cos^2\theta$, $k=2$) at $m=z+ix$, the unique zero-gap extension is $F_z=z'^2+(1-z^2)y'^2$; at $m=0$ this is $1-x^2$, whose lift $(N^2 I-4J_x^2)/(N(N-1))\succeq 0$ raises the checkerboard Dicke state from $-1/(N-1)$ to $0$ for all $N\ge 2$ `[proved here]`. A qubit needs $N\to\infty$ because the sphere's condensate map is injective (`fd-fock`), leaving no invisible operators.

**Evidence.** Any $H\in\mathcal H_k(f)$ gives $L_N^{\mathrm{pol}}(H;m)\le R_f(m)$ on $\Gamma_N[\mu^*]$. Conversely, an optimal factor $f-y=|q(e^{i\theta})|^2$ (`rb-toeplitz` Statements 1, 3) yields $H^*=D_a^{-\dagger}qq^*D_a^{-1}+\frac{1}{k}d\Gamma_k(W_y)\in\mathcal H_k(f)$ with $H^*-\frac{1}{k}d\Gamma_k(W_y)\succeq 0$; symmetrising to $N\ge k$ preserves positivity, giving $L_N^{\mathrm{pol}}(H^*;m)\ge y(m)=R_f(m)$ `[proved here]`. In `verify_all.py`, $\min\operatorname{eig}(H_N^*(z)-W_N)$ vanishes to $1.08\times 10^{-15}$ ($N=2\ldots 8$, $z\in[-0.8,0.9]$); for `q4` ($m=0.75+0.3i$), $H_4^*$ matches `q4` to $1.95\times 10^{-14}$ with least shifted eigenvalue $-3.39\times 10^{-15}$ `[numerical]`.

**Classical status.** Moment/sum-of-squares duality is classical; this bosonic zero-gap lifting via invisible operators may be new (absent from local `refs/toth-2015-convex-roof-evaluation-1409.3806/paper.txt`; broader literature not checked).

**Node & film.** `rb-bosons`. Picture 5 / film boson climax: dialling the invisible $y^2$ coupling from $0$ to $1-z^2$ erases the checkerboard gap, then the sphere locks the dial shut.

## 2. The witness tree and singleton–polygon conservation

**Statement.** For any non-affine trigonometric polynomial $f$, the witness potential $g(b)=\max_\theta(\operatorname{Re}(\bar b e^{i\theta})-f(\theta))$ on $\mathbb C$ is smooth off $\mathcal T_f=\nabla R_f(\mathbb D)$. Its closure $\overline{\mathcal T_f}$ is a finite **embedded planar tree** (never self-intersecting): degree-$r$ vertices ($r\ge 3$) are $r$-gon gradients, edges are curves **perpendicular** to optimal chords, and leaves are gradients at *singletons* (rim pinch points) `[proved here]`. Hence
$$
\#(\text{singletons}) = 2 + \sum_{\text{polygons } P}(\operatorname{sides}(P)-2),
\qquad
\iint_{\mathbb D} \Delta R_f\, dA = \int_{\mathcal T_f} L(b)\,|db|,
$$
with chord length $L(b)=|e^{i\theta_2}-e^{i\theta_1}|$ `[proved here for the first; sketch + numerical for the second]`.

**Why it is beautiful.** Primal and dual invert cleanly: $R_f$ has zero interior creases ($C^1$ everywhere), while $g(b)$ packs every crease into one non-crossing tree $\mathcal T_f$ orthogonal to the chords. The abstract cut-tree of `rb-shape` Statement 2 lives concretely in $\mathbb C$, sharpening $\sum(r_j-2)\le k-2$ to an exact leaf-count law and turning $f_t=-\cos 4\theta+t\cos 2\theta$ into an $X\to H\to I$ tree unzipping.

**Evidence.** Distinct contact hulls cannot share slope $b$ (since $b$ fixes $a=-g(b)$ and the contact set), so $\overline{\mathbb D}/{\sim}\to\overline{\mathcal T_f}\subset\mathbb C$ is a continuous injection from a compact tree (every chord disconnects $\mathbb D$) into $\mathbb R^2$, hence an embedding `[proved here]`. Differentiating $a(s)+\operatorname{Re}(\overline{b(s)}w_j(s))=f(\theta_j(s))$ yields $\operatorname{Re}(\overline{b'(s)}(w_2-w_1))=0$; counting leaves gives the first identity `[proved here]`. In `verify_tree.py`, $\#\text{singletons}=2+\sum(r_j-2)$ held on 50/50 random costs (degrees 2–6), $\cos 2\theta\ldots\cos 5\theta$, and `q4`; on `q4` (`verify_all.py`), orthogonality held to $2.76\times 10^{-11}$ and Green's integral $39.6030$ matched $\int_{\mathcal T_f}L(b)|db|=39.5988$ (rel. diff. $1.06\times 10^{-4}$, $N=4096$) `[numerical]`.

**Classical status.** May be classical in Legendre–Fenchel / Maxwell-set geometry; not checked.

**Node & film.** `rb-shape`. Picture 2/3 split screen and interactive page 1: state disc left, witness plane and tree $\mathcal T_f$ right, animating $X\to H\to I$.

## 3. Hyperbolic boost ($\operatorname{PSL}(2,\mathbb R)$) equivariance and exact rational SDPs

**Statement.** Any invertible real $2\times 2$ matrix $A$ acts on rebits by $K_A(\rho)=A\rho A^T/\operatorname{Tr}(A\rho A^T)$—a hyperbolic isometry of the Beltrami–Klein disc (mapping chords to chords; on the circle, Möbius maps $\phi_a(w)=(w+a)/(1+\bar a w)$, $a=m/(1+\sqrt{1-|m|^2})$, for $A=\rho(m)^{1/2}$). For $(A\cdot f)(P)=\operatorname{Tr}(A^T A P)\,f(K_A(P))$,
$$
R_{A\cdot f}(\rho) = \operatorname{Tr}(A^T A \rho)\, R_f(K_A(\rho)),
$$
and the tiling transforms by $K_A^{-1}$ `[proved here]`. Moreover, every rational cost $f(\theta)=p(\theta)/q(\theta)$ ($q>0$) has an exact Toeplitz SDP of size $\max(\deg p,\deg q+1)+1$ (size $k+1$ for any boost of a degree-$k$ polynomial) `[proved here]`.

**Why it is beautiful.** The disc's symmetry is three-dimensional hyperbolic geometry ($\operatorname{PSL}(2,\mathbb R)$): (i) every rebit ratio roof $y_B+y_A^2/y_C$ (`rf-ratio`) is a boosted $\cos^2\theta$, ruled by a chord pencil through $y_A=y_C=0$; (ii) concurrence $|\sin\theta|$ is a boost eigenfunction, forcing its vertical-chord roof $|x|$; (iii) boosting $\cos 3\theta$ or $\cos 4\theta$ yields exact non-polynomial roofs with tilted polygons and fanning chords.

**Evidence.** Reweighting ensembles by $\tilde p_i=p_i\operatorname{Tr}(AP_iA^T)/\operatorname{Tr}(A\rho A^T)$ bijects $\mathcal M(\rho)$ with $\mathcal M(K_A(\rho))$ `[proved here]`. For $p/q$ ($q>0$), $p/q-y\ge 0\iff p-yq\ge 0$, one square-factorisation SDP `[proved here]`. In `verify_all.py` and `explore_ideas.py`, boosted $\cos 3\theta$ matches a 4096-angle LP to $1.01\times 10^{-6}$; $\cos^2\theta/(1+0.6\sin\theta)$ matches $z^2/(1+0.6x)$ to $1.79\times 10^{-7}$; a degree-3/degree-2 rational cost's $4\times 4$ SDP matches an 8192-angle LP to $1.30\times 10^{-7}$ `[numerical]`.

**Classical status.** Congruence/1-homogeneity invariance of roofs is classical (`fd-ensembles`, `rf-ratio`, local `refs/uhlmann-2011-roofs-convexity-1108.3218/paper.txt` eq. (51)); the rational circle SDP and Beltrami–Klein chord-pencil view may be classical; not checked.

**Node & film.** `rb-closed`, `rb-toeplitz`, and the replacement for `rb-symplectic`. Film moment: boosting $\cos^2\theta$ so parallel chords fan into a ratio-roof pencil.

## 4. Harmonic-mean curvature and thermal well-fluctuations

**Statement.** At $m=p_1 e^{i\theta_1}+p_2 e^{i\theta_2}$ on a chord with nondegenerate well-curvatures $\gamma_j=(f-y)''(\theta_j)>0$, the Hessian $D^2 R_f(m)=\kappa(m)\,nn^T$ ($n$ normal to the chord) satisfies
$$
\frac{1}{\kappa(m)} = \sin^2\!\left(\frac{\theta_2-\theta_1}{2}\right)\left(\frac{p_1}{\gamma_1}+\frac{p_2}{\gamma_2}\right),
\qquad
\frac{\theta_1'(s)}{-\theta_2'(s)} = \frac{\gamma_2}{\gamma_1}
$$
`[proved here]`. For the cooling Gibbs law $p_\tau\propto e^{(y_\tau-f)/\tau}$ of mean $m$, $\lim_{\tau\downarrow 0}\tau/\operatorname{Var}_{p_\tau}(\langle e^{i\theta},n\rangle)=\kappa(m)$ `[sketch + numerical]`.

**Why it is beautiful.** Chords stay parallel iff $\gamma_1=\gamma_2$ (otherwise they pivot toward the sharper well); $1/\kappa$ is affine along chords; geometric curvature equals inverse thermal variance inside the two wells; and at a pinch point ($\delta\to 0$), $\gamma_j\sim\delta^2$ cancels $\sin^2\delta$ for $C^4$ costs (explaining global $C^{1,1}$ regularity), whereas entropy's $f''\to\infty$ makes $\kappa\to\infty$ logarithmically along $x=0$.

**Evidence.** Differentiating $(f-y_s)'(\theta_j)=0$ with $b'=\beta n$ gives $\gamma_1\theta_1'=\beta\sin\delta$, $\gamma_2\theta_2'=-\beta\sin\delta$; dividing $\beta$ by normal velocity $(p_1\theta_1'-p_2\theta_2')\sin\delta$ cancels $\beta$ `[proved here]`. At small $\tau$, Gaussian well widths $\tau/\gamma_j$ project onto $n$ by $\sin\delta$ `[sketch]`. On `q4` ($m=0.75+0.3i$, `verify_all.py`), $\kappa=36.3758891286$ matches finite differences to $2.07\times 10^{-11}$, $\theta_1'/(-\theta_2')=0.9270376249$ matches $\gamma_2/\gamma_1$ to $2.82\times 10^{-11}$, and $\tau/\operatorname{Var}_n$ converges linearly in $\tau$ (rel. err. $3.14\times 10^{-3}$ at $\tau=10^{-2}$ to $6.23\times 10^{-6}$ at $\tau=2\times 10^{-5}$) `[numerical]`.

**Classical status.** $C^1$ and global $C^{1,1}$ regularity for $C^{3,1}$ data on uniformly convex domains are classical (local `refs/bucicovschi-2013-convex-extensions-1012.5796/paper.txt` Thm. 1.4; `refs/dephilippis-2015-regularity-envelope/paper.txt` Thm. 1.3 & §2); the harmonic-mean formula and Gibbs match may be classical; not checked.

**Node & film.** `rb-analysis` (linking to `rb-shape`). Picture 6 / cooling page: thermal ellipses shrinking onto the chord endpoints while inverse normal width approaches $\kappa$.

## 5. Pairwise-chord law for Schur parameters and dual triangles

**Statement.** For every probability measure $\mu$ on the circle ($|m|<1$), its first free Schur (Verblunsky) parameter is the squared-length-weighted average of pairwise chord directions:
$$
\gamma_2(\mu) = \frac{c_2-m^2}{1-|m|^2} = \frac{\iint(-w_1 w_2)|w_1-w_2|^2\,d\mu(w_1)\,d\mu(w_2)}{\iint|w_1-w_2|^2\,d\mu(w_1)\,d\mu(w_2)}
$$
`[proved here]`. For any $n$-atom law on $w_1,\ldots,w_n$, $\gamma_n=(-1)^{n-1}\prod_{j=1}^n w_j$ is constant on the unit circle, independent of weights and $m$ `[proved here]`. Across any flat triangle $T=\operatorname{conv}(w_1,w_2,w_3)$, $\gamma_2(\mu_m)$ maps $T$ bijectively onto the **dual inscribed triangle** $\operatorname{conv}(-w_1 w_2,-w_2 w_3,-w_3 w_1)$ in the $\gamma_2$-disc (swapping sides and vertices) while $\gamma_3=w_1 w_2 w_3$ stays pinned `[proved here]`.

**Why it is beautiful.** It makes `rb-schur` geometric: $|\gamma_2|\le 1$ needs no determinants, $|\gamma_2|=1$ characterises single chords ($\gamma_2=d^2$), and every flat triangle has an explicit twin inside the $\gamma_2$-disc.

**Evidence.** On $|w|=1$, $(w_1-w_2)^2=(-w_1 w_2)|w_1-w_2|^2$; integrating twice gives $\gamma_2$ `[proved here]`. On three atoms, $q_k\propto p_i p_j|w_i-w_j|^2$ inverts as $p_k\propto|w_i-w_j|^2/q_k$ `[proved here]`. The bottom Schur-complement row of $\mathbb T_n h=0$ for $h(w)=\prod(w-w_j)$ gives $\bar\gamma_n h_0=-1\implies\gamma_n=-h_0=(-1)^{n-1}\prod w_j$ `[proved here]`. Verified (`verify_all.py`, `explore_ideas.py`) to $9.66\times 10^{-17}$ (continuous density), $1.67\times 10^{-16}$ (barycentric weights), and $\le 3.05\times 10^{-13}$ for $n=2\ldots 5$ `[numerical]`.

**Classical status.** $\gamma_n=(-1)^{n-1}\prod w_j$ follows from the classical Szegő recursion (not read locally); the pairwise-chord formula and dual-triangle bijection may be classical; not checked.

**Node & film.** `rb-schur`. Picture 4: moving $m$ across `q4`'s triangles traces two dual triangles in the $\gamma_2$-disc while $\gamma_3$ jumps between two pinned rim points.

## Weakest planned node and replacement

The weakest planned node is **`rb-symplectic`**. The brief itself anticipates an answer of "nothing": the circle of real rays is one-dimensional and carries no invariant symplectic 2-form, so a standalone negative placeholder interrupts a tight story. Replace it with **`rb-hyperbolic` (Hyperbolic geometry and projective symmetry of the disc)**: keep one crisp remark on why the circle is not a phase space (and what the sphere's area form adds for a qubit), then develop the Beltrami–Klein $\operatorname{PSL}(2,\mathbb R)$ symmetry of Candidate 3, unifying `fd-ensembles`, `rf-ratio`, concurrence invariance, and rational Toeplitz SDPs.
