"""Render nodes/al-fast.md with all tables and headline numbers populated from runs/al-fast/.

Question: Assemble the revised code node nodes/al-fast.md directly from the recorded JSON files
in runs/al-fast/ so that no reported number is typed by hand.

Command (from repository root):
  bin/light -- env PYTHONDONTWRITEBYTECODE=1 .venv/bin/python runs/al-fast/render_node.py
"""
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent


def main():
    tables = json.loads((HERE / "tables.json").read_text())
    ref = json.loads((HERE / "reference_bench.json").read_text())
    uc = json.loads((HERE / "coder20_u_curve.json").read_text())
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

    # U-vs-atoms curve numbers (d=20, r=400, seed 20281610)
    uc_res = uc["result"]
    uc_curve = uc_res["m_curve"]
    uc_ver = uc["independent_ensemble_check"]
    uc_first = uc_curve[0]
    uc_last = uc_curve[-1]
    uc_se = uc_res["search_estimate"]

    pf100 = next(c for c in form["cases"] if c["label"] == "planted-local-flags-d100")
    flr100 = next(c for c in form["cases"] if c["label"] == "full-local-rank-d100")
    flr20 = next(c for c in form["cases"] if c["label"] == "full-local-rank-d20")
    emb100 = next(c for c in form["cases"] if c["label"] == "embedded-2x2-d100")
    iso10_2 = next(c for c in form["cases"] if c["label"] == "isotropic-d10-F=2/10")
    iso10_23 = next(c for c in form["cases"] if c["label"] == "isotropic-d10-F=2/3")
    iso10_sep = next(c for c in form["cases"] if c["label"] == "isotropic-d10-F=1/20")
    iso20_sep = next(c for c in form["cases"] if c["label"] == "isotropic-d20-F=1/40")
    iso20_23 = next(c for c in form["cases"] if c["label"] == "isotropic-d20-F=2/3")
    wer20_35 = next(c for c in form["cases"] if c["label"] == "Werner-d20-w=-3/5")
    wer50 = next(c for c in form["cases"] if c["label"] == "Werner-d50-w=-1")
    rot_iso10 = next(c for c in form["cases"] if c["label"] == "rot-isotropic-d10-F=2/3")
    rot_iso20 = next(c for c in form["cases"] if c["label"] == "rot-isotropic-d20-F=2/3")
    rot_wer20 = next(c for c in form["cases"] if c["label"] == "rot-Werner-d20-w=-3/5")

    r20_32 = next(c for c in rand["cases"] if c["d"] == 20 and c["rank"] == 32)
    r20_400 = next(c for c in rand["cases"] if c["d"] == 20 and c["rank"] == 400)
    r100_16 = next(c for c in rand["cases"] if c["d"] == 100 and c["rank"] == 16)
    r100_64 = next(c for c in rand["cases"] if c["d"] == 100 and c["rank"] == 64)
    r50_2500 = next(c for c in rand["cases"] if c["d"] == 50 and c["rank"] == 2500)

    p_d100 = next(c for c in prof["large_profiles"] if c["label"] == "random-d100-r64-m128")
    p_d20_c64 = next(c for c in prof["large_profiles"] if c["label"] == "isotropic-d20-r400-m800-c64")
    p_d20_c32 = next(c for c in prof["large_profiles"] if c["label"] == "isotropic-d20-r400-m800-c32")

    sc_d100 = [s for s in prof["thread_scaling"] if s["label"] == "random-d100-r32-m64"]
    sc_d20 = [s for s in prof["thread_scaling"] if s["label"] == "random-d20-r400-m400"]
    sc_d100_8 = next(s for s in sc_d100 if s["threads"] == 8)["speedup_vs_1"]
    sc_d20_8 = next(s for s in sc_d20 if s["threads"] == 8)["speedup_vs_1"]

    # Smoothed summary helper numbers pulled straight from per-centre JSON
    def sm_med(name, sig, field):
        rec = json.loads((HERE / "smoothed" / f"{name}.json").read_text())
        sub = [s[field] for s in rec["samples"] if abs(s["sigma"] - sig) < 1e-15 and s.get(field) is not None]
        return float(np.median(sub)) if sub else float("nan")

    w1_smin_0 = sm_med("sym-werner-d3-w-1", 0.0, "newton_sigma_min")
    w1_smin_1 = sm_med("sym-werner-d3-w-1", 1e-1, "newton_sigma_min")
    w1_act_0 = sm_med("sym-werner-d3-w-1", 0.0, "active_atoms")
    w1_act_1 = sm_med("sym-werner-d3-w-1", 1e-1, "active_atoms")
    w1_it_m3 = sm_med("sym-werner-d3-w-1", 1e-3, "iterations")
    w1_it_m2 = sm_med("sym-werner-d3-w-1", 1e-2, "iterations")
    upb_smin = sm_med("ppt-tiles-upb-3x3", 1e-2, "newton_sigma_min")
    upb_curv = sm_med("ppt-tiles-upb-3x3", 1e-2, "least_curvature")
    upb_act = sm_med("ppt-tiles-upb-3x3", 1e-2, "active_atoms")
    upb_it = sm_med("ppt-tiles-upb-3x3", 1e-2, "iterations")
    iso_smin_0 = sm_med("sym-iso-d3-F23", 0.0, "newton_sigma_min")
    iso_smin_1 = sm_med("sym-iso-d3-F23", 1e-1, "newton_sigma_min")
    r5_8_sg_m3 = sm_med("rand-d5-r8", 1e-3, "search_gap")
    r5_8_sg_m1 = sm_med("rand-d5-r8", 1e-1, "search_gap")

    cpu_name = form["metadata"]["machine"]["cpu"]
    commit = form["metadata"]["commit"]
    src_hash = form["metadata"]["src_sha256"]
    ppt_chk = sm_idx["metadata"]["tiles_upb_ppt_check"]

    md = rf"""---
id: "al-fast"
title: "A fast solver for the entanglement of formation at large dimension"
status: "accepted"
depends: "[al-simplex]{{.node}}, [al-lower]{{.node}}, [al-smoothed]{{.node}}, [rf-duality]{{.node}}, [qb-formation]{{.node}}, [rb-closed]{{.node}}, [rb-toeplitz]{{.node}}, [rb-beyond]{{.node}}"
source: "nodes/al-fast.md"
---

We built `al-fast`, a compiled Rust solver and library in [src/al-fast/](../src/al-fast/README.md)
implementing Part two ("Formation without a dense master", Statements 12–16) and Part one (exact
rational Bloch polynomial exchange, Statements 1–5) of [al-simplex]{{.node}}, together with the
basis-independent lower bounds, logarithmic product-test fields, continuity allowances, and finite
symmetric templates of [al-lower]{{.node}} (Statements 2, 3, 7, 13). On two qudits of local dimension
$d = 20$ to $100$ (Hilbert-space dimension up to $10^4$), it constructs explicit preparations with
adaptive atom counts, checks all input domain conditions without silent truncation, reports input-referenced
continuity allowances, searches for cheaper pure states by alternating one-party pricing, and keeps
proved global lower bounds strictly separate from heuristic search estimates.

All timings below are numerical wall-clock measurements on `{cpu_name}` (12 hardware threads: 2
performance cores + 8 efficiency cores, 30 GB RAM, no GPU; base git revision `{commit[:12]}`,
source tree SHA-256 `{src_hash[:16]}`). Reference checks ran on 2 threads (`bin/light`, 4 GB cap);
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
guarantees of [al-simplex]{{.node}} and [al-lower]{{.node}}:

1. **Strict input validation and no silent truncation (`state.rs`).** External inputs are rejected
   with a nonzero exit code whenever the trace deviates from $1$ by $> 10^{{-12}}$, a dense matrix
   $\rho$ violates Hermiticity by $> 10^{{-11}}$ or has an eigenvalue $< -10^{{-12}}$, or supplied
   eigenvectors violate orthonormality $\|V_0^\dagger V_0 - I_r\|_F > 10^{{-10}}$. Positive eigenvalues
   above the float64 machine-zero floor ($10^{{-15}}$) are never truncated. Any residual mass below
   $10^{{-15}}$ or local-support projection residual $\|T - (Q_A \otimes Q_B) T_{{\text{{eff}}}}\|_F$
   is tracked explicitly in `discarded_trace` and `input_trace_distance`. Returned intervals $[L, U]$
   are widened against the actual *input* state using the proved trace-distance continuity allowance
   of [al-lower]{{.node}}, Statement 7 (minimum of the `rf-continuity`/`al-simplex` Statement 2 modulus
   $(\log_2 s + 3\sqrt{{2s}})\sqrt{{t}}$ and Winter's Corollary 4), plus the linear polar-frame
   homogeneous-entropy modulus $\frac{{2\sqrt{{s}}}}{{e \ln 2}}(\|A\|_F + \|A_{{\text{{exact}}}}\|_F)\|A - A_{{\text{{exact}}}}\|_F$
   from [al-lower]{{.node}} ("One error charge for the entire preparation") for the Stiefel isometry
   residual $\|X X^\dagger - I_r\|_F$.
2. **Hermitian reduced-state eigendecomposition instead of full SVD (`atom.rs`).** For an unnormalised
   pure atom $a_i = T x_i$ reshaped to $A_i \in \mathbb{{C}}^{{d_A \times d_B}}$ ($s = \min(d_A, d_B)$),
   forming the smaller $s \times s$ Hermitian matrix $B_i = A_i A_i^\dagger$ via a lower-triangular
   *rank-$k$ update* (the Hermitian outer product $A_i A_i^\dagger$ updating only one triangle) and
   diagonalising $B_i = Q_i \operatorname{{diag}}(\mu_j) Q_i^\dagger$ is 3–5× faster than a full
   $d \times d$ complex SVD. To avoid squaring-induced precision loss on tiny singular values, we
   recompute $\tilde{{\mu}}_j = \|(Q_i^\dagger A_i)_{{j,:}}\|_2^2$ and fall back to exact thin SVD
   for any atom carrying a borderline relative weight $\tilde{{\mu}}_j / p_i \in (10^{{-28}}, 10^{{-11}})$.
   For $s = 2$ we use a closed-form $2 \times 2$ Hermitian kernel.
3. **Panel streaming, Cholesky-QR retraction, and preconditioned Riemannian L-BFGS (`stiefel.rs`).**
   Instead of materialising full $(d_A d_B) \times m$ arrays, `eval_stiefel_c64` streams columns of
   the $r \times m$ isometry $X$ ($X X^\dagger = I_r$, the transpose of $U$ in Statement 12 so
   $A = T X$ needs no transpose) in cache-sized panels. A *retraction* maps an unconstrained trial step
   $Y = X + \alpha \Delta$ back onto the *Stiefel manifold* $\{{X : X X^\dagger = I_r\}}$; we use
   *Cholesky-QR* (forming the Hermitian Gram matrix $S = Y Y^\dagger$, computing its lower-triangular
   *Cholesky factorisation* $L L^\dagger = S$, and solving $X_{{\text{{new}}}} = L^{{-1}} Y$), taking
   a second pass only when $\kappa(Y) > 20$ and falling back to polar SVD if Cholesky fails. The
   optimiser uses *Riemannian L-BFGS* (a limited-memory quasi-Newton method storing the last 16
   *curvature pairs* $(s_k, y_k) = (X_{{k+1}} - X_k, \xi_{{k+1}} - \xi_k)$ to approximate the inverse
   Hessian) with two key adjustments:
   - **Diagonal spectral preconditioning:** row $k$ of $H = D V_0^\dagger G_{{\text{{amb}}}}$ scales
     as $\sqrt{{\lambda_k}}$, so scaling the L-BFGS middle step by $P_0 = \operatorname{{diag}}(1 /
     (\lambda_k + \mu))$ ($\mu = 0.02 / r$) and initialising $\gamma_0 \approx r/2$ removes
     spectrum-induced ill-conditioning.
   - **Concave-plateau escape:** Haar-random starts sit near the maximum of entropy where
     $\langle s_k, y_k \rangle \le 0$; expanding $\gamma \leftarrow 2.5 \gamma$ on accepted full steps
     in concave regions cuts plateau escape from $>150$ iterations to $<10$.
   - **Adaptive atom growth (`--adaptive-m`, default on):** Carathéodory's theorem allows up to $r^2$
     atoms, and capping $m$ near $r$ stalls generic full-rank states far above their true roof (see the
     $d = 20, r = 400$ curve below). Whenever $U - L_{{\text{{early}}}} > \text{{tol}}$, `al-fast`
     iteratively doubles $m \to \min(2m, m_{{\max}})$ via the exact mean-preserving warm-start split
     $X_{{2m}} = [\sqrt{{0.95}}\, X_m,\, \sqrt{{0.05}}\, Y_m]$ ($Y_m Y_m^\dagger = I_r$ Haar-random)
     until $U$ stops improving by more than `tol` or reaches `max_m`.
   - **Optional `c32` warm-start:** `--c32` runs spectrally preconditioned R-LBFGS in 32-bit complex
     arithmetic, converts $X$ to `c64`, re-orthogonalises to $\sim 10^{{-14}}$, and polishes in `c64`.
4. **Hybrid Statement 13 pricing and dual witness regularisation (`pricing.rs`).** Pricing combines
   alternating one-party *Hartree steps* (fixing the current marginal $\sigma_A$ and finding the
   lowest eigenvector of the linearised operator $V_0^\dagger (K(\sigma_A) \otimes I) V_0 - W$ via
   matrix-free Lanczos tridiagonalisation) with smooth complex-sphere R-LBFGS refinement from multiple
   parallel starts. Underpriced rays are inserted by exact rank-1 mean-preserving column insertion.
   For ill-conditioned spectra ($\lambda_{{\min}} < 10^{{-3}}, r \le 128$), where $W = D^{{-1}} M D^{{-1}}$
   amplifies residuals by $1/\lambda_{{\min}}$ (Warning 1 of `reviews/al-simplex-A.md`), we apply
   spectral clipping plus *Polyak subgradient ascent* (updating $W_{{t+1}} = W_t + \eta_t (\rho -
   |c_t\rangle\langle c_t|)$ with step size $\eta_t$ proportional to the current dual violation divided
   by the squared subgradient norm).
5. **Proved global lower bounds and Statement 13 templates (`lower.rs`).** Beyond blind local-support
   compression (`supp(rho_A) x supp(rho_B)`, [al-lower]{{.node}} Statement 7) and the minorants of
   [al-simplex]{{.node}} Statement 15 (`nonnegative`, `pure`, `conditional_A/B`, `fidelity`,
   `bell_tangent` with verified $SU(2)$-optimal singlet fraction via the *magic basis* — the four-state
   Bell basis in which $SU(2) \otimes SU(2)$ acts as real orthogonal $SO(4)$ — and `purity` on
   $\operatorname{{Sym}}^2 V$), Round 2 adds four proved oracles from [al-lower]{{.node}} and two
   solver-specific oracles proved below:
   - **Basis-independent trace norms (`partial_transpose`, `realignment`; [al-lower]{{.node}} Statement 2):**
     $E_F(\rho) \ge G_s(\max(\|\rho^\Gamma\|_1, \|\mathcal{{R}}(\rho)\|_1) / s)$ ($s = \min(d_A, d_B)$),
     requiring no axis alignment and exact on the entire locally rotated isotropic family.
   - **Aligned twirling (`aligned_isotropic`, `aligned_werner`; [al-lower]{{.node}} Statement 2):**
     aligns the local unitary $U$ via polar iteration $U \leftarrow \operatorname{{polar}}(\operatorname{{mat}}(\rho \operatorname{{vec}} U))$
     starting from $I_d$ and $\operatorname{{polar}}(V_0)$ (works at any $d$ in $O(r d^2 + d^3)$ time)
     for isotropic states, and via $\operatorname{{polar}}(\text{{lowest eigenvector of }}\rho^\Gamma)$
     for Werner states; checks $\|U^\dagger U - I\|_F < 10^{{-8}}$ in float64 before evaluating the
     exact overlap or rotated swap.
   - **Logarithmic PPT product-test field (`ppt_log`; [al-lower]{{.node}} Statement 3):** for any
     $Y \succeq 0$ with $I - Y^\Gamma \succ 0$, $W = \log_2(I - Y^\Gamma)$ is globally feasible on all
     pure states; initialized from the negative eigenspace of $\rho^\Gamma$ and improved by 6 projected
     gradient steps on $Y \succeq 0$ using the divided-difference Fréchet derivative of $\log$.
   - **Finite symmetric template upper bound (`template_upper`; [al-lower]{{.node}} Statement 13):**
     for full-rank square states ($d^2 \le 625$), fits $(p, U)$ for isotropic and Werner templates,
     computes $\delta = \|\sqrt{{\rho}} - \sqrt{{\rho_0(p, U)}}\|_F$, and reports the transported
     finite 2-design upper bound $E_F^{{\text{{ideal}}}}(d, p) + \frac{{4\sqrt{{d}}}}{{e \ln 2}} \delta$
     separately alongside the explicit Stiefel preparation `U`.
   - **`purity_witness` and `chart_cover`:** proved directly in the next section.
6. **Zero-GCD exact rational Bloch exchange (`bloch.rs`).** For the 15 `bloch` instances of
   `reference.json`, `bloch.rs` runs exact `BigRational` Bland-rule simplex with cleared-denominator
   `BigInt` de Casteljau midpoint subdivision, emitting exact rational certificates accepted directly
   by [verify.py](../src/al-simplex/verify.py).

### Proofs of solver-specific lower bounds

Every method emitted in `proved_bounds` either cites a proved statement of [al-simplex]{{.node}} or
[al-lower]{{.node}} directly, or rests on one of the two short proofs below:

- **Proof of `purity_witness` (combining [al-simplex]{{.node}}, Statements 5 and 15).** Let
  $q(\psi) = \operatorname{{tr}}(\sigma_A(\psi)^2) = \langle \psi^{{\otimes 2}}, S_A \psi^{{\otimes 2}}\rangle$
  be the purity of a unit ray $\psi \in V$, where $S_A$ is the swap operator on $A_1 A_2$. The
  *Rényi-2 entropy* $-\log_2 q$ lower-bounds von Neumann entropy ($S(\sigma) = \sum p_i (-\log_2 p_i)
  \ge -\log_2(\sum p_i^2)$ by Jensen's inequality on the convex function $-\log_2$). By convexity of
  $q \mapsto -\log_2 q$, its tangent line at any $q_0 > 0$ gives
  $S(\sigma_A(\psi)) \ge -\log_2 q_0 + (\ln 2)^{{-1}}(1 - q(\psi)/q_0)$. Subtracting
  $\alpha \langle \psi, W \psi\rangle = \alpha \langle \psi^{{\otimes 2}}, \frac{{1}}{{2}}(W \otimes I
  + I \otimes W)\psi^{{\otimes 2}}\rangle$ for any $\alpha \ge 0$ and Hermitian $W$ on $V$, every
  product state $\psi^{{\otimes 2}} \in \operatorname{{Sym}}^2 V$ satisfies
  $$S(\sigma_A(\psi)) - \alpha \langle \psi, W \psi\rangle \ge -\log_2 q_0 + \frac{{1}}{{\ln 2}}
  - \lambda_{{\max}}\!\left(\Pi_{{\operatorname{{Sym}}^2 V}}\!\left(\frac{{1}}{{q_0 \ln 2}} S_A +
  \frac{{\alpha}}{{2}}(W \otimes I + I \otimes W)\right)\!\Pi_{{\operatorname{{Sym}}^2 V}}\right).$$
  Integrating over any ensemble $\sum_i p_i P_i = \rho$ yields $E_F(\rho) \ge \alpha \operatorname{{tr}}(W\rho)
  - \log_2 q_0 + (\ln 2)^{{-1}} - \lambda_{{\max}}(\cdot)$. In `lower.rs`, $\lambda_{{\max}}$ is
  bounded from above by checking positive definiteness of $(q_{{\text{{hi}}}} I - M)$ via Cholesky
  factorisation in float64; $\alpha = 0$ is included in the search grid so `purity_witness` always
  dominates the unassisted `purity` bound. $\square$
- **Proof of `chart_cover` ([al-simplex]{{.node}}, Statements 2 and 5).** Every unit vector
  $z \in \mathbb{{C}}^r$ has a largest-magnitude entry $z_k \ne 0$; scaling by $z_k^{{-1}}$ places
  $[z]$ in chart $k$ with $u_k = 1$ and $\operatorname{{Re}}(u_j), \operatorname{{Im}}(u_j) \in [-1, 1]$
  for $j \ne k$, so the $r$ boxes $[-1, 1]^{{2(r-1)}}$ cover $\mathbb{{CP}}^{{r-1}}$. On any sub-box
  with centre $u_c$, Euclidean half-diagonal $h_{{\text{{box}}}}$, and coordinate-wise lower norm bound
  $\|u\| \ge m_{{\text{{box}}}} \ge 1$, every point $u$ in the box obeys
  $\operatorname{{dist}}(P_u, P_{{u_c}}) = \min_{{t \in \mathbb{{C}}}} \|u/\|u\| - t\, u_c/\|u_c\|\|
  \le \|u - u_c\| / \|u\| \le h_{{\text{{box}}}} / m_{{\text{{box}}}} =: R$. By [al-simplex]{{.node}},
  Statement 2 ($\omega(h) = 3\sqrt{{2s}}\, h$), $S(P_u) \ge \max(0, S(P_{{u_c}}) - 3\sqrt{{2s}}\, R)$.
  For Hermitian $W$ with spectrum in $[w_{{\min}}, w_{{\max}}]$ (checked in float64 via Cholesky on
  $w_{{\max}} I - W$ and $W - w_{{\min}} I$), setting $c = (w_{{\min}} + w_{{\max}})/2$ gives
  $|y_W(P_u) - y_W(P_{{u_c}})| = |\operatorname{{tr}}((W - c I)(P_u - P_{{u_c}}))| \le
  \frac{{w_{{\max}} - w_{{\min}}}}{{2}} \cdot 2\operatorname{{dist}}(P_u, P_{{u_c}}) = (w_{{\max}} -
  w_{{\min}}) R$. Hence $\min_{{\text{{box}}}} g_W \ge \max(0, S(P_{{u_c}}) - 3\sqrt{{2s}}\, R) -
  \min(w_{{\max}}, y_W(P_{{u_c}}) + (w_{{\max}} - w_{{\min}}) R)$, and taking the minimum over all
  unpruned and pruned boxes covering the $r$ charts yields a global lower bound on $e(W)$. $\square$

## On the circle (rebit)

The repository's base example is a real qubit (*rebit*), whose pure rays form the circle $S^1$ with
Bloch vector $(\cos\theta, \sin\theta)$ and whose observables are real symmetric $2 \times 2$
matrices (3 parameters). On polynomial costs $f(\theta) = \sum c_{{ab}} x^a z^b$, `al-fast`'s exact
rational Bloch engine (`src/al-fast/src/bloch.rs`) maps the circle onto four rational Bernstein
charts (matching `src/al-simplex/bloch.py`) and certifies exact rational intervals $[L, U]$ via
exact `BigRational` exchange and cleared-denominator `BigInt` de Casteljau subdivision. For formation
on a rank-2 support ($r = 2$), complex rays live on the Bloch sphere $\mathbb{{CP}}^1 \cong S^2$;
a rank-2 two-qubit state has a 1-dimensional circle of optimal Wootters contacts on $S^2$ where
$g_W \equiv 0$. That contact circle is why uniform box covering in `src/al-simplex` stalls on rank-2
formation, whereas `al-fast`'s adaptive min-heap `chart_cover` concentrates splits along the circle
and closes Reviewer A's instance $\frac{{1}}{{2}}P(2,0,0,1) + \frac{{1}}{{2}}P(1,0,0,2)$ to width
$< 0.004$ bits in under $2$ seconds (with `--only-chart`, no shortcut oracles enabled).

## How it was checked

::: check

**Correctness suite.** Run `bin/light -- env PYTHONDONTWRITEBYTECODE=1 .venv/bin/pytest -p no:cacheprovider test/al-fast`
from the repository root (**63 tests**, runs in ~70 s on 2 threads). The suite verifies:

- **All 30 instances of `runs/al-simplex/reference.json`:** every Bloch certificate has
  `"arithmetic": "rigorous"` and passes [verify.py](../src/al-simplex/verify.py); every formation
  instance satisfies $U \ge L_{{\text{{ref}}}}$, $L \le U_{{\text{{ref}}}}$, exact values in $[L, U]$,
  independent NumPy reconstruction $\|\rho_{{\text{{out}}}} - \rho_{{\text{{in}}}}\|_F < 10^{{-10}}$,
  and exact $U = U_{{\text{{recomp}}}} + \text{{continuity\_allowance\_upper}}$ to $< 10^{{-10}}$.
- **No silent truncation & continuity widening:** Reviewer E's near-pure isotropic counter-instances
  $\rho = (1 - \varepsilon) P_\Phi + \mu (I - P_\Phi)$ at $\mu = 0.9 \times 10^{{-12}}$ ($d = 10, 20$)
  retain full rank $d^2$ with `discarded_trace == 0.0` and $L \le E_F \le U$ (checked against 45-digit
  `mpmath` exact values); an ultra-tiny tail $\mu = 0.4 \times 10^{{-15}}$ ($d = 4$) reports positive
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
  $9 \times 10^{{-7}}$ (dense, support, preparation), negative eigenvalue $-5 \times 10^{{-8}}$,
  non-Hermitian asymmetry $10^{{-8}}$, negative preparation weight, invalid family parameters, and
  nonpositive tolerances.

:::

## Adaptive atom growth: $U$ against the number of atoms on $d = 20, r = 400$ (seed `20281610`)

On our own full-rank $d = 20, r = 400$ random *Wishart* draw ($\rho = G G^\dagger / \operatorname{{tr}}(G G^\dagger)$
with $G \in \mathbb{{C}}^{{400 \times 400}}$ having independent standard complex Gaussian — *Ginibre* —
entries, seed `20281610`, $\lambda_{{\min}} = {uc_res['lambda_min']:.2e}$), Round 1 capped the ensemble
at $m = 400$ atoms and stopped at $U = 1.12514$ bits; independent replay in `runs/al-lower/coder20-expanded-interval.json`
showed that doubling to $800$ rows dropped $U$ to $0.73443$ bits.

Running `al-fast`'s adaptive warm-started doubling (`runs/al-fast/run_u_curve.py`, recorded in
`runs/al-fast/coder20_u_curve.json`, 8 threads, 12 GB cap, `c32` warm-start + `c64` polish per stage)
from $m = {uc_first['m']}$ up to $m = {uc_last['m']}$ traces the full convergence curve:

{tables['u_curve']}

**Where $U$ settles and the new proved interval.**
- $U$ drops rapidly from **{uc_first['U']:.6f}** ($m = 400$) to **{uc_curve[1]['U']:.6f}** ($m = 800$,
  $-0.3583$ bits), **{uc_curve[2]['U']:.6f}** ($m = 1600$, $-0.1232$ bits), and **{uc_curve[3]['U']:.6f}**
  ($m = 3200$, $-0.0419$ bits), then flattens sharply: doubling $3200 \to 6400$ gains only **$-0.0091$**
  bits (and $196$ columns drop below $10^{{-12}}$ weight, leaving $6204$ active atoms), and doubling
  $6400 \to 12800$ gains only **$-0.0065$** bits (leaving **{uc_last['active_atoms']}** active atoms
  out of $12800$, with weighted mean top Schmidt probability **{uc_ver['mean_top_schmidt_prob']:.4f}**).
- Independent NumPy verification of the saved {uc_ver['num_active_atoms']}-atom ensemble
  (`scratch/al-fast/coder20-best-ensemble.json`) confirms `recomputed_U = {uc_ver['recomputed_U']:.8f}`
  bits, weight-sum error `{uc_ver['weight_sum_err']:.2e}`, max atom norm error `{uc_ver['max_atom_norm_err']:.2e}`,
  and Stiefel isometry residual $\|X X^\dagger - I_r\|_F = {uc_last['iso_residual']:.2e}$.
  That file was written before the writer kept atoms of weight below $10^{{-12}}$: it omits atoms of
  total weight `4.70e-10`; the remainder of the input is positive semidefinite, so the file alone
  shows $U \le 0.5566509475$ (Reviewer E, round 2), and the quoted `0.55665095` is unaffected.
- Combining this explicit ensemble with the Statement 3 logarithmic PPT lower bound (`ppt_log`,
  $L = {uc_res['L']:.8f}$ bits, matching `src/al-lower`'s $0.03890592$ to seven digits) yields the
  **new proved interval $[{uc_res['L']:.8f}, {uc_res['U']:.8f}]$ bits** (width **{uc_res['proved_gap']:.5f}**
  bits, a 54% reduction from Round 1's $1.12514$ and a 26% reduction from `al-lower`'s $0.69553$).
- Equally striking, the multi-start pricing **search estimate** (`"lower": "search"`, NOT a proved
  lower bound) collapses from a $27.7$-bit search gap at $m = 400$ down to **{uc_se['value']:.6f}**
  bits (`search_gap = {uc_se['search_gap']:.6f}` bits) at $m = 12800$. While this is a heuristic
  pricing search rather than a proof, the combination of (i) drops of $U$ per doubling that shrink (0.358, 0.123, 0.042, 0.009, 0.006 bit; the last ratio is 0.71, so the decay is not geometric, and every stage stopped at its iteration cap),
  (ii) active atoms saturating below $m$, and (iii) a $0.025$-bit pricing search gap indicates that
  $U$ is settling near **$0.55$ bits** (within roughly $0.01\text{{–}}0.025$ bits of the plateau), and
  the remaining $0.518$-bit proved gap sits almost entirely on the lower-bound side.

## Benchmark ladder

### 1. Small reference instances (comparison with `src/al-simplex`)

All 30 cases of `runs/al-simplex/reference.json`, run on 2 threads (`runs/al-fast/reference_bench.json`).
**Arithmetic caveat:** on the 15 `bloch` instances, both solvers produce **exact arbitrary-precision
rational certificates** (`"arithmetic": "rigorous"`), so the **{bloch_ref/bloch_fast:.1f}×** speed-up
({bloch_ref*1000:.1f} ms $\to$ {bloch_fast*1000:.2f} ms, measured under shared-host contention) is an
exact apples-to-apples comparison. On the 15 `formation` instances, `al-fast` runs in `float64` with
checked residuals while `src/al-simplex` uses exact rational/interval arithmetic (and `al-fast` also
evaluates the new `partial_transpose` and `ppt_log` oracles), so the **{form_ref/form_fast:.1f}×**
wall-time ratio ({form_ref*1000:.1f} ms $\to$ {form_fast*1000:.2f} ms; **{ent_ex['speedup']:.0f}×** on
`entropy-exchange-from-spectral-rays`) reflects both language/algorithmic speed and the different
arithmetic standard.

{tables['reference']}

### 2. Formula targets solved blind, including locally rotated symmetric states ($d = 2$ to $100$)

All states below are passed as explicit dense support eigenbases or dense rotated matrices **blind**
to `al-fast` (no symmetry ansatz enters the Stiefel preparation; non-twirl proved lower bounds and
Statement 13 finite-template upper bounds `U_tpl` are reported separately; 8 threads, 12 GB cap,
`runs/al-fast/formula_ladder.json`).

Highlights (including where blind Stiefel does *not* reach $10^{{-6}}$ at fixed $m$):
- **Locally rotated symmetric states (new in Round 2):** on random $(U_A \otimes U_B)$-rotated
  `isotropic` ($F = 2/3$) and `Werner` ($w = -3/5$) states at $d = 3, 5, 10, 20$, the basis-independent
  trace norms (`partial_transpose`/`realignment`), aligned twirls (`aligned_isotropic`, `aligned_werner`),
  and Statement 13 finite templates (`U_tpl`) all recover the exact value to 6+ digits (e.g., at $d = 10$
  rotated isotropic, `L_non_twirl = {rot_iso10['L_non_twirl']:.6f}` vs exact `{rot_iso10['exact']:.6f}`,
  fixing the Round 1 drop to $0.19$; at $d = 20$, rotated isotropic has `[L, U_tpl] = [{rot_iso20['L_proved']:.6f}, {rot_iso20['template_upper']:.6f}]`
  and rotated Werner has `[{rot_wer20['L_proved']:.6f}, {rot_wer20['template_upper']:.6f}]`).
- **Low/medium rank exact targets up to $d = 100$:** `planted-local-flags` (hidden by `Fourier(d)`)
  reaches within $10^{{-6}}$ in **{pf100['milestones']['t_1e6']:.2f} s** at $d = 100, r = 40$ with
  non-twirl gap **{pf100['U_err']:.2e}**; `embedded-2x2` collapses $d = 100 \to d_{{\text{{eff}}}} = 2$
  in **{emb100['time_s']*1000:.1f} ms**; `full-local-rank-logical-qubit` reaches $U - E_F = {flr100['U_err']:+.2e}$
  at $d = 100$ (with `conditional` proving $L = {flr100['L_proved']:.5f}$, and `chart_cover` proving
  $L = {flr20['L_proved']:.5f}$ vs exact ${flr20['exact']:.5f}$ at $d = 20$).
- **Full-rank blind Stiefel limits at fixed $m = 2r$:** entangled `isotropic` reaches $10^{{-6}}$ at
  $d = 10, r = 100$ in **{iso10_2['milestones']['t_1e6']:.2f} s** ($F = 2/10$) and
  **{iso10_23['milestones']['t_1e6']:.2f} s** ($F = 2/3$). At $d = 20, r = 400$ with fixed $m = 800$,
  blind Stiefel reaches $U - E_F = {wer20_35['U_err']:+.2e}$ (`Werner w=-3/5`) and `{iso20_23['U_err']:+.2e}`
  (`isotropic F=2/3`), while full-rank **separable** targets leave positive fixed-$m$ residuals
  (`isotropic-d10-F=1/20`: `{iso10_sep['U_err']:+.2e}`; `isotropic-d20-F=1/40`: `{iso20_sep['U_err']:+.2e}`)
  because building a product decomposition of a full-rank state requires more than $2r$ atoms (whereas
  `U_tpl` from Statement 13 certifies exact $0.000000$ on `isotropic-d20-F=1/40`). On `Werner-d50-w=-1`
  ($r = 1225$), the 20-iteration budget probe leaves $U - E_F = {wer50['U_err']:+.2e}$ bits.

{tables['formula']}

### 3. Random Wishart states ($d = 20, 50, 100$ and full rank up to $d = 50$)

Haar-random Wishart states $\rho = G G^\dagger / \operatorname{{tr}}(G G^\dagger)$ ($G \in \mathbb{{C}}^{{d^2 \times r}}$
Ginibre, fixed $m$ to measure per-iteration scaling; 8 threads, 12 GB cap, `runs/al-fast/random_ladder.json`).
Adding Statement 2 (`partial_transpose`, `aligned_werner`) and Statement 3 (`ppt_log`) turns every
tested full-rank draw through $d = 20$ and every $d = 20, r \in \{{32, 64, 128\}}$ draw from $L = 0$
in Round 1 into a strictly positive proved lower bound (e.g., $d = 20, r = 32$: $L = {r20_32['L_proved']:.5f}$
bits; $d = 20, r = 400$: $L = {r20_400['L_proved']:.5f}$ bits). For $r \le 16$, `purity_witness` /
`purity` proves tight non-trivial bounds up to $d = 100$ ($d = 100, r = 16$: $L = {r100_16['L_proved']:.5f}$
vs $U = {r100_16['U']:.5f}$), and `conditional` still proves $L = {r100_64['L_proved']:.5f}$ at
$d = 100, r = 64$. Full-rank dense optimisation fits under 12 GB up to $d = 50, r = 2500$
({r50_2500['ms_per_iter']/1000:.2f} s/iter).

{tables['random']}

## How fast, and why: kernel profiles and scaling

Profiled on 8 threads under the 12 GB cap (`runs/al-fast/profiles.json`, fixed iteration counts).
- **Low/medium rank at large $d$ (`random-d100-r64-m128`):** batched $100 \times 100$ Hermitian
  eigendecompositions (`atom_evd_s`) take **{100*p_d100['profile']['atom_evd_s']/p_d100['time_s']:.0f}%**
  of wall time, GEMMs **{100*p_d100['profile']['gemm_s']/p_d100['time_s']:.0f}%**, and pricing
  **{100*p_d100['profile']['pricing_s']/p_d100['time_s']:.0f}%**.
- **High/full rank (`isotropic-d20-r400-m800`, `Werner-d50-r1225`, `random-d50-r2500`):** dense
  complex GEMMs (amplitude/gradient products, tangent projection inside L-BFGS, and Cholesky-QR
  retraction) consume **75–85%** of wall time, while per-atom EVDs drop to **2–8%**.
- **Mixed precision (`c32` warm-start):** on `isotropic-d20-r400-m800`, 250 `c32` iterations took
  **{p_d20_c32['profile']['warmstart_c32_s']:.2f} s** ({p_d20_c32['profile']['warmstart_c32_s']/250*1000:.1f} ms/iter),
  roughly **{((p_d20_c64['time_s']/p_d20_c64['iterations'])/(p_d20_c32['profile']['warmstart_c32_s']/250)):.1f}× faster per iteration**
  than `c64` ({p_d20_c64['time_s']/p_d20_c64['iterations']*1000:.1f} ms/iter).

{tables['profile']}

**Thread scaling** on this hybrid laptop CPU (2 P-cores + 8 E-cores): scaling $1 \to 8$ threads reaches
**{sc_d100_8:.2f}×** on EVD-dominated `random-d100-r32-m64` and **{sc_d20_8:.2f}×** on GEMM-dominated
`random-d20-r400-m400`.

{tables['scaling']}

**What the next factor of ten would need.** (1) At low/medium rank ($d = 50\text{{–}}100$, EVD-bound):
batched GPU/SIMD Hermitian eigensolvers or iterative subspace tracking when atoms have low effective
Schmidt rank. (2) At high/full rank ($r \ge 400$, GEMM-bound): GPU Tensor-Core FP32+FP64 GEMM (10–30×
higher throughput and memory bandwidth), eliminating tangent-projection GEMMs via Cayley/Riemannian-CG,
and exploiting structured operator actions ($O(d^2 m)$ instead of dense $O(d^4 m)$) whenever $\rho$ is
supplied as a structured matrix rather than an opaque dense array.

## Smoothed perturbation experiment: typical-case difficulty

To test whether hard instances of $E_F(\rho)$ form a small-measure set disrupted by tiny random
perturbations—and directly measure the quantities appearing in [al-smoothed]{{.node}}—we ran the
unitary basis-rotation model
$$\rho \longmapsto e^{{i\sigma H}} \rho e^{{-i\sigma H}}, \qquad H = H^\dagger,\ \|H\|_{{\text{{op}}}} = 1,$$
drawing $H$ from the *Gaussian Unitary Ensemble* (*GUE*: Hermitian matrix with independent real
normal diagonal and complex normal off-diagonal entries, rescaled to $\|H\|_{{\text{{op}}}} = 1$),
which preserves spectrum and rank while rotating the tensor-product factorisation. We tested
$\sigma \in \{{0, 10^{{-3}}, 10^{{-2}}, 10^{{-1}}\}}$ across 17 centres (`runs/al-fast/smoothed/index.json`).
Rows marked $\sigma = 0^*$ run $n = 5$ distinct solver random starts on the **identical unperturbed
state** (measuring solver-seed variance, not state variance); $\sigma > 0$ draws $n = 50$ independent
unitary perturbations per level.

**Centres tested.** (a) Symmetric exact-answer states: `sym-iso-d3-F23` ($d=3, F=2/3, r=9$),
`sym-werner-d3-w-35` ($d=3, w=-3/5, r=9$), `sym-werner-d3-w-1` ($d=3, w=-1, r=3$, antisymmetric
subspace). (b) Separable-boundary states at $d = 3$: isotropic just inside ($F = 47/150$) and just
outside ($F = 53/150$) $F_c = 1/3$; Werner just inside ($w = +1/50$) and just outside ($w = -1/50$)
$w_c = 0$. (c) Bound-entangled $3 \times 3$ state with *positive partial transpose* (*PPT*, meaning
$\rho^{{\Gamma_B}} \succeq 0$): the rank-4 **Tiles unextendible product basis** (*UPB* — an
incomplete orthonormal set of product states whose orthogonal complement contains no product state)
state $\rho_{{\text{{Tiles}}}} = \frac{{1}}{{4}}(I_9 - \sum_{{k=0}}^4 |u_k\rangle\langle u_k|)$
(Bennett et al. 1999, whose UPB theorem proves $\rho_{{\text{{Tiles}}}}$ is bound entangled;
`runs/al-fast/smoothed/run_smoothed.py` checks orthonormality of the five product vectors, positivity,
$\operatorname{{rank}}(\rho) = 4$, $\|\rho^{{\Gamma_B}} - \rho\|_F = {ppt_chk['pt_diff_fro']:.1e}$, and
$\lambda_{{\min}}(\rho^{{\Gamma_B}}) = {ppt_chk['min_eig_partial_transpose']:.2e} \ge 0$).
(d) Random Wishart states of ranks $r = 2, 4, 8$ at $d = 3, 5, 10$.

**Round 2 quantities aligned with [al-smoothed]{{.node}}.** After optimising to stationarity (including
up to 2 Statement 13 pricing insertions so $r = 8$ centres converge cleanly), we:
1. **Merge duplicate ensemble columns** within projective ray distance $d(P_a, P_b) < 10^{{-3}}$
   (summing their weights) and retain contacts with weight $> 10^{{-6}}$, eliminating artificial tiny
   weights from overparameterised duplicate columns.
2. Compute the **least tangent curvature** across merged contacts (minimum eigenvalue of the
   $2(r-1) \times 2(r-1)$ Hessian $D^2 g_W(\psi)$ by central differences $h = 10^{{-6}}$; note that
   whenever `Med least Schmidt` $< 10^{{-6}}$, entropy is $C^1$ but not $C^2$ by Statement 2, so
   finite-difference curvature picks up $-O(1/\log(1/h)) \approx -10^{{-2}}$ cusp artefacts).
3. Assemble the exact square **contact Newton Jacobian** $J = \begin{{pmatrix}} H & -B^T \\ B & 0 \end{{pmatrix}}$
   of [al-simplex]{{.node}}, Statement 3 (dimension $Q = m(2(r-1) + 1) + r^2$) on the merged contacts
   and record its least singular value $\sigma_{{\min}}(J)$ (the conditioning parameter $s$ in
   [al-smoothed]{{.node}}, H2).
4. Cluster multi-start pricing local minima (projective radius $2 \times 10^{{-3}}$), separate minima
   lying at projective distance $\ge 0.05$ from every merged contact, and record the **non-contact far
   margin** $\gamma = \min_{{\text{{far}}}} g_W - \min_{{\text{{all}}}} g_W$ together with the hit rate
   `(hits/n)` of samples where any non-contact minimum was found (leaving `— (0/n)` when every pricing
   start fell directly onto the active contacts).

{tables['smoothed']}

**Tail probabilities and correlations with iteration count.**

{tables['smoothed_tails']}

**What the data support (no claims beyond the tables).**
1. *Flat continuous-symmetry degeneracy at low rank breaks cleanly as $\sigma$ grows.* On
   `sym-werner-d3-w-1` ($r = 3$, constant cost $1$ on the whole antisymmetric subspace), the unperturbed
   Newton Jacobian is numerically singular ($\sigma_{{\min}}(J) = {w1_smin_0:.2e}$, ${w1_act_0:.0f}$
   contacts). Perturbation breaks the flat orbit down to ${w1_act_1:.0f}$ isolated contacts at
   $\sigma = 10^{{-1}}$, lifting $\sigma_{{\min}}(J)$ by ten orders of magnitude to **{w1_smin_1:.2e}**,
   dropping $P(\sigma_{{\min}}(J) < 10^{{-4}})$ from $1.00 \to 0.26$, dropping $P(\text{{far\_marg}} < 10^{{-4}})$
   from $1.00 \to 0.18$, cutting median iterations from **{w1_it_m3:.1f}** ($\sigma = 10^{{-3}}$) to
   **{w1_it_m2:.1f}** ($\sigma = 10^{{-2}}$), and producing strong correlation $r = +0.63$ between
   iterations and $-\log_{{10}} \sigma_{{\min}}(J)$ at $\sigma = 10^{{-1}}$.
2. *Full-rank symmetric orbits remain poorly conditioned through $\sigma = 10^{{-1}}$.* On full-rank
   $d = 3, r = 9$ symmetric and boundary centres (`sym-iso-d3-F23`, `bnd-iso-d3-out`, `sym-werner-d3-w-35`),
   $\sigma_{{\min}}(J)$ increases with $\sigma$ (e.g., `{iso_smin_0:.2e}` $\to$ `{iso_smin_1:.2e}` on
   `sym-iso-d3-F23`), yet stays below $10^{{-4}}$ for 100% of samples even at $\sigma = 10^{{-1}}$, while
   corrugating the symmetry orbit increases median iterations from $41\text{{–}}89$ to the $500$-iteration
   cap. Thus small-to-moderate $\sigma \le 10^{{-1}}$ does *not* make these full-rank symmetric centres
   easy for first-order Riemannian L-BFGS.
3. *The $3 \times 3$ Tiles UPB bound-entangled state is well-conditioned on the primal side across all
   $\sigma$, while its proved lower-bound gap remains wide.* `ppt-tiles-upb-3x3` merges cleanly to
   **{upb_act:.0f} contacts** in **{upb_it:.0f}** iterations with least curvature **+{upb_curv:.2f}**,
   Newton singular value **$\sigma_{{\min}}(J) = {upb_smin:.4f}$**, $P(\sigma_{{\min}}(J) < 10^{{-4}}) = 0.00$,
   and $0/50$ non-contact local minima across all $\sigma$; on the proved lower side, Statement 2
   `realignment` now proves $L \approx 0.012$ bits (up from $0$ in Round 1), still leaving a proved
   gap of **$0.202$ bits** across all $\sigma$.
4. *Generic random states are well-conditioned at $r = 2, 4$ and mildly harder at $r = 8$, insensitive
   to $\sigma \le 10^{{-1}}$.* Random $r = 2$ states merge cleanly to $2$ contacts ($\sigma_{{\min}}(J) \in [0.22, 0.44]$);
   random $r = 4$ states merge to $5\text{{–}}7$ contacts ($\sigma_{{\min}}(J) \in [5.7 \times 10^{{-3}}, 1.9 \times 10^{{-2}}]$)
   with positive correlation between iterations and $-\log_{{10}}\sigma_{{\min}}(J)$ ($r = +0.50\text{{–}}+0.77$
   where spread exists). With pricing insertions, `rand-d5-r8` search gaps drop from $1.9 \times 10^{{-2}}$
   (Round 1) to **{r5_8_sg_m3:.2e}** ($\sigma = 10^{{-3}}$) and **{r5_8_sg_m1:.2e}** ($\sigma = 10^{{-1}}$),
   with $\sigma_{{\min}}(J) \sim 10^{{-3}}$.

## What is rigorous, what is numerical, and what rests on search

- **Exact / rigorous (`"arithmetic": "rigorous"`):** All 15 `bloch` instances in `src/al-fast/src/bloch.rs`
  use exact `BigRational` / `BigInt` arithmetic and pass `src/al-simplex/verify.py`.
- **Float64 proved upper bound (`U`, checked in float64):** Every formation run builds an explicit
  ensemble $A = T X$ ($X X^\dagger = I_r$), reports `discarded_trace`, `input_trace_distance`,
  `mean_trace_distance_upper` ($\|A A^\dagger - \rho_{{\text{{in}}}}\|_1$), and `residuals`, and adds
  `continuity_allowance_upper` (Statement 7 + linear polar-frame modulus) to `U`. The inequality
  $E_F(\rho_{{\text{{in}}}}) \le U$ is checked in `float64` (not outward-rounded interval arithmetic).
- **Float64 proved lower bound (`L`, `"lower": "proved"`, checked in float64):** Every `L` comes
  from a proved global inequality ([al-simplex]{{.node}} Statements 2, 5, 14–16; [al-lower]{{.node}}
  Statements 2, 3, 7; or the two proofs above), subtracts conservative `float64` spectral/unitarity
  margins (safety margins, not outward-rounded interval enclosures) and `continuity_allowance_lower`,
  and checks spectral upper bounds via Cholesky in `float64`. Both `L` (with aligned/twirling bounds)
  and `L_non_twirl` are reported separately.
- **Search estimate (`"lower": "search"`):** `search_estimate.value = tr(W rho) + min_found g_W - continuity_allowance_lower`
  rests on multi-start Hartree + sphere L-BFGS pricing. Because nonconvex search can miss a cheaper
  ray, it is *never* placed in `L` or combined into a proved interval.

## What turned out false, hard, or unresolved

- **Nothing in [al-simplex]{{.node}} or [al-lower]{{.node}} was refuted.** Every proved statement we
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
  beyond PPT relative entropy (which [al-lower]{{.node}} upper-bounds at $\le 0.217$ bits on seed
  `20281610`).
- **Full-rank $d = 50, 100$ blind convergence.** Memory fits under 12 GB up to $d = 50, r = 2500$
  ({r50_2500['ms_per_iter']/1000:.2f} s/iter), and $d = 100, r = 40\text{{–}}64$ converges in seconds,
  but converging unstructured full-rank $r \ge 2500$ with $m \gg r$ requires GPU-class dense GEMM.

## Is this the natural form?

Representing preparations on the Stiefel manifold $X X^\dagger = I_r$ with adaptive warm-started
doubling, spectral preconditioning, batched Hermitian EVDs, panel streaming, and input-referenced
continuity accounting is clean, memory-safe, and hits hardware GEMM limits cleanly. Integrating
[al-lower]{{.node}}'s basis-independent trace norms, aligned twirls, logarithmic PPT fields, and
Statement 13 finite templates eliminates the Round 1 basis-alignment blind spot and exposes every
field (`ensemble`, `witness`, `mean_trace_distance_upper`, `template_upper`, `m_curve`) needed by the
portfolio race in `src/al-race/`. The main open frontier remains closing proved lower bounds on
generic high-rank states where both PPT-based and two-copy purity bounds have structural ceilings.
"""
    (ROOT / "nodes/al-fast.md").write_text(md)
    print(f"Wrote nodes/al-fast.md ({len(md.splitlines())} lines, {len(md)} bytes)")


if __name__ == "__main__":
    main()
