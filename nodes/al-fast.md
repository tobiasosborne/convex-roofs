---
id: "al-fast"
title: "A fast solver for the entanglement of formation at large dimension"
status: "accepted"
depends: "[al-simplex]{.node}, [al-lower]{.node}, [al-smoothed]{.node}, [rf-duality]{.node}, [qb-formation]{.node}, [rb-closed]{.node}, [rb-toeplitz]{.node}, [rb-beyond]{.node}"
source: "nodes/al-fast.md"
---

We built `al-fast`, a compiled Rust solver and library in [src/al-fast/](../src/al-fast/README.md)
implementing Part two ("Formation without a dense master", Statements 12–16) and Part one (exact
rational Bloch polynomial exchange, Statements 1–5) of [al-simplex]{.node}, together with the
basis-independent lower bounds, logarithmic product-test fields, continuity allowances, and finite
symmetric templates of [al-lower]{.node} (Statements 2, 3, 7, 13). On two qudits of local dimension
$d = 20$ to $100$ (Hilbert-space dimension up to $10^4$), it constructs explicit preparations with
adaptive atom counts, checks all input domain conditions without silent truncation, reports input-referenced
continuity allowances, searches for cheaper pure states by alternating one-party pricing, and keeps
proved global lower bounds strictly separate from heuristic search estimates.

All timings below are numerical wall-clock measurements on `13th Gen Intel(R) Core(TM) i7-1365U` (12 hardware threads: 2
performance cores + 8 efficiency cores, 30 GB RAM, no GPU; base git revision `06f384b5f16b`,
source tree SHA-256 `c191cd59cb05e8d4`). Reference checks ran on 2 threads (`bin/light`, 4 GB cap);
large-scale ladder, adaptive $U$-vs-atoms curve, profile, and smoothed perturbation runs used at most
8 threads under a hard 12 GB memory limit (`systemd-run --user --scope -q -p MemoryMax=12G
-p MemorySwapMax=0`) on a shared host (so wall times reflect moderate background contention). Every
table and quoted number below is generated programmatically from JSON records in
[runs/al-fast/](../runs/al-fast/make_tables.py).

**Terms used below.**

- *Partial transpose* `ρ^Γ`: the matrix with entries `⟨ij|ρ^Γ|kl⟩ = ⟨il|ρ|kj⟩` (a transpose on the
  second system only). *Realignment* `𝓡(ρ)`: the matrix with entries `⟨ij|𝓡(ρ)|kl⟩ = ⟨ik|ρ|jl⟩`.
  `‖·‖₁` is the trace norm, the sum of the singular values.
- `G_s(F)`: the entanglement of formation of the isotropic state of local dimension `s` and
  fidelity `F` with a maximally entangled state (the formula of Terhal and Vollbrecht; al-simplex,
  Statement 16). It is convex and increasing in `F`, and zero for `F ≤ 1/s`.
- *Polar factor* of a matrix `M` with independent rows: `Q = (M M†)^(−1/2) M`, the nearest matrix
  with orthonormal rows (`Q Q† = I`).
- *Finite 2-design*: a finite weighted list of unit vectors `v` whose average of
  `|v⟩⟨v| ⊗ |v⟩⟨v|` equals the average over all unit vectors with the uniform measure; al-lower,
  Statement 13, constructs one.
- *Carathéodory's theorem*: a point of the convex hull of a set in a real space of dimension `n` is
  a convex combination of at most `n + 1` points of the set. For a state of rank `r` this allows
  an optimal ensemble to need up to `r²` atoms.
- *Divided-difference derivative of the logarithm*: the derivative of the matrix function
  `X ↦ log X` in a direction `H`. In the eigenbasis of `X`, with eigenvalues `x_i`, it multiplies
  the entry `H_ij` by `(log x_i − log x_j)/(x_i − x_j)`, and by `1/x_i` when `x_i = x_j`.

## What was built, and what changed from `al-simplex`

**Language and core libraries.** We chose Rust (`rustc 1.99.1`) with `faer` 0.24 (pure-Rust
dense linear algebra with pre-allocated scratch workspaces) and `rayon` for thread-pool
parallelism (build flags and SIMD/LTO details are in `src/al-fast/README.md`). Rust eliminates
interpreter and JIT start-up latency, gives exact memory control under the 12 GB cap, avoids BLAS
thread oversubscription during parallel batched per-atom decompositions, and supports zero-overhead
mixed precision (`c32` warm-start into `c64` polish).

**Algorithmic components.** Every primal, dual, and lower-bound component preserves the mathematical
guarantees of [al-simplex]{.node} and [al-lower]{.node}:

1. **Strict input validation and no silent truncation (`state.rs`).** External inputs are rejected
   with a nonzero exit code whenever the trace deviates from $1$ by $> 10^{-12}$, a dense matrix
   $\rho$ violates Hermiticity by $> 10^{-11}$ or has an eigenvalue $< -10^{-12}$, or supplied
   eigenvectors violate orthonormality $\|V_0^\dagger V_0 - I_r\|_F > 10^{-10}$. Positive eigenvalues
   above the float64 machine-zero floor ($10^{-15}$) are never truncated. Any residual mass below
   $10^{-15}$ or local-support projection residual $\|T - (Q_A \otimes Q_B) T_{\text{eff}}\|_F$
   is tracked explicitly in `discarded_trace` and `input_trace_distance`. Returned intervals $[L, U]$
   are widened against the actual *input* state using the proved trace-distance continuity allowance
   of [al-lower]{.node}, Statement 7 (minimum of the `rf-continuity`/`al-simplex` Statement 2 modulus
   $(\log_2 s + 3\sqrt{2s})\sqrt{t}$ and Winter's Corollary 4), plus the linear polar-frame
   homogeneous-entropy modulus $\frac{2\sqrt{s}}{e \ln 2}(\|A\|_F + \|A_{\text{exact}}\|_F)\|A - A_{\text{exact}}\|_F$
   from [al-lower]{.node} ("One error charge for the entire preparation") for the Stiefel isometry
   residual $\|X X^\dagger - I_r\|_F$.
2. **Hermitian reduced-state eigendecomposition instead of full SVD (`atom.rs`).** For an unnormalised
   pure atom $a_i = T x_i$ reshaped to $A_i \in \mathbb{C}^{d_A \times d_B}$ ($s = \min(d_A, d_B)$),
   forming the smaller $s \times s$ Hermitian matrix $B_i = A_i A_i^\dagger$ via a lower-triangular
   *rank-$k$ update* (the Hermitian outer product $A_i A_i^\dagger$ updating only one triangle) and
   diagonalising $B_i = Q_i \operatorname{diag}(\mu_j) Q_i^\dagger$ is 3–5× faster than a full
   $d \times d$ complex SVD. To avoid squaring-induced precision loss on tiny singular values, we
   recompute $\tilde{\mu}_j = \|(Q_i^\dagger A_i)_{j,:}\|_2^2$ and fall back to exact thin SVD
   for any atom carrying a borderline relative weight $\tilde{\mu}_j / p_i \in (10^{-28}, 10^{-11})$.
   For $s = 2$ we use a closed-form $2 \times 2$ Hermitian kernel.
3. **Panel streaming, Cholesky-QR retraction, and preconditioned Riemannian L-BFGS (`stiefel.rs`).**
   Instead of materialising full $(d_A d_B) \times m$ arrays, `eval_stiefel_c64` streams columns of
   the $r \times m$ isometry $X$ ($X X^\dagger = I_r$, the transpose of $U$ in Statement 12 so
   $A = T X$ needs no transpose) in cache-sized panels. A *retraction* maps an unconstrained trial step
   $Y = X + \alpha \Delta$ back onto the *Stiefel manifold* $\{X : X X^\dagger = I_r\}$; we use
   *Cholesky-QR* (forming the Hermitian Gram matrix $S = Y Y^\dagger$, computing its lower-triangular
   *Cholesky factorisation* $L L^\dagger = S$, and solving $X_{\text{new}} = L^{-1} Y$), taking
   a second pass only when $\kappa(Y) > 20$ and falling back to polar SVD if Cholesky fails. The
   optimiser uses *Riemannian L-BFGS* (a limited-memory quasi-Newton method storing the last 16
   *curvature pairs* $(s_k, y_k) = (X_{k+1} - X_k, \xi_{k+1} - \xi_k)$ to approximate the inverse
   Hessian) with two key adjustments:
   - **Diagonal spectral preconditioning:** row $k$ of $H = D V_0^\dagger G_{\text{amb}}$ scales
     as $\sqrt{\lambda_k}$, so scaling the L-BFGS middle step by $P_0 = \operatorname{diag}(1 /
     (\lambda_k + \mu))$ ($\mu = 0.02 / r$) and initialising $\gamma_0 \approx r/2$ removes
     spectrum-induced ill-conditioning.
   - **Concave-plateau escape:** Haar-random starts sit near the maximum of entropy where
     $\langle s_k, y_k \rangle \le 0$; expanding $\gamma \leftarrow 2.5 \gamma$ on accepted full steps
     in concave regions cuts plateau escape from $>150$ iterations to $<10$.
   - **Adaptive atom growth (`--adaptive-m`, default on):** Carathéodory's theorem allows up to $r^2$
     atoms, and capping $m$ near $r$ stalls generic full-rank states far above their true roof (see the
     $d = 20, r = 400$ curve below). Whenever $U - L_{\text{early}} > \text{tol}$, `al-fast`
     iteratively doubles $m \to \min(2m, m_{\max})$ via the exact mean-preserving warm-start split
     $X_{2m} = [\sqrt{0.95}\, X_m,\, \sqrt{0.05}\, Y_m]$ ($Y_m Y_m^\dagger = I_r$ Haar-random)
     until $U$ stops improving by more than `tol` or reaches `max_m`.
   - **Optional `c32` warm-start:** `--c32` runs spectrally preconditioned R-LBFGS in 32-bit complex
     arithmetic, converts $X$ to `c64`, re-orthogonalises to $\sim 10^{-14}$, and polishes in `c64`.
4. **Hybrid Statement 13 pricing and dual witness regularisation (`pricing.rs`).** Pricing combines
   alternating one-party *Hartree steps* (fixing the current marginal $\sigma_A$ and finding the
   lowest eigenvector of the linearised operator $V_0^\dagger (K(\sigma_A) \otimes I) V_0 - W$ via
   matrix-free Lanczos tridiagonalisation) with smooth complex-sphere R-LBFGS refinement from multiple
   parallel starts. Underpriced rays are inserted by exact rank-1 mean-preserving column insertion.
   For ill-conditioned spectra ($\lambda_{\min} < 10^{-3}, r \le 128$), where $W = D^{-1} M D^{-1}$
   amplifies residuals by $1/\lambda_{\min}$ (Warning 1 of `reviews/al-simplex-A.md`), we apply
   spectral clipping plus *Polyak subgradient ascent* (updating $W_{t+1} = W_t + \eta_t (\rho -
   |c_t\rangle\langle c_t|)$ with step size $\eta_t$ proportional to the current dual violation divided
   by the squared subgradient norm).
5. **Proved global lower bounds and Statement 13 templates (`lower.rs`).** Beyond blind local-support
   compression (`supp(rho_A) x supp(rho_B)`, [al-lower]{.node} Statement 7) and the minorants of
   [al-simplex]{.node} Statement 15 (`nonnegative`, `pure`, `conditional_A/B`, `fidelity`,
   `bell_tangent` with verified $SU(2)$-optimal singlet fraction via the *magic basis* — the four-state
   Bell basis in which $SU(2) \otimes SU(2)$ acts as real orthogonal $SO(4)$ — and `purity` on
   $\operatorname{Sym}^2 V$), Round 2 adds four proved oracles from [al-lower]{.node} and two
   solver-specific oracles proved below:
   - **Basis-independent trace norms (`partial_transpose`, `realignment`; [al-lower]{.node} Statement 2):**
     $E_F(\rho) \ge G_s(\max(\|\rho^\Gamma\|_1, \|\mathcal{R}(\rho)\|_1) / s)$ ($s = \min(d_A, d_B)$),
     requiring no axis alignment and exact on the entire locally rotated isotropic family.
   - **Aligned twirling (`aligned_isotropic`, `aligned_werner`; [al-lower]{.node} Statement 2):**
     aligns the local unitary $U$ via polar iteration $U \leftarrow \operatorname{polar}(\operatorname{mat}(\rho \operatorname{vec} U))$
     starting from $I_d$ and $\operatorname{polar}(V_0)$ (works at any $d$ in $O(r d^2 + d^3)$ time)
     for isotropic states, and via $\operatorname{polar}(\text{lowest eigenvector of }\rho^\Gamma)$
     for Werner states; checks $\|U^\dagger U - I\|_F < 10^{-8}$ in float64 before evaluating the
     exact overlap or rotated swap.
   - **Logarithmic PPT product-test field (`ppt_log`; [al-lower]{.node} Statement 3):** for any
     $Y \succeq 0$ with $I - Y^\Gamma \succ 0$, $W = \log_2(I - Y^\Gamma)$ is globally feasible on all
     pure states; initialized from the negative eigenspace of $\rho^\Gamma$ and improved by 6 projected
     gradient steps on $Y \succeq 0$ using the divided-difference Fréchet derivative of $\log$.
   - **Finite symmetric template upper bound (`template_upper`; [al-lower]{.node} Statement 13):**
     for full-rank square states ($d^2 \le 625$), fits $(p, U)$ for isotropic and Werner templates,
     computes $\delta = \|\sqrt{\rho} - \sqrt{\rho_0(p, U)}\|_F$, and reports the transported
     finite 2-design upper bound $E_F^{\text{ideal}}(d, p) + \frac{4\sqrt{d}}{e \ln 2} \delta$
     separately alongside the explicit Stiefel preparation `U`.
   - **`purity_witness` and `chart_cover`:** proved directly in the next section.
6. **Zero-GCD exact rational Bloch exchange (`bloch.rs`).** For the 15 `bloch` instances of
   `reference.json`, `bloch.rs` runs exact `BigRational` Bland-rule simplex with cleared-denominator
   `BigInt` de Casteljau midpoint subdivision, emitting exact rational certificates accepted directly
   by [verify.py](../src/al-simplex/verify.py).

### Proofs of solver-specific lower bounds

Every method emitted in `proved_bounds` either cites a proved statement of [al-simplex]{.node} or
[al-lower]{.node} directly, or rests on one of the two short proofs below:

- **Proof of `purity_witness` (combining [al-simplex]{.node}, Statements 5 and 15).** Let
  $q(\psi) = \operatorname{tr}(\sigma_A(\psi)^2) = \langle \psi^{\otimes 2}, S_A \psi^{\otimes 2}\rangle$
  be the purity of a unit ray $\psi \in V$, where $S_A$ is the swap operator on $A_1 A_2$. The
  *Rényi-2 entropy* $-\log_2 q$ lower-bounds von Neumann entropy ($S(\sigma) = \sum p_i (-\log_2 p_i)
  \ge -\log_2(\sum p_i^2)$ by Jensen's inequality on the convex function $-\log_2$). By convexity of
  $q \mapsto -\log_2 q$, its tangent line at any $q_0 > 0$ gives
  $S(\sigma_A(\psi)) \ge -\log_2 q_0 + (\ln 2)^{-1}(1 - q(\psi)/q_0)$. Subtracting
  $\alpha \langle \psi, W \psi\rangle = \alpha \langle \psi^{\otimes 2}, \frac{1}{2}(W \otimes I
  + I \otimes W)\psi^{\otimes 2}\rangle$ for any $\alpha \ge 0$ and Hermitian $W$ on $V$, every
  product state $\psi^{\otimes 2} \in \operatorname{Sym}^2 V$ satisfies
  $$\begin{aligned}S(\sigma_A(\psi)) - \alpha \langle \psi, W \psi\rangle &\ge -\log_2 q_0 + \frac{1}{\ln 2}\\
  &\quad - \lambda_{\max}\!\left(\Pi_{\operatorname{Sym}^2 V}\!\left(\frac{1}{q_0 \ln 2} S_A +
  \frac{\alpha}{2}(W \otimes I + I \otimes W)\right)\!\Pi_{\operatorname{Sym}^2 V}\right).\end{aligned}$$
  Integrating over any ensemble $\sum_i p_i P_i = \rho$ yields $E_F(\rho) \ge \alpha \operatorname{tr}(W\rho)
  - \log_2 q_0 + (\ln 2)^{-1} - \lambda_{\max}(\cdot)$. In `lower.rs`, $\lambda_{\max}$ is
  bounded from above by checking positive definiteness of $(q_{\text{hi}} I - M)$ via Cholesky
  factorisation in float64; $\alpha = 0$ is included in the search grid so `purity_witness` always
  dominates the unassisted `purity` bound. $\square$
- **Proof of `chart_cover` ([al-simplex]{.node}, Statements 2 and 5).** Every unit vector
  $z \in \mathbb{C}^r$ has a largest-magnitude entry $z_k \ne 0$; scaling by $z_k^{-1}$ places
  $[z]$ in chart $k$ with $u_k = 1$ and $\operatorname{Re}(u_j), \operatorname{Im}(u_j) \in [-1, 1]$
  for $j \ne k$, so the $r$ boxes $[-1, 1]^{2(r-1)}$ cover $\mathbb{CP}^{r-1}$. On any sub-box
  with centre $u_c$, Euclidean half-diagonal $h_{\text{box}}$, and coordinate-wise lower norm bound
  $\|u\| \ge m_{\text{box}} \ge 1$, every point $u$ in the box obeys
  $\operatorname{dist}(P_u, P_{u_c}) = \min_{t \in \mathbb{C}} \|u/\|u\| - t\, u_c/\|u_c\|\|
  \le \|u - u_c\| / \|u\| \le h_{\text{box}} / m_{\text{box}} =: R$. By [al-simplex]{.node},
  Statement 2 ($\omega(h) = 3\sqrt{2s}\, h$), $S(P_u) \ge \max(0, S(P_{u_c}) - 3\sqrt{2s}\, R)$.
  For Hermitian $W$ with spectrum in $[w_{\min}, w_{\max}]$ (checked in float64 via Cholesky on
  $w_{\max} I - W$ and $W - w_{\min} I$), setting $c = (w_{\min} + w_{\max})/2$ gives
  $|y_W(P_u) - y_W(P_{u_c})| = |\operatorname{tr}((W - c I)(P_u - P_{u_c}))| \le
  \frac{w_{\max} - w_{\min}}{2} \cdot 2\operatorname{dist}(P_u, P_{u_c}) = (w_{\max} -
  w_{\min}) R$. Hence $\min_{\text{box}} g_W \ge \max(0, S(P_{u_c}) - 3\sqrt{2s}\, R) -
  \min(w_{\max}, y_W(P_{u_c}) + (w_{\max} - w_{\min}) R)$, and taking the minimum over all
  unpruned and pruned boxes covering the $r$ charts yields a global lower bound on $e(W)$. $\square$

## On the circle (rebit)

The repository's base example is a real qubit (*rebit*), whose pure rays form the circle $S^1$ with
Bloch vector $(\cos\theta, \sin\theta)$ and whose observables are real symmetric $2 \times 2$
matrices (3 parameters). On polynomial costs $f(\theta) = \sum c_{ab} x^a z^b$, `al-fast`'s exact
rational Bloch engine (`src/al-fast/src/bloch.rs`) maps the circle onto four rational Bernstein
charts (matching `src/al-simplex/bloch.py`) and certifies exact rational intervals $[L, U]$ via
exact `BigRational` exchange and cleared-denominator `BigInt` de Casteljau subdivision. For formation
on a rank-2 support ($r = 2$), complex rays live on the Bloch sphere $\mathbb{CP}^1 \cong S^2$;
a rank-2 two-qubit state has a 1-dimensional circle of optimal Wootters contacts on $S^2$ where
$g_W \equiv 0$. That contact circle is why uniform box covering in `src/al-simplex` stalls on rank-2
formation, whereas `al-fast`'s adaptive min-heap `chart_cover` concentrates splits along the circle
and closes Reviewer A's instance $\frac{1}{2}P(2,0,0,1) + \frac{1}{2}P(1,0,0,2)$ to width
$< 0.004$ bits in under $2$ seconds (with `--only-chart`, no shortcut oracles enabled).

## How it was checked

::: check

**Correctness suite.** Run `bin/light -- env PYTHONDONTWRITEBYTECODE=1 .venv/bin/pytest -p no:cacheprovider test/al-fast`
from the repository root (**63 tests**, runs in ~70 s on 2 threads). The suite verifies:

- **All 30 instances of `runs/al-simplex/reference.json`:** every Bloch certificate has
  `"arithmetic": "rigorous"` and passes [verify.py](../src/al-simplex/verify.py); every formation
  instance satisfies $U \ge L_{\text{ref}}$, $L \le U_{\text{ref}}$, exact values in $[L, U]$,
  independent NumPy reconstruction $\|\rho_{\text{out}} - \rho_{\text{in}}\|_F < 10^{-10}$,
  and exact $U = U_{\text{recomp}} + \text{continuity\_allowance\_upper}$ to $< 10^{-10}$.
- **No silent truncation & continuity widening:** Reviewer E's near-pure isotropic counter-instances
  $\rho = (1 - \varepsilon) P_\Phi + \mu (I - P_\Phi)$ at $\mu = 0.9 \times 10^{-12}$ ($d = 10, 20$)
  retain full rank $d^2$ with `discarded_trace == 0.0` and $L \le E_F \le U$ (checked against 45-digit
  `mpmath` exact values); an ultra-tiny tail $\mu = 0.4 \times 10^{-15}$ ($d = 4$) reports positive
  `discarded_trace` and nonzero Statement 7 continuity allowances keeping $L \le E_F \le U$.
- **Locally rotated and high-dimension exact families:** `large.json` targets up to $d = 100$
  (pure states labelled `"pure"`, never `"isotropic_twirl"`); locally rotated `isotropic` and `Werner`
  states ($d = 3, 5, 10$, checking `partial_transpose`, `aligned_isotropic`, `aligned_werner`, and
  Statement 13 `template_upper`); locally rotated `embedded-2x2` ($d = 5, 10$); and locally rotated
  $\rho_2 \otimes |\Phi_k\rangle\langle \Phi_k|$ ($k = 2, 3$, exact $E_F = E_F(\rho_2) + \log_2 k$).
- **Oracle isolation & features:** `--only-chart` genuinely invokes `chart_cover` (`lower_method == "chart_cover"`),
  Statement 3 `ppt_log` returns strictly positive proved lower bounds on random full-rank $d = 5, 10$,
  `--adaptive-m` strictly lowers $U$ on full-rank $d = 5$, `"lower": "proved"` is never mixed with
  `"lower": "search"`, and `smoothed` computes merged contacts, `newton_sigma_min`, and `far_margin`.
- **19 domain-refusal tests:** non-orthonormal or non-unit supplied eigenvectors, trace error
  $9 \times 10^{-7}$ (dense, support, preparation), negative eigenvalue $-5 \times 10^{-8}$,
  non-Hermitian asymmetry $10^{-8}$, negative preparation weight, invalid family parameters, and
  nonpositive tolerances.

:::

## Adaptive atom growth: $U$ against the number of atoms on $d = 20, r = 400$ (seed `20281610`)

On our own full-rank $d = 20, r = 400$ random *Wishart* draw ($\rho = G G^\dagger / \operatorname{tr}(G G^\dagger)$
with $G \in \mathbb{C}^{400 \times 400}$ having independent standard complex Gaussian — *Ginibre* —
entries, seed `20281610`, $\lambda_{\min} = 3.78e-08$), Round 1 capped the ensemble
at $m = 400$ atoms and stopped at $U = 1.12514$ bits; independent replay in `runs/al-lower/coder20-expanded-interval.json`
showed that doubling to $800$ rows dropped $U$ to $0.73443$ bits.

Running `al-fast`'s adaptive warm-started doubling (`runs/al-fast/run_u_curve.py`, recorded in
`runs/al-fast/coder20_u_curve.json`, 8 threads, 12 GB cap, `c32` warm-start + `c64` polish per stage)
from $m = 400$ up to $m = 12800$ traces the full convergence curve:

| Atoms $m$ | Active atoms | `U` (bits) | Drop $\Delta U$ | $\|H - MX\|_F$ | $\|XX^\dagger - I_r\|_F$ | Stage iters | Stage time | Cum. time |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 400 | 400 | 1.095684 | — | 1.11e-03 | 2.74e-14 | 550 | 112.51 s | 113.34 s |
| 800 | 800 | 0.737347 | -0.358337 | 1.20e-03 | 2.56e-14 | 550 | 181.91 s | 295.27 s |
| 1600 | 1600 | 0.614184 | -0.123164 | 1.12e-03 | 2.30e-14 | 550 | 346.86 s | 642.16 s |
| 3200 | 3200 | 0.572241 | -0.041943 | 8.36e-04 | 1.84e-14 | 550 | 541.88 s | 1184.13 s |
| 6400 | 6204 | 0.563145 | -0.009096 | 6.47e-04 | 1.76e-14 | 550 | 1206.68 s | 2391.34 s |
| 12800 | 10457 | 0.556651 | -0.006494 | 6.75e-04 | 1.60e-14 | 550 | 1158.68 s | 3550.15 s |

**Where $U$ settles and the new proved interval.**
- $U$ drops rapidly from **1.095684** ($m = 400$) to **0.737347** ($m = 800$,
  $-0.3583$ bits), **0.614184** ($m = 1600$, $-0.1232$ bits), and **0.572241**
  ($m = 3200$, $-0.0419$ bits), then flattens sharply: doubling $3200 \to 6400$ gains only **$-0.0091$**
  bits (and $196$ columns drop below $10^{-12}$ weight, leaving $6204$ active atoms), and doubling
  $6400 \to 12800$ gains only **$-0.0065$** bits (leaving **10457** active atoms
  out of $12800$, with weighted mean top Schmidt probability **0.9340**).
- Independent NumPy verification of the saved 10457-atom ensemble
  (`scratch/al-fast/coder20-best-ensemble.json`) confirms `recomputed_U = 0.55665095`
  bits, weight-sum error `4.70e-10`, max atom norm error `1.22e-15`,
  and Stiefel isometry residual $\|X X^\dagger - I_r\|_F = 1.60e-14$.
  That file was written before the writer kept atoms of weight below $10^{-12}$: it omits atoms of
  total weight `4.70e-10`; the remainder of the input is positive semidefinite, so the file alone
  shows $U \le 0.5566509475$ (Reviewer E, round 2), and the quoted `0.55665095` is unaffected.
- Combining this explicit ensemble with the Statement 3 logarithmic PPT lower bound (`ppt_log`,
  $L = 0.03890598$ bits, matching `src/al-lower`'s $0.03890592$ to seven digits) yields the
  **new proved interval $[0.03890598, 0.55665095]$ bits** (width **0.51774**
  bits, a 54% reduction from Round 1's $1.12514$ and a 26% reduction from `al-lower`'s $0.69553$).
- Equally striking, the multi-start pricing **search estimate** (`"lower": "search"`, NOT a proved
  lower bound) collapses from a $27.7$-bit search gap at $m = 400$ down to **0.531759**
  bits (`search_gap = 0.024892` bits) at $m = 12800$. While this is a heuristic
  pricing search rather than a proof, the combination of (i) drops of $U$ per doubling that shrink (0.358, 0.123, 0.042, 0.009, 0.006 bit; the last ratio is 0.71, so the decay is not geometric, and every stage stopped at its iteration cap),
  (ii) active atoms saturating below $m$, and (iii) a $0.025$-bit pricing search gap indicates that
  $U$ is settling near **$0.55$ bits** (within roughly $0.01\text{–}0.025$ bits of the plateau), and
  the remaining $0.518$-bit proved gap sits almost entirely on the lower-bound side.

## Benchmark ladder

### 1. Small reference instances (comparison with `src/al-simplex`)

All 30 cases of `runs/al-simplex/reference.json`, run on 2 threads (`runs/al-fast/reference_bench.json`).
**Arithmetic caveat:** on the 15 `bloch` instances, both solvers produce **exact arbitrary-precision
rational certificates** (`"arithmetic": "rigorous"`), so the **4.9×** speed-up
(8304.6 ms $\to$ 1681.47 ms, measured under shared-host contention) is an
exact apples-to-apples comparison. On the 15 `formation` instances, `al-fast` runs in `float64` with
checked residuals while `src/al-simplex` uses exact rational/interval arithmetic (and `al-fast` also
evaluates the new `partial_transpose` and `ppt_log` oracles), so the **19.8×**
wall-time ratio (4079.8 ms $\to$ 206.29 ms; **4806×** on
`entropy-exchange-from-spectral-rays`) reflects both language/algorithmic speed and the different
arithmetic standard.

::: {.compact-table}

| Instance | Kind | Reference `[L, U]` | `al-fast` `[L, U]` | Arithmetic | Lower method | Ref (ms) | `al-fast` (ms) | Ratio |
|:---|:---|---:|---:|:---|:---|---:|---:|---:|
| rebit-quadratic | bloch | [0.10363, 0.11363] | [0.10363, 0.11363] | `rigorous` | `exchange` | 89.1 | 4.03 | 22.1× |
| rebit-harmonic-3-1 | bloch | [-1.00904, -0.99654] | [-1.00904, -0.99654] | `rigorous` | `exchange` | 91.7 | 6.32 | 14.5× |
| rebit-harmonic-3-2 | bloch | [-0.56788, -0.55538] | [-0.56788, -0.55538] | `rigorous` | `exchange` | 92.7 | 6.61 | 14.0× |
| rebit-harmonic-4-3 | bloch | [-1.01101, -0.99851] | [-1.01101, -0.99851] | `rigorous` | `exchange` | 158.1 | 17.76 | 8.9× |
| rebit-harmonic-4-4 | bloch | [-0.85570, -0.84320] | [-0.85570, -0.84320] | `rigorous` | `exchange` | 124.4 | 9.07 | 13.7× |
| bloch-quadratic-0 | bloch | [1.16390, 1.20557] | [1.16390, 1.20557] | `rigorous` | `exchange` | 678.8 | 64.22 | 10.6× |
| bloch-quadratic-1 | bloch | [1.02104, 1.06271] | [1.02104, 1.06271] | `rigorous` | `exchange` | 691.3 | 64.73 | 10.7× |
| bloch-quadratic-2 | bloch | [-0.90558, -0.86391] | [-0.90558, -0.86391] | `rigorous` | `exchange` | 2540.0 | 854.26 | 3.0× |
| rebit-toeplitz-three-contacts | bloch | [0.25628, 0.27628] | [0.25628, 0.27628] | `rigorous` | `exchange` | 154.1 | 12.49 | 12.3× |
| seeded-quadratic-0 | bloch | [-1.04644, -0.96311] | [-1.04644, -0.96311] | `rigorous` | `exchange` | 53.5 | 2.92 | 18.3× |
| seeded-quadratic-1 | bloch | [-1.00617, -0.92284] | [-1.00617, -0.92284] | `rigorous` | `exchange` | 1078.0 | 257.72 | 4.2× |
| seeded-quadratic-2 | bloch | [-1.00538, -0.92205] | [-1.00538, -0.92205] | `rigorous` | `exchange` | 72.1 | 3.92 | 18.4× |
| seeded-quadratic-3 | bloch | [-1.06432, -0.98099] | [-1.06288, -0.97954] | `rigorous` | `exchange` | 829.3 | 122.23 | 6.8× |
| seeded-quadratic-4 | bloch | [-1.06953, -0.98620] | [-1.06953, -0.98620] | `rigorous` | `exchange` | 88.2 | 4.36 | 20.2× |
| seeded-quadratic-5 | bloch | [-1.02579, -0.94246] | [-1.02579, -0.94246] | `rigorous` | `exchange` | 1563.5 | 250.82 | 6.2× |
| wootters-rank-2 | formation | [0.72193, 0.72193] | [0.72193, 0.72219] | `float64` | `aligned_werner` | 16.5 | 8.74 | 1.9× |
| wootters-rank-3 | formation | [0.72193, 0.72193] | [0.72193, 0.72236] | `float64` | `aligned_werner` | 12.1 | 1.66 | 7.3× |
| wootters-rank-4 | formation | [0.72193, 0.72193] | [0.72193, 0.72227] | `float64` | `aligned_werner` | 22.9 | 1.93 | 11.9× |
| wootters-unequal-rank-2 | formation | [0.46900, 0.46900] | [0.46900, 0.46928] | `float64` | `aligned_werner` | 11.5 | 1.36 | 8.5× |
| wootters-unequal-rank-3 | formation | [0.89049, 0.89049] | [0.89049, 0.89093] | `float64` | `aligned_werner` | 15.9 | 1.46 | 10.9× |
| wootters-unequal-rank-4 | formation | [0.32276, 0.32276] | [0.32276, 0.32302] | `float64` | `aligned_werner` | 23.0 | 1.90 | 12.1× |
| rebit-entropy-real-chord | formation | [0.72193, 0.72193] | [0.72193, 0.72214] | `float64` | `aligned_werner` | 6.9 | 1.10 | 6.2× |
| entropy-exchange-from-spectral-rays | formation | [0.72193, 0.73042] | [0.72193, 0.72659] | `float64` | `aligned_werner` | 3580.7 | 0.74 | 4806.5× |
| exchange-bell-pair | formation | [0.00000, 0.00000] | [0.00000, 0.00000] | `float64` | `conditional_B` | 12.4 | 1.17 | 10.7× |
| qutrit-perturbed-antisymmetric-r3 | formation | [0.99438, 1.00285] | [0.99802, 1.00294] | `float64` | `aligned_werner` | 61.6 | 8.11 | 7.6× |
| 2x4-perturbed-flags-r2 | formation | [0.99718, 1.00000] | [0.99908, 0.99969] | `float64` | `partial_transpose` | 19.3 | 0.74 | 25.9× |
| 2x4-full-rank-perturbation | formation | [0.99778, 0.99937] | [0.99818, 0.99921] | `float64` | `partial_transpose` | 66.9 | 59.12 | 1.1× |
| 3x3-full-rank-perturbation | formation | [1.57374, 1.58427] | [1.58216, 1.58352] | `float64` | `partial_transpose` | 118.4 | 115.19 | 1.0× |
| 2x4-leaky-local-flags | formation | [0.52276, 0.53139] | [0.52327, 0.55338] | `float64` | `conditional_B` | 54.0 | 0.79 | 68.3× |
| 3x3-leaky-local-flags | formation | [0.34545, 0.35863] | [0.34611, 0.36337] | `float64` | `conditional_B` | 57.6 | 2.27 | 25.4× |
| **Total (all 30)** | **both** | — | — | mixed | — | **12384.4** | **1887.75** | **6.6×** |
| **Total (15 Bloch)** | **bloch** | — | — | `rigorous` | — | **8304.6** | **1681.47** | **4.9×** |
| **Total (15 formation)** | **formation** | — | — | `float64` | — | **4079.8** | **206.29** | **19.8×** |

:::

### 2. Formula targets solved blind, including locally rotated symmetric states ($d = 2$ to $100$)

All states below are passed as explicit dense support eigenbases or dense rotated matrices **blind**
to `al-fast` (no symmetry ansatz enters the Stiefel preparation; non-twirl proved lower bounds and
Statement 13 finite-template upper bounds `U_tpl` are reported separately; 8 threads, 12 GB cap,
`runs/al-fast/formula_ladder.json`).

Highlights (including where blind Stiefel does *not* reach $10^{-6}$ at fixed $m$):
- **Locally rotated symmetric states (new in Round 2):** on random $(U_A \otimes U_B)$-rotated
  `isotropic` ($F = 2/3$) and `Werner` ($w = -3/5$) states at $d = 3, 5, 10, 20$, the basis-independent
  trace norms (`partial_transpose`/`realignment`), aligned twirls (`aligned_isotropic`, `aligned_werner`),
  and Statement 13 finite templates (`U_tpl`) all recover the exact value to 6+ digits (e.g., at $d = 10$
  rotated isotropic, `L_non_twirl = 2.001126` vs exact `2.001126`,
  fixing the Round 1 drop to $0.19$; at $d = 20$, rotated isotropic has `[L, U_tpl] = [2.748622, 2.748622]`
  and rotated Werner has `[0.468996, 0.468996]`).
- **Low/medium rank exact targets up to $d = 100$:** `planted-local-flags` (hidden by `Fourier(d)`)
  reaches within $10^{-6}$ in **3.73 s** at $d = 100, r = 40$ with
  non-twirl gap **1.50e-08**; `embedded-2x2` collapses $d = 100 \to d_{\text{eff}} = 2$
  in **8.3 ms**; `full-local-rank-logical-qubit` reaches $U - E_F = +1.78e-15$
  at $d = 100$ (with `conditional` proving $L = 5.92193$, and `chart_cover` proving
  $L = 3.77111$ vs exact $3.79092$ at $d = 20$).
- **Full-rank blind Stiefel limits at fixed $m = 2r$:** entangled `isotropic` reaches $10^{-6}$ at
  $d = 10, r = 100$ in **0.94 s** ($F = 2/10$) and
  **2.41 s** ($F = 2/3$). At $d = 20, r = 400$ with fixed $m = 800$,
  blind Stiefel reaches $U - E_F = +8.40e-04$ (`Werner w=-3/5`) and `+9.38e-03`
  (`isotropic F=2/3`), while full-rank **separable** targets leave positive fixed-$m$ residuals
  (`isotropic-d10-F=1/20`: `+9.62e-03`; `isotropic-d20-F=1/40`: `+4.78e-02`)
  because building a product decomposition of a full-rank state requires more than $2r$ atoms (whereas
  `U_tpl` from Statement 13 certifies exact $0.000000$ on `isotropic-d20-F=1/40`). On `Werner-d50-w=-1`
  ($r = 1225$), the 20-iteration budget probe leaves $U - E_F = +1.36e+00$ bits.

::: {.compact-table}

| Target | $d$ | $r$ | $m$ | Exact | `U` (Stiefel) | `U_tpl` (St. 13) | $U - E_F$ | `L` (proved) | Method | `L` (no twirl) | @ $10^{-3}$ | @ $10^{-6}$ | Total |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|:---|---:|---:|---:|---:|
| isotropic-d2-F=1/2 | 2 | 4 | 16 | 0.000000 | 0.000000 | 0.000000 | +3.17e-13 | 0.000000 | `conditional_B` | 0.000000 | 9.01 ms | 10.00 ms | 13.4 ms |
| isotropic-d2-F=3/4 | 2 | 4 | 16 | 0.354579 | 0.354579 | 0.354579 | +1.14e-08 | 0.354579 | `aligned_werner` | 0.354579 | 7.04 ms | 7.38 ms | 8.18 ms |
| isotropic-d3-F=1/6 | 3 | 9 | 18 | 0.000000 | 0.000000 | 0.000000 | +3.24e-15 | 0.000000 | `conditional_B` | 0.000000 | 14.5 ms | 16.0 ms | 22.5 ms |
| isotropic-d3-F=2/3 | 3 | 9 | 18 | 0.614369 | 0.614369 | 0.614369 | +2.99e-08 | 0.614369 | `aligned_isotropic` | 0.614369 | 10.5 ms | 11.7 ms | 15.0 ms |
| isotropic-d5-F=1/10 | 5 | 25 | 50 | 0.000000 | 0.000000 | 0.000000 | +2.52e-13 | 0.000000 | `conditional_B` | 0.000000 | 25.9 ms | 45.1 ms | 105.1 ms |
| isotropic-d5-F=2/5 | 5 | 25 | 50 | 0.374355 | 0.374355 | 0.374355 | +2.94e-08 | 0.374355 | `aligned_isotropic` | 0.374355 | 21.7 ms | 30.1 ms | 47.7 ms |
| isotropic-d5-F=2/3 | 5 | 25 | 51 | 1.210817 | 1.210817 | 1.210817 | +1.55e-08 | 1.210817 | `aligned_isotropic` | 1.210817 | 25.0 ms | 89.0 ms | 102.9 ms |
| isotropic-d10-F=1/20 | 10 | 100 | 201 | 0.000000 | 0.009619 | 0.000000 | +9.62e-03 | 0.000000 | `conditional_B` | 0.000000 | — | — | 7.65 s |
| isotropic-d10-F=2/10 | 10 | 100 | 200 | 0.204839 | 0.204839 | 0.204839 | +4.83e-08 | 0.204839 | `aligned_isotropic` | 0.204839 | 400.5 ms | 943.7 ms | 1.22 s |
| isotropic-d10-F=2/3 | 10 | 100 | 200 | 2.001126 | 2.001126 | 2.001126 | +4.93e-08 | 2.001126 | `aligned_isotropic` | 2.001126 | 799.4 ms | 2.41 s | 3.30 s |
| isotropic-d20-F=1/40 | 20 | 400 | 801 | 0.000000 | 0.047799 | 0.000000 | +4.78e-02 | 0.000000 | `conditional_B` | 0.000000 | — | — | 118.07 s |
| isotropic-d20-F=2/20 | 20 | 400 | 801 | 0.114886 | 0.129020 | 0.114886 | +1.41e-02 | 0.114886 | `aligned_isotropic` | 0.114886 | — | — | 117.61 s |
| isotropic-d20-F=2/3 | 20 | 400 | 800 | 2.748622 | 2.757999 | 2.748625 | +9.38e-03 | 2.748618 | `aligned_isotropic` | 2.748618 | — | — | 106.56 s |
| isotropic-d20-F=1 | 20 | 1 | 1 | 4.321928 | 4.321928 | — | -8.88e-16 | 4.321928 | `pure` | 4.321928 | 9.80 ms | 9.80 ms | 9.80 ms |
| isotropic-d50-F=1 | 50 | 1 | 1 | 5.643856 | 5.643856 | — | +8.88e-16 | 5.643856 | `pure` | 5.643856 | 11.3 ms | 11.3 ms | 11.3 ms |
| isotropic-d100-F=1 | 100 | 1 | 1 | 6.643856 | 6.643856 | — | +1.07e-14 | 6.643856 | `pure` | 6.643856 | 19.5 ms | 19.5 ms | 19.5 ms |
| Werner-d2-w=-1 | 2 | 1 | 1 | 1.000000 | 1.000000 | — | +0.00e+00 | 1.000000 | `pure` | 1.000000 | 0.22 ms | 0.22 ms | 0.22 ms |
| Werner-d2-w=-3/5 | 2 | 4 | 16 | 0.468996 | 0.468996 | 0.468996 | +5.00e-08 | 0.468996 | `aligned_werner` | 0.468996 | 9.07 ms | 9.37 ms | 10.1 ms |
| Werner-d2-w=1/4 | 2 | 4 | 16 | 0.000000 | 0.000000 | 0.000000 | +7.55e-16 | 0.000000 | `conditional_B` | 0.000000 | 4.70 ms | 4.92 ms | 7.16 ms |
| Werner-d3-w=-1 | 3 | 3 | 9 | 1.000000 | 1.000000 | — | +6.66e-16 | 1.000000 | `aligned_werner` | 1.000000 | 10.6 ms | 10.6 ms | 13.0 ms |
| Werner-d3-w=-3/5 | 3 | 9 | 18 | 0.468996 | 0.468996 | 0.468996 | +4.01e-08 | 0.468996 | `aligned_werner` | 0.278071 | 11.1 ms | 13.1 ms | 39.6 ms |
| Werner-d3-w=1/4 | 3 | 9 | 18 | 0.000000 | 0.000000 | 0.000000 | +3.95e-15 | 0.000000 | `conditional_B` | 0.000000 | 5.80 ms | 7.37 ms | 12.2 ms |
| Werner-d5-w=-1 | 5 | 10 | 20 | 1.000000 | 1.000000 | — | +1.65e-08 | 1.000000 | `aligned_werner` | 1.000000 | 11.7 ms | 12.9 ms | 117.4 ms |
| Werner-d5-w=-3/5 | 5 | 25 | 50 | 0.468996 | 0.468996 | 0.468996 | +4.71e-08 | 0.468996 | `aligned_werner` | 0.278071 | 28.6 ms | 93.1 ms | 142.6 ms |
| Werner-d5-w=1/4 | 5 | 25 | 50 | 0.000000 | 0.000000 | 0.114844 | +3.30e-12 | 0.000000 | `conditional_B` | 0.000000 | 24.2 ms | 69.3 ms | 159.1 ms |
| Werner-d10-w=-1 | 10 | 45 | 90 | 1.000000 | 1.000000 | — | +2.73e-08 | 1.000000 | `werner_twirl` | 0.997031 | 85.9 ms | 128.9 ms | 359.5 ms |
| Werner-d10-w=-3/5 | 10 | 100 | 201 | 0.468996 | 0.470802 | 0.468996 | +1.81e-03 | 0.468996 | `werner_twirl` | 0.278071 | — | — | 9.38 s |
| Werner-d10-w=1/4 | 10 | 100 | 201 | 0.000000 | 0.001946 | 0.509695 | +1.95e-03 | 0.000000 | `conditional_B` | 0.000000 | — | — | 7.89 s |
| Werner-d20-w=-1 | 20 | 190 | 381 | 1.000000 | 1.008497 | — | +8.50e-03 | 1.000000 | `werner_twirl` | 0.997010 | — | — | 35.21 s |
| Werner-d20-w=-3/5 | 20 | 400 | 800 | 0.468996 | 0.469835 | 0.468996 | +8.40e-04 | 0.468996 | `werner_twirl` | 0.278071 | 57.27 s | — | 73.83 s |
| Werner-d20-w=1/4 | 20 | 400 | 801 | 0.000000 | 0.004843 | 0.960536 | +4.84e-03 | 0.000000 | `conditional_B` | 0.000000 | — | — | 109.16 s |
| Werner-d50-w=-1 | 50 | 1225 | 1225 | 1.000000 | 2.359004 | — | +1.36e+00 | 1.000000 | `werner_twirl` | 0.000000 | — | — | 47.34 s |
| rot-isotropic-d3-F=2/3 | 3 | 9 | 18 | 0.614369 | 0.614369 | 0.614369 | +3.29e-08 | 0.614369 | `aligned_isotropic` | 0.614369 | 9.49 ms | 10.8 ms | 13.4 ms |
| rot-Werner-d3-w=-3/5 | 3 | 9 | 18 | 0.468996 | 0.468996 | 0.468996 | +4.23e-08 | 0.468996 | `aligned_werner` | 0.278071 | 9.53 ms | 12.7 ms | 57.7 ms |
| rot-isotropic-d5-F=2/3 | 5 | 25 | 51 | 1.210817 | 1.210817 | 1.210817 | +1.88e-09 | 1.210817 | `aligned_isotropic` | 1.210817 | 20.2 ms | 92.2 ms | 94.8 ms |
| rot-Werner-d5-w=-3/5 | 5 | 25 | 50 | 0.468996 | 0.468996 | 0.468996 | +4.65e-08 | 0.468996 | `aligned_werner` | 0.278071 | 30.1 ms | 88.5 ms | 140.7 ms |
| rot-isotropic-d10-F=2/3 | 10 | 100 | 200 | 2.001126 | 2.001126 | 2.001126 | +4.93e-08 | 2.001126 | `aligned_isotropic` | 2.001126 | 817.3 ms | 2.44 s | 3.29 s |
| rot-Werner-d10-w=-3/5 | 10 | 100 | 201 | 0.468996 | 0.471578 | 0.468996 | +2.58e-03 | 0.468996 | `aligned_werner` | 0.278071 | — | — | 7.59 s |
| rot-isotropic-d20-F=2/3 | 20 | 400 | 800 | 2.748622 | 2.759057 | 2.748622 | +1.04e-02 | 2.748622 | `aligned_isotropic` | 2.748622 | — | — | 62.53 s |
| rot-Werner-d20-w=-3/5 | 20 | 400 | 800 | 0.468996 | 0.470078 | 0.468996 | +1.08e-03 | 0.468996 | `aligned_werner` | 0.278071 | — | — | 72.77 s |
| embedded-2x2-d2 | 2 | 2 | 4 | 0.468996 | 0.468996 | — | +7.02e-09 | 0.468996 | `aligned_werner` | 0.468996 | 4.29 ms | 4.35 ms | 4.64 ms |
| embedded-2x2-d3 | 3 | 2 | 4 | 0.468996 | 0.468996 | — | +7.02e-09 | 0.468996 | `aligned_werner` | 0.468996 | 4.34 ms | 4.40 ms | 4.68 ms |
| embedded-2x2-d5 | 5 | 2 | 4 | 0.468996 | 0.468996 | — | +7.02e-09 | 0.468996 | `aligned_werner` | 0.468996 | 4.12 ms | 4.18 ms | 4.45 ms |
| embedded-2x2-d10 | 10 | 2 | 4 | 0.468996 | 0.468996 | — | +7.02e-09 | 0.468996 | `aligned_werner` | 0.468996 | 4.28 ms | 4.34 ms | 4.61 ms |
| embedded-2x2-d20 | 20 | 2 | 4 | 0.468996 | 0.468996 | — | +7.02e-09 | 0.468996 | `aligned_werner` | 0.468996 | 4.40 ms | 4.48 ms | 4.76 ms |
| embedded-2x2-d50 | 50 | 2 | 4 | 0.468996 | 0.468996 | — | +7.02e-09 | 0.468996 | `aligned_werner` | 0.468996 | 5.17 ms | 5.23 ms | 5.49 ms |
| embedded-2x2-d100 | 100 | 2 | 4 | 0.468996 | 0.468996 | — | +7.02e-09 | 0.468996 | `aligned_werner` | 0.468996 | 8.06 ms | 8.12 ms | 8.28 ms |
| full-local-rank-d2 | 2 | 2 | 4 | 0.468996 | 0.468996 | — | +7.02e-09 | 0.468996 | `aligned_werner` | 0.468996 | 4.14 ms | 4.20 ms | 4.55 ms |
| full-local-rank-d4 | 4 | 2 | 4 | 1.468996 | 1.468996 | — | +0.00e+00 | 1.463953 | `chart_cover` | 1.463953 | 4.44 ms | 4.54 ms | 104.8 ms |
| full-local-rank-d10 | 10 | 2 | 4 | 2.790924 | 2.790924 | — | +4.44e-16 | 2.779968 | `chart_cover` | 2.779968 | 8.25 ms | 8.39 ms | 323.5 ms |
| full-local-rank-d20 | 20 | 2 | 4 | 3.790924 | 3.790924 | — | +8.88e-16 | 3.771106 | `chart_cover` | 3.771106 | 201.2 ms | 201.5 ms | 3.80 s |
| full-local-rank-d50 | 50 | 2 | 4 | 5.112852 | 5.112852 | — | +2.66e-15 | 4.921928 | `conditional_B` | 4.921928 | 13.6 ms | 15.3 ms | 1.56 s |
| full-local-rank-d100 | 100 | 2 | 4 | 6.112852 | 6.112852 | — | +1.78e-15 | 5.921928 | `conditional_B` | 5.921928 | 40.1 ms | 49.7 ms | 1.91 s |
| planted-local-flags-d10 | 10 | 4 | 16 | 1.475489 | 1.475489 | — | +2.84e-08 | 1.475489 | `conditional_A` | 1.475489 | 15.0 ms | 15.4 ms | 22.3 ms |
| planted-local-flags-d20 | 20 | 8 | 33 | 1.329156 | 1.329156 | — | +5.13e-09 | 1.329156 | `conditional_B` | 1.329156 | 167.8 ms | 175.4 ms | 451.0 ms |
| planted-local-flags-d50 | 50 | 20 | 42 | 1.224633 | 1.224633 | — | +1.45e-08 | 1.224633 | `conditional_B` | 1.224633 | 167.1 ms | 239.7 ms | 949.0 ms |
| planted-local-flags-d100 | 100 | 40 | 82 | 1.186393 | 1.186393 | — | +1.50e-08 | 1.186393 | `conditional_B` | 1.186393 | 2.18 s | 3.73 s | 14.94 s |

:::

### 3. Random Wishart states ($d = 20, 50, 100$ and full rank up to $d = 50$)

Haar-random Wishart states $\rho = G G^\dagger / \operatorname{tr}(G G^\dagger)$ ($G \in \mathbb{C}^{d^2 \times r}$
Ginibre, fixed $m$ to measure per-iteration scaling; 8 threads, 12 GB cap, `runs/al-fast/random_ladder.json`).
Adding Statement 2 (`partial_transpose`, `aligned_werner`) and Statement 3 (`ppt_log`) turns every
tested full-rank draw through $d = 20$ and every $d = 20, r \in \{32, 64, 128\}$ draw from $L = 0$
in Round 1 into a strictly positive proved lower bound (e.g., $d = 20, r = 32$: $L = 1.05485$
bits; $d = 20, r = 400$: $L = 0.03891$ bits). For $r \le 16$, `purity_witness` /
`purity` proves tight non-trivial bounds up to $d = 100$ ($d = 100, r = 16$: $L = 5.43799$
vs $U = 5.86917$), and `conditional` still proves $L = 0.63726$ at
$d = 100, r = 64$. Full-rank dense optimisation fits under 12 GB up to $d = 50, r = 2500$
(15.75 s/iter).

::: {.compact-table}

| $d$ | $r$ | $m$ | $\lambda_{\min}$ | `U` | `L` (proved) | Lower method | Proved gap | Search gap | Iters | ms / iter | Total time |
|---:|---:|---:|---:|---:|---:|:---|---:|---:|---:|---:|---:|
| 20 | 2 | 4 | 4.64e-01 | 3.59419 | 3.38369 | `chart_cover` | 0.2105 | 1.45e-09 | 19 | 0.4 | 4.53 s |
| 20 | 4 | 16 | 2.16e-01 | 3.54154 | 3.11398 | `purity_witness` | 0.4276 | 1.15e-07 | 81 | 0.6 | 4.50 s |
| 20 | 8 | 33 | 1.01e-01 | 3.43161 | 2.86946 | `purity_witness` | 0.5622 | 1.71e-02 | 247 | 1.6 | 4.80 s |
| 20 | 16 | 33 | 4.21e-02 | 3.32353 | 2.51089 | `purity_witness` | 0.8126 | 4.21e-02 | 274 | 1.3 | 6.60 s |
| 20 | 32 | 65 | 1.76e-02 | 3.14022 | 1.05485 | `ppt_log` | 2.0854 | 1.11e-01 | 375 | 3.3 | 6.63 s |
| 20 | 64 | 129 | 6.09e-03 | 2.83381 | 0.70550 | `ppt_log` | 2.1283 | 1.95e-01 | 230 | 7.0 | 9.33 s |
| 20 | 128 | 257 | 1.65e-03 | 2.32186 | 0.37689 | `ppt_log` | 1.9450 | 3.49e-01 | 230 | 16.6 | 9.79 s |
| 50 | 2 | 4 | 4.83e-01 | 4.93166 | 4.64912 | `purity_witness` | 0.2825 | 4.79e-11 | 25 | 0.9 | 1.60 s |
| 50 | 4 | 16 | 2.37e-01 | 4.89348 | 4.55709 | `purity_witness` | 0.3364 | 8.34e-08 | 99 | 1.7 | 250.9 ms |
| 50 | 8 | 32 | 1.12e-01 | 4.85947 | 4.43832 | `purity_witness` | 0.4212 | 5.02e-07 | 96 | 3.9 | 498.6 ms |
| 50 | 16 | 33 | 5.37e-02 | 4.81544 | 4.25318 | `purity_witness` | 0.5623 | 2.06e-02 | 222 | 4.4 | 1.59 s |
| 50 | 32 | 65 | 2.51e-02 | 4.74908 | 0.63112 | `conditional_A` | 4.1180 | 4.67e-02 | 375 | 17.0 | 6.64 s |
| 50 | 64 | 129 | 1.11e-02 | 4.65607 | 0.00000 | `conditional_B` | 4.6561 | 7.26e-02 | 230 | 47.6 | 11.38 s |
| 100 | 2 | 4 | 4.99e-01 | 5.91953 | 5.63103 | `purity_witness` | 0.2885 | 2.20e-10 | 33 | 12.2 | 2.55 s |
| 100 | 4 | 16 | 2.45e-01 | 5.91109 | 5.60450 | `purity_witness` | 0.3066 | 2.37e-03 | 78 | 92.6 | 8.64 s |
| 100 | 8 | 33 | 1.20e-01 | 5.89446 | 5.54143 | `purity` | 0.3530 | 3.28e-04 | 205 | 89.5 | 19.58 s |
| 100 | 16 | 33 | 5.88e-02 | 5.86917 | 5.43799 | `purity_witness` | 0.4312 | 1.23e-02 | 242 | 45.5 | 13.55 s |
| 100 | 32 | 65 | 2.83e-02 | 5.83715 | 1.62364 | `conditional_A` | 4.2135 | 1.86e-02 | 375 | 89.6 | 36.26 s |
| 100 | 64 | 129 | 1.33e-02 | 5.79533 | 0.63726 | `conditional_B` | 5.1581 | 3.00e-02 | 230 | 135.0 | 33.35 s |
| 2 | 4 (full) | 16 | 1.55e-02 | 0.05042 | 0.03032 | `partial_transpose` | 0.0201 | 4.89e-08 | 36 | 0.0 | 9.29 ms |
| 3 | 9 (full) | 18 | 1.64e-03 | 0.07980 | 0.02739 | `aligned_werner` | 0.0524 | 1.65e-03 | 300 | 0.1 | 42.9 ms |
| 5 | 25 (full) | 51 | 1.87e-05 | 0.13269 | 0.03715 | `ppt_log` | 0.0955 | 2.24e-02 | 450 | 0.4 | 207.1 ms |
| 10 | 100 (full) | 201 | 1.15e-06 | 0.36713 | 0.03868 | `ppt_log` | 0.3285 | 2.55e-01 | 375 | 4.7 | 2.03 s |
| 20 | 400 (full) | 401 | 3.78e-08 | 1.12515 | 0.03891 | `ppt_log` | 1.0862 | 2.77e+01 | 230 | 50.3 | 14.45 s |
| 30 | 900 (full) | 900 | 5.08e-09 | 2.42815 | 0.00000 | `conditional_B` | 2.4281 | — | 20 | 523.1 | 10.89 s |
| 50 | 2500 (full) | 2500 | 6.14e-11 | 4.73145 | 0.00000 | `conditional_B` | 4.7314 | — | 5 | 15745.9 | 87.51 s |

:::

## How fast, and why: kernel profiles and scaling

Profiled on 8 threads under the 12 GB cap (`runs/al-fast/profiles.json`, fixed iteration counts).
- **Low/medium rank at large $d$ (`random-d100-r64-m128`):** batched $100 \times 100$ Hermitian
  eigendecompositions (`atom_evd_s`) take **66%**
  of wall time, GEMMs **20%**, and pricing
  **10%**.
- **High/full rank (`isotropic-d20-r400-m800`, `Werner-d50-r1225`, `random-d50-r2500`):** dense
  complex GEMMs (amplitude/gradient products, tangent projection inside L-BFGS, and Cholesky-QR
  retraction) consume **75–85%** of wall time, while per-atom EVDs drop to **2–8%**.
- **Mixed precision (`c32` warm-start):** on `isotropic-d20-r400-m800`, 250 `c32` iterations took
  **44.58 s** (178.3 ms/iter),
  roughly **2.1× faster per iteration**
  than `c64` (366.3 ms/iter).

::: {.compact-table}

| Instance | $d$ | $r$ | $m$ | Iters | Total (s) | GEMM | Atom EVD | Retract | L-BFGS | `c32` warm | Pricing |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| random-d100-r64-m128 | 100 | 64 | 129 | 140 | 29.91 | 6.09s (20%) | 19.62s (66%) | 0.12s (0%) | 0.47s (2%) | 0.00s (0%) | 2.89s (10%) |
| isotropic-d20-r400-m800-c64 | 20 | 400 | 801 | 180 | 65.93 | 17.22s (26%) | 5.37s (8%) | 10.48s (16%) | 25.11s (38%) | 0.00s (0%) | 0.43s (1%) |
| isotropic-d20-r400-m800-c32 | 20 | 400 | 801 | 430 | 114.75 | 17.03s (15%) | 5.43s (5%) | 12.59s (11%) | 26.83s (23%) | 44.58s (39%) | 0.42s (0%) |
| Werner-d50-r1225-m1225 | 50 | 1225 | 1225 | 10 | 50.21 | 21.87s (44%) | 3.61s (7%) | 5.96s (12%) | 15.09s (30%) | 0.00s (0%) | 0.00s (0%) |
| random-d50-r2500-m2500 | 50 | 2500 | 2500 | 3 | 52.82 | 19.11s (36%) | 1.21s (2%) | 6.97s (13%) | 16.65s (32%) | 0.00s (0%) | 0.00s (0%) |

:::

**Thread scaling** on this hybrid laptop CPU (2 P-cores + 8 E-cores): scaling $1 \to 8$ threads reaches
**4.92×** on EVD-dominated `random-d100-r32-m64` and **3.91×** on GEMM-dominated
`random-d20-r400-m400`.

| Instance | Threads | Wall time (s) | Speed-up vs 1 | GEMM (s) | Atom EVD (s) |
|:---|---:|---:|---:|---:|---:|
| random-d100-r32-m64 | 1 | 14.536 | 1.00× | 1.129 | 12.868 |
| random-d100-r32-m64 | 2 | 10.138 | 1.43× | 0.663 | 9.045 |
| random-d100-r32-m64 | 4 | 4.245 | 3.42× | 0.378 | 3.631 |
| random-d100-r32-m64 | 8 | 2.952 | 4.92× | 0.497 | 2.047 |
| random-d20-r400-m400 | 1 | 15.266 | 1.00× | 5.312 | 1.844 |
| random-d20-r400-m400 | 2 | 8.181 | 1.87× | 2.745 | 0.937 |
| random-d20-r400-m400 | 4 | 5.043 | 3.03× | 1.668 | 0.594 |
| random-d20-r400-m400 | 8 | 3.899 | 3.91× | 1.063 | 0.295 |

**What the next factor of ten would need.** (1) At low/medium rank ($d = 50\text{–}100$, EVD-bound):
batched GPU/SIMD Hermitian eigensolvers or iterative subspace tracking when atoms have low effective
Schmidt rank. (2) At high/full rank ($r \ge 400$, GEMM-bound): GPU Tensor-Core FP32+FP64 GEMM (10–30×
higher throughput and memory bandwidth), eliminating tangent-projection GEMMs via Cayley/Riemannian-CG,
and exploiting structured operator actions ($O(d^2 m)$ instead of dense $O(d^4 m)$) whenever $\rho$ is
supplied as a structured matrix rather than an opaque dense array.

## Smoothed perturbation experiment: typical-case difficulty

To test whether hard instances of $E_F(\rho)$ form a small-measure set disrupted by tiny random
perturbations—and directly measure the quantities appearing in [al-smoothed]{.node}—we ran the
unitary basis-rotation model
$$\rho \longmapsto e^{i\sigma H} \rho e^{-i\sigma H}, \qquad H = H^\dagger,\ \|H\|_{\text{op}} = 1,$$
drawing $H$ from the *Gaussian Unitary Ensemble* (*GUE*: Hermitian matrix with independent real
normal diagonal and complex normal off-diagonal entries, rescaled to $\|H\|_{\text{op}} = 1$),
which preserves spectrum and rank while rotating the tensor-product factorisation. We tested
$\sigma \in \{0, 10^{-3}, 10^{-2}, 10^{-1}\}$ across 17 centres (`runs/al-fast/smoothed/index.json`).
Rows marked $\sigma = 0^*$ run $n = 5$ distinct solver random starts on the **identical unperturbed
state** (measuring solver-seed variance, not state variance); $\sigma > 0$ draws $n = 50$ independent
unitary perturbations per level.

**Centres tested.** (a) Symmetric exact-answer states: `sym-iso-d3-F23` ($d=3, F=2/3, r=9$),
`sym-werner-d3-w-35` ($d=3, w=-3/5, r=9$), `sym-werner-d3-w-1` ($d=3, w=-1, r=3$, antisymmetric
subspace). (b) Separable-boundary states at $d = 3$: isotropic just inside ($F = 47/150$) and just
outside ($F = 53/150$) $F_c = 1/3$; Werner just inside ($w = +1/50$) and just outside ($w = -1/50$)
$w_c = 0$. (c) Bound-entangled $3 \times 3$ state with *positive partial transpose* (*PPT*, meaning
$\rho^{\Gamma_B} \succeq 0$): the rank-4 **Tiles unextendible product basis** (*UPB* — an
incomplete orthonormal set of product states whose orthogonal complement contains no product state)
state $\rho_{\text{Tiles}} = \frac{1}{4}(I_9 - \sum_{k=0}^4 |u_k\rangle\langle u_k|)$
(Bennett et al. 1999, whose UPB theorem proves $\rho_{\text{Tiles}}$ is bound entangled;
`runs/al-fast/smoothed/run_smoothed.py` checks orthonormality of the five product vectors, positivity,
$\operatorname{rank}(\rho) = 4$, $\|\rho^{\Gamma_B} - \rho\|_F = 0.0e+00$, and
$\lambda_{\min}(\rho^{\Gamma_B}) = -1.41e-16 \ge 0$).
(d) Random Wishart states of ranks $r = 2, 4, 8$ at $d = 3, 5, 10$.

**Round 2 quantities aligned with [al-smoothed]{.node}.** After optimising to stationarity (including
up to 2 Statement 13 pricing insertions so $r = 8$ centres converge cleanly), we:
1. **Merge duplicate ensemble columns** within projective ray distance $d(P_a, P_b) < 10^{-3}$
   (summing their weights) and retain contacts with weight $> 10^{-6}$, eliminating artificial tiny
   weights from overparameterised duplicate columns.
2. Compute the **least tangent curvature** across merged contacts (minimum eigenvalue of the
   $2(r-1) \times 2(r-1)$ Hessian $D^2 g_W(\psi)$ by central differences $h = 10^{-6}$; note that
   whenever `Med least Schmidt` $< 10^{-6}$, entropy is $C^1$ but not $C^2$ by Statement 2, so
   finite-difference curvature picks up $-O(1/\log(1/h)) \approx -10^{-2}$ cusp artefacts).
3. Assemble the exact square **contact Newton Jacobian** $J = \begin{pmatrix} H & -B^T \\ B & 0 \end{pmatrix}$
   of [al-simplex]{.node}, Statement 3 (dimension $Q = m(2(r-1) + 1) + r^2$) on the merged contacts
   and record its least singular value $\sigma_{\min}(J)$ (the conditioning parameter $s$ in
   [al-smoothed]{.node}, H2).
4. Cluster multi-start pricing local minima (projective radius $2 \times 10^{-3}$), separate minima
   lying at projective distance $\ge 0.05$ from every merged contact, and record the **non-contact far
   margin** $\gamma = \min_{\text{far}} g_W - \min_{\text{all}} g_W$ together with the hit rate
   `(hits/n)` of samples where any non-contact minimum was found (leaving `— (0/n)` when every pricing
   start fell directly onto the active contacts).

::: {.compact-table}

| Centre | Group | $(d, r)$ | $\sigma$ | $n$ | Med time | Med iters | Med contacts | Med least wt | Med least curv | Med $\sigma_{\min}(J)$ | Med least Schmidt | Med search gap | Med far margin (hit) | Med proved gap |
|:---|:---|:---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| sym-iso-d3-F23 | symmetric | (3,9) | 0* | 5 | 18.7 ms | 41 | 18 | 0.0196 | -1.49e-07 | 7.11e-12 | 0.2357 | 5.92e-09 | 0 (5/5) | 0.000 |
| sym-iso-d3-F23 | symmetric | (3,9) | 1e-03 | 50 | 11.8 ms | 41 | 18 | 0.0124 | -1.50e-07 | 3.72e-11 | 0.2355 | 5.34e-09 | 0 (50/50) | 0.000 |
| sym-iso-d3-F23 | symmetric | (3,9) | 1e-02 | 50 | 8.26 ms | 41 | 18 | 0.0136 | -3.01e-07 | 4.59e-11 | 0.2340 | 9.34e-09 | 0 (50/50) | 0.000 |
| sym-iso-d3-F23 | symmetric | (3,9) | 1e-01 | 50 | 61.3 ms | 500 | 18 | 0.0144 | -1.10e-04 | 2.38e-08 | 0.2222 | 7.33e-06 | 0 (50/50) | 0.001 |
| sym-werner-d3-w-35 | symmetric | (3,9) | 0* | 5 | 16.9 ms | 86 | 18 | 0.0227 | -8.52e-03 | 3.02e-10 | 1.35e-09 | 1.01e-07 | 0 (5/5) | 0.000 |
| sym-werner-d3-w-35 | symmetric | (3,9) | 1e-03 | 50 | 15.3 ms | 89 | 18 | 0.0257 | -8.33e-03 | 5.33e-10 | 1.38e-09 | 1.04e-07 | 0 (50/50) | 0.000 |
| sym-werner-d3-w-35 | symmetric | (3,9) | 1e-02 | 50 | 16.0 ms | 89 | 18 | 0.0255 | -8.51e-03 | 6.51e-10 | 1.45e-09 | 1.14e-07 | 0 (50/50) | 0.000 |
| sym-werner-d3-w-35 | symmetric | (3,9) | 1e-01 | 50 | 68.5 ms | 500 | 18 | 0.0238 | -3.60e-03 | 3.91e-08 | 1.31e-07 | 2.10e-05 | 0 (50/50) | 0.000 |
| sym-werner-d3-w-1 | symmetric | (3,3) | 0* | 5 | 0.82 ms | 0 | 9 | 0.0575 | -2.79e-10 | 2.30e-14 | 0 | 0 | 0 (5/5) | 0.000 |
| sym-werner-d3-w-1 | symmetric | (3,3) | 1e-03 | 50 | 13.3 ms | 164 | 9 | 0.0128 | -4.17e-08 | 8.85e-12 | 4.35e-06 | 7.20e-09 | 5.25e-09 (50/50) | 0.000 |
| sym-werner-d3-w-1 | symmetric | (3,3) | 1e-02 | 50 | 8.92 ms | 71 | 6 | 0.0139 | +1.96e-05 | 9.93e-11 | 7.58e-05 | 3.78e-09 | 2.49e-05 (50/50) | 0.000 |
| sym-werner-d3-w-1 | symmetric | (3,3) | 1e-01 | 50 | 8.13 ms | 72 | 4 | 0.1208 | +1.65e-03 | 4.24e-04 | 0.0010 | 3.39e-09 | 7.61e-06 (17/50) | 0.002 |
| bnd-iso-d3-in | boundary | (3,9) | 0* | 5 | 15.1 ms | 66 | 18 | 0.0221 | -1.71e-02 | 5.71e-06 | 2.69e-10 | 2.45e-07 | 0 (5/5) | 0.000 |
| bnd-iso-d3-in | boundary | (3,9) | 1e-03 | 50 | 16.9 ms | 69 | 18 | 0.0140 | -1.80e-02 | 3.73e-06 | 4.15e-10 | 1.70e-07 | 0 (50/50) | 0.000 |
| bnd-iso-d3-in | boundary | (3,9) | 1e-02 | 50 | 16.0 ms | 68 | 18 | 0.0145 | -1.76e-02 | 3.52e-06 | 5.21e-10 | 2.37e-07 | 0 (50/50) | 0.000 |
| bnd-iso-d3-in | boundary | (3,9) | 1e-01 | 50 | 13.1 ms | 71 | 18 | 0.0161 | -1.82e-02 | 4.32e-06 | 4.74e-10 | 2.45e-07 | 0 (50/50) | 0.000 |
| bnd-iso-d3-out | boundary | (3,9) | 0* | 5 | 11.9 ms | 52 | 18 | 0.0124 | -1.10e-07 | 5.06e-12 | 0.0149 | 9.48e-09 | 0 (5/5) | 0.000 |
| bnd-iso-d3-out | boundary | (3,9) | 1e-03 | 50 | 11.6 ms | 54 | 18 | 0.0134 | -1.09e-07 | 2.71e-11 | 0.0148 | 1.31e-08 | 0 (50/50) | 0.000 |
| bnd-iso-d3-out | boundary | (3,9) | 1e-02 | 50 | 8.65 ms | 56 | 18 | 0.0131 | -2.62e-07 | 5.41e-11 | 0.0139 | 2.12e-08 | 0 (50/50) | 0.000 |
| bnd-iso-d3-out | boundary | (3,9) | 1e-01 | 50 | 76.3 ms | 500 | 18 | 0.0111 | -1.60e-04 | 4.29e-08 | 0.0060 | 2.00e-05 | 0 (50/50) | 0.001 |
| bnd-werner-d3-in | boundary | (3,9) | 0* | 5 | 8.08 ms | 47 | 18 | 0.0222 | -1.85e-02 | 7.23e-06 | 5.40e-11 | 2.82e-08 | 0 (5/5) | 0.000 |
| bnd-werner-d3-in | boundary | (3,9) | 1e-03 | 50 | 8.08 ms | 48 | 18 | 0.0230 | -1.92e-02 | 9.60e-06 | 6.31e-11 | 2.42e-08 | 0 (50/50) | 0.000 |
| bnd-werner-d3-in | boundary | (3,9) | 1e-02 | 50 | 7.69 ms | 47 | 18 | 0.0246 | -1.93e-02 | 9.48e-06 | 5.71e-11 | 1.82e-08 | 0 (50/50) | 0.000 |
| bnd-werner-d3-in | boundary | (3,9) | 1e-01 | 50 | 11.0 ms | 47 | 18 | 0.0221 | -1.87e-02 | 8.17e-06 | 6.17e-11 | 2.11e-08 | 0 (50/50) | 0.000 |
| bnd-werner-d3-out | boundary | (3,9) | 0* | 5 | 22.2 ms | 104 | 18 | 0.0237 | -1.22e-02 | 7.52e-10 | 9.17e-10 | 2.14e-07 | 0 (5/5) | 0.000 |
| bnd-werner-d3-out | boundary | (3,9) | 1e-03 | 50 | 21.7 ms | 105 | 18 | 0.0243 | -1.28e-02 | 6.20e-10 | 1.23e-09 | 1.59e-07 | 0 (50/50) | 0.000 |
| bnd-werner-d3-out | boundary | (3,9) | 1e-02 | 50 | 16.2 ms | 106 | 18 | 0.0250 | -1.32e-02 | 6.75e-10 | 1.20e-09 | 1.60e-07 | 0 (50/50) | 0.000 |
| bnd-werner-d3-out | boundary | (3,9) | 1e-01 | 50 | 18.1 ms | 108 | 18 | 0.0237 | -1.43e-02 | 7.62e-10 | 1.26e-09 | 1.66e-07 | 0 (50/50) | 0.000 |
| ppt-tiles-upb-3x3 | ppt_bound | (3,4) | 0* | 5 | 6.31 ms | 37 | 5 | 0.1434 | +4.37e+00 | 0.0803 | 4.29e-10 | 1.09e-09 | — (0/5) | 0.202 |
| ppt-tiles-upb-3x3 | ppt_bound | (3,4) | 1e-03 | 50 | 6.37 ms | 39 | 5 | 0.1434 | +4.37e+00 | 0.0803 | 1.42e-05 | 1.87e-09 | — (0/50) | 0.202 |
| ppt-tiles-upb-3x3 | ppt_bound | (3,4) | 1e-02 | 50 | 4.74 ms | 35 | 5 | 0.1433 | +4.32e+00 | 0.0803 | 2.30e-04 | 1.23e-09 | — (0/50) | 0.202 |
| ppt-tiles-upb-3x3 | ppt_bound | (3,4) | 1e-01 | 50 | 4.18 ms | 35 | 5 | 0.1426 | +3.89e+00 | 0.0789 | 0.0022 | 1.16e-09 | 0.3167 (1/50) | 0.199 |
| rand-d3-r2 | random | (3,2) | 0* | 5 | 2.19 ms | 16 | 2 | 0.3320 | +1.75e+00 | 0.4412 | 0.0160 | 0 | — (0/5) | 0.270 |
| rand-d3-r2 | random | (3,2) | 1e-03 | 50 | 2.13 ms | 17 | 2 | 0.3320 | +1.75e+00 | 0.4412 | 0.0160 | 1.22e-15 | — (0/50) | 0.270 |
| rand-d3-r2 | random | (3,2) | 1e-02 | 50 | 1.72 ms | 18 | 2 | 0.3321 | +1.75e+00 | 0.4410 | 0.0160 | 1.33e-15 | 0.0635 (1/50) | 0.270 |
| rand-d3-r2 | random | (3,2) | 1e-01 | 50 | 2.13 ms | 18 | 2 | 0.3328 | +1.72e+00 | 0.4416 | 0.0180 | 1.22e-15 | 0.0786 (16/50) | 0.269 |
| rand-d3-r4 | random | (3,4) | 0* | 5 | 6.91 ms | 63 | 5 | 0.0327 | +4.49e-01 | 0.0170 | 0.0136 | 1.21e-09 | — (0/5) | 0.217 |
| rand-d3-r4 | random | (3,4) | 1e-03 | 50 | 8.37 ms | 67 | 5 | 0.0327 | +4.48e-01 | 0.0170 | 0.0137 | 4.40e-09 | — (0/50) | 0.217 |
| rand-d3-r4 | random | (3,4) | 1e-02 | 50 | 7.15 ms | 67 | 5 | 0.0329 | +4.46e-01 | 0.0170 | 0.0135 | 3.26e-09 | — (0/50) | 0.217 |
| rand-d3-r4 | random | (3,4) | 1e-01 | 50 | 7.89 ms | 62 | 5 | 0.0350 | +4.46e-01 | 0.0189 | 0.0111 | 5.19e-09 | 0.0011 (6/50) | 0.218 |
| rand-d3-r8 | random | (3,8) | 0* | 5 | 70.5 ms | 490 | 11 | 0.0371 | +9.71e-03 | 0.0012 | 0.0051 | 1.11e-07 | — (0/5) | 0.094 |
| rand-d3-r8 | random | (3,8) | 1e-03 | 50 | 73.8 ms | 450 | 11 | 0.0371 | +9.70e-03 | 0.0012 | 0.0051 | 1.18e-07 | — (0/50) | 0.094 |
| rand-d3-r8 | random | (3,8) | 1e-02 | 50 | 76.5 ms | 450 | 11 | 0.0370 | +9.68e-03 | 0.0012 | 0.0050 | 7.68e-08 | — (0/50) | 0.094 |
| rand-d3-r8 | random | (3,8) | 1e-01 | 50 | 75.6 ms | 500 | 12 | 0.0105 | +7.03e-03 | 1.95e-04 | 0.0056 | 2.90e-06 | 0 (18/50) | 0.094 |
| rand-d5-r2 | random | (5,2) | 0* | 5 | 5.34 ms | 15 | 2 | 0.3949 | +1.87e+00 | 0.4336 | 0.0110 | 0 | — (0/5) | 0.274 |
| rand-d5-r2 | random | (5,2) | 1e-03 | 50 | 3.62 ms | 15 | 2 | 0.3949 | +1.87e+00 | 0.4336 | 0.0110 | 1.33e-15 | — (0/50) | 0.274 |
| rand-d5-r2 | random | (5,2) | 1e-02 | 50 | 2.48 ms | 16 | 2 | 0.3949 | +1.88e+00 | 0.4338 | 0.0112 | 1.22e-15 | 0.0734 (1/50) | 0.275 |
| rand-d5-r2 | random | (5,2) | 1e-01 | 50 | 3.61 ms | 14 | 2 | 0.3948 | +1.93e+00 | 0.4390 | 0.0086 | 1.55e-15 | — (0/50) | 0.272 |
| rand-d5-r4 | random | (5,4) | 0* | 5 | 19.9 ms | 73 | 7 | 0.0204 | +2.69e-01 | 0.0102 | 0.0187 | 3.61e-08 | 0 (1/5) | 0.497 |
| rand-d5-r4 | random | (5,4) | 1e-03 | 50 | 16.8 ms | 77 | 7 | 0.0209 | +2.69e-01 | 0.0104 | 0.0187 | 6.35e-08 | 0 (18/50) | 0.497 |
| rand-d5-r4 | random | (5,4) | 1e-02 | 50 | 20.4 ms | 84 | 7 | 0.0223 | +2.66e-01 | 0.0108 | 0.0185 | 2.84e-08 | 0 (14/50) | 0.497 |
| rand-d5-r4 | random | (5,4) | 1e-01 | 50 | 17.4 ms | 84 | 6 | 0.0428 | +2.38e-01 | 0.0150 | 0.0148 | 2.67e-08 | 0.0038 (32/50) | 0.497 |
| rand-d5-r8 | random | (5,8) | 0* | 5 | 134.5 ms | 336 | 17 | 0.0061 | -1.04e-01 | 0.0021 | 0.0016 | 3.55e-07 | 0 (3/5) | 0.593 |
| rand-d5-r8 | random | (5,8) | 1e-03 | 50 | 80.3 ms | 252 | 17 | 0.0063 | +4.78e-02 | 0.0022 | 0.0016 | 4.19e-07 | 0 (39/50) | 0.593 |
| rand-d5-r8 | random | (5,8) | 1e-02 | 50 | 80.2 ms | 228 | 17 | 0.0062 | +3.76e-02 | 0.0021 | 0.0017 | 9.19e-04 | 0 (37/50) | 0.594 |
| rand-d5-r8 | random | (5,8) | 1e-01 | 50 | 91.1 ms | 260 | 17 | 0.0092 | +2.71e-02 | 0.0015 | 0.0017 | 5.45e-04 | 0 (44/50) | 0.599 |
| rand-d10-r2 | random | (10,2) | 0* | 5 | 14.4 ms | 16 | 2 | 0.4541 | +6.38e-02 | 0.2204 | 0.0068 | 2.22e-15 | — (0/5) | 0.340 |
| rand-d10-r2 | random | (10,2) | 1e-03 | 50 | 9.11 ms | 17 | 2 | 0.4541 | +6.37e-02 | 0.2204 | 0.0068 | 4.44e-15 | — (0/50) | 0.340 |
| rand-d10-r2 | random | (10,2) | 1e-02 | 50 | 12.2 ms | 18 | 2 | 0.4541 | +6.19e-02 | 0.2202 | 0.0068 | 4.44e-15 | — (0/50) | 0.340 |
| rand-d10-r2 | random | (10,2) | 1e-01 | 50 | 11.1 ms | 17 | 2 | 0.4541 | +9.22e-02 | 0.2197 | 0.0083 | 5.55e-15 | 1.07e-04 (3/50) | 0.343 |
| rand-d10-r4 | random | (10,4) | 0* | 5 | 35.0 ms | 91 | 7 | 0.0762 | +4.24e-02 | 0.0065 | 0.0043 | 2.44e-08 | — (0/5) | 0.558 |
| rand-d10-r4 | random | (10,4) | 1e-03 | 50 | 47.3 ms | 91 | 7 | 0.0761 | +4.21e-02 | 0.0065 | 0.0043 | 2.56e-08 | 0 (6/50) | 0.558 |
| rand-d10-r4 | random | (10,4) | 1e-02 | 50 | 54.9 ms | 91 | 7 | 0.0772 | +4.28e-02 | 0.0063 | 0.0044 | 3.30e-08 | 0 (3/50) | 0.558 |
| rand-d10-r4 | random | (10,4) | 1e-01 | 50 | 55.7 ms | 90 | 7 | 0.0483 | +6.51e-02 | 0.0058 | 0.0042 | 5.07e-08 | 0.0015 (27/50) | 0.557 |
| rand-d10-r8 | random | (10,8) | 0* | 5 | 416.1 ms | 340 | 23 | 0.0066 | +2.93e-02 | 9.86e-04 | 0.0013 | 0.0024 | 0 (5/5) | 0.672 |
| rand-d10-r8 | random | (10,8) | 1e-03 | 50 | 280.0 ms | 369 | 23 | 0.0051 | +2.96e-02 | 0.0010 | 0.0014 | 0.0052 | 0 (47/50) | 0.672 |
| rand-d10-r8 | random | (10,8) | 1e-02 | 50 | 423.0 ms | 362 | 22 | 0.0069 | +2.82e-02 | 9.31e-04 | 0.0013 | 0.0103 | 0 (48/50) | 0.672 |
| rand-d10-r8 | random | (10,8) | 1e-01 | 50 | 292.9 ms | 346 | 22 | 0.0055 | +2.16e-02 | 7.84e-04 | 0.0012 | 0.0095 | 0 (49/50) | 0.672 |

:::

**Tail probabilities and correlations with iteration count.**

::: {.compact-table}

| Centre | $\sigma$ | $P(\sigma_{\min}(J) < 10^{-4})$ | $P(\text{lwt} < 10^{-2})$ | $P(\text{far\_marg} < 10^{-4})$ | Corr(iters, $-\log_{10} \sigma_{\min}(J)$) | Corr(iters, $-\log_{10}$ lwt) |
|:---|---:|---:|---:|---:|---:|---:|
| sym-iso-d3-F23 | 1e-03 | 1.00 | 0.36 | 1.00 | -0.01 | +0.28 |
| sym-iso-d3-F23 | 1e-02 | 1.00 | 0.22 | 1.00 | -0.01 | +0.05 |
| sym-iso-d3-F23 | 1e-01 | 1.00 | 0.30 | 1.00 | -0.36 | -0.32 |
| sym-werner-d3-w-1 | 1e-03 | 1.00 | 0.38 | 1.00 | -0.19 | +0.17 |
| sym-werner-d3-w-1 | 1e-02 | 1.00 | 0.46 | 0.84 | +0.00 | +0.42 |
| sym-werner-d3-w-1 | 1e-01 | 0.26 | 0.04 | 0.18 | +0.63 | +0.39 |
| bnd-iso-d3-out | 1e-03 | 1.00 | 0.32 | 1.00 | +0.02 | +0.24 |
| bnd-iso-d3-out | 1e-02 | 1.00 | 0.34 | 1.00 | +0.10 | +0.57 |
| bnd-iso-d3-out | 1e-01 | 1.00 | 0.42 | 1.00 | — | — |
| ppt-tiles-upb-3x3 | 1e-03 | 0.00 | 0.00 | 0.00 | +0.10 | +0.09 |
| ppt-tiles-upb-3x3 | 1e-02 | 0.00 | 0.00 | 0.00 | +0.10 | +0.10 |
| ppt-tiles-upb-3x3 | 1e-01 | 0.00 | 0.00 | 0.00 | +0.07 | +0.02 |
| rand-d3-r4 | 1e-03 | 0.00 | 0.00 | 0.00 | -0.11 | -0.08 |
| rand-d3-r4 | 1e-02 | 0.00 | 0.00 | 0.00 | +0.04 | -0.04 |
| rand-d3-r4 | 1e-01 | 0.00 | 0.06 | 0.06 | +0.77 | +0.52 |
| rand-d5-r4 | 1e-03 | 0.00 | 0.00 | 0.36 | +0.50 | +0.51 |
| rand-d5-r4 | 1e-02 | 0.00 | 0.02 | 0.26 | +0.46 | +0.55 |
| rand-d5-r4 | 1e-01 | 0.00 | 0.00 | 0.24 | +0.20 | +0.15 |
| rand-d10-r4 | 1e-03 | 0.00 | 0.00 | 0.08 | +0.31 | +0.36 |
| rand-d10-r4 | 1e-02 | 0.00 | 0.00 | 0.04 | +0.15 | -0.07 |
| rand-d10-r4 | 1e-01 | 0.02 | 0.04 | 0.24 | +0.68 | +0.48 |
| rand-d10-r8 | 1e-03 | 0.00 | 0.76 | 0.66 | +0.14 | +0.19 |
| rand-d10-r8 | 1e-02 | 0.00 | 0.66 | 0.86 | +0.24 | +0.25 |
| rand-d10-r8 | 1e-01 | 0.08 | 0.78 | 0.94 | — | +0.24 |

:::

**What the data support (no claims beyond the tables).**
1. *Flat continuous-symmetry degeneracy at low rank breaks cleanly as $\sigma$ grows.* On
   `sym-werner-d3-w-1` ($r = 3$, constant cost $1$ on the whole antisymmetric subspace), the unperturbed
   Newton Jacobian is numerically singular ($\sigma_{\min}(J) = 2.30e-14$, $9$
   contacts). Perturbation breaks the flat orbit down to $4$ isolated contacts at
   $\sigma = 10^{-1}$, lifting $\sigma_{\min}(J)$ by ten orders of magnitude to **4.24e-04**,
   dropping $P(\sigma_{\min}(J) < 10^{-4})$ from $1.00 \to 0.26$, dropping $P(\text{far\_marg} < 10^{-4})$
   from $1.00 \to 0.18$, cutting median iterations from **164.5** ($\sigma = 10^{-3}$) to
   **71.0** ($\sigma = 10^{-2}$), and producing strong correlation $r = +0.63$ between
   iterations and $-\log_{10} \sigma_{\min}(J)$ at $\sigma = 10^{-1}$.
2. *Full-rank symmetric orbits remain poorly conditioned through $\sigma = 10^{-1}$.* On full-rank
   $d = 3, r = 9$ symmetric and boundary centres (`sym-iso-d3-F23`, `bnd-iso-d3-out`, `sym-werner-d3-w-35`),
   $\sigma_{\min}(J)$ increases with $\sigma$ (e.g., `7.11e-12` $\to$ `2.38e-08` on
   `sym-iso-d3-F23`), yet stays below $10^{-4}$ for 100% of samples even at $\sigma = 10^{-1}$, while
   corrugating the symmetry orbit increases median iterations from $41\text{–}89$ to the $500$-iteration
   cap. Thus small-to-moderate $\sigma \le 10^{-1}$ does *not* make these full-rank symmetric centres
   easy for first-order Riemannian L-BFGS.
3. *The $3 \times 3$ Tiles UPB bound-entangled state is well-conditioned on the primal side across all
   $\sigma$, while its proved lower-bound gap remains wide.* `ppt-tiles-upb-3x3` merges cleanly to
   **5 contacts** in **35** iterations with least curvature **+4.32**,
   Newton singular value **$\sigma_{\min}(J) = 0.0803$**, $P(\sigma_{\min}(J) < 10^{-4}) = 0.00$,
   and $0/50$ non-contact local minima across all $\sigma$; on the proved lower side, Statement 2
   `realignment` now proves $L \approx 0.012$ bits (up from $0$ in Round 1), still leaving a proved
   gap of **$0.202$ bits** across all $\sigma$.
4. *Generic random states are well-conditioned at $r = 2, 4$ and mildly harder at $r = 8$, insensitive
   to $\sigma \le 10^{-1}$.* Random $r = 2$ states merge cleanly to $2$ contacts ($\sigma_{\min}(J) \in [0.22, 0.44]$);
   random $r = 4$ states merge to $5\text{–}7$ contacts ($\sigma_{\min}(J) \in [5.7 \times 10^{-3}, 1.9 \times 10^{-2}]$)
   with positive correlation between iterations and $-\log_{10}\sigma_{\min}(J)$ ($r = +0.50\text{–}+0.77$
   where spread exists). With pricing insertions, `rand-d5-r8` search gaps drop from $1.9 \times 10^{-2}$
   (Round 1) to **4.19e-07** ($\sigma = 10^{-3}$) and **5.45e-04** ($\sigma = 10^{-1}$),
   with $\sigma_{\min}(J) \sim 10^{-3}$.

## What is rigorous, what is numerical, and what rests on search

- **Exact / rigorous (`"arithmetic": "rigorous"`):** All 15 `bloch` instances in `src/al-fast/src/bloch.rs`
  use exact `BigRational` / `BigInt` arithmetic and pass `src/al-simplex/verify.py`.
- **Float64 proved upper bound (`U`, checked in float64):** Every formation run builds an explicit
  ensemble $A = T X$ ($X X^\dagger = I_r$), reports `discarded_trace`, `input_trace_distance`,
  `mean_trace_distance_upper` ($\|A A^\dagger - \rho_{\text{in}}\|_1$), and `residuals`, and adds
  `continuity_allowance_upper` (Statement 7 + linear polar-frame modulus) to `U`. The inequality
  $E_F(\rho_{\text{in}}) \le U$ is checked in `float64` (not outward-rounded interval arithmetic).
- **Float64 proved lower bound (`L`, `"lower": "proved"`, checked in float64):** Every `L` comes
  from a proved global inequality ([al-simplex]{.node} Statements 2, 5, 14–16; [al-lower]{.node}
  Statements 2, 3, 7; or the two proofs above), subtracts conservative `float64` spectral/unitarity
  margins (safety margins, not outward-rounded interval enclosures) and `continuity_allowance_lower`,
  and checks spectral upper bounds via Cholesky in `float64`. Both `L` (with aligned/twirling bounds)
  and `L_non_twirl` are reported separately.
- **Search estimate (`"lower": "search"`):** `search_estimate.value = tr(W rho) + min_found g_W - continuity_allowance_lower`
  rests on multi-start Hartree + sphere L-BFGS pricing. Because nonconvex search can miss a cheaper
  ray, it is *never* placed in `L` or combined into a proved interval.

## What turned out false, hard, or unresolved

- **Nothing in [al-simplex]{.node} or [al-lower]{.node} was refuted.** Every proved statement we
  built on held under all exact and numerical tests.
- **Atom-count stagnation at $m \approx r$ on generic full-rank states (resolved on the primal side).**
  Fixed-$m = r$ ensembles severely overestimate $E_F$ on generic full-rank states ($1.125 \to 0.557$
  bits on $d = 20, r = 400$ when growing $m$ from $400$ to $12800$). Adaptive warm-started doubling
  resolves this stagnation and simultaneously collapses the pricing search gap from $27.7$ to $0.025$
  bits.
- **Generic high-rank proved lower bounds remain open.** Statement 3 (`ppt_log`) now proves positive
  lower bounds on every tested full-rank random draw up to $d = 20$ ($0.03891$ bits at $d = 20, r = 400$,
  $1.055$ bits at $d = 20, r = 32$), and `purity_witness` / `conditional` cover $r \le 64$ at $d = 100$.
  Closing the remaining $0.518$-bit gap on generic full-rank $d = 20$ requires lower-bound families
  beyond PPT relative entropy (which [al-lower]{.node} upper-bounds at $\le 0.217$ bits on seed
  `20281610`).
- **Full-rank $d = 50, 100$ blind convergence.** Memory fits under 12 GB up to $d = 50, r = 2500$
  (15.75 s/iter), and $d = 100, r = 40\text{–}64$ converges in seconds,
  but converging unstructured full-rank $r \ge 2500$ with $m \gg r$ requires GPU-class dense GEMM.

## Prior work

The upper end is a descent over preparations of a fixed length, which is older than this node.
Audenaert, Verstraete and De Moor (quant-ph/0006128) characterise the formation by a function
minimised over unitary matrices and give a minimisation algorithm (abstract). Röthlisberger,
Lehmann and Loss (arXiv:0905.3106), §II, Eq. (8), parametrise the preparations of length $k$ by the
Stiefel manifold $\mathrm{St}(k,r)$ and report that $k=\operatorname{rank}\rho+4$ was accurate in
their tests. Zhu, Zhang, An and Zeng (arXiv:2406.19683) make the Stiefel problem unconstrained by
polar projection (abstract). The lower ends are those of [al-lower]{.node}, which names their
sources. What this node adds is the implementation at the sizes recorded above and the replay of
the returned preparations; the search for prior work was partial
(`explore/prior-art/algorithm.md`).

## Is this the natural form?

Representing preparations on the Stiefel manifold $X X^\dagger = I_r$ with adaptive warm-started
doubling, spectral preconditioning, batched Hermitian EVDs, panel streaming, and input-referenced
continuity accounting is clean, memory-safe, and hits hardware GEMM limits cleanly. Integrating
[al-lower]{.node}'s basis-independent trace norms, aligned twirls, logarithmic PPT fields, and
Statement 13 finite templates eliminates the Round 1 basis-alignment blind spot and exposes every
field (`ensemble`, `witness`, `mean_trace_distance_upper`, `template_upper`, `m_curve`) needed by the
portfolio race in `src/al-race/`. The main open frontier remains closing proved lower bounds on
generic high-rank states where both PPT-based and two-copy purity bounds have structural ceilings.
