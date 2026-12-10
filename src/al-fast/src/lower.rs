//! Proved global lower bounds on E_F(rho) (Statements 5, 14, 15, 16 of nodes/al-simplex.md).
//!
//! Every bound returned by this module follows from an inequality valid for EVERY pure state
//! in the support V of rho, with conservative outward numerical margins in f64 arithmetic.
//! It NEVER uses heuristic search results as proved bounds.

use crate::atom::{entropy_from_eigs, pure_entropy_c64, AtomWorkspace64};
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
    /// Best proved bound overall (including twirling if enabled).
    pub best_proved: ProvedBound,
    /// Best proved bound without symmetry/twirling inequalities.
    pub best_proved_non_twirl: ProvedBound,
    /// All individual proved bounds evaluated.
    pub all_proved: Vec<ProvedBound>,
}

#[derive(Clone, Debug)]
pub struct LowerConfig {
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
            allow_twirling: true,
            enable_purity: true,
            enable_chart_cover: true,
            chart_max_boxes: 150_000,
            chart_time_limit_s: 1.5,
            target_gap: 1e-4,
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

/// Certify an upper bound q_cert >= lambda_max(A) for Hermitian A by checking Cholesky of (q I - A) > 0.
fn certify_lambda_max(a: &Mat<C64>) -> Option<f64> {
    let n = a.nrows();
    if n == 0 {
        return Some(0.0);
    }
    let evd = a.self_adjoint_eigen(Side::Lower).ok()?;
    let s = evd.S().column_vector();
    let lam_max = s[n - 1].re;
    let mut frob2 = 0.0;
    for j in 0..n {
        for i in 0..n {
            let v = a[(i, j)];
            frob2 += v.re * v.re + v.im * v.im;
        }
    }
    let base_eps = 1e-11 * (1.0 + frob2.sqrt());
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

    // 1. Nonnegativity: S >= 0 (Statement 14 / Part two step 3)
    all.push(ProvedBound {
        value: 0.0,
        method: "nonnegative".into(),
        statement: "Statement 14 (Part two, step 3: S >= 0)".into(),
        uses_twirling: false,
        details: "trivial S(sigma_A) >= 0".into(),
    });

    // 2. Pure state: rank r == 1
    if r == 1 {
        let dim = da * db;
        let v: Vec<C64> = (0..dim).map(|i| state.v0[(i, 0)]).collect();
        let ent = pure_entropy_c64(&v, da, db);
        let margin = 1e-12 * (s as f64).sqrt() * (s as f64 + 2.0).log2();
        all.push(ProvedBound {
            value: (ent - margin).max(0.0),
            method: "pure".into(),
            statement: "Part one step 1 (rank-1 exact ray cost)".into(),
            uses_twirling: false,
            details: format!("S(v_1) = {ent:.12}, margin = {margin:.2e}"),
        });
    }

    // 3. Witness nonnegative shift: e(W) >= -lambda_max(W) -> L = tr(W rho) - lambda_max(W)
    if let Some(w) = w_opt {
        if r <= 512 {
            if let Some(lmax) = certify_lambda_max(w) {
                let lb = upper - lmax;
                if lb > 0.0 {
                    all.push(ProvedBound {
                        value: lb,
                        method: "witness_shift".into(),
                        statement: "Statement 14 (Part two, step 3: e(W) >= -lambda_max(W))".into(),
                        uses_twirling: false,
                        details: format!("tr(W rho) - lambda_max_cert(W), lmax={lmax:.6}"),
                    });
                }
            }
        }
    }

    // 4. Conditional-entropy tangents: S(rho_A) - S(rho) and S(rho_B) - S(rho) (Statement 15, Step p15-s3)
    // Skip only when extremely huge and unlikely to help; even at d=100, r=40 it takes < 2 ms!
    if (da * db * s).saturating_mul(r) <= 400_000_000 {
        let s_rho = entropy_from_eigs(&state.lambdas, 1.0);
        let (rho_a, rho_b) = state.marginals();
        let margin_c = 1e-11 * ((da.max(db) + r) as f64).sqrt() * (s as f64 + 2.0).log2();
        if let Ok(evd_a) = rho_a.self_adjoint_eigen(Side::Lower) {
            let ea: Vec<f64> = (0..da).map(|i| evd_a.S().column_vector()[i].re.max(0.0)).collect();
            let tr_a: f64 = ea.iter().sum();
            let s_a = entropy_from_eigs(&ea, tr_a);
            let lb = (s_a - s_rho - margin_c).max(0.0);
            all.push(ProvedBound {
                value: lb,
                method: "conditional_A".into(),
                statement: "Statement 15, Step p15-s3 (S(rho_A) - S(rho))".into(),
                uses_twirling: false,
                details: format!("S(rho_A)={s_a:.9}, S(rho)={s_rho:.9}, margin={margin_c:.2e}"),
            });
        }
        if let Ok(evd_b) = rho_b.self_adjoint_eigen(Side::Lower) {
            let eb: Vec<f64> = (0..db).map(|i| evd_b.S().column_vector()[i].re.max(0.0)).collect();
            let tr_b: f64 = eb.iter().sum();
            let s_b = entropy_from_eigs(&eb, tr_b);
            let lb = (s_b - s_rho - margin_c).max(0.0);
            all.push(ProvedBound {
                value: lb,
                method: "conditional_B".into(),
                statement: "Statement 15, Step p15-s3 (S(rho_B) - S(rho))".into(),
                uses_twirling: false,
                details: format!("S(rho_B)={s_b:.9}, S(rho)={s_rho:.9}, margin={margin_c:.2e}"),
            });
        }
    }

    // 5. Singlet overlap F_Phi (standard Phi_s, plus optimal SU(2) Phi_U for 2x2)
    let fid_std = compute_standard_fidelity(state);
    let fid_lo = (fid_std - 1e-12 * (r as f64).sqrt().max(1.0)).max(0.0);

    // 5a. High-fidelity bound: S >= log2(s) - 4 s (1 - F_Phi) (Statement 15, Step p15-s1)
    let lb_fid = ((s as f64).log2() - 4.0 * (s as f64) * (1.0 - fid_lo)).max(0.0);
    if lb_fid > 0.0 {
        all.push(ProvedBound {
            value: lb_fid,
            method: "fidelity".into(),
            statement: "Statement 15, Step p15-s1 (log2(s) - 4s(1 - F_Phi))".into(),
            uses_twirling: false,
            details: format!("s={s}, F_Phi_lo={fid_lo:.10}"),
        });
    }

    // 5b. Bell-tangent bound for s == 2 (Statement 15, Step p15-s1)
    // Also optimize local unitary U in SU(2) when da == 2 && db == 2!
    if s == 2 {
        let mut best_f2 = fid_lo;
        let mut opt_note = "standard Phi_2".to_string();
        if da == 2 && db == 2 {
            if let Some(f_opt) = optimal_su2_singlet_fraction(state) {
                let f_opt_lo = (f_opt - 1e-12).max(0.0);
                if f_opt_lo > best_f2 {
                    best_f2 = f_opt_lo;
                    opt_note = "optimal SU(2)-rotated Phi_U (verified unitarity)".to_string();
                }
            }
        }
        if best_f2 > 0.5 {
            let lb_bell = (wootters_f(2.0 * best_f2 - 1.0) - 1e-12).max(0.0);
            all.push(ProvedBound {
                value: lb_bell,
                method: "bell_tangent".into(),
                statement: "Statement 15, Step p15-s1 (two-Schmidt Bell tangent F(2F_Phi - 1))".into(),
                uses_twirling: false,
                details: format!("F_lo={best_f2:.12} ({opt_note})"),
            });
        }
    }

    // 6. Purity cap & witness-enhanced N=2 boson bound on Sym^2 V (Statement 15 Step p15-s2 + Statement 5)
    // Skip if fast non-twirl bounds already closed the gap below target_gap!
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

    // 7. Twirling lower bounds (Statement 14 QED & Statement 16 Step p16-s1) - blind to symmetry!
    if cfg.allow_twirling && da == db && da >= 2 {
        let iso_lb = (isotropic_formula(da, fid_lo) - 1e-12).max(0.0);
        if iso_lb > 0.0 {
            all.push(ProvedBound {
                value: iso_lb,
                method: "isotropic_twirl".into(),
                statement: "Statement 14 QED & Statement 16, Step p16-s1 (U x U* twirl lower bound)".into(),
                uses_twirling: true,
                details: format!("d={da}, F_Phi_lo={fid_lo:.12}"),
            });
        }
        let swap_w = compute_swap_expectation(state);
        let swap_hi = (swap_w + 1e-12 * (r as f64).sqrt().max(1.0)).min(1.0);
        if swap_hi < 0.0 {
            let werner_lb = (werner_formula(swap_hi) - 1e-12).max(0.0);
            if werner_lb > 0.0 {
                all.push(ProvedBound {
                    value: werner_lb,
                    method: "werner_twirl".into(),
                    statement: "Statement 14 QED & Statement 16, Step p16-s1 (U x U twirl lower bound)".into(),
                    uses_twirling: true,
                    details: format!("d={da}, swap_mean_hi={swap_hi:.12}"),
                });
            }
        }
    }

    // 8. Adaptive branch-and-bound chart cover on CP^{r-1} for small rank (r == 2 or r == 3)
    //    when current non-twirl bound hasn't closed the gap!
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
                    // conj(vij) * vji + conj(vji) * vij = 2 Re(conj(vij) * vji)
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
    // Columns of magic basis M:
    // m0 = (1, 0, 0, 1)/sqrt(2), m1 = (0, i, i, 0)/sqrt(2),
    // m2 = (0, 1, -1, 0)/sqrt(2), m3 = (i, 0, 0, -i)/sqrt(2).
    let magic: [[C64; 4]; 4] = [
        [c64_new(s2, 0.0), c64_new(0.0, 0.0), c64_new(0.0, 0.0), c64_new(s2, 0.0)],
        [c64_new(0.0, 0.0), c64_new(0.0, s2), c64_new(0.0, s2), c64_new(0.0, 0.0)],
        [c64_new(0.0, 0.0), c64_new(s2, 0.0), c64_new(-s2, 0.0), c64_new(0.0, 0.0)],
        [c64_new(0.0, s2), c64_new(0.0, 0.0), c64_new(0.0, 0.0), c64_new(0.0, -s2)],
    ];

    // Form Re(M^H rho M) (4x4 real symmetric)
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
                // conj(m) * v
                re += m.re * v.re + m.im * v.im;
                im += m.re * v.im - m.im * v.re;
            }
            proj[a] = c64_new(re, im);
        }
        for a in 0..4 {
            for b in 0..4 {
                // Re(proj[a] * conj(proj[b]))
                rm[(a, b)] += lam * (proj[a].re * proj[b].re + proj[a].im * proj[b].im);
            }
        }
    }
    let evd = rm.self_adjoint_eigen(Side::Lower).ok()?;
    let u = evd.U();
    // Top eigenvector (column 3)
    let mut phi = [c64_new(0.0, 0.0); 4];
    for a in 0..4 {
        let r_a = u[(a, 3)];
        for i in 0..4 {
            phi[i].re += r_a * magic[a][i].re;
            phi[i].im += r_a * magic[a][i].im;
        }
    }
    // Verify phi is genuinely maximally entangled (sigma_A == I_2/2 within 1e-13)
    let p00 = phi[0].norm_sqr() + phi[1].norm_sqr();
    let p11 = phi[2].norm_sqr() + phi[3].norm_sqr();
    let p01 = phi[0] * phi[2].conj() + phi[1] * phi[3].conj();
    if (p00 - 0.5).abs() > 1e-12 || (p11 - 0.5).abs() > 1e-12 || p01.norm() > 1e-12 {
        return None;
    }
    // Compute exact overlap <phi | rho | phi>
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

    // Reshape each support vector v_k into A_k (s x l)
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

    // Precompute B_{k, i} = A_k A_i^H (s x s) for all k, i in 0..r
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

    // T(i, j, k, l) = tr(B_{k, i} * B_{l, j}) = sum_{a, c} B_{k, i}[c, a] * B_{l, j}[a, c]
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

    // Orthonormal basis of Sym^2 V: pairs (i, j) with i <= j
    let mut pairs = Vec::with_capacity(r * (r + 1) / 2);
    for i in 0..r {
        for j in i..r {
            pairs.push((i, j));
        }
    }
    let d2 = pairs.len();
    let s2 = std::f64::consts::FRAC_1_SQRT_2;

    // Assemble Hermitian matrix M_SA on Sym^2 V in parallel by rows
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
                    // <e_ii | S_A | (v_k v_l + v_l v_k)/sqrt(2)> = sqrt(2) T(i,i,k,l)
                    let t = t_elem(i, i, k, ll);
                    c64_new(t.re * std::f64::consts::SQRT_2, t.im * std::f64::consts::SQRT_2)
                } else if k == ll {
                    let t = t_elem(i, j, k, k);
                    c64_new(t.re * std::f64::consts::SQRT_2, t.im * std::f64::consts::SQRT_2)
                } else {
                    // 1/2 (T(i,j,k,l) + T(i,j,l,k) + T(j,i,k,l) + T(j,i,l,k)) = T(i,j,k,l) + T(i,j,l,k)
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

    let q_cert = certify_lambda_max(&m_sa);
    let pure_bound = q_cert.and_then(|q| {
        if q > 0.0 && q < 1.0 {
            let lb = (-q.log2()).max(0.0);
            Some(ProvedBound {
                value: lb,
                method: "purity".into(),
                statement: "Statement 15, Step p15-s2 (Sym^2 V swap purity cap -log2(q))".into(),
                uses_twirling: false,
                details: format!("dim(Sym^2 V)={d2}, q_cert={q:.10}"),
            })
        } else {
            None
        }
    });

    // Witness-enhanced N=2 bound:
    // For any alpha >= 0 and q0 > 0:
    //   S(sigma_A(z)) - alpha <z|W|z> >= -log2(q0) + 1/ln(2) - lambda_max((1/(q0 ln 2)) M_SA + alpha M_W)
    // => E_F(rho) >= alpha tr(W rho) - log2(q0) + 1/ln(2) - lambda_max_cert(...)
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

        // Quick 2D search over alpha in {0.25, 0.5, 0.75, 1.0} and log-spaced q0 in [1/s, 1.0]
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
        for &alpha in &[0.15, 0.35, 0.6, 0.85, 1.0] {
            for &q0 in &q_grid {
                if let Some(v) = eval_pair(alpha, q0, &mut comb) {
                    if v > best_val {
                        best_val = v;
                        best_params = (alpha, q0);
                    }
                }
            }
        }
        // Local Nelder-Mead / coordinate polish around best (alpha, q0)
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
        // Rigorously certify lambda_max at the best (ba, bq) via Cholesky!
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
            certify_lambda_max(&comb).and_then(|lmax_cert| {
                let lb = (ba * upper - bq.log2() + INV_LN2 - lmax_cert - 1e-12).max(0.0);
                if lb > 0.0 {
                    Some(ProvedBound {
                        value: lb,
                        method: "purity_witness".into(),
                        statement: "Statements 5 & 15 (N=2 Sym^2 V linearized Renyi-2 + witness W)".into(),
                        uses_twirling: false,
                        details: format!("dim(Sym^2 V)={d2}, alpha={ba:.4}, q0={bq:.5}, lmax_cert={lmax_cert:.8}"),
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

/// Box in a complex chart of CP^{r-1} for adaptive branch-and-bound certification (Statement 5).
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
    // Min-heap on `lb` (smallest lb popped first)
    fn cmp(&self, other: &Self) -> Ordering {
        other.lb.total_cmp(&self.lb)
    }
}

/// Adaptive branch-and-bound certified chart covering of CP^{r-1} (Statement 5 + Statement 2)
/// for r = 2 (2D) or r = 3 (4D). Always returns a rigorous global lower bound across all charts.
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
    let ent_lip = 3.0 * (2.0 * (s as f64)).sqrt();

    // Certify lambda_min and lambda_max of W to bound spread(W) rigorously
    let evd = w.self_adjoint_eigen(Side::Lower).ok()?;
    let evs = evd.S().column_vector();
    let w_min = evs[0].re - 1e-11;
    let w_max = evs[r - 1].re + 1e-11;
    let w_spread = (w_max - w_min).max(0.0);

    let eval_box = |pivot: usize, lo: &[f64; 4], hi: &[f64; 4], ws: &mut AtomWorkspace64, v_buf: &mut [C64]| -> f64 {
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
        // Distance bound from Statement 5 Step p5-s1: d(P_u, P_v) <= ||u - v|| / ||u||
        let radius = (r2_half.sqrt() / min_u2.sqrt()).min(1.0);

        // Build unnormalized coordinate vector z in C^r with z[pivot] = 1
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

        // Compute ambient vector v = V0 * z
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

        // y_W(z) = z^H W z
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

        // Rigorous box lower bound:
        // S(u) >= max(0, ent - ent_lip * radius)
        // y_W(u) <= min(w_max, y_w + w_spread * radius)
        // Subtract 1e-11 rounding safety margin
        let ent_lo = (ent - ent_lip * radius).max(0.0);
        let yw_hi = (y_w + w_spread * radius).min(w_max);
        ent_lo - yw_hi - 1e-11
    };

    // Initialize heap with a coarse initial grid across all r charts (4x4 for r=2, 2^4 for r=3)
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
            || (AtomWorkspace64::new(state.da, state.db), vec![c64_new(0.0, 0.0); dim]),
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
        // Pop up to batch_size worst boxes and split each along its longest axis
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
                || (AtomWorkspace64::new(state.da, state.db), vec![c64_new(0.0, 0.0); dim]),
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
        statement: "Statement 5 & Statement 2 (adaptive CP^{r-1} Lipschitz chart cover)".into(),
        uses_twirling: false,
        details: format!(
            "r={r}, boxes={boxes_evaluated}, remaining={}, e_lb={global_e_lb:.8}, time={:.3}s",
            heap.len(),
            t_start.elapsed().as_secs_f64()
        ),
    })
}
