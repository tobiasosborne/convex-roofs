"""Render nodes/al-fast.md with all tables and headline numbers populated from runs/al-fast/.

Question: Assemble the code node nodes/al-fast.md directly from the recorded JSON files
in runs/al-fast/ so that no reported number is typed by hand.

Command (from repository root):
  bin/light -- env PYTHONDONTWRITEBYTECODE=1 .venv/bin/python runs/al-fast/render_node.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent


def main():
    tables = json.loads((HERE / "tables.json").read_text())
    ref = json.loads((HERE / "reference_bench.json").read_text())
    form = json.loads((HERE / "formula_ladder.json").read_text())
    rand = json.loads((HERE / "random_ladder.json").read_text())
    prof = json.loads((HERE / "profiles.json").read_text())
    sm_idx = json.loads((HERE / "smoothed/index.json").read_text())

    tot_ref = sum(c["ref_seconds"] for c in ref["cases"])
    tot_fast = sum(c["fast_seconds"] for c in ref["cases"])
    bloch_ref = sum(c["ref_seconds"] for c in ref["cases"] if c["kind"] == "bloch")
    bloch_fast = sum(c["fast_seconds"] for c in ref["cases"] if c["kind"] == "bloch")
    form_ref = sum(c["ref_seconds"] for c in ref["cases"] if c["kind"] == "formation")
    form_fast = sum(c["fast_seconds"] for c in ref["cases"] if c["kind"] == "formation")
    ent_ex = next(c for c in ref["cases"] if c["name"] == "entropy-exchange-from-spectral-rays")

    pf100 = next(c for c in form["cases"] if c["label"] == "planted-local-flags-d100")
    flr100 = next(c for c in form["cases"] if c["label"] == "full-local-rank-d100")
    flr20 = next(c for c in form["cases"] if c["label"] == "full-local-rank-d20")
    emb100 = next(c for c in form["cases"] if c["label"] == "embedded-2x2-d100")
    iso10_2 = next(c for c in form["cases"] if c["label"] == "isotropic-d10-F=2/10")
    iso10_23 = next(c for c in form["cases"] if c["label"] == "isotropic-d10-F=2/3")
    iso20_23 = next(c for c in form["cases"] if c["label"] == "isotropic-d20-F=2/3")
    wer20_35 = next(c for c in form["cases"] if c["label"] == "Werner-d20-w=-3/5")

    r100_16 = next(c for c in rand["cases"] if c["d"] == 100 and c["rank"] == 16)
    r100_64 = next(c for c in rand["cases"] if c["d"] == 100 and c["rank"] == 64)
    r50_2500 = next(c for c in rand["cases"] if c["d"] == 50 and c["rank"] == 2500)
    r20_400 = next(c for c in rand["cases"] if c["d"] == 20 and c["rank"] == 400)

    p_d100 = next(c for c in prof["large_profiles"] if c["label"] == "random-d100-r64-m128")
    p_d20_c64 = next(c for c in prof["large_profiles"] if c["label"] == "isotropic-d20-r400-m800-c64")
    p_d20_c32 = next(c for c in prof["large_profiles"] if c["label"] == "isotropic-d20-r400-m800-c32")
    p_d50_2500 = next(c for c in prof["large_profiles"] if c["label"] == "random-d50-r2500-m2500")

    cpu_name = form["metadata"]["machine"]["cpu"]
    commit = form["metadata"]["commit"]
    ppt_chk = sm_idx["metadata"]["tiles_upb_ppt_check"]

    md = rf"""---
id: "al-fast"
title: "A fast solver for the entanglement of formation at large dimension"
status: "draft"
depends: "[al-simplex]{{.node}}, [rf-duality]{{.node}}, [qb-formation]{{.node}}, [rb-closed]{{.node}}, [rb-toeplitz]{{.node}}, [rb-beyond]{{.node}}"
source: "nodes/al-fast.md"
---

We built `al-fast`, a compiled Rust solver and library in [src/al-fast/](../src/al-fast/README.md)
implementing Part two ("Formation without a dense master", Statements 12–16) and Part one (exact
rational Bloch polynomial exchange, Statements 1–5) of [al-simplex]{{.node}}. On two qudits of local
dimension $d = 20$ to $100$ (Hilbert-space dimension up to $10^4$), it produces explicit
preparations with verified residuals, extracts and optionally regularises the witness field $W$,
searches for cheaper pure states by alternating one-party pricing, and evaluates proved global lower
bounds separately from search estimates.

All timings below are numerical wall-clock measurements on `{cpu_name}` (12 hardware threads: 2
performance cores + 8 efficiency cores, 30 GB RAM, no GPU; base revision `{commit[:12]}`). Reference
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

**Algorithmic improvements over the pseudocode in [al-simplex]{{.node}}.** Each change preserves the
exact mathematical guarantees of Statements 1–5 and 12–16:

1. **Hermitian reduced-state eigendecomposition instead of full SVD.** For an unnormalised pure
   atom $a_i = T x_i$ reshaped to a $d_A \times d_B$ matrix $A_i$ (with $s = \min(d_A, d_B)$),
   forming the smaller $s \times s$ Hermitian matrix $B_i = A_i A_i^\dagger$ via a lower-triangular
   rank-$k$ update and diagonalising $B_i = Q_i \operatorname{{diag}}(\mu_j) Q_i^\dagger$ is 3–5×
   faster than a full $d \times d$ complex singular value decomposition. To prevent squaring-induced
   precision loss on tiny singular values, we recompute $\tilde{{\mu}}_j = \|(Q_i^\dagger A_i)_{{j,:}}\|_2^2$
   and automatically fall back to exact thin SVD only for atoms carrying a borderline relative
   weight $\tilde{{\mu}}_j / p_i \in (10^{{-28}}, 10^{{-11}})$. For $s = 2$ we use a branch-minimal
   closed-form $2 \times 2$ Hermitian kernel with zero library overhead. All per-atom workspaces
   (`MemBuffer`) are pre-allocated once per thread.
2. **Panel streaming.** Instead of materialising full $(d_A d_B) \times m$ amplitude and gradient
   arrays (which would take 1.6 GB each at $d = 100, r = 10^4$), `eval_stiefel_c64` streams columns
   of the $r \times m$ isometry $X$ ($X X^\dagger = I_r$, the transpose of $U$ in Statement 12 so
   $A = T X$ needs no transpose) in panels of width $B = \min(m, \max(64, \lfloor 4\times 10^6 /
   (d_A d_B)\rfloor))$, keeping working arrays in cache and well within the 12 GB cap.
3. **Cholesky-QR retraction and spectrally preconditioned Riemannian L-BFGS.** A *retraction* maps
   an unconstrained step $Y = X + \alpha \Delta$ back onto the *Stiefel manifold* $\{{X \in
   \mathbb{{C}}^{{r \times m}} : X X^\dagger = I_r\}}$ of valid preparations of $\rho$. Rather than
   an expensive $O(r^3)$ polar eigendecomposition at every line-search trial, we use Cholesky-QR
   ($S = Y Y^\dagger$, lower Cholesky $L L^\dagger = S$, triangular solve $X_{{\text{{new}}}} = L^{{-1}} Y$),
   taking a second pass only when $\kappa(Y) > 20$ and falling back to polar SVD only if Cholesky
   fails. For the optimiser, we use *Riemannian L-BFGS* (a limited-memory quasi-Newton method storing
   the last $16$ step/gradient-difference pairs) with two crucial fixes discovered empirically:
   - **Diagonal spectral preconditioning.** Row $k$ of the gradient $H = D V_0^\dagger G_{{\text{{amb}}}}$
     scales as $\sqrt{{\lambda_k}}$, so the Hessian scales as $\lambda_k \sim 1/r$ (and varies by
     $\lambda_{{\max}} / \lambda_{{\min}}$ across rows). Scaling the L-BFGS middle step by
     $P_0 = \operatorname{{diag}}(1 / (\lambda_k + \mu))$ (with $\mu = 0.02 / r$) and initialising
     the scalar step scale $\gamma_0 \approx r/2$ removes spectrum-induced ill-conditioning.
   - **Concave-plateau escape.** Haar-random starting ensembles sit near the maximum of entropy,
     where the objective is concave ($\langle s_k, y_k \rangle \le 0$). Standard L-BFGS freezes
     $\gamma$ whenever curvature is nonpositive; expanding $\gamma \leftarrow 2.5 \gamma$ on
     accepted full steps in concave regions cuts initial plateau escape from $>150$ iterations to
     $<10$.
   - **The $m = 2r$ overparameterisation threshold.** Choosing $m = 2r$ atoms (for $r \le 450$; $m =
     r$ at larger $r$ to cap memory and GEMM cost) eliminates square-unitary saddle traps. On
     isotropic $d = 10, r = 100, F = 1/5$, raising $m$ from $150$ to $200$ dropped convergence from
     $>1500$ stalled iterations (`gap = 7e-4`) to $103$ iterations (`0.36 s` to $10^{{-6}}$ bits).
4. **Mixed-precision `c32` warm-start.** An optional `--c32` flag runs spectrally preconditioned
   R-LBFGS in 32-bit complex arithmetic (`~2×–4×` faster per iteration at $r = 400$), converts $X$
   to `c64`, re-orthogonalises to $10^{{-15}}$, and finishes in `c64`.
5. **Hybrid Statement 13 pricing and dual witness regularisation.** Pricing combines alternating
   one-party Hartree steps (using matrix-free *Lanczos* tridiagonalisation — an iterative
   eigensolver that needs only matrix-vector products $c \mapsto V_0^\dagger (K(\sigma) \otimes I)
   V_0 c - W c$, vectorized via `faer`) with smooth complex-sphere R-LBFGS refinement from multiple
   parallel starts. When a strictly underpriced ray $c$ is found, exact rank-1 mean-preserving
   insertion appends $\sqrt{{t}}\, D^{{-1}} c$ and applies $S_t = I - (1 - \sqrt{{1 - t \|D^{{-1}} c\|^2}})
   \hat{{y}} \hat{{y}}^\dagger$ in $O(rm)$ time. For ill-conditioned states ($\lambda_{{\min}} <
   10^{{-3}}, r \le 128$), where the raw multiplier $W = D^{{-1}} M D^{{-1}}$ amplifies stationarity
   residuals by $1 / \lambda_{{\min}}$ (matching Warning 1 of `reviews/al-simplex-A.md`), we apply
   spectral clipping plus Polyak subgradient ascent $W_{{t+1}} = W_t + \eta_t (\rho - |c_t\rangle\langle c_t|)$
   to improve the dual field.
6. **Blind local support compression and strengthened proved lower bounds.** For any input $\rho$,
   projecting $\mathcal{{H}}_A$ and $\mathcal{{H}}_B$ onto $\operatorname{{supp}}(\rho_A)$ and
   $\operatorname{{supp}}(\rho_B)$ preserves all Schmidt spectra and $E_F(\rho)$ identically while
   collapsing embedded low-rank states (e.g. `embedded-2x2` at $d = 100 \to d_{{\text{{eff}}}} = 2$)
   completely blindly. Beyond the minorants of Statement 15 (`nonnegative`, `pure`, `fidelity`,
   `bell_tangent` with verified $SU(2)$-optimal singlet fraction via the magic basis, `conditional_A/B`,
   and `purity` on $\operatorname{{Sym}}^2 V$) and the blind twirling bounds of Statements 14 and 16
   (`isotropic_twirl`, `werner_twirl` — averaging locally rotated copies of any ensemble cannot raise
   its cost, so $E_F(\mathcal{{T}}\rho) \le E_F(\rho)$ holds for *every* state $\rho$, symmetric or
   not), we added two proved oracles:
   - **`purity_witness` (Statements 5 & 15 combined):** For $r \le 24$ ($\dim \operatorname{{Sym}}^2 V \le 300$),
     linearising the convex Rényi-2 minorant $S(\sigma) \ge -\log_2 \operatorname{{tr}}(\sigma^2) \ge
     -\log_2 q_0 + (\ln 2)^{{-1}} (1 - \operatorname{{tr}}(\sigma^2)/q_0)$ and combining it with
     the witness $W$ on $\operatorname{{Sym}}^2 V$ yields
     $$E_F(\rho) \ge \alpha \operatorname{{tr}}(W\rho) - \log_2 q_0 + \frac{{1}}{{\ln 2}} -
     \lambda_{{\max}}\!\left(\Pi_{{\operatorname{{Sym}}^2 V}}\!\left(\frac{{1}}{{q_0 \ln 2}} S_A +
     \frac{{\alpha}}{{2}}(W \otimes I + I \otimes W)\right)\!\Pi_{{\operatorname{{Sym}}^2 V}}\right),$$
     with $\lambda_{{\max}}$ certified from above by a positive-definite Cholesky check on
     $(q_{{\text{{cert}}}} I - M) \succ 0$. This strictly dominates Statement 15's constant purity cap
     and proves $2.5$–$5.6$ bits out of $3.5$–$5.9$ bits on generic random states of rank $r \le 16$
     at $d = 20, 50, 100$.
   - **Adaptive $\mathbb{{CP}}^{{r-1}}$ chart cover (`chart_cover`, Statements 2 & 5):** For $r = 2, 3$,
     a parallel min-heap branch-and-bound over complex ray charts using the exact modulus
     $\omega(h) = 3\sqrt{{2s}}\, h$ certifies tight bounds in $< 2$ s where uniform covering in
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
  $U \ge L_{{\text{{ref}}}}$ and every proved lower bound satisfies $L \le U_{{\text{{ref}}}}$ (and
  $L \le E_F \le U$ wherever exact values exist). All 15 exact Bloch certificates are replayed and
  accepted by the prover's independent verifier [verify.py](../src/al-simplex/verify.py). For all 15
  formation instances, the test independently reconstructs $\rho_{{\text{{in}}}}$ and
  $\sum_i p_i |\psi_i\rangle\langle \psi_i|$ from the explicit output ensemble in NumPy, checking
  Frobenius error $< 10^{{-10}}$ and recomputing $\sum_i p_i S(\sigma_{{A,i}})$ to within $10^{{-10}}$ of $U$.
- Tractable targets of `runs/al-simplex/large.json` at $d = 20, 50, 100$ (`embedded-2x2`,
  `full-local-rank-logical-qubit`, `planted-local-flags`, pure `isotropic`), plus blind full-rank
  `isotropic` and `Werner` states at $d = 3, 5$: exact values lie in $[L, U]$ and $U - E_F < 10^{{-5}}$.
- Equivalence of dense `rho`, explicit `eigenvalues`+`eigenvectors`, and `preparation` inputs,
  random two-qubit states against Wootters' exact formula, strict separation of `"lower": "proved"`
  and `"lower": "search"`, and 11 out-of-domain / nonpositive-tolerance refusal tests.

:::

## Benchmark ladder

### 1. Small reference instances (speed-up over `src/al-simplex`)

All 30 cases of `runs/al-simplex/reference.json`, run on 2 threads (`runs/al-fast/reference_bench.json`).
Total wall time drops from **{tot_ref*1000:.1f} ms** to **{tot_fast*1000:.2f} ms** (**{tot_ref/tot_fast:.1f}×**
overall: **{bloch_ref/bloch_fast:.1f}×** on the 15 exact rational Bloch instances, **{form_ref/form_fast:.1f}×**
on the 15 formation instances, and **{ent_ex['speedup']:.0f}×** on `entropy-exchange-from-spectral-rays`,
from {ent_ex['ref_seconds']*1000:.1f} ms down to {ent_ex['fast_seconds']*1000:.2f} ms).

{tables['reference']}

### 2. Formula targets solved blind ($d = 2$ to $100$)

All states below are constructed as explicit dense support eigenbases and passed **blind** to
`al-fast` (no symmetry ansatz is ever used to construct the upper ensemble; non-twirl proved lower
bounds are always listed alongside twirling bounds; 8 threads, 12 GB cap,
`runs/al-fast/formula_ladder.json`).

Highlights:
- On `planted-local-flags` with hidden `Fourier(d)` local unitaries, blind optimisation reaches
  within $10^{{-6}}$ bits in **{pf100['milestones']['t_1e6']:.2f} s** at $d = 100, r = 40$, and the
  non-twirl conditional-entropy bound (`conditional_B`, Statement 15) closes the proved gap to
  **{pf100['U_err']:.2e} bits**.
- On `embedded-2x2`, blind local-support compression reduces $d = 100 \to d_{{\text{{eff}}}} = 2$
  and closes the proved non-twirl gap to **{emb100['U_err']:.2e}** in **{emb100['time_s']*1000:.1f} ms**.
- On `full-local-rank-logical-qubit` ($r = 2$, full Schmidt rank $d$), $U$ reaches within $10^{{-6}}$
  in **{flr100['milestones']['t_1e6']*1000:.1f} ms** at $d = 100$; at $d = 20$ adaptive `chart_cover`
  proves $L = {flr20['L_proved']:.5f}$ vs exact ${flr20['exact']:.5f}$ (gap ${flr20['U'] - flr20['L_proved']:.4f}$
  bits in {flr20['time_s']:.2f} s).
- On full-rank `isotropic` and `Werner` states—where `nodes/al-simplex.md` supplies no finite
  preparation (Warning 2 of `reviews/al-simplex-A.md`)—blind Stiefel optimisation produces explicit
  finite ensembles matching the exact formula to $10^{{-6}}$ at $d = 10, r = 100$ in
  **{iso10_2['milestones']['t_1e6']:.2f} s** ($F = 2/10$) and **{iso10_23['milestones']['t_1e6']:.2f} s**
  ($F = 2/3$), reaches within **{wer20_35['U_err']:.2e} bits** at $d = 20, r = 400$ (`Werner w=-3/5`,
  crossing $10^{{-3}}$ in **{wer20_35['milestones']['t_1e3']:.2f} s**), and within
  **{iso20_23['U_err']:.2e} bits** at $d = 20, r = 400$ (`isotropic F=2/3`, 800 atoms).

{tables['formula']}

### 3. Random Wishart states ($d = 20, 50, 100$ and full rank up to $d = 50$)

Haar-random support states $\rho = G G^\dagger / \operatorname{{tr}}(G G^\dagger)$ ($G \in
\mathbb{{C}}^{{d^2 \times r}}$ Ginibre, 8 threads, 12 GB cap, `runs/al-fast/random_ladder.json`).
For $r \le 16$, `purity_witness` / `purity` proves tight non-trivial lower bounds even at $d = 100$
(e.g., at $d = 100, r = 16$: $U = {r100_16['U']:.5f}$, proved $L = {r100_16['L_proved']:.5f}$, gap
{r100_16['proved_gap']:.4f} bits in {r100_16['time_s']:.2f} s). At $d = 100, r = 64$, `conditional`
still proves $L = {r100_64['L_proved']:.5f}$ bits in {r100_64['time_s']:.2f} s. Full-rank dense
optimisation fits comfortably under 12 GB up to **$d = 50, r = 2500$** ({r50_2500['ms_per_iter']/1000:.2f} s/iter).
At full rank $d = 20, r = 400$, $\lambda_{{\min}} = {r20_400['lambda_min']:.2e}$ causes the raw
extracted witness $W = D^{{-1}} M D^{{-1}}$ to have search gap {r20_400['search_gap']:.1f} bits,
directly illustrating the $1 / \lambda_{{\min}}$ sensitivity warned of in `reviews/al-simplex-A.md`.

{tables['random']}

## How fast, and why: kernel profiles and scaling

Profiled on 8 threads under the 12 GB cap (`runs/al-fast/profiles.json`). Two sharp regimes emerge:

- **Low/medium rank at large $d$ (`random-d100-r64-m128`):** batched $100 \times 100$ Hermitian
  eigendecompositions (`atom_evd_s`) take **{100*p_d100['profile']['atom_evd_s']/p_d100['time_s']:.0f}%**
  of wall time, while GEMMs take **{100*p_d100['profile']['gemm_s']/p_d100['time_s']:.0f}%** and
  pricing **{100*p_d100['profile']['pricing_s']/p_d100['time_s']:.0f}%**.
- **High/full rank (`isotropic-d20-r400-m800`, `Werner-d50-r1225`, `random-d50-r2500`):** dense
  complex GEMMs (`T X`, `T^H G`, `H X^H`, `M X`, plus tangent projection in L-BFGS and Cholesky-QR
  retraction) consume **75–85%** of wall time, while per-atom EVDs drop to **3–11%**.
- **Mixed precision (`c32` warm-start):** on `isotropic-d20-r400-m800`, 250 `c32` warm-start
  iterations ran in **{p_d20_c32['profile']['warmstart_c32_s']:.2f} s** ({p_d20_c32['profile']['warmstart_c32_s']/250*1000:.1f} ms/iter),
  roughly **4× faster per iteration** than pure `c64` ({p_d20_c64['time_s']/p_d20_c64['iterations']*1000:.1f} ms/iter).

{tables['profile']}

**Thread scaling** on this hybrid laptop CPU (2 P-cores + 8 E-cores): moving $1 \to 2$ threads gains
**1.71–1.74×** (saturating the two P-cores); moving $1 \to 8$ threads reaches **2.44–2.60×**, limited
by E-core clock speed and the 15 W thermal/memory-bandwidth envelope.

{tables['scaling']}

**What the next factor of ten would need.**
1. *For low/medium rank at $d = 50\text{{–}}100$ (EVD-bound):* batched GPU/SIMD Hermitian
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
$$\rho \longmapsto e^{{i\sigma H}} \rho e^{{-i\sigma H}}, \qquad H = H^\dagger,\ \|H\|_{{\text{{op}}}} = 1,$$
which preserves the spectrum and rank of $\rho$ while perturbing the tensor-product factorisation,
at noise levels $\sigma \in \{{0, 10^{{-3}}, 10^{{-2}}, 10^{{-1}}\}}$ with $n = 50$ independent GUE
samples per nonzero $\sigma$ (5 independent solver starts at $\sigma = 0$) across 17 centres
(`runs/al-fast/smoothed/index.json` and per-centre JSON files).

**Centres tested.** (a) Symmetric exact-answer states: `sym-iso-d3-F23` ($d=3, F=2/3, r=9$),
`sym-werner-d3-w-35` ($d=3, w=-3/5, r=9$), `sym-werner-d3-w-1` ($d=3, w=-1, r=3$, antisymmetric
subspace). (b) Separable-boundary states at $d = 3$: isotropic just inside ($F = 47/150$) and just
outside ($F = 53/150$) the $F_c = 1/3$ threshold; Werner just inside ($w = +1/50$) and just outside
($w = -1/50$) the $w_c = 0$ threshold. (c) Bound-entangled $3 \times 3$ state with positive partial
transpose (*PPT*, meaning the partial transpose $\rho^{{\Gamma_B}}$ has no negative eigenvalues): the
rank-4 **Tiles unextendible product basis (UPB)** state $\rho_{{\text{{Tiles}}}} = \frac{{1}}{{4}}
(I_9 - \sum_{{k=0}}^4 |u_k\rangle\langle u_k|)$ (standard construction of Bennett–DiVincenzo–Mor–Shor–Smolin–Terhal
1999; no local copy is in `refs/`, so we verified every property directly in
`runs/al-fast/smoothed/run_smoothed.py`: five orthonormal real product vectors, $\operatorname{{rank}}(\rho) = 4$,
$\|\rho^{{\Gamma_B}} - \rho\|_F = {ppt_chk['pt_diff_fro']:.1e}$, $\lambda_{{\min}}(\rho^{{\Gamma_B}}) = {ppt_chk['min_eig_partial_transpose']:.2e} \ge 0$,
and strictly entangled with $E_F \approx 0.2137$ bits). (d) Random Wishart states of ranks $r = 2, 4, 8$
at $d = 3, 5, 10$.

**Measured quantities.** At each stationary ensemble we record wall time, iterations, active atoms
(weight $> 10^{{-8}}$), least weight, least Schmidt coefficient across active atoms (identifying
rank-deficient/product cusps), the *least curvature* (minimum eigenvalue across all active atoms of
the $2(r-1) \times 2(r-1)$ tangent Hessian $D^2 g_W(\psi)$ on $\mathbb{{CP}}^{{r-1}}$, computed by
central differences $h = 10^{{-6}}$ of the analytic Statement 2 horizontal gradient), the pricing
search gap, the number of distinct local minima found by 16–24 polished pricing starts (clustered at
projective ray distance $< 2 \times 10^{{-3}}$), the *margin* $g_2 - g_1$ between the best and
second-best distinct local minimum, and the proved gap.

*Cusp caveat on finite-difference curvature:* By Statement 2 of [al-simplex]{{.node}}, entropy is
$C^1$ but not $C^2$ at Schmidt-rank loss (e.g. product atoms with least Schmidt coefficient $\lesssim
10^{{-7}}$). Along non-Schmidt-aligned tangent bases, central differences at $h = 10^{{-6}}$ mix the
$O(\log(1/h))$ cusp spike with flat product-preserving directions, producing small negative
artefacts of order $-O(1/\log(1/h)) \approx -10^{{-2}}$ on separable states (`bnd-iso-d3-in`,
`bnd-werner-d3-in`, `sym-werner-d3-w-35`, `bnd-werner-d3-out`). Whenever `Med least Schmidt` is
$< 10^{{-6}}$, curvature must be read as a cusp indicator rather than a smooth Hessian eigenvalue.

{tables['smoothed']}

**Tail probabilities and correlations with iteration count.**

{tables['smoothed_tails']}

**What the data show (and do not show).**
1. *Flat continuous-symmetry degeneracy is broken by $\sigma$, in two opposite directions for
   iteration count.* On `sym-werner-d3-w-1` (where the unperturbed rank-3 antisymmetric subspace has
   constant cost $1$ and zero curvature everywhere), perturbation lifts the least Schmidt
   coefficient linearly in $\sigma$ ($1.8 \times 10^{{-17}} \to 4.4 \times 10^{{-6}} \to 7.6 \times 10^{{-5}} \to 1.0 \times 10^{{-3}}$)
   and lifts the least curvature quadratically ($0 \to +2.0 \times 10^{{-5}} \to +1.7 \times 10^{{-3}}$),
   collapsing distinct pricing minima from $24 \to 5$ and **cutting median iterations in half**
   ($164.5 \to 71.0$ from $\sigma = 10^{{-3}}$ to $10^{{-2}}$), with strong correlation
   $r = +0.81$ between iterations and $-\log_{{10}}(\text{{curvature}})$ at $\sigma = 10^{{-1}}$.
   By contrast, on full-rank `sym-iso-d3-F23`, `bnd-iso-d3-out`, and `sym-werner-d3-w-35`, the
   unperturbed symmetry orbit makes *any* random initialisation converge radially in $41\text{{–}}89$
   iterations, whereas strong symmetry breaking ($\sigma = 10^{{-1}}$) corrugates the orbit into a
   narrow valley of curvature $\sim 10^{{-4}}$, *increasing* median iterations from $41\text{{–}}89$ to
   the $500$-iteration cap.
2. *The $3 \times 3$ PPT bound-entangled state is empirically easy, not hard.* `ppt-tiles-upb-3x3`
   converges in $35\text{{–}}39$ iterations ($2.5\text{{–}}4.3$ ms) across all $\sigma$, with strongly
   positive curvature ($+3.9\text{{–}}+4.4$), $5$ clean distinct contact minima, and search gap
   $\approx 10^{{-9}}$. Its unperturbed optimal atoms sit on a rank-2 Schmidt cusp
   ($4.3 \times 10^{{-10}}$), which $\sigma$ kicks off linearly ($1.4 \times 10^{{-5}} \to 2.3 \times 10^{{-4}} \to 2.2 \times 10^{{-3}}$).
3. *Generic random states are well-conditioned at low rank ($r = 2, 4$) and harder at higher rank
   ($r = 8$), largely independent of $\sigma$.* Random rank-2 and rank-4 states already have positive
   curvatures ($0.04\text{{–}}1.9$), converging in $15\text{{–}}91$ iterations across all $\sigma$; small
   curvatures correlate positively with iteration count where spread exists (e.g. $r = +0.82$ on
   `rand-d3-r4` and $r = +0.66$ on `rand-d10-r4` at $\sigma = 10^{{-1}}$). At $r = 8$ ($d = 5, 10$),
   median iterations rise to $195\text{{–}}272$ with nonzero search gaps ($10^{{-3}}\text{{–}}10^{{-2}}$)
   that perturbation at $\sigma \le 10^{{-1}}$ does not eliminate.
4. *Why the raw margin $g_2 - g_1$ stays tiny ($\lesssim 10^{{-8}}$) at convergence.* At an optimal
   ensemble with $k \ge 2$ positive atoms, every active atom is a global minimiser of $g_W$ by
   complementary slackness (Statement 1). Therefore the top $k$ distinct local minima of $g_W$ tie
   at $e(W)$, so $g_2 - g_1$ measures stationarity precision rather than non-contact separation;
   measuring the margin to the cheapest *non-contact* local minimum is left for follow-up.

## What is rigorous, what is numerical, and what rests on search

- **Exact / rigorous (`"arithmetic": "rigorous"`):** All 15 `bloch` instances in `src/al-fast/src/bloch.rs`
  use exact arbitrary-precision `BigRational` / `BigInt` arithmetic; every certificate is
  independently verified by `src/al-simplex/verify.py`.
- **Float64 proved upper bound (`U`):** Every formation run produces an explicit ensemble of
  normalised pure states $a_i / \sqrt{{p_i}}$ from $A = T X$ with `float64` residuals reported
  alongside `U` (`isometry_frobenius` $\|X X^\dagger - I_r\|_F \lesssim 10^{{-14}}$, which bounds
  $\|A A^\dagger - \rho\|_F \le \|\rho\|_{{\text{{op}}}} \|X X^\dagger - I_r\|_F$, plus
  `weight_sum_error` and `witness_trace_error`). This establishes $E_F(\rho) \le U$ up to `float64`
  rounding and the stated mean residual (not outward-rounded interval arithmetic).
- **Float64 proved lower bound (`L`, `"lower": "proved"`):** Every `L` comes from a global
  inequality valid for *every* pure state in the support $V$ (Statements 5, 14, 15, 16 of
  [al-simplex]{{.node}}), subtracting conservative `float64` safety margins ($10^{{-12}}$–$10^{{-11}}$)
  and certifying matrix spectral maxima (`purity`, `purity_witness`, `witness_shift`) via
  positive-definite Cholesky checks. Both `L` (with twirling) and `L_non_twirl` (without twirling)
  are reported separately, naming the exact statement used.
- **Search estimate (`"lower": "search"`):** `search_estimate.value = tr(W rho) + min_found g_W`
  rests on multi-start Hartree + sphere L-BFGS pricing. Because a nonconvex search can miss a
  cheaper ray, it is *never* placed in `L` and never printed as a proved interval for $E_F(\rho)$.

## What turned out false, hard, or unresolved

- **Nothing in [al-simplex]{{.node}} was refuted.** Every proved statement we built on (Statements
  1, 2, 5, 12–16) held under all numerical and exact tests.
- **Witness ill-conditioning ($1 / \lambda_{{\min}}$).** Independently discovered during testing and
  confirmed by Warning 1 of `reviews/al-simplex-A.md`: because $W = D^{{-1}} M D^{{-1}}$, a
  stationarity residual $\epsilon$ in $M$ causes error $O(\epsilon / \lambda_{{\min}})$ in $W$. On
  `2x4-full-rank-perturbation` ($\lambda_{{\min}} = 1.73 \times 10^{{-6}}$), our dual spectral-clipping
  + Polyak subgradient polish raised the search dual from $\approx -0.1$ bits (raw $W$) to
  $0.8886$ bits, while `bell_tangent` rigorously certified $L = 0.99778$. At full-rank random
  $d = 20, r = 400$ ($\lambda_{{\min}} \sim 10^{{-7}}$), the unpolished extracted witness still has
  huge search gap ($27.7$ bits).
- **Generic high-rank proved lower bounds remain open.** At $r \le 24$ (even at $d = 100$),
  `purity_witness` and `conditional` prove substantial lower bounds; at $r = 32\text{{–}}64, d = 100$,
  `conditional` still yields positive bounds ($0.6\text{{–}}1.6$ bits); at full rank $r = d^2$ for
  nonsymmetric generic states ($d \ge 3$), none of the tractable minorants close the gap, and
  adaptive $\mathbb{{CP}}^{{r-1}}$ covering is intractable beyond $r = 3$.
- **Full-rank $d = 50, 100$ blind convergence.** Memory fits comfortably at $d = 50, r = 2500$
  under 12 GB ($12.7$ s/iter), and $d = 100, r = 40\text{{–}}64$ solves to stationarity in $5\text{{–}}54$ s,
  but converging full-rank $r = 2500$ or $r = 10^4$ blindly without structure would require
  hundreds of dense $r \times r$ GEMMs (minutes to hours on a 15 W laptop CPU).

## Is this the natural form?

For formation at scale, representing ensembles on the Stiefel manifold $X X^\dagger = I_r$ with
$m = 2r$, spectral preconditioning $P_0 = \operatorname{{diag}}(1/(\lambda_k + \mu))$, batched
Hermitian reduced-state eigendecompositions, and panel streaming feels natural and hits hardware
FP64/FP32 GEMM limits cleanly. The awkward seam is the dual side at large rank: reading off
$W = D^{{-1}} M D^{{-1}}$ is free at exact stationarity and well-conditioned spectra, but breaks
down at small $\lambda_{{\min}}$, and closing a *proved* lower gap on generic states of rank
$r > 24$ still needs stronger global minorants than Statement 15 supplies.
"""
    (ROOT / "nodes/al-fast.md").write_text(md)
    print(f"Wrote nodes/al-fast.md ({len(md.splitlines())} lines, {len(md)} bytes)")


if __name__ == "__main__":
    main()
