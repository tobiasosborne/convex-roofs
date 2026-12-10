//! Part two primal optimizer: Riemannian L-BFGS on the Stiefel manifold X X^H = I_r
//! (Statement 12 of nodes/al-simplex.md), with panel streaming, Cholesky-QR2 retraction,
//! optional c32 mixed-precision warm-start, zero-cost witness extraction, and profiling.

use crate::atom::{AtomWorkspace32, AtomWorkspace64};
use crate::rng::Rng;
use crate::state::{c64_new, SupportState, C64};
use faer::dyn_stack::{MemBuffer, MemStack};
use faer::linalg::cholesky::llt::factor::{
    cholesky_in_place, cholesky_in_place_scratch, LltParams, LltRegularization,
};
use faer::linalg::matmul::matmul;
use faer::linalg::matmul::triangular::{self, BlockStructure};
use faer::linalg::triangular_solve::solve_lower_triangular_in_place;
use faer::mat::{MatMut, MatRef};
use faer::prelude::default;
use faer::{c32, Accum, Mat, Par};
use rayon::prelude::*;
use serde::Serialize;
use std::time::Instant;

/// Profiling breakdown (seconds) inside the formation solver.
#[derive(Clone, Debug, Default, Serialize)]
pub struct ProfileStats {
    pub gemm_s: f64,
    pub atom_evd_s: f64,
    pub retract_s: f64,
    pub lbfgs_ops_s: f64,
    pub warmstart_c32_s: f64,
    pub pricing_s: f64,
    pub lower_bounds_s: f64,
    pub total_evals: usize,
    pub total_iters: usize,
}

#[derive(Clone, Debug, Serialize)]
pub struct TracePoint {
    pub iter: usize,
    pub elapsed_s: f64,
    pub upper: f64,
    pub grad_norm: f64,
}

/// Configuration for the Stiefel Riemannian L-BFGS optimizer.
#[derive(Clone, Debug)]
pub struct StiefelConfig {
    pub max_iters: usize,
    pub grad_tol: f64,
    pub rel_f_tol: f64,
    pub lbfgs_history: usize,
    pub use_c32_warmstart: bool,
    pub c32_max_iters: usize,
    pub target_stop: Option<f64>,
    pub par: Par,
}

impl Default for StiefelConfig {
    fn default() -> Self {
        Self {
            max_iters: 400,
            grad_tol: 1e-8,
            rel_f_tol: 1e-12,
            lbfgs_history: 16,
            use_c32_warmstart: false,
            c32_max_iters: 250,
            target_stop: None,
            par: Par::rayon(0),
        }
    }
}

/// Result of Stiefel optimization at a fixed (or adapted) ensemble size m.
#[derive(Clone, Debug)]
pub struct StiefelResult {
    /// Optimal/stationary isometry X (r x m) with X X^H = I_r.
    pub x: Mat<C64>,
    /// Upper bound U = sum_i p_i S(sigma_{A,i}).
    pub upper: f64,
    /// Hermitian multiplier M = Herm(H X^H) (r x r), tr(M) = U.
    pub m_mult: Mat<C64>,
    /// Physical witness in support eigenbasis: W = D^{-1} M D^{-1} (r x r).
    pub w_witness: Mat<C64>,
    /// Stationarity residual ||H - M X||_F.
    pub grad_norm: f64,
    /// Isometry residual ||X X^H - I_r||_F.
    pub iso_residual: f64,
    /// Weight sum residual |sum p_i - 1|.
    pub weight_residual: f64,
    /// Witness trace residual |tr(W rho) - U|.
    pub witness_trace_residual: f64,
    /// Iterations taken (f64 + f32).
    pub iters: usize,
    /// Optimization trace for ladder timings.
    pub trace: Vec<TracePoint>,
}

/// Generate a Haar-random column-orthonormal X^H (i.e. X of size r x m with X X^H = I_r).
pub fn random_isometry(r: usize, m: usize, seed: u64, par: Par) -> Mat<C64> {
    assert!(m >= r);
    let mut rng = Rng::from_seed(seed);
    let mut x = Mat::<C64>::zeros(r, m);
    for j in 0..m {
        for i in 0..r {
            let z = rng.complex_normal();
            x[(i, j)] = c64_new(z.re, z.im);
        }
    }
    retract_cholesky_qr_c64(&mut x, par);
    x
}

/// Warm-start expansion of an isometry X (r x m, X X^H = I_r) to (r x new_m) with X_new X_new^H = I_r.
/// When new_m - m >= r, sets X_new = [sqrt(1 - eps) X, sqrt(eps) Y] with Y Haar-random (Y Y^H = I_r),
/// preserving ~95% of the incumbent ensemble while injecting (new_m - m) fresh exploratory rays.
pub fn expand_isometry(x: &Mat<C64>, new_m: usize, seed: u64, par: Par) -> Mat<C64> {
    let r = x.nrows();
    let m = x.ncols();
    assert!(new_m > m && m >= r);
    let extra = new_m - m;
    let mut out = Mat::<C64>::zeros(r, new_m);
    if extra >= r {
        let eps = 0.05f64;
        let c_old = (1.0 - eps).sqrt();
        let c_new = eps.sqrt();
        let y = random_isometry(r, extra, seed, par);
        for j in 0..m {
            for i in 0..r {
                let v = x[(i, j)];
                out[(i, j)] = c64_new(c_old * v.re, c_old * v.im);
            }
        }
        for j in 0..extra {
            for i in 0..r {
                let v = y[(i, j)];
                out[(i, m + j)] = c64_new(c_new * v.re, c_new * v.im);
            }
        }
    } else {
        let mut rng = Rng::from_seed(seed);
        let scale = 1e-2 / (r as f64).sqrt();
        for j in 0..m {
            for i in 0..r {
                out[(i, j)] = x[(i, j)];
            }
        }
        for j in 0..extra {
            for i in 0..r {
                let z = rng.complex_normal();
                out[(i, m + j)] = c64_new(scale * z.re, scale * z.im);
            }
        }
    }
    retract_cholesky_qr_c64(&mut out, par);
    out
}

/// Retract Y (r x m) to X X^H = I_r via Cholesky-QR (with automatic 2nd pass if kappa > 20,
/// and thin-SVD polar fallback if ill-conditioned). Reuses `gram` and `mem` scratch!
pub fn retract_cholesky_qr_c64_scratch(
    y: &mut Mat<C64>,
    gram: &mut Mat<C64>,
    mem: &mut MemBuffer,
    par: Par,
) {
    let r = y.nrows();
    let m = y.ncols();
    if r == 1 {
        let mut n2 = 0.0;
        for j in 0..m {
            let v = y[(0, j)];
            n2 += v.re * v.re + v.im * v.im;
        }
        let inv = 1.0 / n2.sqrt();
        for j in 0..m {
            let v = y[(0, j)];
            y[(0, j)] = c64_new(v.re * inv, v.im * inv);
        }
        return;
    }

    for pass in 0..2 {
        triangular::matmul(
            gram.as_mut(),
            BlockStructure::TriangularLower,
            Accum::Replace,
            y.as_ref(),
            BlockStructure::Rectangular,
            y.adjoint(),
            BlockStructure::Rectangular,
            c64_new(1.0, 0.0),
            par,
        );
        let stack = MemStack::new(mem);
        let ok = cholesky_in_place(
            gram.as_mut(),
            LltRegularization::default(),
            par,
            stack,
            default::<faer::Spec<LltParams, C64>>(),
        )
        .is_ok();
        if !ok {
            retract_polar_svd_c64(y);
            return;
        }
        let mut min_d = f64::INFINITY;
        let mut max_d = 0.0f64;
        for i in 0..r {
            let d = gram[(i, i)].re;
            min_d = min_d.min(d);
            max_d = max_d.max(d);
        }
        if !min_d.is_finite() || min_d <= 1e-12 * max_d {
            retract_polar_svd_c64(y);
            return;
        }
        solve_lower_triangular_in_place(gram.as_ref(), y.as_mut(), par);
        // For well-conditioned steps (kappa(Y) < 20), 1 pass achieves ||X X^H - I|| < 1e-14!
        if pass == 0 && min_d > 0.05 * max_d {
            break;
        }
    }
}

/// Retract Y (r x m) to X X^H = I_r via Cholesky-QR2 (allocating scratch once).
pub fn retract_cholesky_qr_c64(y: &mut Mat<C64>, par: Par) {
    let r = y.nrows();
    let mut gram = Mat::<C64>::zeros(r, r);
    let req = cholesky_in_place_scratch::<C64>(r, par, default());
    let mut mem = MemBuffer::new(req);
    retract_cholesky_qr_c64_scratch(y, &mut gram, &mut mem, par);
}

fn retract_polar_svd_c64(y: &mut Mat<C64>) {
    let yh = y.adjoint().to_owned();
    let svd = yh.thin_svd().expect("polar fallback thin_svd failed");
    let u = svd.U(); // m x r
    let v = svd.V(); // r x r
    matmul(
        y.as_mut(),
        Accum::Replace,
        v,
        u.adjoint(),
        c64_new(1.0, 0.0),
        Par::rayon(0),
    );
}

/// Compute ||X X^H - I_r||_F accurately.
pub fn isometry_residual_c64(x: &Mat<C64>, par: Par) -> f64 {
    let r = x.nrows();
    let mut gram = Mat::<C64>::zeros(r, r);
    triangular::matmul(
        gram.as_mut(),
        BlockStructure::TriangularLower,
        Accum::Replace,
        x.as_ref(),
        BlockStructure::Rectangular,
        x.adjoint(),
        BlockStructure::Rectangular,
        c64_new(1.0, 0.0),
        par,
    );
    let mut err2 = 0.0;
    for i in 0..r {
        let d = gram[(i, i)] - c64_new(1.0, 0.0);
        err2 += d.re * d.re + d.im * d.im;
        for j in 0..i {
            let v = gram[(i, j)];
            err2 += 2.0 * (v.re * v.re + v.im * v.im);
        }
    }
    err2.sqrt()
}

/// Retract Y (r x m) in c32 via Cholesky-QR2.
fn retract_cholesky_qr_c32(y: &mut Mat<c32>, par: Par) {
    let r = y.nrows();
    let mut gram = Mat::<c32>::zeros(r, r);
    let req = cholesky_in_place_scratch::<c32>(r, par, default());
    let mut mem = MemBuffer::new(req);
    for _pass in 0..2 {
        triangular::matmul(
            gram.as_mut(),
            BlockStructure::TriangularLower,
            Accum::Replace,
            y.as_ref(),
            BlockStructure::Rectangular,
            y.adjoint(),
            BlockStructure::Rectangular,
            c32::new(1.0, 0.0),
            par,
        );
        let stack = MemStack::new(&mut mem);
        let ok = cholesky_in_place(
            gram.as_mut(),
            LltRegularization::default(),
            par,
            stack,
            default::<faer::Spec<LltParams, c32>>(),
        )
        .is_ok();
        if !ok {
            // Fallback: convert to c64, polar retract, convert back
            let mut y64 = Mat::<C64>::zeros(y.nrows(), y.ncols());
            for j in 0..y.ncols() {
                for i in 0..y.nrows() {
                    let v = y[(i, j)];
                    y64[(i, j)] = c64_new(v.re as f64, v.im as f64);
                }
            }
            retract_polar_svd_c64(&mut y64);
            for j in 0..y.ncols() {
                for i in 0..y.nrows() {
                    let v = y64[(i, j)];
                    y[(i, j)] = c32::new(v.re as f32, v.im as f32);
                }
            }
            return;
        }
        solve_lower_triangular_in_place(gram.as_ref(), y.as_mut(), par);
    }
}

/// Pre-allocated panel scratch buffers for zero-allocation Stiefel evaluations.
pub struct EvalScratch64 {
    pub panel: usize,
    pub a_buf: Vec<C64>,
    pub g_buf: Vec<C64>,
}

impl EvalScratch64 {
    pub fn new(dim: usize, m: usize) -> Self {
        let panel = m.min((4_000_000usize / dim.max(1)).max(64));
        Self {
            panel,
            a_buf: vec![c64_new(0.0, 0.0); dim * panel],
            g_buf: vec![c64_new(0.0, 0.0); dim * panel],
        }
    }
}

/// Evaluate objective U, Euclidean gradient H = T^H G_amb, multiplier M = Herm(H X^H),
/// and Riemannian gradient Xi = H - M X using pre-allocated panel streaming buffers.
pub fn eval_stiefel_c64_scratch(
    state: &SupportState,
    x: &Mat<C64>,
    h_out: &mut Mat<C64>,
    m_out: &mut Mat<C64>,
    xi_out: &mut Mat<C64>,
    need_grad: bool,
    par: Par,
    scratch: &mut EvalScratch64,
    prof: &mut ProfileStats,
) -> (f64, f64) {
    prof.total_evals += 1;
    let dim = state.da * state.db;
    let r = state.r;
    let m = x.ncols();
    let panel = scratch.panel.min(m);

    let mut total_u = 0.0f64;
    let mut total_p = 0.0f64;

    let mut j0 = 0;
    while j0 < m {
        let b = (m - j0).min(panel);
        let x_blk = x.subcols(j0, b);

        // 1. A_blk = T * X_blk  (dim x b)
        let t0 = Instant::now();
        {
            let a_mat = MatMut::from_column_major_slice_mut(&mut scratch.a_buf[..dim * b], dim, b);
            matmul(
                a_mat,
                Accum::Replace,
                state.t_mat.as_ref(),
                x_blk,
                c64_new(1.0, 0.0),
                par,
            );
        }
        prof.gemm_s += t0.elapsed().as_secs_f64();

        // 2. Parallel per-atom eigendecompositions + K_i A_i
        let t1 = Instant::now();
        let (blk_u, blk_p) = if need_grad {
            let da = state.da;
            let db = state.db;
            scratch.a_buf[..dim * b]
                .par_chunks(dim)
                .zip(scratch.g_buf[..dim * b].par_chunks_mut(dim))
                .map_init(
                    || AtomWorkspace64::new(da, db),
                    |ws, (a_col, g_col)| ws.eval_atom(a_col, g_col, true),
                )
                .reduce(|| (0.0, 0.0), |acc, v| (acc.0 + v.0, acc.1 + v.1))
        } else {
            let da = state.da;
            let db = state.db;
            scratch.a_buf[..dim * b]
                .par_chunks(dim)
                .map_init(
                    || (AtomWorkspace64::new(da, db), Vec::new()),
                    |(ws, dummy), a_col| ws.eval_atom(a_col, dummy, false),
                )
                .reduce(|| (0.0, 0.0), |acc, v| (acc.0 + v.0, acc.1 + v.1))
        };
        prof.atom_evd_s += t1.elapsed().as_secs_f64();
        total_u += blk_u;
        total_p += blk_p;

        // 3. H_blk = T^H * G_blk  (r x b)
        if need_grad {
            let t2 = Instant::now();
            let g_mat = MatRef::from_column_major_slice(&scratch.g_buf[..dim * b], dim, b);
            matmul(
                h_out.subcols_mut(j0, b),
                Accum::Replace,
                state.t_mat.adjoint(),
                g_mat,
                c64_new(1.0, 0.0),
                par,
            );
            prof.gemm_s += t2.elapsed().as_secs_f64();
        }
        j0 += b;
    }

    if need_grad {
        let t3 = Instant::now();
        // M_raw = H X^H  (r x r), then M = (M_raw + M_raw^H) / 2
        matmul(
            m_out.as_mut(),
            Accum::Replace,
            h_out.as_ref(),
            x.adjoint(),
            c64_new(1.0, 0.0),
            par,
        );
        for i in 0..r {
            m_out[(i, i)] = c64_new(m_out[(i, i)].re, 0.0);
            for j in (i + 1)..r {
                let a = m_out[(i, j)];
                let b = m_out[(j, i)];
                let avg = c64_new(0.5 * (a.re + b.re), 0.5 * (a.im - b.im));
                m_out[(i, j)] = avg;
                m_out[(j, i)] = avg.conj();
            }
        }
        // Xi = H - M X
        xi_out.copy_from(h_out.as_ref());
        matmul(
            xi_out.as_mut(),
            Accum::Add,
            m_out.as_ref(),
            x.as_ref(),
            c64_new(-1.0, 0.0),
            par,
        );
        prof.gemm_s += t3.elapsed().as_secs_f64();
    }

    (total_u, total_p)
}

/// Convenience wrapper allocating scratch buffers once.
pub fn eval_stiefel_c64(
    state: &SupportState,
    x: &Mat<C64>,
    h_out: &mut Mat<C64>,
    m_out: &mut Mat<C64>,
    xi_out: &mut Mat<C64>,
    need_grad: bool,
    par: Par,
    prof: &mut ProfileStats,
) -> (f64, f64) {
    let mut scratch = EvalScratch64::new(state.da * state.db, x.ncols());
    eval_stiefel_c64_scratch(state, x, h_out, m_out, xi_out, need_grad, par, &mut scratch, prof)
}

#[inline]
fn real_inner_c64(a: &Mat<C64>, b: &Mat<C64>) -> f64 {
    let m = a.ncols();
    if a.nrows() * m >= 32_768 {
        (0..m)
            .into_par_iter()
            .map(|j| {
                let ca = a.col_as_slice(j);
                let cb = b.col_as_slice(j);
                let mut s = 0.0;
                for (va, vb) in ca.iter().zip(cb.iter()) {
                    s += va.re * vb.re + va.im * vb.im;
                }
                s
            })
            .sum()
    } else {
        let mut acc = 0.0;
        for j in 0..m {
            let ca = a.col_as_slice(j);
            let cb = b.col_as_slice(j);
            let mut s = 0.0;
            for (va, vb) in ca.iter().zip(cb.iter()) {
                s += va.re * vb.re + va.im * vb.im;
            }
            acc += s;
        }
        acc
    }
}

#[inline]
fn axpy_c64(dst: &mut Mat<C64>, alpha: f64, src: &Mat<C64>) {
    let r = dst.nrows();
    let m = dst.ncols();
    if r * m >= 32_768 {
        dst.par_col_iter_mut()
            .zip(src.par_col_iter())
            .for_each(|(mut cd, cs)| {
                for i in 0..r {
                    let s = cs[i];
                    let d = cd[i];
                    cd[i] = c64_new(d.re + alpha * s.re, d.im + alpha * s.im);
                }
            });
    } else {
        for j in 0..m {
            let cd = dst.col_as_slice_mut(j);
            let cs = src.col_as_slice(j);
            for (d, s) in cd.iter_mut().zip(cs.iter()) {
                d.re += alpha * s.re;
                d.im += alpha * s.im;
            }
        }
    }
}

#[inline]
fn scale_rows_c64(dst: &mut Mat<C64>, row_scales: &[f64]) {
    let r = dst.nrows();
    let m = dst.ncols();
    if r * m >= 32_768 {
        dst.par_col_iter_mut().for_each(|mut cd| {
            for i in 0..r {
                let s = row_scales[i];
                let d = cd[i];
                cd[i] = c64_new(d.re * s, d.im * s);
            }
        });
    } else {
        for j in 0..m {
            let cd = dst.col_as_slice_mut(j);
            for (d, &s) in cd.iter_mut().zip(row_scales.iter()) {
                d.re *= s;
                d.im *= s;
            }
        }
    }
}

#[inline]
fn scale_c64(dst: &mut Mat<C64>, alpha: f64) {
    let r = dst.nrows();
    let m = dst.ncols();
    if r * m >= 32_768 {
        dst.par_col_iter_mut().for_each(|mut cd| {
            for i in 0..r {
                let d = cd[i];
                cd[i] = c64_new(d.re * alpha, d.im * alpha);
            }
        });
    } else {
        for j in 0..m {
            let cd = dst.col_as_slice_mut(j);
            for d in cd.iter_mut() {
                d.re *= alpha;
                d.im *= alpha;
            }
        }
    }
}

#[inline]
fn sub_into_c64(dst: &mut Mat<C64>, a: &Mat<C64>, b: &Mat<C64>) {
    let r = dst.nrows();
    let m = dst.ncols();
    if r * m >= 32_768 {
        dst.par_col_iter_mut()
            .zip(a.par_col_iter())
            .zip(b.par_col_iter())
            .for_each(|((mut cd, ca), cb)| {
                for i in 0..r {
                    cd[i] = ca[i] - cb[i];
                }
            });
    } else {
        for j in 0..m {
            let cd = dst.col_as_slice_mut(j);
            let ca = a.col_as_slice(j);
            let cb = b.col_as_slice(j);
            for ((d, va), vb) in cd.iter_mut().zip(ca.iter()).zip(cb.iter()) {
                d.re = va.re - vb.re;
                d.im = va.im - vb.im;
            }
        }
    }
}

#[inline]
fn add_scaled_into_c64(dst: &mut Mat<C64>, a: &Mat<C64>, step: f64, b: &Mat<C64>) {
    let r = dst.nrows();
    let m = dst.ncols();
    if r * m >= 32_768 {
        dst.par_col_iter_mut()
            .zip(a.par_col_iter())
            .zip(b.par_col_iter())
            .for_each(|((mut cd, ca), cb)| {
                for i in 0..r {
                    let va = ca[i];
                    let vb = cb[i];
                    cd[i] = c64_new(va.re + step * vb.re, va.im + step * vb.im);
                }
            });
    } else {
        for j in 0..m {
            let cd = dst.col_as_slice_mut(j);
            let ca = a.col_as_slice(j);
            let cb = b.col_as_slice(j);
            for ((d, va), vb) in cd.iter_mut().zip(ca.iter()).zip(cb.iter()) {
                d.re = va.re + step * vb.re;
                d.im = va.im + step * vb.im;
            }
        }
    }
}

/// Project tangent vector v onto tangent space of X X^H = I_r: v - Herm(v X^H) X.
fn project_tangent_c64(
    x: &Mat<C64>,
    v: &mut Mat<C64>,
    tmp_r: &mut Mat<C64>,
    par: Par,
) {
    let r = x.nrows();
    matmul(
        tmp_r.as_mut(),
        Accum::Replace,
        v.as_ref(),
        x.adjoint(),
        c64_new(1.0, 0.0),
        par,
    );
    for i in 0..r {
        tmp_r[(i, i)] = c64_new(tmp_r[(i, i)].re, 0.0);
        for j in (i + 1)..r {
            let a = tmp_r[(i, j)];
            let b = tmp_r[(j, i)];
            let avg = c64_new(0.5 * (a.re + b.re), 0.5 * (a.im - b.im));
            tmp_r[(i, j)] = avg;
            tmp_r[(j, i)] = avg.conj();
        }
    }
    matmul(
        v.as_mut(),
        Accum::Add,
        tmp_r.as_ref(),
        x.as_ref(),
        c64_new(-1.0, 0.0),
        par,
    );
}

/// Mixed-precision c32 spectrally-preconditioned R-LBFGS warm-start for large rank problems.
fn warmstart_c32(
    state: &SupportState,
    x_init: &Mat<C64>,
    max_iters: usize,
    lbfgs_hist: usize,
    par: Par,
    prof: &mut ProfileStats,
    t_origin: Instant,
    trace: &mut Vec<TracePoint>,
) -> (Mat<C64>, usize) {
    let t_start = Instant::now();
    let dim = state.da * state.db;
    let r = state.r;
    let m = x_init.ncols();

    let mut t32 = Mat::<c32>::zeros(dim, r);
    for j in 0..r {
        for i in 0..dim {
            let v = state.t_mat[(i, j)];
            t32[(i, j)] = c32::new(v.re as f32, v.im as f32);
        }
    }
    let mut x = Mat::<c32>::zeros(r, m);
    for j in 0..m {
        for i in 0..r {
            let v = x_init[(i, j)];
            x[(i, j)] = c32::new(v.re as f32, v.im as f32);
        }
    }
    retract_cholesky_qr_c32(&mut x, par);

    let panel = m.min((8_000_000usize / dim.max(1)).max(64));
    let mut a_buf = vec![c32::new(0.0, 0.0); dim * panel];
    let mut g_buf = vec![c32::new(0.0, 0.0); dim * panel];

    let eval_c32 = |x_in: &Mat<c32>,
                    h_out: &mut Mat<c32>,
                    m_out: &mut Mat<c32>,
                    xi_out: &mut Mat<c32>,
                    need_grad: bool,
                    a_buf: &mut [c32],
                    g_buf: &mut [c32]|
     -> f64 {
        let mut total_u = 0.0f64;
        let mut j0 = 0;
        while j0 < m {
            let b = (m - j0).min(panel);
            let x_blk = x_in.subcols(j0, b);
            {
                let a_mat = MatMut::from_column_major_slice_mut(&mut a_buf[..dim * b], dim, b);
                matmul(
                    a_mat,
                    Accum::Replace,
                    t32.as_ref(),
                    x_blk,
                    c32::new(1.0, 0.0),
                    par,
                );
            }
            let da = state.da;
            let db = state.db;
            let blk_u = if need_grad {
                a_buf[..dim * b]
                    .par_chunks(dim)
                    .zip(g_buf[..dim * b].par_chunks_mut(dim))
                    .map_init(
                        || AtomWorkspace32::new(da, db),
                        |ws, (ac, gc)| ws.eval_atom(ac, gc, true).0,
                    )
                    .sum::<f64>()
            } else {
                a_buf[..dim * b]
                    .par_chunks(dim)
                    .map_init(
                        || (AtomWorkspace32::new(da, db), Vec::new()),
                        |(ws, dummy), ac| ws.eval_atom(ac, dummy, false).0,
                    )
                    .sum::<f64>()
            };
            total_u += blk_u;
            if need_grad {
                let g_mat = MatRef::from_column_major_slice(&g_buf[..dim * b], dim, b);
                matmul(
                    h_out.subcols_mut(j0, b),
                    Accum::Replace,
                    t32.adjoint(),
                    g_mat,
                    c32::new(1.0, 0.0),
                    par,
                );
            }
            j0 += b;
        }
        if need_grad {
            matmul(
                m_out.as_mut(),
                Accum::Replace,
                h_out.as_ref(),
                x_in.adjoint(),
                c32::new(1.0, 0.0),
                par,
            );
            for i in 0..r {
                m_out[(i, i)] = c32::new(m_out[(i, i)].re, 0.0);
                for j in (i + 1)..r {
                    let a = m_out[(i, j)];
                    let b = m_out[(j, i)];
                    let avg = c32::new(0.5 * (a.re + b.re), 0.5 * (a.im - b.im));
                    m_out[(i, j)] = avg;
                    m_out[(j, i)] = avg.conj();
                }
            }
            xi_out.copy_from(h_out.as_ref());
            matmul(
                xi_out.as_mut(),
                Accum::Add,
                m_out.as_ref(),
                x_in.as_ref(),
                c32::new(-1.0, 0.0),
                par,
            );
        }
        total_u
    };

    let dot32 = |a: &Mat<c32>, b: &Mat<c32>| -> f64 {
        (0..m)
            .into_par_iter()
            .map(|j| {
                let ca = a.col_as_slice(j);
                let cb = b.col_as_slice(j);
                let mut s = 0.0f64;
                for (va, vb) in ca.iter().zip(cb.iter()) {
                    s += (va.re as f64) * (vb.re as f64) + (va.im as f64) * (vb.im as f64);
                }
                s
            })
            .sum()
    };

    let proj32 = |x_cur: &Mat<c32>, v: &mut Mat<c32>, tmp: &mut Mat<c32>| {
        matmul(tmp.as_mut(), Accum::Replace, v.as_ref(), x_cur.adjoint(), c32::new(1.0, 0.0), par);
        for i in 0..r {
            tmp[(i, i)] = c32::new(tmp[(i, i)].re, 0.0);
            for j in (i + 1)..r {
                let a = tmp[(i, j)];
                let b = tmp[(j, i)];
                let avg = c32::new(0.5 * (a.re + b.re), 0.5 * (a.im - b.im));
                tmp[(i, j)] = avg;
                tmp[(j, i)] = avg.conj();
            }
        }
        matmul(v.as_mut(), Accum::Add, tmp.as_ref(), x_cur.as_ref(), c32::new(-1.0, 0.0), par);
    };

    let r_scale = (r as f64).max(1.0);
    let mu_reg = 0.02 / r_scale;
    let raw_inv: Vec<f64> = state.lambdas.iter().map(|&l| 1.0 / (l + mu_reg)).collect();
    let avg_inv = raw_inv.iter().sum::<f64>() / r_scale;
    let precond_w: Vec<f64> = raw_inv.iter().map(|&v| (v / avg_inv).clamp(0.02, 50.0)).collect();

    let mut h_mat = Mat::<c32>::zeros(r, m);
    let mut m_mat = Mat::<c32>::zeros(r, r);
    let mut xi = Mat::<c32>::zeros(r, m);
    let mut x_trial = Mat::<c32>::zeros(r, m);
    let mut h_new = Mat::<c32>::zeros(r, m);
    let mut xi_new = Mat::<c32>::zeros(r, m);
    let mut dir = Mat::<c32>::zeros(r, m);

    let mut f_val = eval_c32(&x, &mut h_mat, &mut m_mat, &mut xi, true, &mut a_buf, &mut g_buf);
    let mut g_norm = dot32(&xi, &xi).sqrt();
    trace.push(TracePoint {
        iter: 0,
        elapsed_s: t_origin.elapsed().as_secs_f64(),
        upper: f_val,
        grad_norm: g_norm,
    });

    let mut s_hist: Vec<Mat<c32>> = Vec::with_capacity(lbfgs_hist);
    let mut y_hist: Vec<Mat<c32>> = Vec::with_capacity(lbfgs_hist);
    let mut rho_hist: Vec<f64> = Vec::with_capacity(lbfgs_hist);
    let mut gamma = (0.5 * r_scale).clamp(0.5, 500.0);
    let mut recent_f = [f_val; 5];
    let mut stall = 0usize;
    let mut iters = 0usize;

    for iter in 0..max_iters {
        if g_norm < 3e-4 {
            break;
        }
        dir.copy_from(xi.as_ref());
        let k = s_hist.len();
        let mut alpha_buf = [0.0f64; 16];
        for idx in (0..k).rev() {
            let a = rho_hist[idx] * dot32(&s_hist[idx], &dir);
            alpha_buf[idx] = a;
            let af = a as f32;
            for j in 0..m {
                let cd = dir.col_as_slice_mut(j);
                let cy = y_hist[idx].col_as_slice(j);
                for (d, yv) in cd.iter_mut().zip(cy.iter()) {
                    d.re -= af * yv.re;
                    d.im -= af * yv.im;
                }
            }
        }
        for j in 0..m {
            let cd = dir.col_as_slice_mut(j);
            for (d, &pw) in cd.iter_mut().zip(precond_w.iter()) {
                let sc = (gamma * pw) as f32;
                d.re *= sc;
                d.im *= sc;
            }
        }
        for idx in 0..k {
            let b = rho_hist[idx] * dot32(&y_hist[idx], &dir);
            let diff = (alpha_buf[idx] - b) as f32;
            for j in 0..m {
                let cd = dir.col_as_slice_mut(j);
                let cs = s_hist[idx].col_as_slice(j);
                for (d, sv) in cd.iter_mut().zip(cs.iter()) {
                    d.re += diff * sv.re;
                    d.im += diff * sv.im;
                }
            }
        }
        for j in 0..m {
            for d in dir.col_as_slice_mut(j).iter_mut() {
                d.re = -d.re;
                d.im = -d.im;
            }
        }
        proj32(&x, &mut dir, &mut m_mat);

        let dn = dot32(&dir, &dir).sqrt();
        let max_dir = 1.5 * r_scale.sqrt();
        if dn > max_dir && dn.is_finite() {
            let sc = (max_dir / dn) as f32;
            for j in 0..m {
                for d in dir.col_as_slice_mut(j).iter_mut() {
                    d.re *= sc;
                    d.im *= sc;
                }
            }
        }

        let mut slope = 2.0 * dot32(&xi, &dir);
        if !slope.is_finite() || slope >= 0.0 {
            s_hist.clear();
            y_hist.clear();
            rho_hist.clear();
            let gs = gamma.min(max_dir / g_norm.max(1e-20)) as f32;
            for j in 0..m {
                let cd = dir.col_as_slice_mut(j);
                let cx = xi.col_as_slice(j);
                for (d, xv) in cd.iter_mut().zip(cx.iter()) {
                    d.re = -gs * xv.re;
                    d.im = -gs * xv.im;
                }
            }
            slope = -2.0 * (gs as f64) * g_norm * g_norm;
        }

        let f_ref = recent_f.iter().copied().fold(f_val, f64::max);
        let mut step = 1.0f64;
        let mut accepted = false;
        let mut accepted_ls = 0usize;
        let mut f_new = f_val;
        for ls in 0..10 {
            let sf = step as f32;
            for j in 0..m {
                let ct = x_trial.col_as_slice_mut(j);
                let cx = x.col_as_slice(j);
                let cd = dir.col_as_slice(j);
                for ((t, xv), dv) in ct.iter_mut().zip(cx.iter()).zip(cd.iter()) {
                    t.re = xv.re + sf * dv.re;
                    t.im = xv.im + sf * dv.im;
                }
            }
            retract_cholesky_qr_c32(&mut x_trial, par);
            let need_g = ls == 0;
            f_new = eval_c32(&x_trial, &mut h_new, &mut m_mat, &mut xi_new, need_g, &mut a_buf, &mut g_buf);
            if f_new.is_finite() && f_new <= f_ref + 1e-4 * step * slope {
                if !need_g {
                    eval_c32(&x_trial, &mut h_new, &mut m_mat, &mut xi_new, true, &mut a_buf, &mut g_buf);
                }
                accepted = true;
                accepted_ls = ls;
                break;
            }
            step *= 0.35;
        }
        if !accepted {
            if !s_hist.is_empty() {
                s_hist.clear();
                y_hist.clear();
                rho_hist.clear();
                continue;
            }
            break;
        }

        let mut s_mat = if s_hist.len() == lbfgs_hist && lbfgs_hist > 0 {
            s_hist.remove(0)
        } else {
            Mat::<c32>::zeros(r, m)
        };
        let mut y_mat = if y_hist.len() == lbfgs_hist && lbfgs_hist > 0 {
            y_hist.remove(0)
        } else {
            Mat::<c32>::zeros(r, m)
        };
        if rho_hist.len() == lbfgs_hist && lbfgs_hist > 0 {
            rho_hist.remove(0);
        }
        for j in 0..m {
            let cs = s_mat.col_as_slice_mut(j);
            let cy = y_mat.col_as_slice_mut(j);
            let ct = x_trial.col_as_slice(j);
            let cx = x.col_as_slice(j);
            let cn = xi_new.col_as_slice(j);
            let co = xi.col_as_slice(j);
            for i in 0..r {
                cs[i] = ct[i] - cx[i];
                cy[i] = cn[i] - co[i];
            }
        }
        proj32(&x_trial, &mut y_mat, &mut m_mat);

        let sy = dot32(&s_mat, &y_mat);
        let ss = dot32(&s_mat, &s_mat);
        let mut y_py = 0.0;
        let mut yy = 0.0;
        for j in 0..m {
            let cy = y_mat.col_as_slice(j);
            for (v, &pw) in cy.iter().zip(precond_w.iter()) {
                let n2 = (v.re as f64) * (v.re as f64) + (v.im as f64) * (v.im as f64);
                yy += n2;
                y_py += pw * n2;
            }
        }
        let gamma_cap = (50.0 * r_scale).max(1e4);
        if sy > 1e-10 * (ss * yy).sqrt() && lbfgs_hist > 0 {
            s_hist.push(s_mat);
            y_hist.push(y_mat);
            rho_hist.push(1.0 / sy);
            gamma = (sy / y_py.max(1e-24)).clamp(1e-5, gamma_cap);
        } else if accepted_ls == 0 {
            gamma = (gamma * 2.5).min(gamma_cap);
        }

        let rel_imp = (f_val - f_new).abs() / (1.0 + f_val.abs());
        std::mem::swap(&mut x, &mut x_trial);
        std::mem::swap(&mut xi, &mut xi_new);
        std::mem::swap(&mut h_mat, &mut h_new);
        f_val = f_new;
        g_norm = dot32(&xi, &xi).sqrt();
        iters = iter + 1;
        recent_f[iter % recent_f.len()] = f_val;
        trace.push(TracePoint {
            iter: iters,
            elapsed_s: t_origin.elapsed().as_secs_f64(),
            upper: f_val,
            grad_norm: g_norm,
        });
        if rel_imp < 2e-6 {
            stall += 1;
            if stall >= 6 {
                break;
            }
        } else {
            stall = 0;
        }
    }

    let mut x_out = Mat::<C64>::zeros(r, m);
    for j in 0..m {
        for i in 0..r {
            let v = x[(i, j)];
            x_out[(i, j)] = c64_new(v.re as f64, v.im as f64);
        }
    }
    retract_cholesky_qr_c64(&mut x_out, par);
    prof.warmstart_c32_s += t_start.elapsed().as_secs_f64();
    (x_out, iters)
}

/// Optimize the formation upper bound over X (r x m, X X^H = I_r) using Riemannian L-BFGS.
pub fn optimize_stiefel(
    state: &SupportState,
    x_init: Mat<C64>,
    cfg: &StiefelConfig,
    prof: &mut ProfileStats,
    t_origin: Instant,
) -> StiefelResult {
    let r = state.r;
    let m = x_init.ncols();
    let par = cfg.par;

    // Limit L-BFGS history memory for very large r * m so we always stay well under 12 GB.
    let rm = r * m;
    let hist_cap = if rm > 10_000_000 {
        3
    } else if rm > 1_000_000 {
        6
    } else {
        cfg.lbfgs_history
    };

    let mut trace = Vec::new();
    let mut total_iters = 0usize;

    let mut x = if cfg.use_c32_warmstart && r >= 64 && cfg.c32_max_iters > 0 {
        let (xw, wi) = warmstart_c32(
            state,
            &x_init,
            cfg.c32_max_iters,
            hist_cap.min(12),
            par,
            prof,
            t_origin,
            &mut trace,
        );
        total_iters += wi;
        xw
    } else {
        let mut x0 = x_init;
        let t_r = Instant::now();
        retract_cholesky_qr_c64(&mut x0, par);
        prof.retract_s += t_r.elapsed().as_secs_f64();
        x0
    };

    let mut h_mat = Mat::<C64>::zeros(r, m);
    let mut m_mat = Mat::<C64>::zeros(r, r);
    let mut xi = Mat::<C64>::zeros(r, m);
    let mut x_trial = Mat::<C64>::zeros(r, m);
    let mut h_new = Mat::<C64>::zeros(r, m);
    let mut m_new = Mat::<C64>::zeros(r, r);
    let mut xi_new = Mat::<C64>::zeros(r, m);
    let mut dir = Mat::<C64>::zeros(r, m);
    let mut tmp_r = Mat::<C64>::zeros(r, r);
    let mut eval_scratch = EvalScratch64::new(state.da * state.db, m);
    let mut chol_gram = Mat::<C64>::zeros(r, r);
    let chol_req = cholesky_in_place_scratch::<C64>(r, par, default());
    let mut chol_mem = MemBuffer::new(chol_req);

    let (mut f_val, mut p_sum) = eval_stiefel_c64_scratch(
        state,
        &x,
        &mut h_mat,
        &mut m_mat,
        &mut xi,
        true,
        par,
        &mut eval_scratch,
        prof,
    );
    let mut g_norm = real_inner_c64(&xi, &xi).sqrt();
    trace.push(TracePoint {
        iter: total_iters,
        elapsed_s: t_origin.elapsed().as_secs_f64(),
        upper: f_val,
        grad_norm: g_norm,
    });

    let mut s_hist: Vec<Mat<C64>> = Vec::with_capacity(hist_cap);
    let mut y_hist: Vec<Mat<C64>> = Vec::with_capacity(hist_cap);
    let mut rho_hist: Vec<f64> = Vec::with_capacity(hist_cap);
    // Spectral diagonal preconditioner P_0 = diag(1 / (lambda_k + mu)) normalized to unit geometric mean!
    // Since row k of H = D V0^H G_amb scales as sqrt(lambda_k), Hessian row k scales as lambda_k.
    let r_scale = (r as f64).max(1.0);
    let mean_lam = 1.0 / r_scale;
    let mu_reg = 0.02 * mean_lam;
    let raw_inv: Vec<f64> = state
        .lambdas
        .iter()
        .map(|&l| 1.0 / (l + mu_reg))
        .collect();
    // Normalize so median/mean of precond_w is 1.0, and gamma tracks overall scale ~ r
    let avg_inv = raw_inv.iter().sum::<f64>() / r_scale;
    let precond_w: Vec<f64> = raw_inv.iter().map(|&v| (v / avg_inv).clamp(0.02, 50.0)).collect();
    let mut row_scales = vec![0.0f64; r];

    let mut gamma = (0.5 * r_scale).clamp(0.5, 500.0);
    let mut stall_count = 0usize;
    let mut recent_f = [f_val; 5];

    for iter in 0..cfg.max_iters {
        if g_norm <= cfg.grad_tol {
            break;
        }
        if let Some(target) = cfg.target_stop {
            if f_val <= target {
                break;
            }
        }

        // Spectrally preconditioned L-BFGS two-loop recursion
        let t_lb = Instant::now();
        dir.copy_from(xi.as_ref());
        let k = s_hist.len();
        let mut alpha_buf = [0.0f64; 16];
        for idx in (0..k).rev() {
            let a = rho_hist[idx] * real_inner_c64(&s_hist[idx], &dir);
            alpha_buf[idx] = a;
            axpy_c64(&mut dir, -a, &y_hist[idx]);
        }
        for i in 0..r {
            row_scales[i] = gamma * precond_w[i];
        }
        scale_rows_c64(&mut dir, &row_scales);
        for idx in 0..k {
            let b = rho_hist[idx] * real_inner_c64(&y_hist[idx], &dir);
            let diff = alpha_buf[idx] - b;
            axpy_c64(&mut dir, diff, &s_hist[idx]);
        }
        scale_c64(&mut dir, -1.0);
        project_tangent_c64(&x, &mut dir, &mut tmp_r, par);

        // Cap trial step norm to at most ~1.5 * sqrt(r) so retraction stays well-conditioned
        let dir_norm = real_inner_c64(&dir, &dir).sqrt();
        let max_dir = 1.5 * r_scale.sqrt();
        if dir_norm > max_dir && dir_norm.is_finite() {
            scale_c64(&mut dir, max_dir / dir_norm);
        }

        // True directional derivative is 2 * Re tr(dir^H xi)
        let mut slope = 2.0 * real_inner_c64(&xi, &dir);
        if !slope.is_finite() || slope >= -1e-16 * g_norm * g_norm {
            s_hist.clear();
            y_hist.clear();
            rho_hist.clear();
            dir.copy_from(xi.as_ref());
            for i in 0..r {
                row_scales[i] = -gamma * precond_w[i];
            }
            scale_rows_c64(&mut dir, &row_scales);
            project_tangent_c64(&x, &mut dir, &mut tmp_r, par);
            let dn = real_inner_c64(&dir, &dir).sqrt();
            if dn > max_dir && dn.is_finite() {
                scale_c64(&mut dir, max_dir / dn);
            }
            slope = 2.0 * real_inner_c64(&xi, &dir);
            if slope >= 0.0 {
                let g_step = gamma.min(max_dir / g_norm.max(1e-30));
                dir.copy_from(xi.as_ref());
                scale_c64(&mut dir, -g_step);
                slope = -2.0 * g_step * g_norm * g_norm;
            }
        }
        prof.lbfgs_ops_s += t_lb.elapsed().as_secs_f64();

        // Non-monotone Armijo backtracking line search (Grippo window = 5)
        let f_ref = recent_f.iter().copied().fold(f_val, f64::max);
        let mut step = 1.0f64;
        let mut accepted = false;
        let mut accepted_ls = 0usize;
        let mut f_new = f_val;
        let mut p_new = p_sum;

        for ls in 0..14 {
            let t_ls = Instant::now();
            add_scaled_into_c64(&mut x_trial, &x, step, &dir);
            retract_cholesky_qr_c64_scratch(&mut x_trial, &mut chol_gram, &mut chol_mem, par);
            prof.retract_s += t_ls.elapsed().as_secs_f64();

            let compute_grad_now = ls == 0;
            let (fn_val, pn_val) = eval_stiefel_c64_scratch(
                state,
                &x_trial,
                &mut h_new,
                &mut m_new,
                &mut xi_new,
                compute_grad_now,
                par,
                &mut eval_scratch,
                prof,
            );
            f_new = fn_val;
            p_new = pn_val;
            if f_new.is_finite() && f_new <= f_ref + 1e-4 * step * slope {
                if !compute_grad_now {
                    eval_stiefel_c64_scratch(
                        state,
                        &x_trial,
                        &mut h_new,
                        &mut m_new,
                        &mut xi_new,
                        true,
                        par,
                        &mut eval_scratch,
                        prof,
                    );
                }
                accepted = true;
                accepted_ls = ls;
                break;
            }
            step *= 0.35;
        }

        if !accepted {
            if !s_hist.is_empty() {
                s_hist.clear();
                y_hist.clear();
                rho_hist.clear();
                gamma = (0.5 * r_scale).clamp(0.5, 500.0);
                continue;
            }
            break;
        }

        // Update L-BFGS pairs: always transport s and y to new tangent space at x_trial!
        let t_upd = Instant::now();
        let mut s_mat = if s_hist.len() == hist_cap && hist_cap > 0 {
            s_hist.remove(0)
        } else {
            Mat::<C64>::zeros(r, m)
        };
        let mut y_mat = if y_hist.len() == hist_cap && hist_cap > 0 {
            y_hist.remove(0)
        } else {
            Mat::<C64>::zeros(r, m)
        };
        if rho_hist.len() == hist_cap && hist_cap > 0 {
            rho_hist.remove(0);
        }
        sub_into_c64(&mut s_mat, &x_trial, &x);
        sub_into_c64(&mut y_mat, &xi_new, &xi);
        // Project y_mat onto tangent space at x_trial (s_mat normal component is O(||dx||^2),
        // skipping its projection at large rm saves 2 full GEMMs per iteration!).
        if rm <= 4_096 {
            project_tangent_c64(&x_trial, &mut s_mat, &mut tmp_r, par);
        }
        project_tangent_c64(&x_trial, &mut y_mat, &mut tmp_r, par);

        // Preconditioned curvature scaling: gamma = <s, y> / <y, P_0 y>
        let sy = real_inner_c64(&s_mat, &y_mat);
        let ss = real_inner_c64(&s_mat, &s_mat);
        let mut y_py = 0.0;
        let mut yy = 0.0;
        for j in 0..m {
            let cy = y_mat.col_as_slice(j);
            for (v, &pw) in cy.iter().zip(precond_w.iter()) {
                let n2 = v.re * v.re + v.im * v.im;
                yy += n2;
                y_py += pw * n2;
            }
        }
        let gamma_cap = (50.0 * r_scale).max(1e4);
        if sy > 1e-12 * (ss * yy).sqrt() && hist_cap > 0 {
            s_hist.push(s_mat);
            y_hist.push(y_mat);
            rho_hist.push(1.0 / sy);
            gamma = (sy / y_py.max(1e-30)).clamp(1e-6, gamma_cap);
        } else if accepted_ls == 0 {
            gamma = (gamma * 2.5).min(gamma_cap);
        }
        prof.lbfgs_ops_s += t_upd.elapsed().as_secs_f64();

        let f_drop = f_val - f_new;
        std::mem::swap(&mut x, &mut x_trial);
        std::mem::swap(&mut h_mat, &mut h_new);
        std::mem::swap(&mut m_mat, &mut m_new);
        std::mem::swap(&mut xi, &mut xi_new);
        f_val = f_new;
        p_sum = p_new;
        g_norm = real_inner_c64(&xi, &xi).sqrt();
        total_iters += 1;
        prof.total_iters += 1;
        recent_f[iter % recent_f.len()] = f_val;

        trace.push(TracePoint {
            iter: total_iters,
            elapsed_s: t_origin.elapsed().as_secs_f64(),
            upper: f_val,
            grad_norm: g_norm,
        });

        if f_drop.abs() <= cfg.rel_f_tol * (1.0 + f_val.abs()) {
            stall_count += 1;
            if stall_count >= 8 {
                break;
            }
        } else {
            stall_count = 0;
        }
    }

    // Extract physical witness W = D^{-1} M D^{-1} in support eigenbasis (Statement 12)
    let mut w_witness = Mat::<C64>::zeros(r, r);
    let mut tr_w_rho = 0.0;
    for i in 0..r {
        let inv_di = 1.0 / state.d_sqrt[i];
        tr_w_rho += m_mat[(i, i)].re;
        for j in 0..r {
            let inv_dj = 1.0 / state.d_sqrt[j];
            let v = m_mat[(i, j)];
            w_witness[(i, j)] = c64_new(v.re * inv_di * inv_dj, v.im * inv_di * inv_dj);
        }
    }
    let iso_residual = isometry_residual_c64(&x, par);

    StiefelResult {
        x,
        upper: f_val,
        m_mult: m_mat,
        w_witness,
        grad_norm: g_norm,
        iso_residual,
        weight_residual: (p_sum - 1.0).abs(),
        witness_trace_residual: (tr_w_rho - f_val).abs(),
        iters: total_iters,
        trace,
    }
}
