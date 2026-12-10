//! High-performance solver for the entanglement of formation E_F(rho) and Bloch convex roofs.
//!
//! Implements Part two ("Formation without a dense master", Statements 12-16) and Part one
//! (exact rational Bloch exchange + Bernstein pricing, Statements 1-5) of `nodes/al-simplex.md`.

pub mod atom;
pub mod bloch;
pub mod lower;
pub mod pricing;
pub mod rng;
pub mod smoothed;
pub mod state;
pub mod stiefel;

use crate::atom::pure_entropy_c64;
use crate::bloch::{parse_rat_str, solve_bloch_exact, BlochCertificate, BlochInstance};
use crate::lower::{compute_proved_lower_bounds, LowerBoundSummary, LowerConfig};
use crate::pricing::{insert_priced_column, polish_witness_dual, search_pricing, PricingConfig};
use crate::state::{c64_new, parse_complex, parse_real, SupportState, C64};
use crate::stiefel::{
    optimize_stiefel, random_isometry, ProfileStats, StiefelConfig, StiefelResult, TracePoint,
};
use faer::linalg::matmul::matmul;
use faer::{Accum, Mat, Par};
use serde::Serialize;
use serde_json::Value;
use std::time::Instant;

#[derive(Clone, Debug)]
pub struct SolveOptions {
    pub tolerance: f64,
    pub max_iters: usize,
    pub num_starts: usize,
    pub m_atoms: Option<usize>,
    pub pricing_rounds: usize,
    pub pricing_starts: usize,
    pub allow_twirling: bool,
    pub enable_purity: bool,
    pub enable_chart_cover: bool,
    pub use_c32_warmstart: bool,
    pub compress_local: bool,
    pub include_ensemble: bool,
    pub include_witness: bool,
    pub include_trace: bool,
    pub threads: usize,
    pub seed: u64,
    pub target_stop: Option<f64>,
}

impl Default for SolveOptions {
    fn default() -> Self {
        Self {
            tolerance: 1e-6,
            max_iters: 400,
            num_starts: 2,
            m_atoms: None,
            pricing_rounds: 4,
            pricing_starts: 16,
            allow_twirling: true,
            enable_purity: true,
            enable_chart_cover: true,
            use_c32_warmstart: false,
            compress_local: true,
            include_ensemble: false,
            include_witness: false,
            include_trace: false,
            threads: 2,
            seed: 20261210,
            target_stop: None,
        }
    }
}

#[derive(Clone, Debug, Serialize)]
pub struct Float64Residuals {
    /// ||X X^H - I_r||_F, which also upper-bounds ||A A^H - rho||_F since ||rho||_op <= 1.
    pub isometry_frobenius: f64,
    /// |sum_i p_i - 1|.
    pub weight_sum_error: f64,
    /// Stationarity residual ||H - M X||_F (Statement 12).
    pub stationarity_grad_norm: f64,
    /// |tr(W rho) - U|.
    pub witness_trace_error: f64,
}

#[derive(Clone, Debug, Serialize)]
pub struct SearchEstimate {
    /// Always "search" — NEVER confused with a proved lower bound.
    pub lower: String,
    /// tr(W rho) + min_found g_W(c) = U + min_reduced_cost.
    pub value: f64,
    /// min_found g_W(c) over pricing starts.
    pub min_reduced_cost: f64,
    /// Search gap U - search_value = max(0, -min_reduced_cost).
    pub search_gap: f64,
    pub starts_tried: usize,
    pub matvecs: usize,
}

#[derive(Clone, Debug, Serialize)]
pub struct EnsembleAtom {
    pub weight: f64,
    pub entropy: f64,
    /// Normalized amplitude vector in ambient space as [re, im] pairs.
    pub vector: Vec<[f64; 2]>,
}

#[derive(Clone, Debug, Serialize)]
pub struct FormationResult {
    pub kind: String,
    pub dims: [usize; 2],
    pub effective_dims: [usize; 2],
    pub rank: usize,
    pub lambda_min: f64,
    /// Proved upper bound U (cost of an explicit ensemble of rho, up to float64 residuals).
    #[serde(rename = "U")]
    pub upper: f64,
    /// Proved lower bound L from a global inequality valid for every pure state in support V.
    #[serde(rename = "L")]
    pub lower_proved: f64,
    /// Always "proved" for L.
    pub lower: String,
    /// Which proved inequality gave L (method + statement of nodes/al-simplex.md).
    pub lower_method: String,
    pub lower_statement: String,
    pub lower_uses_twirling: bool,
    pub proved_gap: f64,
    /// Best proved lower bound WITHOUT twirling inequalities.
    #[serde(rename = "L_non_twirl")]
    pub lower_non_twirl: f64,
    pub lower_non_twirl_method: String,
    pub proved_non_twirl_gap: f64,
    /// All evaluated proved bounds.
    pub proved_bounds: LowerBoundSummary,
    /// Separate heuristic dual estimate from Statement 13 pricing search ("lower": "search").
    pub search_estimate: Option<SearchEstimate>,
    /// Arithmetic classification ("float64" with checked residuals).
    pub arithmetic: String,
    pub residuals: Float64Residuals,
    pub num_atoms: usize,
    pub active_atoms: usize,
    pub iterations: usize,
    pub pricing_insertions: usize,
    pub time_s: f64,
    pub threads: usize,
    pub profile: ProfileStats,
    /// Optional Hermitian witness W (r x r, row-major [re, im]) in the support eigenbasis.
    #[serde(skip_serializing_if = "Option::is_none")]
    pub witness: Option<Vec<Vec<[f64; 2]>>>,
    /// Optional explicit ensemble atoms.
    #[serde(skip_serializing_if = "Option::is_none")]
    pub ensemble: Option<Vec<EnsembleAtom>>,
    /// Optional optimization trace (iter, elapsed_s, U, grad_norm).
    #[serde(skip_serializing_if = "Option::is_none")]
    pub trace: Option<Vec<TracePoint>>,
}

#[derive(Clone, Debug, Serialize)]
#[serde(untagged)]
pub enum AnySolveResult {
    Formation(FormationResult),
    Bloch(BlochCertificate),
}

/// Parse any supported JSON instance (`formation` or `bloch`) and solve it.
pub fn solve_json(instance: &Value, opts: &SolveOptions) -> Result<AnySolveResult, String> {
    let kind = instance
        .get("kind")
        .and_then(|v| v.as_str())
        .or_else(|| instance.get("family").and_then(|_| Some("formation")))
        .ok_or("missing 'kind' (or 'family') field in input JSON")?;

    match kind {
        "bloch" => {
            let inst = BlochInstance::from_json(instance)?;
            let tol_str = format!("{}", opts.tolerance);
            let eps = parse_rat_str(&tol_str)?;
            let cert = solve_bloch_exact(&inst, &eps)?;
            Ok(AnySolveResult::Bloch(cert))
        }
        "formation" => {
            let state = parse_formation_state(instance)?;
            let res = solve_formation(&state, opts)?;
            Ok(AnySolveResult::Formation(res))
        }
        other => Err(format!("unsupported instance kind '{other}'")),
    }
}

/// Parse a `formation` state from JSON:
/// Supports:
/// 1. `preparation`: `[[weight, [amp...]], ...]` with `dims: [da, db]` (reference.json format)
/// 2. `rho`: dense `(da*db) x (da*db)` complex matrix with `dims: [da, db]`
/// 3. `eigenvectors` (`r` vectors of length `da*db`) + `eigenvalues` (`r` reals) with `dims: [da, db]`
/// 4. Implicit `family` (`isotropic`, `Werner`, `embedded-2x2`, `full-local-rank-logical-qubit`,
///    `planted-local-flags`, `random`) with `d` and `parameters` (large.json format).
pub fn parse_formation_state(data: &Value) -> Result<SupportState, String> {
    if let Some(family) = data.get("family").and_then(|v| v.as_str()) {
        let d = data
            .get("d")
            .and_then(|v| v.as_u64())
            .ok_or("missing integer 'd' for family instance")? as usize;
        let params = data
            .get("parameters")
            .ok_or("missing 'parameters' for family instance")?;
        return match family {
            "isotropic" => {
                let f = parse_real(params.get("fidelity").ok_or("missing fidelity")?)?;
                SupportState::build_isotropic(d, f)
            }
            "Werner" | "werner" => {
                let w = parse_real(params.get("swap_mean").ok_or("missing swap_mean")?)?;
                SupportState::build_werner(d, w)
            }
            "embedded-2x2" => {
                let m = parse_2x2_real(
                    params
                        .get("support_matrix")
                        .ok_or("missing support_matrix")?,
                )?;
                SupportState::build_embedded_2x2(d, m)
            }
            "full-local-rank-logical-qubit" => {
                let m = parse_2x2_real(
                    params
                        .get("logical_matrix")
                        .ok_or("missing logical_matrix")?,
                )?;
                SupportState::build_full_local_rank_logical_qubit(d, m)
            }
            "planted-local-flags" => {
                let bs: Vec<usize> = params
                    .get("block_sizes")
                    .and_then(|v| v.as_array())
                    .ok_or("missing block_sizes")?
                    .iter()
                    .map(|x| x.as_u64().ok_or("bad block size").map(|u| u as usize))
                    .collect::<Result<_, _>>()?;
                let ws: Vec<f64> = params
                    .get("weights")
                    .and_then(|v| v.as_array())
                    .ok_or("missing weights")?
                    .iter()
                    .map(parse_real)
                    .collect::<Result<_, _>>()?;
                let fourier_a = params
                    .get("local_unitaries")
                    .and_then(|v| v.as_array())
                    .and_then(|a| a.first())
                    .and_then(|v| v.as_str())
                    .map(|s| s.starts_with("Fourier"))
                    .unwrap_or(false);
                SupportState::build_planted_local_flags(d, &bs, &ws, fourier_a)
            }
            "tiles-upb-3x3" => Ok(crate::smoothed::build_tiles_upb_3x3()),
            "random" => {
                let r = data
                    .get("rank")
                    .and_then(|v| v.as_u64())
                    .or_else(|| params.get("rank").and_then(|v| v.as_u64()))
                    .ok_or("missing rank for random family")? as usize;
                let seed = params
                    .get("seed")
                    .and_then(|v| v.as_u64())
                    .unwrap_or(20261210);
                SupportState::build_random_wishart(d, r, seed)
            }
            other => Err(format!("unknown state family '{other}'")),
        };
    }

    let dims = data
        .get("dims")
        .and_then(|v| v.as_array())
        .ok_or("missing 'dims' [da, db]")?;
    if dims.len() != 2 {
        return Err("'dims' must have length 2".into());
    }
    let da = dims[0].as_u64().ok_or("da must be positive integer")? as usize;
    let db = dims[1].as_u64().ok_or("db must be positive integer")? as usize;
    let dim = da.checked_mul(db).ok_or("dimension overflow")?;

    if let Some(prep) = data.get("preparation").and_then(|v| v.as_array()) {
        let mut atoms = Vec::with_capacity(prep.len());
        for item in prep {
            let pair = item.as_array().ok_or("preparation item must be [w, vec]")?;
            if pair.len() != 2 {
                return Err("preparation item must have length 2".into());
            }
            let w = parse_real(&pair[0])?;
            let vec_arr = pair[1]
                .as_array()
                .ok_or("preparation vector must be array")?;
            let mut v = Vec::with_capacity(vec_arr.len());
            for x in vec_arr {
                v.push(parse_complex(x)?);
            }
            atoms.push((w, v));
        }
        return SupportState::from_preparation(da, db, &atoms);
    }

    if let (Some(eigs), Some(vecs)) = (
        data.get("eigenvalues").and_then(|v| v.as_array()),
        data.get("eigenvectors").and_then(|v| v.as_array()),
    ) {
        let lambdas: Vec<f64> = eigs.iter().map(parse_real).collect::<Result<_, _>>()?;
        let r = lambdas.len();
        if vecs.len() != r {
            return Err("eigenvectors count does not match eigenvalues".into());
        }
        let mut v0 = Mat::<C64>::zeros(dim, r);
        for (col, vec_val) in vecs.iter().enumerate() {
            let arr = vec_val.as_array().ok_or("eigenvector must be array")?;
            if arr.len() != dim {
                return Err(format!("eigenvector length {} != {dim}", arr.len()));
            }
            for (row, x) in arr.iter().enumerate() {
                v0[(row, col)] = parse_complex(x)?;
            }
        }
        return SupportState::from_support(da, db, v0, lambdas);
    }

    if let Some(rho_arr) = data.get("rho").and_then(|v| v.as_array()) {
        if rho_arr.len() != dim {
            return Err(format!("rho row count {} != {dim}", rho_arr.len()));
        }
        let mut rho = Mat::<C64>::zeros(dim, dim);
        for (i, row_val) in rho_arr.iter().enumerate() {
            let row = row_val.as_array().ok_or("rho row must be array")?;
            if row.len() != dim {
                return Err(format!("rho row {i} length {} != {dim}", row.len()));
            }
            for (j, x) in row.iter().enumerate() {
                rho[(i, j)] = parse_complex(x)?;
            }
        }
        return SupportState::from_dense(da, db, &rho, 1e-12);
    }

    Err("formation input must supply 'preparation', 'rho', 'eigenvalues'+'eigenvectors', or 'family'".into())
}

fn parse_2x2_real(v: &Value) -> Result<[[f64; 2]; 2], String> {
    let rows = v.as_array().ok_or("expected 2x2 matrix array")?;
    if rows.len() != 2 {
        return Err("expected 2 rows".into());
    }
    let mut out = [[0.0; 2]; 2];
    for i in 0..2 {
        let row = rows[i].as_array().ok_or("expected 2-element row")?;
        if row.len() != 2 {
            return Err("expected 2 columns".into());
        }
        for j in 0..2 {
            out[i][j] = parse_real(&row[j])?;
        }
    }
    Ok(out)
}

/// Core solver for entanglement of formation E_F(rho) (Part two of nodes/al-simplex.md).
pub fn solve_formation(
    input_state: &SupportState,
    opts: &SolveOptions,
) -> Result<FormationResult, String> {
    if !opts.tolerance.is_finite() || opts.tolerance <= 0.0 {
        return Err("positive tolerance required".into());
    }
    let t_origin = Instant::now();
    let mut prof = ProfileStats::default();
    let par = if opts.threads <= 1 {
        Par::Seq
    } else {
        Par::rayon(opts.threads)
    };

    // Optional blind local support compression (exact: preserves all Schmidt spectra!)
    let state = if opts.compress_local {
        input_state.compress_local_supports()
    } else {
        input_state.clone()
    };

    let r = state.r;
    let dim = state.da * state.db;

    // Fast path for rank 1 (pure state)
    if r == 1 {
        let v: Vec<C64> = (0..dim).map(|i| state.v0[(i, 0)]).collect();
        let ent = pure_entropy_c64(&v, state.da, state.db);
        let lcfg = LowerConfig {
            allow_twirling: opts.allow_twirling,
            enable_purity: false,
            enable_chart_cover: false,
            ..Default::default()
        };
        let lbs = compute_proved_lower_bounds(&state, None, ent, &lcfg, &mut prof);
        let ensemble = if opts.include_ensemble {
            let lifted = state.lift_atom(&v);
            Some(vec![EnsembleAtom {
                weight: 1.0,
                entropy: ent,
                vector: lifted.into_iter().map(|z| [z.re, z.im]).collect(),
            }])
        } else {
            None
        };
        let witness = if opts.include_witness {
            Some(vec![vec![[ent, 0.0]]])
        } else {
            None
        };
        return Ok(FormationResult {
            kind: "formation".into(),
            dims: [state.orig_da, state.orig_db],
            effective_dims: [state.da, state.db],
            rank: 1,
            lambda_min: state.lambdas.last().copied().unwrap_or(1.0),
            upper: ent,
            lower_proved: lbs.best_proved.value,
            lower: "proved".into(),
            lower_method: lbs.best_proved.method.clone(),
            lower_statement: lbs.best_proved.statement.clone(),
            lower_uses_twirling: lbs.best_proved.uses_twirling,
            proved_gap: (ent - lbs.best_proved.value).max(0.0),
            lower_non_twirl: lbs.best_proved_non_twirl.value,
            lower_non_twirl_method: lbs.best_proved_non_twirl.method.clone(),
            proved_non_twirl_gap: (ent - lbs.best_proved_non_twirl.value).max(0.0),
            proved_bounds: lbs,
            search_estimate: Some(SearchEstimate {
                lower: "search".into(),
                value: ent,
                min_reduced_cost: 0.0,
                search_gap: 0.0,
                starts_tried: 0,
                matvecs: 0,
            }),
            arithmetic: "float64".into(),
            residuals: Float64Residuals {
                isometry_frobenius: 0.0,
                weight_sum_error: 0.0,
                stationarity_grad_norm: 0.0,
                witness_trace_error: 0.0,
            },
            num_atoms: 1,
            active_atoms: 1,
            iterations: 0,
            pricing_insertions: 0,
            time_s: t_origin.elapsed().as_secs_f64(),
            threads: opts.threads,
            profile: prof,
            witness,
            ensemble,
            trace: if opts.include_trace {
                Some(vec![TracePoint {
                    iter: 0,
                    elapsed_s: t_origin.elapsed().as_secs_f64(),
                    upper: ent,
                    grad_norm: 0.0,
                }])
            } else {
                None
            },
        });
    }

    // Choose initial atom count m (2r up to r=450 hits the overparameterization phase transition!)
    let m_init = opts.m_atoms.unwrap_or_else(|| {
        if r <= 8 {
            (r * r).min(32).max(2 * r)
        } else if r <= 450 {
            2 * r
        } else {
            r
        }
    });
    let m_init = m_init.max(r);

    // Phase 1: Quick early proved lower bounds (before optimization) so we can stop early
    // if U reaches within tolerance of a proved lower bound (e.g. planted-local-flags or isotropic).
    let early_lcfg = LowerConfig {
        allow_twirling: opts.allow_twirling,
        enable_purity: false,
        enable_chart_cover: false,
        target_gap: opts.tolerance,
        ..Default::default()
    };
    let early_lbs = compute_proved_lower_bounds(&state, None, (state.da.min(state.db) as f64).log2(), &early_lcfg, &mut prof);
    let early_lb = early_lbs.best_proved.value;

    let stop_target = match opts.target_stop {
        Some(t) => Some(t),
        None if early_lb > 0.0 => Some(early_lb + 0.5 * opts.tolerance),
        None => None,
    };

    let stiefel_cfg = StiefelConfig {
        max_iters: opts.max_iters,
        grad_tol: (opts.tolerance * 1e-2).clamp(1e-10, 1e-6),
        rel_f_tol: (opts.tolerance * 1e-5).clamp(1e-14, 1e-10),
        lbfgs_history: 16,
        use_c32_warmstart: opts.use_c32_warmstart,
        c32_max_iters: 250,
        target_stop: stop_target,
        par,
    };

    // Phase 2: Multi-start Stiefel R-LBFGS (never starting at spectral I_r alone!)
    let mut best_res: Option<StiefelResult> = None;
    let mut all_trace: Vec<TracePoint> = Vec::new();
    let n_starts = opts.num_starts.max(1);
    for s_idx in 0..n_starts {
        let x0 = random_isometry(
            r,
            m_init,
            opts.seed.wrapping_add((s_idx as u64).wrapping_mul(0x9e3779b97f4a7c15)),
            par,
        );
        let res = optimize_stiefel(&state, x0, &stiefel_cfg, &mut prof, t_origin);
        let is_better = match &best_res {
            None => true,
            Some(prev) => res.upper < prev.upper,
        };
        if is_better {
            all_trace = res.trace.clone();
            best_res = Some(res);
        }
        if let Some(ref b) = best_res {
            if b.upper - early_lb <= opts.tolerance {
                break;
            }
        }
    }
    let mut cur = best_res.unwrap();

    // Phase 3: Alternating Statement 13 pricing & exact rank-1 column insertion
    let mut insertions = 0usize;
    let mut last_pricing = None;
    let m_budget = (r * r).min(m_init + 32);

    if opts.pricing_rounds > 0 && opts.pricing_starts > 0 {
        // Scale down pricing starts gently for gigantic r > 1000 so pricing stays fast
        let p_starts = if r > 1000 {
            opts.pricing_starts.min(4)
        } else if r > 200 {
            opts.pricing_starts.min(8)
        } else {
            opts.pricing_starts
        };
        let p_hartree = if r > 1000 { 4 } else { 10 };
        let p_lbfgs = if r > 1000 { 15 } else { 35 };
        let p_lanczos = if r > 1000 { 12 } else { 24 };

        for round in 0..opts.pricing_rounds {
            let pcfg = PricingConfig {
                num_starts: p_starts,
                hartree_iters: p_hartree,
                sphere_lbfgs_iters: p_lbfgs,
                lanczos_steps: p_lanczos,
                seed: opts
                    .seed
                    .wrapping_add(0xabcd_0000 + (round as u64) * 7919),
            };
            let pr = search_pricing(&state, &cur.w_witness, &pcfg, &mut prof);
            let underpriced = pr.min_reduced_cost < -(opts.tolerance * 0.25).max(1e-7);
            let can_insert = cur.x.ncols() < m_budget;
            last_pricing = Some(pr.clone());

            if !underpriced || !can_insert {
                break;
            }
            if let Some((x_ins, _u_ins)) =
                insert_priced_column(&state, &cur.x, cur.upper, &pr.best_c, par, &mut prof)
            {
                insertions += 1;
                let mut polish_cfg = stiefel_cfg.clone();
                polish_cfg.use_c32_warmstart = false;
                polish_cfg.max_iters = (opts.max_iters / 2).max(80);
                let next_res = optimize_stiefel(&state, x_ins, &polish_cfg, &mut prof, t_origin);
                if next_res.upper <= cur.upper + 1e-12 {
                    let prev_iters = cur.iters;
                    for mut tp in next_res.trace.clone() {
                        tp.iter += prev_iters;
                        all_trace.push(tp);
                    }
                    cur = StiefelResult {
                        iters: prev_iters + next_res.iters,
                        ..next_res
                    };
                } else {
                    break;
                }
            } else {
                break;
            }
        }
    }

    // Optional dual witness regularization when lambda_min is tiny and raw W has large search gap
    // (addresses the 1/lambda_min witness sensitivity noted in reviews/al-simplex-A.md).
    let mut final_w = cur.w_witness.clone();
    let mut final_w_tr = cur.upper;
    let lambda_min = state.lambdas.last().copied().unwrap_or(1.0);
    if let Some(ref pr) = last_pricing {
        if r <= 128 && lambda_min < 1e-3 && (-pr.min_reduced_cost) > 1e-2 {
            let pcfg = PricingConfig {
                num_starts: opts.pricing_starts.min(12),
                seed: opts.seed.wrapping_add(0x9999),
                ..Default::default()
            };
            if let Some((w_pol, tr_pol, pr_pol)) =
                polish_witness_dual(&state, &cur.w_witness, pr, cur.upper, &pcfg, &mut prof)
            {
                final_w = w_pol;
                final_w_tr = tr_pol;
                last_pricing = Some(pr_pol);
            }
        }
    }

    // Phase 4: Proved global lower bounds using the final witness W (Statements 5, 14, 15, 16)
    let lcfg = LowerConfig {
        allow_twirling: opts.allow_twirling,
        enable_purity: opts.enable_purity,
        enable_chart_cover: opts.enable_chart_cover,
        chart_max_boxes: 150_000,
        chart_time_limit_s: 1.5,
        target_gap: opts.tolerance,
    };
    let lbs = compute_proved_lower_bounds(&state, Some(&final_w), final_w_tr, &lcfg, &mut prof);

    // Count active atoms (weight > 1e-12) and optionally extract full ensemble
    let m = cur.x.ncols();
    let mut active_atoms = 0usize;
    let mut ensemble_out = if opts.include_ensemble {
        Some(Vec::with_capacity(m))
    } else {
        None
    };

    // Compute A = T X in panels to count active atoms / build ensemble output
    let panel = m.min((4_000_000usize / dim.max(1)).max(64));
    let mut a_blk = Mat::<C64>::zeros(dim, panel);
    let mut j0 = 0;
    while j0 < m {
        let b = (m - j0).min(panel);
        matmul(
            a_blk.subcols_mut(0, b),
            Accum::Replace,
            state.t_mat.as_ref(),
            cur.x.subcols(j0, b),
            c64_new(1.0, 0.0),
            par,
        );
        for local_j in 0..b {
            let mut p = 0.0;
            for i in 0..dim {
                p += a_blk[(i, local_j)].norm_sqr();
            }
            if p > 1e-12 {
                active_atoms += 1;
                if let Some(ref mut vec_out) = ensemble_out {
                    let inv_sp = 1.0 / p.sqrt();
                    let raw: Vec<C64> = (0..dim)
                        .map(|i| {
                            let v = a_blk[(i, local_j)];
                            c64_new(v.re * inv_sp, v.im * inv_sp)
                        })
                        .collect();
                    let ent = pure_entropy_c64(&raw, state.da, state.db);
                    let lifted = state.lift_atom(&raw);
                    vec_out.push(EnsembleAtom {
                        weight: p,
                        entropy: ent,
                        vector: lifted.into_iter().map(|z| [z.re, z.im]).collect(),
                    });
                }
            }
        }
        j0 += b;
    }

    let witness_out = if opts.include_witness {
        let mut w_rows = Vec::with_capacity(r);
        for i in 0..r {
            let mut row = Vec::with_capacity(r);
            for j in 0..r {
                let v = final_w[(i, j)];
                row.push([v.re, v.im]);
            }
            w_rows.push(row);
        }
        Some(w_rows)
    } else {
        None
    };

    let search_estimate = last_pricing.map(|pr| {
        let val = final_w_tr + pr.min_reduced_cost;
        SearchEstimate {
            lower: "search".into(),
            value: val,
            min_reduced_cost: pr.min_reduced_cost,
            search_gap: (cur.upper - val).max(0.0),
            starts_tried: pr.starts_tried,
            matvecs: pr.matvecs,
        }
    });

    Ok(FormationResult {
        kind: "formation".into(),
        dims: [state.orig_da, state.orig_db],
        effective_dims: [state.da, state.db],
        rank: r,
        lambda_min: state.lambdas.last().copied().unwrap_or(0.0),
        upper: cur.upper,
        lower_proved: lbs.best_proved.value,
        lower: "proved".into(),
        lower_method: lbs.best_proved.method.clone(),
        lower_statement: lbs.best_proved.statement.clone(),
        lower_uses_twirling: lbs.best_proved.uses_twirling,
        proved_gap: (cur.upper - lbs.best_proved.value).max(0.0),
        lower_non_twirl: lbs.best_proved_non_twirl.value,
        lower_non_twirl_method: lbs.best_proved_non_twirl.method.clone(),
        proved_non_twirl_gap: (cur.upper - lbs.best_proved_non_twirl.value).max(0.0),
        proved_bounds: lbs,
        search_estimate,
        arithmetic: "float64".into(),
        residuals: Float64Residuals {
            isometry_frobenius: cur.iso_residual,
            weight_sum_error: cur.weight_residual,
            stationarity_grad_norm: cur.grad_norm,
            witness_trace_error: cur.witness_trace_residual,
        },
        num_atoms: m,
        active_atoms,
        iterations: cur.iters,
        pricing_insertions: insertions,
        time_s: t_origin.elapsed().as_secs_f64(),
        threads: opts.threads,
        profile: prof,
        witness: witness_out,
        ensemble: ensemble_out,
        trace: if opts.include_trace {
            Some(all_trace)
        } else {
            None
        },
    })
}
