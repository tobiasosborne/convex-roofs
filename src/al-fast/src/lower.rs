//! Proved global lower bounds on E_F(rho) (Statements 5, 14, 15, 16 of nodes/al-simplex.md
//! and Statements 2, 3, 13 of nodes/al-lower.md).
//!
//! Every bound returned by this module follows from an inequality valid for EVERY pure state
//! in the support V of rho, with conservative outward numerical margins in float64 arithmetic.
//! It NEVER uses heuristic search results as proved bounds.

use crate::atom::{entropy_from_eigs, pure_entropy_c64, AtomWorkspace64};
use crate::rng::Rng;
use crate::state::{c64_new, SupportState, C64};
use crate::stiefel::ProfileStats;
use faer::linalg::cholesky::llt::factor::{
    cholesky_in_place, cholesky_in_place_scratch, LltParams, LltRegularization,
};
use faer::linalg::matmul::matmul;
use faer::prelude::default;
use faer::{Accum, Mat, Par, Side};
use rayon::prelude::*;
use serde::Serialize;
use std::cmp::Ordering;
use std::collections::BinaryHeap;
use std::time::Instant;

const INV_LN2: f64 = std::f64::consts::LOG2_E;
const UNIT_F64: f64 = 1.1102230246251565e-16; // 2^-53

#[derive(Clone, Debug, Serialize)]
pub struct ProvedBound {
    pub value: f64,
    pub method: String,
    pub statement: String,
    pub uses_twirling: bool,
    pub details: String,
}

#[derive(Clone, Debug, Serialize)]
pub struct LowerBoundSummary {
    /// Best proved bound overall (including aligned/twirling inequalities if enabled).
    pub best_proved: ProvedBound,
    /// Best proved bound without symmetry/twirling inequalities.
    pub best_proved_non_twirl: ProvedBound,
    /// All individual proved bounds evaluated.
    pub all_proved: Vec<ProvedBound>,
}

/// Optional proved finite-template upper bound for near-symmetric full-rank states
/// (nodes/al-lower.md, Statement 13: quadratic-phase 2-design transported to G).
#[derive(Clone, Debug, Serialize)]
pub struct TemplateUpperBound {
    pub value: f64,
    pub family: String,
    pub parameter: f64,
    pub ideal_value: f64,
    pub root_distance_upper: f64,
    pub statement: String,
}

#[derive(Clone, Debug)]
pub struct LowerConfig {
    pub enable_conditional: bool,
    pub enable_fidelity: bool,
    pub enable_bell_tangent: bool,
    pub enable_pt_realign: bool,
    pub enable_ppt_log: bool,
    pub allow_twirling: bool,
    pub enable_purity: bool,
    pub enable_chart_cover: bool,
    pub chart_max_boxes: usize,
    pub chart_time_limit_s: f64,
    pub target_gap: f64,
}

impl Default for LowerConfig {
    fn default() -> Self {
        Self {
            enable_conditional: true,
            enable_fidelity: true,
            enable_bell_tangent: true,
            enable_pt_realign: true,
            enable_ppt_log: true,
            allow_twirling: true,
            enable_purity: true,
            enable_chart_cover: true,
            chart_max_boxes: 150_000,
            chart_time_limit_s: 1.5,
            target_gap: 1e-4,
        }
    }
}

impl LowerConfig {
    /// Enable ONLY the adaptive CP^{r-1} chart cover (plus trivial S >= 0), for isolated testing.
    pub fn only_chart(target_gap: f64) -> Self {
        Self {
            enable_conditional: false,
            enable_fidelity: false,
            enable_bell_tangent: false,
            enable_pt_realign: false,
            enable_ppt_log: false,
            allow_twirling: false,
            enable_purity: false,
            enable_chart_cover: true,
            chart_max_boxes: 200_000,
            chart_time_limit_s: 3.0,
            target_gap,
        }
    }
}

/// Binary entropy h2(p) in bits.
#[inline]
pub fn h2(p: f64) -> f64 {
    if p <= 0.0 || p >= 1.0 {
        0.0
    } else {
        -(p * p.ln() + (1.0 - p) * (1.0 - p).ln()) * INV_LN2
    }
}

/// Wootters / convex concurrence entropy F(c) = h2((1 - sqrt(1 - c^2))/2).
#[inline]
pub fn wootters_f(c: f64) -> f64 {
    let c = c.clamp(0.0, 1.0);
    if c <= 0.0 {
        return 0.0;
    }
    if c >= 1.0 {
        return 1.0;
    }
    let p = 0.5 * (1.0 - (1.0 - c * c).max(0.0).sqrt());
    h2(p)
}

/// Exact isotropic entanglement of formation E_F^iso(d, F) (Statement 16, Step p16-s1).
pub fn isotropic_formula(d: usize, f: f64) -> f64 {
    let df = d as f64;
    let f = f.clamp(0.0, 1.0);
    if f <= 1.0 / df {
        return 0.0;
    }
    if d == 2 {
        return wootters_f((2.0 * f - 1.0).max(0.0));
    }
    let t = 4.0 * (df - 1.0) / (df * df);
    if f < t {
        let s = f.sqrt() + ((df - 1.0) * (1.0 - f)).max(0.0).sqrt();
        let gamma = (s * s / df).clamp(0.0, 1.0);
        h2(gamma) + (1.0 - gamma) * (df - 1.0).log2()
    } else {
        df.log2() + (df * (df - 1.0).log2() / (df - 2.0)) * (f - 1.0)
    }
}

/// Exact Werner entanglement of formation E_F^Werner(w) (Statement 16, Step p16-s1).
pub fn werner_formula(w: f64) -> f64 {
    if w >= 0.0 {
        0.0
    } else {
        wootters_f((-w).min(1.0))
    }
}

fn frob_norm_mat(a: &Mat<C64>) -> f64 {
    let mut s = 0.0;
    for j in 0..a.ncols() {
        for i in 0..a.nrows() {
            s += a[(i, j)].norm_sqr();
        }
    }
    s.sqrt()
}

/// Unitarity defect ||U^H U - I||_F with a conservative float64 rounding term.
pub fn unitary_defect(u: &Mat<C64>) -> f64 {
    let m = u.nrows();
    let n = u.ncols();
    let mut gram = Mat::<C64>::zeros(n, n);
    matmul(
        gram.as_mut(),
        Accum::Replace,
        u.adjoint(),
        u.as_ref(),
        c64_new(1.0, 0.0),
        Par::Seq,
    );
    let mut diff2 = 0.0;
    for j in 0..n {
        for i in 0..n {
            let v = gram[(i, j)];
            let d = if i == j {
                c64_new(v.re - 1.0, v.im)
            } else {
                v
            };
            diff2 += d.norm_sqr();
        }
    }
    let un = frob_norm_mat(u);
    diff2.sqrt() + 16.0 * (m as f64) * UNIT_F64 * un * un
}

/// Polar unitary factor U = W V^H from thin SVD A = W S V^H.
fn polar_factor(a: &Mat<C64>) -> Option<Mat<C64>> {
    let svd = a.thin_svd().ok()?;
    let u = svd.U();
    let v = svd.V();
    let mut out = Mat::<C64>::zeros(u.nrows(), v.nrows());
    matmul(
        out.as_mut(),
        Accum::Replace,
        u,
        v.adjoint(),
        c64_new(1.0, 0.0),
        Par::Seq,
    );
    Some(out)
}

/// Frobenius spectral-factorization residual for Hermitian A ~= U diag(vals) U^H.
fn herm_spec_error(a: &Mat<C64>, u: &Mat<C64>, vals: &[f64]) -> f64 {
    let n = a.nrows();
    let mut us = Mat::<C64>::zeros(n, n);
    for j in 0..n {
        let lam = vals[j];
        for i in 0..n {
            let v = u[(i, j)];
            us[(i, j)] = c64_new(v.re * lam, v.im * lam);
        }
    }
    let mut model = Mat::<C64>::zeros(n, n);
    matmul(
        model.as_mut(),
        Accum::Replace,
        us.as_ref(),
        u.adjoint(),
        c64_new(1.0, 0.0),
        Par::Seq,
    );
    let mut diff2 = 0.0;
    for j in 0..n {
        for i in 0..n {
            let d = a[(i, j)] - model[(i, j)];
            diff2 += d.norm_sqr();
        }
    }
    let du = unitary_defect(u);
    let an = frob_norm_mat(a);
    let sn: f64 = vals.iter().map(|x| x * x).sum::<f64>().sqrt();
    diff2.sqrt() + 2.0 * du * (2.0 + du) * sn + 64.0 * (n as f64) * UNIT_F64 * (an + sn + 1.0)
}

/// Frobenius residual for SVD A ~= U diag(s) V^H.
fn svd_spec_error(a: &Mat<C64>, u: &Mat<C64>, s: &[f64], v: &Mat<C64>) -> f64 {
    let m = a.nrows();
    let n = a.ncols();
    let k = s.len();
    let mut us = Mat::<C64>::zeros(m, k);
    for j in 0..k {
        let sv = s[j];
        for i in 0..m {
            let z = u[(i, j)];
            us[(i, j)] = c64_new(z.re * sv, z.im * sv);
        }
    }
    let mut model = Mat::<C64>::zeros(m, n);
    matmul(
        model.as_mut(),
        Accum::Replace,
        us.as_ref(),
        v.adjoint(),
        c64_new(1.0, 0.0),
        Par::Seq,
    );
    let mut diff2 = 0.0;
    for j in 0..n {
        for i in 0..m {
            let d = a[(i, j)] - model[(i, j)];
            diff2 += d.norm_sqr();
        }
    }
    let du = unitary_defect(u);
    let dv = unitary_defect(v);
    let an = frob_norm_mat(a);
    let sn: f64 = s.iter().map(|x| x * x).sum::<f64>().sqrt();
    diff2.sqrt()
        + 2.0 * (du + dv + du * dv) * sn
        + 64.0 * (m.max(n) as f64) * UNIT_F64 * (an + sn + 1.0)
}

/// Build dense Hermitian density matrix rho = T T^H (dim x dim).
fn build_dense_rho(state: &SupportState) -> Mat<C64> {
    let dim = state.da * state.db;
    let mut rho = Mat::<C64>::zeros(dim, dim);
    matmul(
        rho.as_mut(),
        Accum::Replace,
        state.t_mat.as_ref(),
        state.t_mat.adjoint(),
        c64_new(1.0, 0.0),
        Par::Seq,
    );
    for i in 0..dim {
        rho[(i, i)] = c64_new(rho[(i, i)].re, 0.0);
        for j in (i + 1)..dim {
            let avg = c64_new(
                0.5 * (rho[(i, j)].re + rho[(j, i)].re),
                0.5 * (rho[(i, j)].im - rho[(j, i)].im),
            );
            rho[(i, j)] = avg;
            rho[(j, i)] = avg.conj();
        }
    }
    rho
}

/// Partial transpose on subsystem B: (rho^Gamma)_{(i,j),(k,l)} = rho_{(i,l),(k,j)}.
pub fn partial_transpose_mat(rho: &Mat<C64>, da: usize, db: usize) -> Mat<C64> {
    let n = da * db;
    let mut out = Mat::<C64>::zeros(n, n);
    for i in 0..da {
        for j in 0..db {
            let row = i * db + j;
            for k in 0..da {
                for l in 0..db {
                    let col = k * db + l;
                    out[(row, col)] = rho[(i * db + l, k * db + j)];
                }
            }
        }
    }
    out
}

/// Realignment (reshuffling): R(rho)_{(i,k),(j,l)} = rho_{(i,j),(k,l)}.
fn realignment_mat(rho: &Mat<C64>, da: usize, db: usize) -> Mat<C64> {
    let mut out = Mat::<C64>::zeros(da * da, db * db);
    for i in 0..da {
        for j in 0..db {
            let r_in = i * db + j;
            for k in 0..da {
                let r_out = i * da + k;
                for l in 0..db {
                    let c_in = k * db + l;
                    let c_out = j * db + l;
                    out[(r_out, c_out)] = rho[(r_in, c_in)];
                }
            }
        }
    }
    out
}

/// Check an upper bound q_hi >= lambda_max(A) for Hermitian A via float64 Cholesky of (q I - A) > 0.
fn check_lambda_max(a: &Mat<C64>) -> Option<f64> {
    let n = a.nrows();
    if n == 0 {
        return Some(0.0);
    }
    let evd = a.self_adjoint_eigen(Side::Lower).ok()?;
    let s = evd.S().column_vector();
    let lam_max = s[n - 1].re;
    let frob = frob_norm_mat(a);
    let base_eps = 1e-11 * (1.0 + frob);
    let req = cholesky_in_place_scratch::<C64>(n, Par::Seq, default());
    let mut mem = faer::dyn_stack::MemBuffer::new(req);
    let mut test = Mat::<C64>::zeros(n, n);
    let mut margin = base_eps;
    for _ in 0..8 {
        let q = lam_max + margin;
        for j in 0..n {
            for i in j..n {
                let v = a[(i, j)];
                if i == j {
                    test[(i, i)] = c64_new(q - v.re, 0.0);
                } else {
                    test[(i, j)] = c64_new(-v.re, -v.im);
                }
            }
        }
        let stack = faer::dyn_stack::MemStack::new(&mut mem);
        if cholesky_in_place(
            test.as_mut(),
            LltRegularization::default(),
            Par::Seq,
            stack,
            default::<faer::Spec<LltParams, C64>>(),
        )
        .is_ok()
        {
            return Some(q);
        }
        margin *= 10.0;
    }
    None
}

/// Evaluate all proved global lower bounds for `state` (and optional candidate witness `w` with `tr(W rho) = upper`).
pub fn compute_proved_lower_bounds(
    state: &SupportState,
    w_opt: Option<&Mat<C64>>,
    upper: f64,
    cfg: &LowerConfig,
    prof: &mut ProfileStats,
) -> LowerBoundSummary {
    let t0 = Instant::now();
    let mut all = Vec::new();
    let da = state.da;
    let db = state.db;
    let s = da.min(db);
    let r = state.r;
    let dim = da * db;

    // 1. Nonnegativity: S >= 0 (Statement 14 / Part two step 3)
    all.push(ProvedBound {
        value: 0.0,
        method: "nonnegative".into(),
        statement: "nodes/al-simplex.md Statement 14 (Part two, step 3: S >= 0)".into(),
        uses_twirling: false,
        details: "trivial S(sigma_A) >= 0".into(),
    });

    // 2. Pure state: rank r == 1 returns immediately with method = "pure"
    if r == 1 {
        let v: Vec<C64> = (0..dim).map(|i| state.v0[(i, 0)]).collect();
        let ent = pure_entropy_c64(&v, da, db);
        let margin = 1e-12 * (s as f64).sqrt() * (s as f64 + 2.0).log2();
        let pb = ProvedBound {
            value: (ent - margin).max(0.0),
            method: "pure".into(),
            statement: "nodes/al-simplex.md Part one step 1 (rank-1 exact ray cost)".into(),
            uses_twirling: false,
            details: format!("S(v_1) = {ent:.12}, margin = {margin:.2e}"),
        };
        all.push(pb.clone());
        prof.lower_bounds_s += t0.elapsed().as_secs_f64();
        return LowerBoundSummary {
            best_proved: pb.clone(),
            best_proved_non_twirl: pb,
            all_proved: all,
        };
    }

    // 3. Conditional-entropy tangents: S(rho_A) - S(rho) and S(rho_B) - S(rho)
    //    (nodes/al-simplex.md Statement 15, Step p15-s3 & nodes/al-lower.md Statement 1)
    if cfg.enable_conditional && (dim * s).saturating_mul(r) <= 400_000_000 {
        let s_rho = entropy_from_eigs(&state.lambdas, 1.0);
        let (rho_a, rho_b) = state.marginals();
        let margin_c = 1e-11 * ((da.max(db) + r) as f64).sqrt() * (s as f64 + 2.0).log2();
        if let Ok(evd_a) = rho_a.self_adjoint_eigen(Side::Lower) {
            let ea: Vec<f64> = (0..da)
                .map(|i| evd_a.S().column_vector()[i].re.max(0.0))
                .collect();
            let tr_a: f64 = ea.iter().sum();
            let s_a = entropy_from_eigs(&ea, tr_a);
            let lb = (s_a - s_rho - margin_c).max(0.0);
            all.push(ProvedBound {
                value: lb,
                method: "conditional_A".into(),
                statement: "nodes/al-simplex.md Statement 15, Step p15-s3 (S(rho_A) - S(rho))".into(),
                uses_twirling: false,
                details: format!("S(rho_A)={s_a:.9}, S(rho)={s_rho:.9}, margin={margin_c:.2e}"),
            });
        }
        if let Ok(evd_b) = rho_b.self_adjoint_eigen(Side::Lower) {
            let eb: Vec<f64> = (0..db)
                .map(|i| evd_b.S().column_vector()[i].re.max(0.0))
                .collect();
            let tr_b: f64 = eb.iter().sum();
            let s_b = entropy_from_eigs(&eb, tr_b);
            let lb = (s_b - s_rho - margin_c).max(0.0);
            all.push(ProvedBound {
                value: lb,
                method: "conditional_B".into(),
                statement: "nodes/al-simplex.md Statement 15, Step p15-s3 (S(rho_B) - S(rho))".into(),
                uses_twirling: false,
                details: format!("S(rho_B)={s_b:.9}, S(rho)={s_rho:.9}, margin={margin_c:.2e}"),
            });
        }
    }

    // 4. Singlet overlap F_Phi (standard Phi_s, plus optimal SU(2) Phi_U for 2x2)
    let fid_std = compute_standard_fidelity(state);
    let fid_lo = (fid_std - 1e-12 * (r as f64).sqrt().max(1.0)).max(0.0);

    // 4a. High-fidelity bound: S >= log2(s) - 4 s (1 - F_Phi) (Statement 15, Step p15-s1)
    if cfg.enable_fidelity {
        let lb_fid = ((s as f64).log2() - 4.0 * (s as f64) * (1.0 - fid_lo)).max(0.0);
        if lb_fid > 0.0 {
            all.push(ProvedBound {
                value: lb_fid,
                method: "fidelity".into(),
                statement: "nodes/al-simplex.md Statement 15, Step p15-s1 (log2(s) - 4s(1 - F_Phi))".into(),
                uses_twirling: false,
                details: format!("s={s}, F_Phi_lo={fid_lo:.10}"),
            });
        }
    }

    // 4b. Bell-tangent bound for s == 2 (Statement 15, Step p15-s1)
    if cfg.enable_bell_tangent && s == 2 {
        let mut best_f2 = fid_lo;
        let mut opt_note = "standard Phi_2".to_string();
        if da == 2 && db == 2 {
            if let Some(f_opt) = optimal_su2_singlet_fraction(state) {
                let f_opt_lo = (f_opt - 1e-12).max(0.0);
                if f_opt_lo > best_f2 {
                    best_f2 = f_opt_lo;
                    opt_note = "optimal SU(2)-rotated Phi_U (unitarity checked in float64)".to_string();
                }
            }
        }
        if best_f2 > 0.5 {
            let lb_bell = (wootters_f(2.0 * best_f2 - 1.0) - 1e-12).max(0.0);
            all.push(ProvedBound {
                value: lb_bell,
                method: "bell_tangent".into(),
                statement: "nodes/al-simplex.md Statement 15, Step p15-s1 (two-Schmidt Bell tangent F(2F_Phi - 1))".into(),
                uses_twirling: false,
                details: format!("F_lo={best_f2:.12} ({opt_note})"),
            });
        }
    }

    // 5. Partial-transpose and realignment trace-norm bounds (nodes/al-lower.md Statement 2)
    //    Basis-independent (exact on every locally rotated isotropic state!).
    let mut pt_cache: Option<(Mat<C64>, Vec<f64>, Mat<C64>)> = None;
    let need_dense_pt = dim <= 625
        && s >= 2
        && (cfg.enable_pt_realign || cfg.enable_ppt_log || (cfg.allow_twirling && da == db));
    if need_dense_pt {
        let rho_dense = build_dense_rho(state);
        let rho_pt = partial_transpose_mat(&rho_dense, da, db);
        if let Ok(evd_pt) = rho_pt.self_adjoint_eigen(Side::Lower) {
            let vals_pt: Vec<f64> = (0..dim)
                .map(|i| evd_pt.S().column_vector()[i].re)
                .collect();
            let u_pt = evd_pt.U().to_owned();
            if cfg.enable_pt_realign {
                let err_pt = herm_spec_error(&rho_pt, &u_pt, &vals_pt)
                    + 16.0 * (dim as f64) * UNIT_F64 * (r as f64 + 1.0);
                let l1_pt: f64 = vals_pt.iter().map(|x| x.abs()).sum();
                let pt_lo = l1_pt * (1.0 - 4.0 * (dim as f64) * UNIT_F64)
                    - (dim as f64).sqrt() * err_pt
                    - 1e-13;
                let f_pt = (pt_lo / (s as f64)).clamp(0.0, 1.0);
                let lb_pt = (isotropic_formula(s, f_pt) - 1e-12).max(0.0);
                if lb_pt > 0.0 {
                    all.push(ProvedBound {
                        value: lb_pt,
                        method: "partial_transpose".into(),
                        statement: "nodes/al-lower.md Statement 2 (G_d(||rho^Gamma||_1 / d))".into(),
                        uses_twirling: false,
                        details: format!("s={s}, ||rho^Gamma||_1_lo={pt_lo:.10}, err={err_pt:.2e}"),
                    });
                }

                let r_mat = realignment_mat(&rho_dense, da, db);
                if let Ok(svd_r) = r_mat.thin_svd() {
                    let k_sv = svd_r.S().column_vector().nrows();
                    let svs: Vec<f64> = (0..k_sv)
                        .map(|i| svd_r.S().column_vector()[i].re.max(0.0))
                        .collect();
                    let u_r = svd_r.U().to_owned();
                    let v_r = svd_r.V().to_owned();
                    let err_r = svd_spec_error(&r_mat, &u_r, &svs, &v_r)
                        + 16.0 * (dim as f64) * UNIT_F64 * (r as f64 + 1.0);
                    let l1_r: f64 = svs.iter().sum();
                    let r_lo = l1_r * (1.0 - 4.0 * (k_sv as f64) * UNIT_F64)
                        - (k_sv as f64).sqrt() * err_r
                        - 1e-13;
                    let f_r = (r_lo / (s as f64)).clamp(0.0, 1.0);
                    let lb_r = (isotropic_formula(s, f_r) - 1e-12).max(0.0);
                    if lb_r > 0.0 {
                        all.push(ProvedBound {
                            value: lb_r,
                            method: "realignment".into(),
                            statement: "nodes/al-lower.md Statement 2 (G_d(||R(rho)||_1 / d))".into(),
                            uses_twirling: false,
                            details: format!("s={s}, ||R(rho)||_1_lo={r_lo:.10}, err={err_r:.2e}"),
                        });
                    }
                }
            }
            pt_cache = Some((rho_dense, vals_pt, u_pt));
        }
    }

    // 6. Logarithmic PPT product-test field W = log2(I - Y^Gamma) (nodes/al-lower.md Statement 3)
    //    Runs whenever rho^Gamma has a negative eigenvalue and fast non-twirl bounds haven't closed the gap.
    let fast_nt_before_log = all
        .iter()
        .filter(|b| !b.uses_twirling)
        .map(|b| b.value)
        .fold(0.0f64, f64::max);
    if cfg.enable_ppt_log && upper - fast_nt_before_log > cfg.target_gap {
        if let Some((ref rho_dense, ref vals_pt, ref u_pt)) = pt_cache {
            if vals_pt[0] < -1e-12 {
                if let Some(pb) = compute_ppt_log_bound(state, rho_dense, vals_pt, u_pt) {
                    all.push(pb);
                }
            }
        }
    }

    // 7. Purity cap & witness-enhanced N=2 boson bound on Sym^2 V (Statement 15 Step p15-s2 + Statement 5)
    let fast_nt = all
        .iter()
        .filter(|b| !b.uses_twirling)
        .map(|b| b.value)
        .fold(0.0f64, f64::max);
    if cfg.enable_purity && r >= 2 && r <= 24 && (upper - fast_nt > cfg.target_gap) {
        let (pb_pure, pb_wit) = compute_purity_bounds(state, w_opt, upper);
        if let Some(pb) = pb_pure {
            all.push(pb);
        }
        if let Some(pb) = pb_wit {
            all.push(pb);
        }
    }

    // 8. Aligned & standard twirling lower bounds (nodes/al-lower.md Statement 2 & nodes/al-simplex.md Statement 16)
    //    Blind to local basis rotations: aligns U via polar iteration (isotropic) and bottom eigenvector of rho^Gamma (Werner).
    if cfg.allow_twirling && da == db && da >= 2 {
        // 8a. Aligned isotropic bound (includes standard I_d and polar(V_0) at ANY dimension d)
        if let Some(pb_iso) = compute_aligned_isotropic_bound(state, fid_lo) {
            all.push(pb_iso);
        }
        // 8b. Aligned Werner bound (includes standard I_d and bottom eigenvector of rho^Gamma when available)
        let pt_bottom = pt_cache.as_ref().map(|(_, _, u_pt)| u_pt);
        if let Some(pb_wer) = compute_aligned_werner_bound(state, pt_bottom) {
            all.push(pb_wer);
        }
    }

    // 9. Adaptive branch-and-bound chart cover on CP^{r-1} for small rank (r == 2 or r == 3)
    //    when current non-twirl bound hasn't closed the gap.
    let best_non_twirl_so_far = all
        .iter()
        .filter(|b| !b.uses_twirling)
        .map(|b| b.value)
        .fold(0.0f64, f64::max);
    if cfg.enable_chart_cover
        && (r == 2 || r == 3)
        && upper - best_non_twirl_so_far > cfg.target_gap
    {
        if let Some(w) = w_opt {
            let target_e = (best_non_twirl_so_far - upper).max(-cfg.target_gap);
            if let Some(pb) = adaptive_chart_cover(
                state,
                w,
                upper,
                target_e,
                cfg.chart_max_boxes,
                cfg.chart_time_limit_s,
            ) {
                all.push(pb);
            }
        }
    }

    let best_proved = all
        .iter()
        .max_by(|a, b| a.value.total_cmp(&b.value))
        .unwrap()
        .clone();
    let best_proved_non_twirl = all
        .iter()
        .filter(|b| !b.uses_twirling)
        .max_by(|a, b| a.value.total_cmp(&b.value))
        .unwrap()
        .clone();

    prof.lower_bounds_s += t0.elapsed().as_secs_f64();
    LowerBoundSummary {
        best_proved,
        best_proved_non_twirl,
        all_proved: all,
    }
}

/// Evaluate aligned isotropic overlap F_U = <Phi_U | rho | Phi_U> for checked unitary U (d x d).
fn eval_aligned_isotropic_checked(state: &SupportState, u: &Mat<C64>) -> Option<f64> {
    let d = state.da;
    let du = unitary_defect(u);
    if du > 1e-8 {
        return None;
    }
    let r = state.r;
    // t_k = sum_{i,j} conj(U[i,j]) T[i*d + j, k]
    let mut sum_sq = 0.0;
    for k in 0..r {
        let mut re = 0.0;
        let mut im = 0.0;
        let col = state.t_mat.col(k);
        for i in 0..d {
            for j in 0..d {
                let uij = u[(i, j)];
                let tij = col[i * d + j];
                re += uij.re * tij.re + uij.im * tij.im;
                im += uij.re * tij.im - uij.im * tij.re;
            }
        }
        sum_sq += re * re + im * im;
    }
    let amp = (sum_sq.sqrt() / (d as f64).sqrt()
        - du
        - 8.0 * ((d * d + r) as f64) * UNIT_F64
        - 1e-13)
        .max(0.0);
    Some((amp * amp).min(1.0))
}

/// Aligned isotropic bound (nodes/al-lower.md Statement 2): tries standard I_d, polar(V_0),
/// and polar iteration U <- polar(sum_k lambda_k <V_k, U> V_k). Works at ANY d in O(r d^2 + d^3)!
fn compute_aligned_isotropic_bound(state: &SupportState, fid_std_lo: f64) -> Option<ProvedBound> {
    let d = state.da;
    let r = state.r;
    let mut best_f = fid_std_lo;
    let mut best_note = "standard I_d".to_string();

    // Candidate 1: polar factor of top support eigenvector V_0 (exact on every locally rotated isotropic state!)
    let mut v0_mat = Mat::<C64>::zeros(d, d);
    for i in 0..d {
        for j in 0..d {
            v0_mat[(i, j)] = state.v0[(i * d + j, 0)];
        }
    }
    if let Some(mut u) = polar_factor(&v0_mat) {
        if let Some(f) = eval_aligned_isotropic_checked(state, &u) {
            if f > best_f {
                best_f = f;
                best_note = "aligned polar(V_0)".to_string();
            }
        }
        // Short polar ascent U <- polar(mat(rho vec U)) if cheap
        if r * d * d <= 4_000_000 {
            let mut next_m = Mat::<C64>::zeros(d, d);
            for _ in 0..6 {
                for i in 0..d {
                    for j in 0..d {
                        next_m[(i, j)] = c64_new(0.0, 0.0);
                    }
                }
                for k in 0..r {
                    let col = state.t_mat.col(k);
                    let mut re = 0.0;
                    let mut im = 0.0;
                    for i in 0..d {
                        for j in 0..d {
                            let uij = u[(i, j)];
                            let tij = col[i * d + j];
                            // conj(T_k) * U -> <T_k, U>_F
                            re += tij.re * uij.re + tij.im * uij.im;
                            im += tij.re * uij.im - tij.im * uij.re;
                        }
                    }
                    for i in 0..d {
                        for j in 0..d {
                            let tij = col[i * d + j];
                            next_m[(i, j)].re += tij.re * re - tij.im * im;
                            next_m[(i, j)].im += tij.re * im + tij.im * re;
                        }
                    }
                }
                let Some(u_new) = polar_factor(&next_m) else {
                    break;
                };
                if let Some(f) = eval_aligned_isotropic_checked(state, &u_new) {
                    if f > best_f + 1e-12 {
                        best_f = f;
                        best_note = "aligned polar-iteration".to_string();
                        u = u_new;
                    } else {
                        break;
                    }
                } else {
                    break;
                }
            }
        }
    }

    let iso_lb = (isotropic_formula(d, best_f) - 1e-12).max(0.0);
    if iso_lb > 0.0 {
        let is_aligned = best_note != "standard I_d";
        Some(ProvedBound {
            value: iso_lb,
            method: if is_aligned {
                "aligned_isotropic".into()
            } else {
                "isotropic_twirl".into()
            },
            statement: if is_aligned {
                "nodes/al-lower.md Statement 2 (aligned U x U* isotropic twirl)".into()
            } else {
                "nodes/al-simplex.md Statement 14 QED & Statement 16, Step p16-s1 (U x U* twirl)".into()
            },
            uses_twirling: true,
            details: format!("d={d}, F_lo={best_f:.12} ({best_note})"),
        })
    } else {
        None
    }
}

/// Evaluate rotated swap expectation w_U = tr(F (U^H x I) rho (U x I)) with checked float64 upper bound.
fn eval_aligned_werner_checked(state: &SupportState, u: &Mat<C64>) -> Option<f64> {
    let d = state.da;
    let du = unitary_defect(u);
    if du > 1e-8 {
        return None;
    }
    let r = state.r;
    // Z_k = U^H T_k (d x d), w_U = sum_k Re <Z_k, Z_k^T>
    let w_val: f64 = (0..r)
        .into_par_iter()
        .map(|k| {
            let mut tk = Mat::<C64>::zeros(d, d);
            let col = state.t_mat.col(k);
            for i in 0..d {
                for j in 0..d {
                    tk[(i, j)] = col[i * d + j];
                }
            }
            let mut zk = Mat::<C64>::zeros(d, d);
            matmul(
                zk.as_mut(),
                Accum::Replace,
                u.adjoint(),
                tk.as_ref(),
                c64_new(1.0, 0.0),
                Par::Seq,
            );
            let mut s_re = 0.0;
            for i in 0..d {
                s_re += zk[(i, i)].norm_sqr();
                for j in (i + 1)..d {
                    let a = zk[(i, j)];
                    let b = zk[(j, i)];
                    s_re += 2.0 * (a.re * b.re + a.im * b.im);
                }
            }
            s_re
        })
        .sum();
    let err = du * (2.0 + du) + 16.0 * ((d * d * r) as f64) * UNIT_F64 + 1e-13;
    Some((w_val + err).min(1.0))
}

/// Aligned Werner bound (nodes/al-lower.md Statement 2): tests standard I_d, the polar factor
/// of the lowest eigenvector of rho^Gamma (exact on every locally rotated entangled Werner state!),
/// and short polar descent when d is moderate.
fn compute_aligned_werner_bound(
    state: &SupportState,
    pt_vecs: Option<&Mat<C64>>,
) -> Option<ProvedBound> {
    let d = state.da;
    let r = state.r;
    let swap_std = compute_swap_expectation(state);
    let mut best_w = (swap_std + 1e-12 * (r as f64).sqrt().max(1.0)).min(1.0);
    let mut best_note = "standard I_d".to_string();

    // Candidate from lowest eigenvector of rho^Gamma (nodes/al-lower.md Statement 2, Step .qed)
    if let Some(u_pt) = pt_vecs {
        let mut mat = Mat::<C64>::zeros(d, d);
        for i in 0..d {
            for j in 0..d {
                mat[(i, j)] = u_pt[(i * d + j, 0)];
            }
        }
        if let Some(u_axis) = polar_factor(&mat) {
            if let Some(w_hi) = eval_aligned_werner_checked(state, &u_axis) {
                if w_hi < best_w {
                    best_w = w_hi;
                    best_note = "aligned polar(min-eigvec(rho^Gamma))".to_string();
                }
            }
        }
    }

    // Also try a brief polar descent on U -> polar(-sum_k T_k U^T T_k^*) for moderate d without dense PT
    if pt_vecs.is_none() && d <= 40 && r * d * d * d <= 8_000_000 {
        let mut rng = Rng::from_seed(0x5765_726e_6572_u64 ^ (d as u64));
        let mut seed_m = Mat::<C64>::zeros(d, d);
        for i in 0..d {
            for j in 0..d {
                seed_m[(i, j)] = rng.complex_normal();
            }
        }
        if let Some(mut u) = polar_factor(&seed_m) {
            let t_mats: Vec<Mat<C64>> = (0..r)
                .map(|k| {
                    let mut m = Mat::<C64>::zeros(d, d);
                    let col = state.t_mat.col(k);
                    for i in 0..d {
                        for j in 0..d {
                            m[(i, j)] = col[i * d + j];
                        }
                    }
                    m
                })
                .collect();
            for _ in 0..6 {
                let mut u_t = Mat::<C64>::zeros(d, d);
                for i in 0..d {
                    for j in 0..d {
                        u_t[(i, j)] = u[(j, i)];
                    }
                }
                let mut neg_grad = Mat::<C64>::zeros(d, d);
                let mut tmp = Mat::<C64>::zeros(d, d);
                let mut tk_conj = Mat::<C64>::zeros(d, d);
                for tk in &t_mats {
                    matmul(
                        tmp.as_mut(),
                        Accum::Replace,
                        tk.as_ref(),
                        u_t.as_ref(),
                        c64_new(1.0, 0.0),
                        Par::Seq,
                    );
                    for i in 0..d {
                        for j in 0..d {
                            tk_conj[(i, j)] = tk[(i, j)].conj();
                        }
                    }
                    matmul(
                        neg_grad.as_mut(),
                        Accum::Add,
                        tmp.as_ref(),
                        tk_conj.as_ref(),
                        c64_new(-1.0, 0.0),
                        Par::Seq,
                    );
                }
                let Some(u_new) = polar_factor(&neg_grad) else {
                    break;
                };
                if let Some(w_hi) = eval_aligned_werner_checked(state, &u_new) {
                    if w_hi < best_w - 1e-12 {
                        best_w = w_hi;
                        best_note = "aligned polar-descent".to_string();
                        u = u_new;
                    } else {
                        break;
                    }
                } else {
                    break;
                }
            }
        }
    }

    if best_w < 0.0 {
        let werner_lb = (werner_formula(best_w) - 1e-12).max(0.0);
        if werner_lb > 0.0 {
            let is_aligned = best_note != "standard I_d";
            return Some(ProvedBound {
                value: werner_lb,
                method: if is_aligned {
                    "aligned_werner".into()
                } else {
                    "werner_twirl".into()
                },
                statement: if is_aligned {
                    "nodes/al-lower.md Statement 2 (aligned U x U Werner twirl)".into()
                } else {
                    "nodes/al-simplex.md Statement 14 QED & Statement 16, Step p16-s1 (U x U twirl)".into()
                },
                uses_twirling: true,
                details: format!("d={d}, swap_mean_hi={best_w:.12} ({best_note})"),
            });
        }
    }
    None
}

/// Checked evaluation of the Statement 3 logarithmic PPT product-test field W = log2(I - t (Z Z^H)^Gamma).
/// Because Y = t Z Z^H >= 0, every product vector has <ab | I - Y^Gamma | ab> <= 1, so W = log2(I - Y^Gamma)
/// is globally feasible whenever I - Y^Gamma > 0 (checked with conservative outward float64 margins).
fn eval_ppt_log_checked(state: &SupportState, z_mat: &Mat<C64>, t_scale: f64) -> Option<f64> {
    let da = state.da;
    let db = state.db;
    let n = da * db;
    let r = state.r;
    if z_mat.ncols() == 0 || t_scale <= 0.0 {
        return None;
    }

    // Y = Z Z^H >= 0 (exact Gram structure up to rounding)
    let mut y_mat = Mat::<C64>::zeros(n, n);
    matmul(
        y_mat.as_mut(),
        Accum::Replace,
        z_mat.as_ref(),
        z_mat.adjoint(),
        c64_new(1.0, 0.0),
        Par::Seq,
    );
    let x_pt = partial_transpose_mat(&y_mat, da, db);

    // T = I - t_scale * X_pt (Hermitian)
    let mut t_op = Mat::<C64>::zeros(n, n);
    for i in 0..n {
        t_op[(i, i)] = c64_new(1.0 - t_scale * x_pt[(i, i)].re, 0.0);
        for j in (i + 1)..n {
            let v = c64_new(
                -0.5 * t_scale * (x_pt[(i, j)].re + x_pt[(j, i)].re),
                -0.5 * t_scale * (x_pt[(i, j)].im - x_pt[(j, i)].im),
            );
            t_op[(i, j)] = v;
            t_op[(j, i)] = v.conj();
        }
    }

    let evd = t_op.self_adjoint_eigen(Side::Lower).ok()?;
    let lam: Vec<f64> = (0..n).map(|i| evd.S().column_vector()[i].re).collect();
    let u = evd.U().to_owned();
    let zn2 = frob_norm_mat(z_mat).powi(2);
    let spec_err = herm_spec_error(&t_op, &u, &lam);
    let gram_err = 16.0 * (z_mat.ncols() as f64 + 2.0) * UNIT_F64 * zn2;
    let t_margin = spec_err + t_scale * gram_err + 1e-13;
    let min_lam_lo = lam[0] - t_margin;
    if min_lam_lo <= 1e-11 {
        return None;
    }

    // Exact nonnegative weights wt_j = ||(U^H T_state)[j, :]||_2^2 >= 0
    let mut uht = Mat::<C64>::zeros(n, r);
    matmul(
        uht.as_mut(),
        Accum::Replace,
        u.adjoint(),
        state.t_mat.as_ref(),
        c64_new(1.0, 0.0),
        Par::Seq,
    );
    let du = unitary_defect(&u);
    let wt_err = du * (2.0 + du) + 16.0 * ((n + r) as f64) * UNIT_F64;

    let mut val = 0.0;
    let mut max_abs_log = 0.0f64;
    for j in 0..n {
        let mut wj = 0.0;
        for k in 0..r {
            wj += uht[(j, k)].norm_sqr();
        }
        let l_lo = (lam[j] - t_margin).max(1e-300);
        let lg = l_lo.log2();
        max_abs_log = max_abs_log.max(lg.abs());
        val += wj * lg;
    }
    // Account for eigenvalue shift and weight rounding conservatively
    let final_lb = val - wt_err * max_abs_log - 2.0 * t_margin / min_lam_lo * INV_LN2 - 1e-12;
    if final_lb > 0.0 && final_lb.is_finite() {
        Some(final_lb)
    } else {
        None
    }
}

/// Port of src/al-lower/portfolio.py::ppt_log (nodes/al-lower.md Statement 3).
fn compute_ppt_log_bound(
    state: &SupportState,
    rho_dense: &Mat<C64>,
    vals_pt: &[f64],
    u_pt: &Mat<C64>,
) -> Option<ProvedBound> {
    let da = state.da;
    let db = state.db;
    let n = da * db;
    let r = state.r;
    let neg_idx: Vec<usize> = (0..n).filter(|&i| vals_pt[i] < 0.0).collect();
    if neg_idx.is_empty() {
        return None;
    }
    let min_neg = (-vals_pt[neg_idx[0]]).max(1e-30);

    let mut best_val = 0.0f64;
    let mut best_y: Option<Mat<C64>> = None;

    // Two initial directions: uniform negative projector and eigenvalue-weighted negative projector
    for mode in 0..2 {
        let k_neg = neg_idx.len();
        let mut z = Mat::<C64>::zeros(n, k_neg);
        for (col, &idx) in neg_idx.iter().enumerate() {
            let scale = if mode == 0 {
                1.0
            } else {
                ((-vals_pt[idx]) / min_neg).max(0.0).sqrt()
            };
            for row in 0..n {
                let v = u_pt[(row, idx)];
                z[(row, col)] = c64_new(v.re * scale, v.im * scale);
            }
        }
        let mut zzh = Mat::<C64>::zeros(n, n);
        matmul(
            zzh.as_mut(),
            Accum::Replace,
            z.as_ref(),
            z.adjoint(),
            c64_new(1.0, 0.0),
            Par::Seq,
        );
        let x = partial_transpose_mat(&zzh, da, db);
        let Ok(evd_x) = x.self_adjoint_eigen(Side::Lower) else {
            continue;
        };
        let ev: Vec<f64> = (0..n).map(|i| evd_x.S().column_vector()[i].re).collect();
        let u = evd_x.U();
        let ev_max = ev[n - 1].max(1e-9);

        let mut uht = Mat::<C64>::zeros(n, r);
        matmul(
            uht.as_mut(),
            Accum::Replace,
            u.adjoint(),
            state.t_mat.as_ref(),
            c64_new(1.0, 0.0),
            Par::Seq,
        );
        let wt: Vec<f64> = (0..n)
            .map(|j| (0..r).map(|k| uht[(j, k)].norm_sqr()).sum())
            .collect();

        // 16-point line search on t in [0.03, 0.94] / ev_max
        let mut best_t = 0.03 / ev_max;
        let mut best_score = f64::NEG_INFINITY;
        for step_i in 0..16 {
            let frac = 0.03 + (0.91 * (step_i as f64)) / 15.0;
            let t_try = frac / ev_max;
            let mut sc = 0.0;
            let mut ok = true;
            for j in 0..n {
                let arg = 1.0 - t_try * ev[j];
                if arg <= 1e-12 {
                    ok = false;
                    break;
                }
                sc += wt[j] * arg.log2();
            }
            if ok && sc > best_score {
                best_score = sc;
                best_t = t_try;
            }
        }
        if let Some(val) = eval_ppt_log_checked(state, &z, best_t) {
            if val > best_val {
                best_val = val;
                let mut y_scaled = Mat::<C64>::zeros(n, n);
                for j in 0..n {
                    for i in 0..n {
                        let v = zzh[(i, j)];
                        y_scaled[(i, j)] = c64_new(best_t * v.re, best_t * v.im);
                    }
                }
                best_y = Some(y_scaled);
            }
        }
    }

    let mut y = best_y?;
    let mut final_z: Option<Mat<C64>> = None;

    // 6 projected gradient ascent steps on Y >= 0 using divided-difference Frechet derivative of log
    let mut m_rho = Mat::<C64>::zeros(n, n);
    let mut tmp = Mat::<C64>::zeros(n, n);
    let mut d_prod = Mat::<C64>::zeros(n, n);
    for _step in 0..6 {
        let y_pt = partial_transpose_mat(&y, da, db);
        let mut t_op = Mat::<C64>::zeros(n, n);
        for i in 0..n {
            t_op[(i, i)] = c64_new(1.0 - y_pt[(i, i)].re, 0.0);
            for j in (i + 1)..n {
                let v = c64_new(
                    -0.5 * (y_pt[(i, j)].re + y_pt[(j, i)].re),
                    -0.5 * (y_pt[(i, j)].im - y_pt[(j, i)].im),
                );
                t_op[(i, j)] = v;
                t_op[(j, i)] = v.conj();
            }
        }
        let Ok(evd) = t_op.self_adjoint_eigen(Side::Lower) else {
            break;
        };
        let ev: Vec<f64> = (0..n).map(|i| evd.S().column_vector()[i].re).collect();
        if ev[0] <= 1e-9 {
            break;
        }
        let u = evd.U();
        // M = U^H rho U
        matmul(
            tmp.as_mut(),
            Accum::Replace,
            u.adjoint(),
            rho_dense.as_ref(),
            c64_new(1.0, 0.0),
            Par::Seq,
        );
        matmul(
            m_rho.as_mut(),
            Accum::Replace,
            tmp.as_ref(),
            u,
            c64_new(1.0, 0.0),
            Par::Seq,
        );
        let ln_ev: Vec<f64> = ev.iter().map(|&x| x.ln()).collect();
        let old_obj: f64 = (0..n).map(|i| m_rho[(i, i)].re * ln_ev[i]).sum();

        for i in 0..n {
            for j in 0..n {
                let diff = ev[i] - ev[j];
                let div = if diff.abs() > 1e-10 {
                    (ln_ev[i] - ln_ev[j]) / diff
                } else {
                    2.0 / (ev[i] + ev[j])
                };
                let mij = m_rho[(i, j)];
                d_prod[(i, j)] = c64_new(div * mij.re, div * mij.im);
            }
        }
        // grad_pre = U (D .* M) U^H; grad = -pt(grad_pre)
        matmul(
            tmp.as_mut(),
            Accum::Replace,
            u,
            d_prod.as_ref(),
            c64_new(1.0, 0.0),
            Par::Seq,
        );
        matmul(
            d_prod.as_mut(),
            Accum::Replace,
            tmp.as_ref(),
            u.adjoint(),
            c64_new(1.0, 0.0),
            Par::Seq,
        );
        let grad_pt = partial_transpose_mat(&d_prod, da, db);

        let mut accepted = false;
        for &rate in &[1.0, 0.25, 0.0625, 0.015625] {
            let alpha = rate * (n as f64);
            let mut y_cand = Mat::<C64>::zeros(n, n);
            for i in 0..n {
                y_cand[(i, i)] = c64_new(y[(i, i)].re - alpha * grad_pt[(i, i)].re, 0.0);
                for j in (i + 1)..n {
                    let v = c64_new(
                        y[(i, j)].re - 0.5 * alpha * (grad_pt[(i, j)].re + grad_pt[(j, i)].re),
                        y[(i, j)].im - 0.5 * alpha * (grad_pt[(i, j)].im - grad_pt[(j, i)].im),
                    );
                    y_cand[(i, j)] = v;
                    y_cand[(j, i)] = v.conj();
                }
            }
            let Ok(evd_y) = y_cand.self_adjoint_eigen(Side::Lower) else {
                continue;
            };
            let a_vals: Vec<f64> = (0..n).map(|i| evd_y.S().column_vector()[i].re).collect();
            let b_vecs = evd_y.U();
            let keep: Vec<usize> = (0..n).filter(|&i| a_vals[i] > 1e-12).collect();
            if keep.is_empty() {
                continue;
            }
            let mut z_new = Mat::<C64>::zeros(n, keep.len());
            for (col, &idx) in keep.iter().enumerate() {
                let s_a = a_vals[idx].sqrt();
                for row in 0..n {
                    let v = b_vecs[(row, idx)];
                    z_new[(row, col)] = c64_new(v.re * s_a, v.im * s_a);
                }
            }
            let mut trial = Mat::<C64>::zeros(n, n);
            matmul(
                trial.as_mut(),
                Accum::Replace,
                z_new.as_ref(),
                z_new.adjoint(),
                c64_new(1.0, 0.0),
                Par::Seq,
            );
            let trial_pt = partial_transpose_mat(&trial, da, db);
            let mut t_chk = Mat::<C64>::zeros(n, n);
            for i in 0..n {
                t_chk[(i, i)] = c64_new(1.0 - trial_pt[(i, i)].re, 0.0);
                for j in (i + 1)..n {
                    let v = c64_new(
                        -0.5 * (trial_pt[(i, j)].re + trial_pt[(j, i)].re),
                        -0.5 * (trial_pt[(i, j)].im - trial_pt[(j, i)].im),
                    );
                    t_chk[(i, j)] = v;
                    t_chk[(j, i)] = v.conj();
                }
            }
            let Ok(evd_t) = t_chk.self_adjoint_eigen(Side::Lower) else {
                continue;
            };
            let lam_t: Vec<f64> = (0..n).map(|i| evd_t.S().column_vector()[i].re).collect();
            if lam_t[0] <= 1e-5 {
                continue;
            }
            let mut uht = Mat::<C64>::zeros(n, r);
            matmul(
                uht.as_mut(),
                Accum::Replace,
                evd_t.U().adjoint(),
                state.t_mat.as_ref(),
                c64_new(1.0, 0.0),
                Par::Seq,
            );
            let mut new_obj = 0.0;
            for j in 0..n {
                let mut wj = 0.0;
                for k in 0..r {
                    wj += uht[(j, k)].norm_sqr();
                }
                new_obj += wj * lam_t[j].ln();
            }
            if new_obj > old_obj + 1e-9 {
                y = trial;
                final_z = Some(z_new);
                accepted = true;
                break;
            }
        }
        if !accepted {
            break;
        }
    }

    if let Some(ref z_mat) = final_z {
        if let Some(val) = eval_ppt_log_checked(state, z_mat, 1.0) {
            if val > best_val {
                best_val = val;
            }
        }
    }

    if best_val > 0.0 {
        Some(ProvedBound {
            value: best_val,
            method: "ppt_log".into(),
            statement: "nodes/al-lower.md Statement 3 (logarithmic PPT product-test field W = log2(I - Y^Gamma))".into(),
            uses_twirling: false,
            details: format!("N={n}, neg_pt_eigs={}, lambda_min_pt={:.6e}", neg_idx.len(), vals_pt[0]),
        })
    } else {
        None
    }
}

/// Proved finite-template upper bound for full-rank square states near a locally rotated
/// isotropic or Werner state (nodes/al-lower.md Statement 13, ported from src/al-lower/design.py).
pub fn compute_template_upper_bound(state: &SupportState) -> Option<TemplateUpperBound> {
    let d = state.da;
    if d != state.db || d < 2 {
        return None;
    }
    let n = d * d;
    if state.r != n || n > 625 {
        return None;
    }
    // Hermitian square root G_root = V_0 diag(sqrt(lambda)) V_0^H satisfies G_root G_root^H = rho
    let mut g_root = Mat::<C64>::zeros(n, n);
    matmul(
        g_root.as_mut(),
        Accum::Replace,
        state.t_mat.as_ref(),
        state.v0.adjoint(),
        c64_new(1.0, 0.0),
        Par::Seq,
    );
    let coeff = 4.0 * (d as f64).sqrt() / (std::f64::consts::E * 2.0f64.ln());
    let mut best: Option<TemplateUpperBound> = None;

    // Candidate 1: isotropic template aligned to polar(V_0)
    let mut v0_mat = Mat::<C64>::zeros(d, d);
    for i in 0..d {
        for j in 0..d {
            v0_mat[(i, j)] = state.v0[(i * d + j, 0)];
        }
    }
    if let Some(u_iso) = polar_factor(&v0_mat) {
        let du = unitary_defect(&u_iso);
        if du < 1e-6 {
            let mut sum_sq = 0.0;
            for k in 0..n {
                let mut re = 0.0;
                let mut im = 0.0;
                let col = state.t_mat.col(k);
                for i in 0..d {
                    for j in 0..d {
                        let uij = u_iso[(i, j)];
                        let tij = col[i * d + j];
                        re += uij.re * tij.re + uij.im * tij.im;
                        im += uij.re * tij.im - uij.im * tij.re;
                    }
                }
                sum_sq += re * re + im * im;
            }
            let p = (sum_sq / (d as f64)).clamp(1e-10, 1.0 - 1e-10);
            let c = ((1.0 - p) / ((n - 1) as f64)).sqrt();
            let s_val = p.sqrt() - c;
            let inv_sd = 1.0 / (d as f64).sqrt();
            let mut diff2 = 0.0;
            for r_i in 0..n {
                let ui = u_iso[(r_i / d, r_i % d)];
                for c_j in 0..n {
                    let uj = u_iso[(c_j / d, c_j % d)];
                    // op[r_i, c_j] = ui * conj(uj) / d
                    let op_re = (ui.re * uj.re + ui.im * uj.im) * inv_sd * inv_sd;
                    let op_im = (ui.im * uj.re - ui.re * uj.im) * inv_sd * inv_sd;
                    let root_re = (if r_i == c_j { c } else { 0.0 }) + s_val * op_re;
                    let root_im = s_val * op_im;
                    let g = g_root[(r_i, c_j)];
                    let dr = g.re - root_re;
                    let di = g.im - root_im;
                    diff2 += dr * dr + di * di;
                }
            }
            let delta = diff2.sqrt() + 4.0 * du * s_val.abs() + 64.0 * (n as f64) * UNIT_F64 + 1e-13;
            let ideal = isotropic_formula(d, p);
            let u_val = ideal + coeff * delta + 1e-12;
            best = Some(TemplateUpperBound {
                value: u_val,
                family: "isotropic".into(),
                parameter: p,
                ideal_value: ideal,
                root_distance_upper: delta,
                statement: "nodes/al-lower.md Statement 13 (transported 2-design isotropic template)".into(),
            });
        }
    }

    // Candidate 2: Werner template aligned to polar(min-eigvec(rho^Gamma))
    let rho_dense = build_dense_rho(state);
    let rho_pt = partial_transpose_mat(&rho_dense, d, d);
    if let Ok(evd_pt) = rho_pt.self_adjoint_eigen(Side::Lower) {
        let u_pt = evd_pt.U();
        let mut mat = Mat::<C64>::zeros(d, d);
        for i in 0..d {
            for j in 0..d {
                mat[(i, j)] = u_pt[(i * d + j, 0)];
            }
        }
        if let Some(u_wer) = polar_factor(&mat) {
            let du = unitary_defect(&u_wer);
            if du < 1e-6 {
                // Compute rotated swap expectation
                let mut w_raw = 0.0;
                for k in 0..n {
                    let mut tk = Mat::<C64>::zeros(d, d);
                    let col = state.t_mat.col(k);
                    for i in 0..d {
                        for j in 0..d {
                            tk[(i, j)] = col[i * d + j];
                        }
                    }
                    let mut zk = Mat::<C64>::zeros(d, d);
                    matmul(
                        zk.as_mut(),
                        Accum::Replace,
                        u_wer.adjoint(),
                        tk.as_ref(),
                        c64_new(1.0, 0.0),
                        Par::Seq,
                    );
                    for i in 0..d {
                        w_raw += zk[(i, i)].norm_sqr();
                        for j in (i + 1)..d {
                            let a = zk[(i, j)];
                            let b = zk[(j, i)];
                            w_raw += 2.0 * (a.re * b.re + a.im * b.im);
                        }
                    }
                }
                let p = w_raw.clamp(-1.0 + 1e-10, 1.0 - 1e-10);
                let plus = ((1.0 + p) / ((d * (d + 1)) as f64)).sqrt();
                let minus = ((1.0 - p) / ((d * (d - 1)) as f64)).sqrt();
                let c = 0.5 * (plus + minus);
                let s_val = 0.5 * (plus - minus);
                // Rotated swap entry ((i,j),(k,l)) = U[i,l] * conj(U[k,j])
                let mut diff2 = 0.0;
                for i in 0..d {
                    for j in 0..d {
                        let r_i = i * d + j;
                        for k in 0..d {
                            let ukj = u_wer[(k, j)];
                            for l in 0..d {
                                let c_j = k * d + l;
                                let uil = u_wer[(i, l)];
                                let sw_re = uil.re * ukj.re + uil.im * ukj.im;
                                let sw_im = uil.im * ukj.re - uil.re * ukj.im;
                                let root_re = (if r_i == c_j { c } else { 0.0 }) + s_val * sw_re;
                                let root_im = s_val * sw_im;
                                let g = g_root[(r_i, c_j)];
                                let dr = g.re - root_re;
                                let di = g.im - root_im;
                                diff2 += dr * dr + di * di;
                            }
                        }
                    }
                }
                let delta =
                    diff2.sqrt() + 4.0 * (d as f64) * du * s_val.abs() + 64.0 * (n as f64) * UNIT_F64 + 1e-13;
                let ideal = werner_formula(p);
                let u_val = ideal + coeff * delta + 1e-12;
                let cand = TemplateUpperBound {
                    value: u_val,
                    family: "Werner".into(),
                    parameter: p,
                    ideal_value: ideal,
                    root_distance_upper: delta,
                    statement: "nodes/al-lower.md Statement 13 (transported 2-design Werner template)".into(),
                };
                if best.as_ref().map(|b| cand.value < b.value).unwrap_or(true) {
                    best = Some(cand);
                }
            }
        }
    }

    best.filter(|b| b.value <= (d as f64).log2() + 1e-6)
}

/// F_Phi = <Phi_s | rho | Phi_s> where |Phi_s> = s^{-1/2} sum_{i=0}^{s-1} |i, i>.
pub fn compute_standard_fidelity(state: &SupportState) -> f64 {
    let s = state.da.min(state.db);
    let db = state.db;
    let inv_s = 1.0 / (s as f64);
    let mut acc = 0.0;
    for k in 0..state.r {
        let mut tr_re = 0.0;
        let mut tr_im = 0.0;
        for i in 0..s {
            let v = state.v0[(i * db + i, k)];
            tr_re += v.re;
            tr_im += v.im;
        }
        acc += state.lambdas[k] * (tr_re * tr_re + tr_im * tr_im) * inv_s;
    }
    acc
}

/// Swap expectation w = tr(F rho) = sum_k lambda_k sum_{i,j} conj(V_k[i,j]) V_k[j,i] for da == db.
pub fn compute_swap_expectation(state: &SupportState) -> f64 {
    let d = state.da;
    assert_eq!(d, state.db);
    (0..state.r)
        .into_par_iter()
        .map(|k| {
            let col = state.v0.col(k);
            let mut s_re = 0.0;
            for i in 0..d {
                let v = col[i * d + i];
                s_re += v.re * v.re + v.im * v.im;
                for j in (i + 1)..d {
                    let vij = col[i * d + j];
                    let vji = col[j * d + i];
                    s_re += 2.0 * (vij.re * vji.re + vij.im * vji.im);
                }
            }
            state.lambdas[k] * s_re
        })
        .sum()
}

/// For a 2x2 state, compute max_{U in SU(2)} <Phi_U | rho | Phi_U> via the Hill-Wootters magic basis.
/// Explicitly constructs |Phi_U> and verifies its reduced density matrix equals I_2/2.
fn optimal_su2_singlet_fraction(state: &SupportState) -> Option<f64> {
    if state.da != 2 || state.db != 2 {
        return None;
    }
    let s2 = std::f64::consts::FRAC_1_SQRT_2;
    let magic: [[C64; 4]; 4] = [
        [c64_new(s2, 0.0), c64_new(0.0, 0.0), c64_new(0.0, 0.0), c64_new(s2, 0.0)],
        [c64_new(0.0, 0.0), c64_new(0.0, s2), c64_new(0.0, s2), c64_new(0.0, 0.0)],
        [c64_new(0.0, 0.0), c64_new(s2, 0.0), c64_new(-s2, 0.0), c64_new(0.0, 0.0)],
        [c64_new(0.0, s2), c64_new(0.0, 0.0), c64_new(0.0, 0.0), c64_new(0.0, -s2)],
    ];

    let mut rm = Mat::<f64>::zeros(4, 4);
    for k in 0..state.r {
        let lam = state.lambdas[k];
        let mut proj = [c64_new(0.0, 0.0); 4];
        for a in 0..4 {
            let mut re = 0.0;
            let mut im = 0.0;
            for i in 0..4 {
                let m = magic[a][i];
                let v = state.v0[(i, k)];
                re += m.re * v.re + m.im * v.im;
                im += m.re * v.im - m.im * v.re;
            }
            proj[a] = c64_new(re, im);
        }
        for a in 0..4 {
            for b in 0..4 {
                rm[(a, b)] += lam * (proj[a].re * proj[b].re + proj[a].im * proj[b].im);
            }
        }
    }
    let evd = rm.self_adjoint_eigen(Side::Lower).ok()?;
    let u = evd.U();
    let mut phi = [c64_new(0.0, 0.0); 4];
    for a in 0..4 {
        let r_a = u[(a, 3)];
        for i in 0..4 {
            phi[i].re += r_a * magic[a][i].re;
            phi[i].im += r_a * magic[a][i].im;
        }
    }
    let p00 = phi[0].norm_sqr() + phi[1].norm_sqr();
    let p11 = phi[2].norm_sqr() + phi[3].norm_sqr();
    let p01 = phi[0] * phi[2].conj() + phi[1] * phi[3].conj();
    if (p00 - 0.5).abs() > 1e-12 || (p11 - 0.5).abs() > 1e-12 || p01.norm() > 1e-12 {
        return None;
    }
    let mut fid = 0.0;
    for k in 0..state.r {
        let mut re = 0.0;
        let mut im = 0.0;
        for i in 0..4 {
            let v = state.v0[(i, k)];
            re += phi[i].re * v.re + phi[i].im * v.im;
            im += phi[i].re * v.im - phi[i].im * v.re;
        }
        fid += state.lambdas[k] * (re * re + im * im);
    }
    Some(fid)
}

/// Compute Statement 15 Step p15-s2 purity cap AND witness-enhanced N=2 symmetric-subspace bound.
fn compute_purity_bounds(
    state: &SupportState,
    w_opt: Option<&Mat<C64>>,
    upper: f64,
) -> (Option<ProvedBound>, Option<ProvedBound>) {
    let r = state.r;
    let da = state.da;
    let db = state.db;
    let s = da.min(db);
    let l = da.max(db);
    let transposed = db < da;

    let mats: Vec<Mat<C64>> = (0..r)
        .map(|k| {
            let mut m = Mat::<C64>::zeros(s, l);
            if !transposed {
                for i in 0..s {
                    for j in 0..l {
                        m[(i, j)] = state.v0[(i * l + j, k)];
                    }
                }
            } else {
                for i in 0..da {
                    for j in 0..db {
                        m[(j, i)] = state.v0[(i * db + j, k)];
                    }
                }
            }
            m
        })
        .collect();

    let b_mats: Vec<Mat<C64>> = (0..(r * r))
        .into_par_iter()
        .map(|idx| {
            let k = idx / r;
            let i = idx % r;
            let mut b = Mat::<C64>::zeros(s, s);
            matmul(
                b.as_mut(),
                Accum::Replace,
                mats[k].as_ref(),
                mats[i].adjoint(),
                c64_new(1.0, 0.0),
                Par::Seq,
            );
            b
        })
        .collect();

    let t_elem = |i: usize, j: usize, k: usize, ll: usize| -> C64 {
        let b1 = &b_mats[k * r + i];
        let b2 = &b_mats[ll * r + j];
        let mut re = 0.0;
        let mut im = 0.0;
        for c in 0..s {
            for a in 0..s {
                let u = b1[(c, a)];
                let v = b2[(a, c)];
                re += u.re * v.re - u.im * v.im;
                im += u.re * v.im + u.im * v.re;
            }
        }
        c64_new(re, im)
    };

    let mut pairs = Vec::with_capacity(r * (r + 1) / 2);
    for i in 0..r {
        for j in i..r {
            pairs.push((i, j));
        }
    }
    let d2 = pairs.len();
    let s2 = std::f64::consts::FRAC_1_SQRT_2;

    let rows_sa: Vec<Vec<C64>> = (0..d2)
        .into_par_iter()
        .map(|p_idx| {
            let (i, j) = pairs[p_idx];
            let mut row = vec![c64_new(0.0, 0.0); d2];
            for q_idx in p_idx..d2 {
                let (k, ll) = pairs[q_idx];
                let val = if i == j && k == ll {
                    t_elem(i, i, k, k)
                } else if i == j {
                    let t = t_elem(i, i, k, ll);
                    c64_new(t.re * std::f64::consts::SQRT_2, t.im * std::f64::consts::SQRT_2)
                } else if k == ll {
                    let t = t_elem(i, j, k, k);
                    c64_new(t.re * std::f64::consts::SQRT_2, t.im * std::f64::consts::SQRT_2)
                } else {
                    let t1 = t_elem(i, j, k, ll);
                    let t2 = t_elem(i, j, ll, k);
                    c64_new(t1.re + t2.re, t1.im + t2.im)
                };
                row[q_idx] = val;
            }
            row
        })
        .collect();

    let mut m_sa = Mat::<C64>::zeros(d2, d2);
    for p_idx in 0..d2 {
        m_sa[(p_idx, p_idx)] = c64_new(rows_sa[p_idx][p_idx].re, 0.0);
        for q_idx in (p_idx + 1)..d2 {
            let v = rows_sa[p_idx][q_idx];
            m_sa[(p_idx, q_idx)] = v;
            m_sa[(q_idx, p_idx)] = v.conj();
        }
    }

    let q_hi = check_lambda_max(&m_sa);
    let pure_bound = q_hi.and_then(|q| {
        if q > 0.0 && q < 1.0 {
            let lb = (-q.log2()).max(0.0);
            Some(ProvedBound {
                value: lb,
                method: "purity".into(),
                statement: "nodes/al-simplex.md Statement 15, Step p15-s2 (Sym^2 V swap purity cap -log2(q))".into(),
                uses_twirling: false,
                details: format!("dim(Sym^2 V)={d2}, q_hi={q:.10} (Cholesky-checked in float64)"),
            })
        } else {
            None
        }
    });

    // Witness-enhanced N=2 bound (grid includes alpha = 0.0 so it dominates pure purity):
    //   S(sigma_A(z)) - alpha <z|W|z> >= -log2(q0) + 1/ln(2) - lambda_max((1/(q0 ln 2)) M_SA + alpha M_W)
    let wit_bound = if let Some(w) = w_opt {
        let mut m_w = Mat::<C64>::zeros(d2, d2);
        let w_sym = |i: usize, j: usize, k: usize, ll: usize| -> C64 {
            let mut re = 0.0;
            let mut im = 0.0;
            if j == ll {
                re += 0.5 * w[(i, k)].re;
                im += 0.5 * w[(i, k)].im;
            }
            if i == k {
                re += 0.5 * w[(j, ll)].re;
                im += 0.5 * w[(j, ll)].im;
            }
            c64_new(re, im)
        };
        for p_idx in 0..d2 {
            let (i, j) = pairs[p_idx];
            for q_idx in p_idx..d2 {
                let (k, ll) = pairs[q_idx];
                let val = if i == j && k == ll {
                    w_sym(i, i, k, k)
                } else if i == j {
                    let a = w_sym(i, i, k, ll);
                    let b = w_sym(i, i, ll, k);
                    c64_new(s2 * (a.re + b.re), s2 * (a.im + b.im))
                } else if k == ll {
                    let a = w_sym(i, j, k, k);
                    let b = w_sym(j, i, k, k);
                    c64_new(s2 * (a.re + b.re), s2 * (a.im + b.im))
                } else {
                    let t1 = w_sym(i, j, k, ll);
                    let t2 = w_sym(i, j, ll, k);
                    let t3 = w_sym(j, i, k, ll);
                    let t4 = w_sym(j, i, ll, k);
                    c64_new(
                        0.5 * (t1.re + t2.re + t3.re + t4.re),
                        0.5 * (t1.im + t2.im + t3.im + t4.im),
                    )
                };
                if p_idx == q_idx {
                    m_w[(p_idx, p_idx)] = c64_new(val.re, 0.0);
                } else {
                    m_w[(p_idx, q_idx)] = val;
                    m_w[(q_idx, p_idx)] = val.conj();
                }
            }
        }

        let mut best_val = 0.0f64;
        let mut best_params = (0.0f64, 1.0f64);
        let mut comb = Mat::<C64>::zeros(d2, d2);
        let eval_pair = |alpha: f64, q0: f64, comb: &mut Mat<C64>| -> Option<f64> {
            let c_sa = INV_LN2 / q0;
            for col in 0..d2 {
                for row in col..d2 {
                    let a = m_sa[(row, col)];
                    let b = m_w[(row, col)];
                    let v = c64_new(c_sa * a.re + alpha * b.re, c_sa * a.im + alpha * b.im);
                    comb[(row, col)] = v;
                    if row != col {
                        comb[(col, row)] = v.conj();
                    }
                }
            }
            let evd = comb.self_adjoint_eigen(Side::Lower).ok()?;
            let lmax = evd.S().column_vector()[d2 - 1].re;
            Some(alpha * upper - q0.log2() + INV_LN2 - lmax)
        };

        let q_min = (1.0 / (s as f64)).max(1e-4);
        let mut q_grid = Vec::new();
        for t in 0..=8 {
            let frac = (t as f64) / 8.0;
            q_grid.push(q_min * (1.0 / q_min).powf(frac));
        }
        // Include alpha = 0.0 so purity_witness strictly dominates the unassisted purity cap
        for &alpha in &[0.0, 0.15, 0.35, 0.6, 0.85, 1.0] {
            for &q0 in &q_grid {
                if let Some(v) = eval_pair(alpha, q0, &mut comb) {
                    if v > best_val {
                        best_val = v;
                        best_params = (alpha, q0);
                    }
                }
            }
        }
        let (mut ba, mut bq) = best_params;
        let mut da_step = 0.15;
        let mut dq_mult = 1.3;
        for _ in 0..6 {
            let mut improved = false;
            for &(na, nq) in &[
                ((ba + da_step).min(1.5), bq),
                ((ba - da_step).max(0.0), bq),
                (ba, (bq * dq_mult).min(1.0)),
                (ba, (bq / dq_mult).max(q_min)),
            ] {
                if let Some(v) = eval_pair(na, nq, &mut comb) {
                    if v > best_val + 1e-7 {
                        best_val = v;
                        ba = na;
                        bq = nq;
                        improved = true;
                    }
                }
            }
            if !improved {
                da_step *= 0.5;
                dq_mult = 1.0 + 0.5 * (dq_mult - 1.0);
            }
        }
        if best_val > 0.0 {
            let c_sa = INV_LN2 / bq;
            for col in 0..d2 {
                for row in col..d2 {
                    let a = m_sa[(row, col)];
                    let b = m_w[(row, col)];
                    let v = c64_new(c_sa * a.re + ba * b.re, c_sa * a.im + ba * b.im);
                    comb[(row, col)] = v;
                    if row != col {
                        comb[(col, row)] = v.conj();
                    }
                }
            }
            check_lambda_max(&comb).and_then(|lmax_hi| {
                let lb = (ba * upper - bq.log2() + INV_LN2 - lmax_hi - 1e-12).max(0.0);
                if lb > 0.0 {
                    Some(ProvedBound {
                        value: lb,
                        method: "purity_witness".into(),
                        statement: "nodes/al-simplex.md Statements 5 & 15; proof in nodes/al-fast.md (N=2 Sym^2 V linearized Renyi-2 + witness W)".into(),
                        uses_twirling: false,
                        details: format!(
                            "dim(Sym^2 V)={d2}, alpha={ba:.4}, q0={bq:.5}, lmax_hi={lmax_hi:.8} (Cholesky-checked in float64)"
                        ),
                    })
                } else {
                    None
                }
            })
        } else {
            None
        }
    } else {
        None
    };

    (pure_bound, wit_bound)
}

/// Box in a complex chart of CP^{r-1} for adaptive branch-and-bound lower bounding (Statement 5).
#[derive(Clone, Debug)]
struct ChartBox {
    pivot: usize,
    lo: [f64; 4], // up to 2*(r-1) <= 4 coordinates (r = 2 or 3)
    hi: [f64; 4],
    dim: usize,
    lb: f64,
}

impl PartialEq for ChartBox {
    fn eq(&self, other: &Self) -> bool {
        self.lb.to_bits() == other.lb.to_bits()
    }
}
impl Eq for ChartBox {}
impl PartialOrd for ChartBox {
    fn partial_cmp(&self, other: &Self) -> Option<Ordering> {
        Some(self.cmp(other))
    }
}
impl Ord for ChartBox {
    fn cmp(&self, other: &Self) -> Ordering {
        other.lb.total_cmp(&self.lb)
    }
}

/// Adaptive branch-and-bound chart covering of CP^{r-1} (nodes/al-simplex.md Statement 5 & Statement 2)
/// for r = 2 (2D) or r = 3 (4D). Always returns a global lower bound across all charts, checked in float64.
fn adaptive_chart_cover(
    state: &SupportState,
    w: &Mat<C64>,
    upper: f64,
    target_e: f64,
    max_boxes: usize,
    time_limit_s: f64,
) -> Option<ProvedBound> {
    let r = state.r;
    if r != 2 && r != 3 {
        return None;
    }
    let t_start = Instant::now();
    let coord_dim = 2 * (r - 1);
    let s = state.da.min(state.db);
    // Exact ray-Lipschitz constant of S(sigma_A(psi)) from nodes/al-simplex.md Statement 2 (.qed):
    // |S(P) - S(Q)| <= 3 sqrt(2 s) dist(P, Q).
    let ent_lip = 3.0 * (2.0 * (s as f64)).sqrt();

    // Check upper bound on lambda_max(W) and lower bound on lambda_min(W) via float64 Cholesky
    let w_max = check_lambda_max(w)?;
    let mut neg_w = Mat::<C64>::zeros(r, r);
    for i in 0..r {
        for j in 0..r {
            let v = w[(i, j)];
            neg_w[(i, j)] = c64_new(-v.re, -v.im);
        }
    }
    let w_min = -check_lambda_max(&neg_w)?;
    let w_spread = (w_max - w_min).max(0.0);

    let eval_box = |pivot: usize,
                    lo: &[f64; 4],
                    hi: &[f64; 4],
                    ws: &mut AtomWorkspace64,
                    v_buf: &mut [C64]|
     -> f64 {
        let mut center = [0.0f64; 4];
        let mut r2_half = 0.0;
        let mut min_u2 = 1.0; // pivot coordinate is 1
        for k in 0..coord_dim {
            let l = lo[k];
            let h = hi[k];
            let c = 0.5 * (l + h);
            let half = 0.5 * (h - l);
            center[k] = c;
            r2_half += half * half;
            let min_abs = if l <= 0.0 && h >= 0.0 {
                0.0
            } else {
                l.abs().min(h.abs())
            };
            min_u2 += min_abs * min_abs;
        }
        // d(P_u, P_{u_c}) <= ||u - u_c|| / ||u|| <= r_half / sqrt(min_u2)
        let radius = (r2_half.sqrt() / min_u2.sqrt()).min(1.0);

        let mut z = [c64_new(0.0, 0.0); 3];
        let mut idx = 0;
        for j in 0..r {
            if j == pivot {
                z[j] = c64_new(1.0, 0.0);
            } else {
                z[j] = c64_new(center[2 * idx], center[2 * idx + 1]);
                idx += 1;
            }
        }
        let n2: f64 = (0..r).map(|j| z[j].norm_sqr()).sum();
        let inv_n = 1.0 / n2.sqrt();
        for j in 0..r {
            z[j].re *= inv_n;
            z[j].im *= inv_n;
        }

        let dim = state.da * state.db;
        for x in v_buf.iter_mut() {
            *x = c64_new(0.0, 0.0);
        }
        for k in 0..r {
            let ck = z[k];
            let col = state.v0.col(k);
            for i in 0..dim {
                let v = col[i];
                v_buf[i].re += v.re * ck.re - v.im * ck.im;
                v_buf[i].im += v.re * ck.im + v.im * ck.re;
            }
        }
        let mut dummy_g = Vec::new();
        let (p_s, p) = ws.eval_atom(v_buf, &mut dummy_g, false);
        let ent = if p > 1e-30 { p_s / p } else { 0.0 };

        let mut y_w = 0.0;
        for i in 0..r {
            let mut re = 0.0;
            let mut im = 0.0;
            for j in 0..r {
                let wij = w[(i, j)];
                let zj = z[j];
                re += wij.re * zj.re - wij.im * zj.im;
                im += wij.re * zj.im + wij.im * zj.re;
            }
            y_w += z[i].re * re + z[i].im * im;
        }

        let ent_lo = (ent - ent_lip * radius).max(0.0);
        let yw_hi = (y_w + w_spread * radius).min(w_max);
        ent_lo - yw_hi - 1e-11
    };

    let init_sub = if r == 2 { 4usize } else { 2usize };
    let mut init_boxes = Vec::new();
    let step = 2.0 / (init_sub as f64);
    let total_init = init_sub.pow(coord_dim as u32);
    for pivot in 0..r {
        for mut code in 0..total_init {
            let mut lo = [0.0f64; 4];
            let mut hi = [0.0f64; 4];
            for k in 0..coord_dim {
                let d = code % init_sub;
                code /= init_sub;
                lo[k] = -1.0 + (d as f64) * step;
                hi[k] = -1.0 + ((d + 1) as f64) * step;
            }
            init_boxes.push((pivot, lo, hi));
        }
    }

    let dim = state.da * state.db;
    let evaluated: Vec<ChartBox> = init_boxes
        .into_par_iter()
        .map_init(
            || {
                (
                    AtomWorkspace64::new(state.da, state.db),
                    vec![c64_new(0.0, 0.0); dim],
                )
            },
            |(ws, v_buf), (pivot, lo, hi)| {
                let lb = eval_box(pivot, &lo, &hi, ws, v_buf);
                ChartBox {
                    pivot,
                    lo,
                    hi,
                    dim: coord_dim,
                    lb,
                }
            },
        )
        .collect();

    let mut heap = BinaryHeap::with_capacity(max_boxes.min(65536));
    let mut pruned_min = f64::INFINITY;
    for b in evaluated {
        if b.lb >= target_e {
            pruned_min = pruned_min.min(b.lb);
        } else {
            heap.push(b);
        }
    }

    let mut boxes_evaluated = heap.len();
    let batch_size = 64usize;

    while !heap.is_empty()
        && boxes_evaluated < max_boxes
        && t_start.elapsed().as_secs_f64() < time_limit_s
    {
        let current_min = heap.peek().unwrap().lb.min(pruned_min);
        if current_min >= target_e {
            break;
        }
        let mut children_specs = Vec::with_capacity(batch_size * 2);
        for _ in 0..batch_size {
            let Some(bx) = heap.pop() else { break };
            if bx.lb >= target_e {
                pruned_min = pruned_min.min(bx.lb);
                break;
            }
            let mut split_axis = 0;
            let mut max_w = -1.0;
            for k in 0..bx.dim {
                let width = bx.hi[k] - bx.lo[k];
                if width > max_w {
                    max_w = width;
                    split_axis = k;
                }
            }
            let mid = 0.5 * (bx.lo[split_axis] + bx.hi[split_axis]);
            let lo1 = bx.lo;
            let mut hi1 = bx.hi;
            hi1[split_axis] = mid;
            let mut lo2 = bx.lo;
            let hi2 = bx.hi;
            lo2[split_axis] = mid;
            children_specs.push((bx.pivot, lo1, hi1));
            children_specs.push((bx.pivot, lo2, hi2));
        }
        if children_specs.is_empty() {
            break;
        }
        boxes_evaluated += children_specs.len();
        let new_boxes: Vec<ChartBox> = children_specs
            .into_par_iter()
            .map_init(
                || {
                    (
                        AtomWorkspace64::new(state.da, state.db),
                        vec![c64_new(0.0, 0.0); dim],
                    )
                },
                |(ws, v_buf), (pivot, lo, hi)| {
                    let lb = eval_box(pivot, &lo, &hi, ws, v_buf);
                    ChartBox {
                        pivot,
                        lo,
                        hi,
                        dim: coord_dim,
                        lb,
                    }
                },
            )
            .collect();
        for b in new_boxes {
            if b.lb >= target_e {
                pruned_min = pruned_min.min(b.lb);
            } else {
                heap.push(b);
            }
        }
    }

    let global_e_lb = match heap.peek() {
        Some(b) => b.lb.min(pruned_min),
        None => pruned_min,
    };
    let lower_val = (upper + global_e_lb).max(0.0);
    Some(ProvedBound {
        value: lower_val,
        method: "chart_cover".into(),
        statement: "nodes/al-simplex.md Statements 2 & 5; proof in nodes/al-fast.md (adaptive CP^{r-1} Lipschitz chart cover)".into(),
        uses_twirling: false,
        details: format!(
            "r={r}, boxes={boxes_evaluated}, remaining={}, e_lb={global_e_lb:.8}, time={:.3}s (checked in float64)",
            heap.len(),
            t_start.elapsed().as_secs_f64()
        ),
    })
}
