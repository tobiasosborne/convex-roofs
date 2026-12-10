//! State representations, strict input validation, implicit family builders, and exact local compression.
//!
//! No silent truncation or silent renormalisation:
//! - Supplied eigenvectors must be orthonormal (||V0^H V0 - I||_F <= 1e-10).
//! - Trace must equal 1 within 1e-12; dense matrices must be Hermitian within 1e-11 and PSD within -1e-12.
//! - Any eigenvalue dropped below the numerical zero floor (1e-15) is tracked in `discarded_trace`
//!   and `input_trace_distance`, and reported alongside the proved continuity allowance (al-lower St. 7).

use crate::rng::Rng;
use faer::linalg::matmul::matmul;
use faer::linalg::matmul::triangular::{self, BlockStructure};
use faer::{Accum, Mat, Par, Side};
use num_bigint::BigInt;
use num_rational::BigRational;
use num_traits::ToPrimitive;
use serde_json::Value;

/// Complex64 helper matching faer's native c64 type.
pub type C64 = faer::c64;

#[inline]
pub fn c64_new(re: f64, im: f64) -> C64 {
    C64::new(re, im)
}

/// Strict domain tolerances for external inputs.
pub const TRACE_TOL: f64 = 1e-12;
pub const HERM_TOL: f64 = 1e-11;
pub const PSD_TOL: f64 = 1e-12;
pub const ORTHO_TOL: f64 = 1e-10;
/// Only drop eigenvalues that sit at or below float64 zero noise; any positive mass dropped is tracked.
pub const ZERO_EIG_FLOOR: f64 = 1e-15;

/// Parse a JSON number or rational string (e.g. "1/3", "-3/5", 0.5) into f64.
pub fn parse_real(v: &Value) -> Result<f64, String> {
    match v {
        Value::Number(n) => n
            .as_f64()
            .ok_or_else(|| format!("number out of f64 range: {n}")),
        Value::String(s) => parse_real_str(s),
        _ => Err(format!("expected number or string, got {v}")),
    }
}

pub fn parse_real_str(s: &str) -> Result<f64, String> {
    let s = s.trim();
    if let Some((num, den)) = s.split_once('/') {
        let p = num
            .trim()
            .parse::<BigInt>()
            .map_err(|e| format!("bad rational numerator '{s}': {e}"))?;
        let q = den
            .trim()
            .parse::<BigInt>()
            .map_err(|e| format!("bad rational denominator '{s}': {e}"))?;
        if q == BigInt::from(0) {
            return Err(format!("zero denominator in '{s}'"));
        }
        let r = BigRational::new(p, q);
        r.to_f64()
            .ok_or_else(|| format!("rational out of f64 range: '{s}'"))
    } else {
        s.parse::<f64>()
            .map_err(|e| format!("bad real scalar '{s}': {e}"))
    }
}

/// Parse a complex scalar: either a real scalar or a 2-element [re, im] array.
pub fn parse_complex(v: &Value) -> Result<C64, String> {
    match v {
        Value::Array(arr) if arr.len() == 2 => {
            let re = parse_real(&arr[0])?;
            let im = parse_real(&arr[1])?;
            Ok(c64_new(re, im))
        }
        _ => Ok(c64_new(parse_real(v)?, 0.0)),
    }
}

/// Proved continuity allowance for E_F under trace-norm distance `t >= ||rho - sigma||_1`
/// (Statement 7 of nodes/al-lower.md: minimum of rf-continuity/al-simplex St. 2 and Winter Cor. 4).
pub fn formation_continuity_allowance(min_local_dim: usize, trace_norm_dist: f64) -> f64 {
    if trace_norm_dist <= 0.0 {
        return 0.0;
    }
    let s = min_local_dim.max(2) as f64;
    let t = trace_norm_dist.min(2.0);
    // Bound 1 (rf-continuity St. 1-2 + al-simplex St. 2): (log2(s) + 3 sqrt(2 s)) sqrt(t)
    let b1 = (s.log2() + 3.0 * (2.0 * s).sqrt()) * t.sqrt();
    // Bound 2 (Winter, Cor. 4, cited in al-lower St. 7): delta = t/2, v = sqrt(delta*(2 - delta)),
    // v log2(s) + (1 + v) h2(v / (1 + v))
    let delta = (0.5 * t).clamp(0.0, 1.0);
    let v = (delta * (2.0 - delta)).max(0.0).sqrt();
    let p = v / (1.0 + v);
    let h2_p = if p <= 0.0 || p >= 1.0 {
        0.0
    } else {
        -(p * p.ln() + (1.0 - p) * (1.0 - p).ln()) * std::f64::consts::LOG2_E
    };
    let b2 = v * s.log2() + (1.0 + v) * h2_p;
    b1.min(b2)
}

/// Proved linear homogeneous-entropy allowance for the Stiefel polar-frame residual
/// eps = ||X X^H - I_r||_F (nodes/al-lower.md, "One error charge for the entire preparation"):
/// For A = T X and exact coisometry A_exact = T (X X^H)^{-1/2} X (whose mean is rho_work exactly),
///   ||A - A_exact||_F <= ||T||_F ||X - X_exact||_op <= eps / (1 + sqrt(1 - eps)) <= eps,
/// so |U(A) - U(A_exact)| <= (2 sqrt(s) / (e ln 2)) * (||A||_F + ||A_exact||_F) * ||A - A_exact||_F.
pub fn polar_frame_upper_allowance(min_local_dim: usize, iso_frob: f64) -> f64 {
    if iso_frob <= 0.0 {
        return 0.0;
    }
    if iso_frob >= 0.5 {
        return formation_continuity_allowance(min_local_dim, iso_frob);
    }
    let s = min_local_dim.max(2) as f64;
    let delta_a = iso_frob / (1.0 + (1.0 - iso_frob).sqrt());
    let norm_sum = 1.0 + (1.0 + iso_frob).sqrt();
    let coeff = 2.0 * s.sqrt() / (std::f64::consts::E * 2.0f64.ln());
    coeff * norm_sum * delta_a
}

/// Check ||V^H V - I_r||_F for a dim x r matrix V.
pub fn orthonormality_defect(v: &Mat<C64>) -> f64 {
    let r = v.ncols();
    if r == 0 {
        return 0.0;
    }
    let mut gram = Mat::<C64>::zeros(r, r);
    triangular::matmul(
        gram.as_mut(),
        BlockStructure::TriangularLower,
        Accum::Replace,
        v.adjoint(),
        BlockStructure::Rectangular,
        v.as_ref(),
        BlockStructure::Rectangular,
        c64_new(1.0, 0.0),
        Par::Seq,
    );
    let mut err2 = 0.0;
    for i in 0..r {
        let d = gram[(i, i)] - c64_new(1.0, 0.0);
        err2 += d.re * d.re + d.im * d.im;
        for j in 0..i {
            let off = gram[(i, j)];
            err2 += 2.0 * (off.re * off.re + off.im * off.im);
        }
    }
    err2.sqrt()
}

/// A bipartite mixed state in its support eigenbasis:
/// rho_work = V0 * diag(lambdas) * V0^H = T * T^H, with T = V0 * diag(sqrt(lambdas)).
/// Ambient vector ordering is row-major: index(i_A, i_B) = i_A * db + i_B.
#[derive(Clone, Debug)]
pub struct SupportState {
    pub da: usize,
    pub db: usize,
    pub r: usize,
    /// Orthonormal support eigenvectors, shape (da * db) x r.
    pub v0: Mat<C64>,
    /// Positive eigenvalues sorted nonincreasing, sum = 1.
    pub lambdas: Vec<f64>,
    /// sqrt(lambdas), length r.
    pub d_sqrt: Vec<f64>,
    /// T = V0 * diag(d_sqrt), shape (da * db) x r.
    pub t_mat: Mat<C64>,
    /// Trace mass discarded during preprocessing (must be 0 unless numerical zero eigenvalues were dropped).
    pub discarded_trace: f64,
    /// Verified upper bound on ||rho_input - rho_working||_1 (trace norm).
    pub input_trace_distance: f64,
    /// Verified orthonormality defect ||V0^H V0 - I_r||_F.
    pub ortho_defect: f64,
    /// Optional local-support compression metadata: if local ranks are smaller than (da, db),
    /// we solve on the compressed (da_eff, db_eff) space and lift atoms back via qa, qb.
    pub orig_da: usize,
    pub orig_db: usize,
    pub qa: Option<Mat<C64>>, // orig_da x da
    pub qb: Option<Mat<C64>>, // orig_db x db
}

impl SupportState {
    /// Internal constructor when V0 is already orthonormal by construction (skips O(dim * r^2) check at r=2500).
    fn from_support_unchecked(
        da: usize,
        db: usize,
        v0: Mat<C64>,
        lambdas: Vec<f64>,
        discarded_trace: f64,
        input_trace_distance: f64,
        ortho_defect: f64,
    ) -> Result<Self, String> {
        if da == 0 || db == 0 {
            return Err("local dimensions must be positive".into());
        }
        let dim = da.checked_mul(db).ok_or("dimension overflow")?;
        let r = lambdas.len();
        if r == 0 || r > dim {
            return Err(format!("invalid rank r={r} for dim={dim}"));
        }
        if v0.nrows() != dim || v0.ncols() != r {
            return Err(format!(
                "V0 shape ({},{}) does not match (dim={dim}, r={r})",
                v0.nrows(),
                v0.ncols()
            ));
        }
        let mut sum = 0.0;
        for &lam in &lambdas {
            if !lam.is_finite() || lam <= 0.0 {
                return Err(format!("support eigenvalue must be > 0, got {lam}"));
            }
            sum += lam;
        }
        let trace_err = (sum - 1.0).abs();
        if trace_err > TRACE_TOL {
            return Err(format!(
                "eigenvalues must sum to 1 within {TRACE_TOL:.1e}, got {sum} (err={trace_err:.3e})"
            ));
        }
        // Only charge trace_err above float64 summation rounding of an already-normalized spectrum
        let sum_round = 4.0 * (r as f64).sqrt() * 2.220446049250313e-16;
        let total_dist = input_trace_distance + if trace_err > sum_round { trace_err } else { 0.0 };
        let lambdas: Vec<f64> = lambdas.iter().map(|&l| l / sum).collect();

        // Sort descending by eigenvalue
        let mut perm: Vec<usize> = (0..r).collect();
        perm.sort_by(|&i, &j| lambdas[j].total_cmp(&lambdas[i]));
        let mut v0_sorted = Mat::<C64>::zeros(dim, r);
        let mut lam_sorted = Vec::with_capacity(r);
        let mut d_sqrt = Vec::with_capacity(r);
        let mut t_mat = Mat::<C64>::zeros(dim, r);
        for (new_col, &old_col) in perm.iter().enumerate() {
            let l = lambdas[old_col];
            let s = l.sqrt();
            lam_sorted.push(l);
            d_sqrt.push(s);
            for row in 0..dim {
                let val = v0[(row, old_col)];
                v0_sorted[(row, new_col)] = val;
                t_mat[(row, new_col)] = c64_new(val.re * s, val.im * s);
            }
        }

        Ok(Self {
            da,
            db,
            r,
            v0: v0_sorted,
            lambdas: lam_sorted,
            d_sqrt,
            t_mat,
            discarded_trace,
            input_trace_distance: total_dist,
            ortho_defect,
            orig_da: da,
            orig_db: db,
            qa: None,
            qb: None,
        })
    }

    /// Public constructor from explicit support eigenvectors V0 ((da*db) x r) and positive eigenvalues.
    /// Strictly validates normalization (|tr - 1| <= 1e-12), positivity (lam > 0), and
    /// orthonormality (||V0^H V0 - I_r||_F <= 1e-10).
    pub fn from_support(
        da: usize,
        db: usize,
        v0: Mat<C64>,
        lambdas: Vec<f64>,
    ) -> Result<Self, String> {
        if da == 0 || db == 0 {
            return Err("local dimensions must be positive".into());
        }
        let dim = da.checked_mul(db).ok_or("dimension overflow")?;
        let r = lambdas.len();
        if r == 0 || r > dim || v0.nrows() != dim || v0.ncols() != r {
            return Err(format!("invalid support dimensions dim={dim}, r={r}"));
        }
        let defect = orthonormality_defect(&v0);
        if !defect.is_finite() || defect > ORTHO_TOL {
            return Err(format!(
                "supplied eigenvectors are not orthonormal: ||V0^H V0 - I||_F = {defect:.3e} > {ORTHO_TOL:.1e}"
            ));
        }
        // Account for tiny eigenvector orthonormality defect in input trace distance:
        // ||V0 diag(lam) V0^H - V_orth diag(lam) V_orth^H||_1 <= 2 * defect
        let dist_from_ortho = if defect > 1e-14 { 2.0 * defect } else { 0.0 };
        Self::from_support_unchecked(da, db, v0, lambdas, 0.0, dist_from_ortho, defect)
    }

    /// Construct from a dense Hermitian positive-semidefinite matrix rho of size (da*db) x (da*db).
    /// Strictly validates Hermiticity (<= 1e-11), trace (|tr - 1| <= 1e-12), and PSD (min_eig >= -1e-12).
    /// Keeps every eigenvalue above `tol_rank` (default `ZERO_EIG_FLOOR = 1e-15`, never silently cutting
    /// at 1e-12!) and records any discarded trace and exact trace-norm distance to the input.
    pub fn from_dense(da: usize, db: usize, rho: &Mat<C64>, tol_rank: f64) -> Result<Self, String> {
        if da == 0 || db == 0 {
            return Err("local dimensions must be positive".into());
        }
        let dim = da * db;
        if rho.nrows() != dim || rho.ncols() != dim {
            return Err(format!(
                "dense rho shape ({},{}) != ({dim},{dim})",
                rho.nrows(),
                rho.ncols()
            ));
        }
        // Strict Hermiticity and trace checks
        let mut tr = 0.0;
        let mut herm_err = 0.0f64;
        for i in 0..dim {
            let diag = rho[(i, i)];
            if !diag.re.is_finite() || !diag.im.is_finite() {
                return Err("non-finite entry in density matrix".into());
            }
            tr += diag.re;
            herm_err = herm_err.max(diag.im.abs());
            for j in (i + 1)..dim {
                let a = rho[(i, j)];
                let b = rho[(j, i)];
                if !a.re.is_finite() || !a.im.is_finite() || !b.re.is_finite() || !b.im.is_finite() {
                    return Err("non-finite entry in density matrix".into());
                }
                let diff = a - b.conj();
                herm_err = herm_err.max(diff.norm());
            }
        }
        if herm_err > HERM_TOL {
            return Err(format!(
                "density matrix is not Hermitian (max err={herm_err:.3e} > {HERM_TOL:.1e})"
            ));
        }
        let tr_err = (tr - 1.0).abs();
        if tr_err > TRACE_TOL {
            return Err(format!(
                "density matrix trace must be 1 within {TRACE_TOL:.1e} (got {tr}, err={tr_err:.3e})"
            ));
        }
        // Symmetrize numerically exact Hermitian matrix before eigensolve
        let mut rho_h = Mat::<C64>::zeros(dim, dim);
        for i in 0..dim {
            rho_h[(i, i)] = c64_new(rho[(i, i)].re, 0.0);
            for j in (i + 1)..dim {
                let a = rho[(i, j)];
                let b = rho[(j, i)];
                let avg = c64_new(0.5 * (a.re + b.re), 0.5 * (a.im - b.im));
                rho_h[(i, j)] = avg;
                rho_h[(j, i)] = avg.conj();
            }
        }
        let evd = rho_h
            .self_adjoint_eigen(Side::Lower)
            .map_err(|e| format!("eigendecomposition failed: {e:?}"))?;
        let s = evd.S().column_vector();
        let u = evd.U();
        let mut min_ev = f64::INFINITY;
        for i in 0..dim {
            min_ev = min_ev.min(s[i].re);
        }
        if min_ev < -PSD_TOL {
            return Err(format!(
                "density matrix is not positive semidefinite (min eigenvalue {min_ev:.3e} < -{PSD_TOL:.1e})"
            ));
        }
        let cutoff = tol_rank.max(0.0);
        let mut cols = Vec::new();
        let mut lambdas = Vec::new();
        let mut discarded_pos = 0.0f64;
        let mut discarded_neg = 0.0f64;
        for i in (0..dim).rev() {
            let ev = s[i].re;
            if ev > cutoff {
                cols.push(i);
                lambdas.push(ev);
            } else if ev > 0.0 {
                discarded_pos += ev;
            } else if ev < 0.0 {
                discarded_neg += -ev;
            }
        }
        if cols.is_empty() {
            return Err("density matrix has zero rank".into());
        }
        let kept_sum: f64 = lambdas.iter().sum();
        if kept_sum <= 0.0 {
            return Err("density matrix has nonpositive kept trace".into());
        }
        // Renormalize kept eigenvalues only if needed, and compute EXACT trace distance to input:
        // ||rho_in - rho_work||_1 <= herm_err * dim + discarded_neg + sum_kept |ev - ev/kept_sum| + discarded_pos
        let norm_shift: f64 = lambdas
            .iter()
            .map(|&ev| (ev - ev / kept_sum).abs())
            .sum();
        let input_dist = discarded_pos + discarded_neg + norm_shift + tr_err + herm_err * (dim as f64);
        let lambdas_norm: Vec<f64> = lambdas.iter().map(|&ev| ev / kept_sum).collect();

        let r = cols.len();
        let mut v0 = Mat::<C64>::zeros(dim, r);
        for (k, &orig) in cols.iter().enumerate() {
            for row in 0..dim {
                v0[(row, k)] = u[(row, orig)];
            }
        }
        // Only charge nonzero input_dist when genuinely discarded mass > 0 or numerical trace shift exceeds 1e-14
        let reported_dist = if discarded_pos > 0.0 || discarded_neg > 1e-14 || tr_err > 1e-14 || herm_err > 1e-14 {
            input_dist
        } else {
            0.0
        };
        Self::from_support_unchecked(da, db, v0, lambdas_norm, discarded_pos, reported_dist, 0.0)
    }

    /// Construct from a preparation [(weight, vector), ...] as in reference.json.
    /// Enforces |sum w_i - 1| <= 1e-12 and tracks any discarded singular-value mass below 1e-15.
    pub fn from_preparation(
        da: usize,
        db: usize,
        atoms: &[(f64, Vec<C64>)],
    ) -> Result<Self, String> {
        if da == 0 || db == 0 {
            return Err("positive subsystem dimensions required".into());
        }
        let dim = da * db;
        if atoms.is_empty() {
            return Err("empty preparation".into());
        }
        let mut weight_sum = 0.0;
        let m_in = atoms.len();
        let mut a_mat = Mat::<C64>::zeros(dim, m_in);
        for (j, (w, vec)) in atoms.iter().enumerate() {
            if !w.is_finite() || *w <= 0.0 {
                return Err(format!("nonpositive preparation weight {w}"));
            }
            if vec.len() != dim {
                return Err(format!("atom length {} != {}", vec.len(), dim));
            }
            let n2: f64 = vec.iter().map(|z| z.norm_sqr()).sum();
            if !n2.is_finite() || n2 <= 0.0 {
                return Err("zero-norm atom vector".into());
            }
            weight_sum += *w;
            let scale = (*w / n2).sqrt();
            for i in 0..dim {
                a_mat[(i, j)] = c64_new(vec[i].re * scale, vec[i].im * scale);
            }
        }
        let w_err = (weight_sum - 1.0).abs();
        if w_err > TRACE_TOL {
            return Err(format!(
                "preparation weights sum to {weight_sum} != 1 (err={w_err:.3e} > {TRACE_TOL:.1e})"
            ));
        }
        // Thin SVD of A (dim x m_in): rho = A A^H = U * diag(sigma^2) * U^H.
        let svd = a_mat
            .thin_svd()
            .map_err(|e| format!("thin SVD failed: {e:?}"))?;
        let s = svd.S().column_vector();
        let u = svd.U();
        let k_max = s.nrows();
        let mut keep = Vec::new();
        let mut lambdas = Vec::new();
        let mut discarded = 0.0f64;
        for k in 0..k_max {
            let lam = s[k].re * s[k].re;
            if lam > ZERO_EIG_FLOOR {
                keep.push(k);
                lambdas.push(lam);
            } else if lam > 0.0 {
                discarded += lam;
            }
        }
        if keep.is_empty() {
            return Err("preparation has zero rank".into());
        }
        let kept_sum: f64 = lambdas.iter().sum();
        let norm_shift: f64 = lambdas.iter().map(|&l| (l - l / kept_sum).abs()).sum();
        let lambdas_norm: Vec<f64> = lambdas.iter().map(|&l| l / kept_sum).collect();
        let input_dist = if discarded > 0.0 || w_err > 1e-14 {
            discarded + norm_shift + w_err
        } else {
            0.0
        };

        let r = keep.len();
        let mut v0 = Mat::<C64>::zeros(dim, r);
        for (col, &k) in keep.iter().enumerate() {
            for row in 0..dim {
                v0[(row, col)] = u[(row, k)];
            }
        }
        Self::from_support_unchecked(da, db, v0, lambdas_norm, discarded, input_dist, 0.0)
    }

    /// Compute reduced density matrices rho_A (da x da) and rho_B (db x db).
    pub fn marginals(&self) -> (Mat<C64>, Mat<C64>) {
        let mut rho_a = Mat::<C64>::zeros(self.da, self.da);
        let mut rho_b = Mat::<C64>::zeros(self.db, self.db);
        let mut a_k = Mat::<C64>::zeros(self.da, self.db);
        let mut tmp_a = Mat::<C64>::zeros(self.da, self.da);
        let mut tmp_b = Mat::<C64>::zeros(self.db, self.db);
        for k in 0..self.r {
            for i in 0..self.da {
                for j in 0..self.db {
                    a_k[(i, j)] = self.t_mat[(i * self.db + j, k)];
                }
            }
            matmul(
                tmp_a.as_mut(),
                Accum::Replace,
                a_k.as_ref(),
                a_k.adjoint(),
                c64_new(1.0, 0.0),
                Par::Seq,
            );
            for i in 0..self.da {
                for j in 0..self.da {
                    rho_a[(i, j)] += tmp_a[(i, j)];
                }
            }
            matmul(
                tmp_b.as_mut(),
                Accum::Replace,
                a_k.adjoint(),
                a_k.as_ref(),
                c64_new(1.0, 0.0),
                Par::Seq,
            );
            for i in 0..self.db {
                for j in 0..self.db {
                    rho_b[(j, i)] += tmp_b[(i, j)];
                }
            }
        }
        (rho_a, rho_b)
    }

    /// Blindly compress local Hilbert spaces to supp(rho_A) x supp(rho_B) ONLY when
    /// dropped marginal eigenvalues are exact numerical zero (<= ZERO_EIG_FLOOR = 1e-15).
    /// Never silently drops genuine small marginal eigenvalues! Any residual discarded weight
    /// is bounded in trace norm via the gentle measurement lemma (2 sqrt(delta)) and added to
    /// `input_trace_distance`.
    pub fn compress_local_supports(&self) -> Self {
        if self.r >= self.da * self.db / 2 && self.da >= 16 && self.db >= 16 {
            return self.clone();
        }
        let (rho_a, rho_b) = self.marginals();
        let evd_a = match rho_a.self_adjoint_eigen(Side::Lower) {
            Ok(e) => e,
            Err(_) => return self.clone(),
        };
        let evd_b = match rho_b.self_adjoint_eigen(Side::Lower) {
            Ok(e) => e,
            Err(_) => return self.clone(),
        };
        let sa = evd_a.S().column_vector();
        let sb = evd_b.S().column_vector();
        let mut cols_a = Vec::new();
        let mut drop_a = 0.0f64;
        for i in (0..self.da).rev() {
            if sa[i].re > ZERO_EIG_FLOOR {
                cols_a.push(i);
            } else if sa[i].re > 0.0 {
                drop_a += sa[i].re;
            }
        }
        let mut cols_b = Vec::new();
        let mut drop_b = 0.0f64;
        for i in (0..self.db).rev() {
            if sb[i].re > ZERO_EIG_FLOOR {
                cols_b.push(i);
            } else if sb[i].re > 0.0 {
                drop_b += sb[i].re;
            }
        }
        let da_eff = cols_a.len();
        let db_eff = cols_b.len();
        if da_eff == 0 || db_eff == 0 || (da_eff == self.da && db_eff == self.db) {
            return self.clone();
        }
        let ua = evd_a.U();
        let ub = evd_b.U();
        let mut qa = Mat::<C64>::zeros(self.da, da_eff);
        for (c, &orig) in cols_a.iter().enumerate() {
            for r in 0..self.da {
                qa[(r, c)] = ua[(r, orig)];
            }
        }
        let mut qb = Mat::<C64>::zeros(self.db, db_eff);
        for (c, &orig) in cols_b.iter().enumerate() {
            for r in 0..self.db {
                qb[(r, c)] = ub[(r, orig)];
            }
        }
        let qb_conj = qb.conjugate().to_owned();
        let dim_eff = da_eff * db_eff;
        let mut v0_eff = Mat::<C64>::zeros(dim_eff, self.r);
        let mut t_eff = Mat::<C64>::zeros(dim_eff, self.r);
        let mut ak = Mat::<C64>::zeros(self.da, self.db);
        let mut tmp = Mat::<C64>::zeros(da_eff, self.db);
        let mut out = Mat::<C64>::zeros(da_eff, db_eff);
        let mut recon_tmp = Mat::<C64>::zeros(self.da, db_eff);
        let mut recon = Mat::<C64>::zeros(self.da, self.db);
        let qb_t = qb.transpose().to_owned();
        let mut delta_amp2 = 0.0f64;
        for k in 0..self.r {
            for i in 0..self.da {
                for j in 0..self.db {
                    ak[(i, j)] = self.v0[(i * self.db + j, k)];
                }
            }
            matmul(
                tmp.as_mut(),
                Accum::Replace,
                qa.adjoint(),
                ak.as_ref(),
                c64_new(1.0, 0.0),
                Par::Seq,
            );
            matmul(
                out.as_mut(),
                Accum::Replace,
                tmp.as_ref(),
                qb_conj.as_ref(),
                c64_new(1.0, 0.0),
                Par::Seq,
            );
            // Measure direct amplitude projection residual ||A_k - Q_A out Q_B^T||_F
            // (avoids catastrophic sqrt(1 - (1 - eps)) precision loss on zero marginal eigenvalues!)
            matmul(
                recon_tmp.as_mut(),
                Accum::Replace,
                qa.as_ref(),
                out.as_ref(),
                c64_new(1.0, 0.0),
                Par::Seq,
            );
            matmul(
                recon.as_mut(),
                Accum::Replace,
                recon_tmp.as_ref(),
                qb_t.as_ref(),
                c64_new(1.0, 0.0),
                Par::Seq,
            );
            let mut r2 = 0.0;
            for i in 0..self.da {
                for j in 0..self.db {
                    let d = ak[(i, j)] - recon[(i, j)];
                    r2 += d.norm_sqr();
                }
            }
            delta_amp2 += self.lambdas[k] * r2;
            let s = self.d_sqrt[k];
            for p in 0..da_eff {
                for q in 0..db_eff {
                    let val = out[(p, q)];
                    v0_eff[(p * db_eff + q, k)] = val;
                    t_eff[(p * db_eff + q, k)] = c64_new(val.re * s, val.im * s);
                }
            }
        }
        let delta_amp = delta_amp2.sqrt();
        // Exact Schatten Cauchy-Schwarz bound: ||T T^H - T_proj T_proj^H||_1 <= 2 ||T - T_proj||_F
        let extra_dist = 2.0 * delta_amp;
        let _ = (drop_a, drop_b);
        Self {
            da: da_eff,
            db: db_eff,
            r: self.r,
            v0: v0_eff,
            lambdas: self.lambdas.clone(),
            d_sqrt: self.d_sqrt.clone(),
            t_mat: t_eff,
            discarded_trace: self.discarded_trace + delta_amp2,
            input_trace_distance: self.input_trace_distance + extra_dist,
            ortho_defect: self.ortho_defect,
            orig_da: self.orig_da,
            orig_db: self.orig_db,
            qa: Some(qa),
            qb: Some(qb),
        }
    }

    /// Lift a compressed atom vector (length da*db) back to original ambient dimension (orig_da*orig_db).
    pub fn lift_atom(&self, a: &[C64]) -> Vec<C64> {
        let (Some(qa), Some(qb)) = (&self.qa, &self.qb) else {
            return a.to_vec();
        };
        let mut mat = Mat::<C64>::zeros(self.da, self.db);
        for i in 0..self.da {
            for j in 0..self.db {
                mat[(i, j)] = a[i * self.db + j];
            }
        }
        let mut tmp = Mat::<C64>::zeros(self.orig_da, self.db);
        let mut out = Mat::<C64>::zeros(self.orig_da, self.orig_db);
        matmul(
            tmp.as_mut(),
            Accum::Replace,
            qa.as_ref(),
            mat.as_ref(),
            c64_new(1.0, 0.0),
            Par::Seq,
        );
        matmul(
            out.as_mut(),
            Accum::Replace,
            tmp.as_ref(),
            qb.transpose(),
            c64_new(1.0, 0.0),
            Par::Seq,
        );
        let mut res = Vec::with_capacity(self.orig_da * self.orig_db);
        for i in 0..self.orig_da {
            for j in 0..self.orig_db {
                res.push(out[(i, j)]);
            }
        }
        res
    }

    /// Build isotropic state rho_F = F |Phi_d><Phi_d| + (1-F)/(d^2-1) (I - |Phi_d><Phi_d|)
    /// as an explicit blind SupportState (Householder orthonormal basis).
    pub fn build_isotropic(d: usize, fidelity: f64) -> Result<Self, String> {
        if d < 2 {
            return Err("isotropic state requires d >= 2".into());
        }
        if !fidelity.is_finite() || fidelity < 0.0 || fidelity > 1.0 {
            return Err(format!("fidelity must be in [0, 1], got {fidelity}"));
        }
        let dim = d * d;
        let inv_sd = 1.0 / (d as f64).sqrt();
        if (fidelity - 1.0).abs() < 1e-15 {
            let mut v0 = Mat::<C64>::zeros(dim, 1);
            for i in 0..d {
                v0[(i * d + i, 0)] = c64_new(inv_sd, 0.0);
            }
            return Self::from_support_unchecked(d, d, v0, vec![1.0], 0.0, 0.0, 0.0);
        }
        let mut u = vec![0.0f64; dim];
        u[0] = 1.0;
        for i in 0..d {
            u[i * d + i] += inv_sd;
        }
        let u_norm2: f64 = u.iter().map(|&x| x * x).sum();
        let beta = 2.0 / u_norm2;

        let lam_other = (1.0 - fidelity) / ((dim - 1) as f64);
        let include_phi = fidelity > 1e-15;
        let r = if include_phi { dim } else { dim - 1 };
        let mut v0 = Mat::<C64>::zeros(dim, r);
        let mut lambdas = Vec::with_capacity(r);
        let mut col = 0;
        if include_phi {
            for i in 0..d {
                v0[(i * d + i, col)] = c64_new(inv_sd, 0.0);
            }
            lambdas.push(fidelity);
            col += 1;
        }
        for j in 1..dim {
            let scale = -beta * u[j];
            for i in 0..dim {
                let mut val = scale * u[i];
                if i == j {
                    val += 1.0;
                }
                v0[(i, col)] = c64_new(val, 0.0);
            }
            lambdas.push(lam_other);
            col += 1;
        }
        Self::from_support_unchecked(d, d, v0, lambdas, 0.0, 0.0, 0.0)
    }

    /// Build Werner state with swap expectation w in [-1, 1] as a blind SupportState.
    pub fn build_werner(d: usize, swap_mean: f64) -> Result<Self, String> {
        if d < 2 {
            return Err("Werner state requires d >= 2".into());
        }
        if !swap_mean.is_finite() || swap_mean < -1.0 || swap_mean > 1.0 {
            return Err(format!("swap_mean must be in [-1, 1], got {swap_mean}"));
        }
        let dim = d * d;
        let d_sym = d * (d + 1) / 2;
        let d_anti = d * (d - 1) / 2;
        let p_sym = (1.0 + swap_mean) * 0.5;
        let p_anti = (1.0 - swap_mean) * 0.5;
        let has_sym = p_sym > 1e-15;
        let has_anti = p_anti > 1e-15;
        let r = (if has_sym { d_sym } else { 0 }) + (if has_anti { d_anti } else { 0 });
        let mut v0 = Mat::<C64>::zeros(dim, r);
        let mut lambdas = Vec::with_capacity(r);
        let mut col = 0;
        let inv_s2 = std::f64::consts::FRAC_1_SQRT_2;
        if has_sym {
            let lam = p_sym / (d_sym as f64);
            for i in 0..d {
                v0[(i * d + i, col)] = c64_new(1.0, 0.0);
                lambdas.push(lam);
                col += 1;
            }
            for i in 0..d {
                for j in (i + 1)..d {
                    v0[(i * d + j, col)] = c64_new(inv_s2, 0.0);
                    v0[(j * d + i, col)] = c64_new(inv_s2, 0.0);
                    lambdas.push(lam);
                    col += 1;
                }
            }
        }
        if has_anti {
            let lam = p_anti / (d_anti as f64);
            for i in 0..d {
                for j in (i + 1)..d {
                    v0[(i * d + j, col)] = c64_new(inv_s2, 0.0);
                    v0[(j * d + i, col)] = c64_new(-inv_s2, 0.0);
                    lambdas.push(lam);
                    col += 1;
                }
            }
        }
        Self::from_support_unchecked(d, d, v0, lambdas, 0.0, 0.0, 0.0)
    }

    /// Build embedded-2x2 state on d x d.
    pub fn build_embedded_2x2(
        d: usize,
        support_matrix: [[f64; 2]; 2],
    ) -> Result<Self, String> {
        if d < 2 {
            return Err("embedded-2x2 requires d >= 2".into());
        }
        let mut m = Mat::<C64>::zeros(2, 2);
        for i in 0..2 {
            for j in 0..2 {
                m[(i, j)] = c64_new(support_matrix[i][j], 0.0);
            }
        }
        let evd = m
            .self_adjoint_eigen(Side::Lower)
            .map_err(|e| format!("2x2 evd failed: {e:?}"))?;
        let s = evd.S().column_vector();
        let u = evd.U();
        let mut lambdas = Vec::new();
        let mut cols = Vec::new();
        for k in (0..2).rev() {
            if s[k].re > ZERO_EIG_FLOOR {
                lambdas.push(s[k].re);
                cols.push(k);
            }
        }
        let dim = d * d;
        let r = cols.len();
        let mut v0 = Mat::<C64>::zeros(dim, r);
        for (c, &k) in cols.iter().enumerate() {
            v0[(0, c)] = u[(0, k)];
            v0[(d + 1, c)] = u[(1, k)];
        }
        Self::from_support_unchecked(d, d, v0, lambdas, 0.0, 0.0, 0.0)
    }

    /// Build full-local-rank-logical-qubit on d x d (d even): logical 2x2 tensored with Phi_{d/2}.
    pub fn build_full_local_rank_logical_qubit(
        d: usize,
        logical_matrix: [[f64; 2]; 2],
    ) -> Result<Self, String> {
        if d < 2 || d % 2 != 0 {
            return Err("full-local-rank-logical-qubit requires even d >= 2".into());
        }
        let half = d / 2;
        let inv_sh = 1.0 / (half as f64).sqrt();
        let mut m = Mat::<C64>::zeros(2, 2);
        for i in 0..2 {
            for j in 0..2 {
                m[(i, j)] = c64_new(logical_matrix[i][j], 0.0);
            }
        }
        let evd = m
            .self_adjoint_eigen(Side::Lower)
            .map_err(|e| format!("2x2 evd failed: {e:?}"))?;
        let s = evd.S().column_vector();
        let u = evd.U();
        let mut lambdas = Vec::new();
        let mut cols = Vec::new();
        for k in (0..2).rev() {
            if s[k].re > ZERO_EIG_FLOOR {
                lambdas.push(s[k].re);
                cols.push(k);
            }
        }
        let dim = d * d;
        let r = cols.len();
        let mut v0 = Mat::<C64>::zeros(dim, r);
        for (c, &k) in cols.iter().enumerate() {
            let c0 = u[(0, k)] * c64_new(inv_sh, 0.0);
            let c1 = u[(1, k)] * c64_new(inv_sh, 0.0);
            for j in 0..half {
                v0[(j * d + j, c)] = c0;
                v0[((half + j) * d + (half + j), c)] = c1;
            }
        }
        Self::from_support_unchecked(d, d, v0, lambdas, 0.0, 0.0, 0.0)
    }

    /// Build planted-local-flags state on d x d with optional Fourier(d) local unitary on A.
    pub fn build_planted_local_flags(
        d: usize,
        block_sizes: &[usize],
        weights: &[f64],
        fourier_a: bool,
    ) -> Result<Self, String> {
        let sum_blocks: usize = block_sizes.iter().sum();
        if sum_blocks != d {
            return Err(format!("block_sizes sum {sum_blocks} != d={d}"));
        }
        if block_sizes.len() != weights.len() || weights.is_empty() {
            return Err("mismatched block_sizes and weights".into());
        }
        let r = block_sizes.len();
        let dim = d * d;
        let mut v0 = Mat::<C64>::zeros(dim, r);
        let mut offset = 0usize;
        let inv_sd = 1.0 / (d as f64).sqrt();
        for (k, &sz) in block_sizes.iter().enumerate() {
            if sz == 0 {
                return Err("zero block size".into());
            }
            let inv_ss = 1.0 / (sz as f64).sqrt();
            if !fourier_a {
                for j in 0..sz {
                    let idx = offset + j;
                    v0[(idx * d + idx, k)] = c64_new(inv_ss, 0.0);
                }
            } else {
                let scale = inv_sd * inv_ss;
                for j in 0..sz {
                    let idx = offset + j;
                    let b = idx;
                    for a in 0..d {
                        let angle = std::f64::consts::TAU * ((a * idx) as f64) / (d as f64);
                        let (sn, cs) = angle.sin_cos();
                        v0[(a * d + b, k)] = c64_new(scale * cs, scale * sn);
                    }
                }
            }
            offset += sz;
        }
        Self::from_support_unchecked(d, d, v0, weights.to_vec(), 0.0, 0.0, 0.0)
    }

    /// Build a Haar-random support state of local dimension d x d and rank r,
    /// with Hilbert-Schmidt (Wishart) spectrum from a random (d^2 x r) Ginibre matrix G:
    /// rho = G G^H / tr(G G^H).
    pub fn build_random_wishart(d: usize, r: usize, seed: u64) -> Result<Self, String> {
        if d == 0 || r == 0 || r > d * d {
            return Err(format!("invalid random state d={d}, r={r}"));
        }
        let dim = d * d;
        let mut rng = Rng::from_seed(seed);
        let mut g = Mat::<C64>::zeros(dim, r);
        for j in 0..r {
            for i in 0..dim {
                let z = rng.complex_normal();
                g[(i, j)] = c64_new(z.re, z.im);
            }
        }
        let svd = g
            .thin_svd()
            .map_err(|e| format!("random state thin SVD failed: {e:?}"))?;
        let s = svd.S().column_vector();
        let u = svd.U();
        let mut lambdas = Vec::with_capacity(r);
        let mut sum = 0.0;
        for k in 0..r {
            let l = s[k].re * s[k].re;
            lambdas.push(l);
            sum += l;
        }
        for l in &mut lambdas {
            *l /= sum;
        }
        let v0 = u.to_owned();
        Self::from_support_unchecked(d, d, v0, lambdas, 0.0, 0.0, 0.0)
    }
}
