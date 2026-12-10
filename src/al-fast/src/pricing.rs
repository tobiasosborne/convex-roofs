//! Statement 13 pricing (alternating one-party Hartree iteration with matrix-free Lanczos
//! + multi-start complex-sphere Riemannian L-BFGS) and exact mean-preserving column insertion.
//!
//! IMPORTANT HONESTY NOTE:
//! Any lower estimate produced by this module is a SEARCH estimate ("lower": "search"),
//! NEVER a proved lower bound. Only global inequalities in `lower.rs` produce "proved" bounds.

use crate::atom::AtomWorkspace64;
use crate::rng::Rng;
use crate::state::{c64_new, SupportState, C64};
use crate::stiefel::{eval_stiefel_c64, retract_cholesky_qr_c64, ProfileStats};
use faer::linalg::matmul::matmul;
use faer::mat::{MatMut, MatRef};
use faer::{Accum, Mat, Par, Side};
use rayon::prelude::*;
use std::time::Instant;

const INV_LN2: f64 = std::f64::consts::LOG2_E;

#[derive(Clone, Debug)]
pub struct PricingResult {
    /// Best (lowest) reduced cost g_W(c) = S(sigma_A(V0 c)) - c^H W c found by search.
    pub min_reduced_cost: f64,
    /// Unit vector c in C^r achieving min_reduced_cost.
    pub best_c: Vec<C64>,
    /// Entanglement entropy of best_c.
    pub best_entropy: f64,
    /// Witness expectation c^H W c of best_c.
    pub best_witness_val: f64,
    /// Number of starts evaluated.
    pub starts_tried: usize,
    /// Number of matrix-free operator applications.
    pub matvecs: usize,
}

#[derive(Clone, Debug)]
pub struct PricingConfig {
    pub num_starts: usize,
    pub hartree_iters: usize,
    pub sphere_lbfgs_iters: usize,
    pub lanczos_steps: usize,
    pub seed: u64,
}

impl Default for PricingConfig {
    fn default() -> Self {
        Self {
            num_starts: 16,
            hartree_iters: 12,
            sphere_lbfgs_iters: 40,
            lanczos_steps: 24,
            seed: 0x51a7_2026_1210,
        }
    }
}

/// Evaluate g_W(c) = S(sigma_A(V0 c)) - c^H W c and its Euclidean gradient in C^r:
/// grad_c = V0^H (K(sigma_A) \otimes I) (V0 c) - W c. Uses faer AVX2 GEMV.
fn eval_ray_price(
    state: &SupportState,
    w: &Mat<C64>,
    c: &[C64],
    ws: &mut AtomWorkspace64,
    v_buf: &mut [C64],
    g_amb: &mut [C64],
    grad_out: &mut [C64],
    need_grad: bool,
) -> (f64, f64, f64) {
    let dim = state.da * state.db;
    let r = state.r;
    // v = V0 * c
    let c_col = MatRef::from_column_major_slice(c, r, 1);
    {
        let v_col = MatMut::from_column_major_slice_mut(v_buf, dim, 1);
        matmul(
            v_col,
            Accum::Replace,
            state.v0.as_ref(),
            c_col,
            c64_new(1.0, 0.0),
            Par::Seq,
        );
    }
    let (p_s, p) = ws.eval_atom(v_buf, g_amb, need_grad);
    let ent = if p > 1e-30 { p_s / p } else { 0.0 };

    // grad_out = -W * c  (also gives y_w = Re(c^H (W c)) = -Re(c^H grad_out))
    {
        let g_col = MatMut::from_column_major_slice_mut(grad_out, r, 1);
        matmul(
            g_col,
            Accum::Replace,
            w.as_ref(),
            c_col,
            c64_new(-1.0, 0.0),
            Par::Seq,
        );
    }
    let y_w = -real_dot(c, grad_out);

    if need_grad {
        // grad_out += V0^H * g_amb
        let ga_col = MatRef::from_column_major_slice(g_amb, dim, 1);
        let g_col = MatMut::from_column_major_slice_mut(grad_out, r, 1);
        matmul(
            g_col,
            Accum::Add,
            state.v0.adjoint(),
            ga_col,
            c64_new(1.0, 0.0),
            Par::Seq,
        );
    }
    (ent - y_w, ent, y_w)
}

/// Apply matrix-free Hermitian operator L_sigma(c) = V0^H (K \otimes I) (V0 c) - W c using faer GEMM/GEMV.
fn apply_hartree_op(
    state: &SupportState,
    w: &Mat<C64>,
    k_mat: &Mat<C64>,
    c: &[C64],
    out: &mut [C64],
    v_buf: &mut [C64],
    kv_buf: &mut [C64],
) {
    let dim = state.da * state.db;
    let r = state.r;
    let da = state.da;
    let db = state.db;

    let c_col = MatRef::from_column_major_slice(c, r, 1);
    {
        let v_col = MatMut::from_column_major_slice_mut(v_buf, dim, 1);
        matmul(
            v_col,
            Accum::Replace,
            state.v0.as_ref(),
            c_col,
            c64_new(1.0, 0.0),
            Par::Seq,
        );
    }

    // Apply K to smaller party:
    // Row-major da x db slice == column-major db x da matrix V^T!
    // If da <= db: (K V)^T = V^T K^T (db x da).
    // If db < da: (V K^T)^T = K V^T (db x da).
    {
        let vt = MatRef::from_column_major_slice(v_buf, db, da);
        let kvt = MatMut::from_column_major_slice_mut(kv_buf, db, da);
        if da <= db {
            matmul(
                kvt,
                Accum::Replace,
                vt,
                k_mat.transpose(),
                c64_new(1.0, 0.0),
                Par::Seq,
            );
        } else {
            matmul(
                kvt,
                Accum::Replace,
                k_mat.as_ref(),
                vt,
                c64_new(1.0, 0.0),
                Par::Seq,
            );
        }
    }

    // out = V0^H * kv_buf - W * c
    let kv_col = MatRef::from_column_major_slice(kv_buf, dim, 1);
    {
        let out_col = MatMut::from_column_major_slice_mut(out, r, 1);
        matmul(
            out_col,
            Accum::Replace,
            state.v0.adjoint(),
            kv_col,
            c64_new(1.0, 0.0),
            Par::Seq,
        );
    }
    {
        let out_col = MatMut::from_column_major_slice_mut(out, r, 1);
        matmul(
            out_col,
            Accum::Add,
            w.as_ref(),
            c_col,
            c64_new(-1.0, 0.0),
            Par::Seq,
        );
    }
}

/// Matrix-free Lanczos to find the lowest eigenvector of Hermitian operator L_sigma.
fn lanczos_lowest_eigenvector(
    state: &SupportState,
    w: &Mat<C64>,
    k_mat: &Mat<C64>,
    c_init: &[C64],
    steps: usize,
    v_buf: &mut [C64],
    kv_buf: &mut [C64],
) -> (Vec<C64>, usize) {
    let r = state.r;
    let m_steps = steps.min(r).max(1);
    let mut basis: Vec<Vec<C64>> = Vec::with_capacity(m_steps);
    let mut q0 = c_init.to_vec();
    normalize_vec(&mut q0);
    basis.push(q0);

    let mut alphas = Vec::with_capacity(m_steps);
    let mut betas = Vec::with_capacity(m_steps);
    let mut w_vec = vec![c64_new(0.0, 0.0); r];
    let mut matvecs = 0usize;

    for j in 0..m_steps {
        apply_hartree_op(state, w, k_mat, &basis[j], &mut w_vec, v_buf, kv_buf);
        matvecs += 1;

        let alpha = real_dot(&basis[j], &w_vec);
        alphas.push(alpha);

        // Full reorthogonalization (cheap for m_steps <= 32, keeps Lanczos rock-solid!)
        for prev in &basis {
            let h = complex_dot(prev, &w_vec);
            for i in 0..r {
                w_vec[i].re -= h.re * prev[i].re - h.im * prev[i].im;
                w_vec[i].im -= h.re * prev[i].im + h.im * prev[i].re;
            }
        }
        let beta = vec_norm(&w_vec);
        if beta < 1e-13 || j + 1 == m_steps {
            break;
        }
        betas.push(beta);
        let inv_b = 1.0 / beta;
        let next_q: Vec<C64> = w_vec
            .iter()
            .map(|v| c64_new(v.re * inv_b, v.im * inv_b))
            .collect();
        basis.push(next_q);
    }

    let k = alphas.len();
    let mut tridiag = Mat::<f64>::zeros(k, k);
    for i in 0..k {
        tridiag[(i, i)] = alphas[i];
        if i + 1 < k {
            tridiag[(i, i + 1)] = betas[i];
            tridiag[(i + 1, i)] = betas[i];
        }
    }
    let evd = tridiag.self_adjoint_eigen(Side::Lower).unwrap();
    let u = evd.U();
    // Column 0 corresponds to the smallest eigenvalue (faer sorts nondecreasing)
    let mut best = vec![c64_new(0.0, 0.0); r];
    for j in 0..k {
        let coeff = u[(j, 0)];
        for i in 0..r {
            best[i].re += coeff * basis[j][i].re;
            best[i].im += coeff * basis[j][i].im;
        }
    }
    normalize_vec(&mut best);
    (best, matvecs)
}

/// Build regularized K(sigma) = -log2((1 - delta) sigma + delta I / s) for one Hartree step.
fn build_entanglement_hamiltonian(
    state: &SupportState,
    c: &[C64],
    delta: f64,
    v_buf: &mut [C64],
) -> Mat<C64> {
    let dim = state.da * state.db;
    let r = state.r;
    for x in v_buf.iter_mut() {
        *x = c64_new(0.0, 0.0);
    }
    for k in 0..r {
        let ck = c[k];
        let col = state.v0.col(k);
        for i in 0..dim {
            let v = col[i];
            v_buf[i].re += v.re * ck.re - v.im * ck.im;
            v_buf[i].im += v.re * ck.im + v.im * ck.re;
        }
    }
    let s = state.da.min(state.db);
    let l = state.da.max(state.db);
    let transposed = state.db < state.da;
    let mut a_mat = Mat::<C64>::zeros(s, l);
    if !transposed {
        for i in 0..s {
            for j in 0..l {
                a_mat[(i, j)] = v_buf[i * l + j];
            }
        }
    } else {
        for i in 0..state.da {
            for j in 0..state.db {
                a_mat[(j, i)] = v_buf[i * state.db + j];
            }
        }
    }
    let mut sig = Mat::<C64>::zeros(s, s);
    matmul(
        sig.as_mut(),
        Accum::Replace,
        a_mat.as_ref(),
        a_mat.adjoint(),
        c64_new(1.0, 0.0),
        Par::Seq,
    );
    let evd = sig.self_adjoint_eigen(Side::Lower).unwrap();
    let eigs = evd.S().column_vector();
    let u = evd.U();
    let mut k_mat = Mat::<C64>::zeros(s, s);
    let mut u_scaled = Mat::<C64>::zeros(s, s);
    let floor_term = delta / (s as f64);
    for col in 0..s {
        let q = ((1.0 - delta) * eigs[col].re.max(0.0) + floor_term).clamp(1e-15, 1.0);
        let w_val = -q.ln() * INV_LN2;
        for row in 0..s {
            let uv = u[(row, col)];
            u_scaled[(row, col)] = c64_new(uv.re * w_val, uv.im * w_val);
        }
    }
    matmul(
        k_mat.as_mut(),
        Accum::Replace,
        u_scaled.as_ref(),
        u.adjoint(),
        c64_new(1.0, 0.0),
        Par::Seq,
    );
    k_mat
}

#[inline]
fn real_dot(a: &[C64], b: &[C64]) -> f64 {
    a.iter()
        .zip(b.iter())
        .map(|(x, y)| x.re * y.re + x.im * y.im)
        .sum()
}

#[inline]
fn complex_dot(a: &[C64], b: &[C64]) -> C64 {
    let mut re = 0.0;
    let mut im = 0.0;
    for (x, y) in a.iter().zip(b.iter()) {
        re += x.re * y.re + x.im * y.im;
        im += x.re * y.im - x.im * y.re;
    }
    c64_new(re, im)
}

#[inline]
fn vec_norm(a: &[C64]) -> f64 {
    real_dot(a, a).sqrt()
}

#[inline]
fn normalize_vec(a: &mut [C64]) {
    let n = vec_norm(a);
    if n > 0.0 {
        let inv = 1.0 / n;
        for x in a.iter_mut() {
            x.re *= inv;
            x.im *= inv;
        }
    }
}

/// Project Euclidean gradient g onto complex sphere tangent space at unit vector c:
/// g_tan = g - Re(<c, g>) * c.
#[inline]
fn project_sphere(c: &[C64], g: &mut [C64]) {
    let d = real_dot(c, g);
    for i in 0..c.len() {
        g[i].re -= d * c[i].re;
        g[i].im -= d * c[i].im;
    }
}

/// Single-start hybrid pricing: alternating Hartree (Statement 13) followed by
/// smooth complex-sphere R-LBFGS refinement on g_W(c).
fn run_single_pricing_start(
    state: &SupportState,
    w: &Mat<C64>,
    c_init: Vec<C64>,
    cfg: &PricingConfig,
) -> (f64, f64, f64, Vec<C64>, usize) {
    let dim = state.da * state.db;
    let r = state.r;
    let mut ws = AtomWorkspace64::new(state.da, state.db);
    let mut v_buf = vec![c64_new(0.0, 0.0); dim];
    let mut g_amb = vec![c64_new(0.0, 0.0); dim];
    let mut grad = vec![c64_new(0.0, 0.0); r];
    let mut matvecs = 0usize;

    let mut c = c_init;
    normalize_vec(&mut c);
    let (mut best_g, mut best_ent, mut best_yw) =
        eval_ray_price(state, w, &c, &mut ws, &mut v_buf, &mut g_amb, &mut grad, false);
    matvecs += 1;
    let mut best_c = c.clone();

    // Phase 1: Statement 13 alternating Hartree iteration with explicit true-price descent check
    let mut delta = 1e-3f64;
    for _hi in 0..cfg.hartree_iters {
        let k_mat = build_entanglement_hamiltonian(state, &c, delta, &mut v_buf);
        let (c_next, mv) = lanczos_lowest_eigenvector(
            state,
            w,
            &k_mat,
            &c,
            cfg.lanczos_steps,
            &mut v_buf,
            &mut g_amb,
        );
        matvecs += mv;
        let (g_next, e_next, yw_next) = eval_ray_price(
            state,
            w,
            &c_next,
            &mut ws,
            &mut v_buf,
            &mut g_amb,
            &mut grad,
            false,
        );
        matvecs += 1;
        if g_next < best_g - 1e-11 {
            best_g = g_next;
            best_ent = e_next;
            best_yw = yw_next;
            best_c = c_next.clone();
            c = c_next;
            delta = (delta * 0.2).max(1e-10);
        } else if delta > 1e-9 {
            delta *= 0.1;
        } else {
            break;
        }
    }

    // Phase 2: Direct complex-sphere R-LBFGS refinement on g_W(c) (handles product rays smoothly!)
    c = best_c.clone();
    let (mut f_val, _, _) =
        eval_ray_price(state, w, &c, &mut ws, &mut v_buf, &mut g_amb, &mut grad, true);
    matvecs += 1;
    project_sphere(&c, &mut grad);

    let l_hist = 6usize;
    let mut s_hist: Vec<Vec<C64>> = Vec::with_capacity(l_hist);
    let mut y_hist: Vec<Vec<C64>> = Vec::with_capacity(l_hist);
    let mut rho_hist: Vec<f64> = Vec::with_capacity(l_hist);
    let mut gamma = 0.5f64;
    let mut dir = vec![c64_new(0.0, 0.0); r];
    let mut c_trial = vec![c64_new(0.0, 0.0); r];
    let mut grad_new = vec![c64_new(0.0, 0.0); r];

    for _it in 0..cfg.sphere_lbfgs_iters {
        let g_norm = vec_norm(&grad);
        if g_norm < 1e-10 {
            break;
        }
        dir.copy_from_slice(&grad);
        let k = s_hist.len();
        let mut alphas = [0.0f64; 6];
        for idx in (0..k).rev() {
            let a = rho_hist[idx] * real_dot(&s_hist[idx], &dir);
            alphas[idx] = a;
            for i in 0..r {
                dir[i].re -= a * y_hist[idx][i].re;
                dir[i].im -= a * y_hist[idx][i].im;
            }
        }
        for i in 0..r {
            dir[i].re *= gamma;
            dir[i].im *= gamma;
        }
        for idx in 0..k {
            let b = rho_hist[idx] * real_dot(&y_hist[idx], &dir);
            let d = alphas[idx] - b;
            for i in 0..r {
                dir[i].re += d * s_hist[idx][i].re;
                dir[i].im += d * s_hist[idx][i].im;
            }
        }
        for i in 0..r {
            dir[i].re = -dir[i].re;
            dir[i].im = -dir[i].im;
        }
        project_sphere(&c, &mut dir);
        let mut slope = 2.0 * real_dot(&grad, &dir);
        if slope >= 0.0 {
            s_hist.clear();
            y_hist.clear();
            rho_hist.clear();
            for i in 0..r {
                dir[i] = c64_new(-grad[i].re, -grad[i].im);
            }
            slope = -2.0 * g_norm * g_norm;
        }

        let mut step = 1.0;
        let mut accepted = false;
        let mut f_new = f_val;
        let mut e_new = best_ent;
        let mut yw_new = best_yw;
        for _ls in 0..12 {
            for i in 0..r {
                c_trial[i] = c64_new(c[i].re + step * dir[i].re, c[i].im + step * dir[i].im);
            }
            normalize_vec(&mut c_trial);
            let (fn_v, en_v, ywn_v) = eval_ray_price(
                state,
                w,
                &c_trial,
                &mut ws,
                &mut v_buf,
                &mut g_amb,
                &mut grad_new,
                false,
            );
            matvecs += 1;
            if fn_v <= f_val + 1e-4 * step * slope {
                f_new = fn_v;
                e_new = en_v;
                yw_new = ywn_v;
                accepted = true;
                break;
            }
            step *= 0.35;
        }
        if !accepted {
            break;
        }
        eval_ray_price(
            state,
            w,
            &c_trial,
            &mut ws,
            &mut v_buf,
            &mut g_amb,
            &mut grad_new,
            true,
        );
        matvecs += 1;
        project_sphere(&c_trial, &mut grad_new);

        let mut s_v: Vec<C64> = (0..r).map(|i| c_trial[i] - c[i]).collect();
        let mut y_v: Vec<C64> = (0..r).map(|i| grad_new[i] - grad[i]).collect();
        project_sphere(&c_trial, &mut s_v);
        project_sphere(&c_trial, &mut y_v);
        let sy = real_dot(&s_v, &y_v);
        let yy = real_dot(&y_v, &y_v);
        if sy > 1e-14 * (real_dot(&s_v, &s_v) * yy).sqrt() {
            if s_hist.len() == l_hist {
                s_hist.remove(0);
                y_hist.remove(0);
                rho_hist.remove(0);
            }
            s_hist.push(s_v);
            y_hist.push(y_v);
            rho_hist.push(1.0 / sy);
            gamma = (sy / yy).clamp(1e-6, 1e4);
        }

        let drop = f_val - f_new;
        std::mem::swap(&mut c, &mut c_trial);
        std::mem::swap(&mut grad, &mut grad_new);
        f_val = f_new;
        if f_val < best_g {
            best_g = f_val;
            best_ent = e_new;
            best_yw = yw_new;
            best_c = c.clone();
        }
        if drop.abs() < 1e-13 {
            break;
        }
    }

    (best_g, best_ent, best_yw, best_c, matvecs)
}

/// Multi-start parallel pricing search for the minimum of g_W(c) = S(sigma_A(V0 c)) - c^H W c.
pub fn search_pricing(
    state: &SupportState,
    w: &Mat<C64>,
    cfg: &PricingConfig,
    prof: &mut ProfileStats,
) -> PricingResult {
    let t0 = Instant::now();
    let r = state.r;
    let mut starts: Vec<Vec<C64>> = Vec::with_capacity(cfg.num_starts);

    // Start 0: top eigenvector of W (maximizes c^H W c!) via power iteration or EVD
    if r <= 256 {
        if let Ok(evd) = w.self_adjoint_eigen(Side::Lower) {
            let u = evd.U();
            // Top 2 eigenvectors of W (largest eigenvalues are at end of sorted array)
            for back in 0..2.min(r) {
                let col = r - 1 - back;
                starts.push((0..r).map(|i| u[(i, col)]).collect());
            }
        }
    } else {
        // Quick power iteration for top eigenvector of W + shift
        let mut rng = Rng::from_seed(cfg.seed ^ 0x1234);
        let mut v: Vec<C64> = (0..r)
            .map(|_| {
                let z = rng.complex_normal();
                c64_new(z.re, z.im)
            })
            .collect();
        normalize_vec(&mut v);
        let mut tmp = vec![c64_new(0.0, 0.0); r];
        for _ in 0..15 {
            for i in 0..r {
                let mut re = 0.0;
                let mut im = 0.0;
                for j in 0..r {
                    let wij = w[(i, j)];
                    let vj = v[j];
                    re += wij.re * vj.re - wij.im * vj.im;
                    im += wij.re * vj.im + wij.im * vj.re;
                }
                tmp[i] = c64_new(re, im);
            }
            std::mem::swap(&mut v, &mut tmp);
            normalize_vec(&mut v);
        }
        starts.push(v);
    }

    // Remaining starts: Haar-random rays in V
    let mut master_rng = Rng::from_seed(cfg.seed);
    while starts.len() < cfg.num_starts {
        let mut v = Vec::with_capacity(r);
        for _ in 0..r {
            let z = master_rng.complex_normal();
            v.push(c64_new(z.re, z.im));
        }
        normalize_vec(&mut v);
        starts.push(v);
    }

    let results: Vec<_> = starts
        .into_par_iter()
        .map(|c0| run_single_pricing_start(state, w, c0, cfg))
        .collect();

    let total_mv: usize = results.iter().map(|x| x.4).sum();
    let best = results
        .into_iter()
        .min_by(|a, b| a.0.total_cmp(&b.0))
        .unwrap();

    prof.pricing_s += t0.elapsed().as_secs_f64();
    PricingResult {
        min_reduced_cost: best.0,
        best_c: best.3,
        best_entropy: best.1,
        best_witness_val: best.2,
        starts_tried: cfg.num_starts,
        matvecs: total_mv,
    }
}

/// Dual witness regularization / subgradient polish for ill-conditioned states (small lambda_min).
///
/// Addresses the 1/lambda_min sensitivity of W = D^{-1} M D^{-1}: clips extreme spectral spikes
/// of W and takes Polyak-style subgradient steps W_{t+1} = W_t + eta_t (rho - |c_t><c_t|) toward
/// maximizing tr(W rho) + e_search(W). Returns the best (W_polished, tr_w_rho, PricingResult)
/// if it strictly improves the search lower estimate over the raw witness.
pub fn polish_witness_dual(
    state: &SupportState,
    w_raw: &Mat<C64>,
    raw_pr: &PricingResult,
    raw_upper: f64,
    cfg: &PricingConfig,
    prof: &mut ProfileStats,
) -> Option<(Mat<C64>, f64, PricingResult)> {
    let r = state.r;
    if r > 128 || r < 2 {
        return None;
    }
    let s_max = (state.da.min(state.db) as f64).log2().max(1.0);
    let raw_dual = raw_upper + raw_pr.min_reduced_cost;

    // Spectral clipping of raw W into [-cap, cap] to kill 1/lambda_min noise spikes
    let cap = 3.0 * s_max + 2.0;
    let mut w = if let Ok(evd) = w_raw.self_adjoint_eigen(Side::Lower) {
        let evs = evd.S().column_vector();
        let u = evd.U();
        let mut us = Mat::<C64>::zeros(r, r);
        for col in 0..r {
            let lam = evs[col].re.clamp(-cap, cap);
            for row in 0..r {
                let v = u[(row, col)];
                us[(row, col)] = c64_new(v.re * lam, v.im * lam);
            }
        }
        let mut out = Mat::<C64>::zeros(r, r);
        matmul(
            out.as_mut(),
            Accum::Replace,
            us.as_ref(),
            u.adjoint(),
            c64_new(1.0, 0.0),
            Par::Seq,
        );
        out
    } else {
        w_raw.clone()
    };

    let tr_w = |wm: &Mat<C64>| -> f64 {
        (0..r).map(|i| wm[(i, i)].re * state.lambdas[i]).sum()
    };

    let mut best_dual = raw_dual;
    let mut best_w: Option<Mat<C64>> = None;
    let mut best_tr = raw_upper;
    let mut best_pr: Option<PricingResult> = None;

    let mut fast_cfg = cfg.clone();
    fast_cfg.num_starts = cfg.num_starts.min(8);
    fast_cfg.hartree_iters = 6;
    fast_cfg.sphere_lbfgs_iters = 20;

    for step_idx in 0..12 {
        fast_cfg.seed = cfg.seed.wrapping_add(0x7777 + (step_idx as u64) * 131);
        let pr = search_pricing(state, &w, &fast_cfg, prof);
        let tr = tr_w(&w);
        let dual_val = tr + pr.min_reduced_cost;
        if dual_val > best_dual + 1e-6 {
            best_dual = dual_val;
            best_w = Some(w.clone());
            best_tr = tr;
            best_pr = Some(pr.clone());
        }
        // Subgradient g = rho - |c><c| (in support eigenbasis, rho = diag(lambdas))
        // Step size: eta = (raw_upper - dual_val) / ||g||_F^2 * 0.5 (Polyak step with target raw_upper)
        let gap = (raw_upper - dual_val).max(0.0);
        if gap < 1e-5 {
            break;
        }
        let mut g_n2 = 0.0;
        for i in 0..r {
            let d = state.lambdas[i] - pr.best_c[i].norm_sqr();
            g_n2 += d * d;
            for j in (i + 1)..r {
                let c_ij = pr.best_c[i] * pr.best_c[j].conj();
                g_n2 += 2.0 * c_ij.norm_sqr();
            }
        }
        if g_n2 <= 1e-18 {
            break;
        }
        let decay = 0.7 / (1.0 + 0.15 * (step_idx as f64));
        let eta = (decay * gap / g_n2).min(2.0);
        for i in 0..r {
            w[(i, i)].re += eta * (state.lambdas[i] - pr.best_c[i].norm_sqr());
            w[(i, i)].im = 0.0;
            for j in (i + 1)..r {
                let cij = pr.best_c[i] * pr.best_c[j].conj();
                let upd = c64_new(w[(i, j)].re - eta * cij.re, w[(i, j)].im - eta * cij.im);
                w[(i, j)] = upd;
                w[(j, i)] = upd.conj();
            }
        }
    }

    match (best_w, best_pr) {
        (Some(wb), Some(prb)) => Some((wb, best_tr, prb)),
        _ => None,
    }
}

/// Exact mean-preserving rank-1 column insertion (Step 2 of Part two, Statement 12 QED):
/// Given current X (r x m, X X^H = I_r) and a unit vector c in C^r with g_W(c) < 0:
///   y = D^{-1} c,  t_max = 1 / ||y||^2.
///   For t in (0, t_max): S_t = I - (1 - sqrt(1 - t ||y||^2)) y_hat y_hat^H,
///   X_new = [S_t X, sqrt(t) y] has X_new X_new^H = I_r EXACTLY!
/// Tries several fractions of t_max and returns the best improving X_new (if any strictly improves U).
pub fn insert_priced_column(
    state: &SupportState,
    x: &Mat<C64>,
    current_u: f64,
    c: &[C64],
    par: Par,
    prof: &mut ProfileStats,
) -> Option<(Mat<C64>, f64)> {
    let r = state.r;
    let m = x.ncols();
    let mut y = vec![c64_new(0.0, 0.0); r];
    let mut y_n2 = 0.0;
    for i in 0..r {
        let yi = c64_new(c[i].re / state.d_sqrt[i], c[i].im / state.d_sqrt[i]);
        y_n2 += yi.re * yi.re + yi.im * yi.im;
        y[i] = yi;
    }
    if !y_n2.is_finite() || y_n2 <= 0.0 {
        return None;
    }
    let y_norm = y_n2.sqrt();
    let y_hat: Vec<C64> = y
        .iter()
        .map(|v| c64_new(v.re / y_norm, v.im / y_norm))
        .collect();
    let t_max = 1.0 / y_n2;

    // Precompute row vector v = y_hat^H * X (length m)
    let mut yh_x = vec![c64_new(0.0, 0.0); m];
    for j in 0..m {
        let mut re = 0.0;
        let mut im = 0.0;
        for i in 0..r {
            let yh = y_hat[i];
            let xij = x[(i, j)];
            re += yh.re * xij.re + yh.im * xij.im;
            im += yh.re * xij.im - yh.im * xij.re;
        }
        yh_x[j] = c64_new(re, im);
    }

    let mut best_u = current_u;
    let mut best_x: Option<Mat<C64>> = None;
    let mut dummy_h = Mat::<C64>::zeros(0, 0);
    let mut dummy_m = Mat::<C64>::zeros(0, 0);
    let mut dummy_xi = Mat::<C64>::zeros(0, 0);

    for &frac in &[0.02, 0.08, 0.25, 0.5, 0.85, 0.98] {
        let t = frac * t_max;
        let alpha = (1.0 - frac).sqrt();
        let coeff = 1.0 - alpha;
        let st = t.sqrt();
        let mut x_cand = Mat::<C64>::zeros(r, m + 1);
        for j in 0..m {
            let proj = yh_x[j];
            for i in 0..r {
                let yh = y_hat[i];
                let delta_re = coeff * (yh.re * proj.re - yh.im * proj.im);
                let delta_im = coeff * (yh.re * proj.im + yh.im * proj.re);
                let old = x[(i, j)];
                x_cand[(i, j)] = c64_new(old.re - delta_re, old.im - delta_im);
            }
        }
        for i in 0..r {
            x_cand[(i, m)] = c64_new(st * y[i].re, st * y[i].im);
        }
        retract_cholesky_qr_c64(&mut x_cand, par);
        let (u_cand, _) = eval_stiefel_c64(
            state,
            &x_cand,
            &mut dummy_h,
            &mut dummy_m,
            &mut dummy_xi,
            false,
            par,
            prof,
        );
        if u_cand < best_u - 1e-12 {
            best_u = u_cand;
            best_x = Some(x_cand);
        }
    }

    best_x.map(|xm| (xm, best_u))
}
