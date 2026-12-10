//! Ultra-fast per-atom entanglement entropy and entanglement-Hamiltonian gradient kernel.
//!
//! For an unnormalized bipartite amplitude a_i in C^(da*db), reshaped to A_i (da x db):
//!   p_i = ||A_i||_F^2
//!   B_i = A_i A_i^H (if da <= db) or A_i^H A_i (if db < da), Hermitian s x s with s = min(da, db).
//!   B_i = Q_i diag(mu_j) Q_i^H,  q_j = mu_j / p_i,  S_i = -sum_j q_j log2(q_j).
//!   Entanglement Hamiltonian action: (K_i \otimes I) a_i = vec(K_i A_i) where K_i = -log2(B_i / p_i).
//!
//! Optimizations:
//! - Analytic closed-form 2x2 Hermitian eigendecomposition (zero LAPACK/faer overhead).
//! - Fast Hermitian HERK (lower triangular) + faer `self_adjoint_evd` with reusable per-thread
//!   `MemBuffer` (zero heap allocations in the hot loop).
//! - Automatic per-atom thin-SVD fallback only when a borderline singular value in (1e-11, 1e-5.5)
//!   could suffer precision loss from squaring A_i -> A_i A_i^H.
//! - Both f64 (`c64`) and f32 (`c32`) paths for mixed-precision warm-start + f64 refinement.

use crate::state::{c64_new, C64};
use faer::dyn_stack::{MemBuffer, MemStack};
use faer::linalg::evd::{self, SelfAdjointEvdParams};
use faer::linalg::matmul::matmul;
use faer::linalg::matmul::triangular::{self, BlockStructure};
use faer::diag::Diag;
use faer::prelude::default;
use faer::{c32, Accum, Mat, Par};

const INV_LN2: f64 = std::f64::consts::LOG2_E;
const INV_LN2_F32: f32 = std::f32::consts::LOG2_E;

/// Compute entropy S(sigma) in bits from unnormalized nonnegative eigenvalues mu_j summing to p.
#[inline]
pub fn entropy_from_eigs(eigs: &[f64], p: f64) -> f64 {
    if p <= 1e-30 {
        return 0.0;
    }
    let inv_p = 1.0 / p;
    let mut s = 0.0;
    for &mu in eigs {
        if mu > 0.0 {
            let q = mu * inv_p;
            if q > 1e-300 && q < 1.0 {
                s -= q * q.ln();
            }
        }
    }
    s * INV_LN2
}

/// Pure-state entropy of a single (possibly unnormalized) amplitude vector `a` of length da * db.
pub fn pure_entropy_c64(a: &[C64], da: usize, db: usize) -> f64 {
    let mut ws = AtomWorkspace64::new(da, db);
    let mut grad_dummy = vec![c64_new(0.0, 0.0); da * db];
    let (p_s, p) = ws.eval_atom(a, &mut grad_dummy, false);
    if p <= 1e-30 {
        0.0
    } else {
        p_s / p
    }
}

/// Reusable per-thread workspace for zero-allocation f64 atom evaluation.
pub struct AtomWorkspace64 {
    pub da: usize,
    pub db: usize,
    pub s: usize,
    pub transposed: bool, // true if db < da so we work on A^T (db x da)
    a_mat: Mat<C64>,      // s x l  (l = max(da, db))
    b_mat: Mat<C64>,      // s x s
    q_mat: Mat<C64>,      // s x s
    y_mat: Mat<C64>,      // s x l
    g_mat: Mat<C64>,      // s x l
    eig_diag: Diag<C64>,  // s
    evd_mem: MemBuffer,
}

impl AtomWorkspace64 {
    pub fn new(da: usize, db: usize) -> Self {
        let transposed = db < da;
        let s = da.min(db);
        let l = da.max(db);
        let req = evd::self_adjoint_evd_scratch::<C64>(
            s,
            evd::ComputeEigenvectors::Yes,
            Par::Seq,
            default(),
        );
        Self {
            da,
            db,
            s,
            transposed,
            a_mat: Mat::zeros(s, l),
            b_mat: Mat::zeros(s, s),
            q_mat: Mat::zeros(s, s),
            y_mat: Mat::zeros(s, l),
            g_mat: Mat::zeros(s, l),
            eig_diag: Diag::zeros(s),
            evd_mem: MemBuffer::new(req),
        }
    }

    /// Evaluate one atom `a` (length da*db).
    /// Returns `(p_i * S_i, p_i)`. If `need_grad`, writes `(K_i \otimes I) a_i` to `grad_out`.
    pub fn eval_atom(&mut self, a: &[C64], grad_out: &mut [C64], need_grad: bool) -> (f64, f64) {
        let s = self.s;
        let l = self.da.max(self.db);
        let mut p = 0.0;
        if !self.transposed {
            for i in 0..s {
                let row_off = i * l;
                for j in 0..l {
                    let v = a[row_off + j];
                    p += v.re * v.re + v.im * v.im;
                    self.a_mat[(i, j)] = v;
                }
            }
        } else {
            for i in 0..self.da {
                let row_off = i * self.db;
                for j in 0..self.db {
                    let v = a[row_off + j];
                    p += v.re * v.re + v.im * v.im;
                    self.a_mat[(j, i)] = v;
                }
            }
        }
        if p <= 1e-30 {
            if need_grad {
                for x in grad_out.iter_mut() {
                    *x = c64_new(0.0, 0.0);
                }
            }
            return (0.0, p);
        }
        if s == 1 {
            if need_grad {
                for x in grad_out.iter_mut() {
                    *x = c64_new(0.0, 0.0);
                }
            }
            return (0.0, p);
        }

        // Ultra-fast closed-form 2x2 Hermitian eigendecomposition!
        if s == 2 {
            return self.eval_atom_s2(p, grad_out, need_grad);
        }

        // Form lower triangle of B = A A^H via HERK
        triangular::matmul(
            self.b_mat.as_mut(),
            BlockStructure::TriangularLower,
            Accum::Replace,
            self.a_mat.as_ref(),
            BlockStructure::Rectangular,
            self.a_mat.adjoint(),
            BlockStructure::Rectangular,
            c64_new(1.0, 0.0),
            Par::Seq,
        );

        let stack = MemStack::new(&mut self.evd_mem);
        let evd_ok = evd::self_adjoint_evd(
            self.b_mat.as_ref(),
            self.eig_diag.as_mut(),
            Some(self.q_mat.as_mut()),
            Par::Seq,
            stack,
            default::<faer::Spec<SelfAdjointEvdParams, C64>>(),
        )
        .is_ok();

        if !evd_ok {
            return self.eval_atom_svd_fallback(p, grad_out, need_grad);
        }

        // Compute Y = Q^H A (s x l). Recomputing exact row norms ||Y[j,:]||^2 eliminates
        // squaring cancellation for zero singular values and lets us detect borderline
        // singular values that need SVD fallback.
        matmul(
            self.y_mat.as_mut(),
            Accum::Replace,
            self.q_mat.adjoint(),
            self.a_mat.as_ref(),
            c64_new(1.0, 0.0),
            Par::Seq,
        );

        let inv_p = 1.0 / p;
        let mut p_s = 0.0;
        let mut needs_svd = false;
        let mut mu_buf = [0.0f64; 128];
        let mut mu_vec = if s > 128 {
            vec![0.0f64; s]
        } else {
            Vec::new()
        };
        let mus: &mut [f64] = if s > 128 {
            &mut mu_vec
        } else {
            &mut mu_buf[..s]
        };

        for j in 0..s {
            let mut row_n2 = 0.0;
            for c in 0..l {
                let v = self.y_mat[(j, c)];
                row_n2 += v.re * v.re + v.im * v.im;
            }
            mus[j] = row_n2;
            let q = row_n2 * inv_p;
            if q > 1e-28 && q < 1e-11 {
                needs_svd = true;
            }
        }

        if needs_svd && need_grad {
            return self.eval_atom_svd_fallback(p, grad_out, need_grad);
        }

        for j in 0..s {
            let mu = mus[j];
            let q = mu * inv_p;
            if q > 1e-28 && q < 1.0 {
                let neg_log2_q = -q.ln() * INV_LN2;
                p_s += mu * neg_log2_q;
                if need_grad {
                    for c in 0..l {
                        let v = self.y_mat[(j, c)];
                        self.y_mat[(j, c)] = c64_new(v.re * neg_log2_q, v.im * neg_log2_q);
                    }
                }
            } else if need_grad {
                for c in 0..l {
                    self.y_mat[(j, c)] = c64_new(0.0, 0.0);
                }
            }
        }

        if need_grad {
            matmul(
                self.g_mat.as_mut(),
                Accum::Replace,
                self.q_mat.as_ref(),
                self.y_mat.as_ref(),
                c64_new(1.0, 0.0),
                Par::Seq,
            );
            self.write_grad_out(grad_out);
        }

        (p_s, p)
    }

    #[inline]
    fn write_grad_out(&self, grad_out: &mut [C64]) {
        if !self.transposed {
            for i in 0..self.da {
                let row_off = i * self.db;
                for j in 0..self.db {
                    grad_out[row_off + j] = self.g_mat[(i, j)];
                }
            }
        } else {
            for i in 0..self.da {
                let row_off = i * self.db;
                for j in 0..self.db {
                    grad_out[row_off + j] = self.g_mat[(j, i)];
                }
            }
        }
    }

    /// Closed-form 2x2 Hermitian eigendecomposition (exact, branch-minimal, no allocations).
    #[inline]
    fn eval_atom_s2(&mut self, p: f64, grad_out: &mut [C64], need_grad: bool) -> (f64, f64) {
        let l = self.da.max(self.db);
        let mut b00 = 0.0f64;
        let mut b11 = 0.0f64;
        let mut b01_re = 0.0f64;
        let mut b01_im = 0.0f64;
        for j in 0..l {
            let a0 = self.a_mat[(0, j)];
            let a1 = self.a_mat[(1, j)];
            b00 += a0.re * a0.re + a0.im * a0.im;
            b11 += a1.re * a1.re + a1.im * a1.im;
            // b01 = sum a0 * conj(a1)
            b01_re += a0.re * a1.re + a0.im * a1.im;
            b01_im += a0.im * a1.re - a0.re * a1.im;
        }
        let tr = b00 + b11;
        let diff = 0.5 * (b00 - b11);
        let off_n2 = b01_re * b01_re + b01_im * b01_im;
        let r = (diff * diff + off_n2).sqrt();
        // Use numerically stable formula for smaller eigenvalue: det / lam_max
        let lam_hi = 0.5 * tr + r;
        let det = (b00 * b11 - off_n2).max(0.0);
        let lam_lo = if lam_hi > 0.0 {
            (det / lam_hi).min(lam_hi)
        } else {
            0.0
        };

        let inv_p = 1.0 / p;
        let q_hi = (lam_hi * inv_p).clamp(0.0, 1.0);
        let q_lo = (lam_lo * inv_p).clamp(0.0, 1.0);
        let w_hi = if q_hi > 1e-28 && q_hi < 1.0 {
            -q_hi.ln() * INV_LN2
        } else {
            0.0
        };
        let w_lo = if q_lo > 1e-28 && q_lo < 1.0 {
            -q_lo.ln() * INV_LN2
        } else {
            0.0
        };
        let p_s = lam_hi * w_hi + lam_lo * w_lo;

        if need_grad {
            // Check if SVD fallback needed for borderline tiny singular value
            if q_lo > 1e-22 && q_lo < 1e-11 {
                return self.eval_atom_svd_fallback(p, grad_out, true);
            }
            // K = w_hi * P_hi + w_lo * P_lo
            // Since P_hi + P_lo = I and P_hi - P_lo = (B - (tr/2)I) / r:
            // K = ((w_hi + w_lo)/2) I + ((w_hi - w_lo)/(2 r)) (B - (tr/2) I)
            let w_avg = 0.5 * (w_hi + w_lo);
            let alpha = if r > 1e-30 * p {
                0.5 * (w_hi - w_lo) / r
            } else {
                0.0
            };
            let k00 = w_avg + alpha * diff;
            let k11 = w_avg - alpha * diff;
            let k01_re = alpha * b01_re;
            let k01_im = alpha * b01_im;
            for j in 0..l {
                let a0 = self.a_mat[(0, j)];
                let a1 = self.a_mat[(1, j)];
                // g0 = k00 * a0 + k01 * a1
                let g0 = c64_new(
                    k00 * a0.re + k01_re * a1.re - k01_im * a1.im,
                    k00 * a0.im + k01_re * a1.im + k01_im * a1.re,
                );
                // g1 = conj(k01) * a0 + k11 * a1
                let g1 = c64_new(
                    k01_re * a0.re + k01_im * a0.im + k11 * a1.re,
                    k01_re * a0.im - k01_im * a0.re + k11 * a1.im,
                );
                self.g_mat[(0, j)] = g0;
                self.g_mat[(1, j)] = g1;
            }
            self.write_grad_out(grad_out);
        }
        (p_s, p)
    }

    /// Exact thin-SVD fallback for borderline tiny singular values.
    fn eval_atom_svd_fallback(&mut self, p: f64, grad_out: &mut [C64], need_grad: bool) -> (f64, f64) {
        let svd = self.a_mat.thin_svd().expect("thin SVD failed on atom");
        let s_vals = svd.S().column_vector();
        let u = svd.U();
        let v = svd.V();
        let s = self.s;
        let l = self.da.max(self.db);
        let inv_p = 1.0 / p;
        let mut p_s = 0.0;
        if need_grad {
            for i in 0..s {
                for j in 0..l {
                    self.g_mat[(i, j)] = c64_new(0.0, 0.0);
                }
            }
        }
        for k in 0..s {
            let sig = s_vals[k].re;
            let mu = sig * sig;
            let q = mu * inv_p;
            if q > 1e-300 && q < 1.0 {
                let w = -q.ln() * INV_LN2;
                p_s += mu * w;
                if need_grad {
                    let scale = sig * w;
                    for i in 0..s {
                        let ui = u[(i, k)];
                        let su = c64_new(ui.re * scale, ui.im * scale);
                        for j in 0..l {
                            let vj = v[(j, k)].conj();
                            self.g_mat[(i, j)] += su * vj;
                        }
                    }
                }
            }
        }
        if need_grad {
            self.write_grad_out(grad_out);
        }
        (p_s, p)
    }
}

/// Reusable per-thread workspace for fast f32 (`c32`) warm-start atom evaluation.
pub struct AtomWorkspace32 {
    pub da: usize,
    pub db: usize,
    pub s: usize,
    pub transposed: bool,
    a_mat: Mat<c32>,
    b_mat: Mat<c32>,
    q_mat: Mat<c32>,
    y_mat: Mat<c32>,
    g_mat: Mat<c32>,
    eig_diag: Diag<c32>,
    evd_mem: MemBuffer,
}

impl AtomWorkspace32 {
    pub fn new(da: usize, db: usize) -> Self {
        let transposed = db < da;
        let s = da.min(db);
        let l = da.max(db);
        let req = evd::self_adjoint_evd_scratch::<c32>(
            s,
            evd::ComputeEigenvectors::Yes,
            Par::Seq,
            default(),
        );
        Self {
            da,
            db,
            s,
            transposed,
            a_mat: Mat::zeros(s, l),
            b_mat: Mat::zeros(s, s),
            q_mat: Mat::zeros(s, s),
            y_mat: Mat::zeros(s, l),
            g_mat: Mat::zeros(s, l),
            eig_diag: Diag::zeros(s),
            evd_mem: MemBuffer::new(req),
        }
    }

    /// Evaluate one c32 atom. Returns `(p_i * S_i, p_i)` accumulated in f64 for accuracy.
    pub fn eval_atom(&mut self, a: &[c32], grad_out: &mut [c32], need_grad: bool) -> (f64, f64) {
        let s = self.s;
        let l = self.da.max(self.db);
        let mut p = 0.0f64;
        if !self.transposed {
            for i in 0..s {
                let row_off = i * l;
                for j in 0..l {
                    let v = a[row_off + j];
                    p += (v.re as f64) * (v.re as f64) + (v.im as f64) * (v.im as f64);
                    self.a_mat[(i, j)] = v;
                }
            }
        } else {
            for i in 0..self.da {
                let row_off = i * self.db;
                for j in 0..self.db {
                    let v = a[row_off + j];
                    p += (v.re as f64) * (v.re as f64) + (v.im as f64) * (v.im as f64);
                    self.a_mat[(j, i)] = v;
                }
            }
        }
        if p <= 1e-24 || s == 1 {
            if need_grad {
                for x in grad_out.iter_mut() {
                    *x = c32::new(0.0, 0.0);
                }
            }
            return (0.0, p);
        }

        triangular::matmul(
            self.b_mat.as_mut(),
            BlockStructure::TriangularLower,
            Accum::Replace,
            self.a_mat.as_ref(),
            BlockStructure::Rectangular,
            self.a_mat.adjoint(),
            BlockStructure::Rectangular,
            c32::new(1.0, 0.0),
            Par::Seq,
        );

        let stack = MemStack::new(&mut self.evd_mem);
        let _ = evd::self_adjoint_evd(
            self.b_mat.as_ref(),
            self.eig_diag.as_mut(),
            Some(self.q_mat.as_mut()),
            Par::Seq,
            stack,
            default::<faer::Spec<SelfAdjointEvdParams, c32>>(),
        );

        matmul(
            self.y_mat.as_mut(),
            Accum::Replace,
            self.q_mat.adjoint(),
            self.a_mat.as_ref(),
            c32::new(1.0, 0.0),
            Par::Seq,
        );

        let inv_p = 1.0 / p;
        let mut p_s = 0.0f64;
        for j in 0..s {
            let mut row_n2 = 0.0f64;
            for c in 0..l {
                let v = self.y_mat[(j, c)];
                row_n2 += (v.re as f64) * (v.re as f64) + (v.im as f64) * (v.im as f64);
            }
            let q = row_n2 * inv_p;
            if q > 1e-12 && q < 1.0 {
                let w = (-q.ln() * INV_LN2) as f32;
                p_s += row_n2 * (w as f64);
                if need_grad {
                    for c in 0..l {
                        let v = self.y_mat[(j, c)];
                        self.y_mat[(j, c)] = c32::new(v.re * w, v.im * w);
                    }
                }
            } else if need_grad {
                for c in 0..l {
                    self.y_mat[(j, c)] = c32::new(0.0, 0.0);
                }
            }
        }
        let _ = INV_LN2_F32;

        if need_grad {
            matmul(
                self.g_mat.as_mut(),
                Accum::Replace,
                self.q_mat.as_ref(),
                self.y_mat.as_ref(),
                c32::new(1.0, 0.0),
                Par::Seq,
            );
            if !self.transposed {
                for i in 0..self.da {
                    let row_off = i * self.db;
                    for j in 0..self.db {
                        grad_out[row_off + j] = self.g_mat[(i, j)];
                    }
                }
            } else {
                for i in 0..self.da {
                    let row_off = i * self.db;
                    for j in 0..self.db {
                        grad_out[row_off + j] = self.g_mat[(j, i)];
                    }
                }
            }
        }
        (p_s, p)
    }
}
