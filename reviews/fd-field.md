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
