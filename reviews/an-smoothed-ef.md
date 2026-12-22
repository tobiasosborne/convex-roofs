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
