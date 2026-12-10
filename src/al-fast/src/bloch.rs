//! Exact rational Bloch-polynomial solver (Part one: threshold exchange + Bernstein pricing).
//!
//! Handles all `kind = "bloch"` instances (rebit circle d=2 and qubit sphere d=3) in exact
//! rational arithmetic (`BigRational`), producing certificates verifiable by `src/al-simplex/verify.py`.

use num_bigint::BigInt;
use num_rational::BigRational;
use num_traits::{One, Signed, ToPrimitive, Zero};
use serde::Serialize;
use serde_json::Value;
use std::time::Instant;

fn parse_rat(v: &Value) -> Result<BigRational, String> {
    match v {
        Value::Number(n) => {
            if let Some(i) = n.as_i64() {
                Ok(BigRational::from_integer(BigInt::from(i)))
            } else {
                let s = n.to_string();
                parse_rat_str(&s)
            }
        }
        Value::String(s) => parse_rat_str(s),
        _ => Err(format!("expected rational scalar, got {v}")),
    }
}

pub fn parse_rat_str(s: &str) -> Result<BigRational, String> {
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
        if q.is_zero() {
            return Err(format!("zero denominator in '{s}'"));
        }
        Ok(BigRational::new(p, q))
    } else if let Some((int_part, frac_part)) = s.split_once('.') {
        let neg = int_part.starts_with('-');
        let int_abs = int_part.trim_start_matches('-').trim_start_matches('+');
        let digits = format!("{int_abs}{frac_part}");
        let p = digits
            .parse::<BigInt>()
            .map_err(|e| format!("bad decimal '{s}': {e}"))?;
        let p = if neg { -p } else { p };
        let q = BigInt::from(10u32).pow(frac_part.len() as u32);
        Ok(BigRational::new(p, q))
    } else {
        let p = s
            .parse::<BigInt>()
            .map_err(|e| format!("bad integer '{s}': {e}"))?;
        Ok(BigRational::from_integer(p))
    }
}

fn rat_to_str(r: &BigRational) -> String {
    if r.denom().is_one() {
        r.numer().to_string()
    } else {
        format!("{}/{}", r.numer(), r.denom())
    }
}

#[derive(Clone, Debug)]
pub struct BlochInstance {
    pub d: usize, // 2 or 3
    pub mean: Vec<BigRational>,
    pub terms: Vec<(BigRational, Vec<usize>)>,
    pub degree: usize,
}

#[derive(Clone, Debug, Serialize)]
pub struct BlochCertificate {
    pub method: String,
    #[serde(rename = "L")]
    pub l_str: String,
    #[serde(rename = "U")]
    pub u_str: String,
    pub l_float: f64,
    pub u_float: f64,
    pub lower_kind: String,
    pub arithmetic: String,
    pub witness: Vec<String>,
    pub ensemble: Vec<(String, Vec<String>)>,
    pub additions: usize,
    pub iterations: usize,
    pub time_s: f64,
    pub proof: Value,
}

impl BlochInstance {
    pub fn from_json(data: &Value) -> Result<Self, String> {
        let mean_arr = data
            .get("mean")
            .and_then(|v| v.as_array())
            .ok_or("missing mean array")?;
        let d = mean_arr.len();
        if d != 2 && d != 3 {
            return Err("mean must have dimension 2 (rebit) or 3 (qubit)".into());
        }
        let mut mean = Vec::with_capacity(d);
        let mut r2 = BigRational::zero();
        for v in mean_arr {
            let x = parse_rat(v)?;
            r2 += &x * &x;
            mean.push(x);
        }
        if r2 > BigRational::one() {
            return Err("mean must lie in the closed disc or ball".into());
        }
        let terms_arr = data
            .get("terms")
            .and_then(|v| v.as_array())
            .ok_or("missing terms array")?;
        if terms_arr.is_empty() {
            return Err("terms must be non-empty".into());
        }
        let mut terms = Vec::with_capacity(terms_arr.len());
        let mut degree = 1usize;
        for item in terms_arr {
            let pair = item.as_array().ok_or("term must be [coeff, powers]")?;
            if pair.len() != 2 {
                return Err("term must be [coeff, powers]".into());
            }
            let c = parse_rat(&pair[0])?;
            let p_arr = pair[1]
                .as_array()
                .ok_or("powers must be array of nonnegative integers")?;
            if p_arr.len() != d {
                return Err("invalid polynomial powers length".into());
            }
            let mut pows = Vec::with_capacity(d);
            let mut psum = 0usize;
            for pv in p_arr {
                let pi = pv
                    .as_i64()
                    .ok_or("power must be integer")?;
                if pi < 0 {
                    return Err("negative polynomial power".into());
                }
                pows.push(pi as usize);
                psum += pi as usize;
            }
            degree = degree.max(psum);
            terms.push((c, pows));
        }
        Ok(Self {
            d,
            mean,
            terms,
            degree,
        })
    }

    fn cost(&self, n: &[BigRational]) -> BigRational {
        let mut acc = BigRational::zero();
        for (c, pows) in &self.terms {
            let mut prod = c.clone();
            for (v, &p) in n.iter().zip(pows.iter()) {
                for _ in 0..p {
                    prod *= v;
                }
            }
            acc += prod;
        }
        acc
    }

    fn chart(&self, sign: i64, z: &[BigRational]) -> Vec<BigRational> {
        let mut t = BigRational::zero();
        for v in z {
            t += v * v;
        }
        let one = BigRational::one();
        let den = &one + &t;
        let two = BigRational::from_integer(BigInt::from(2));
        let mut out = Vec::with_capacity(self.d);
        for v in z {
            out.push((&two * v) / &den);
        }
        let s = BigRational::from_integer(BigInt::from(sign));
        out.push((s * (&one - &t)) / &den);
        out
    }

    fn seed(&self) -> Vec<Vec<BigRational>> {
        let mut rays = Vec::new();
        for j in 0..self.d {
            for &sign in &[-1i64, 1] {
                let mut v = vec![BigRational::zero(); self.d];
                v[j] = BigRational::from_integer(BigInt::from(sign));
                rays.push(v);
            }
        }
        let l1: BigRational = self.mean.iter().map(|x| x.abs()).sum();
        if l1 < BigRational::one() {
            return rays;
        }
        let r2: BigRational = self.mean.iter().map(|x| x * x).sum();
        let mut m = 1i64;
        loop {
            let lhs = BigRational::one()
                - BigRational::new(BigInt::from((self.d - 1) as i64), BigInt::from(2 * m * m));
            if lhs > BigRational::zero() && (&lhs * &lhs) > r2 {
                break;
            }
            m *= 2;
        }
        let coords: Vec<BigRational> = (-m..=m)
            .map(|i| BigRational::new(BigInt::from(i), BigInt::from(m)))
            .collect();
        for &sign in &[-1i64, 1] {
            if self.d == 2 {
                for c0 in &coords {
                    let r = self.chart(sign, std::slice::from_ref(c0));
                    if !rays.contains(&r) {
                        rays.push(r);
                    }
                }
            } else {
                for c0 in &coords {
                    for c1 in &coords {
                        let r = self.chart(sign, &[c0.clone(), c1.clone()]);
                        if !rays.contains(&r) {
                            rays.push(r);
                        }
                    }
                }
            }
        }
        rays
    }
}

/// Exact Gaussian elimination solver for small k x k linear system A x = b over BigRational.
fn solve_linear_exact(a: &[Vec<BigRational>], b: &[BigRational]) -> Option<Vec<BigRational>> {
    let n = b.len();
    let mut m: Vec<Vec<BigRational>> = (0..n)
        .map(|i| {
            let mut row = a[i].clone();
            row.push(b[i].clone());
            row
        })
        .collect();
    for col in 0..n {
        let mut piv = None;
        for row in col..n {
            if !m[row][col].is_zero() {
                piv = Some(row);
                break;
            }
        }
        let piv = piv?;
        m.swap(col, piv);
        let pv = m[col][col].clone();
        for j in col..=n {
            m[col][j] = &m[col][j] / &pv;
        }
        for row in 0..n {
            if row == col || m[row][col].is_zero() {
                continue;
            }
            let f = m[row][col].clone();
            for j in col..=n {
                let sub = &f * &m[col][j];
                m[row][j] = &m[row][j] - &sub;
            }
        }
    }
    Some((0..n).map(|i| m[i][n].clone()).collect())
}

/// Exact revised simplex for the finite master LP:
/// min sum_j c_j p_j  s.t.  sum_j p_j col_j = target, p_j >= 0,
/// where each col_j has length dim = d + 1 (3 or 4).
fn solve_master_exact(
    cols: &[Vec<BigRational>],
    costs: &[BigRational],
    target: &[BigRational],
    prev_basis: Option<&[usize]>,
) -> Result<(Vec<usize>, Vec<BigRational>, Vec<BigRational>), String> {
    let m = target.len(); // 3 or 4
    let n = cols.len();

    // Helper: evaluate a candidate basis of size m
    let eval_basis = |basis: &[usize]| -> Option<(Vec<BigRational>, Vec<BigRational>)> {
        let mut mat = vec![vec![BigRational::zero(); m]; m];
        let mut mat_t = vec![vec![BigRational::zero(); m]; m];
        let mut cb = Vec::with_capacity(m);
        for (j, &col_idx) in basis.iter().enumerate() {
            for i in 0..m {
                mat[i][j] = cols[col_idx][i].clone();
                mat_t[j][i] = cols[col_idx][i].clone();
            }
            cb.push(costs[col_idx].clone());
        }
        let p = solve_linear_exact(&mat, target)?;
        if p.iter().any(|x| x.is_negative()) {
            return None;
        }
        let y = solve_linear_exact(&mat_t, &cb)?;
        Some((p, y))
    };

    // Find an initial feasible basis (reuse prev_basis if valid, else search combinations)
    let mut basis: Vec<usize> = Vec::new();
    let mut p_cur = Vec::new();
    let mut y_cur = Vec::new();
    if let Some(pb) = prev_basis {
        if pb.len() == m && pb.iter().all(|&idx| idx < n) {
            if let Some((p, y)) = eval_basis(pb) {
                basis = pb.to_vec();
                p_cur = p;
                y_cur = y;
            }
        }
    }
    if basis.is_empty() {
        // Find any feasible basis (m is 3 or 4, and initial seed has <= 18 cols)
        let mut found = false;
        let mut comb = vec![0usize; m];
        fn rec(
            start: usize,
            depth: usize,
            n: usize,
            m: usize,
            comb: &mut [usize],
            eval: &dyn Fn(&[usize]) -> Option<(Vec<BigRational>, Vec<BigRational>)>,
            out: &mut Option<(Vec<usize>, Vec<BigRational>, Vec<BigRational>)>,
        ) {
            if out.is_some() {
                return;
            }
            if depth == m {
                if let Some((p, y)) = eval(comb) {
                    *out = Some((comb.to_vec(), p, y));
                }
                return;
            }
            for i in start..=(n - (m - depth)) {
                comb[depth] = i;
                rec(i + 1, depth + 1, n, m, comb, eval, out);
                if out.is_some() {
                    return;
                }
            }
        }
        let mut out = None;
        rec(0, 0, n, m, &mut comb, &eval_basis, &mut out);
        if let Some((b, p, y)) = out {
            basis = b;
            p_cur = p;
            y_cur = y;
            found = true;
        }
        if !found {
            return Err("initial dictionary cannot prepare the target".into());
        }
    }

    // Exact Bland's rule simplex pivots to optimality (guaranteed finite, no cycling!)
    for _pivot in 0..2000 {
        // Find entering variable with negative reduced cost (Bland's rule: lowest index)
        let mut enter = None;
        for j in 0..n {
            if basis.contains(&j) {
                continue;
            }
            let mut rc = costs[j].clone();
            for i in 0..m {
                rc -= &y_cur[i] * &cols[j][i];
            }
            if rc.is_negative() {
                enter = Some(j);
                break;
            }
        }
        let Some(enter_j) = enter else {
            return Ok((basis, p_cur, y_cur));
        };

        // Solve B d = col[enter_j]
        let mut mat = vec![vec![BigRational::zero(); m]; m];
        for (j, &col_idx) in basis.iter().enumerate() {
            for i in 0..m {
                mat[i][j] = cols[col_idx][i].clone();
            }
        }
        let d_vec = solve_linear_exact(&mat, &cols[enter_j])
            .ok_or("singular basis in simplex")?;

        // Minimum ratio test with Bland's tie-breaking (smallest leaving column index)
        let mut leave_pos = None;
        let mut min_ratio: Option<BigRational> = None;
        for i in 0..m {
            if d_vec[i].is_positive() {
                let ratio = &p_cur[i] / &d_vec[i];
                let better = match &min_ratio {
                    None => true,
                    Some(mr) => {
                        ratio < *mr || (ratio == *mr && basis[i] < basis[leave_pos.unwrap()])
                    }
                };
                if better {
                    min_ratio = Some(ratio);
                    leave_pos = Some(i);
                }
            }
        }
        let leave_i = leave_pos.ok_or("unbounded master LP")?;
        basis[leave_i] = enter_j;
        let (p_next, y_next) =
            eval_basis(&basis).ok_or("basis update lost feasibility")?;
        p_cur = p_next;
        y_cur = y_next;
    }

    Err("master simplex did not converge".into())
}

/// Polynomial in 1 or 2 variables (t0, or (t0, t1)) with exact rational coefficients,
/// indexed densely up to degree D in each variable.
#[derive(Clone)]
struct DensePoly {
    dims: usize, // 1 or 2
    deg0: usize,
    deg1: usize, // 0 if dims == 1
    /// coeffs[i * (deg1 + 1) + j] is coeff of t0^i * t1^j
    c: Vec<BigRational>,
}

impl DensePoly {
    fn zero(dims: usize, deg0: usize, deg1: usize) -> Self {
        let len = (deg0 + 1) * (deg1 + 1);
        Self {
            dims,
            deg0,
            deg1,
            c: vec![BigRational::zero(); len],
        }
    }

    fn constant(dims: usize, val: BigRational) -> Self {
        Self {
            dims,
            deg0: 0,
            deg1: 0,
            c: vec![val],
        }
    }

    fn var(dims: usize, axis: usize) -> Self {
        if axis == 0 {
            let mut p = Self::zero(dims, 1, 0);
            p.c[1] = BigRational::one();
            p
        } else {
            let mut p = Self::zero(dims, 0, 1);
            p.c[1] = BigRational::one();
            p
        }
    }

    fn add(&self, other: &Self) -> Self {
        let d0 = self.deg0.max(other.deg0);
        let d1 = self.deg1.max(other.deg1);
        let mut out = Self::zero(self.dims, d0, d1);
        for i in 0..=self.deg0 {
            for j in 0..=self.deg1 {
                out.c[i * (d1 + 1) + j] += &self.c[i * (self.deg1 + 1) + j];
            }
        }
        for i in 0..=other.deg0 {
            for j in 0..=other.deg1 {
                out.c[i * (d1 + 1) + j] += &other.c[i * (other.deg1 + 1) + j];
            }
        }
        out
    }

    fn scale(&self, s: &BigRational) -> Self {
        Self {
            dims: self.dims,
            deg0: self.deg0,
            deg1: self.deg1,
            c: self.c.iter().map(|v| v * s).collect(),
        }
    }

    fn mul(&self, other: &Self) -> Self {
        let d0 = self.deg0 + other.deg0;
        let d1 = self.deg1 + other.deg1;
        let mut out = Self::zero(self.dims, d0, d1);
        for i1 in 0..=self.deg0 {
            for j1 in 0..=self.deg1 {
                let a = &self.c[i1 * (self.deg1 + 1) + j1];
                if a.is_zero() {
                    continue;
                }
                for i2 in 0..=other.deg0 {
                    for j2 in 0..=other.deg1 {
                        let b = &other.c[i2 * (other.deg1 + 1) + j2];
                        if b.is_zero() {
                            continue;
                        }
                        out.c[(i1 + i2) * (d1 + 1) + (j1 + j2)] += a * b;
                    }
                }
            }
        }
        out
    }

    fn pow(&self, mut e: usize) -> Self {
        let mut acc = Self::constant(self.dims, BigRational::one());
        let mut base = self.clone();
        while e > 0 {
            if e & 1 == 1 {
                acc = acc.mul(&base);
            }
            e >>= 1;
            if e > 0 {
                base = base.mul(&base);
            }
        }
        acc
    }

    /// Trim zero trailing degrees.
    fn trim(&self) -> Self {
        let mut max0 = 0usize;
        let mut max1 = 0usize;
        for i in 0..=self.deg0 {
            for j in 0..=self.deg1 {
                if !self.c[i * (self.deg1 + 1) + j].is_zero() {
                    max0 = max0.max(i);
                    max1 = max1.max(j);
                }
            }
        }
        let mut out = Self::zero(self.dims, max0, max1);
        for i in 0..=max0 {
            for j in 0..=max1 {
                out.c[i * (max1 + 1) + j] = self.c[i * (self.deg1 + 1) + j].clone();
            }
        }
        out
    }
}

fn binom(n: usize, k: usize) -> BigInt {
    if k > n {
        return BigInt::zero();
    }
    let k = k.min(n - k);
    let mut res = BigInt::one();
    for i in 0..k {
        res = (res * BigInt::from((n - i) as u64)) / BigInt::from((i + 1) as u64);
    }
    res
}

/// Convert polynomial p(u) on u in [0, 1]^dims to its Bernstein coefficient tensor.
fn to_bernstein(p: &DensePoly) -> Vec<BigRational> {
    let n0 = p.deg0;
    let n1 = p.deg1;
    let mut out = vec![BigRational::zero(); (n0 + 1) * (n1 + 1)];
    for i in 0..=n0 {
        for j in 0..=n1 {
            let mut acc = BigRational::zero();
            for a in 0..=i {
                let c_ia = BigRational::new(binom(i, a), binom(n0, a));
                for b in 0..=j {
                    let coeff = &p.c[a * (n1 + 1) + b];
                    if coeff.is_zero() {
                        continue;
                    }
                    let c_jb = BigRational::new(binom(j, b), binom(n1, b));
                    acc += coeff * &c_ia * &c_jb;
                }
            }
            out[i * (n1 + 1) + j] = acc;
        }
    }
    out
}

/// Exact zero-GCD de Casteljau midpoint subdivision on cleared-denominator BigInt Bernstein
/// coefficients! Multiply left[k] and right[n-k] by 2^(n-k) so NO division or GCD is ever performed;
/// every coefficient retains its exact sign (all scaled by positive 2^n), then strip common powers of 2.
fn subdivide_bernstein_int(
    coeffs: &[BigInt],
    n0: usize,
    n1: usize,
    axis: usize,
) -> (Vec<BigInt>, Vec<BigInt>) {
    let len = (n0 + 1) * (n1 + 1);
    let mut left = vec![BigInt::zero(); len];
    let mut right = vec![BigInt::zero(); len];
    if axis == 0 {
        for j in 0..=n1 {
            let mut row: Vec<BigInt> = (0..=n0).map(|i| coeffs[i * (n1 + 1) + j].clone()).collect();
            for k in 0..=n0 {
                let shift = n0 - k;
                left[k * (n1 + 1) + j] = &row[0] << shift;
                right[(n0 - k) * (n1 + 1) + j] = &row[row.len() - 1] << shift;
                if row.len() > 1 {
                    for idx in 0..(row.len() - 1) {
                        row[idx] = &row[idx] + &row[idx + 1];
                    }
                    row.pop();
                }
            }
        }
    } else {
        for i in 0..=n0 {
            let mut row: Vec<BigInt> = (0..=n1).map(|j| coeffs[i * (n1 + 1) + j].clone()).collect();
            for k in 0..=n1 {
                let shift = n1 - k;
                left[i * (n1 + 1) + k] = &row[0] << shift;
                right[i * (n1 + 1) + (n1 - k)] = &row[row.len() - 1] << shift;
                if row.len() > 1 {
                    for idx in 0..(row.len() - 1) {
                        row[idx] = &row[idx] + &row[idx + 1];
                    }
                    row.pop();
                }
            }
        }
    }
    // Strip common trailing zero bits to keep BigInt sizes minimal
    for arr in [&mut left, &mut right] {
        let mut min_tz = u64::MAX;
        for v in arr.iter() {
            if !v.is_zero() {
                if let Some(tz) = v.trailing_zeros() {
                    min_tz = min_tz.min(tz);
                    if min_tz == 0 {
                        break;
                    }
                }
            }
        }
        if min_tz > 0 && min_tz < u64::MAX {
            for v in arr.iter_mut() {
                *v >>= min_tz;
            }
        }
    }
    (left, right)
}

/// Clear denominators of a slice of BigRationals into exact BigInts (preserving signs).
fn clear_denominators(vals: &[BigRational]) -> Vec<BigInt> {
    use num_integer::Integer;
    let mut lcm = BigInt::one();
    for v in vals {
        let d = v.denom();
        lcm = lcm.lcm(d);
    }
    vals.iter()
        .map(|v| v.numer() * (&lcm / v.denom()))
        .collect()
}

/// Exact Bernstein pricing on stereographic hemisphere charts (matches `src/al-simplex/bloch.py`).
/// Uses exact zero-GCD BigInt de Casteljau subdivision.
fn price_bloch_exact(
    inst: &BlochInstance,
    y: &[BigRational],
    eps: &BigRational,
) -> (Option<Vec<BigRational>>, usize) {
    let udim = inst.d - 1;
    let half = BigRational::new(BigInt::one(), BigInt::from(2));
    let neg_half_eps = -(eps * &half);
    let two = BigRational::from_integer(BigInt::from(2));
    let one = BigRational::one();

    // Substitute v_k = 2 u_k - 1 directly so u_k in [0, 1]
    let v_polys: Vec<DensePoly> = (0..udim)
        .map(|axis| {
            DensePoly::var(udim, axis)
                .scale(&two)
                .add(&DensePoly::constant(udim, -&one))
        })
        .collect();
    let mut t_poly = DensePoly::zero(udim, 0, 0);
    for vp in &v_polys {
        t_poly = t_poly.add(&vp.mul(vp));
    }
    let den = DensePoly::constant(udim, one.clone()).add(&t_poly);
    let one_minus_t = DensePoly::constant(udim, one.clone()).add(&t_poly.scale(&(-&one)));

    let mut max_depth = 0usize;
    for &sign in &[-1i64, 1] {
        let mut nums: Vec<DensePoly> = v_polys.iter().map(|vp| vp.scale(&two)).collect();
        nums.push(one_minus_t.scale(&BigRational::from_integer(BigInt::from(sign))));

        // poly = ((eps - y[0]) * den - sum y[k+1] * nums[k]) * den^(deg - 1)
        let mut linear = den.scale(&(eps - &y[0]));
        for k in 0..inst.d {
            linear = linear.add(&nums[k].scale(&(-&y[k + 1])));
        }
        let mut poly = linear.mul(&den.pow(inst.degree - 1));
        for (c, pows) in &inst.terms {
            let mut term = DensePoly::constant(udim, c.clone());
            let mut psum = 0usize;
            for (k, &p) in pows.iter().enumerate() {
                if p > 0 {
                    term = term.mul(&nums[k].pow(p));
                    psum += p;
                }
            }
            if inst.degree > psum {
                term = term.mul(&den.pow(inst.degree - psum));
            }
            poly = poly.add(&term);
        }
        let poly = poly.trim();
        let n0 = poly.deg0;
        let n1 = poly.deg1;
        let init_bern_rat = to_bernstein(&poly);
        let init_bern = clear_denominators(&init_bern_rat);
        // Track box bounds as dyadic integers (lo_num, depth_axis) -> value = lo_num / 2^d (no BigRational in stack!)
        // Wait: box starts at [-1, 1] -> represented by (lo_num = -1, hi_num = 1, shift = 0)
        let init_box: Vec<(i64, i64, u32)> = (0..udim).map(|_| (-1i64, 1i64, 0u32)).collect();

        let mut stack = vec![(init_bern, init_box, 0usize)];
        while let Some((coeffs, bx, depth)) = stack.pop() {
            max_depth = max_depth.max(depth);
            if coeffs.iter().all(|c| !c.is_negative()) {
                continue;
            }
            let z: Vec<BigRational> = bx
                .iter()
                .map(|&(lo, hi, sh)| {
                    BigRational::new(BigInt::from(lo + hi), BigInt::one() << (sh + 1))
                })
                .collect();
            let n = inst.chart(sign, &z);
            let mut reduced = inst.cost(&n) - &y[0];
            for k in 0..inst.d {
                reduced -= &y[k + 1] * &n[k];
            }
            if reduced < neg_half_eps {
                return (Some(n), max_depth);
            }
            let axis = depth % udim;
            let (left, right) = subdivide_bernstein_int(&coeffs, n0, n1, axis);
            let (lo, hi, sh) = bx[axis];
            let mid_num = lo + hi; // at shift sh + 1
            let mut bx_r = bx.clone();
            bx_r[axis] = (mid_num, hi * 2, sh + 1);
            let mut bx_l = bx;
            bx_l[axis] = (lo * 2, mid_num, sh + 1);
            stack.push((right, bx_r, depth + 1));
            stack.push((left, bx_l, depth + 1));
        }
    }
    (None, max_depth)
}

/// Solve a Bloch polynomial instance to exact rational tolerance `eps`.
pub fn solve_bloch_exact(inst: &BlochInstance, eps: &BigRational) -> Result<BlochCertificate, String> {
    if !eps.is_positive() {
        return Err("positive tolerance required".into());
    }
    let t0 = Instant::now();
    let r2: BigRational = inst.mean.iter().map(|x| x * x).sum();
    if r2 == BigRational::one() {
        let val = inst.cost(&inst.mean);
        let v_str = rat_to_str(&val);
        let vf = val.to_f64().unwrap_or(0.0);
        return Ok(BlochCertificate {
            method: "pure_bloch".into(),
            l_str: v_str.clone(),
            u_str: v_str.clone(),
            l_float: vf,
            u_float: vf,
            lower_kind: "proved".into(),
            arithmetic: "rigorous".into(),
            witness: vec![v_str],
            ensemble: vec![(
                "1".into(),
                inst.mean.iter().map(rat_to_str).collect(),
            )],
            additions: 0,
            iterations: 0,
            time_s: t0.elapsed().as_secs_f64(),
            proof: serde_json::json!({"kind": "rank_one"}),
        });
    }

    let mut rays = inst.seed();
    let init_count = rays.len();
    let mut costs: Vec<BigRational> = rays.iter().map(|r| inst.cost(r)).collect();
    let make_col = |r: &[BigRational]| -> Vec<BigRational> {
        let mut c = Vec::with_capacity(r.len() + 1);
        c.push(BigRational::one());
        c.extend_from_slice(r);
        c
    };
    let mut cols: Vec<Vec<BigRational>> = rays.iter().map(|r| make_col(r)).collect();
    let target = make_col(&inst.mean);

    let mut prev_basis: Option<Vec<usize>> = None;
    let mut iters = 0usize;

    loop {
        iters += 1;
        let (basis, p_vec, y) =
            solve_master_exact(&cols, &costs, &target, prev_basis.as_deref())?;
        let mut upper = BigRational::zero();
        for (&idx, p) in basis.iter().zip(p_vec.iter()) {
            upper += p * &costs[idx];
        }
        let (cut, max_depth) = price_bloch_exact(inst, &y, eps);
        match cut {
            None => {
                let lower = &upper - eps;
                let ensemble: Vec<(String, Vec<String>)> = basis
                    .iter()
                    .zip(p_vec.iter())
                    .filter(|(_, p)| p.is_positive())
                    .map(|(&idx, p)| (rat_to_str(p), rays[idx].iter().map(rat_to_str).collect()))
                    .collect();
                return Ok(BlochCertificate {
                    method: "exchange".into(),
                    l_str: rat_to_str(&lower),
                    u_str: rat_to_str(&upper),
                    l_float: lower.to_f64().unwrap_or(0.0),
                    u_float: upper.to_f64().unwrap_or(0.0),
                    lower_kind: "proved".into(),
                    arithmetic: "rigorous".into(),
                    witness: y.iter().map(rat_to_str).collect(),
                    ensemble,
                    additions: rays.len() - init_count,
                    iterations: iters,
                    time_s: t0.elapsed().as_secs_f64(),
                    proof: serde_json::json!({"kind": "bernstein", "max_depth": max_depth}),
                });
            }
            Some(ray) => {
                if rays.contains(&ray) {
                    return Err("pricing returned an archived ray".into());
                }
                costs.push(inst.cost(&ray));
                cols.push(make_col(&ray));
                rays.push(ray);
                prev_basis = Some(basis);
            }
        }
    }
}
