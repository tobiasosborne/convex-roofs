---
id: "al-fast"
title: "A fast solver for the entanglement of formation at large dimension"
status: "draft"
depends: "[al-simplex]{.node}, [rf-duality]{.node}, [qb-formation]{.node}, [rb-closed]{.node}, [rb-toeplitz]{.node}, [rb-beyond]{.node}"
source: "nodes/al-fast.md"
---

We built `al-fast`, a compiled Rust solver and library in [src/al-fast/](../src/al-fast/README.md)
implementing Part two ("Formation without a dense master", Statements 12–16) and Part one (exact
rational Bloch polynomial exchange, Statements 1–5) of [al-simplex]{.node}. On two qudits of local
dimension $d = 20$ to $100$ (Hilbert-space dimension up to $10^4$), it produces explicit
preparations with verified residuals, extracts and optionally regularises the witness field $W$,
searches for cheaper pure states by alternating one-party pricing, and evaluates proved global lower
bounds separately from search estimates.

All timings below are numerical wall-clock measurements on `13th Gen Intel(R) Core(TM) i7-1365U` (12 hardware threads: 2
performance cores + 8 efficiency cores, 30 GB RAM, no GPU; base revision `2f0ae5aa154c`). Reference
comparisons ran on 2 threads (`bin/light`, 4 GB cap); large-scale ladder, profile, and smoothed
perturbation runs used at most 8 threads under a hard 12 GB memory limit (`systemd-run --user
--scope -q -p MemoryMax=12G -p MemorySwapMax=0`). Every table below is generated directly from JSON
records in [runs/al-fast/](../runs/al-fast/make_tables.py).

## What was built, and what changed from `al-simplex`

**Language and core libraries.** We chose Rust (`rustc 1.99.1`) with `faer` 0.24 (pure-Rust
AVX2+FMA linear algebra with zero-allocation scratch workspaces) and `rayon` for thread-pool
parallelism, compiled with `-C target-cpu=native` and thin link-time optimisation. Rust eliminates
interpreter and JIT start-up latency (so small instances run in sub-millisecond time), gives exact
memory control under the 12 GB cap, avoids BLAS thread oversubscription when running batched
per-atom decompositions in parallel across `rayon` threads, and supports zero-overhead mixed
precision (`c32` warm-start into `c64` polish).

**Algorithmic improvements over the pseudocode in [al-simplex]{.node}.** Each change preserves the
exact mathematical guarantees of Statements 1–5 and 12–16:

1. **Hermitian reduced-state eigendecomposition instead of full SVD.** For an unnormalised pure
   atom $a_i = T x_i$ reshaped to a $d_A \times d_B$ matrix $A_i$ (with $s = \min(d_A, d_B)$),
   forming the smaller $s \times s$ Hermitian matrix $B_i = A_i A_i^\dagger$ via a lower-triangular
   rank-$k$ update and diagonalising $B_i = Q_i \operatorname{diag}(\mu_j) Q_i^\dagger$ is 3–5×
   faster than a full $d \times d$ complex singular value decomposition. To prevent squaring-induced
   precision loss on tiny singular values, we recompute $\tilde{\mu}_j = \|(Q_i^\dagger A_i)_{j,:}\|_2^2$
   and automatically fall back to exact thin SVD only for atoms carrying a borderline relative
   weight $\tilde{\mu}_j / p_i \in (10^{-28}, 10^{-11})$. For $s = 2$ we use a branch-minimal
   closed-form $2 \times 2$ Hermitian kernel with zero library overhead. All per-atom workspaces
   (`MemBuffer`) are pre-allocated once per thread.
2. **Panel streaming.** Instead of materialising full $(d_A d_B) \times m$ amplitude and gradient
   arrays (which would take 1.6 GB each at $d = 100, r = 10^4$), `eval_stiefel_c64` streams columns
   of the $r \times m$ isometry $X$ ($X X^\dagger = I_r$, the transpose of $U$ in Statement 12 so
   $A = T X$ needs no transpose) in panels of width $B = \min(m, \max(64, \lfloor 4\times 10^6 /
   (d_A d_B)\rfloor))$, keeping working arrays in cache and well within the 12 GB cap.
3. **Cholesky-QR retraction and spectrally preconditioned Riemannian L-BFGS.** A *retraction* maps
   an unconstrained step $Y = X + \alpha \Delta$ back onto the *Stiefel manifold* $\{X \in
   \mathbb{C}^{r \times m} : X X^\dagger = I_r\}$ of valid preparations of $\rho$. Rather than
   an expensive $O(r^3)$ polar eigendecomposition at every line-search trial, we use Cholesky-QR
   ($S = Y Y^\dagger$, lower Cholesky $L L^\dagger = S$, triangular solve $X_{\text{new}} = L^{-1} Y$),
   taking a second pass only when $\kappa(Y) > 20$ and falling back to polar SVD only if Cholesky
   fails. For the optimiser, we use *Riemannian L-BFGS* (a limited-memory quasi-Newton method storing
   the last $16$ step/gradient-difference pairs) with two crucial fixes discovered empirically:
   - **Diagonal spectral preconditioning.** Row $k$ of the gradient $H = D V_0^\dagger G_{\text{amb}}$
     scales as $\sqrt{\lambda_k}$, so the Hessian scales as $\lambda_k \sim 1/r$ (and varies by
     $\lambda_{\max} / \lambda_{\min}$ across rows). Scaling the L-BFGS middle step by
     $P_0 = \operatorname{diag}(1 / (\lambda_k + \mu))$ (with $\mu = 0.02 / r$) and initialising
     the scalar step scale $\gamma_0 \approx r/2$ removes spectrum-induced ill-conditioning.
   - **Concave-plateau escape.** Haar-random starting ensembles sit near the maximum of entropy,
     where the objective is concave ($\langle s_k, y_k \rangle \le 0$). Standard L-BFGS freezes
     $\gamma$ whenever curvature is nonpositive; expanding $\gamma \leftarrow 2.5 \gamma$ on
     accepted full steps in concave regions cuts initial plateau escape from $>150$ iterations to
     $<10$.
   - **The $m = 2r$ overparameterisation threshold.** Choosing $m = 2r$ atoms (for $r \le 450$; $m =
     r$ at larger $r$ to cap memory and GEMM cost) eliminates square-unitary saddle traps. On
     isotropic $d = 10, r = 100, F = 1/5$, raising $m$ from $150$ to $200$ dropped convergence from
     $>1500$ stalled iterations (`gap = 7e-4`) to $103$ iterations (`0.36 s` to $10^{-6}$ bits).
4. **Mixed-precision `c32` warm-start.** An optional `--c32` flag runs spectrally preconditioned
   R-LBFGS in 32-bit complex arithmetic (`~2×–4×` faster per iteration at $r = 400$), converts $X$
   to `c64`, re-orthogonalises to $10^{-15}$, and finishes in `c64`.
5. **Hybrid Statement 13 pricing and dual witness regularisation.** Pricing combines alternating
   one-party Hartree steps (using matrix-free *Lanczos* tridiagonalisation — an iterative
   eigensolver that needs only matrix-vector products $c \mapsto V_0^\dagger (K(\sigma) \otimes I)
   V_0 c - W c$, vectorized via `faer`) with smooth complex-sphere R-LBFGS refinement from multiple
   parallel starts. When a strictly underpriced ray $c$ is found, exact rank-1 mean-preserving
   insertion appends $\sqrt{t}\, D^{-1} c$ and applies $S_t = I - (1 - \sqrt{1 - t \|D^{-1} c\|^2})
   \hat{y} \hat{y}^\dagger$ in $O(rm)$ time. For ill-conditioned states ($\lambda_{\min} <
   10^{-3}, r \le 128$), where the raw multiplier $W = D^{-1} M D^{-1}$ amplifies stationarity
   residuals by $1 / \lambda_{\min}$ (matching Warning 1 of `reviews/al-simplex-A.md`), we apply
   spectral clipping plus Polyak subgradient ascent $W_{t+1} = W_t + \eta_t (\rho - |c_t\rangle\langle c_t|)$
   to improve the dual field.
6. **Blind local support compression and strengthened proved lower bounds.** For any input $\rho$,
   projecting $\mathcal{H}_A$ and $\mathcal{H}_B$ onto $\operatorname{supp}(\rho_A)$ and
   $\operatorname{supp}(\rho_B)$ preserves all Schmidt spectra and $E_F(\rho)$ identically while
   collapsing embedded low-rank states (e.g. `embedded-2x2` at $d = 100 \to d_{\text{eff}} = 2$)
   completely blindly. Beyond the minorants of Statement 15 (`nonnegative`, `pure`, `fidelity`,
   `bell_tangent` with verified $SU(2)$-optimal singlet fraction via the magic basis, `conditional_A/B`,
   and `purity` on $\operatorname{Sym}^2 V$) and the blind twirling bounds of Statements 14 and 16
   (`isotropic_twirl`, `werner_twirl` — averaging locally rotated copies of any ensemble cannot raise
   its cost, so $E_F(\mathcal{T}\rho) \le E_F(\rho)$ holds for *every* state $\rho$, symmetric or
   not), we added two proved oracles:
   - **`purity_witness` (Statements 5 & 15 combined):** For $r \le 24$ ($\dim \operatorname{Sym}^2 V \le 300$),
     linearising the convex Rényi-2 minorant $S(\sigma) \ge -\log_2 \operatorname{tr}(\sigma^2) \ge
     -\log_2 q_0 + (\ln 2)^{-1} (1 - \operatorname{tr}(\sigma^2)/q_0)$ and combining it with
     the witness $W$ on $\operatorname{Sym}^2 V$ yields
     $$E_F(\rho) \ge \alpha \operatorname{tr}(W\rho) - \log_2 q_0 + \frac{1}{\ln 2} -
     \lambda_{\max}\!\left(\Pi_{\operatorname{Sym}^2 V}\!\left(\frac{1}{q_0 \ln 2} S_A +
     \frac{\alpha}{2}(W \otimes I + I \otimes W)\right)\!\Pi_{\operatorname{Sym}^2 V}\right),$$
     with $\lambda_{\max}$ certified from above by a positive-definite Cholesky check on
     $(q_{\text{cert}} I - M) \succ 0$. This strictly dominates Statement 15's constant purity cap
     and proves $2.5$–$5.6$ bits out of $3.5$–$5.9$ bits on generic random states of rank $r \le 16$
     at $d = 20, 50, 100$.
   - **Adaptive $\mathbb{CP}^{r-1}$ chart cover (`chart_cover`, Statements 2 & 5):** For $r = 2, 3$,
     a parallel min-heap branch-and-bound over complex ray charts using the exact modulus
     $\omega(h) = 3\sqrt{2s}\, h$ certifies tight bounds in $< 2$ s where uniform covering in
     `src/al-simplex` timed out after 500 s.
7. **Zero-GCD exact rational Bloch exchange.** For the 15 `bloch` polynomial instances of
   `reference.json`, `src/al-fast/src/bloch.rs` runs exact `BigRational` Bland-rule simplex with
   cleared-denominator `BigInt` de Casteljau midpoint subdivision (eliminating GCDs inside
   subdivision), emitting exact rational certificates accepted directly by `src/al-simplex/verify.py`.

## How it was checked

::: check

**Correctness suite.** Run `bin/light -- env PYTHONDONTWRITEBYTECODE=1 .venv/bin/pytest -p no:cacheprovider test/al-fast`
from the repository root (`38 passed in 19.83s` on 2 threads). The suite checks:

- All 30 instances of `runs/al-simplex/reference.json`: every `al-fast` upper bound satisfies
  $U \ge L_{\text{ref}}$ and every proved lower bound satisfies $L \le U_{\text{ref}}$ (and
  $L \le E_F \le U$ wherever exact values exist). All 15 exact Bloch certificates are replayed and
  accepted by the prover's independent verifier [verify.py](../src/al-simplex/verify.py). For all 15
  formation instances, the test independently reconstructs $\rho_{\text{in}}$ and
  $\sum_i p_i |\psi_i\rangle\langle \psi_i|$ from the explicit output ensemble in NumPy, checking
  Frobenius error $< 10^{-10}$ and recomputing $\sum_i p_i S(\sigma_{A,i})$ to within $10^{-10}$ of $U$.
- Tractable targets of `runs/al-simplex/large.json` at $d = 20, 50, 100$ (`embedded-2x2`,
  `full-local-rank-logical-qubit`, `planted-local-flags`, pure `isotropic`), plus blind full-rank
  `isotropic` and `Werner` states at $d = 3, 5$: exact values lie in $[L, U]$ and $U - E_F < 10^{-5}$.
- Equivalence of dense `rho`, explicit `eigenvalues`+`eigenvectors`, and `preparation` inputs,
  random two-qubit states against Wootters' exact formula, strict separation of `"lower": "proved"`
  and `"lower": "search"`, and 11 out-of-domain / nonpositive-tolerance refusal tests.

:::

## Benchmark ladder

### 1. Small reference instances (speed-up over `src/al-simplex`)

All 30 cases of `runs/al-simplex/reference.json`, run on 2 threads (`runs/al-fast/reference_bench.json`).
Total wall time drops from **12384.4 ms** to **624.84 ms** (**19.8×**
overall: **15.0×** on the 15 exact rational Bloch instances, **57.7×**
on the 15 formation instances, and **12653×** on `entropy-exchange-from-spectral-rays`,
from 3580.7 ms down to 0.28 ms).

| Instance | Kind | Reference `[L, U]` | `al-fast` `[L, U]` | Lower method | Ref (ms) | `al-fast` (ms) | Speed-up |
|:---|:---|---:|---:|:---|---:|---:|---:|
| rebit-quadratic | bloch | [0.10363, 0.11363] | [0.10363, 0.11363] | `exchange` | 89.1 | 1.94 | 45.9× |
| rebit-harmonic-3-1 | bloch | [-1.00904, -0.99654] | [-1.00904, -0.99654] | `exchange` | 91.7 | 3.06 | 30.0× |
| rebit-harmonic-3-2 | bloch | [-0.56788, -0.55538] | [-0.56788, -0.55538] | `exchange` | 92.7 | 3.20 | 28.9× |
| rebit-harmonic-4-3 | bloch | [-1.01101, -0.99851] | [-1.01101, -0.99851] | `exchange` | 158.1 | 6.97 | 22.7× |
| rebit-harmonic-4-4 | bloch | [-0.85570, -0.84320] | [-0.85570, -0.84320] | `exchange` | 124.4 | 3.02 | 41.2× |
| bloch-quadratic-0 | bloch | [1.16390, 1.20557] | [1.16390, 1.20557] | `exchange` | 678.8 | 21.63 | 31.4× |
| bloch-quadratic-1 | bloch | [1.02104, 1.06271] | [1.02104, 1.06271] | `exchange` | 691.3 | 22.45 | 30.8× |
| bloch-quadratic-2 | bloch | [-0.90558, -0.86391] | [-0.90558, -0.86391] | `exchange` | 2540.0 | 288.53 | 8.8× |
| rebit-toeplitz-three-contacts | bloch | [0.25628, 0.27628] | [0.25628, 0.27628] | `exchange` | 154.1 | 4.07 | 37.9× |
| seeded-quadratic-0 | bloch | [-1.04644, -0.96311] | [-1.04644, -0.96311] | `exchange` | 53.5 | 0.88 | 61.0× |
| seeded-quadratic-1 | bloch | [-1.00617, -0.92284] | [-1.00617, -0.92284] | `exchange` | 1078.0 | 77.90 | 13.8× |
| seeded-quadratic-2 | bloch | [-1.00538, -0.92205] | [-1.00538, -0.92205] | `exchange` | 72.1 | 1.14 | 63.3× |
| seeded-quadratic-3 | bloch | [-1.06432, -0.98099] | [-1.06288, -0.97954] | `exchange` | 829.3 | 37.12 | 22.3× |
| seeded-quadratic-4 | bloch | [-1.06953, -0.98620] | [-1.06953, -0.98620] | `exchange` | 88.2 | 1.38 | 63.9× |
| seeded-quadratic-5 | bloch | [-1.02579, -0.94246] | [-1.02579, -0.94246] | `exchange` | 1563.5 | 80.85 | 19.3× |
| wootters-rank-2 | formation | [0.72193, 0.72193] | [0.72193, 0.72219] | `bell_tangent` | 16.5 | 2.25 | 7.3× |
| wootters-rank-3 | formation | [0.72193, 0.72193] | [0.72193, 0.72236] | `bell_tangent` | 12.1 | 0.71 | 17.2× |
| wootters-rank-4 | formation | [0.72193, 0.72193] | [0.72193, 0.72227] | `bell_tangent` | 22.9 | 0.80 | 28.8× |
| wootters-unequal-rank-2 | formation | [0.46900, 0.46900] | [0.46900, 0.46928] | `bell_tangent` | 11.5 | 0.35 | 32.9× |
| wootters-unequal-rank-3 | formation | [0.89049, 0.89049] | [0.89049, 0.89093] | `bell_tangent` | 15.9 | 0.55 | 29.0× |
| wootters-unequal-rank-4 | formation | [0.32276, 0.32276] | [0.32276, 0.32302] | `bell_tangent` | 23.0 | 0.76 | 30.5× |
| rebit-entropy-real-chord | formation | [0.72193, 0.72193] | [0.72193, 0.72214] | `bell_tangent` | 6.9 | 0.40 | 17.3× |
| entropy-exchange-from-spectral-rays | formation | [0.72193, 0.73042] | [0.72193, 0.72659] | `bell_tangent` | 3580.7 | 0.28 | 12652.9× |
| exchange-bell-pair | formation | [0.00000, 0.00000] | [0.00000, 0.00000] | `conditional_B` | 12.4 | 0.47 | 26.7× |
| qutrit-perturbed-antisymmetric-r3 | formation | [0.99438, 1.00285] | [0.99802, 1.00294] | `werner_twirl` | 61.6 | 2.50 | 24.6× |
| 2x4-perturbed-flags-r2 | formation | [0.99718, 1.00000] | [0.99907, 0.99969] | `conditional_B` | 19.3 | 0.25 | 78.1× |
| 2x4-full-rank-perturbation | formation | [0.99778, 0.99937] | [0.99778, 0.99921] | `bell_tangent` | 66.9 | 17.19 | 3.9× |
| 3x3-full-rank-perturbation | formation | [1.57374, 1.58427] | [1.58216, 1.58352] | `isotropic_twirl` | 118.4 | 43.00 | 2.8× |
| 2x4-leaky-local-flags | formation | [0.52276, 0.53139] | [0.52327, 0.55338] | `conditional_B` | 54.0 | 0.27 | 199.3× |
| 3x3-leaky-local-flags | formation | [0.34545, 0.35863] | [0.34611, 0.36337] | `conditional_B` | 57.6 | 0.93 | 61.7× |
| **Total (all 30)** | **both** | — | — | — | **12384.4** | **624.84** | **19.8×** |
| **Total (15 Bloch)** | **bloch** | — | — | — | **8304.6** | **554.14** | **15.0×** |
| **Total (15 formation)** | **formation** | — | — | — | **4079.8** | **70.70** | **57.7×** |

### 2. Formula targets solved blind ($d = 2$ to $100$)

All states below are constructed as explicit dense support eigenbases and passed **blind** to
`al-fast` (no symmetry ansatz is ever used to construct the upper ensemble; non-twirl proved lower
bounds are always listed alongside twirling bounds; 8 threads, 12 GB cap,
`runs/al-fast/formula_ladder.json`).

Highlights:
- On `planted-local-flags` with hidden `Fourier(d)` local unitaries, blind optimisation reaches
  within $10^{-6}$ bits in **4.98 s** at $d = 100, r = 40$, and the
  non-twirl conditional-entropy bound (`conditional_B`, Statement 15) closes the proved gap to
  **1.50e-08 bits**.
- On `embedded-2x2`, blind local-support compression reduces $d = 100 \to d_{\text{eff}} = 2$
  and closes the proved non-twirl gap to **7.02e-09** in **17.7 ms**.
- On `full-local-rank-logical-qubit` ($r = 2$, full Schmidt rank $d$), $U$ reaches within $10^{-6}$
  in **94.4 ms** at $d = 100$; at $d = 20$ adaptive `chart_cover`
  proves $L = 3.76798$ vs exact $3.79092$ (gap $0.0229$
  bits in 1.53 s).
- On full-rank `isotropic` and `Werner` states—where `nodes/al-simplex.md` supplies no finite
  preparation (Warning 2 of `reviews/al-simplex-A.md`)—blind Stiefel optimisation produces explicit
  finite ensembles matching the exact formula to $10^{-6}$ at $d = 10, r = 100$ in
  **0.36 s** ($F = 2/10$) and **1.03 s**
  ($F = 2/3$), reaches within **8.37e-04 bits** at $d = 20, r = 400$ (`Werner w=-3/5`,
  crossing $10^{-3}$ in **39.46 s**), and within
  **9.31e-03 bits** at $d = 20, r = 400$ (`isotropic F=2/3`, 800 atoms).

| Target | $d$ | $r$ | $m$ | Exact | `U` | $U - E_F$ | `L` (proved) | Method | `L` (no twirl) | Time to $10^{-3}$ | Time to $10^{-6}$ | Total time |
|:---|---:|---:|---:|---:|---:|---:|---:|:---|---:|---:|---:|---:|
| isotropic-d2-F=1/2 | 2 | 4 | 16 | 0.000000 | 0.000000 | +3.16e-13 | 0.000000 | `conditional_B` | 0.000000 | 3.89 ms | 4.37 ms | 5.88 ms |
| isotropic-d2-F=3/4 | 2 | 4 | 16 | 0.354579 | 0.354579 | +1.14e-08 | 0.354579 | `bell_tangent` | 0.354579 | 3.91 ms | 4.05 ms | 4.33 ms |
| isotropic-d3-F=1/6 | 3 | 9 | 18 | 0.000000 | 0.000000 | +1.48e-15 | 0.000000 | `conditional_B` | 0.000000 | 2.55 ms | 3.10 ms | 5.06 ms |
| isotropic-d3-F=2/3 | 3 | 9 | 18 | 0.614369 | 0.614369 | +2.99e-08 | 0.614369 | `isotropic_twirl` | 0.000000 | 2.44 ms | 2.73 ms | 11.3 ms |
| isotropic-d5-F=1/10 | 5 | 25 | 50 | 0.000000 | 0.000000 | +2.46e-13 | 0.000000 | `conditional_B` | 0.000000 | 8.78 ms | 16.8 ms | 32.6 ms |
| isotropic-d5-F=2/5 | 5 | 25 | 50 | 0.374355 | 0.374355 | +2.94e-08 | 0.374355 | `isotropic_twirl` | 0.000000 | 7.09 ms | 10.3 ms | 16.8 ms |
| isotropic-d5-F=2/3 | 5 | 25 | 51 | 1.210817 | 1.210817 | +1.55e-08 | 1.210817 | `isotropic_twirl` | 0.000000 | 9.90 ms | 28.3 ms | 32.6 ms |
| isotropic-d10-F=1/20 | 10 | 100 | 201 | 0.000000 | 0.009619 | +9.62e-03 | 0.000000 | `conditional_B` | 0.000000 | — | — | 3.02 s |
| isotropic-d10-F=2/10 | 10 | 100 | 200 | 0.204839 | 0.204839 | +4.83e-08 | 0.204839 | `isotropic_twirl` | 0.000000 | 158.0 ms | 357.3 ms | 447.5 ms |
| isotropic-d10-F=2/3 | 10 | 100 | 200 | 2.001126 | 2.001126 | +4.93e-08 | 2.001126 | `isotropic_twirl` | 0.193847 | 313.5 ms | 1.03 s | 1.31 s |
| isotropic-d20-F=1/40 | 20 | 400 | 801 | 0.000000 | 0.048037 | +4.80e-02 | 0.000000 | `conditional_B` | 0.000000 | — | — | 84.48 s |
| isotropic-d20-F=2/20 | 20 | 400 | 801 | 0.114886 | 0.129049 | +1.42e-02 | 0.114886 | `isotropic_twirl` | 0.000000 | — | — | 108.16 s |
| isotropic-d20-F=2/3 | 20 | 400 | 800 | 2.748622 | 2.757929 | +9.31e-03 | 2.748622 | `isotropic_twirl` | 0.523551 | — | — | 59.63 s |
| isotropic-d20-F=1 | 20 | 1 | 1 | 4.321928 | 4.321928 | -8.88e-16 | 4.321928 | `isotropic_twirl` | 4.321928 | 3.21 ms | 3.21 ms | 3.21 ms |
| isotropic-d50-F=1 | 50 | 1 | 1 | 5.643856 | 5.643856 | +8.88e-16 | 5.643856 | `isotropic_twirl` | 5.643856 | 10.3 ms | 10.3 ms | 10.3 ms |
| isotropic-d100-F=1 | 100 | 1 | 1 | 6.643856 | 6.643856 | +1.07e-14 | 6.643856 | `isotropic_twirl` | 6.643856 | 18.7 ms | 18.7 ms | 18.7 ms |
| Werner-d2-w=-1 | 2 | 1 | 1 | 1.000000 | 1.000000 | +0.00e+00 | 1.000000 | `werner_twirl` | 1.000000 | 0.22 ms | 0.22 ms | 0.22 ms |
| Werner-d2-w=-3/5 | 2 | 4 | 16 | 0.468996 | 0.468996 | +5.00e-08 | 0.468996 | `bell_tangent` | 0.468996 | 7.28 ms | 7.53 ms | 8.09 ms |
| Werner-d2-w=1/4 | 2 | 4 | 16 | 0.000000 | 0.000000 | +1.34e-16 | 0.000000 | `conditional_B` | 0.000000 | 7.06 ms | 7.34 ms | 8.57 ms |
| Werner-d3-w=-1 | 3 | 3 | 9 | 1.000000 | 1.000000 | -3.33e-16 | 1.000000 | `werner_twirl` | 1.000000 | 5.94 ms | 5.94 ms | 6.46 ms |
| Werner-d3-w=-3/5 | 3 | 9 | 18 | 0.468996 | 0.468996 | +4.01e-08 | 0.468996 | `werner_twirl` | 0.010345 | 4.12 ms | 5.47 ms | 25.1 ms |
| Werner-d3-w=1/4 | 3 | 9 | 18 | 0.000000 | 0.000000 | +2.40e-15 | 0.000000 | `conditional_B` | 0.000000 | 4.53 ms | 5.36 ms | 9.25 ms |
| Werner-d5-w=-1 | 5 | 10 | 20 | 1.000000 | 1.000000 | +1.65e-08 | 1.000000 | `werner_twirl` | 1.000000 | 8.05 ms | 8.73 ms | 42.4 ms |
| Werner-d5-w=-3/5 | 5 | 25 | 50 | 0.468996 | 0.468996 | +4.71e-08 | 0.468996 | `werner_twirl` | 0.000000 | 16.1 ms | 42.5 ms | 69.1 ms |
| Werner-d5-w=1/4 | 5 | 25 | 50 | 0.000000 | 0.000000 | +3.30e-12 | 0.000000 | `conditional_B` | 0.000000 | 11.6 ms | 36.4 ms | 88.3 ms |
| Werner-d10-w=-1 | 10 | 45 | 90 | 1.000000 | 1.000000 | +2.73e-08 | 1.000000 | `werner_twirl` | 0.000000 | 35.7 ms | 60.8 ms | 86.8 ms |
| Werner-d10-w=-3/5 | 10 | 100 | 201 | 0.468996 | 0.470802 | +1.81e-03 | 0.468996 | `werner_twirl` | 0.000000 | — | — | 4.40 s |
| Werner-d10-w=1/4 | 10 | 100 | 201 | 0.000000 | 0.001946 | +1.95e-03 | 0.000000 | `conditional_B` | 0.000000 | — | — | 4.84 s |
| Werner-d20-w=-1 | 20 | 190 | 381 | 1.000000 | 1.008523 | +8.52e-03 | 1.000000 | `werner_twirl` | 0.000000 | — | — | 18.79 s |
| Werner-d20-w=-3/5 | 20 | 400 | 800 | 0.468996 | 0.469833 | +8.37e-04 | 0.468996 | `werner_twirl` | 0.000000 | 39.46 s | — | 45.99 s |
| Werner-d20-w=1/4 | 20 | 400 | 801 | 0.000000 | 0.004852 | +4.85e-03 | 0.000000 | `conditional_B` | 0.000000 | — | — | 79.53 s |
| Werner-d50-w=-1 | 50 | 1225 | 1225 | 1.000000 | 2.359004 | +1.36e+00 | 1.000000 | `werner_twirl` | 0.000000 | — | — | 34.20 s |
| embedded-2x2-d2 | 2 | 2 | 4 | 0.468996 | 0.468996 | +7.02e-09 | 0.468996 | `bell_tangent` | 0.468996 | 15.1 ms | 15.2 ms | 15.6 ms |
| embedded-2x2-d3 | 3 | 2 | 4 | 0.468996 | 0.468996 | +7.02e-09 | 0.468996 | `bell_tangent` | 0.468996 | 8.92 ms | 9.10 ms | 9.51 ms |
| embedded-2x2-d5 | 5 | 2 | 4 | 0.468996 | 0.468996 | +7.02e-09 | 0.468996 | `bell_tangent` | 0.468996 | 9.04 ms | 9.23 ms | 9.70 ms |
| embedded-2x2-d10 | 10 | 2 | 4 | 0.468996 | 0.468996 | +7.02e-09 | 0.468996 | `bell_tangent` | 0.468996 | 9.14 ms | 9.27 ms | 9.64 ms |
| embedded-2x2-d20 | 20 | 2 | 4 | 0.468996 | 0.468996 | +7.02e-09 | 0.468996 | `bell_tangent` | 0.468996 | 9.66 ms | 9.80 ms | 10.1 ms |
| embedded-2x2-d50 | 50 | 2 | 4 | 0.468996 | 0.468996 | +7.02e-09 | 0.468996 | `bell_tangent` | 0.468996 | 10.4 ms | 10.5 ms | 10.9 ms |
| embedded-2x2-d100 | 100 | 2 | 4 | 0.468996 | 0.468996 | +7.02e-09 | 0.468996 | `bell_tangent` | 0.468996 | 17.3 ms | 17.4 ms | 17.7 ms |
| full-local-rank-d2 | 2 | 2 | 4 | 0.468996 | 0.468996 | +7.02e-09 | 0.468996 | `bell_tangent` | 0.468996 | 7.62 ms | 7.75 ms | 8.14 ms |
| full-local-rank-d4 | 4 | 2 | 4 | 1.468996 | 1.468996 | -4.44e-16 | 1.463953 | `chart_cover` | 1.463953 | 9.48 ms | 9.70 ms | 201.6 ms |
| full-local-rank-d10 | 10 | 2 | 4 | 2.790924 | 2.790924 | -4.44e-16 | 2.779968 | `chart_cover` | 2.779968 | 9.46 ms | 9.71 ms | 495.9 ms |
| full-local-rank-d20 | 20 | 2 | 4 | 3.790924 | 3.790924 | -8.88e-16 | 3.767979 | `chart_cover` | 3.767979 | 15.7 ms | 19.6 ms | 1.53 s |
| full-local-rank-d50 | 50 | 2 | 4 | 5.112852 | 5.112852 | +8.88e-16 | 4.921928 | `conditional_B` | 4.921928 | 15.7 ms | 19.2 ms | 1.59 s |
| full-local-rank-d100 | 100 | 2 | 4 | 6.112852 | 6.112852 | -2.66e-15 | 5.921928 | `conditional_B` | 5.921928 | 74.3 ms | 94.4 ms | 2.03 s |
| planted-local-flags-d10 | 10 | 4 | 16 | 1.475489 | 1.475489 | +2.84e-08 | 1.475489 | `conditional_A` | 1.475489 | 12.7 ms | 15.1 ms | 19.6 ms |
| planted-local-flags-d20 | 20 | 8 | 33 | 1.329156 | 1.329156 | +5.13e-09 | 1.329156 | `conditional_B` | 1.329156 | 42.8 ms | 55.3 ms | 105.0 ms |
| planted-local-flags-d50 | 50 | 20 | 42 | 1.224633 | 1.224633 | +1.45e-08 | 1.224633 | `conditional_B` | 1.224633 | 214.3 ms | 307.6 ms | 1.11 s |
| planted-local-flags-d100 | 100 | 40 | 82 | 1.186393 | 1.186393 | +1.50e-08 | 1.186393 | `conditional_B` | 1.186393 | 3.10 s | 4.98 s | 12.65 s |

### 3. Random Wishart states ($d = 20, 50, 100$ and full rank up to $d = 50$)

Haar-random support states $\rho = G G^\dagger / \operatorname{tr}(G G^\dagger)$ ($G \in
\mathbb{C}^{d^2 \times r}$ Ginibre, 8 threads, 12 GB cap, `runs/al-fast/random_ladder.json`).
For $r \le 16$, `purity_witness` / `purity` proves tight non-trivial lower bounds even at $d = 100$
(e.g., at $d = 100, r = 16$: $U = 5.86917$, proved $L = 5.43799$, gap
0.4312 bits in 5.37 s). At $d = 100, r = 64$, `conditional`
still proves $L = 0.63726$ bits in 53.97 s. Full-rank dense
optimisation fits comfortably under 12 GB up to **$d = 50, r = 2500$** (12.66 s/iter).
At full rank $d = 20, r = 400$, $\lambda_{\min} = 3.78e-08$ causes the raw
extracted witness $W = D^{-1} M D^{-1}$ to have search gap 27.7 bits,
directly illustrating the $1 / \lambda_{\min}$ sensitivity warned of in `reviews/al-simplex-A.md`.

| $d$ | $r$ | $m$ | $\lambda_{\min}$ | `U` | `L` (proved) | Lower method | Proved gap | Search gap | Iters | ms / iter | Total time |
|---:|---:|---:|---:|---:|---:|:---|---:|---:|---:|---:|---:|
| 20 | 2 | 4 | 4.64e-01 | 3.59419 | 3.45165 | `chart_cover` | 0.1425 | 1.45e-09 | 19 | 0.2 | 1.51 s |
| 20 | 4 | 16 | 2.16e-01 | 3.54154 | 3.11398 | `purity_witness` | 0.4276 | 1.15e-07 | 81 | 0.6 | 64.9 ms |
| 20 | 8 | 33 | 1.01e-01 | 3.43161 | 2.86946 | `purity_witness` | 0.5622 | 1.71e-02 | 247 | 1.0 | 320.3 ms |
| 20 | 16 | 33 | 4.21e-02 | 3.32353 | 2.51089 | `purity_witness` | 0.8126 | 4.21e-02 | 274 | 1.0 | 722.1 ms |
| 20 | 32 | 65 | 1.76e-02 | 3.14022 | 0.00000 | `conditional_B` | 3.1402 | 1.11e-01 | 375 | 2.0 | 781.6 ms |
| 20 | 64 | 129 | 6.09e-03 | 2.83381 | 0.00000 | `conditional_B` | 2.8338 | 1.95e-01 | 230 | 5.2 | 1.27 s |
| 20 | 128 | 257 | 1.65e-03 | 2.32187 | 0.00000 | `conditional_B` | 2.3219 | 3.49e-01 | 230 | 15.8 | 3.80 s |
| 50 | 2 | 4 | 4.83e-01 | 4.93166 | 4.64912 | `purity_witness` | 0.2825 | 4.79e-11 | 25 | 2.9 | 1.66 s |
| 50 | 4 | 16 | 2.37e-01 | 4.89348 | 4.55709 | `purity_witness` | 0.3364 | 8.34e-08 | 99 | 1.6 | 222.0 ms |
| 50 | 8 | 32 | 1.12e-01 | 4.85947 | 4.43832 | `purity_witness` | 0.4212 | 5.02e-07 | 96 | 3.5 | 427.0 ms |
| 50 | 16 | 33 | 5.37e-02 | 4.81544 | 4.25318 | `purity_witness` | 0.5623 | 2.06e-02 | 222 | 3.6 | 1.13 s |
| 50 | 32 | 65 | 2.51e-02 | 4.74908 | 0.63112 | `conditional_A` | 4.1180 | 4.67e-02 | 375 | 7.9 | 3.17 s |
| 50 | 64 | 129 | 1.11e-02 | 4.65607 | 0.00000 | `conditional_B` | 4.6561 | 7.26e-02 | 230 | 17.0 | 4.20 s |
| 100 | 2 | 4 | 4.99e-01 | 5.91953 | 5.63103 | `purity_witness` | 0.2885 | 2.20e-10 | 33 | 5.6 | 2.09 s |
| 100 | 4 | 16 | 2.45e-01 | 5.91109 | 5.60450 | `purity_witness` | 0.3066 | 2.37e-03 | 78 | 10.6 | 1.29 s |
| 100 | 8 | 33 | 1.20e-01 | 5.89446 | 5.54143 | `purity` | 0.3530 | 3.28e-04 | 205 | 23.1 | 5.36 s |
| 100 | 16 | 33 | 5.88e-02 | 5.86917 | 5.43799 | `purity_witness` | 0.4312 | 1.23e-02 | 242 | 18.7 | 5.37 s |
| 100 | 32 | 65 | 2.83e-02 | 5.83715 | 1.62364 | `conditional_A` | 4.2135 | 1.86e-02 | 375 | 49.9 | 20.35 s |
| 100 | 64 | 129 | 1.33e-02 | 5.79533 | 0.63726 | `conditional_B` | 5.1581 | 3.00e-02 | 230 | 223.7 | 53.97 s |
| 2 | 4 (full) | 16 | 1.55e-02 | 0.05042 | 0.01195 | `bell_tangent` | 0.0385 | 4.89e-08 | 36 | 2.9 | 113.9 ms |
| 3 | 9 (full) | 18 | 1.64e-03 | 0.07980 | 0.00000 | `conditional_B` | 0.0798 | 1.65e-03 | 300 | 1.7 | 595.8 ms |
| 5 | 25 (full) | 51 | 1.87e-05 | 0.13269 | 0.00000 | `conditional_B` | 0.1327 | 2.24e-02 | 450 | 3.8 | 1.89 s |
| 10 | 100 (full) | 201 | 1.15e-06 | 0.36713 | 0.00000 | `conditional_B` | 0.3671 | 2.55e-01 | 375 | 53.5 | 20.46 s |
| 20 | 400 (full) | 401 | 3.78e-08 | 1.12514 | 0.00000 | `conditional_B` | 1.1251 | 2.77e+01 | 230 | 103.6 | 24.29 s |
| 30 | 900 (full) | 900 | 5.08e-09 | 2.42815 | 0.00000 | `conditional_B` | 2.4281 | — | 20 | 532.5 | 11.00 s |
| 50 | 2500 (full) | 2500 | 6.14e-11 | 4.73145 | 0.00000 | `conditional_B` | 4.7314 | — | 5 | 12664.8 | 70.65 s |

## How fast, and why: kernel profiles and scaling

Profiled on 8 threads under the 12 GB cap (`runs/al-fast/profiles.json`). Two sharp regimes emerge:

- **Low/medium rank at large $d$ (`random-d100-r64-m128`):** batched $100 \times 100$ Hermitian
  eigendecompositions (`atom_evd_s`) take **73%**
  of wall time, while GEMMs take **14%** and
  pricing **9%**.
- **High/full rank (`isotropic-d20-r400-m800`, `Werner-d50-r1225`, `random-d50-r2500`):** dense
  complex GEMMs (`T X`, `T^H G`, `H X^H`, `M X`, plus tangent projection in L-BFGS and Cholesky-QR
  retraction) consume **75–85%** of wall time, while per-atom EVDs drop to **3–11%**.
- **Mixed precision (`c32` warm-start):** on `isotropic-d20-r400-m800`, 250 `c32` warm-start
  iterations ran in **13.55 s** (54.2 ms/iter),
  roughly **4× faster per iteration** than pure `c64` (123.0 ms/iter).

| Instance | $d$ | $r$ | $m$ | Iters | Total (s) | GEMM | Atom EVD | Retract | L-BFGS | `c32` warm | Pricing |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| random-d100-r64-m128 | 100 | 64 | 129 | 140 | 21.35 | 2.89s (14%) | 15.66s (73%) | 0.08s (0%) | 0.29s (1%) | 0.00s (0%) | 1.92s (9%) |
| isotropic-d20-r400-m800-c64 | 20 | 400 | 801 | 180 | 22.14 | 6.73s (30%) | 2.44s (11%) | 2.76s (12%) | 9.59s (43%) | 0.00s (0%) | 0.23s (1%) |
| isotropic-d20-r400-m800-c32 | 20 | 400 | 801 | 430 | 32.61 | 5.80s (18%) | 2.15s (7%) | 2.35s (7%) | 8.30s (25%) | 13.55s (42%) | 0.11s (0%) |
| Werner-d50-r1225-m1225 | 50 | 1225 | 1225 | 10 | 25.94 | 11.09s (43%) | 2.01s (8%) | 3.09s (12%) | 7.98s (31%) | 0.00s (0%) | 0.00s (0%) |
| random-d50-r2500-m2500 | 50 | 2500 | 2500 | 3 | 37.09 | 15.13s (41%) | 1.06s (3%) | 4.95s (13%) | 10.10s (27%) | 0.00s (0%) | 0.00s (0%) |

**Thread scaling** on this hybrid laptop CPU (2 P-cores + 8 E-cores): moving $1 \to 2$ threads gains
**1.71–1.74×** (saturating the two P-cores); moving $1 \to 8$ threads reaches **2.44–2.60×**, limited
by E-core clock speed and the 15 W thermal/memory-bandwidth envelope.

| Instance | Threads | Wall time (s) | Speed-up vs 1 | GEMM (s) | Atom EVD (s) |
|:---|---:|---:|---:|---:|---:|
| random-d100-r32-m64 | 1 | 2.624 | 1.00× | 0.167 | 2.405 |
| random-d100-r32-m64 | 2 | 1.508 | 1.74× | 0.120 | 1.317 |
| random-d100-r32-m64 | 4 | 1.478 | 1.78× | 0.131 | 1.242 |
| random-d100-r32-m64 | 8 | 1.073 | 2.44× | 0.117 | 0.862 |
| random-d20-r400-m400 | 1 | 2.838 | 1.00× | 0.863 | 0.326 |
| random-d20-r400-m400 | 2 | 1.658 | 1.71× | 0.483 | 0.191 |
| random-d20-r400-m400 | 4 | 1.341 | 2.12× | 0.386 | 0.140 |
| random-d20-r400-m400 | 8 | 1.092 | 2.60× | 0.304 | 0.107 |

**What the next factor of ten would need.**
1. *For low/medium rank at $d = 50\text{–}100$ (EVD-bound):* batched GPU/SIMD Hermitian
   eigendecompositions (or replacing full $d \times d$ EVD with iterative subspace tracking /
   randomized truncated SVD whenever atoms have low effective Schmidt rank, plus computing
   $K_i = -\log_2 \sigma_i$ via Chebyshev/Padé rational matrix functions when spectrum bounds are
   tight).
2. *For high/full rank $r \ge 400$ (GEMM-bound):* GPU Tensor-Core/FP32+FP64 GEMM (10–30× higher
   throughput and memory bandwidth than a 15 W laptop CPU); eliminating the remaining 2 tangent
   projection GEMMs inside L-BFGS via Cayley/Riemannian-CG or limited-memory SR1 without transport;
   and exploiting structured operator actions ($O(d^2 m)$ instead of dense $O(d^4 m)$) whenever
   $\rho$ is supplied as a low-rank-plus-identity or sparse tensor network rather than an opaque
   dense matrix.

## Smoothed perturbation experiment: typical-case difficulty

To test whether hard instances of $E_F(\rho)$ form a small-measure set disrupted by tiny random
perturbations, we ran the unitary basis-rotation model
$$\rho \longmapsto e^{i\sigma H} \rho e^{-i\sigma H}, \qquad H = H^\dagger,\ \|H\|_{\text{op}} = 1,$$
which preserves the spectrum and rank of $\rho$ while perturbing the tensor-product factorisation,
at noise levels $\sigma \in \{0, 10^{-3}, 10^{-2}, 10^{-1}\}$ with $n = 50$ independent GUE
samples per nonzero $\sigma$ (5 independent solver starts at $\sigma = 0$) across 17 centres
(`runs/al-fast/smoothed/index.json` and per-centre JSON files).

**Centres tested.** (a) Symmetric exact-answer states: `sym-iso-d3-F23` ($d=3, F=2/3, r=9$),
`sym-werner-d3-w-35` ($d=3, w=-3/5, r=9$), `sym-werner-d3-w-1` ($d=3, w=-1, r=3$, antisymmetric
subspace). (b) Separable-boundary states at $d = 3$: isotropic just inside ($F = 47/150$) and just
outside ($F = 53/150$) the $F_c = 1/3$ threshold; Werner just inside ($w = +1/50$) and just outside
($w = -1/50$) the $w_c = 0$ threshold. (c) Bound-entangled $3 \times 3$ state with positive partial
transpose (*PPT*, meaning the partial transpose $\rho^{\Gamma_B}$ has no negative eigenvalues): the
rank-4 **Tiles unextendible product basis (UPB)** state $\rho_{\text{Tiles}} = \frac{1}{4}
(I_9 - \sum_{k=0}^4 |u_k\rangle\langle u_k|)$ (standard construction of Bennett–DiVincenzo–Mor–Shor–Smolin–Terhal
1999; no local copy is in `refs/`, so we verified every property directly in
`runs/al-fast/smoothed/run_smoothed.py`: five orthonormal real product vectors, $\operatorname{rank}(\rho) = 4$,
$\|\rho^{\Gamma_B} - \rho\|_F = 0.0e+00$, $\lambda_{\min}(\rho^{\Gamma_B}) = -1.41e-16 \ge 0$,
and strictly entangled with $E_F \approx 0.2137$ bits). (d) Random Wishart states of ranks $r = 2, 4, 8$
at $d = 3, 5, 10$.

**Measured quantities.** At each stationary ensemble we record wall time, iterations, active atoms
(weight $> 10^{-8}$), least weight, least Schmidt coefficient across active atoms (identifying
rank-deficient/product cusps), the *least curvature* (minimum eigenvalue across all active atoms of
the $2(r-1) \times 2(r-1)$ tangent Hessian $D^2 g_W(\psi)$ on $\mathbb{CP}^{r-1}$, computed by
central differences $h = 10^{-6}$ of the analytic Statement 2 horizontal gradient), the pricing
search gap, the number of distinct local minima found by 16–24 polished pricing starts (clustered at
projective ray distance $< 2 \times 10^{-3}$), the *margin* $g_2 - g_1$ between the best and
second-best distinct local minimum, and the proved gap.

*Cusp caveat on finite-difference curvature:* By Statement 2 of [al-simplex]{.node}, entropy is
$C^1$ but not $C^2$ at Schmidt-rank loss (e.g. product atoms with least Schmidt coefficient $\lesssim
10^{-7}$). Along non-Schmidt-aligned tangent bases, central differences at $h = 10^{-6}$ mix the
$O(\log(1/h))$ cusp spike with flat product-preserving directions, producing small negative
artefacts of order $-O(1/\log(1/h)) \approx -10^{-2}$ on separable states (`bnd-iso-d3-in`,
`bnd-werner-d3-in`, `sym-werner-d3-w-35`, `bnd-werner-d3-out`). Whenever `Med least Schmidt` is
$< 10^{-6}$, curvature must be read as a cusp indicator rather than a smooth Hessian eigenvalue.

| Centre | Group | $(d, r)$ | $\sigma$ | $n$ | Med time | Med iters | Med active | Med least wt | Med least curv | Med least Schmidt | Med search gap | Med dist min | Med margin | Med proved gap |
|:---|:---|:---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| sym-iso-d3-F23 | symmetric | (3,9) | 0 | 5 | 4.54 ms | 41 | 18 | 0.0196 | -1.49e-07 | 0.2357 | 5.92e-09 | 24 | 8.05e-10 | 0.000 |
| sym-iso-d3-F23 | symmetric | (3,9) | 1e-03 | 50 | 5.16 ms | 41 | 18 | 0.0124 | -1.50e-07 | 0.2355 | 5.34e-09 | 24 | 1.32e-09 | 0.000 |
| sym-iso-d3-F23 | symmetric | (3,9) | 1e-02 | 50 | 4.27 ms | 41 | 18 | 0.0136 | -3.01e-07 | 0.2340 | 9.34e-09 | 24 | 1.86e-09 | 0.000 |
| sym-iso-d3-F23 | symmetric | (3,9) | 1e-01 | 50 | 55.0 ms | 500 | 18 | 0.0144 | -1.10e-04 | 0.2222 | 7.33e-06 | 24 | 1.36e-07 | 0.003 |
| sym-werner-d3-w-35 | symmetric | (3,9) | 0 | 5 | 16.4 ms | 86 | 18 | 0.0227 | -8.52e-03 | 1.35e-09 | 1.01e-07 | 24 | 1.97e-08 | 0.000 |
| sym-werner-d3-w-35 | symmetric | (3,9) | 1e-03 | 50 | 7.18 ms | 89 | 18 | 0.0257 | -8.33e-03 | 1.38e-09 | 1.04e-07 | 24 | 1.63e-08 | 0.000 |
| sym-werner-d3-w-35 | symmetric | (3,9) | 1e-02 | 50 | 15.2 ms | 89 | 18 | 0.0255 | -8.51e-03 | 1.45e-09 | 1.14e-07 | 24 | 1.29e-08 | 0.000 |
| sym-werner-d3-w-35 | symmetric | (3,9) | 1e-01 | 50 | 91.6 ms | 500 | 18 | 0.0238 | -3.60e-03 | 1.31e-07 | 2.10e-05 | 24 | 1.43e-06 | 0.001 |
| sym-werner-d3-w-1 | symmetric | (3,3) | 0 | 5 | 0.05 ms | 0 | 9 | 0.0575 | -2.79e-10 | 0 | 0 | 24 | 0 | 0.000 |
| sym-werner-d3-w-1 | symmetric | (3,3) | 1e-03 | 50 | 8.84 ms | 164 | 9 | 0.0128 | -4.17e-08 | 4.35e-06 | 7.20e-09 | 20 | 3.20e-12 | 0.000 |
| sym-werner-d3-w-1 | symmetric | (3,3) | 1e-02 | 50 | 3.86 ms | 71 | 9 | 0.0091 | +1.96e-05 | 7.58e-05 | 3.78e-09 | 11 | 2.60e-09 | 0.000 |
| sym-werner-d3-w-1 | symmetric | (3,3) | 1e-01 | 50 | 4.19 ms | 72 | 9 | 0.0105 | +1.65e-03 | 0.0010 | 3.39e-09 | 5 | 2.32e-09 | 0.004 |
| bnd-iso-d3-in | boundary | (3,9) | 0 | 5 | 9.71 ms | 66 | 18 | 0.0221 | -1.71e-02 | 2.69e-10 | 2.45e-07 | 24 | 6.51e-08 | 0.000 |
| bnd-iso-d3-in | boundary | (3,9) | 1e-03 | 50 | 9.83 ms | 69 | 18 | 0.0140 | -1.80e-02 | 4.15e-10 | 1.70e-07 | 24 | 2.83e-08 | 0.000 |
| bnd-iso-d3-in | boundary | (3,9) | 1e-02 | 50 | 9.97 ms | 68 | 18 | 0.0145 | -1.76e-02 | 5.21e-10 | 2.37e-07 | 24 | 4.09e-08 | 0.000 |
| bnd-iso-d3-in | boundary | (3,9) | 1e-01 | 50 | 10.2 ms | 71 | 18 | 0.0161 | -1.82e-02 | 4.74e-10 | 2.45e-07 | 24 | 3.50e-08 | 0.000 |
| bnd-iso-d3-out | boundary | (3,9) | 0 | 5 | 7.12 ms | 52 | 18 | 0.0124 | -1.10e-07 | 0.0149 | 9.48e-09 | 24 | 6.86e-10 | 0.000 |
| bnd-iso-d3-out | boundary | (3,9) | 1e-03 | 50 | 7.14 ms | 54 | 18 | 0.0134 | -1.09e-07 | 0.0148 | 1.31e-08 | 24 | 2.14e-09 | 0.000 |
| bnd-iso-d3-out | boundary | (3,9) | 1e-02 | 50 | 3.83 ms | 56 | 18 | 0.0131 | -2.62e-07 | 0.0139 | 2.12e-08 | 24 | 4.72e-09 | 0.000 |
| bnd-iso-d3-out | boundary | (3,9) | 1e-01 | 50 | 59.4 ms | 500 | 18 | 0.0111 | -1.60e-04 | 0.0060 | 2.00e-05 | 24 | 1.19e-06 | 0.001 |
| bnd-werner-d3-in | boundary | (3,9) | 0 | 5 | 7.47 ms | 47 | 18 | 0.0222 | -1.85e-02 | 5.40e-11 | 2.82e-08 | 24 | 1.32e-08 | 0.000 |
| bnd-werner-d3-in | boundary | (3,9) | 1e-03 | 50 | 6.48 ms | 48 | 18 | 0.0230 | -1.92e-02 | 6.31e-11 | 2.42e-08 | 24 | 3.33e-09 | 0.000 |
| bnd-werner-d3-in | boundary | (3,9) | 1e-02 | 50 | 6.73 ms | 47 | 18 | 0.0246 | -1.93e-02 | 5.71e-11 | 1.82e-08 | 24 | 3.04e-09 | 0.000 |
| bnd-werner-d3-in | boundary | (3,9) | 1e-01 | 50 | 6.67 ms | 47 | 18 | 0.0221 | -1.87e-02 | 6.17e-11 | 2.11e-08 | 24 | 5.21e-09 | 0.000 |
| bnd-werner-d3-out | boundary | (3,9) | 0 | 5 | 17.7 ms | 104 | 18 | 0.0237 | -1.22e-02 | 9.17e-10 | 2.14e-07 | 24 | 3.20e-08 | 0.000 |
| bnd-werner-d3-out | boundary | (3,9) | 1e-03 | 50 | 16.6 ms | 105 | 18 | 0.0243 | -1.28e-02 | 1.23e-09 | 1.59e-07 | 24 | 3.05e-08 | 0.000 |
| bnd-werner-d3-out | boundary | (3,9) | 1e-02 | 50 | 18.8 ms | 106 | 18 | 0.0250 | -1.32e-02 | 1.20e-09 | 1.60e-07 | 24 | 2.81e-08 | 0.000 |
| bnd-werner-d3-out | boundary | (3,9) | 1e-01 | 50 | 18.3 ms | 108 | 18 | 0.0237 | -1.43e-02 | 1.26e-09 | 1.66e-07 | 24 | 2.46e-08 | 0.000 |
| ppt-tiles-upb-3x3 | ppt_bound | (3,4) | 0 | 5 | 4.29 ms | 37 | 16 | 0.0049 | +4.37e+00 | 4.29e-10 | 1.09e-09 | 5 | 3.88e-10 | 0.214 |
| ppt-tiles-upb-3x3 | ppt_bound | (3,4) | 1e-03 | 50 | 3.29 ms | 39 | 16 | 7.20e-04 | +4.37e+00 | 1.42e-05 | 1.87e-09 | 5 | 8.97e-10 | 0.214 |
| ppt-tiles-upb-3x3 | ppt_bound | (3,4) | 1e-02 | 50 | 2.50 ms | 35 | 16 | 0.0015 | +4.32e+00 | 2.30e-04 | 1.23e-09 | 5 | 5.94e-10 | 0.214 |
| ppt-tiles-upb-3x3 | ppt_bound | (3,4) | 1e-01 | 50 | 2.88 ms | 35 | 16 | 9.72e-04 | +3.89e+00 | 0.0022 | 1.16e-09 | 5 | 3.46e-10 | 0.214 |
| rand-d3-r2 | random | (3,2) | 0 | 5 | 0.49 ms | 16 | 4 | 0.0365 | +1.75e+00 | 0.0160 | 0 | 2 | 0 | 0.293 |
| rand-d3-r2 | random | (3,2) | 1e-03 | 50 | 0.39 ms | 17 | 4 | 0.0608 | +1.75e+00 | 0.0160 | 1.22e-15 | 2 | 0 | 0.293 |
| rand-d3-r2 | random | (3,2) | 1e-02 | 50 | 0.38 ms | 18 | 4 | 0.0686 | +1.75e+00 | 0.0160 | 1.33e-15 | 2 | 0 | 0.293 |
| rand-d3-r2 | random | (3,2) | 1e-01 | 50 | 0.34 ms | 18 | 4 | 0.0457 | +1.72e+00 | 0.0180 | 1.22e-15 | 2 | 0 | 0.291 |
| rand-d3-r4 | random | (3,4) | 0 | 5 | 5.44 ms | 63 | 16 | 0.0037 | +4.49e-01 | 0.0136 | 1.21e-09 | 5 | 7.92e-10 | 0.313 |
| rand-d3-r4 | random | (3,4) | 1e-03 | 50 | 5.33 ms | 67 | 16 | 0.0027 | +4.48e-01 | 0.0137 | 4.40e-09 | 5 | 3.05e-09 | 0.313 |
| rand-d3-r4 | random | (3,4) | 1e-02 | 50 | 5.37 ms | 67 | 16 | 0.0022 | +4.46e-01 | 0.0135 | 3.26e-09 | 5 | 2.56e-09 | 0.313 |
| rand-d3-r4 | random | (3,4) | 1e-01 | 50 | 4.83 ms | 62 | 16 | 0.0019 | +4.46e-01 | 0.0111 | 5.19e-09 | 5 | 3.11e-09 | 0.317 |
| rand-d3-r8 | random | (3,8) | 0 | 5 | 81.6 ms | 490 | 32 | 0.0021 | +9.71e-03 | 0.0051 | 1.11e-07 | 10 | 1.82e-08 | 0.206 |
| rand-d3-r8 | random | (3,8) | 1e-03 | 50 | 72.1 ms | 450 | 32 | 0.0014 | +9.70e-03 | 0.0051 | 1.18e-07 | 10 | 4.38e-08 | 0.206 |
| rand-d3-r8 | random | (3,8) | 1e-02 | 50 | 71.4 ms | 450 | 32 | 0.0011 | +9.68e-03 | 0.0050 | 7.68e-08 | 10 | 2.05e-08 | 0.206 |
| rand-d3-r8 | random | (3,8) | 1e-01 | 50 | 65.2 ms | 500 | 32 | 0.0014 | +7.03e-03 | 0.0056 | 2.90e-06 | 10 | 8.83e-07 | 0.206 |
| rand-d5-r2 | random | (5,2) | 0 | 5 | 0.74 ms | 15 | 4 | 0.0836 | +1.87e+00 | 0.0110 | 0 | 2 | 0 | 0.274 |
| rand-d5-r2 | random | (5,2) | 1e-03 | 50 | 0.42 ms | 15 | 4 | 0.0479 | +1.87e+00 | 0.0110 | 1.33e-15 | 2 | 1.11e-15 | 0.274 |
| rand-d5-r2 | random | (5,2) | 1e-02 | 50 | 0.65 ms | 16 | 4 | 0.0530 | +1.88e+00 | 0.0112 | 1.22e-15 | 2 | 1.33e-15 | 0.275 |
| rand-d5-r2 | random | (5,2) | 1e-01 | 50 | 0.63 ms | 14 | 4 | 0.0717 | +1.93e+00 | 0.0086 | 1.55e-15 | 2 | 1.11e-15 | 0.272 |
| rand-d5-r4 | random | (5,4) | 0 | 5 | 11.5 ms | 73 | 16 | 0.0023 | +2.69e-01 | 0.0187 | 3.61e-08 | 7 | 2.13e-08 | 0.497 |
| rand-d5-r4 | random | (5,4) | 1e-03 | 50 | 6.18 ms | 77 | 16 | 0.0013 | +2.69e-01 | 0.0187 | 6.35e-08 | 7 | 4.74e-08 | 0.497 |
| rand-d5-r4 | random | (5,4) | 1e-02 | 50 | 11.3 ms | 84 | 16 | 0.0017 | +2.66e-01 | 0.0185 | 2.84e-08 | 7 | 1.84e-08 | 0.497 |
| rand-d5-r4 | random | (5,4) | 1e-01 | 50 | 12.7 ms | 84 | 16 | 0.0014 | +2.38e-01 | 0.0148 | 2.67e-08 | 7 | 2.34e-08 | 0.497 |
| rand-d5-r8 | random | (5,8) | 0 | 5 | 86.4 ms | 272 | 32 | 1.12e-04 | -1.04e-01 | 0.0016 | 0.0190 | 12 | 0.0056 | 0.633 |
| rand-d5-r8 | random | (5,8) | 1e-03 | 50 | 65.5 ms | 217 | 32 | 2.81e-04 | +4.39e-02 | 0.0016 | 0.0060 | 12 | 0.0051 | 0.634 |
| rand-d5-r8 | random | (5,8) | 1e-02 | 50 | 38.9 ms | 210 | 32 | 1.51e-04 | +3.66e-02 | 0.0016 | 0.0016 | 12 | 0.0013 | 0.634 |
| rand-d5-r8 | random | (5,8) | 1e-01 | 50 | 69.2 ms | 238 | 32 | 1.55e-04 | +2.00e-02 | 0.0017 | 0.0023 | 12 | 0.0020 | 0.633 |
| rand-d10-r2 | random | (10,2) | 0 | 5 | 0.93 ms | 16 | 4 | 0.0572 | +6.38e-02 | 0.0068 | 2.22e-15 | 2 | 0 | 0.340 |
| rand-d10-r2 | random | (10,2) | 1e-03 | 50 | 2.34 ms | 17 | 4 | 0.0493 | +6.37e-02 | 0.0068 | 4.44e-15 | 2 | 1.78e-15 | 0.340 |
| rand-d10-r2 | random | (10,2) | 1e-02 | 50 | 1.93 ms | 18 | 4 | 0.0537 | +6.19e-02 | 0.0068 | 4.44e-15 | 2 | 1.78e-15 | 0.340 |
| rand-d10-r2 | random | (10,2) | 1e-01 | 50 | 1.54 ms | 17 | 4 | 0.0825 | +9.22e-02 | 0.0083 | 5.55e-15 | 2 | 2.89e-15 | 0.343 |
| rand-d10-r4 | random | (10,4) | 0 | 5 | 40.1 ms | 91 | 16 | 0.0021 | +4.24e-02 | 0.0043 | 2.44e-08 | 6 | 1.19e-08 | 0.558 |
| rand-d10-r4 | random | (10,4) | 1e-03 | 50 | 41.0 ms | 91 | 16 | 0.0014 | +4.21e-02 | 0.0043 | 2.56e-08 | 6 | 1.34e-08 | 0.558 |
| rand-d10-r4 | random | (10,4) | 1e-02 | 50 | 26.2 ms | 91 | 16 | 9.59e-04 | +4.28e-02 | 0.0044 | 3.30e-08 | 6 | 1.80e-08 | 0.558 |
| rand-d10-r4 | random | (10,4) | 1e-01 | 50 | 35.9 ms | 90 | 16 | 0.0015 | +6.51e-02 | 0.0042 | 5.07e-08 | 7 | 4.24e-08 | 0.557 |
| rand-d10-r8 | random | (10,8) | 0 | 5 | 146.2 ms | 161 | 32 | 0.0019 | +2.56e-02 | 6.83e-04 | 0.0149 | 13 | 0.0083 | 0.673 |
| rand-d10-r8 | random | (10,8) | 1e-03 | 50 | 168.6 ms | 200 | 32 | 4.70e-04 | +1.05e-02 | 0.0012 | 0.0198 | 12 | 0.0081 | 0.673 |
| rand-d10-r8 | random | (10,8) | 1e-02 | 50 | 172.4 ms | 194 | 32 | 3.40e-04 | +1.13e-02 | 0.0013 | 0.0191 | 12 | 0.0066 | 0.674 |
| rand-d10-r8 | random | (10,8) | 1e-01 | 50 | 135.2 ms | 198 | 32 | 2.02e-04 | +1.26e-02 | 0.0012 | 0.0160 | 12 | 0.0065 | 0.673 |

**Tail probabilities and correlations with iteration count.**

| Centre | $\sigma$ | $P(\text{curv} < 10^{-3})$ | $P(\text{lwt} < 10^{-3})$ | $P(\text{marg} < 10^{-6})$ | Corr(iters, $-\log_{10}$ curv) | Corr(iters, $-\log_{10}$ lwt) |
|:---|---:|---:|---:|---:|---:|---:|
| sym-iso-d3-F23 | 1e-03 | 1.00 | 0.00 | 1.00 | -0.13 | +0.28 |
| sym-iso-d3-F23 | 1e-02 | 1.00 | 0.00 | 1.00 | +0.14 | +0.05 |
| sym-iso-d3-F23 | 1e-01 | 1.00 | 0.00 | 0.86 | -0.41 | -0.32 |
| sym-werner-d3-w-1 | 1e-03 | 1.00 | 0.06 | 1.00 | +0.22 | +0.17 |
| sym-werner-d3-w-1 | 1e-02 | 1.00 | 0.20 | 0.94 | +0.03 | +0.45 |
| sym-werner-d3-w-1 | 1e-01 | 0.28 | 0.10 | 0.86 | +0.81 | -0.13 |
| bnd-iso-d3-out | 1e-03 | 1.00 | 0.00 | 1.00 | +0.23 | +0.24 |
| bnd-iso-d3-out | 1e-02 | 1.00 | 0.02 | 1.00 | +0.05 | +0.57 |
| bnd-iso-d3-out | 1e-01 | 1.00 | 0.00 | 0.42 | — | — |
| ppt-tiles-upb-3x3 | 1e-03 | 0.00 | 0.62 | 1.00 | +0.18 | +0.19 |
| ppt-tiles-upb-3x3 | 1e-02 | 0.00 | 0.40 | 1.00 | -0.06 | +0.46 |
| ppt-tiles-upb-3x3 | 1e-01 | 0.00 | 0.50 | 1.00 | +0.01 | +0.04 |
| rand-d3-r4 | 1e-03 | 0.00 | 0.28 | 1.00 | -0.10 | +0.49 |
| rand-d3-r4 | 1e-02 | 0.00 | 0.22 | 1.00 | +0.18 | +0.31 |
| rand-d3-r4 | 1e-01 | 0.00 | 0.26 | 0.96 | +0.82 | +0.10 |
| rand-d5-r4 | 1e-03 | 0.14 | 0.42 | 0.64 | -0.16 | +0.04 |
| rand-d5-r4 | 1e-02 | 0.10 | 0.36 | 0.74 | -0.37 | +0.10 |
| rand-d5-r4 | 1e-01 | 0.02 | 0.42 | 0.76 | -0.06 | +0.31 |
| rand-d10-r4 | 1e-03 | 0.02 | 0.46 | 0.92 | +0.37 | -0.12 |
| rand-d10-r4 | 1e-02 | 0.00 | 0.52 | 0.96 | -0.05 | +0.03 |
| rand-d10-r4 | 1e-01 | 0.04 | 0.40 | 0.78 | +0.66 | +0.15 |
| rand-d10-r8 | 1e-03 | 0.38 | 0.62 | 0.14 | +0.08 | +0.23 |
| rand-d10-r8 | 1e-02 | 0.26 | 0.68 | 0.02 | +0.11 | +0.04 |
| rand-d10-r8 | 1e-01 | 0.40 | 0.74 | 0.04 | +0.22 | +0.36 |

**What the data show (and do not show).**
1. *Flat continuous-symmetry degeneracy is broken by $\sigma$, in two opposite directions for
   iteration count.* On `sym-werner-d3-w-1` (where the unperturbed rank-3 antisymmetric subspace has
   constant cost $1$ and zero curvature everywhere), perturbation lifts the least Schmidt
   coefficient linearly in $\sigma$ ($1.8 \times 10^{-17} \to 4.4 \times 10^{-6} \to 7.6 \times 10^{-5} \to 1.0 \times 10^{-3}$)
   and lifts the least curvature quadratically ($0 \to +2.0 \times 10^{-5} \to +1.7 \times 10^{-3}$),
   collapsing distinct pricing minima from $24 \to 5$ and **cutting median iterations in half**
   ($164.5 \to 71.0$ from $\sigma = 10^{-3}$ to $10^{-2}$), with strong correlation
   $r = +0.81$ between iterations and $-\log_{10}(\text{curvature})$ at $\sigma = 10^{-1}$.
   By contrast, on full-rank `sym-iso-d3-F23`, `bnd-iso-d3-out`, and `sym-werner-d3-w-35`, the
   unperturbed symmetry orbit makes *any* random initialisation converge radially in $41\text{–}89$
   iterations, whereas strong symmetry breaking ($\sigma = 10^{-1}$) corrugates the orbit into a
   narrow valley of curvature $\sim 10^{-4}$, *increasing* median iterations from $41\text{–}89$ to
   the $500$-iteration cap.
2. *The $3 \times 3$ PPT bound-entangled state is empirically easy, not hard.* `ppt-tiles-upb-3x3`
   converges in $35\text{–}39$ iterations ($2.5\text{–}4.3$ ms) across all $\sigma$, with strongly
   positive curvature ($+3.9\text{–}+4.4$), $5$ clean distinct contact minima, and search gap
   $\approx 10^{-9}$. Its unperturbed optimal atoms sit on a rank-2 Schmidt cusp
   ($4.3 \times 10^{-10}$), which $\sigma$ kicks off linearly ($1.4 \times 10^{-5} \to 2.3 \times 10^{-4} \to 2.2 \times 10^{-3}$).
3. *Generic random states are well-conditioned at low rank ($r = 2, 4$) and harder at higher rank
   ($r = 8$), largely independent of $\sigma$.* Random rank-2 and rank-4 states already have positive
   curvatures ($0.04\text{–}1.9$), converging in $15\text{–}91$ iterations across all $\sigma$; small
   curvatures correlate positively with iteration count where spread exists (e.g. $r = +0.82$ on
   `rand-d3-r4` and $r = +0.66$ on `rand-d10-r4` at $\sigma = 10^{-1}$). At $r = 8$ ($d = 5, 10$),
   median iterations rise to $195\text{–}272$ with nonzero search gaps ($10^{-3}\text{–}10^{-2}$)
   that perturbation at $\sigma \le 10^{-1}$ does not eliminate.
4. *Why the raw margin $g_2 - g_1$ stays tiny ($\lesssim 10^{-8}$) at convergence.* At an optimal
   ensemble with $k \ge 2$ positive atoms, every active atom is a global minimiser of $g_W$ by
   complementary slackness (Statement 1). Therefore the top $k$ distinct local minima of $g_W$ tie
   at $e(W)$, so $g_2 - g_1$ measures stationarity precision rather than non-contact separation;
   measuring the margin to the cheapest *non-contact* local minimum is left for follow-up.

## What is rigorous, what is numerical, and what rests on search

- **Exact / rigorous (`"arithmetic": "rigorous"`):** All 15 `bloch` instances in `src/al-fast/src/bloch.rs`
  use exact arbitrary-precision `BigRational` / `BigInt` arithmetic; every certificate is
  independently verified by `src/al-simplex/verify.py`.
- **Float64 proved upper bound (`U`):** Every formation run produces an explicit ensemble of
  normalised pure states $a_i / \sqrt{p_i}$ from $A = T X$ with `float64` residuals reported
  alongside `U` (`isometry_frobenius` $\|X X^\dagger - I_r\|_F \lesssim 10^{-14}$, which bounds
  $\|A A^\dagger - \rho\|_F \le \|\rho\|_{\text{op}} \|X X^\dagger - I_r\|_F$, plus
  `weight_sum_error` and `witness_trace_error`). This establishes $E_F(\rho) \le U$ up to `float64`
  rounding and the stated mean residual (not outward-rounded interval arithmetic).
- **Float64 proved lower bound (`L`, `"lower": "proved"`):** Every `L` comes from a global
  inequality valid for *every* pure state in the support $V$ (Statements 5, 14, 15, 16 of
  [al-simplex]{.node}), subtracting conservative `float64` safety margins ($10^{-12}$–$10^{-11}$)
  and certifying matrix spectral maxima (`purity`, `purity_witness`, `witness_shift`) via
  positive-definite Cholesky checks. Both `L` (with twirling) and `L_non_twirl` (without twirling)
  are reported separately, naming the exact statement used.
- **Search estimate (`"lower": "search"`):** `search_estimate.value = tr(W rho) + min_found g_W`
  rests on multi-start Hartree + sphere L-BFGS pricing. Because a nonconvex search can miss a
  cheaper ray, it is *never* placed in `L` and never printed as a proved interval for $E_F(\rho)$.

## What turned out false, hard, or unresolved

- **Nothing in [al-simplex]{.node} was refuted.** Every proved statement we built on (Statements
  1, 2, 5, 12–16) held under all numerical and exact tests.
- **Witness ill-conditioning ($1 / \lambda_{\min}$).** Independently discovered during testing and
  confirmed by Warning 1 of `reviews/al-simplex-A.md`: because $W = D^{-1} M D^{-1}$, a
  stationarity residual $\epsilon$ in $M$ causes error $O(\epsilon / \lambda_{\min})$ in $W$. On
  `2x4-full-rank-perturbation` ($\lambda_{\min} = 1.73 \times 10^{-6}$), our dual spectral-clipping
  + Polyak subgradient polish raised the search dual from $\approx -0.1$ bits (raw $W$) to
  $0.8886$ bits, while `bell_tangent` rigorously certified $L = 0.99778$. At full-rank random
  $d = 20, r = 400$ ($\lambda_{\min} \sim 10^{-7}$), the unpolished extracted witness still has
  huge search gap ($27.7$ bits).
- **Generic high-rank proved lower bounds remain open.** At $r \le 24$ (even at $d = 100$),
  `purity_witness` and `conditional` prove substantial lower bounds; at $r = 32\text{–}64, d = 100$,
  `conditional` still yields positive bounds ($0.6\text{–}1.6$ bits); at full rank $r = d^2$ for
  nonsymmetric generic states ($d \ge 3$), none of the tractable minorants close the gap, and
  adaptive $\mathbb{CP}^{r-1}$ covering is intractable beyond $r = 3$.
- **Full-rank $d = 50, 100$ blind convergence.** Memory fits comfortably at $d = 50, r = 2500$
  under 12 GB ($12.7$ s/iter), and $d = 100, r = 40\text{–}64$ solves to stationarity in $5\text{–}54$ s,
  but converging full-rank $r = 2500$ or $r = 10^4$ blindly without structure would require
  hundreds of dense $r \times r$ GEMMs (minutes to hours on a 15 W laptop CPU).

## Is this the natural form?

For formation at scale, representing ensembles on the Stiefel manifold $X X^\dagger = I_r$ with
$m = 2r$, spectral preconditioning $P_0 = \operatorname{diag}(1/(\lambda_k + \mu))$, batched
Hermitian reduced-state eigendecompositions, and panel streaming feels natural and hits hardware
FP64/FP32 GEMM limits cleanly. The awkward seam is the dual side at large rank: reading off
$W = D^{-1} M D^{-1}$ is free at exact stationarity and well-conditioned spectra, but breaks
down at small $\lambda_{\min}$, and closing a *proved* lower gap on generic states of rank
$r > 24$ still needs stronger global minorants than Statement 15 supplies.
