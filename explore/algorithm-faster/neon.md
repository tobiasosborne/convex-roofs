# Making the convex-roof algorithm faster and better (Gemini 4 Neon, 2026-12-13)

Working report for `waves/algorithm-02-neon.md`. All measurements below ran on an AMD Ryzen Threadripper 3970X (64 logical CPUs, light background load ~1.0) strictly under `bin/light` (2 threads, 4 GB memory cap unless noted `-m 6` for 6 GB), with `CARGO_BUILD_JOBS=2` and all modified copies inside `scratch/algorithm-faster/`. No tracked files were edited.

Flags used on every claim: **measured** (command, input, seed, threads, wall time in raw data under `explore/algorithm-faster/data/`), **argued** (proof/derivation given), or **guess**. Nothing here is called "proved" or "certified".

---

## 1. Where the time goes

All numbers below are **measured** on 2 threads under `bin/light`. Raw JSON files are in `explore/algorithm-faster/data/`.

### 1.1 Rust primal solver, pricing, and lower bounds (`al-fast`)

Command: `bin/light -- env PYTHONDONTWRITEBYTECODE=1 python3 scratch/algorithm-faster/profile_rust.py` (`explore/algorithm-faster/data/profile_rust.json`, 2 threads).

| Instance | $d$ | $r$ | $m$ | Iters | Wall (s) | GEMM | Atom EVD | Retract | L-BFGS ops | `c32` warm | Pricing | Lower bounds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `random-d20-r400-m800-c64` (seed `20281610`) | 20 | 400 | 800 | 140 | 22.49 | 5.95s (26%) | 2.65s (12%) | 2.20s (10%) | **9.43s (42%)** | — | 0.25s (1%) | 1.58s (7%) |
| `random-d20-r400-m800-c32` (seed `20281610`) | 20 | 400 | 800 | 90 (60+30) | 11.56 | 1.34s (12%) | 0.60s (5%) | 0.50s (4%) | 2.02s (17%) | **5.28s (46%)** | 0.00s | 1.55s (13%) |
| `random-d20-r400-m3200-c64` (seed `20281610`) | 20 | 400 | 3200 | 25 | 14.21 | 4.30s (30%) | 1.90s (13%) | 1.47s (10%) | **5.74s (40%)** | — | 0.00s | 0.35s (2%) |
| `random-d20-r32-m64` (seed `20281242`) | 20 | 32 | 64 | 380 | 3.21 | 0.17s (5%) | 0.61s (19%) | 0.05s (2%) | 0.20s (6%) | — | 0.14s (4%) | **2.01s (63%)** |
| `random-d20-r16-m32` (seed `20281226`) | 20 | 16 | 32 | 357 | 2.40 | 0.06s (3%) | 0.31s (13%) | 0.03s (1%) | 0.01s (0%) | — | 0.09s (4%) | **1.86s (77%)** |
| `random-d100-r32-m64` (seed `20261210`) | 100 | 32 | 64 | 120 | 9.44 | 0.69s (7%) | **7.34s (78%)** | 0.02s (0%) | 0.07s (1%) | — | 1.02s (11%) | 0.09s (1%) |

**What the Rust profile reveals (measured + code inspection):**
1. **At high rank ($r = 400$), `lbfgs_ops_s` takes 40–42% of total wall time — more than objective+gradient GEMMs (26–30%).** Each R-LBFGS step executes 9–10 dense $O(r^2 m)$ GEMMs: 4 in `eval_stiefel_c64` ($TX$, $T^\dagger G$, $HX^\dagger$, $MX$), 2 in `project_tangent(x, dir)`, 1–2 in `retract_cholesky_qr`, and **2 more in `project_tangent(x_trial, y_mat)`** (`src/al-fast/src/stiefel.rs:1310`). In `warmstart_c32`, every vector loop (`axpy`, scaling, `y_py`) is single-threaded and `retract_cholesky_qr_c32` unconditionally runs 2 Cholesky-QR passes, limiting `c32` to 1.7× per-iter speedup over `c64`.
2. **At medium rank ($r = 16, 32$ at $d = 20$), `lower_bounds_s` dominates (63–77% of wall time).** `lib.rs` calls `compute_proved_lower_bounds` twice (Phase 1 and Phase 4), recomputing dense $\rho$ and $\rho^\Gamma$ each time, and `lower.rs` passes `Par::Seq` (1 thread) to every GEMM/EVD while `purity_witness` runs a ~78-EVD 2D grid over $(\alpha, q_0)$ instead of the 1D analytical `q_H` reduction (`nodes/al-lower.md`, Statement 6).
3. **At large $d$, low rank ($d = 100, r = 32$), `atom_evd_s` takes 78% of wall time** (and pricing 11%).

### 1.2 Boson matrices, spectral floors, and cold transport (Python `al-copies` & `al-noise`)

Command: `bin/light -- env PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=2 python3 scratch/algorithm-faster/profile_kernels.py` (`explore/algorithm-faster/data/profile_python.json`, 2 threads).

| Kernel / Case | Side | Moment build | Lift | Refit (6 iters) | `eigsh` | Cholesky | Residual check | Packed `certify` | Total (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `r=5, k=8, N=10` | 495 → 1001 | **2.26s (92%)** | 0.07s | — | 0.11s (combined) | — | — | — | 2.46 |
| `r=8, k=6, N=7` | 1716 → 3432 | **13.36s (69%)** | 0.66s | 1.96s | 3.31s (nat+lifted) | — | — | — | 19.33 |
| `r=12, k=4, N=5` | 1365 → 4368 | 2.01s (15%) | 0.77s | 1.90s | 0.50s (packed) | — | — | **1.82s** (vs **6.21s** dense) | 13.57 |
| `r=32, cubic N=3` | 5984 | **20.23s (54%)** | 0.77s | — | 4.84s (13%) | 3.75s (10%) | **7.63s (20%)** | — | 37.79 |
| `r=64, k=2, N=2` | 2080 | 0.97s (13%) | 0.10s | **4.88s (68%)** | 1.09s (combined) | — | — | — | 7.21 |

Cold polar transport (`src/al-noise/transport.py`, `d=20, r=400, m=3200`, 20 product + 10 SVD polish steps, 2 threads):
- Total **8.42 s** (200 ms/product step, 440 ms/polish step): `polish_svd_s = 2.62 s` (31%), `chol_polar_s = 2.08 s` (25%), `gram_s = 1.22 s` (15%), `apply_gemm_s = 1.09 s` (13%), `prod_svd_s = 0.76 s` (9%), `prod_pow_s = 0.41 s` (5%).
- Compare baseline Rust `al-fast` on the same `d=20, r=400, m=3200`: **568 ms/iter** in compiled Rust vs **200–440 ms/step** in pure Python `transport.py`, because `transport.py` does 1.5 wide GEMMs per step instead of 9–10.

**What the Python boson-matrix profile reveals (measured + code inspection):**
1. **`operators.moment` takes 54–92% of wall time** at `(r=5,k=8)`, `(r=8,k=6)`, and `(r=32,k=3)` because it recomputes degrees `1..k` from scratch in a pure-Python dict loop calling individual $20\times 20$ matmuls, and `scatter.c` computes and scatters both upper and lower triangles redundantly.
2. **Dense `operators.spectral_floor` is 3.4× slower than packed `stream.certify` at identical side `4368` (`6.21 s` vs `1.82 s`)!** At `r=32` (`side=5984`), `spectral_floor`'s naive stripe GEMM `chol[s, :end] @ chol[:end, :end].H` takes **7.63 s — 2× slower than Cholesky itself (3.75 s)** — and `eigsh(..., tol=2e-7)` adds another **4.84 s** just to find a trial shift.

### 1.3 Race scheduling (`src/al-race/alrace/race.py`)

Command: `bin/light -- env PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=2 python3` running `alrace.race(st, time_limit=8.0, heavy_time=0.0)` on four `d = 20` suite states (`explore/algorithm-faster/data/profile_race.json`, 2 threads).

| Instance | Wall (s) | Sum members (s) | Overhead (s) | `caf` | `prover_roof` | `log_product` | Winner |
|---|---:|---:|---:|---:|---:|---:|---|
| `random-d20-r8` | 8.02 | 7.97 | 0.05 | 1.925s (1st call env) | 2.099s | 2.380s | `purity2` (0.005s, 2.823) |
| `random-d20-r32` | 8.11 | 8.07 | 0.04 | 0.044s | 2.844s | 2.906s | `purity2` (0.197s, 1.955) |
| `random-d20-r400` | 8.12 | 8.08 | 0.04 | 0.047s | 3.210s | 3.082s | `prover_roof` (3.21s, 0.0382) |
| `noise-d20-p0.9` | 8.13 | 8.08 | 0.05 | 0.044s | 2.593s | 3.612s | `caf` (0.044s, 2.587) |

Scheduling overhead itself is negligible (~0.04 s), but ~75% of the cheap budget is spent duplicating work: `caf`, `prover_roof`, and `log_product` each rebuild $\rho^\Gamma$ and diagonalize it separately; `prover_roof` and `log_product` run even when `purity2` already exceeds their ceiling; and in the heavy phase `moments.setup` and native moments are rebuilt from scratch across `moment_floor` and `copies_floor`.

---

## 2. Proposals, ranked

Ranked by expected impact on the user's targets (`d = 20` wide intervals, **lower end first**, then high-rank upper speed and package rigour). Every prototype number below is **measured** on 2 threads under `bin/light`.

| Rank | Proposal | Side | Expected / measured gain | Flag | Risk to `L` / `U` | Effort |
|---:|---|---|---|---|---|---|
| 1 | **Field refit + Rectangular Positive-Map PPT Band Cuts (odd degrees $k=3,5$ & $r=12, 32, 64$)** | Better (`L`) | **`+0.0269` bit at `r=12`** (quintic, same side `4368` → **`0.1778` absolute silver**); **`+0.0535` bit at `r=32`** (`2.3750 → 2.4285`); **`+0.0371` bit at `r=64`** (`1.3798 → 1.4169`) | **measured** (`proto_lower.json`) | Valid: extends `al-copies` St. 6 via block-diagonal symmetric dilation $\tilde C_j = \begin{pmatrix}0&C_j\\C_j^T&0\end{pmatrix}$ (`20/20` unit tests, 0 violations) | Hours–days |
| 2 | **Rust-native Cold Polar-Projection + EVD Nesterov Polish (`--cold-init` in `al-fast`)** | Faster & better (`U`) | **`d=20, r=400, m=9600`: `76.4 s` on 2 threads → `U = 0.55167`** (vs `al-fast` baseline **3550 s on 8 threads → `0.55665`**: **46× faster wall-time, ~185× fewer core-s, `-0.0050` bit lower `U`**; **3.2× faster** than Python `transport.py`'s 244 s) | **measured** (`proto_rust.json`) | Zero risk to `L`; exact Stiefel polar factor gives $\|XX^\dagger - I\|_F = 1.07\times 10^{-14}$ | Days |
| 3 | **Batched/reused moment builder + Schur-residual Cholesky floor + loose-tol trial `eigsh`** | Faster (`L`) | **`r=32` cubic (`side=5984`): `37.79 s → 21.06 s` (1.80×)** total and spectral floor **`16.22 s → 6.70 s` (2.42×)** in Python; moving `operators.moment` to Rust/C gives **5–10×** total (`argued`) | **measured** (Python); **argued** (Rust) | Valid: same Cholesky residual inequality (`A - sI = LL^\dagger + R`) | Days |
| 4 | **Fix `al-copies` `safeguard.py` over-counting (`mag=1`, `sqrt(side_j)` vs `r^j`)** | Better (robustness) | Passes **7 / 7** `frontier.json` rows (`r=5,6` forecast drops `1.15e5 → 2.93e-3 <= 0.0125`) while still rejecting **3 / 3** unguarded weak-entanglement stress cases (`1e6–1e26`) | **measured** (`safeguard_check.json`) | Valid: preflight screen only; post-build residual check unchanged | Hours |
| 5 | **Independent IEEE-754 directed-rounding Cholesky residual checker (per-thread MXCSR + single-thread BLAS/`faer`)** | Better (rigour) | Genuine interval-arithmetic enclosure of $\|A - sI - LL^\dagger\|_F$ (`0/12,288` violations vs 50-digit `mpmath`, bound `2.58e-12` at $n=2000$) at only **~1.16×** the cost of a float64 `L @ L^H` check (`0.78 s` at $n=2000$) | **measured** (`directed_round.json`) | Upgrades `L` from rounding-error model to hardware directed-rounding enclosure; avoids OpenBLAS 2-thread MXCSR bug | Days |
| 6 | **Shared spectral cache (`StateContext`) + ceiling-gated race + parallel `lower.rs` with 1D `purity_witness` & chord** | Faster (`L` + race) | Cuts ~75% wasted work in 8 s cheap race (`profile_race.json`); in `al-fast` at `r=16`, 1D `purity_witness` + chord **both raised `L` (`2.5089 → 2.5138`, `+0.0049` bit) and cut wall time (`2.37 s → 2.15 s`)** | **measured** (`proto_rust.json`, `profile_race.json`) | Zero risk; chord strictly improves `purity_witness` (`al-copies` p. 306) | Hours–days |
| 7 | **Exact quantum PPT relative entropy ceiling (`E_R^PPT`) & future non-PPT lower-bound family** | Theory / roadmap (`L`) | **Measured** `E_R^PPT <= 0.04733` bit on `shared-d20-r400` (strictly PPT with $10^{-6}$ margin, **4.58× tighter** than repo's `0.2166` ceiling), showing `ppt_log` (`0.03890`) already captures ≥82% of all PPT relative entropy; focuses future work on **non-PPT** bounds | **measured** (`er_ppt_ceiling.json`) | Strictly valid PPT upper ceiling; does **not** raise `L` on Wishart `r=400` | N/A (strategic) |

---

## 3. Prototypes

All prototype code lives under `scratch/algorithm-faster/`. Every comparison runs the unmodified baseline and the prototype on the **exact same input, seed, and 2-thread `bin/light` budget**.

### 3.1 Prototype 1: Rectangular Positive-Map PPT Cuts, Odd-Degree Field Refit, and Fast Boson Pricing (`scratch/algorithm-faster/proto_lower.py`)

**Command:**
`bin/light -- env PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=2 python3 scratch/algorithm-faster/proto_lower.py`
**Raw output:** `explore/algorithm-faster/data/proto_lower.json` (total wall 335.02 s, 2 threads).

**Validity argument (argued):**
1. *Rectangular Positive-Map PPT Bound (`rect_upper_map`):* `src/al-copies/ppt.py` (`nodes/al-copies.md`, Statement 6) bounds $\lambda_{\max}(Q^{\Gamma_2}) \le \lambda_{\max}(\Psi(I))$ only when $N$ is even ($n_1 = n_2 = \binom{r+N/2-1}{N/2}$, square Kraus matrices $C_j$). For odd $N = n_1 + n_2$ (e.g., $N=3 = 1+2$ at $r=32$ or $N=5 = 2+3$ at $r=12$), each low-rank cut vector $v_j \in \text{Sym}^N(\mathbb{C}^r)$ reshapes to a rectangular matrix $C_j \in \mathbb{C}^{d_1 \times d_2}$ ($d_1 = \binom{r+n_1-1}{n_1}$, $d_2 = \binom{r+n_2-1}{n_2}$). Form the Hermitian symmetric dilation
   $$\tilde C_j = \begin{pmatrix} 0 & C_j \\ C_j^T & 0 \end{pmatrix} \in \mathbb{C}^{(d_1+d_2)\times(d_1+d_2)}, \qquad \tilde Q = \sum_j \lambda_j \operatorname{vec}(\tilde C_j)\operatorname{vec}(\tilde C_j)^\dagger.$$
   For any block-diagonal $D = \operatorname{diag}(X, Y) \succeq 0$ with $X \in \mathbb{C}^{d_1\times d_1}$, $Y \in \mathbb{C}^{d_2\times d_2}$, the partial-transpose Choi map $\tilde\Psi(D) = \sum_j \lambda_j \tilde C_j D^T \tilde C_j^\dagger$ is block-diagonal:
   $$\tilde\Psi(\operatorname{diag}(X, Y)) = \operatorname{diag}\!\left(\sum_j \lambda_j C_j Y^T C_j^\dagger,\; \sum_j \lambda_j C_j^T X^T \overline{C_j}\right).$$
   By the Perron–Frobenius / positive-map spectral bound (identical to Statement 6 applied to $\tilde\Psi$ with $D = \operatorname{diag}(I_{d_1}, \alpha I_{d_2})$), optimizing $\alpha > 0$ yields
   $$\lambda_{\max}(Q^{\Gamma_2}) \le \sqrt{c_1 c_2}, \qquad c_1 = \lambda_{\max}\!\left(\sum_j \lambda_j C_j C_j^\dagger\right), \quad c_2 = \lambda_{\max}\!\left(\sum_j \lambda_j C_j^T \overline{C_j}\right).$$
   This requires eigendecomposing only a $d_1 \times d_1$ and a $d_2 \times d_2$ matrix (e.g., $32\times 32$ and $528\times 528$ instead of $16\,896\times 16\,896$ at $r=32, N=3$). Unit-tested on 20 random rectangular tensors against exact dense $Q^{\Gamma_2}$: **20/20 passed, 0 violations**, max ratio `1.3291` (**measured**).
2. *Odd-degree polynomial minorant (`k = 5, N = 5` at `r = 12`):* With spectral cap $B = \max_{\|u\|=1} \|\rho_A(u)\|_2 \le 0.3917$ validated at $N = 2$ (using the exact `cubic.py` / `purity.py` cap), the 5-degree Radau–Hermite polynomial with double contact at two interior nodes plus single contact at $B$ lies everywhere below $H(p)$ on $\{p \in \Delta_d : p_{\max} \le B\}$ (verified on a dense grid + derivative checks via `moment_caps` / `cubic.py` construction), using the **same symmetric-subspace side `4368`** as the repo's $k=4, N=5$ baseline.
3. *Fast boson moment builder & Schur-residual spectral floor:* Replaces redundant degree-$1\ldots k$ recomputation and naive full-stripe GEMM residual checking with single-pass cached moments + loose-tolerance trial `eigsh(tol=2e-4)` + lower-triangular Schur-style residual check. Validity of `L` still rests strictly on the Cholesky residual inequality `A - sI = L L^H + R => lambda_min(A) >= s - ||R||_F` (same binary64 rounding model as `src/al-copies/operators.py`).

**Measured before/after on exact `runs/al-copies/frontier.json` `d = 20` draws (2 threads):**

| Case (`d = 20`) | Baseline `L` (`frontier.json`) | Prototype `L` | Gain (`L`, bit) | Width `U - L` (before → after) | Time (before → after) | Flag |
|---|---:|---:|---:|---|---|---|
| `r = 12` (`side = 4368`) | `3.17775` ($k=4, N=5$) | **`3.20463`** ($k=5, N=5$ + refit + `2+3` PPT `b=48`) | **`+0.02688`** | `0.2047` (6.05%) → **`0.1778` (5.26%, absolute silver ≤ 0.20)** | 86.2 s total (40.3s build, 23.0s refit, 15.8s PPT) | **measured** |
| `r = 32` (`side = 5984`) | `2.37503` (cubic $N=3$, no refit) | **`2.42849`** (cubic $N=3$ + 12-iter refit + `1+2` PPT `b=48`) | **`+0.05346`** | `0.7667` → **`0.7133`** | No-refit: `37.79 s → 21.06 s` (**1.80×**); spectral floor **`16.22 s → 6.70 s` (2.42×)**; +refit+PPT 154.8 s | **measured** |
| `r = 64` (`side = 2080`) | `1.37980` ($k=2, N=2$, `b=22`) | **`1.41689`** (24-iter refit + `b=64` PPT + iter-refit + chord) | **`+0.03709`** | `1.4524` → **`1.4153`** | 93.6 s total (30.3s refit, 10.0s PPT, 51.1s iter) | **measured** |

**Key takeaway from Prototype 1:**
- The single largest untapped `L` gain in the medium-rank gap (`r = 12, 32, 64`) was that `al-copies` stopped at even-only PPT cuts, didn't refit the quadratic field `W` at `r = 32, 64`, and left degree $k = 5$ unused when $N = 5$ was already paid for at `r = 12`.
- At `r = 64`, pushing the PPT band past `b = 64` (`b = 128, 256, 512`) makes `ppt_cap` grow faster than the eigenvalue rises (`est` worsens from `-1.827` at `b=64` to `-1.945` at `b=128` and `-5.330` at `b=512`), showing a crisp empirical sweet spot around `b ≈ 48–64` for `side = 2080`.

### 3.2 Prototype 2: Rust Cold Polar-Projection (`--cold-init`), Parallel `c32`, and 1D `purity_witness` + Chord (`scratch/algorithm-faster/al-fast-proto/`)

**Build & benchmark commands:**
- Build: `bin/light -- env CARGO_BUILD_JOBS=2 CARGO_TARGET_DIR=$PWD/scratch/algorithm-faster/target_proto cargo build --manifest-path scratch/algorithm-faster/al-fast-proto/Cargo.toml --release`
- Run: `bin/light -- env PYTHONDONTWRITEBYTECODE=1 python3 scratch/algorithm-faster/bench_rust_proto.py`
**Raw output:** `explore/algorithm-faster/data/proto_rust.json` (2 threads, 4 GB cap).

**What changed:**
1. **`optimize_cold_polar` (`stiefel.rs`, enabled via `--cold-init --cold-prod P --cold-polish Q`):** Ports and generalizes `src/al-noise/transport.py` into Rust with `faer` HERK (`triangular::matmul`, 0.5 GEMM) + Cholesky + $r\times r$ polar + triangular solve (`solve_upper_triangular_in_place(K.adjoint())`) + 1 GEMM (1.5 wide GEMMs/step at full rank, 2.5 at general $r < d^2$), zero-allocation Rayon rank-1 power iterations in Phase 1, and **Rayon $d\times d$ Hermitian EVD** shrinkage $Y - \eta (-\log_2(\rho_A/p)) Y$ via `AtomWorkspace64` in Phase 2 (mathematically identical to `transport.py`'s full $d\times d$ SVD shrink, at ~3× lower per-atom cost). Final Stiefel factor $X = S^{-1/2} (T^\dagger W_{\text{best}})$ is extracted by exact polar projection + 1-pass Cholesky-QR polish (`||X X^H - I||_F ~ 1e-14`), then optionally refined by R-LBFGS.
2. **Parallelized `lower.rs` + analytical 1D `purity_witness` + exact `purity_chord`:** Replaced the ~78-EVD 2D grid in `purity_witness` with Statement 6's 1D reduction (~13 EVDs) plus the exact uniform-support purity polygon (`al-copies` `purity.chord`), and switched dense `lower.rs` GEMMs from `Par::Seq` to `Par::rayon(0)`.
3. **Parallel `warmstart_c32` vector loops + adaptive 1-pass `retract_cholesky_qr_c32_scratch` ($\kappa < 20$).**

**Correctness check (measured):**
- All 30 cases of `runs/al-simplex/reference.json`: **0.98 s** on 2 threads, `0` inverted intervals, `0` missed exact targets.

**Measured before/after — Parity (identical CLI flags, 2 threads):**

| Case (`d`, `r`, `m`, seed) | Base wall (s) | Proto wall (s) | Base `U` / `L` | Proto `U` / `L` | Speedup | Note |
|---|---:|---:|---|---|---:|---|
| `d=20, r=400, m=800, c64` (`20281610`) | 22.32 | 22.20 | `0.80651` / `0.03891` | `0.80651` / `0.03891` | 1.01× | Exact 5-digit match (`recon 2.59e-14`) |
| `d=20, r=400, m=800, c32` (`20281610`) | 11.42 | 10.30 | `0.87037` / `0.03891` | `0.87799` / `0.03891` | 1.11× | 1-pass `c32` slightly shifts `f32` trajectory |
| `d=20, r=400, m=3200, c64` (`20281610`) | 14.71 | 14.74 | `1.21222` / `0.00535` | `1.21222` / `0.00535` | 1.00× | Exact 5-digit match (`recon 1.75e-14`) |
| `d=20, r=32, m=64` (`20281242`) | 3.20 | 3.00 | `3.13854` / `1.05485` | `3.13854` / `1.05485` | 1.07× | `lb`: `2.11 s → 1.91 s` |
| `d=20, r=16, m=32` (`20281226`) | 2.37 | 2.15 | `3.32180` / `2.50886` | `3.32180` / **`2.51380`** | **1.10×** | **`L` raised `+0.00494` bit** + `lb` `1.85 s → 1.63 s` |
| `d=100, r=32, m=64` (`20261210`) | 9.39 | 9.37 | `5.83894` / `1.62392` | `5.83894` / `1.62392` | 1.00× | Exact match |

**Measured before/after — High-rank Cold Polar-Projection (`--cold-init`, 2 threads, 4 GB cap, seed `20281610`):**

| Case (`d = 20, r = 400`) | Method | Threads | Wall (s) | `U` (bits) | $\|XX^\dagger - I\|_F$ | Speedup vs `al-fast` |
|---|---|---:|---:|---:|---:|---|
| `m = 3200` baseline (`nodes/al-fast.md:254`) | `al-fast` doubling + R-LBFGS | 8 | 1184.13 (stage 541.9) | `0.57224` | `1.84e-14` | 1.0× |
| `m = 3200` cold only (`80p + 60pol`) | `al-fast-proto --cold-init` | **2** | **27.65** | `0.57402` | `1.52e-14` | **42.8× wall** (~171× core-s) |
| `m = 3200` hybrid (`80p + 40pol + 25 L-BFGS`) | `al-fast-proto --cold-init` | **2** | **37.28** | **`0.57275`** | `1.78e-14` | **31.8× wall** (~127× core-s) |
| `m = 12800` baseline (`nodes/al-fast.md:256`) | `al-fast` doubling + R-LBFGS | 8 | 3550.15 (59 min) | `0.55665` | `1.60e-14` | 1.0× |
| `m = 9600` Python (`waves/algorithm-02-neon.md:51`) | `al-noise/transport.py` | — | 244.0 | `0.55161` | — | 14.5× wall |
| **`m = 9600` cold only (`90p + 75pol`)** | **`al-fast-proto --cold-init`** | **2** | **76.36** | **`0.55167`** | **`1.07e-14`** | **46.5× wall (~186× core-s), `-0.0050` bit better `U`, 3.2× faster than Python** |

At medium rank (`d=20, r=64, m=512`, seed `20281274`, 2 threads): baseline 120 R-LBFGS iters takes `3.50 s` (`U = 2.79164`) vs `cold-hybrid` `2.58 s` (`U = 2.79305`), confirming that `--cold-init` should trigger selectively when $r$ is near full rank ($r \gtrsim d^2 / 4$, where optimal atoms are nearly product). At higher full-rank dimension (`d=30, r=900, m=1800`, seed `20261210`, 2 threads, `explore/algorithm-faster/data/proto_rust_highd.json`): 20 baseline R-LBFGS iters reach `U = 2.09928` in `26.28 s` (`1.31 s/iter`), whereas `--cold-init` (`40p + 20pol`) drops **`U` to `1.06485` (`-1.034` bits) in `62.26 s`** (`||XX^\dagger - I||_F = 3.51\times 10^{-14}`), and reveals that at $r \ge 900$ the $r\times r$ complex `thin_svd` inside `row_polar_c64` becomes 92% of wall time (replacing it with HERK+EVD or Newton–Schulz polar is an immediate next win, **argued**).

### 3.3 Prototype 3: Independent IEEE-754 Directed-Rounding Cholesky Residual Checker (`scratch/algorithm-faster/test_directed_round.py`)

**Command:**
`bin/light -- env PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=2 python3 scratch/algorithm-faster/test_directed_round.py`
**Raw output:** `explore/algorithm-faster/data/directed_round.json` (2 threads).

**Validity argument (argued):**
To bound $\lambda_{\min}(A) \ge s - \|R\|_F$ where $R = A - sI - L L^\dagger$ without relying on a floating-point rounding-error model, compute rigorous elementwise lower and upper enclosures of $L L^\dagger$ using hardware IEEE-754 directed rounding (`fesetround(FE_DOWNWARD)` and `fesetround(FE_UPWARD)`):
- Write $L = L_r + i L_i$. Because $L L^\dagger$ is Hermitian,
  $$\operatorname{Re}(L L^\dagger) = L_r L_r^T + L_i L_i^T, \qquad \operatorname{Im}(L L^\dagger) = L_i L_r^T - (L_i L_r^T)^T.$$
  Only **3 real matrix products** ($P_{rr} = L_r L_r^T$, $P_{ii} = L_i L_i^T$, $P_{ir} = L_i L_r^T$) are needed in each rounding mode (6 real products total, vs 4 real products in a single standard complex `ZGEMM`).
- For any real vectors $a, b$, every multiply satisfies $\operatorname{fl}_\downarrow(a_k b_k) \le a_k b_k \le \operatorname{fl}_\uparrow(a_k b_k)$ regardless of sign, and addition is monotone in both operands; hence accumulating the entire dot product under `FE_DOWNWARD` (resp. `FE_UPWARD`) yields a strict lower (resp. upper) bound on the exact sum. Negations are exact in IEEE-754, so the residual magnitudes $|R_{ij}|$ and final sum of squares $\|R\|_F^2$ are bounded strictly above in `FE_UPWARD` (compiled with `gcc -O3 -march=native -frounding-math -fno-fast-math`).

**Measured verification and wall times (2 threads):**
1. **Exactness check against 50-digit `mpmath` ($n = 64$, complex Hermitian):**
   - Pure-C OpenMP directed-rounding kernel: **0 / 12,288 entry violations**.
   - Exact $\|A - sI - LL^\dagger\|_F = 1.749 \times 10^{-13}$; hardware directed-rounding upper bound $= \mathbf{2.020 \times 10^{-12}}$ (11.6× exact residual, negligible impact on `L`).
2. **Critical hardware pitfall caught (`OpenBLAS` multi-thread MXCSR):**
   - Calling `fesetround` on the main thread works at $n = 64$ (single-threaded path: `100%` of entries have `hi > lo`), **but silently fails on half the matrix at $n \ge 512$ with `OPENBLAS_NUM_THREADS=2` (`frac(hi > lo) = 0.50`)** because OpenBLAS worker threads keep their own MXCSR register at `FE_TONEAREST`!
   - Re-verified with `OPENBLAS_NUM_THREADS=1` at $n = 512$: **`frac(hi > lo) = 1.000`** (`min(hi - lo) = 1.61e-13`). Thus a production verifier must either set `fesetround` inside its own thread pool (calling single-threaded BLAS/`faer` `Par::Seq` on row blocks) or use its own compiled `-frounding-math` kernel.
3. **Measured wall time vs standard float64 Cholesky and residual check (2 threads):**

| Side $n$ | Float64 Cholesky (s) | Float64 `L @ L^H` check (s) | 6-DGEMM directed-rounding cost (s) | Pure-C unblocked 2-thr directed-rounding (s) | Directed-rounding $\|R\|_F$ upper bound |
|---:|---:|---:|---:|---:|---:|
| 500 | 0.009 | 0.017 | **0.019** (1.12× f64 check) | 0.034 | `3.34e-13` |
| 1000 | 0.041 | 0.096 | **0.121** (1.26× f64 check) | 0.247 | `9.22e-13` |
| 2000 | 0.216 | 0.670 | **0.775** (1.16× f64 check) | 4.251 | `2.58e-12` |

**Takeaway (measured):** Replacing the binary64 rounding-error model on the Cholesky residual check with genuine hardware IEEE-754 interval arithmetic costs **only ~1.16× a single float64 `L @ L^H` check** (`0.78 s` at $n = 2000$, using per-worker-thread `fesetround` + single-threaded BLAS/`faer` on row strips) and tightens the error allowance to $\sim 10^{-12}$.

### 3.4 Calibrated `al-copies` Safeguard Gate (`scratch/algorithm-faster/check_er_and_safeguard.py`)

**Raw output:** `explore/algorithm-faster/data/safeguard_check.json`.
Root cause of `src/al-copies/safeguard.py` over-rejecting `runs/al-copies/frontier.json` by $10^4$–$10^8$: `forecast()` multiplies by `mag^2 = d * 1.02^(2j)` (despite columns being unit-normalized, `mag = 1`), by the full word count `r^j` (instead of symmetric space dimension `sqrt(binom(r+j-1, j))`), and by `r * sqrt(side_N)` in the lift term. Fixing just those three overcounts (`B = 1.0`, no extra state assumption):
- Passes **7 / 7** `runs/al-copies/frontier.json` rows (`r=5, k=8`: `4.59e4 → 2.95e-3 <= 0.0125`; `r=6, k=8`: `1.15e5 → 2.93e-3 <= 0.0125`; `r=8, k=6`: `50.3 → 2.30e-5`; `r=16, k=4`: `8.48e-2 → 2.56e-7`), **measured**.
- Still rejects **3 / 3** unguarded weak-entanglement stress tests ($t = 10^{-2}, 10^{-4}, 10^{-6}$: predicted errors `1.06e6`, `1.05e16`, `1.05e26`) while accepting guarded nodes at $t = 10^{-6}$, **measured**.

---

## 4. Tried, did not help

- **Skipping tangent projection of the L-BFGS gradient difference `y_mat` at large `rm` (`al-fast` `stiefel.rs`):** **measured** (2 threads, `d=20, r=400`, seed `20281610`). Dropping `project_tangent_c64(&x_trial, &mut y_mat)` saved 2 GEMMs per iteration and cut `lbfgs_ops_s` by 31–36% (`9.25s → 6.38s` at `m=800`; `5.70s → 3.63s` at `m=3200`), **but degraded convergence quality at fixed iteration count** (`U` worsened from `0.80651 → 0.81150` at `m=800`, and from `1.21222 → 1.26992` at `m=3200`, 25 iters) because the secant pair `(s, y)` lost manifold vector transport. Reverted before the final Prototype 2 benchmark.
- **Mirror-PDHG with uncalibrated step sizes for $E_R^{PPT}$ (`scratch/algorithm-faster/test_er_ppt_fast.py`):** stalled on `shared-d20-r400` (`0.2016` vs `0.04695` with Barzilai–Borwein projected gradient + Dykstra) and gave negative dual bounds due to dual oscillation.
- **Quantum PPT relative entropy ($E_R^{PPT}$) as a route to closing generic full-rank `d = 20, r = 400`:** **measured** `E_R^PPT <= 0.04733` bit on `shared-d20-r400` (`explore/algorithm-faster/data/er_ppt_ceiling.json`, 2 threads, 68.5 s; strictly PPT with $\lambda_{\min}(\sigma) = 1.41\times 10^{-6}, \lambda_{\min}(\sigma^\Gamma) = 1.00\times 10^{-6} \gg 8.9\times 10^{-13}$ binary64 EVD allowance). This cuts the repo's previous `0.2166` ceiling by **4.58×** and closes the gap between `ppt_log` (`0.03890`) and the entire quantum PPT relative-entropy family to at most `0.0084` bit, ruling out any PPT-relative-entropy-bounded method for reaching the `~0.55` upper bound on generic full-rank states.
- **Flat-clipped PPT cut matrix $Q$ inside `refit.optimize` + large PPT bands (`b >= 128`) at `r = 64` (`explore/algorithm-faster/data/proto_lower.json`):** Adding a flat-clipped $Q$ creates a high-multiplicity degenerate lowest eigenvalue that stalls Lanczos `eigsh(k=4, tol=3e-7)` for >300 s; tapering `Q` (`0.85 * Q`) and relaxing trial `eigsh` to `tol=2e-4, k=2` fixed it. Pushing the PPT band past `b = 64` at `r = 64` (`side = 2080`) degrades the bound (`est` drops from `-1.827` at `b=64` to `-1.945` at `b=128` and `-5.330` at `b=512`) because the positive-map penalty `ppt_cap` grows quadratically in the cut norm.

---

## 5. For the package

Three architectural decisions to make **before** wrapping the existing scripts into a user-facing package:

1. **One Rust core (`faer`/BLAS + Rayon) exposed to Python via PyO3 (no JSON subprocess bridge, shared state/spectral cache).**
   - *Why (measured + code inspection):* Today `al-race` spawns `al-fast` as a subprocess (`prover_roof`, 2.1–3.2 s) and duplicates $\rho^\Gamma$ construction and EVD across `caf`, `prover_roof`, `log_product`, and `al-fast/src/lower.rs`, burning ~75% of an 8 s cheap race budget on redundant work (`explore/algorithm-faster/data/profile_race.json`). In the heavy phase, `moments.setup` is computed twice (`src/al-race/alrace/race.py:232,262`), and Python loops in `operators.moment` take 54–92% of wall time (`explore/algorithm-faster/data/profile_python.json`). A single `StateContext` object in Rust holding `(rho, eig(rho), rho_pt, eig(rho_pt), marginals, support_basis, cached_moments)` eliminates all redundant EVDs, lets `al-race` skip `log_product`/`prover_roof` whenever `incumbent >= log2(||rho^Gamma||_1)`, and lets the boson moment builder run compiled (5–10× faster, with zero pickle/JSON serialization).
2. **Design the primal solver and boson kernels around two GPU-friendly batch primitives, and leave irregular/verification kernels on CPU.**
   - *Why (argued from kernel profiles):*
     - **Moves cleanly to GPU (high arithmetic intensity, regular dense BLAS / batched small EVD):**
       1. *Cold polar-projection + Stiefel descent:* dominated by wide GEMM (`T @ X`, `H @ X^H`) and $m$ independent $d\times d$ Hermitian EVDs (`atom_evd_s` is 78% at $d=100, r=32$ and scales linearly in $m$ up to $m=9600+$). Batched cuSOLVER / ROCm / Metal small-Hermitian EVD + cuBLAS HERK/GEMM map directly to this loop.
       2. *Boson spectral floor & refit (`side = 2000–10 000`):* dense Hermitian matvec (for LOBPCG / block Lanczos), packed/dense Cholesky (`cuSOLVER potrf`), and trailing GEMM residual check.
     - **Stays on CPU:**
       1. *Presolve, chart branch-and-bound, `radau`/Chebyshev node fitting, SLSQP/LP bundle steps, and race scheduling:* branchy, tiny matrices, latency-bound.
       2. *Independent directed-rounding residual verification:* relies on strict IEEE-754 MXCSR rounding-mode control (`FE_DOWNWARD`/`FE_UPWARD`) without fast-math fusion ambiguities (see Prototype 3).
   - *API implication:* Keep the `al-fast` upper-bound engine and `al-copies` boson-floor engine behind a thin `Backend` trait (`CpuFaer`, later `Cuda`/`Wgpu`) operating on contiguous column-major complex buffers (`[r, m]`, `[d, d, m]`, `[side, side]`), never per-atom heap `Vec`s or Python dicts of monomials.
3. **Decouple untrusted fast optimization from a small, independent, directed-rounding verifier (`verify_record`).**
   - *Why (argued + measured in Prototype 3):* Keeping the entire solver "pure" makes every speedup (mixed precision `c32`, approximate power iterations, loose-tol `eigsh`, GPU kernels, heuristic PPT band cuts) scary to touch. Instead, emit a compact, self-contained **witness record** — an explicit ensemble $A$ for `U`, and a field $(W, \text{poly}, \text{PPT cut } Q, \text{shift } s, \text{Cholesky factor } L)$ for `L` — and verify it once at the end in a ~300-line independent verifier using hardware IEEE-754 directed rounding (`FE_DOWNWARD`/`FE_UPWARD`) on CPU. Any fast heuristic (GPU, `c32`, randomized Lanczos) can produce the candidate; only the small verifier establishes `[L, U]`.

---

## 6. What you did not look at

- **Mixed signal plus noise with rank $\ge 2$ at 5–20% noise (`src/al-noise/coherent.py`, `src/al-noise/truncate.py`, `src/al-noise/local_noise.py`):** I read `nodes/al-noise.md` (Statement 1) and diagnosed why the uniform $-cI$ floor taxes the noise remainder by $-cp$, but did not prototype a multi-component local-shifted field or a boson-plus-complement pricing test for 2–8 dominant components.
- **Matrix-free LOBPCG / Lanczos on $\operatorname{Sym}^N(\mathbb{C}^r)$ without forming the $N$-copy matrix (`src/al-copies/matrix_free.py`):** I read `matrix_free.py` and profiled dense vs packed Cholesky (`stream.certify`), noting that matrix-free Lanczos still requires a lower-bound recovery step (Cholesky or Temple/Kato gap bound); without a cheap non-materialized lower-bound certificate (e.g., matrix-free Gershgorin/block-diagonal preconditioner or SOS dual), matrix-free eigensolvers alone only speed up the trial shift, which is already <15% of total time once `eigsh` tolerance is relaxed. I did not benchmark a matrix-free GPU matvec or SOS dual certificate.
- **Adaptive atom growth (`m` schedule) beyond cold polar-projection:** I replaced R-LBFGS cold-start with polar-projection at fixed `m` (`3200`, `9600`, `512`), but did not systematically benchmark doubling vs 1.5× vs pricing-seeded `m` schedules at medium rank (`r = 16–64`).
- **Non-PPT lower bounds for generic full-rank `d = 20, r = 400`:** My `E_R^PPT` measurement rules out the entire PPT relative-entropy family above `0.047` bit on `shared-d20-r400`, but I did not prototype a non-PPT family (such as $k$-extendible / DPS hierarchies on the full 400-dim space, squashed-entanglement / conditional-mutual-information bounds, or dual bounds derived directly from the nearly-product preparation structure found by `transport.py`).
- **Actual GPU execution or multi-node scaling:** No GPU was used (and all runs obeyed the 2-thread `bin/light` laptop limit); GPU speedups in Section 5 are marked **argued** / **guess**.
- **Exact rational / `mpmath` end-to-end replay of `al-simplex` (`src/al-simplex/`):** Only the 30-case `al-fast reference` suite was replayed on the prototype binary; `al-simplex` Python itself was not profiled.
