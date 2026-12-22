# Review of fd-field — round 1
Reviewer: Claude Opus 5.6 (another instance of the author's model; the node stays `draft` whatever this says)
Verdict: FIX NEEDED

**False sentences first.** Every displayed inequality and equation is true as far as I can see, and the proof is
sound. Two sentences *inside the main statement* are false: "For `k=2` the constant is better" (fails at `N=2`, `r≥6`)
and "The constants depend on `ρ` only through its rank" (they depend on its support). Majors 1 and 2.

## Blockers
None.

## Major issues

**M1. "For `k=2` the constant is better" is false for small `N` and large `r`.**
Take `r=6`, `N=2`, an orthonormal basis `e_0,…,e_5`, `η = 5^{-1/2} Σ_{i≥1} e_i⊗e_i` and
`K_2 = |e_0e_0⟩⟨η| + |η⟩⟨e_0e_0|`. Then `spr_2 = 2`, because `(e_0e_0 ± η)/√2` have the same one-body density and energies `±1`.
At `z=e_0` the double excitation has five singular values `1/√5`, so `t(K_2) ≥ √5`. The "better" bound (two) is
at least `2.236`. The first bound (gap) is `ξ_{2,2}·2 = 2`. The second form of (two) is smaller than `ξ_{N,2} spr_2`
exactly when `N−1 ≥ √(r−1)/2` (checked for `r≤40`, `N≤60`). Proof of "if": without the cap,
`ξ_{N,2} ≥ 2(r−1)/(N+r−1)`, and `ξ_{N,2}<1` forces `N>r−1`; with `s=√(r−1)`, `4s(N−1) ≥ 2N > N+s²`.
Both inequalities remain true; only the comparison is wrong.
Replace
```tex
 For $k=2$ the constant is better:
```
with
```tex
 For $k=2$ and $N\ge2$ there is a second bound, no larger than the first as soon as $N-1\ge\frac12\sqrt{r-1}$:
```
In the last remark replace `For\ntwo particles $t(K_2)$ is better, because` with
`For\ntwo particles and $N-1\ge\frac12\sqrt{r-1}$ the constant $t(K_2)$ is better, because`.

**M2. "The constants depend on `ρ` only through its rank" is false.**
`spr_k(f)` and `t(K_2)` are computed on `V = supp ρ`. Example: on `C³` take `f(P)=tr(ZP)²`, `Z=diag(1,−1,0)`, and
`ρ=I/2` on `span(e_0,e_1)` or on `span(e_0,e_2)`. Rank and eigenvalues are the same, but `spr_2` is `2` and `1/2`, and
the shortfall at even `N` is `1/(N−1)` and `1/(4(N−1))`. What is true, and is the point: no eigenvalue enters, and a
bound uniform in `ρ` exists. Compressing `K_k` and a field on `V'` to `V` cannot raise the spread, and a submatrix has
no larger sum of singular values.
Replace
```tex
 So $L_N^{\rm pol}(f;\rho)\uparrow\roof_f(\rho)$ with error $O(1/N)$. The constants depend on $\rho$ only through its rank,
 not through its eigenvalues.
```
with
```tex
 So $L_N^{\rm pol}(f;\rho)\uparrow\roof_f(\rho)$ with error $O(1/N)$. The bounds depend on $\rho$ only through its support $V$,
 not through its eigenvalues. If $f$ is given on a larger space $V'$, the spread and $t(K_2)$ computed on $V'$ are at least those on
 $V$, so with them the bounds hold for every $\rho$ on $V'$, and only the rank of $\rho$ enters.
```

**M3. The closest prior result for general `k` is missing, although it is in `refs/`.**
Jeronimo–Wu–Xu (arXiv:2608.02590), Theorem 4.1, Eq. (4.1) (announced as Theorem 1.3), read by me with its proof: for
`3≤k≤N` the `k`-particle marginal of an `N`-boson state is within `4k√(r−1)/N` in *half* trace norm of a mixture of
condensates, with no condition on the mean. The node cites only their Prop. 3.5, and then says that the cited nodes did
not find (gap) for general `k`. Consequences:
- For step ⟨1⟩3, which the last remark proposes as the headline, their theorem gives at once
  `e(W) − λ_low(G_N(W)) ≤ (4k√(r−1)/N)·spread(K_k − dΓ(W)/k)`. That is mean field to order `1/N` at every `k`, in print up to
  one line, with a better power of `r` (better constant from `r=7` on).
- What is not there: the exact mean, hence the spread *minimised* over fields. In their form the spread is that of
  `K_k` minus the *given* field. At the optimal field `W_*` this can grow like `osc f/λ_min` (`rf-duality`, Statement 3(d)).
  So the `λ_min`-free bound at fixed density does not follow from their theorem in this way.
- "The best constant" is therefore a sharper open question: is `√(r−1)` possible at fixed density for `k≥3`?

In "Closest prior results" replace
```tex
In partial searches the cited nodes did not find \eqref{eq:fdfield-gap} for general $k$. This node adds only the assembly.
```
with
```tex
For $k\ge3$ the closest result is Jeronimo, Wu and Xu, Theorem~4.1, Eq.~(4.1): the state of $k$ out of $N$ bosons is within
$4k\sqrt{r-1}/N$, in half the trace norm, of a mixture of condensates whose mean is not prescribed. In a given field $W$ this yields
$e(W)-\lambda_{\rm low}(G_N(W))\le\frac{4k\sqrt{r-1}}N(\lambda_{\max}-\lambda_{\rm low})(K_k-\dG(W)/k)$, with a better power of $r$ than step
$\langle1\rangle3$. Because the mean is free, the spread there is that of $K_k$ minus the given field, which at the optimal field can grow like
$\osc f/\lambda_{\min}$ (\texttt{rf-duality}, Statement~3(d)). The exact mean in step $\langle1\rangle2$ is what allows the least spread over all
fields, with no eigenvalue of $\rho$. In partial searches the cited nodes did not find \eqref{eq:fdfield-gap}, at fixed density, for $k\ge3$. This
node adds only the assembly.
```
In "What is not established" replace `The best constant in \eqref{eq:fdfield-gap};` with
`The best constant in \eqref{eq:fdfield-gap}, in particular whether $r-1$ can be replaced by a multiple of $\sqrt{r-1}$ for $k\ge3$, as it can when the density is not prescribed;`.
(For the orchestrator: the accepted `bo-lastparticle-sharp`, "Comparison with the accepted bounds", has the same omission.)

**M4. Notions used without a definition** (`CLAUDE.md`, "Elementary"; the brief makes this a major).
- *Modulus of continuity*, (ii). Replace `and $m_f$ is a modulus of continuity of $f$.` with
  `and $m_f$ is a modulus of continuity of $f$: a nondecreasing function on $[0,1]$, tending to $0$ at $0$, with $\abs{f(P)-f(Q)}\le m_f(\operatorname{dist}(P,Q))$.`
- *Schur yield* and *ebit*, (iii). `M_N` and `L_N^S` are never defined. Replace the parenthesis
  `(Alice measures how her $N$ halves transform under permutations; the entanglement this leaves, in ebits per\n  pair): its level $L_N^S$ satisfies` with
```tex
(on two pairs Alice asks whether her two halves are symmetric or antisymmetric under exchange. For $N$ pairs she measures in the same way which
  irreducible representation of the permutations her $N$ halves are in. If its dimension is $f^\lambda$, she and Bob are left with a maximally
  entangled state of $\log_2f^\lambda$ bits, and $M_N$ is the observable with value $N^{-1}\log_2f^\lambda$; \texttt{bo-schur}): its level
  $L_N^S(\rho)=\min_{\Gamma^{(1)}=\rho}\Tr(M_N\Gamma)$ satisfies
```
- *Harmonic extension*, circle (b). Replace `It is the real roof for the\nharmonic extension of $f$ to the sphere and for a square` with
  `It is the real roof when $K_k$ is the harmonic extension of $f$ (each $\cos\ell\theta$, $\sin\ell\theta$ becomes the real, imaginary part of $(n_z+\ii n_x)^\ell$ on the Bloch sphere) and for a square`.

## Minor issues and nits
1. **The one-sided form of (i)** is used in (iii) and never stated. Add at the end of (i), after `as small as desired.`:
   `If $0\le f-p\le\delta$ on all pure states, then $0\le\roof_f(\rho)-L_N^{\rm pol}(p;\rho)\le\delta+\xi_{N,k}\,\fdfspr_k(p)$.`
   Add to its proof: `If $0\le f-p\le\delta$, integrating over any preparation gives $\roof_p\le\roof_f\le\roof_p+\delta$.`
2. **"nothing changes" on a larger space** is too strong. The level and the roof do not change. The spread can grow, and
   the best field need not exist (`bo-lift`, example after Statement 3). Replace
   `If $\rho$ is regarded as a state of\na space $V'\supset V$, nothing changes: a bosonic state of density $\rho$ lives on $\Sym^NV$. The rank $r$ is that of $\rho$.` with
   `If $\rho$ is regarded as a state of a space $V'\supset V$, the level and the roof do not change, because a bosonic state of density $\rho$ lives on $\Sym^NV$. Compute $r$, the spread and the fields on $V$: on $V'$ the spread can be larger and a best field in \eqref{eq:fdfield-dual} need not exist (\texttt{bo-lift}, after Statement~3).`
3. **Circle (b), "This is why … not `osc f`".** At `k=2` the shortfall is `1 ≤ osc f = 2`, so it shows nothing. It works from
   `k=3`. Replace `This is why \eqref{eq:fdfield-gap} has the spread of $K_k$ and not $\osc f$.` with
   `For $k\ge3$ the shortfall $2^{k-1}-1$ exceeds $\osc f=2$, so \eqref{eq:fdfield-gap} would be false with $\osc f$ in place of the spread.`
   Also replace `with eigenvalues $\pm2^{k-1}$, while` with `with eigenvalues $\pm2^{k-1}$ and otherwise $0$, while`. Its spread modulo
   fields is still `2^k`: the two extreme eigenvectors have the same one-body density.
4. **Circle, two meanings of `f`.** `spr_k(f)` and `roof_f(ρ)` need the cost on all rays, while `f` is given on the circle. After
   `$\roof_f(\rho)$ for the roof over all preparations;` insert `the latter, and the spread, refer to the cost $\Tr(K_kP^{\otimes k})$ on all pure states and so depend on the choice of $K_k$;`.
5. **Circle (c)**: the tuned lift is `rb-bosons` Statement **7.1**, not 7. Replace `at any $N$ (Statement~7)` with `at any $N$ (Statement~7.1)`, and add 7.1 to the header.
6. **Step ⟨1⟩6** quotes `spr_2 = 2` without a reason. Replace `here\n$t(Z\otimes Z)=1$ and $\fdfspr_2(f)=2$.` with
   `here $t(Z\otimes Z)=1$, so \eqref{eq:fdfield-two} gives $\fdfspr_2(f)\ge2$, and $Z\otimes Z$ has spread $2$.`
7. **The spread's minimum exists**: add after its display `The minimum exists: the spread is a norm on the Hermitian operators modulo multiples of $I$, and the fields form a subspace.`
8. **"The third does not come from (i): `M_N` changes with `N`"** is not the reason (`T_N(f)` changes too). Replace with
   `The third does not come from (i): $M_N$ acts on all $N$ particles at once, so $k=N$ there, and $\xi_{N,N}=1$ for $N\ge3$, $r\ge2$.`
9. **"What is not established", last sentence.** After this review replace `written in answer to its\nreview;` with
   `written in answer to its review and re-derived in \texttt{reviews/fd-field.md} by one model only, Claude Opus~5.6;`.
10. **`dag.md`** lists four dependencies and status `open`. The node also rests on `bo-lastparticle-sharp`, `rf-duality` and,
    for the corollary, on the nodes in its header.
11. The check's table heads its columns `beta`; the node writes `ξ`. A line in `check.txt` saying so is enough.

## The two standards
**Elementary.** Undefined: the four notions of M4. Everything else in the main theorem is defined on the spot. The opening example is good.

**From the Book.** The statement (a)–(c) is the right form. The proof of (gap) can lose its detour through the optimal field,
and with it `rf-duality`. Replacement for step ⟨1⟩4 (step ⟨1⟩3 stays, for the dual reading):
```tex
\step{1}{4} The inequality \eqref{eq:fdfield-gap} and the dual reading.
\pf Let $\Gamma$ attain the level, and take $\mu$ as in step $\langle1\rangle2$. Its mean is $\rho$, so
$\roof_f(\rho)\le\int f\,\dd\mu=\Tr(K_k\Gamma_k[\mu])=L_N^{\rm pol}(f;\rho)+\Tr(K_kX)$ with $X=\Gamma_k[\mu]-\Gamma^{(k)}$, and $\Tr(K_kX)$ is bounded as in step
$\langle1\rangle3$. For the dual reading, \eqref{eq:fdfield-dual} and equality at the best field are \texttt{bo-lift}, Eq.~(bo-lift-field). An optimal
field $W_*$ exists by \texttt{rf-duality}, Statement~3, and loses $e(W_*)-\lambda_{\rm low}(G_N(W_*))$, bounded in step $\langle1\rangle3$.
```
I would show the reader only the simple bound `(1+1/√2)(r−1)k/N` in the statement and move `ξ_{N,k}` to a remark. It is the
one ugly formula, it gains a factor of at most about 1.7 at large `N`, and it is the only part resting on the unreviewed remark.
This is advice, not a condition.

## Checked
**1. Citations**, each opened in the accepted node.
- `bo-lift` St. 1 (with step ⟨1⟩1), Eqs. (bo-lift-gap), (bo-lift-field); `bo-lastparticle` (bolp-mean) and the energy statement, step ⟨1⟩2;
  `bo-lastparticle-sharp` St. 4; `bo-twobody` St. 2 with step ⟨1⟩2 at fixed density; `bo-gap`; `rf-duality` St. 1(b), 3.
- `rf-continuity` first statement; `fd-fock` lemma and corollary; `bo-toeplitz` St. 1, 2, 4(i); `al-simplex` St. 2, last step;
  `sh-series` St. 1, 2(c), 4; `bo-schur` St. 1; `bo-rate` St. 1; `rb-toeplitz` St. 3; `rb-bosons` St. 1–4, 6–8; `rb-formation` St. 3.
- All say what is used, with trace-one marginals, `H_N` an average over `k`-sets, fields divided by `N`, and the full trace norm
  halved exactly once. The one wrong number is minor 5.
- **No two accepted nodes disagree on a normalisation or a constant.** One is out of date, not wrong: the energy statement of
  `bo-lastparticle` says only two bounds are available at `k=N`; Statement 4 of the sharpening adds a third.

**2. The remark (bolp-sharp-raw), re-derived in full; it is correct.** `C_k`, `R_z`, `H_z`, `L_z`, `Z`, `c`, `m`, `d`, `B` as in that node.
- `D_{N−k}∫R_z = Γ^{(k)}`. Each `I_iQ_{≠i}` puts `Q` on `N−1` slots and contributes `c = D_{N−k}/D_{N−1}`; `Q^{⊗k}` contributes `D_{N−k}/D_N`.
  With `D_N/D_{N−1} = (N+r−1)/N` this gives `kc − (k−1)D_{N−k}/D_N = (D_{N−k}/D_N)(1+(r−1)k/N) = m`.
- `H_z² = H_z` gives `tr Z = m`. Integrating `(H_z−m)R_z(H_z−m) ≥ 0` gives `Z ≥ m²Γ^{(k)}`; its trace gives `m ≤ 1`.
- `H_zC_k = L_zC_1` on `Sym^N` gives `Z = c E[L_zP_wL_z†]`. Since `‖L_zw‖² = 1+(k−1)(1−s) ≥ 1`, `Z ≥ cB` and `m = c(1+d)`.
- So `Ω = Z/m` is a state with `Γ^{(k)} ≤ Ω/m` and `B ≤ (1+d)Ω`. With `t = max{1/m, 1+d}` both are below `tΩ`, and
  `tΩ` minus each is positive of trace `t−1`. Hence their distance is at most `2(t−1)`, with no case split.
- The overlap of `w^{⊗k}` with `L_zw` is the probability of at most one failure in `k` trials. This gives `√(2k(k−1)) θ_N`. Halving gives `ξ_{N,k}`.
- Never larger than (bolp-sharp): for `u=(r−1)k/N ≤ 2/(2+√2)`, `1/m−1 ≤ u`, `d ≤ u` and `kθ_N ≤ u`; beyond that (bolp-sharp) is its cap.
- Numerically (`scratch/review-fd-field/check.py`, random pure and rank-two states, `r=2`, `N=2,3,5` and `r=3`, `N=3`, `k` up to `N`): `tr Z=m`, both
  matrix inequalities to `1e-15`, half distance below `ξ`. The opening pair gives `2/3` against `ξ_{2,2}=5/6`.

**2, the rest.**
- Step ⟨1⟩3: the one-particle marginal of `X` vanishes, so any field may be subtracted. Correct, and it needs the exact mean.
- Asymptotics `N ξ → (r−1)(k−1+√(k(k−1)/2))`: by hand, and at `N=10⁶` for three `(r,k)`. `ξ_{N,2}=2/(N+1)` at `r=2`, `N≥3`: `1/m−1 = 2/((N−1)(N+2)) ≤ 1/(N+1)`.
- Half-spread form of (two): correct. `spr_2(Z⊗Z)=2` by a semidefinite programme.
- (i): two-sided and one-sided forms correct. (iii), first item: `(2+√2)·4 = 8+4√2`, the induction (exact to `L=199`) and the
  final rate (`4≤N<5000`, three `(s,r)`) hold.
- `cos kθ`: symbol, eigenvalues `±2^{k−1}`, density `I/2`, spread modulo fields `2^k`, for `k=2,…,5`. `I−Y⊗Y`: by hand.
- (gap) on four random `K_k` (`r=2`, `k=2,3`, `N≤6`): holds, largest ratio `0.21`.

**3. Edges.** `r=1`, `k=1`, `N=1` (`ξ_{1,1}=0`) and pure `ρ` are right. `N=k` is right: `D_0=1`, and the remark's proof covers it.
Less than full rank: M2 and minor 2.

**4. Author's numbers.** Five read against `runs/fd-field/check.txt`: `0.09091` twice, `0.30769 = 4/13`, `2.29665`, 55 of 84, `2.1e-8`. All agree. The check was not rerun. The node compiles alone.

Commands: `nice -n 10 bin/light -- .venv/bin/python -B scratch/review-fd-field/check.py` (22 s) and `…/check2.py`; outputs beside them.

**Not checked.** The proofs inside the cited accepted nodes, except the sharpening's. The prior-work sources other than
Jeronimo–Wu–Xu, Theorem 4.1 (whether their equation numbers are right was not reopened). The third rate `C log₂N/N` beyond its citation.


# Review of fd-field — round 2 (second reader, wave 8, 2026-12-22; had not seen the rounds above)
Reviewer: GPT-6.2 Sol

Verdict: FIX NEEDED

### Blockers

None. The central theorem and its constants survive the checks below.

### Major issues

1. **The approximation claim needs a variable polynomial degree** (`fd-field.tex`, corollary (i), lines 146–151). The phrase “as small as desired” follows the restriction `degree at most k ≤ N`. At fixed `N`, the symbols form a closed finite-dimensional space. At `k=N=1`, take the qubit cost $f(P)=|\operatorname{Tr}(ZP)|$. Every affine symbol has the same average on the two opposite poles as on two opposite equatorial rays, whereas the averages of $f$ are one and zero. The uniform error is at least $1/2$. Suggested text: “For every $\epsilon>0$ there is an integer $k\ge1$ and a polynomial cost $p$ of degree at most $k$ with $\|f-p\|_\infty<\epsilon$. The displayed bound then holds for all $N\ge k$.” `fd-fock` gives density of the union over degrees.

2. **The averaged modulus is a supremum** (corollary (ii) and its proof, lines 159–161, 185–188). The stated definition of modulus permits a jump. For a constant cost let $m_f(d)=\mathbf1_{d>1/2}$ and $t=1/4$. Laws that place mass $1/(4a^2)$ at $a>1/2$ and the remaining mass at zero approach average modulus one as $a\downarrow1/2$. Attaining one would require $d>1/2$ almost surely and hence $\mathbb E d^2>1/4$. State “the supremum of $\mathbb E m_f(d)$ over laws on $[0,1]$ satisfying $\mathbb E d^2\le t$.” In step ⟨1⟩2, apply `bo-toeplitz` with $\min\{m_f,\operatorname{osc}f\}$, which satisfies that node's H2. Its averaged modulus is bounded above by the one here. The numerical constants are correct.

3. **The circle paragraph needs the square hypothesis and the checkerboard's interaction** (lines 221–231). `rb-bosons` Statement 8 uses the square of a linear combination of $n_z,n_x$, as specified by its H3. A general polynomial square fails. For example, $(n_z^2+n_x^2)^2$ is a real polynomial square of degree four with real roof one. Its sphere roof at the centre is zero, attained by the two $Y$ poles, and its symmetrically lifted operator has a real representative. Also, the checkerboard reference follows the tuned representative, whereas Statement 4 applies to $Z\otimes Z$. At $m=0,N=4$ the old balanced occupation has tuned energy $1/3$ and the two $X$ condensates mixed evenly give the tuned minimum zero. Suggested text: “The two roofs agree for the harmonic extension and for the extension $(a n_z+b n_x)^2$ of the square $(a\cos\theta+b\sin\theta)^2$.” After the tuned representative, use “For $K_2=Z\otimes Z$ at $m=0$, the rescaled minimiser has the parity pattern in `rb-bosons`, Statement 4.”

4. **The priority remark misses the exact-density PPT comparison and overstates another source's scope** (lines 242–256). In the December 16 preprint *No Particle Left Behind*, Zeiss, v2 Theorem 4, covers a single bosonic block positive under partial transpose across its balanced cut. One measure has the exact one-body mean and gives full trace-norm error $C_r k(k-1)/N^4$ simultaneously for $1\le k\le N$. Applying the calculation in step ⟨1⟩3 at fixed density gives the corresponding PPT-constrained energy estimate with half this coefficient times the spread. The local Zeiss–Berta Corollary 3 optimises over powers of one-site density operators with no mean constraint and reports zero in dimension two and $\Theta(N^{-4})$ for fixed dimension at least three. Keep it as a comparison, add the one-block theorem, and qualify the negative search as “For unrestricted bosonic states, the sources we checked give no earlier bound of the form (fdfield-gap) at fixed density for $k\ge3$.” Also specify “polynomial entanglement costs built from the reduced spectrum” for van Cleemput–Gühne–Rico, Result 1, whose observable is the reduced-spectrum operator of their Eqs. (13), (15), and (17). [Zeiss, v2, Theorem 4](https://hexagonmath.org/pdf/2612.03079v2) · [Zeiss and Berta, Corollary 3](https://arxiv.org/abs/2612.25029) · [van Cleemput, Gühne and Rico, Result 1](https://arxiv.org/abs/2610.37785)

5. **The witness citation gives an upper bound and does not establish inverse-eigenvalue growth for polynomial costs** (lines 249–252). `rf-duality` Statement 3(d) gives an upper estimate $\operatorname{spread}(W_*)\le\operatorname{osc} f/\lambda_{\min}$ and a sharp example with a kink. In fact for a fixed polynomial symbol the spread of any roof-optimal field is $O(\lambda_{\min}^{-1/2})$. To see this, shift the field so $e=0$ and put $D=(\max f)I-W_*$. At an optimal atom $z$ the expectation of $D$ is at most $\operatorname{osc}f$. Tangential differentiation of the contact equation bounds $\|(I-P_z)Dz\|$ by $k\|K_k\|_{\rm op}$ (vary both $u$ and $iu$, or choose $u$ parallel to the projected vector). Average $\|Dz\|^2$ over an optimal ensemble and use $\lambda_{\min}\|D\|_{\rm op}^2\le\operatorname{Tr}(\rho D^2)$. The same order bounds the spread of the field-adjusted interaction. Suggested text: “This estimate uses the spread of $K_k-\mathrm d\Gamma(W)/k$ at the given field. At the roof-optimal field the general witness estimate gives an upper bound $\operatorname{spread}(K_k)+\operatorname{osc}f/\lambda_{\min}$ on this spread. Exact one-body matching gives the spread minimised over fields and removes the eigenvalue factor.”

6. **The Schur-yield explanation omits what Alice and Bob keep** (lines 172–175). `bo-schur` distinguishes the permutation factor from the factor counting its copies. The guaranteed maximally entangled pair is on the permutation factors. Measuring the type alone can leave additional entanglement in the copy factors. For example, on two Bell pairs the Alice-symmetric outcome leaves a maximally entangled pair of dimension three on the copy factors, whereas the symmetric permutation factor has dimension one and zero yield. Define the irreducible factor and include the discard: “Alice measures the permutation type $\lambda$ of her $N$ halves. Within each type the permutations act irreducibly on a factor of dimension $f^\lambda$, meaning that the only subspaces invariant under all permutations are zero and the whole factor. After she announces $\lambda$ and both discard their other factors, the permutation factors form a maximally entangled pair with $\log_2 f^\lambda$ bits. The observable $M_N$ assigns that yield divided by $N$.”

### Minor issues and nits

- Part (b) uses two valid comparisons that need short arguments. For $k=2$, put $a=\sqrt{r-1}$ and $n=N-1$. If $a\le2n$ and $r\ge2$, then $N+a^2\le 2n+2an\le4an$, so $a/(2n)\le 2\theta_N$. Also $a/(2n)\le1$ and $\xi_{N,2}\ge\min\{1,2\theta_N\}$. This proves the claimed ordering, including when the cap is active. The rank-one comparison is equality. For compression to $V\subset V'$, compress a minimising field and use the variational bounds on extremal eigenvalues. The labelled coefficient matrix for $t$ at $z\in V$ is the corresponding compression from $z^\perp\cap V'$ to $z^\perp\cap V$. Its singular-value sum can only decrease.
- Give the kernel in corollary (ii). The symbol at $Q$ is the average with probability density $D_N(\operatorname{Tr}PQ)^N$ against $\nu$. The root mean square distance is $\sqrt{(r-1)/(N+r)}$ by the symmetric-power resolution on $N+1$ slots. The kernel gives positive weight outside any proper cap with nonempty interior in its complement.
- Qualify the signs in corollary (ii). At $r\ge2$ and $\rho\ne I_V/r$ the linear costs $f(P)=\pm\operatorname{Tr}[(I_V-r\rho)P]$ give opposite signs. At $\rho=I_V/r$, Statement 4(i) gives $L_N^T\ge R_f$ for every $f$. Rank one gives equality.
- In the circle paragraph, specify the increasing number of $Y=+1$ occupations and the phases fixed in `rb-bosons` H1. Use $r=2$ on the open disc and state that at its rim the level and the two roofs agree by pure-marginal uniqueness. Add `rb-bosons` Statement 3 to the dependency list for the harmonic representative and the constant-cost example following it.
- The paragraph beginning “At the edges” can say the bound at $N=k\ge2$, $r\ge2$ reads at most the spread *after capping the simple coefficient at one*. The displayed simple coefficient itself is greater than one there. At $N=k=2$, $r=2$, the raw coefficient is $5/6$.
- In the numerical paragraph, the objective difference is a floating-point comparison with the real-condensate minimum and its circle roof. The cubic circle roof is obtained by a grid linear programme, and the reported primal objective is approximate. Specify that the eigenvalue tests are numerical and record the dual field itself if the table is to be independently used as a certificate. In the script, the capped coefficient comparison uses floating point, even though its rational subexpressions are exact.
- Replace the review history in “What is not established” with a citation to the raw estimate. Qualify “an error of order $1/N$ for smooth costs” as a question about the Toeplitz levels. The asymptotic statement about a bounded series spread follows from balancing $1/(L+1)$ against $(r-1)(L+1)/N$ for fixed dimensions and $r>1$.

### The two standards

**Elementary.** Fields, one-body marginals and the trace distance have concrete definitions. The permanent text should introduce the permutation-factor/copy-factor distinction when it explains $f^\lambda$, and define positive partial transpose on a cut as transposing the matrix indices of the selected particles in a product basis and testing positivity. The kernel formula above makes the size of the Toeplitz averaging region precise. The elementary facts used in the proof are positivity under integration, the trace-norm bound on a Hermitian observable and convexity or compactness as supplied by the cited nodes.

**From the Book.** State the all-field estimate up front. The attained duals of `bo-lift` immediately give the fixed-density difference by taking maxima on both sides. The numerator for two particles has the same all-field form in `bo-twobody`. This would avoid testing the identical signed difference twice across steps ⟨1⟩3 and ⟨1⟩4, while leaving the exactness over condensate mixtures as the motivating first assertion. The short qubit example establishes that the limit is needed.

### Checked

- Step ⟨1⟩3 uses rounding at the density of an arbitrary ground state. Its density can differ from the prescribed density and can be singular. The rounding statement applies on the fixed space to every bosonic state. Equality of the one-body marginals cancels both the given field and every auxiliary one-body term in the spread. Centering the remaining operator at the midpoint of its spectrum gives one half of its spread in operator norm.
- To rederive the constant, contract the last $N-k$ slots against $z^{\otimes(N-k)}$ and call the positive result $R_z$. Let $H_z$ project onto the sectors with zero or one slot perpendicular to $z$. With integration against $D_{N-k}\nu$, the integral of $R_z$ is $\Gamma^{(k)}$ and the integral of $H_zR_z$ is $m\Gamma^{(k)}$. Indeed $H_z$ is the sum of $k$ terms testing $N-1$ slots against $z$, minus $k-1$ terms testing all $N$. The coherent-state resolution gives $m=kD_{N-k}/D_{N-1}-(k-1)D_{N-k}/D_N$. The integral $Z$ of $H_zR_zH_z$ has trace $m$. Integrating $(H_z-mI)R_z(H_z-mI)$ shows $Z\succeq m^2\Gamma^{(k)}$.
- The contraction down to one remaining slot gives $Z=(D_{N-k}/D_{N-1})\mathbb E[L_zP_w L_z^*]$, where $L_z(az+b)=az^{\otimes k}+\sum_i z^{\otimes(i-1)}\otimes b\otimes z^{\otimes(k-i)}$ for $b\perp z$. With $s=|\langle z,w\rangle|^2$, $\mathbb E(1-s)=\theta_N$ by the resolution on $N$ slots, and $\|L_zw\|^2=1+(k-1)(1-s)\ge1$. Thus $Z/m$ also dominates $B/(1+(k-1)\theta_N)$, where $B$ averages the normalized projectors of $L_zw$. With $t=\max\{1/m,1+(k-1)\theta_N\}$, the trace norms of the positive differences $tZ/m-\Gamma^{(k)}$ and $tZ/m-B$ are both $t-1$.
- The squared overlap of $w^{\otimes k}$ with the direction of $L_zw$ is the binomial probability of at most one failure with failure probability $1-s$. A union bound over the $\binom{k}{2}$ pairs makes the trace distance at most $\sqrt{\binom{k}{2}}(1-s)$. Average, use the common upper bound above, and cap the trace distance by one to get (fdfield-xi).
- To check the simplification put $u=(r-1)k/N$. When $(1+1/\sqrt2)u\ge1$, the cap suffices. Otherwise $u<2-\sqrt2$, and the dimension product gives $m\ge(1-u)(1+u)=1-u^2\ge(1+u)^{-1}$ since $u+u^2\le1$. Also $(k-1)\theta_N\le u$ and $\sqrt{\binom{k}{2}}\theta_N\le u/\sqrt2$. At $k=1$ the dimension ratio cancels the last factor in $m$ exactly. At $r=1$ it is an empty product and $\theta_N=0$. At fixed $k,r$, expansion gives $m=1+O(N^{-2})$ and $N\theta_N\to r-1$. For $r=k=2$, $1/m-1=2/((N-1)(N+2))$, dominated by $1/(N+1)$ for $N\ge3$. At $k=N\ge3$, $m=r/D_N\le2/(N+1)\le1/2$ for $r\ge2$, since $D_N/r=\binom{N+r-1}{N-1}/N$ increases in $r$.
- `bo-lift` Statements 1–3 assume the finite-dimensional support of $\rho$ and a Hermitian polynomial representative with $N\ge k\ge1$, exactly the theorem's domain. A lift of an attained law is feasible with the same energy. Discarding one slot preserves the $k$-body and one-body marginals and gives monotonicity. The feasible set is compact and nonempty. The map taking a one-body marginal is onto the states on the support by lifting spectral laws. This and full rank on the support give the attained level dual. The continuous polynomial cost satisfies the hypotheses of `rf-duality` Statements 1 and 3, giving an attained roof field. Optimising the field bound thus gives the same fixed-density estimate as step ⟨1⟩4, where the direct argument tests the level minimiser.
- `bo-lastparticle` Eq. (bolp-mean) and `bo-lastparticle-sharp` Statement 4 and its raw remark have $N\ge2$ and apply to any trace-one bosonic state on $V$. One can use the finite pure spectral decomposition in `bo-lastparticle`, which gives an allowed measurable conditional splitting. At $N=k=1$ the spectral measure gives zero error. `bo-lastparticle`'s energy step ⟨1⟩2 uses only trace zero and a Hermitian test, so the use of its calculation in the unconstrained field is valid. Its energy statement itself requires the prescribed mean.
- `bo-twobody` Statement 2 applies with $N\ge2$ and $V=\operatorname{supp}\rho$. The labelled tensor coefficient matrix in that statement is needed to interpret the singular-value sum. A scalar shift of the one-body field shifts the pair operator by that scalar, so least operator norm over fields equals half the least spread. In the proof of that statement step ⟨1⟩2 already gives the estimate for every $W$ at $r\ge2$, and at rank one it is equality. For $Z\otimes Z$, $t=1$ by the equatorial ray with $Zz\perp z$ and the eigenvalue range is two. The two-body inequality forces the optimised spread to be at least two. The `bo-gap` spectrum $(s^2-N)/(N(N-1))$ with $s=-N,-N+2,\ldots,N$ attains the level at a central occupation or the equal mixture of the two central occupations. The mean is $I/2$ and the roof is zero from two opposite equatorial rays.
- `rf-duality` Statement 1(b) gives the support argument for ensembles. For any feasible bosonic state on the larger space, the sum of the slot projectors onto $V^\perp$ has zero mean. Positivity forces the bosonic state to be supported on the kernel of that sum, namely $\operatorname{Sym}^N V$. This yields the support restriction used with `bo-lift`. Its post-Statement-3 example has $\langle 11|G_2(W)|00\rangle=1$ for every ambient field, so the only feasible state cannot be a ground state in any ambient field and the dual supremum is unattained there.
- Corollary (i) follows by integrating the uniform discrepancy before taking either roof. `rf-continuity` Statement 1 applies on $V$ without H3, and `fd-fock` establishes uniform density with no fixed degree cutoff. Its finite-symbol lemma makes $T_N(f)$ the representative of its own symbol in (ii); that symbol is $B_N f$ by `bo-toeplitz` Statement 1.
- Corollary (ii): for last-particle outcome density $p$ and Husimi density $q$, contraction gives $(1-\theta_N)q=p\,\mathbb E[|\langle z,w\rangle|^2\mid z]$. Hence $p=(1-\theta_N)q+h$ with $h\ge0$ of mass $\theta_N$, and exchanging $p$ and $q$ in the cost costs at most $\theta_N\operatorname{osc}f$. The other change, from $z$ to the reported ray $w$, costs at most $\hat m_f(\theta_N)$. In the other direction the lift of any optimal law for $f$ changes its energy by at most $\hat m_f((r-1)/(N+r))$, by the kernel's mean square distance. Cauchy–Schwarz gives the Lipschitz bound and splitting at any fixed distance followed by taking it to zero gives convergence for continuous $f$. This checks the constants and the uses of Statements 1, 2 and 4(i); the rank-one discrepancy vanishes identically.
- Corollary (iii), series: `sh-series` Statement 1 sums $\sum_{i:x_i>0}(1-x_i)^{L+1}\le\sum_{i:x_i>0}(1-x_i)=\operatorname{rank}\sigma-1\le s-1$. Statement 2 gives the interval of width at most $2\Xi_L$ including after compression to the support. Its character bound uses that a permutation on a finite-dimensional representation is unitary. With $L=\lfloor\tfrac12\log_2N\rfloor$, $N\ge4$ implies $1\le L<L+1\le N$. The induction on $(L+1)\sum_{j=1}^L2^j/j$ starts at $L=1,2$ and the step uses $3(L+2)\le4(L+1)$ for $L\ge2$. The resulting factor is $4(2+\sqrt2)/\ln2=(8+4\sqrt2)/\ln2$. The entropy error coefficient uses $(L+1)\ln2>\tfrac12\ln N$. The hypothesis of `sh-series` Statement 4 is stated explicitly. Along its product-to-entangled segment the entropy has a logarithmic factor at the product end, incompatible with a rational function of the segment coordinate coming from a polynomial in $P$.
- Corollary (iii), averaged entropy: `al-simplex` Statement 2 uses the amplitude-ball derivative of $-s_j^2\log_2s_j^2$, bounded by $2/\ln2<3$ on each singular value and zero at zero. There are at most $s$ singular values. Aligning the phases gives amplitude distance at most $\sqrt2\operatorname{dist}(P,Q)$, yielding $3\sqrt{2s}\sqrt{\theta_N}$. The range is at most $\log_2s$ from the Schmidt-rank entropy bound. The cited modulus applies to the complex bipartite embedding and its restriction to $V$.
- Corollary (iii), Schur: `bo-schur` Statement 1 and its construction give the condensate yield in bits of $M_N=C_N/N$, with the observable compressed to $V$ for the level. `bo-rate` Statement 1 applies to arbitrary finite-dimensional $A\otimes B$ and $N\ge1$, without its logical-qubit hypothesis. Writing $a=d_A$ and $q=a\operatorname{rank}(\operatorname{Tr}_A\rho)$, its explicit coefficient at $N\ge2$ is $(1+1/\ln2)(q-1)+\frac12(a-1)(a+2)(1+\log_2(1+a/2))$. Bound the first logarithm using $\ln(1+x)\le x$, the second term using $N+q-1\ge N$, and the last logarithm using $\log_2(N+a)\le[1+\log_2(1+a/2)]\log_2N$. The lower coefficient is $\Delta(\rho)^2/2>0$ at every fixed entangled $\rho$, since the set of separable states is compact and excludes that state. Pure entangled states satisfy the same order, and separable states have zero gap.
- Circle (a)–(b): using the convention in `dictionary.tex`, a circular occupation amplitude is $a_{N,j}e^{-i(j-N/2)\theta}$, hence the matrix has entry $a_{N,j}a_{N,l}c_{l-j}$. This verifies the sign of the Fourier objective. `rb-bosons` Statements 1–2 and `rb-toeplitz` Statement 3 identify the positive moment lists with real laws, including the degenerate rim case. Dropping constant diagonals keeps positivity and all three Bloch constraints, including zero $Y$ mean. Conjugation of the state preserves energy for the specified real $K_k$. The harmonic replacement in Statement 8 uses the Poisson law with moments $(n_z+i n_x)^d$, and the square replacement uses a chord on which the linear functional being squared is constant. For $I-Y\otimes Y$, the two circular condensates are a feasible zero-energy mixture for a positive interaction. For the harmonic $\cos k\theta$, the only two nonzero eigenvalues are $\pm 2^{k-1}$. The negative cat state has density $I/2$ after tracing any nonempty complement, and the equispaced circle minima give roof $-1$. The claimed failure of the oscillation bound begins at $k=3$. The least spread in this example is exactly $2^k$, since the positive and negative cats have the same one-body mean and their energy difference cannot be changed by a field.
- Circle (c): `rb-bosons` Statement 6 uses positivity of $\operatorname{Var}(\mathrm d\Gamma(Z)/N)$ for the upper gap and a bounded-width group of consecutive occupations with the required transverse mean for its asymptotic lower gap. This variance is $O(N^{-2})$ at each fixed interior point. For Statement 7.1, subtract the lifted tangent field $2zZ-z^2 I$ from the tuned operator. The remainder is the positive projector outer product of $(1-z)|00\rangle-(1+z)|11\rangle$ without normalisation. The real fixed-height chord ensemble attains equality. Statement 4 concerns the parity of the occupations for the original square. `rb-formation` Statement 3 uses the same real logical target and the same Schur level with both complex and real feasible states. The number of allowed labels is $\sum_{j=0}^{\lfloor N/2\rfloor}(N-2j+1)=(\lfloor N/2\rfloor+1)(N+1-\lfloor N/2\rfloor)$, so the bound is $\log_2D/N$.
- Dependency status checked in `dag.md`: `bo-lift`, `bo-lastparticle` (including `bo-lastparticle-sharp` Statement 4 on the same row), `bo-twobody`, `bo-gap`, `rf-duality`, `rf-continuity`, `fd-fock`, `bo-toeplitz`, `al-simplex`, `sh-series`, `bo-schur`, `bo-rate`, `rb-toeplitz`, `rb-bosons` and `rb-formation` are accepted. The `fd-field` row asks for an attained condensate equality, quantified fixed-density convergence and finite-level strictness in an example. The theorem supplies all three.

### Sources checked for the priority remark

- Tóth–Moroder–Gühne Eq. (10) presents the exact symmetric fully separable problem for a polynomial in expectation values, retaining the one-site density. Their description of Eq. (6) makes the required symmetric-subspace support explicit. Extra slots can pad the observable with identities, giving the same argument for $N\ge k$. [Paper](https://arxiv.org/abs/1409.3806)
- Van Cleemput–Gühne–Rico Eq. (17) retains the one-pair state and imposes Bose support and partial-transpose positivity. Result 1 and Appendix A give completeness with no explicit rate in that result. The scope of the objective is described in major issue 4. [Paper](https://arxiv.org/abs/2610.37785)
- Tóth–Pitrik Eqs. (5)–(6) and (S62), (S74)–(S80) study one variance, with prescribed site marginals. They give an $O(1/N)$ error and monotonicity and allow permutation-invariant optimisers. Benavides-Riveros–Wolff–Marques–Schilling (B9)–(B11) use the two-mode same-mode-pair interaction. At $\gamma_{LL}=1/2,\gamma_{LR}=0$ and even $N$, substituting the value from (B10) into $2F_N/[N(N-1)]-1$ gives $-1/(N-1)$, the affine-normalised example here. [Tóth–Pitrik](https://arxiv.org/abs/2605.03022v3) · [Benavides-Riveros et al.](https://arxiv.org/abs/2002.06943)
- Jeronimo–Wu–Xu Prop. 3.5 gives the unconstrained two-body estimate, with the projective norm of the double excitation equal to its labelled matrix nuclear norm. Their Theorem 4.1 (4.1), with $3\le k\le N$ and $r\ge2$, is in half trace norm by their definition. Testing against the field-adjusted interaction gives exactly the factor $4k\sqrt{r-1}/N$ times its spread. [Paper](https://arxiv.org/abs/2608.02590)
- Chiribella's Thm. 3, Eq. (13), estimates the coherent measurement followed by copying its outcome. The estimate here instead copies the retained conditional ray. Navascués–Owari–Plenio Theorem 2, Eq. (7), replaces the second party's marginal by a depolarised version while preserving the first party's marginal. Berta–Borderi–Fawzi–Scholz Thm. 2.3 imposes a linear equation on each local factor in its bipartite product decomposition, under matching linear assumptions on the extension. These are distinct from choosing one law of identical pure powers with the given mean. [Chiribella](https://arxiv.org/abs/1010.1875) · [Navascués–Owari–Plenio](https://arxiv.org/abs/0906.2731) · [Berta et al.](https://arxiv.org/abs/1810.12197)
- Cotar–Friesecke–Pass Theorems 1.2 and 2.6 give the classical pair-cost convergence and infinite-body mixture formulation at prescribed marginal, under their integrability and cost regularity assumptions. Proposition 3.2 also preserves the marginal exactly in the finite approximation by sampling with replacement. Zeiss–Berta Corollary 3 and Zeiss's separate exact-mean balanced-PPT result have the scopes recorded in major issue 4. [Cotar–Friesecke–Pass](https://arxiv.org/abs/1307.6540) · [Zeiss–Berta](https://arxiv.org/abs/2612.25029) · [Zeiss](https://hexagonmath.org/pdf/2612.03079v2)

### Numerical checks

- The independent script uses the occupation-space partial trace, direct contraction and quadrature for 20 qubit input states including a mixed complex state and a rank-one marginal in an ambient qubit. It imports no project code. With seed `20261222`, quadrature orders 48 and 96 and twice as many phases, the largest refinement change was $2.57\times10^{-7}$, the largest one-body half-norm error was $6\times10^{-15}$, and the largest half-norm bound ratio was $0.818456209$. The script also checked 101,000 dimension comparisons, 531 qubit field comparisons, exact series inequalities through $L=100$, and the Schur label count through $N=100$. The cubic at $m=0,N=12$ gave level $-1.090909091$, gap $0.090909091$, bound $2.2966467$. Command `bin/light -- .venv/bin/python -B scratch/second-reader/fd-field/check.py`.
- Re-ran the supplied test with only the two output paths redirected into this review directory. All assertions passed. The 84 programmes included 55 reported inaccurate, with largest reported level bracket $2.0463\times10^{-8}$ and largest real-condensate minimum versus circle roof difference $9.9825\times10^{-8}$. The supplied and re-run tables agree on these figures. The level brackets and quadrature comparisons use floating point.


# Review of fd-field — round 3 (second reader, wave 8, 2026-12-22; had read round 2 and the answer to it)
Reviewer: GPT-6.2 Sol
Reviewed revision: `64c7d92`

Verdict: ACCEPT

### Blockers

None.

### Major issues

None. All six round 2 major findings are resolved.

### Minor issues and nits

1. **Define the matrix in the two-body norm at first use** (lines 49–50). A first-time reader needs to know which singular values a two-particle vector contributes. Use “For each unit vector $z$, expand the part of $K_2(z\otimes z)$ with both particles in $z^\perp$ as $\sum_{ij} B_{ij}e_i\otimes e_j$ in an orthonormal basis of $z^\perp$. Then $t(K_2)$ is the largest sum of singular values of $B$ over $z$.” A change of basis is unitary on both matrix factors. This is the dictionary's convention and the one used in step ⟨1⟩7.

2. **State the scope of the edge bound and the opening example** (lines 24–25, 79–81). “This is the general situation” can carry the example's strict inequality into cases such as $k=1$, where every level equals the roof. “In general the energies increase to the roof from below or attain it at a finite level” conveys the intended ordering. At $N=k$ the simple coefficient exceeds one and capping it gives the spread bound. The sharper coefficient still gives $5/6$ at $r=N=k=2$. Replace “and what remains is” with “and capping it at one gives.”

3. **Clarify the scope of three statements about Toeplitz and Schur levels** (lines 160–168, 179–184, 211–213, 274–277). Put the Lipschitz estimate in a separate sentence so that the general modulus bound visibly applies to every continuous cost. In the Schur paragraph, “On a condensate, Alice measures…” makes the hypothesis from `bo-schur` explicit, and “the possible types are symmetric and antisymmetric” accommodates the absent antisymmetric sector when $d_A=1$. At line 213, say “Applying (i) directly to the symbol of $M_N$ uses $k=N$.” Acting on $N$ slots alone does not determine the symbol's least degree. For example, on Alice's three qubit slots the normalized sum of the three swaps acts as $1$ on type $(3)$ and $0$ on type $(2,1)$, the only types. Thus $M_3$ is the lift of $(I-F_{12})/3$ after compression, where $F_{12}$ exchanges the two Alice slots. For the open Toeplitz question, specify “an $O(1/N)$ bound on the upper error $\roof_f(\rho)-L_N^T(f;\rho)$, uniform in $\rho$, for smooth non-polynomial costs.” The cited remark already gives an $O(1/N)$ upper error for every continuous cost at fixed full-rank $\rho$, with a factor depending on $\lambda_{\min}$.

4. **Identify the distance in the second PPT comparison** (lines 252, 267–268). Corollary 3 of Zeiss–Berta measures full trace norm to mixtures of $\sigma^{\otimes2}$ with $\sigma$ a one-site density operator. Stating this directly makes the two comparisons precise. Delete “the sources were not reopened for this node,” since the two PPT statements were checked in their local copies during this revision.

5. **Describe the numerical comparison as floating point** (lines 245–249). The test evaluates the dual expression with a floating-point eigenvalue and compares it with the primal solver objective. The cubic circle roof at interior targets comes from a grid linear programme. Use “The solver flagged 55 of 84 programmes. The primal solver objectives and the floating-point evaluations of the dual expression at the solver's fields agree within $2.1\times10^{-8}$.” Replaying the field comparison requires reconstructing the fields from the solver output. The coefficient comparison in the script also uses floating point, with exact rational subexpressions.

### The two standards

**Elementary.** With the matrix interpretation of $t(K_2)$ made explicit, both constants can be read using ordinary eigenvalues, singular values, and partial traces. The new Schur paragraph gives the action on each factor and the PPT paragraph defines the transpose on a cut. In circle (c), “nonzero precisely on entries whose indices have the same parity” specifies the odd-$N$ checkerboard without relying on the picture.

**From the Book.** Part (a) says why there is a roof problem at every finite level, and the parity example shows why the limit is needed. The shortest proof of the fixed-density inequality after step ⟨1⟩3 is to take the two attained maxima of `bo-lift` Statement 2. The direct argument in step ⟨1⟩4 remains useful for the PPT comparison since it tests a minimiser in the prescribed feasible set.

### Checked

- **Condensate equality, monotonicity and duality.** Lifting an attained law preserves both its one-body mean and its integral cost. Tracing out one slot preserves the $k$-body energy and the one-body density. The bosonic marginal map is onto the state space via lifts of spectral laws. The target is full rank on $V$, so both supporting-field maxima are attained there. In the ambient space, the sum of the projectors onto $V^\perp$ in each slot is positive and has expectation zero, so the state lives in its kernel $\operatorname{Sym}^N V$.
- **Raw coefficient and all-field estimate.** Resolving the contracted $N-k$ slots by condensates gives the true $k$-marginal on integration. Inserting the projector onto zero or one perpendicular slot inserts the coherent resolution on $N-1$ slots $k$ times and subtracts $k-1$ resolutions on $N$ slots. This gives the stated $m$. The integrated projected state divided by its trace $m$ dominates $m\Gamma^{(k)}$ by completing the positive square and dominates the average of normalized projected rays divided by $1+(k-1)\theta_N$. The common upper matrix after rescaling gives the first term of the half trace-norm bound. The probability of two failed slots is bounded by the sum over pairs, giving $\sqrt{\binom{k}{2}}\theta_N$ for the remaining half trace norm. For $u=(r-1)k/N$, the cap suffices if $(1+1/\sqrt2)u\ge1$. Otherwise the dimension product gives $m\ge1-u^2\ge(1+u)^{-1}$ and the remaining coefficients are bounded by $u$ and $u/\sqrt2$. Equal means remove every auxiliary field from the energy difference, and centering the interaction at its spectral midpoint gives half the spread. The rounding hypotheses apply to any ground state on $\operatorname{Sym}^N V$, including one with a smaller one-body support.
- **Two-particle comparison and compression.** A scalar field shift centers the adjusted interaction, while the doubly perpendicular projection kills any one-body field. The cited proof of `bo-twobody` Statement 2 gives the lower energy estimate at every field, including $W_*$. For $a=\sqrt{r-1}>0$ and $n=N-1$, the comparison hypothesis gives $1\le a\le2n$, $N+a^2\le4an$ and $a/(2n)\le1$. The defining maximum for $\xi_{N,2}$ is at least $\theta_N$, so $\xi_{N,2}\ge\min\{1,2\theta_N\}$ and the comparison follows. At $r=1$ the coefficients vanish. Compressing a minimizing field commutes with lifting the one-body term and can only narrow the spectral interval. If $J$ is the isometric inclusion of $z^\perp\cap V$ into $z^\perp\cap V'$, the labelled matrix becomes $J^\dagger B\overline J$, whose nuclear norm is at most that of $B$. The same argument applies before taking the maximum over $z$.
- **Edges and sharp example.** The dimension product has linear term $-k(r-1)/N$, canceled in $m$. It gives the stated limit at fixed $k,r$, and at $r=k=2$, $1/m-1=2/((N-1)(N+2))\le\theta_N$ for $N\ge3$. At $k=N\ge3$, $m=r/D_N\le2/(N+1)$ for $r\ge2$. At $k=1$, the dimension ratio cancels the prefactor in $m$ exactly. The spectrum of the pair average of $Z\otimes Z$ is $((N-2j)^2-N)/(N(N-1))$, and the central occupation or the equal mixture of the two central occupations has density $I/2$. Opposite equatorial rays give roof zero. An equatorial ray also gives $t=1$, which forces the optimized spread to be at least two by the rightmost inequality in (fdfield-two), and $W=0$ gives spread two.
- **Corollary (i) and (ii).** Integrating the uniform discrepancy bounds the difference of the roofs in both directions. The uniform density in `fd-fock` concerns the union over degrees, exactly as the new quantifiers state. For (ii), applying the moment resolution on $N$ and $N+1$ slots normalizes the kernel and gives its stated mean square distance. Clipping a modulus at $\operatorname{osc}f$ preserves the modulus property and reduces the supremum of its means. Markov's inequality at any fixed distance proves convergence even for a discontinuous modulus, and Cauchy–Schwarz gives the Lipschitz bound. Rank one is exact. A linear cost with field $\pm(I_V-r\rho)$ gives the two signs via the Husimi mean $(N\rho+I_V)/(N+r)$, and at $I_V/r$ this mean is already exact, giving the lower bound on $L_N^T$.
- **Corollary (iii).** The series remainder from `sh-series` is bounded using Schmidt rank at most $s$, and the operator norm bound also follows by bounding each product of $j$ swap differences by $2^j$. The stated induction and the chosen integer $L$ give the constants after converting bits to natural logarithms. A product and an entangled ray supply the hypotheses of its nonpolynomiality statement. The amplitude gradient bound in `al-simplex`, phase alignment, and the range $[0,\log_2s]$ give the averaged entropy estimate. For the Schur explanation, the simultaneous permutations of the pairs fix a condensate. Only matching local types have an invariant tensor, and that invariant line is spanned by the normalized sum over the two permutation factors. Discarding the other two factors leaves exactly $\log_2 f^\lambda$ bits. `bo-rate` Statement 1 gives the claimed coefficient with $q=d_A\operatorname{rank}(\operatorname{Tr}_A\rho)$ and the strictly positive lower coefficient at every fixed entangled $\rho$.
- **Circle.** The phase of occupation $j$ is $e^{-i(j-N/2)\theta}$, hence rescaling yields the $(j,l)$ entry $c_{l-j}$. The finite circle moment theorem gives the converse, and the density constraint includes the zero $Y$ component. A pure marginal forces the condensate. The Poisson law with parameter $n_z+i n_x$ preserves each harmonic cost and projected mean, and a chord of constant $a n_z+b n_x$ does the same for the specified square. For $I-Y\otimes Y$ the equal mixture of circular condensates attains the positive operator's zero lower bound. For the harmonic $\cos k\theta$, the negative cat eigenstate has density $I/2$ and the equally spaced circle minima give roof $-1$. The square gap at interior targets follows from the variance formula and the bounded occupation width in `rb-bosons` Statement 6. The tuned interaction minus the lifted field $2zZ-z^2I$ is the outer product of $(1-z)\ket{00}-(1+z)\ket{11}$ and a real chord ensemble attains equality. At the centre the occupation change of basis gives $(1-u^2)^{N/2}$ at even $N$ and the equal mixture from $(1-u^2)^{(N-1)/2}(1\pm u)$ at odd $N$. The Schur count in `rb-formation` sums $N-2j+1$ over $0\le j\le\lfloor N/2\rfloor$, giving the displayed $D$.
- **Priority and the witness.** Tóth–Moroder–Gühne Eq. (10) retains the prescribed one-site marginal and uses symmetric fully separable states. Van Cleemput–Gühne–Rico Eq. (17) and Result 1 concern polynomial reduced-spectrum objectives and impose PPT. Tóth–Pitrik (S74)–(S77) give the stated variance comparison. In Benavides-Riveros et al. (B10) the balanced even occupation gives $N^2/2-N$, which becomes $-1/(N-1)$ under the pair normalization $2/[N(N-1)]$ and offset $-1$. Chiribella Theorem 3 uses the condensate measurement followed by copying its outcome. Cotar–Friesecke–Pass Theorems 1.2 and 2.6 give the classical pair-cost convergence at fixed marginal. Jeronimo–Wu–Xu Proposition 3.5 gives the unconstrained two-body constant and their Eq. (4.1) is in half trace norm. `rf-duality` Statement 3(d) bounds the spread of $W_*$ after a scalar shift by $\operatorname{osc}f/\lambda_{\min}$, so subadditivity of spread gives exactly the new upper estimate. Navascués–Owari–Plenio Eq. (7) preserves the unextended party's marginal. Berta–Borderi–Fawzi–Scholz Theorem 2.3 imposes constraints separately on each term.
- **PPT sources.** In *No Particle Left Behind*, v2, Theorem 4 and its one-gas specialization take a single balanced partial transpose and give a single law for every retained $k$. Taking $k=1$ gives exact equality. With this fixed mean the trace-norm estimate in (2.7) can be tested after subtracting both a one-body field and the spectral midpoint, giving the stated factor $C_r/2$. The set of restricted states contains all condensate mixtures. In *The Power of PPT in Quantum de Finetti Theorems*, Corollary 3 takes PPT across every bipartition and minimizes over one-site density powers with free mean. Its worst-case value is zero for $r=2$ and $\Theta(N^{-4})$ for each fixed $r\ge3$. The qualification of the priority claim to unrestricted bosonic states is appropriate.
- **Dependency status.** The `dag.md` rows for all named node dependencies are accepted. The sharper last-particle statement and its remark are carried by the `bo-lastparticle` row. The `fd-field` theorem delivers the DAG's three requested claims.
- **Independent numerical check.** Ran `bin/light -- .venv/bin/python -B scratch/second-reader/fd-field-r3/check.py`. The script imports no project code. It verified 341,439 exact scalar comparisons for the two-body threshold, checked 24 complex compressions and checked both checkerboard patterns for $2\le N\le13$. Contraction and two qubit quadratures gave a one-body half trace-norm error below $7\times10^{-16}$ and largest measured ratio to $\xi_{N,k}$ about $0.84214$. Direct occupation operators gave $-1/11$ and $-12/11$ for the square and cubic at $m=0,N=12$. The cubic minimum is feasible at the centre by averaging over the cost's threefold rotation and conjugation. Independent quadrature checked 12 weighted overlap moments and five linear-cost Toeplitz evaluations.
- **Supplied numerical check.** Re-ran the supplied test with its two output paths redirected into this scratch directory. All assertions passed. The reported counts were 55 inaccurate out of 84 programmes, the largest level objective discrepancy was $2.05\times10^{-8}$, and the largest real-condensate objective difference from the circle roof calculation was $9.98\times10^{-8}$. These agree with the stored run and the text's rounded claims.
