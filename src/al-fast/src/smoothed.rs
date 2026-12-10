//! Smoothed-analysis / typical-case difficulty experiment under unitary basis perturbations:
//!   rho -> exp(i sigma H) rho exp(-i sigma H),  H Hermitian with ||H||_op = 1.
//!
//! For each sample, solves to stationarity (with pricing column insertion if needed), merges
//! duplicate rays at the same projective contact, and measures:
//! - time_s, iterations, raw_active_atoms, active_atoms (merged distinct contacts), least_weight
//! - at every merged contact: least eigenvalue of the 2(r-1) x 2(r-1) tangent Hessian of
//!   g_W(psi) = S(sigma_A(psi)) - <psi|W|psi>, and least Schmidt coefficient
//! - newton_sigma_min: least singular value of the square contact Newton Jacobian
//!   J = [H, -B^T; B, 0] (nodes/al-simplex.md Statement 3 / nodes/al-smoothed.md H2)
//! - multi-start pricing: search_gap, distinct_local_minima, non_contact_minima,
//!   far_margin (gap from best minimum to cheapest local minimum at distance >= 0.05 from all contacts),
//!   and tie_margin (gap between 1st and 2nd distinct local minimum, including tied contacts)
//! - proved_gap (from fast proved lower bounds including partial_transpose and ppt_log).

use crate::atom::AtomWorkspace64;
use crate::lower::{compute_proved_lower_bounds, LowerConfig};
use crate::pricing::{insert_priced_column, search_pricing, PricingConfig};
use crate::rng::Rng;
use crate::state::{c64_new, SupportState, C64, ZERO_EIG_FLOOR};
use crate::stiefel::{optimize_stiefel, random_isometry, ProfileStats, StiefelConfig};
use faer::linalg::matmul::matmul;
use faer::mat::{MatMut, MatRef};
use faer::{Accum, Mat, Par, Side};
use rayon::prelude::*;
use serde::Serialize;
use std::time::Instant;

#[derive(Clone, Debug, Serialize)]
pub struct SmoothedSample {
    pub sigma: f64,
    pub sample_idx: usize,
    pub seed: u64,
    pub time_s: f64,
    pub iterations: usize,
    #[serde(rename = "U")]
    pub upper: f64,
    #[serde(rename = "L_proved")]
    pub lower_proved: f64,
    pub lower_method: String,
    pub proved_gap: f64,
    pub grad_norm: f64,
    pub raw_active_atoms: usize,
    pub active_atoms: usize,
    pub least_weight: f64,
    pub least_curvature: f64,
    pub median_curvature: f64,
    pub least_schmidt: f64,
    /// Least singular value of the square contact Newton Jacobian J = [H, -B^T; B, 0] (Statement 3).
    pub newton_sigma_min: Option<f64>,
    pub newton_dim: usize,
    pub search_gap: f64,
    pub distinct_local_minima: usize,
    pub non_contact_minima: usize,
    /// Gap from best local minimum to cheapest non-contact local minimum (distance >= 0.05 from all contacts).
    pub far_margin: Option<f64>,
    /// Raw gap between best and second-best distinct local minimum (0 when >= 2 tied contacts).
    pub tie_margin: Option<f64>,
    pub best_local_min_g: f64,
    pub second_local_min_g: Option<f64>,
    pub cheapest_far_min_g: Option<f64>,
}

/// Build the 3x3 Tiles UPB PPT bound-entangled state (rank 4, exact PPT).
/// Bennett et al., Phys. Rev. Lett. 82, 5385 (1999):
///   u0 = |0> (|0>-|1>)/sqrt(2), u1 = |2> (|1>-|2>)/sqrt(2),
///   u2 = (|0>-|1>)/sqrt(2) |2>, u3 = (|1>-|2>)/sqrt(2) |0>,
///   u4 = (|0>+|1>+|2>)/sqrt(3) x (|0>+|1>+|2>)/sqrt(3).
/// rho = (I_9 - sum |u_k><u_k|) / 4.
pub fn build_tiles_upb_3x3() -> SupportState {
    let s2 = std::f64::consts::FRAC_1_SQRT_2;
    let s3 = 1.0 / 3.0f64.sqrt();
    let mut u = vec![[0.0f64; 9]; 5];
    u[0][0] = s2;
    u[0][1] = -s2;
    u[1][7] = s2;
    u[1][8] = -s2;
    u[2][2] = s2;
    u[2][5] = -s2;
    u[3][3] = s2;
    u[3][6] = -s2;
    for x in &mut u[4] {
        *x = s3 * s3;
    }
    let mut rho = Mat::<C64>::zeros(9, 9);
    for i in 0..9 {
        rho[(i, i)] = c64_new(0.25, 0.0);
        for j in 0..9 {
            let mut proj = 0.0;
            for uk in &u {
                proj += uk[i] * uk[j];
            }
            rho[(i, j)].re -= 0.25 * proj;
        }
    }
    SupportState::from_dense(3, 3, &rho, ZERO_EIG_FLOOR).expect("Tiles UPB 3x3 construction failed")
}

/// Apply rho -> exp(i sigma H) rho exp(-i sigma H) with random Hermitian H (||H||_op = 1)
/// directly to the support eigenvectors V0 -> exp(i sigma H) V0, preserving spectrum and rank.
pub fn perturb_state_unitary(base: &SupportState, sigma: f64, seed: u64) -> SupportState {
    if sigma == 0.0 {
        return base.clone();
    }
    let dim = base.da * base.db;
    let mut rng = Rng::from_seed(seed);
    let mut h = Mat::<C64>::zeros(dim, dim);
    for i in 0..dim {
        let z = rng.complex_normal();
        h[(i, i)] = c64_new(z.re, 0.0);
        for j in (i + 1)..dim {
            let z = rng.complex_normal();
            h[(i, j)] = c64_new(z.re, z.im);
            h[(j, i)] = c64_new(z.re, -z.im);
        }
    }
    let evd = h.self_adjoint_eigen(Side::Lower).expect("GUE evd failed");
    let evs = evd.S().column_vector();
    let u = evd.U();
    let op_norm = evs[0].re.abs().max(evs[dim - 1].re.abs()).max(1e-30);
    let r = base.r;
    let mut qh_v = Mat::<C64>::zeros(dim, r);
    matmul(
        qh_v.as_mut(),
        Accum::Replace,
        u.adjoint(),
        base.v0.as_ref(),
        c64_new(1.0, 0.0),
        Par::Seq,
    );
    for row in 0..dim {
        let theta = sigma * (evs[row].re / op_norm);
        let (sn, cs) = theta.sin_cos();
        let phase = c64_new(cs, sn);
        for col in 0..r {
            qh_v[(row, col)] = qh_v[(row, col)] * phase;
        }
    }
    let mut v_new = Mat::<C64>::zeros(dim, r);
    matmul(
        v_new.as_mut(),
        Accum::Replace,
        u,
        qh_v.as_ref(),
        c64_new(1.0, 0.0),
        Par::Seq,
    );
    SupportState::from_support(base.da, base.db, v_new, base.lambdas.clone())
        .expect("perturbed state invalid")
}

/// Projective ray distance d(P_a, P_b) = sqrt(1 - |<a, b>|^2) for unit vectors a, b in C^r.
#[inline]
fn ray_distance(a: &[C64], b: &[C64]) -> f64 {
    let mut re = 0.0;
    let mut im = 0.0;
    for (x, y) in a.iter().zip(b.iter()) {
        re += x.re * y.re + x.im * y.im;
        im += x.re * y.im - x.im * y.re;
    }
    let ov2 = (re * re + im * im).min(1.0);
    (1.0 - ov2).max(0.0).sqrt()
}

/// Evaluate exact Riemannian gradient of g_W(c) = S(sigma_A(V0 c)) - c^H W c on CP^{r-1}
/// (horizontal tangent space {u in C^r : <c, u>_C = 0}, factor 2 for real directional derivative).
fn ray_riem_grad(
    state: &SupportState,
    w: &Mat<C64>,
    c: &[C64],
    ws: &mut AtomWorkspace64,
    v_buf: &mut [C64],
    g_amb: &mut [C64],
    grad_out: &mut [C64],
) -> f64 {
    let dim = state.da * state.db;
    let r = state.r;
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
    let (p_s, p) = ws.eval_atom(v_buf, g_amb, true);
    let ent = if p > 1e-30 { p_s / p } else { 0.0 };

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
    let mut y_w = 0.0;
    for i in 0..r {
        y_w -= c[i].re * grad_out[i].re + c[i].im * grad_out[i].im;
    }
    {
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
    let mut dot_re = 0.0;
    let mut dot_im = 0.0;
    for i in 0..r {
        dot_re += c[i].re * grad_out[i].re + c[i].im * grad_out[i].im;
        dot_im += c[i].re * grad_out[i].im - c[i].im * grad_out[i].re;
    }
    for i in 0..r {
        let p_re = dot_re * c[i].re - dot_im * c[i].im;
        let p_im = dot_re * c[i].im + dot_im * c[i].re;
        grad_out[i] = c64_new(2.0 * (grad_out[i].re - p_re), 2.0 * (grad_out[i].im - p_im));
    }
    ent - y_w
}

/// Build real orthonormal horizontal tangent basis {u_0, i u_0, ..., u_{r-2}, i u_{r-2}} for c^perp.
fn build_tangent_basis(c: &[C64]) -> Vec<Vec<C64>> {
    let r = c.len();
    let mut c_orth: Vec<Vec<C64>> = Vec::with_capacity(r.saturating_sub(1));
    for e_idx in 0..r {
        if c_orth.len() == r - 1 {
            break;
        }
        let mut v = vec![c64_new(0.0, 0.0); r];
        v[e_idx] = c64_new(1.0, 0.0);
        let mut d_re = 0.0;
        let mut d_im = 0.0;
        for i in 0..r {
            d_re += c[i].re * v[i].re + c[i].im * v[i].im;
            d_im += c[i].re * v[i].im - c[i].im * v[i].re;
        }
        for i in 0..r {
            v[i].re -= d_re * c[i].re - d_im * c[i].im;
            v[i].im -= d_re * c[i].im + d_im * c[i].re;
        }
        for prev in &c_orth {
            let mut p_re = 0.0;
            let mut p_im = 0.0;
            for i in 0..r {
                p_re += prev[i].re * v[i].re + prev[i].im * v[i].im;
                p_im += prev[i].re * v[i].im - prev[i].im * v[i].re;
            }
            for i in 0..r {
                v[i].re -= p_re * prev[i].re - p_im * prev[i].im;
                v[i].im -= p_re * prev[i].im + p_im * prev[i].re;
            }
        }
        let n2: f64 = v.iter().map(|z| z.norm_sqr()).sum();
        if n2 > 1e-8 {
            let inv = 1.0 / n2.sqrt();
            for z in &mut v {
                z.re *= inv;
                z.im *= inv;
            }
            c_orth.push(v);
        }
    }
    let mut basis = Vec::with_capacity(2 * c_orth.len());
    for u in &c_orth {
        basis.push(u.clone());
        basis.push(u.iter().map(|z| c64_new(-z.im, z.re)).collect());
    }
    basis
}

/// Compute the full 2(r-1) x 2(r-1) tangent Hessian D^2 g_W(c) on T_{[c]} CP^{r-1}
/// by central differences of the analytic horizontal Riemannian gradient (h = 1e-6),
/// returning (basis, hessian, least_eigenvalue).
fn atom_tangent_hessian(
    state: &SupportState,
    w: &Mat<C64>,
    c: &[C64],
) -> (Vec<Vec<C64>>, Mat<f64>, f64) {
    let r = state.r;
    if r <= 1 {
        return (Vec::new(), Mat::zeros(0, 0), 0.0);
    }
    let basis = build_tangent_basis(c);
    let n_tan = basis.len();

    let dim = state.da * state.db;
    let mut ws = AtomWorkspace64::new(state.da, state.db);
    let mut v_buf = vec![c64_new(0.0, 0.0); dim];
    let mut g_amb = vec![c64_new(0.0, 0.0); dim];
    let mut gp = vec![c64_new(0.0, 0.0); r];
    let mut gm = vec![c64_new(0.0, 0.0); r];
    let mut cp = vec![c64_new(0.0, 0.0); r];
    let mut cm = vec![c64_new(0.0, 0.0); r];

    let h = 1e-6f64;
    let ch = h.cos();
    let sh = h.sin();
    let inv_2h = 0.5 / h;

    let mut hess = Mat::<f64>::zeros(n_tan, n_tan);
    for b in 0..n_tan {
        let vb = &basis[b];
        for i in 0..r {
            cp[i] = c64_new(ch * c[i].re + sh * vb[i].re, ch * c[i].im + sh * vb[i].im);
            cm[i] = c64_new(ch * c[i].re - sh * vb[i].re, ch * c[i].im - sh * vb[i].im);
        }
        ray_riem_grad(state, w, &cp, &mut ws, &mut v_buf, &mut g_amb, &mut gp);
        ray_riem_grad(state, w, &cm, &mut ws, &mut v_buf, &mut g_amb, &mut gm);
        for a in 0..n_tan {
            let va = &basis[a];
            let mut acc = 0.0;
            for i in 0..r {
                let d_re = (gp[i].re - gm[i].re) * inv_2h;
                let d_im = (gp[i].im - gm[i].im) * inv_2h;
                acc += va[i].re * d_re + va[i].im * d_im;
            }
            hess[(a, b)] = acc;
        }
    }
    for a in 0..n_tan {
        for b in (a + 1)..n_tan {
            let avg = 0.5 * (hess[(a, b)] + hess[(b, a)]);
            hess[(a, b)] = avg;
            hess[(b, a)] = avg;
        }
    }
    let min_ev = hess
        .self_adjoint_eigen(Side::Lower)
        .ok()
        .map(|e| e.S().column_vector()[0])
        .unwrap_or(f64::NAN);
    (basis, hess, min_ev)
}

/// Convert an r x r Hermitian matrix M into its r^2 real coordinates in the standard
/// orthonormal Hilbert-Schmidt basis of Herm(r):
///   diagonal: E_{ii} = |i><i|
///   off-diag (a < b): (|a><b| + |b><a|)/sqrt(2),  i(|a><b| - |b><a|)/sqrt(2).
fn herm_to_hs_coords(m: &[C64], r: usize, out: &mut [f64]) {
    let s2 = std::f64::consts::SQRT_2;
    let mut idx = 0;
    for a in 0..r {
        out[idx] = m[a * r + a].re;
        idx += 1;
    }
    for a in 0..r {
        for b in (a + 1)..r {
            let v = m[a * r + b];
            // tr(E_re * M) = sqrt(2) Re(M[a,b]); tr(E_im * M) = -sqrt(2) Im(M[a,b])
            // Wait: for E_im = i(|a><b| - |b><a|)/sqrt(2), tr(E_im M) = i(M[b,a] - M[a,b])/sqrt(2) = sqrt(2) Im(M[a,b])
            out[idx] = s2 * v.re;
            idx += 1;
            out[idx] = s2 * v.im;
            idx += 1;
        }
    }
}

/// Compute the least singular value of the square contact Newton Jacobian (nodes/al-simplex.md Statement 3)
/// J = [H, -B^T; B, 0] of size Q x Q, where Q = m*(2*(r-1) + 1) + r^2.
/// Because multiplying the bottom r^2 rows by -1 is orthogonal, J has identical singular values
/// to the real symmetric matrix J_sym = [H, -B^T; -B, 0], so sigma_min(J) = min_k |lambda_k(J_sym)|!
fn contact_newton_sigma_min(
    r: usize,
    contacts: &[(f64, Vec<C64>, Vec<Vec<C64>>, Mat<f64>)],
) -> (Option<f64>, usize) {
    let m = contacts.len();
    let n_tan = 2 * r.saturating_sub(1);
    let n_primal = m * (n_tan + 1);
    let n_dual = r * r;
    let q_dim = n_primal + n_dual;
    if m == 0 || r <= 1 || q_dim > 450 {
        return (None, q_dim);
    }

    let mut j_sym = Mat::<f64>::zeros(q_dim, q_dim);
    let mut mat_buf = vec![c64_new(0.0, 0.0); r * r];
    let mut hs_buf = vec![0.0f64; n_dual];

    for (ci, (p_i, c_i, basis_i, hess_i)) in contacts.iter().enumerate() {
        let base_u = ci * n_tan;
        let col_v = m * n_tan + ci;

        // Top-left block H: diag(p_i D^2 g_W(c_i), 0_weights)
        for a in 0..n_tan {
            for b in 0..n_tan {
                j_sym[(base_u + a, base_u + b)] = (*p_i) * hess_i[(a, b)];
            }
        }

        // B block for tangent coordinates u_{i, a}: p_i * dP_i(e_a) = p_i * (|e_a><c_i| + |c_i><e_a|)
        for a in 0..n_tan {
            let ea = &basis_i[a];
            for row in 0..r {
                for col in 0..r {
                    let v1 = ea[row] * c_i[col].conj();
                    let v2 = c_i[row] * ea[col].conj();
                    mat_buf[row * r + col] = c64_new(
                        (*p_i) * (v1.re + v2.re),
                        (*p_i) * (v1.im + v2.im),
                    );
                }
            }
            herm_to_hs_coords(&mat_buf, r, &mut hs_buf);
            for k in 0..n_dual {
                let val = -hs_buf[k];
                j_sym[(base_u + a, n_primal + k)] = val;
                j_sym[(n_primal + k, base_u + a)] = val;
            }
        }

        // B block for weight coordinate v_i: P_i = |c_i><c_i|
        for row in 0..r {
            for col in 0..r {
                mat_buf[row * r + col] = c_i[row] * c_i[col].conj();
            }
        }
        herm_to_hs_coords(&mat_buf, r, &mut hs_buf);
        for k in 0..n_dual {
            let val = -hs_buf[k];
            j_sym[(col_v, n_primal + k)] = val;
            j_sym[(n_primal + k, col_v)] = val;
        }
    }

    let sigma_min = j_sym
        .self_adjoint_eigen(Side::Lower)
        .ok()
        .map(|evd| {
            let s = evd.S().column_vector();
            let mut mval = f64::INFINITY;
            for i in 0..q_dim {
                mval = mval.min(s[i].abs());
            }
            mval
        });
    (sigma_min, q_dim)
}

/// Minimum Schmidt coefficient of normalized vector a (length da*db).
fn min_schmidt_coeff(a: &[C64], da: usize, db: usize) -> f64 {
    let mut mat = Mat::<C64>::zeros(da, db);
    let mut n2 = 0.0;
    for i in 0..da {
        for j in 0..db {
            let v = a[i * db + j];
            n2 += v.norm_sqr();
            mat[(i, j)] = v;
        }
    }
    let inv_n = 1.0 / n2.sqrt().max(1e-30);
    for i in 0..da {
        for j in 0..db {
            mat[(i, j)].re *= inv_n;
            mat[(i, j)].im *= inv_n;
        }
    }
    if let Ok(svd) = mat.thin_svd() {
        let s = svd.S().column_vector();
        let k = s.nrows();
        s[k - 1].re.max(0.0)
    } else {
        0.0
    }
}

struct PricingClusterStats {
    search_gap: f64,
    distinct_min: usize,
    non_contact_min: usize,
    far_margin: Option<f64>,
    tie_margin: Option<f64>,
    best_g: f64,
    second_g: Option<f64>,
    cheapest_far_g: Option<f64>,
}

/// Run multi-start sphere R-LBFGS pricing, cluster converged local minima by projective ray distance,
/// and separate active contacts from non-contact local minima (distance >= 0.05 from all merged contacts).
fn cluster_pricing_minima(
    state: &SupportState,
    w: &Mat<C64>,
    contacts: &[Vec<C64>],
    num_starts: usize,
    seed: u64,
) -> PricingClusterStats {
    let r = state.r;
    let dim = state.da * state.db;
    let mut rng = Rng::from_seed(seed);
    let mut starts = Vec::with_capacity(num_starts);
    for _ in 0..num_starts {
        let mut c = Vec::with_capacity(r);
        let mut n2 = 0.0;
        for _ in 0..r {
            let z = rng.complex_normal();
            n2 += z.re * z.re + z.im * z.im;
            c.push(c64_new(z.re, z.im));
        }
        let inv = 1.0 / n2.sqrt();
        for z in &mut c {
            z.re *= inv;
            z.im *= inv;
        }
        starts.push(c);
    }

    let mut minima: Vec<(f64, Vec<C64>)> = Vec::with_capacity(num_starts);
    let mut ws = AtomWorkspace64::new(state.da, state.db);
    let mut v_buf = vec![c64_new(0.0, 0.0); dim];
    let mut g_amb = vec![c64_new(0.0, 0.0); dim];
    let mut grad = vec![c64_new(0.0, 0.0); r];
    let mut grad_new = vec![c64_new(0.0, 0.0); r];
    let mut c_trial = vec![c64_new(0.0, 0.0); r];
    let mut dir = vec![c64_new(0.0, 0.0); r];

    for mut c in starts {
        let mut f_val = ray_riem_grad(state, w, &c, &mut ws, &mut v_buf, &mut g_amb, &mut grad);
        let mut s_hist: Vec<Vec<C64>> = Vec::with_capacity(8);
        let mut y_hist: Vec<Vec<C64>> = Vec::with_capacity(8);
        let mut rho_hist: Vec<f64> = Vec::with_capacity(8);
        let mut gamma = 0.5f64;

        for _it in 0..120 {
            let g_n2: f64 = grad.iter().map(|z| z.norm_sqr()).sum();
            if g_n2.sqrt() < 1e-8 {
                break;
            }
            dir.copy_from_slice(&grad);
            let k = s_hist.len();
            let mut alphas = [0.0f64; 8];
            for idx in (0..k).rev() {
                let a = rho_hist[idx]
                    * s_hist[idx]
                        .iter()
                        .zip(dir.iter())
                        .map(|(x, y)| x.re * y.re + x.im * y.im)
                        .sum::<f64>();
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
                let b = rho_hist[idx]
                    * y_hist[idx]
                        .iter()
                        .zip(dir.iter())
                        .map(|(x, y)| x.re * y.re + x.im * y.im)
                        .sum::<f64>();
                let d = alphas[idx] - b;
                for i in 0..r {
                    dir[i].re += d * s_hist[idx][i].re;
                    dir[i].im += d * s_hist[idx][i].im;
                }
            }
            let mut d_re = 0.0;
            let mut d_im = 0.0;
            for i in 0..r {
                dir[i] = c64_new(-dir[i].re, -dir[i].im);
                d_re += c[i].re * dir[i].re + c[i].im * dir[i].im;
                d_im += c[i].re * dir[i].im - c[i].im * dir[i].re;
            }
            for i in 0..r {
                dir[i].re -= d_re * c[i].re - d_im * c[i].im;
                dir[i].im -= d_re * c[i].im + d_im * c[i].re;
            }
            let mut slope: f64 = grad
                .iter()
                .zip(dir.iter())
                .map(|(x, y)| x.re * y.re + x.im * y.im)
                .sum();
            if slope >= 0.0 {
                s_hist.clear();
                y_hist.clear();
                rho_hist.clear();
                for i in 0..r {
                    dir[i] = c64_new(-grad[i].re, -grad[i].im);
                }
                slope = -g_n2;
            }
            let mut step = 1.0f64;
            let mut accepted = false;
            let mut f_new = f_val;
            for _ls in 0..14 {
                let mut n2 = 0.0;
                for i in 0..r {
                    let v = c64_new(c[i].re + step * dir[i].re, c[i].im + step * dir[i].im);
                    n2 += v.norm_sqr();
                    c_trial[i] = v;
                }
                let inv = 1.0 / n2.sqrt();
                for i in 0..r {
                    c_trial[i].re *= inv;
                    c_trial[i].im *= inv;
                }
                f_new = ray_riem_grad(state, w, &c_trial, &mut ws, &mut v_buf, &mut g_amb, &mut grad_new);
                if f_new <= f_val + 1e-4 * step * slope {
                    accepted = true;
                    break;
                }
                step *= 0.35;
            }
            if !accepted {
                break;
            }
            let s_v: Vec<C64> = (0..r).map(|i| c_trial[i] - c[i]).collect();
            let y_v: Vec<C64> = (0..r).map(|i| grad_new[i] - grad[i]).collect();
            let sy: f64 = s_v.iter().zip(y_v.iter()).map(|(a, b)| a.re * b.re + a.im * b.im).sum();
            let yy: f64 = y_v.iter().map(|z| z.norm_sqr()).sum();
            let ss: f64 = s_v.iter().map(|z| z.norm_sqr()).sum();
            if sy > 1e-14 * (ss * yy).sqrt() {
                if s_hist.len() == 8 {
                    s_hist.remove(0);
                    y_hist.remove(0);
                    rho_hist.remove(0);
                }
                s_hist.push(s_v);
                y_hist.push(y_v);
                rho_hist.push(1.0 / sy);
                gamma = (sy / yy).clamp(1e-6, 1e4);
            }
            let drop = (f_val - f_new).abs();
            std::mem::swap(&mut c, &mut c_trial);
            std::mem::swap(&mut grad, &mut grad_new);
            f_val = f_new;
            if drop < 1e-13 {
                break;
            }
        }
        minima.push((f_val, c));
    }

    minima.sort_by(|a, b| a.0.total_cmp(&b.0));
    let mut clusters: Vec<(f64, Vec<C64>)> = Vec::new();
    for (g, c) in minima {
        let mut merged = false;
        for (_cg, cc) in &clusters {
            if ray_distance(cc, &c) < 2e-3 {
                merged = true;
                break;
            }
        }
        if !merged {
            clusters.push((g, c));
        }
    }

    let best_g = clusters[0].0;
    let second_g = clusters.get(1).map(|x| x.0);
    let tie_margin = second_g.map(|g2| g2 - best_g);
    let search_gap = (-best_g).max(0.0);

    // Filter clusters outside projective radius 0.05 of EVERY merged active contact
    let far_clusters: Vec<f64> = clusters
        .iter()
        .filter(|(_, c)| contacts.iter().all(|cc| ray_distance(cc, c) >= 0.05))
        .map(|(g, _)| *g)
        .collect();
    let cheapest_far_g = far_clusters.first().copied();
    let far_margin = cheapest_far_g.map(|gf| gf - best_g);

    PricingClusterStats {
        search_gap,
        distinct_min: clusters.len(),
        non_contact_min: far_clusters.len(),
        far_margin,
        tie_margin,
        best_g,
        second_g,
        cheapest_far_g,
    }
}

/// Merge duplicate ensemble columns within projective ray distance < 1e-3, summing their weights.
fn merge_duplicate_contacts(
    state: &SupportState,
    x: &Mat<C64>,
    a_mat: &Mat<C64>,
) -> (usize, Vec<(f64, Vec<C64>, Vec<C64>)>) {
    let r = state.r;
    let dim = state.da * state.db;
    let m = x.ncols();

    let mut raw_atoms: Vec<(f64, Vec<C64>, Vec<C64>)> = Vec::new();
    for j in 0..m {
        let col = a_mat.col_as_slice(j);
        let p: f64 = col.iter().map(|z| z.norm_sqr()).sum();
        if p > 1e-8 {
            let inv_sp = 1.0 / p.sqrt();
            let c_vec: Vec<C64> = (0..r)
                .map(|i| {
                    let xij = x[(i, j)];
                    let scale = state.d_sqrt[i] * inv_sp;
                    c64_new(xij.re * scale, xij.im * scale)
                })
                .collect();
            let a_unit: Vec<C64> = col
                .iter()
                .map(|v| c64_new(v.re * inv_sp, v.im * inv_sp))
                .collect();
            raw_atoms.push((p, c_vec, a_unit));
        }
    }
    let raw_count = raw_atoms.len();
    // Sort descending by weight so dominant representative anchors each cluster
    raw_atoms.sort_by(|a, b| b.0.total_cmp(&a.0));

    let mut merged: Vec<(f64, Vec<C64>, Vec<C64>)> = Vec::new();
    for (p, c_vec, a_unit) in raw_atoms {
        let mut found = false;
        for (mp, mc, _ma) in &mut merged {
            if ray_distance(mc, &c_vec) < 1e-3 {
                *mp += p;
                found = true;
                break;
            }
        }
        if !found {
            merged.push((p, c_vec, a_unit));
        }
    }
    // Re-filter to merged weight > 1e-6 (discard tiny numerical ghosts)
    merged.retain(|(p, _, _)| *p > 1e-6);
    let _ = dim;
    (raw_count, merged)
}

/// Run a full smoothed batch for one base state across a list of noise levels `sigmas`.
/// Parallelizes samples across rayon threads.
pub fn run_smoothed_experiment(
    base: &SupportState,
    sigmas: &[f64],
    samples_per_sigma: usize,
    pricing_starts: usize,
    max_iters: usize,
    base_seed: u64,
) -> Vec<SmoothedSample> {
    let mut jobs = Vec::new();
    for (si, &sigma) in sigmas.iter().enumerate() {
        let n = if sigma == 0.0 {
            samples_per_sigma.min(5).max(1)
        } else {
            samples_per_sigma
        };
        for k in 0..n {
            let seed = base_seed
                .wrapping_add((si as u64).wrapping_mul(0x1000_0000_0001))
                .wrapping_add((k as u64).wrapping_mul(0x9e3779b97f4a7c15));
            jobs.push((sigma, k, seed));
        }
    }

    jobs.into_par_iter()
        .map(|(sigma, sample_idx, seed)| {
            let state = perturb_state_unitary(base, sigma, seed);
            let r = state.r;
            let dim = state.da * state.db;
            let m = if r <= 8 { (r * r).min(32).max(2 * r) } else { 2 * r };

            let t0 = Instant::now();
            let mut prof = ProfileStats::default();
            let cfg = StiefelConfig {
                max_iters,
                grad_tol: 1e-8,
                rel_f_tol: 1e-13,
                lbfgs_history: 16,
                use_c32_warmstart: false,
                c32_max_iters: 0,
                target_stop: None,
                par: Par::Seq,
            };
            let x0 = random_isometry(r, m, seed ^ 0x5555_aaaa, Par::Seq);
            let mut res = optimize_stiefel(&state, x0, &cfg, &mut prof, t0);

            // Up to 2 pricing insertions so larger-rank centres (e.g. r = 8) reach a tight stationary ensemble
            for pr_round in 0..2 {
                let pcfg = PricingConfig {
                    num_starts: 8,
                    hartree_iters: 8,
                    sphere_lbfgs_iters: 25,
                    lanczos_steps: 16,
                    seed: seed.wrapping_add(0x7777 + pr_round * 997),
                };
                let pr = search_pricing(&state, &res.w_witness, &pcfg, &mut prof);
                if pr.min_reduced_cost >= -1e-5 || res.x.ncols() >= r * r {
                    break;
                }
                if let Some((x_ins, _)) =
                    insert_priced_column(&state, &res.x, res.upper, &pr.best_c, Par::Seq, &mut prof)
                {
                    let mut pol_cfg = cfg.clone();
                    pol_cfg.max_iters = (max_iters / 2).max(120);
                    let next = optimize_stiefel(&state, x_ins, &pol_cfg, &mut prof, t0);
                    if next.upper <= res.upper + 1e-12 {
                        let prev_it = res.iters;
                        res = next;
                        res.iters += prev_it;
                    } else {
                        break;
                    }
                } else {
                    break;
                }
            }
            let solve_time = t0.elapsed().as_secs_f64();

            let m_final = res.x.ncols();
            let mut a_mat = Mat::<C64>::zeros(dim, m_final);
            matmul(
                a_mat.as_mut(),
                Accum::Replace,
                state.t_mat.as_ref(),
                res.x.as_ref(),
                c64_new(1.0, 0.0),
                Par::Seq,
            );

            let (raw_active_atoms, merged_atoms) = merge_duplicate_contacts(&state, &res.x, &a_mat);

            let mut weights = Vec::with_capacity(merged_atoms.len());
            let mut curvatures = Vec::with_capacity(merged_atoms.len());
            let mut schmidts = Vec::with_capacity(merged_atoms.len());
            let mut contact_rays = Vec::with_capacity(merged_atoms.len());
            let mut newton_contacts = Vec::with_capacity(merged_atoms.len());

            for (p, c_vec, a_unit) in merged_atoms {
                weights.push(p);
                schmidts.push(min_schmidt_coeff(&a_unit, state.da, state.db));
                let (basis, hess, min_curv) = atom_tangent_hessian(&state, &res.w_witness, &c_vec);
                curvatures.push(min_curv);
                contact_rays.push(c_vec.clone());
                newton_contacts.push((p, c_vec, basis, hess));
            }
            weights.sort_by(|a, b| a.total_cmp(b));
            curvatures.sort_by(|a, b| a.total_cmp(b));
            schmidts.sort_by(|a, b| a.total_cmp(b));

            let least_weight = weights.first().copied().unwrap_or(0.0);
            let least_curvature = curvatures.first().copied().unwrap_or(f64::NAN);
            let median_curvature = if curvatures.is_empty() {
                f64::NAN
            } else {
                curvatures[curvatures.len() / 2]
            };
            let least_schmidt = schmidts.first().copied().unwrap_or(0.0);

            // Square contact Newton Jacobian singular value (nodes/al-simplex.md Statement 3)
            let (newton_sigma_min, newton_dim) = contact_newton_sigma_min(r, &newton_contacts);

            // Multi-start pricing local minima & far margin to non-contact minima
            let pstats = cluster_pricing_minima(
                &state,
                &res.w_witness,
                &contact_rays,
                pricing_starts,
                seed ^ 0xbeef_cafe,
            );

            // Fast proved lower bounds (includes partial_transpose, realignment, aligned twirls, purity)
            let lcfg = LowerConfig {
                allow_twirling: true,
                enable_pt_realign: true,
                enable_ppt_log: dim <= 100, // fast for d <= 10
                enable_purity: r <= 12,
                enable_chart_cover: false,
                ..Default::default()
            };
            let lbs = compute_proved_lower_bounds(&state, Some(&res.w_witness), res.upper, &lcfg, &mut prof);

            SmoothedSample {
                sigma,
                sample_idx,
                seed,
                time_s: solve_time,
                iterations: res.iters,
                upper: res.upper,
                lower_proved: lbs.best_proved.value,
                lower_method: lbs.best_proved.method,
                proved_gap: (res.upper - lbs.best_proved.value).max(0.0),
                grad_norm: res.grad_norm,
                raw_active_atoms,
                active_atoms: weights.len(),
                least_weight,
                least_curvature,
                median_curvature,
                least_schmidt,
                newton_sigma_min,
                newton_dim,
                search_gap: pstats.search_gap,
                distinct_local_minima: pstats.distinct_min,
                non_contact_minima: pstats.non_contact_min,
                far_margin: pstats.far_margin,
                tie_margin: pstats.tie_margin,
                best_local_min_g: pstats.best_g,
                second_local_min_g: pstats.second_g,
                cheapest_far_min_g: pstats.cheapest_far_g,
            }
        })
        .collect()
}

/// Unused PricingConfig re-export marker check
pub fn _check_pricing_cfg(_: &PricingConfig) {}
