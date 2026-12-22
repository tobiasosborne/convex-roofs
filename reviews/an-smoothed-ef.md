# Review of an-smoothed-ef — round 1
Reviewer: Claude Opus 5.6 (another instance of the author's model; agreement is weak evidence, and the node stays `draft`)

Verdict: FIX NEEDED

One major issue: the headline of Statement 3 does not say in which space "neighbourhood" is meant, and in the
reading a reader will choose first (nearby *states*) it is false. The proof uses the right space, so the repair is
wording. I found no error in a formula, constant or proof step. All repairs below are exact replacement text.

## Map of what was checked

"New" means: I know of no earlier source among those named in the node; no wider search was made.

| Statement | Old or new | How checked |
|---|---|---|
| 1, chart and factor `J` | Schmidt law old (Christandl et al., Cor. 5.16, up to normalisation); this form with the constant `M`: new here | Re-derived; also by another route: numerical differentiation of the chart for 2×2, 2×3, 3×3, 3×4, agreement to 9 decimals |
| 1, `M`, exponent `k−1`, tube volume | `6, 60, 1680·3!` in `plan/drafts/neon-verify-2.md`, V2; closed form new here | Re-derived; 2×2 by hand; total mass one by quadrature for 2×2 and 2×3 |
| 2(a) | old (`al-entropic` 2(a) with symmetry) | Re-derived |
| 2(b), both bounds | new here | Every inequality re-derived; numerically for 2×2 and 2×3 at `ℓ = 50, 150, 500` |
| 2(c), `c₁` | new here | Re-derived for all `a, b`; by another route for `a = 2` (no Page formula); numerically for 2×2 and 2×3. For `a ≥ 3` my only check is the derivation |
| 2(d) | V2 has it, with constants for three pairs | Re-derived |
| 3(a) | new here | Re-derived |
| 3(b) | the law `e^{y_W}π` and its existence: Zapatrin 2005, I and II | Both directions re-derived; tried on the states listed below. **Wording: major issue 1** |
| 3(c) | new here | Both bounds re-derived; numerically at one Bell-diagonal state that is not one of the author's |
| Which states are interior; product states; noise and a Bell state | new here | Re-derived; four values of `𝗁` recomputed |
| On the circle, centre | new here | Re-derived; numerically, by integrating over the angle |
| On the circle, off the centre | new here | Re-derived only |
| Against the general bounds | – | Re-derived; `al-entropic` 4(b) opened |
| Prior results | – | Sources opened, see "Citations" |

## Blockers

None.

## Major issues

**1. "A neighbourhood of separable states": in which space?** The introduction says the two logarithmic terms hold "at
exactly those states that have a whole neighbourhood of separable states"; the last remark repeats it. Statement 3(b)
says "interior point of the set of separable states" and names no space. Only step ⟨1⟩2 does: trace-one Hermitian
matrices. Read as "every nearby state is separable", the claim is false.

*Counterexample.* Two qubits, `ρ = (I − Φ)/3`, the end point `p = −1/3` of the node's own family. Its partial transpose
is `(I − F/2)/3`, `F` the swap, with eigenvalues `1/6, 1/6, 1/6, 1/2`. If a state `σ` has `‖σ − ρ‖₂ < 1/6`, its partial
transpose is still positive, so `σ` is separable (Horodecki 1996, Theorem 3, read in `refs/`). So every state near `ρ` is
separable. But `ρ` has rank 3, so `R_τ(ρ) = +∞` for every `τ`, and `D_X(ρ) = +∞`: along `W = wΦ`, `w = 4κ → −∞`, the
functional is `ln(2|κ|) + o(1)`. `ρ` is not interior among the trace-one Hermitian matrices, since matrices near it have a
negative eigenvalue.

The two readings differ only at states of less than full rank. At full rank all trace-one Hermitian matrices near `ρ`
are states. Conversely, an interior point in the larger space has only positive matrices near it, so it has full rank.

*Repairs.*

(i) Introduction. Replace
> the first two terms are the same, up to $O(\tau)$, at exactly those states that have a whole neighbourhood of separable states.

by
> the first two terms are the same, up to $O(\tau)$, at exactly those states of full rank for which every nearby state is separable.

(ii) Statement 3(b), first sentence. Replace
> $D_X(\rho)<\infty$ exactly when $\rho$ is an interior point of the set of separable states. Then

by
> $D_X(\rho)<\infty$ exactly when $\rho$ is an interior point of the set of separable states in the space of Hermitian matrices of trace one; equivalently, when $\rho$ has full rank and every state near $\rho$ is separable. (``Interior'' has this meaning throughout.) If so,

(iii) Proof of Statement 3, step ⟨1⟩2. Insert at the start of its justification:
> The two descriptions of ``interior'' agree: near a state of full rank every Hermitian matrix of trace one is a state, and a state of lower rank has matrices with a negative eigenvalue arbitrarily near.

(iv) "Two qubits by hand". Replace
> It tends to infinity as $p\to\frac13$, the point beyond which $\rho$ is entangled.

by
> It tends to infinity as $p\to\frac13$, the point beyond which $\rho$ is entangled, and as $p\to-\frac13$, where $\rho$ loses full rank. At $p=-\frac13$, $\rho=(I-\Phi)/3$ and every nearby \emph{state} is separable (its partial transpose has least eigenvalue $\frac16$; Horodecki et al.\ 1996, Theorem~3), but $\roof_\tau(\rho)=+\infty$: full rank cannot be dropped in Statement~3.

(v) Remark "Is this the natural form?". Replace
> at a state with a neighbourhood of separable states is

by
> at a state of full rank with only separable states near it is

## Minor issues and nits

1. **Zapatrin's converse.** The node credits step ⟨1⟩2 with "the converse". Zapatrin states the equivalence himself: II,
   Introduction ("the robust separability of ρ is equivalent (see also [4]) to the solvability"), and I
   (quant-ph/0503173), Eq. (22), a one-to-one correspondence. In both, only existence is argued. Paper I is not in `refs/`;
   I read it for this review (text in `scratch/review-an-smoothed-ef/z1.txt`). Replace
   > Step $\langle1\rangle3$ gives a proof with a bound, step $\langle1\rangle2$ the converse; what is added

   by
   > He also states the converse (there, Introduction; and part~I, arXiv:quant-ph/0503173, Eq.~(22)) without an argument for it. His neighbourhood is taken in the space of self-adjoint operators, as here. Steps $\langle1\rangle2$ and $\langle1\rangle3$ prove the two directions; what is added

2. **When there is no such law.** The node does not say that a separable state on the boundary, although it has
   product-state ensembles, has none of finite relative entropy. Add at the end of 3(b):
   > If $\rho$ is not interior, no law on product rays with mean $\rho$ has finite relative entropy to $\pi$.

   Add at the end of step ⟨1⟩3:
   > For any $\rho$, a law $\mu$ on $X$ with mean $\rho$ has $D(\mu\Vert\pi)\ge\Tr(W\rho)-\ln\int e^{y_W}\dd\pi$ for every $W$, so $D(\mu\Vert\pi)\ge D_X(\rho)$, which is $+\infty$ if $\rho$ is not interior.

3. **The circle is not an instance of Statement 3.** The separable states of the disc are a diameter, which has no
   interior in the disc, yet the expansion holds for all `|m| < 1`. This is consistent: `X` is two points and the interior
   is that of the diameter. Replace "Statement~3 reads" by
   > the analogue of Statement~3, with ``interior'' taken within that diameter, reads

4. **Rank in steps ⟨1⟩1 and ⟨1⟩4.** `al-entropic`, H1, puts `ν` on the support of `ρ`, so its 2(a) applies here only at
   full rank. Step ⟨1⟩1 says so, step ⟨1⟩4 does not. Insert at the start of the justification of ⟨1⟩4:
   > If $\rho$ lacks full rank the left side is $+\infty$; let $\rho$ have full rank.

5. **`π` has two meanings in one formula.** In Statement 1, `M/π^k` is the number and `dπ(u,v)` the law. The
   dictionary also has `π_K`. Suggest `\nu_X` for the law, throughout and in the proposed dictionary entry.
6. **Duplicate folder.** `refs/facchi-2013-entropy-driven-transitions-1302.3383` duplicates
   `refs/facchi-2013-entropy-driven-1302.3383`, the one in `refs/README.md` (the PDFs were compared, see "Checked"). Cite the
   indexed one.
7. **`dag.md` row** (orchestrator). It lists `in-schmidt` as a dependency, which the node does not use; `al-entropic` is
   missing. If Statement 3 is added to the row, use the wording of major issue 1.

## The two standards

*Elementary.* The digamma function, `H_n`, `γ`, the product rays and `D_X` are defined on the spot. "Polarisation" (a
Hermitian form that vanishes on all vectors is zero) is used three times and not explained; one clause would do. "Free
energy" appears once, in the last remark, for `−τ ln Z`.

*From the Book.* The use of `δ` is right, and Statement 3 is the natural main statement. The upper bound through the
linear map `Ξ` is short and exact. I would lead with Statement 3 and make Statement 2 its first example; this is not
required.

## Checked

**Statement 1, re-derived.** Moving the frames gives `√(1−x) α − β η̄` and `√(1−x) η − (α†β)ᵀ`, both orthogonal to what
moving `β` gives, so the derivative is block triangular. Each singular value gives a complex determinant `1 − x − t_i`, hence
the square, and `b − a` coordinates of `η` are left with factor `1 − x`. The powers of π cancel to `π^k`, since
`ab − 1 − (a−1) − (b−1) = k`.
*2×2 by hand:* `J = (1−2x)²` and `dβ → π dx`, so the density of `x` is `6(1−2x)²` on `[0, 1/2]`, of mass one. This is the
law `∝ (λ₁ − λ₂)²` of Cor. 5.16.

**Statement 2(b), re-derived.** Lower bound: the mean of `y` is `k`, and `δ ≤ 1/(eℓ)` gives the last term of `C`. Upper
bound: the integral is `k(k+1)(1+1/k)^{k+2}/(eℓ)`, largest factor 8 at `k = 1`, and `8/e < 3`.

**Statement 2(c).** The mean of `y ln y` under `y^{k−1}e^{−y}/(k−1)!` is `kψ(k+1)`, so `c₁ = 1 + S̄ − ψ(k+1)`. For `a = 2`,
`S̄ = 0`, so `c₁ = 1 − ψ(b)`: `γ` for 2×2 and `γ − 1/2` for 2×3, as in the node. Page's formula is used correctly: Hayden–
Leung–Winter, Lemma II.4, with `d_A = a−1 ≤ d_B = b−1` and the factor `1/ln 2` removed.
Numerically (`check.py`, B), with `e = R_τ/τ − kℓ + ln M`:

| | `log₁₀ τ` | `eℓ` | limit `k c₁` | `(eℓ − k c₁)ℓ` |
|---|---|---|---|---|
| 2×2 | −20.02 | 0.572396 | 0.577216 | −0.241 |
| 2×2 | −62.97 | 0.575639 | 0.577216 | −0.236 |
| 2×2 | −214.45 | 0.576746 | 0.577216 | −0.235 |
| 2×3 | −20.02 | 0.132941 | 0.154431 | −1.075 |
| 2×3 | −62.97 | 0.147439 | 0.154431 | −1.049 |
| 2×3 | −214.45 | 0.152347 | 0.154431 | −1.042 |

The last column settles, which supports the error order `O(τ/ℓ²)`.

**Statement 3, re-derived.** The reference law is that of independent uniform `u, v`, not `ν`.
- *Not interior ⇒ infinite.* The supporting functional is not constant on trace-one matrices, so `W` is not a multiple of
  `I` and the contact set is null.
- *Interior ⇒ finite and attained.* The cap has a radius independent of `W`, because `|y_W(P) − y_W(Q)| ≤ 2 dist(P,Q)` for
  `‖W‖₂ = 1`.
- *Lower bound.* `(u,v)` has law `π` exactly under `p_τν`, and `x ≤ E` gives `x → 0`.
- *Upper bound.* The cost identity of ⟨2⟩1 is exact, `Ξ` preserves the trace, and `D_X` is continuous in the interior.

*States tried.* Maximally entangled: both sides `+∞` (rank 1). `p = 1/3` (full rank, on the boundary): the functional is
`ln(2κ) + o(1) → ∞`, consistent. `p = −1/3`: major issue 1.
*Another state, numerically* (`check.py`, C): `ρ = (I + 0.45 XX − 0.25 YY + 0.15 ZZ)/4`. Then `D_X = 1.775443` from the dual
with the inner integral by quadrature. With 400000 sampled frames (seed 7), `(R_τ(ρ) − R_τ(I/4))/τ` is

| `τ` | 1e-1 | 1e-2 | 1e-3 | 1e-4 | 1e-6 | limit, same sample |
|---|---|---|---|---|---|---|
| | 1.066869 | 1.613957 | 1.756591 | 1.770625 | 1.771763 | 1.771763 |

The gap 0.0037 between the sampled limit and 1.775443 is attributed to sampling; I did not estimate its standard error.

**On the circle.** `ψ(3/2) = 2 − γ − 2 ln 2` gives the next term `(γ + 2 ln 2 − 1)/2 = 0.481755`; numerically 0.479710 at
`ℓ = 50` and 0.481553 at `ℓ = 500`. The constant is `−ln(2/√π) = −0.120782`; numerically −0.119819 at `ℓ = 500`. No
contradiction with `rb-analysis`, Statement 4: its hypothesis H3 asks for wells `c|t|^d(1+o(1))`, and `(t²/4) ln(4/t²)` is not
of that form.

**Citations opened.**
- `al-entropic`: H1, Statements 1(a), 2(a),(b), 4(a),(b) say what is cited. At `I/(ab)`, `κ(h) = 0` and
  `2(r−1)τ ln(1/h) = (ab−1)τ ln(1/δ)` for `h² = δ`.
- `an-fieldfit`: Eq. (1), Statement 1(iv) and "One qubit" say what is cited.
- `rb-analysis`, Statements 2 and 4, and `rb-formation`, Statement 1: as cited.
- Facchi et al., Eqs. (7), (24)–(30): as described; the limit is `N → ∞` with one large Schmidt weight. None of Statements
  1–3 is there.
- Zapatrin II, Eqs. (16)–(19) and §3.2: the law and an existence argument, with nothing about a smoothed roof or
  temperature. See minor issue 1.
- De Bortoli–Desolneux, before Theorem 3: reports Hwang's theorem as described.

**Numbers of `runs/an-smoothed-ef/check.txt` recomputed** (`spot.py`): two qubits at `τ = 1e-4`, 9.922901, and in bits
10.321628; product state `s = 0.3` at `τ = 0.1` and `0.01`, 0.312221 and 0.279663; limits 0.277734, 2.605261, 0.616880,
0.138867, 1.995732; rebit `Z(10⁻³) = 0.0112239803`. All agree.

**Facchi PDFs.** Compared byte by byte with `cmp`; result: identical.

**Commands.** `nice -n 10 bin/light -m 4 -- .venv/bin/python -B scratch/review-an-smoothed-ef/check.py` (4 s, output
`check.txt`) and the same with `spot.py` (output `spot.txt`). Neither imports anything from `src/` or `test/`.

**Not checked.** The author's script was not rerun, as the task allowed. The node was not compiled. No new literature
search. `c₁` for `a ≥ 3` and the off-centre circle formula were not computed independently. Shirokov 2026 was read only
in the abstract of 2610.35797.

**For the next reader, from another provider.** The steps that carry the most weight are Statement 1 ⟨1⟩3 (block
triangularity), Statement 2 ⟨1⟩5 (uniformity in `s`), and Statement 3 ⟨2⟩1–⟨2⟩3.


# Review of an-smoothed-ef — round 2 (second reader, wave 8, 2026-12-22; had not seen the rounds above)
Reviewer: GPT-6.2 Sol  
Verdict: FIX NEEDED

### Blockers

None.

### Major issues

1. **Statement 1 and the circle mix bits with nats.** In Statement 1 and step ⟨1⟩4, $S(\hat\beta)$ uses the dictionary's notation for entropy in bits. H1 gives $E$ in nats. For $a=b=3$, take $\psi=\sqrt{3/4}\,|00\rangle+\sqrt{1/8}(|11\rangle+|22\rangle)$. The residual vector has entropy one bit and $E=h(1/4)+\tfrac14\ln2$. The written identity gives $h(1/4)+\tfrac14$. Replace the last clause of Statement 1 with “For $x>0$, $E=h(x)+xE(\hat\beta)$, where $\hat\beta=\beta/\sqrt x$ and $E(\hat\beta)\in[0,\ln(a-1)]$ is computed in nats on the residual bipartite space. At $x=0$, $E=0$.” Use $E(\hat\beta)$ and $\bar E$ for the residual cost throughout the proof and the Page-formula calculation. The Page calculation already uses the right units. On the circle, for $m=i/2$, the warm roof tends to $(\ln2)E_F(\rho)<E_F(\rho)$ by rb-analysis Statement 3 and rb-formation Statement 1. Replace the last sentence of “Off the centre” with “For $\operatorname{Im}m\ne0$, the state is entangled and $R_\tau(m)\ge(\ln2)E_F(\rho)>0$.” In “What is not established here,” use $R_\tau-(\ln2)E_F$. [Dictionary](/home/tobiasosborne/Projects/convex-roofs/dictionary.tex:277) · [Statement 1](/home/tobiasosborne/Projects/convex-roofs/nodes/an-smoothed-ef.tex:49) · [Circle](/home/tobiasosborne/Projects/convex-roofs/nodes/an-smoothed-ef.tex:273)

2. **The scalar Laplace estimate needs a uniform weight hypothesis.** In Statement 2, step ⟨1⟩5 claims a remainder depending only on the listed constants. A local bound $\omega(x)=1+O(x)$ leaves the size of its neighbourhood unspecified. Take $\kappa=1,s=0,x_0=1/2$, with $\omega_\eta=1$ on $(0,\eta)$ and $2$ afterwards. The supremum is 2 and the local $O(x)$ constant can be fixed for every $\eta$. Along $\eta=\delta^2$ the integral divided by $\delta$ tends to 2, since the omitted interval has length $\delta^2$ and the unit-weight integral divided by $\delta$ tends to 1. Replace “with $\omega(x)=1+O(x)$” with “such that $|\omega(x)-1|\le C_\omega x$ for $0<x<x_0$,” and name $C_\omega$ in the remainder claim. In ⟨1⟩6 explicitly use $0\le 1-J\le 2(a+b-2)x$ throughout $\Omega$, from Statement 1 for $x\le1/2$ and from $J\le1$ and $x\ge1/2$ otherwise. The circle weight has bounded derivative on $[0,1/2]$. [Scalar estimate](/home/tobiasosborne/Projects/convex-roofs/nodes/an-smoothed-ef.tex:139)

3. **The product-state numerical check fits the marginals and misses the correlation constraint.** Part 5 of the script and reported output call the scalar local-field optimum the excess for $\rho_s\otimes\rho_s$, where $\rho_s=(I+sZ)/2$. At fixed smaller Schmidt weight $x$, put $r=1-2x$. Under $c(Z\otimes I+I\otimes Z)$ the two top Schmidt heights are conditionally independent, with tilted mean $L(cr)=\coth(cr)-1/(cr)$. The local means are $\mathbb E[rL(cr)]$. For the joint $Z\otimes Z$ mean, the two diagonal Schmidt terms add to the product of the heights and the cross term averages to zero over the relative Schmidt phase. The joint mean is $\mathbb E[L(cr)^2]$, strictly larger than $s^2=(\mathbb E[rL(cr)])^2$ when the fitted $s$ is nonzero and $\tau>0$, since the law assigns positive mass to $0<r<1$. At $s=0.8,\tau=0.1$ I obtain joint mean $0.684721577$ in place of $0.64$. The local-field value $3.000190074$ is a strict lower bound on the fitted value $3.243604483$. To compute the displayed quantity, fit both $c$ and the coefficient of $Z\otimes Z$, with target moments $2s,s^2$. Local rotations about $Z$ and party swap justify this reduction. A shorter repair is to label the two rows “product-state restricted dual lower bound” and change the node's check paragraph to “gives restricted dual lower bounds for two product states and checks Statement 3 numerically for three isotropic states.” The limit $2\mathsf h(s)$ is correct. [Test](/home/tobiasosborne/Projects/convex-roofs/test/an-smoothed-ef/check_an-smoothed-ef.py:183) · [Reported output](/home/tobiasosborne/Projects/convex-roofs/runs/an-smoothed-ef/check.txt:45)

4. **The projective volume, gamma function and partial transpose need definitions at first use.** In Statement 1, insert after the length rule “In real coordinates $q_i$ take $w_i=(I-P_\psi)\partial_{q_i}\psi$. The volume element is $\sqrt{\det[\operatorname{Re}\langle w_i,w_j\rangle]}\,\prod_i\dd q_i$.” This gives the real determinant rule in ⟨1⟩3. In ⟨1⟩2 define the discriminant of $ZZ^\dagger$ by $\prod_{i<j}(\lambda_i-\lambda_j)^2$, a symmetric polynomial in eigenvalues and thus a polynomial in the coefficients of the characteristic polynomial. Add $\Gamma(t)=\int_0^\infty y^{t-1}e^{-y}\,\dd y$ before defining $\psi$. In “Two qubits by hand,” add “Partial transposition transposes the matrix indices of $B$ in the product basis. It sends $\Phi$ to $F/2$, where $F|ij\rangle=|ji\rangle$.” Then $F^2=I$ gives the stated least eigenvalue and continuity gives the positive partial transposes required by the cited criterion. [Volume](/home/tobiasosborne/Projects/convex-roofs/nodes/an-smoothed-ef.tex:62) · [Two qubits](/home/tobiasosborne/Projects/convex-roofs/nodes/an-smoothed-ef.tex:241)

### Minor issues and nits

- In Statement 1, ⟨1⟩2, specify the gauge. “Choose representatives of the top Schmidt rays locally and fix the phase of $\psi$ so its coefficient along $u\otimes v$ is positive. Rephasing $u,v$ rotates $\beta$ by the combined phase, which preserves $\dd\beta$ and $J$.” A diagonal rectangular coefficient matrix with distinct positive squared entries shows the discriminant is a nonzero polynomial. In ⟨1⟩3 add “The conjugations of the second input and output coordinates preserve real volume.” [Chart](/home/tobiasosborne/Projects/convex-roofs/nodes/an-smoothed-ef.tex:74)
- In Statement 3, ⟨1⟩3 choose a closed ball inside the separable set. Add “By the dictionary's distance, $|y_W(P)-y_W(Q)|\le2\|W\|_{\rm op}\operatorname{dist}(P,Q)$. For product rays the distance is at most the sum of the two local distances, by expanding the difference of the two tensor products and taking trace norms. Thus each cap can have radius $\min(1/2,\epsilon/8)$.” The trace-one formula for $\Xi$ is affine. Write “$\Xi$ is affine on trace-one Hermitian matrices” or replace the first $I$ in parentheses by $(\operatorname{Tr}\theta)I$ for a trace-preserving linear extension. [Coercivity](/home/tobiasosborne/Projects/convex-roofs/nodes/an-smoothed-ef.tex:200) · [Mean map](/home/tobiasosborne/Projects/convex-roofs/nodes/an-smoothed-ef.tex:220)
- In “Which states are interior?” support the claim about a fixed local field and its moving means. Add “Let $\rho_\tau$ be the mean of $e^{y_W}p_\tau\nu/\int e^{y_W}p_\tau\,\dd\nu$. The Gibbs identity gives $(R_\tau(\rho_\tau)-R_\tau(I/(ab)))/\tau=\operatorname{Tr}(W\rho_\tau)-\ln\int e^{y_W}p_\tau\,\dd\nu$, which by the concentration in ⟨1⟩4 tends to the relative entropy of the limiting product law.” This gives the expansion along the family of states in the exploratory note. [Local-field example](/home/tobiasosborne/Projects/convex-roofs/nodes/an-smoothed-ef.tex:233)
- In “On the circle,” write “On each quarter of the circle, $|\dd x|=\sqrt{x(1-x)}\,|\dd\theta|$,” and explicitly use $h(1-x)=h(x)$ to fold to $[0,1/2]$. Define $p_\tau=e^{-f/\tau}/Z$ for this reference. The endpoint convention can be stated in one line. “At $m=\pm1$ the only feasible ensemble is a point mass, so the regularised value is $+\infty$ with the uniform circle as reference.” The full temperature range in the bit convention is $0<\tau\ln2\le1/e$. [On the circle](/home/tobiasosborne/Projects/convex-roofs/nodes/an-smoothed-ef.tex:257)
- In “Against the general bounds,” say “The quadratic-rise heuristic of al-entropic, following Statement 4, predicts half the number of rising real directions for the leading coefficient.” Its derivation concerns quadratic rise, so call its application to $x\ln(1/x)$ a prediction for the leading coefficient. [Comparison](/home/tobiasosborne/Projects/convex-roofs/nodes/an-smoothed-ef.tex:281)
- The last sentence is a proposed extension. Add a full-dimensionality qualification for the ambient-interior conclusion. For example, $f(P)=1-\sum_i P_{ii}^2$ is invariant under permutations and diagonal unitaries and vanishes on a single orbit of basis rays. Their convex hull is the diagonal simplex with empty ambient interior, and the analogue of $D_X$ at $I/d$ is zero under the uniform law on those rays. A precise replacement is “A further question is how the argument extends to other invariant costs whose zero set is one orbit and whose zero rays span the trace-one affine space.” [Natural form](/home/tobiasosborne/Projects/convex-roofs/nodes/an-smoothed-ef.tex:331)
- In the literature remark write “Zapatrin uses the ambient cone of unnormalised separable operators. At trace one this gives the same interior condition by normalisation.” Part II Introduction and §3.2 and Part I (21)–(22) state the two-way parametrisation. Specify the gap as the exclusion of separable boundary states from the exponential family. The argument in Part I §3.1 about lack of feasible measures applies to entangled states. Cite Shirokov by (14) in 2609.30246 and (2)–(3) in 2610.35797, where the radius is in half the full trace norm. In the Facchi comparison one can explicitly identify the fixed-$N$ integral at $\beta=-1/(N^2\tau)$ as $e^{\ln N/\tau}Z(\tau)$. Equations (28)–(30) refer to the typical-spectrum large-$N$ density. [Closest prior results](/home/tobiasosborne/Projects/convex-roofs/nodes/an-smoothed-ef.tex:305)

### The two standards

**Elementary.** Major 4 gives definitions for the terms imported without introduction. In Statement 3, ⟨1⟩2, take $u,v$ as independent Gaussian vectors and normalise them. Homogeneity in each vector reduces the nullity on rays to real-polynomial nullity in Euclidean space, which follows by induction on the number of variables and the finite roots of a one-variable polynomial. For the supporting plane, project an exterior point to the closed convex set and use the normal to the segment joining it to its projection. For a boundary point take limits of unit normals obtained from nearby exterior points. In “Two qubits by hand,” identify vectors with $2\times2$ matrices, so $U\otimes\bar U$ acts by conjugation. The identity spans the fixed line, and Pauli sign flips and rotations that permute the Pauli axes force any commuting operator on the traceless matrices to be scalar.

**From the Book.** The natural quantity in Statement 3 is the exact excess $(R_\tau(\rho)-R_\tau(I/(ab)))/\tau=\min_{\mu\in\mathcal M(\rho)}D(\mu\Vert p_\tau\nu)$. The Gibbs identity gives this before any small-temperature analysis. The weak convergence $p_\tau\nu\to\nu_X$ and the mean correction $\Xi^{-1}$ then give the lower and upper bounds in the same units. The scalar $\delta$ is the intrinsic scale. Writing $\ell=L+\ln\ell$ with $L=\ln(1/\tau)$ displays both logarithms. Statement 1's chart gives the full ray integral and its determinant exposes the transverse directions whose count sets the scale.

### Checked

### Statement 1

- **⟨1⟩1.** Complex Gaussian phases are independent uniform even after subtracting the first phase, because conditional on that phase the remaining phases are still uniform. The normalized squared moduli are uniform on the simplex by al-entropic Statement 1(a), its proof at ⟨2⟩2. The polar Jacobian is constant in squared radius and phase, hence the indicated ball chart has uniform Lebesgue density. Unitary invariance and the orthonormal real derivatives at the origin fix the absolute volume as $\pi^n/n!$.
- **⟨1⟩2.** In frames starting at $u,v$, the coefficient matrix is block diagonal with entries $\sqrt{1-x}$ and $\beta$. The largest singular value is unique precisely on the open chart domain specified by $t_1<1-x$. The exceptional top tie lies in the discriminant-null set. At a product ray the chart is regular, since only the top weight is required to be simple.
- **⟨1⟩3.** A residual derivative in fixed frames projects to the horizontal tangent of the $k$-dimensional ball chart, so its real volume is $\dd\beta$. The derivative of frame orthogonality has first-row coefficient $-\bar\alpha_i$ on $A$ and $-\bar\eta_j$ on $B$. Contracting those coefficients with the residual matrix gives the two displayed off-diagonal blocks. Differentiating the rest of the local frames contributes to the residual block only. In singular bases, conjugating the second coordinate of each pair gives two-by-two complex matrices with diagonal entries $\sqrt{1-x}$ and off-diagonal entries $-\sqrt{t_i}$. Their real volume factors are $(1-x-t_i)^2$, with one $1-x$ for each spare $B$ coordinate. Residual weight ties, residual zero weights and rectangular matrices cause no division by a residual singular value.
- **⟨1⟩4.** The ratio of global to local probability normalisations contributes $(ab-1)!/((a-1)!(b-1)!\pi^k)$. The ball of squared radius $\epsilon$ has volume $\pi^k\epsilon^k/k!$, and within that ball every factor differs from 1 by $O(\epsilon)$ uniformly. On $\Omega$ every factor is nonnegative, at most 1, and for $x\le1/2$ at least $1-2x$. Grouping the tail Schmidt weights verifies the entropy identity with the units in Major 1.

### Statement 2 and the double logarithm

- **⟨1⟩1–2.** Invariance under local diagonal unitaries and permutations forces the untilted Gibbs mean to be $I/(ab)$. The entropy identity then proves optimality and uniqueness. Polar coordinates give $x^{k-1}\pi^k/(k-1)!$, and scaling $x=\delta y$ gives $y-y\ln y/\ell$ for $x\ln(1/x)/\tau$.
- **⟨1⟩3.** Use $(1-x)\ln(1/(1-x))\le x$, residual entropy at most $\ln(a-1)$, $-y\ln y\le1/e$, and the linear lower bound on $J$. Integrating the resulting first-degree polynomial against the unit-rate gamma density gives its two moments $1,k$. Then $\delta\le1/(e\ell)$, including at the upper H2 endpoint $\ell=1$. This gives the stated $C$.
- **⟨1⟩4.** For $y\le Y=e^{\ell/(k+1)}$ the correction in the exponent is at most $y/(k+1)$, and for $y\ge1$ it is bounded also by $y^2/(e\ell)$. Its integrated contribution is at most $k(k+1)(1+1/k)^{k+2}/(e\ell)\le3k(k+1)/\ell$, by differentiating the logarithm of the power for $k\ge1$. On the rest of the chart $E\ge-\ln(1-x)\ge x$. Splitting that exponential evenly gives the claimed tail. The lower bound can be negative at $\ell=1$ and remains valid.
- **⟨1⟩5–6.** The exact bound $0\le x+(1-x)\ln(1-x)\le x^2$ follows from the convexity of the left term and $\ln(1-x)\le-x$. For $y\le Y$ expand $e^{z+\epsilon}$ to $1+z$, with the remainder dominated by $(z^2+\epsilon)e^{cy}$ for one $c<1$. After multiplication by $y^{\kappa-1}e^{-y}$ the error has integral $O(\ell^{-2})$ and the weight correction is $O(\delta)$ with the uniform hypothesis in Major 2. Integrating $z$ differentiates the gamma integral and produces $\kappa(1+s-\psi(\kappa+1))$ with the displayed negative sign in the partition function. For directions of $\hat\beta$, the radial endpoint is $1/(1+\hat t_1)$ and the min-entropy bound holds all the way to it. Then Page's mean cancels $H_k$ against the digamma term. For $a=2$ the residual system has dimension one on Alice's side, giving zero entropy directly.
- **⟨1⟩7.** $\tau=\ell e^{-\ell}$ gives $\ell-L=\ln\ell$. Since $\ln\ell\le\ell/2$ for $\ell\ge1$, one has $L\le\ell\le2L$. The error in replacing $\ell$ by $L+\ln L$ is $\ln(1+\ln\ell/L)=O(\ln L/L)$. Both logarithms have coefficient $k$, and the constant is $-\ln M$. In bits the exact rescaling is $\tau\mapsto\tau\ln2$ with $R_\tau/\tau$ unchanged in form, which gives the claimed constant shift. The binomial coefficient for the small tube is $M/k!$, including the two-qubit density normalization 6.

### Statement 3, examples and comparison

- **⟨1⟩1.** The Gibbs identity gives the universal lower bound. Equality for a full-rank state forces the untilted Gibbs law by attainment in al-entropic Statement 2(b), and hence the maximally mixed mean. For lower-rank states the whole-space reference assigns zero mass to their support rays. The bound is strict there in the extended-real sense.
- **⟨1⟩2.** A noninterior state has a supporting or strictly separating traceless functional on the trace-one hyperplane. A Hermitian form constant on all product rays is scalar by polarisation first in $u$ then in $v$. The equality locus for a nonscalar functional is null, by the Gaussian argument above. Dominated convergence for $e^{t(y_W-c)}$ gives $D_X=+\infty$, including at rank one, the full-rank separable boundary and outside the separable set.
- **⟨1⟩3.** Moving from an interior state a fixed distance along each unit traceless functional gives a uniform gap at the maximum over product rays. The cap estimate and the product cap masses give coercivity of the objective on traceless fields. Differentiating the logarithm of the normalizer gives the Gibbs mean, while the entropy identity gives the attained least relative entropy. The same Gibbs inequality bounds every feasible entropy from below also when $D_X=+\infty$.
- **⟨1⟩4.** For each fixed $W$, apply the finite-temperature dual lower bound with field $\tau W$. By Statement 1 the product footpoint has law $\nu_X$ under the Gibbs weight, and $E\ge x$ and $D\ge0$ imply $\mathbb E x\to0$. The exact distance to the footpoint is $\sqrt x$. Bounded Lipschitz continuity of $e^{y_W}$ on rays gives convergence of its expectation, so taking the supremum after the limit inferior is valid also when the result is infinite.
- **⟨1⟩5, ⟨2⟩1.** Tilting the product footpoint by $g$ changes the Gibbs relative entropy by exactly $\int g\ln g\,\dd\nu_X$. The relative entropy identity gives the cost difference with no further asymptotics. Statement 1's invariance ensures the transverse entropy law does not change.
- **⟨1⟩5, ⟨2⟩2–3.** A phase flip removes the cross terms conditional on $u,v$. Diagonal unitaries and permutations on the two orthogonal complements force the conditional residual expectation to be $\bar x/k$ times the product complement projector. Expanding it gives the displayed affine mean map. The trace-preserving linear extension tends to the identity, so its inverse supplies separable interior targets for all small temperatures. The entropy optimisers at those targets give exact feasibility and the upper bound. Continuity of finite convex $D_X$ on its open finite domain yields the limit. Together with the lower bound this proves both directions of the claimed $O(\tau)$ criterion.
- **Product and Bell states.** Positive averaging and product polarisation place $I/(ab)$ in the interior. Invertible local filtering preserves the separable cone and interior, and the product of the fitted one-party laws is a fitted product-ray tilt. For the isotropic two-qubit family, twirling reduces the fit to $w\Phi$ modulo scalars. Product overlap $\operatorname{Tr}(\Phi P)$ is half a uniform variable on $[0,1]$ by an-fieldfit Eq. (1). Its exponential moment is $e^{w/4}\sinh(w/4)/(w/4)$, so the rate is $\mathsf h(3|p|)$. The partial-transpose eigenvalues are $(1+p)/4$ on the symmetric subspace and $(1-3p)/4$ on the antisymmetric line. Thus $p=1/3$ is a full-rank separability boundary and $p=-1/3$ is rank deficient with least partial-transpose eigenvalue $1/6$ and a relative neighbourhood of separable states. The infinite boundary values agree with Statement 3.
- **Circle and logical sphere.** The zero-field density has zero mean by symmetry. On the circle the Jacobian on the folded interval gives $2/(\pi\sqrt{x(1-x)})$ and the gamma integral gives $2/\sqrt\pi$ and $\kappa=1/2$. Differentiating the gamma recurrence and duplication formula gives $\psi(3/2)=2-\gamma-2\ln2$, hence the first correction in the node. In bits the constant uses $\sqrt{\ln2}$. The logical complex sphere instead gives a uniform population, folded density 2, and $\kappa=1$. On the real diameter the lower dual converges to $wm-\ln\cosh w$, and putting masses $(1\pm m')/2$ on the two symmetric halves preserves their conditional costs and gives zero sine mean and cosine mean exactly $m$. The two Bernoulli relative entropies agree in the limit.
- **General bound.** For a pure bipartite ray, maximizing its squared overlap with a product ray gives the largest Schmidt weight by the operator norm of its coefficient matrix. Thus $x$ is exactly the squared distance to the contact set of $H=0$. At the maximally mixed state al-entropic Statement 4(b) has $\kappa(h)=0$ and its restriction $h^2<r\lambda_{\min}=1$ is satisfied. With $h^2=\delta$ the cost term is $O(\tau)$ and the cap penalty is $(ab-1)\tau\ln(1/\delta)$. The ratio of its coefficient to the exact one is $(ab-1)/k$.

### Dependencies and literature

- DAG status is **accepted** for al-entropic, an-fieldfit, rb-formation and rb-analysis. Al-entropic 1(a), 2(a,b), and 4(b) supply exactly the simplex calculation, Gibbs identity and attained fit, and comparison respectively. Their support convention agrees here at full rank. An-fieldfit 1(iv) uses the whole ambient reference even at a smaller support, as required here. Its Eq. (1) and “One qubit” give the cited overlap and single-qubit rate. Rb-formation 1 applies to exactly the real logical span. Rb-analysis 2 applies for continuous cost and interior disc means, while its 4 has pure-power wells and a two-dimensional contact-polygon requirement for its value expansion. The entropy wells here are outside that hypothesis. In-schmidt has status **input** and is used only for comparison. [Dependency table](/home/tobiasosborne/Projects/convex-roofs/dag.md:79)
- Hayden–Leung–Winter, Lemma II.4, assumes a Haar bipartite pure ray and $d_A\le d_B$. Its harmonic-number formula is in bits. With $d_A=a-1,d_B=b-1$, multiplying by $\ln2$ gives the node's residual mean. [Local source](/home/tobiasosborne/Projects/convex-roofs/refs/hayden-2004-generic-quant-ph-0407049/paper.txt:168)
- Christandl–Doran–Kousidis–Walter, Cor. 5.16 and §5.4, give exactly the ordered density for $a\le b$, up to normalization. In the proposed induction one combines the residual density with the factors linking the residual weights to the largest one. The radial simplex Jacobian and rescaling of the residual weights recover the same powers. This earlier result handles spectrum functions. Facchi et al. Eq. (7) uses the same canonical tilt after the change of temperature and additive energy described above. Their Eqs. (24)–(30) give the one-large-weight branch and $s=\ln(1-\mu)-1$ at leading order in large $N$. The fixed-dimension $\tau\to0$ double logarithm and the exact fixed-mean correction are different limits from that saddle calculation. [Christandl et al.](/home/tobiasosborne/Projects/convex-roofs/refs/christandl-2014-marginal-distributions-1204.0741/paper.txt:2229) · [Facchi et al.](/home/tobiasosborne/Projects/convex-roofs/refs/facchi-2013-entropy-driven-1302.3383/paper.txt:125)
- De Bortoli–Desolneux, the paragraph citing their ref. [46] immediately before Theorem 3, reports Hwang's normal-Hessian criterion for weak convergence, with minimisers partitioned into manifolds. I checked the Hwang attribution against that secondary account. Along a real transverse amplitude $t$ at a product ray, $E/t^2$ diverges as $\ln(1/t^2)$, so this entropy lacks a finite transverse Hessian. [Local source](/home/tobiasosborne/Projects/convex-roofs/refs/debortoli-2021-quantitative-laplace-2110.12922/paper.txt:395)
- Zapatrin Part II, Eqs. (16)–(19) and §3.2, derives the maximum-differential-entropy exponential family in equal local dimensions and argues existence for robust separability. The normalizer is absorbed by adding a scalar operator. Part I §3.2 (20)–(24) states the equivalent hypersurface parametrisation. The entropy constant of the whole-space low-temperature roof is additional to that prior problem. Horodecki et al. Theorem 3 is the PPT equivalence specifically for $2\times2$ or $2\times3$ and applies to the example. [Zapatrin Part II](/home/tobiasosborne/Projects/convex-roofs/refs/zapatrin-2005-continuous-optimal-ensembles-ii-quant-ph-0504034/paper.txt:241) · [Zapatrin Part I](https://arxiv.org/pdf/quant-ph/0503173#page=9) · [Horodecki et al.](/home/tobiasosborne/Projects/convex-roofs/refs/horodecki-1996-separability-quant-ph-9605038/paper.txt:302)
- Shirokov's full papers support the credited distinction. The Moreau–Yosida variant adds an unsquared trace norm of the mean error and the $\epsilon$-smoothed variant optimizes over a trace-distance ball. The internal draft's V2 derives the double logarithm and gives constants 6, 60 and $1680\cdot3!$ after accounting for the difference between the density coefficient and the Laplace coefficient. The internal local-field note asks for the asymptotics along fixed local fields, for which the Gibbs identity above supplies the moving-state argument. [Shirokov 2609.30246](/home/tobiasosborne/Projects/convex-roofs/refs/shirokov-2026-moreau-yosida-eof-2609.30246/paper.txt:293) · [Shirokov 2610.35797](/home/tobiasosborne/Projects/convex-roofs/refs/shirokov-2026-eps-smoothed-eof-2610.35797/paper.txt:96) · [V2](/home/tobiasosborne/Projects/convex-roofs/plan/drafts/neon-verify-2.md:47) · [Local-field note](/home/tobiasosborne/Projects/convex-roofs/explore/symplectic-2/opus-a.md:338)

### Numerical checks and verification limits

- I ran the independent script with `bin/light -- .venv/bin/python -B scratch/second-reader/an-smoothed-ef/check_independent.py`. It imports no node code. With seed 128914 and central differences of step $10^{-6}$, I used half the Hilbert–Schmidt Gram matrix of projector derivatives to compare volumes for five rectangular and square cases. At the $2\times2$ product ray the estimate was $0.999999999996$, near the top tie it was $4\times10^{-6}$, and with an interior residual degeneracy at $3\times4$ it was $0.0497189887952$ against $0.0497189888$.
- Adaptive integration of the globally normalized ordered Schmidt densities for $2\times2,2\times5,3\times3,3\times4$ met both bounds at $\ell=1,5,15,70,400,650$. At $\ell=650$ the scaled first corrections were $0.576854,-2.031802,-0.696207,-2.547119$, with targets $0.577216,-2.024471,-0.691137,-2.536706$. Keeping the two logarithms explicitly, the $3\times4$ residual was $-14.961233$ against $-\ln M=-15.017401$. Direct angular integration on the circle at $\ell=650$ gave correction $0.481600$ against $0.481755$, and the feasible diameter construction at $m=0.6$ gave scaled excess $0.19274476$ against the same limiting value.
- In the two-qubit product check I integrated the Schmidt phase as well as both local angular heights, then fitted the two moments. The two-field scaled excesses at $s=0.8$ were $3.243604483,2.637177817,2.607147137$ at $\tau=0.1,0.01,0.001$, compared with the limit $2.605261$. A scratch copy of the supplied check with only its output path redirected also passed. Its pass does not resolve Major 3. [Independent script](/home/tobiasosborne/Projects/convex-roofs/scratch/second-reader/an-smoothed-ef/check_independent.py) · [Reproduced output](/home/tobiasosborne/Projects/convex-roofs/scratch/second-reader/an-smoothed-ef/reproduced-check.txt)
- The rank-deficient and full-rank boundary cases were checked analytically. The independent thermal quadrature covers the dimensions and states listed above. Priority beyond the cited literature and an original-source verification of Hwang remain outside these checks.
