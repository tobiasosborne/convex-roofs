//! Command-line interface for `al-fast`.
//!
//! Usage:
//!   al-fast solve <instance.json> [options]
//!   al-fast reference <reference.json> [options]
//!   al-fast large <large.json> [options]
//!   al-fast random --d <D> --rank <R> [options]

use al_fast::state::SupportState;
use al_fast::{solve_formation, solve_json, AnySolveResult, SolveOptions};
use serde_json::{json, Value};
use std::env;
use std::fs;
use std::process;

fn print_usage() {
    eprintln!(
        "al-fast: high-performance entanglement of formation & convex roof solver\n\
         \n\
         Commands:\n\
           solve <instance.json>      Solve a single JSON instance (formation or bloch)\n\
           reference <reference.json> Run all cases in runs/al-simplex/reference.json\n\
           large <large.json>         Run formula cases in runs/al-simplex/large.json\n\
           random --d D --rank R      Solve a Haar-random Wishart state of size D x D, rank R\n\
         \n\
         Options:\n\
           --tol <f64>          Target tolerance (default: 1e-6)\n\
           --threads <N>        Rayon thread count (default: 2)\n\
           --max-iters <N>      Max Stiefel R-LBFGS iterations per start (default: 400)\n\
           --starts <N>         Number of Haar-random Stiefel starts (default: 2)\n\
           --m <N>              Initial number of ensemble atoms (default: auto)\n\
           --adaptive-m         Enable adaptive atom doubling until U settles (default: on)\n\
           --no-adaptive-m      Disable adaptive atom doubling (keep fixed --m)\n\
           --max-m <N>          Maximum atoms during adaptive growth (default: auto)\n\
           --pricing-rounds <N> Max pricing+insertion rounds (default: 4)\n\
           --pricing-starts <N> Multi-start pricing probes per round (default: 16)\n\
           --seed <u64>         PRNG seed (default: 20261210)\n\
           --no-twirl           Disable isotropic/Werner twirling lower bounds\n\
           --no-pt              Disable partial-transpose & realignment trace-norm bounds\n\
           --no-ppt-log         Disable logarithmic PPT product-test lower bound\n\
           --no-purity          Disable Sym^2 V purity bounds\n\
           --no-chart           Disable adaptive CP^(r-1) chart covering\n\
           --no-template        Disable Statement 13 finite-template upper bound\n\
           --only-chart         Run ONLY adaptive CP^(r-1) chart cover for L\n\
           --c32                Enable c32 mixed-precision warm-start\n\
           --c32-iters <N>      Max c32 warm-start iterations (default: 250)\n\
           --no-compress        Disable blind local support compression\n\
           --ensemble           Include explicit ensemble in JSON output\n\
           --ensemble-out <P>   Write ensemble JSON to file P\n\
           --witness            Include Hermitian witness W in JSON output\n\
           --trace              Include per-iteration trace (iter, time, U, grad_norm)\n\
           --max-rank <N>       (large) Skip cases with rank > N\n\
           --filter <SUBSTR>    (reference/large) Only run cases matching SUBSTR"
    );
}

fn parse_opts(args: &[String]) -> Result<(SolveOptions, Option<String>, Option<usize>, Option<String>, usize, usize), String> {
    let mut opts = SolveOptions::default();
    let mut ensemble_out = None;
    let mut max_rank = None;
    let mut filter = None;
    let mut rand_d = 20usize;
    let mut rand_r = 4usize;

    let mut i = 0;
    while i < args.len() {
        let flag = args[i].as_str();
        let next = |i: &mut usize| -> Result<String, String> {
            *i += 1;
            args.get(*i)
                .cloned()
                .ok_or_else(|| format!("missing value for {flag}"))
        };
        match flag {
            "--tol" => opts.tolerance = next(&mut i)?.parse().map_err(|e| format!("{e}"))?,
            "--threads" => opts.threads = next(&mut i)?.parse().map_err(|e| format!("{e}"))?,
            "--max-iters" => opts.max_iters = next(&mut i)?.parse().map_err(|e| format!("{e}"))?,
            "--starts" => opts.num_starts = next(&mut i)?.parse().map_err(|e| format!("{e}"))?,
            "--m" => opts.m_atoms = Some(next(&mut i)?.parse().map_err(|e| format!("{e}"))?),
            "--adaptive-m" => opts.adaptive_m = true,
            "--no-adaptive-m" => opts.adaptive_m = false,
            "--max-m" => opts.max_m = Some(next(&mut i)?.parse().map_err(|e| format!("{e}"))?),
            "--c32-iters" => opts.c32_max_iters = next(&mut i)?.parse().map_err(|e| format!("{e}"))?,
            "--pricing-rounds" => {
                opts.pricing_rounds = next(&mut i)?.parse().map_err(|e| format!("{e}"))?
            }
            "--pricing-starts" => {
                opts.pricing_starts = next(&mut i)?.parse().map_err(|e| format!("{e}"))?
            }
            "--seed" => opts.seed = next(&mut i)?.parse().map_err(|e| format!("{e}"))?,
            "--d" => rand_d = next(&mut i)?.parse().map_err(|e| format!("{e}"))?,
            "--rank" => rand_r = next(&mut i)?.parse().map_err(|e| format!("{e}"))?,
            "--max-rank" => max_rank = Some(next(&mut i)?.parse().map_err(|e| format!("{e}"))?),
            "--filter" => filter = Some(next(&mut i)?),
            "--ensemble-out" => {
                ensemble_out = Some(next(&mut i)?);
                opts.include_ensemble = true;
            }
            "--no-twirl" => opts.allow_twirling = false,
            "--no-pt" => opts.enable_pt_realign = false,
            "--no-ppt-log" => opts.enable_ppt_log = false,
            "--no-purity" => opts.enable_purity = false,
            "--no-chart" => opts.enable_chart_cover = false,
            "--no-template" => opts.enable_template = false,
            "--only-chart" => opts.only_chart = true,
            "--c32" => opts.use_c32_warmstart = true,
            "--no-compress" => opts.compress_local = false,
            "--ensemble" => opts.include_ensemble = true,
            "--witness" => opts.include_witness = true,
            "--trace" => opts.include_trace = true,
            other => return Err(format!("unknown option '{other}'")),
        }
        i += 1;
    }
    Ok((opts, ensemble_out, max_rank, filter, rand_d, rand_r))
}

fn configure_rayon(threads: usize) {
    let n = threads.max(1);
    let _ = rayon::ThreadPoolBuilder::new().num_threads(n).build_global();
}

fn main() {
    let args: Vec<String> = env::args().skip(1).collect();
    if args.is_empty() || args[0] == "-h" || args[0] == "--help" {
        print_usage();
        return;
    }

    let cmd = args[0].as_str();
    let res = match cmd {
        "solve" => {
            if args.len() < 2 {
                eprintln!("error: missing instance JSON path");
                process::exit(2);
            }
            let path = &args[1];
            let (mut opts, ens_out, _, _, _, _) = match parse_opts(&args[2..]) {
                Ok(x) => x,
                Err(e) => {
                    eprintln!("error: {e}");
                    process::exit(2);
                }
            };
            configure_rayon(opts.threads);
            let text = match fs::read_to_string(path) {
                Ok(t) => t,
                Err(e) => {
                    eprintln!("error reading {path}: {e}");
                    process::exit(1);
                }
            };
            let val: Value = match serde_json::from_str(&text) {
                Ok(v) => v,
                Err(e) => {
                    eprintln!("error parsing JSON: {e}");
                    process::exit(1);
                }
            };
            let include_inline = opts.include_ensemble && ens_out.is_none();
            if ens_out.is_some() {
                opts.include_ensemble = true;
            }
            match solve_json(&val, &opts) {
                Ok(mut out) => {
                    if let (Some(p), AnySolveResult::Formation(f)) = (ens_out, &mut out) {
                        if let Some(ens) = f.ensemble.take() {
                            if let Err(e) = fs::write(&p, serde_json::to_string_pretty(&ens).unwrap()) {
                                eprintln!("error writing ensemble to {p}: {e}");
                                process::exit(1);
                            }
                        }
                        if include_inline {
                            // unreachable because ens_out.is_some()
                        }
                    }
                    println!("{}", serde_json::to_string_pretty(&out).unwrap());
                    Ok(())
                }
                Err(e) => Err(e),
            }
        }
        "reference" => {
            if args.len() < 2 {
                eprintln!("error: missing reference.json path");
                process::exit(2);
            }
            let path = &args[1];
            let (base_opts, _, _, filter, _, _) = match parse_opts(&args[2..]) {
                Ok(x) => x,
                Err(e) => {
                    eprintln!("error: {e}");
                    process::exit(2);
                }
            };
            configure_rayon(base_opts.threads);
            let data: Value =
                serde_json::from_str(&fs::read_to_string(path).expect("read reference.json"))
                    .expect("parse reference.json");
            let cases = data["cases"].as_array().expect("cases array");
            let mut records = Vec::new();
            for row in cases {
                let name = row["name"].as_str().unwrap_or("");
                if let Some(ref f) = filter {
                    if !name.contains(f.as_str()) {
                        continue;
                    }
                }
                let tol_str = row["tolerance"].as_str().unwrap_or("1/100");
                let mut opts = base_opts.clone();
                if let Ok(r) = al_fast::bloch::parse_rat_str(tol_str) {
                    use num_traits::ToPrimitive;
                    if let Some(tf) = r.to_f64() {
                        opts.tolerance = tf;
                    }
                }
                // For Bloch cases pass the exact rational tolerance string directly
                let out = if row["instance"]["kind"].as_str() == Some("bloch") {
                    let inst = al_fast::bloch::BlochInstance::from_json(&row["instance"])
                        .expect("parse bloch");
                    let eps = al_fast::bloch::parse_rat_str(tol_str).expect("parse tol");
                    AnySolveResult::Bloch(
                        al_fast::bloch::solve_bloch_exact(&inst, &eps).expect("solve bloch"),
                    )
                } else {
                    solve_json(&row["instance"], &opts).expect("solve formation")
                };
                records.push(json!({
                    "name": name,
                    "tolerance": tol_str,
                    "ref_seconds": row["seconds_solver_and_verifier"],
                    "ref_L": row["certificate"]["L"],
                    "ref_U": row["certificate"]["U"],
                    "exact_numeric": row["exact_numeric"],
                    "result": out,
                }));
            }
            println!(
                "{}",
                serde_json::to_string_pretty(&json!({"threads": base_opts.threads, "cases": records}))
                    .unwrap()
            );
            Ok(())
        }
        "large" => {
            if args.len() < 2 {
                eprintln!("error: missing large.json path");
                process::exit(2);
            }
            let path = &args[1];
            let (base_opts, _, max_rank, filter, _, _) = match parse_opts(&args[2..]) {
                Ok(x) => x,
                Err(e) => {
                    eprintln!("error: {e}");
                    process::exit(2);
                }
            };
            configure_rayon(base_opts.threads);
            let data: Value =
                serde_json::from_str(&fs::read_to_string(path).expect("read large.json"))
                    .expect("parse large.json");
            let cases = data["cases"].as_array().expect("cases array");
            let mut records = Vec::new();
            for row in cases {
                let family = row["family"].as_str().unwrap_or("");
                let d = row["d"].as_u64().unwrap_or(0) as usize;
                let rank = row["rank"].as_u64().unwrap_or(0) as usize;
                let label = format!("{family}-d{d}-r{rank}");
                if let Some(mr) = max_rank {
                    if rank > mr {
                        continue;
                    }
                }
                if let Some(ref f) = filter {
                    if !label.contains(f.as_str()) {
                        continue;
                    }
                }
                let exact_num: f64 = row["numerical_decimal"]
                    .as_str()
                    .and_then(|s| s.parse().ok())
                    .unwrap_or(f64::NAN);
                let out = solve_json(row, &base_opts).expect("solve large case");
                records.push(json!({
                    "family": family,
                    "d": d,
                    "rank": rank,
                    "parameters": row["parameters"],
                    "exact_numeric": exact_num,
                    "result": out,
                }));
            }
            println!(
                "{}",
                serde_json::to_string_pretty(&json!({"threads": base_opts.threads, "cases": records}))
                    .unwrap()
            );
            Ok(())
        }
        "random" => {
            let (mut opts, ens_out, _, _, d, r) = match parse_opts(&args[1..]) {
                Ok(x) => x,
                Err(e) => {
                    eprintln!("error: {e}");
                    process::exit(2);
                }
            };
            configure_rayon(opts.threads);
            if ens_out.is_some() {
                opts.include_ensemble = true;
            }
            let state = match SupportState::build_random_wishart(d, r, opts.seed) {
                Ok(s) => s,
                Err(e) => {
                    eprintln!("error: {e}");
                    process::exit(1);
                }
            };
            match solve_formation(&state, &opts) {
                Ok(mut out) => {
                    if let Some(p) = ens_out {
                        if let Some(ens) = out.ensemble.take() {
                            if let Err(e) = fs::write(&p, serde_json::to_string_pretty(&ens).unwrap()) {
                                eprintln!("error writing ensemble to {p}: {e}");
                                process::exit(1);
                            }
                        }
                    }
                    println!("{}", serde_json::to_string_pretty(&out).unwrap());
                    Ok(())
                }
                Err(e) => Err(e),
            }
        }
        "smoothed" => {
            if args.len() < 2 {
                eprintln!("error: usage: al-fast smoothed <centre.json> [--samples N] [--sigmas 0,1e-3,1e-2,1e-1] [--pricing-starts N] [--max-iters N] [--threads N] [--seed S]");
                process::exit(2);
            }
            let path = &args[1];
            let mut samples = 50usize;
            let mut sigmas = vec![0.0, 1e-3, 1e-2, 1e-1];
            let mut pricing_starts = 24usize;
            let mut max_iters = 500usize;
            let mut threads = 8usize;
            let mut seed = 20261210u64;
            let mut i = 2;
            while i < args.len() {
                match args[i].as_str() {
                    "--samples" => {
                        i += 1;
                        samples = args[i].parse().expect("bad --samples");
                    }
                    "--sigmas" => {
                        i += 1;
                        sigmas = args[i]
                            .split(',')
                            .map(|s| s.parse::<f64>().expect("bad sigma"))
                            .collect();
                    }
                    "--pricing-starts" => {
                        i += 1;
                        pricing_starts = args[i].parse().expect("bad --pricing-starts");
                    }
                    "--max-iters" => {
                        i += 1;
                        max_iters = args[i].parse().expect("bad --max-iters");
                    }
                    "--threads" => {
                        i += 1;
                        threads = args[i].parse().expect("bad --threads");
                    }
                    "--seed" => {
                        i += 1;
                        seed = args[i].parse().expect("bad --seed");
                    }
                    other => {
                        eprintln!("unknown option for smoothed: {other}");
                        process::exit(2);
                    }
                }
                i += 1;
            }
            configure_rayon(threads);
            let val: Value =
                serde_json::from_str(&fs::read_to_string(path).expect("read centre JSON"))
                    .expect("parse centre JSON");
            let base = al_fast::parse_formation_state(&val).expect("parse formation state");
            let out = al_fast::smoothed::run_smoothed_experiment(
                &base,
                &sigmas,
                samples,
                pricing_starts,
                max_iters,
                seed,
            );
            println!(
                "{}",
                serde_json::to_string_pretty(&json!({
                    "dims": [base.da, base.db],
                    "rank": base.r,
                    "lambda_min": base.lambdas.last().copied().unwrap_or(0.0),
                    "threads": threads,
                    "sigmas": sigmas,
                    "samples_per_sigma": samples,
                    "pricing_starts": pricing_starts,
                    "samples": out,
                }))
                .unwrap()
            );
            Ok(())
        }
        other => Err(format!("unknown subcommand '{other}'")),
    };

    if let Err(e) = res {
        eprintln!("error: {e}");
        process::exit(1);
    }
}
