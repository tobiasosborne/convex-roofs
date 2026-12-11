// renyi.mjs: demo 6, the laboratory (mc-renyi). Rényi cost of order p on the antisymmetric subspace
// V = Λ²(C^d); two copies. No drawing code.
//
// Closed forms of mc-renyi: Statement 6 (p = ∞), Statement 7 (the leg-pair "trial" vector Ψ_T),
// Statement 8 (the proved lower bounds), Statement 9 (stiffness p/((p − 1) ln 2) and the p = ∞ family),
// Statement 2(f) (the house vector with T_p < 0). Vectors are also built explicitly, so that their
// spectra are computed, not assumed.
import { log2, LN2, symEig, renyi, bisect } from "./num.mjs";

export const lambdaStar = (d) => (d - 1) / (2 * d);

// Statement 7(ii): Alice's spectrum of Ψ_T, as (value, multiplicity) pairs
export function trialSpectrum(d) {
  if (!(Number.isInteger(d) && d >= 3)) throw new RangeError("trialSpectrum: integer d >= 3");
  return [[lambdaStar(d), 1], [1 / (2 * d * (d - 1)), d * d - 1]];
}
export function trialCost(p, d) {
  const [[a], [b, m]] = trialSpectrum(d);
  if (p === Infinity) return -log2(a);
  if (p === 1 || Math.abs(p - 1) < 1e-7) return -(a * log2(a) + m * b * log2(b)); // see num.mjs renyi
  if (!(p > 0)) throw new RangeError("trialCost: p > 0");
  return log2(Math.pow(a, p) + m * Math.pow(b, p)) / (1 - p);
}
// Statement 6: the exact two-copy minimum at p = ∞
export function mInf(d) { return log2((2 * d) / (d - 1)); }
// p_T(d): the order at which the trial vector costs exactly two bits (unique, above 2)
export function trialThreshold(d) { return bisect((p) => trialCost(p, d) - 2, 2, 60, 1e-12); }

// an exact fraction "a/b" as a number
export function fraction(s) {
  const m = /^(\d+)\/(\d+)$/.exec(String(s));
  if (!m) throw new RangeError(`fraction: not a fraction: ${s}`);
  return +m[1] / +m[2];
}

// Statement 8 (ii) and (iv), Statement 6: the proved lower bound on the two-copy minimum m₂(p, d).
// zeta2 is the certified purity optimum (a fraction string from runs/mc-renyi/ppt_lp.json).
export function lowerBound(p, d, zeta2) {
  const z = fraction(zeta2);
  if (p === Infinity) return { value: mInf(d), kind: "exact" };
  if (d === 3 && p <= 4) return { value: 2, kind: "exact" };
  if (d === 3) return { value: ((p - 4) * log2(3) + 6) / (p - 1), kind: "qutrit_fourth_moment_holder" };
  if (p <= 2) return { value: -log2(z), kind: "purity" };
  const holder = ((p - 2) * log2(1 / lambdaStar(d)) - log2(z)) / (p - 1);
  return { value: Math.max(mInf(d), holder), kind: "holder" };
}
// everything the page shows at one (p, d): the two candidates, the proved interval, the binding
export function twoCopy(p, d, zeta2) {
  const trial = trialCost(p, d);
  const upper = Math.min(2, trial);
  const lo = lowerBound(p, d, zeta2);
  const exact = lo.kind === "exact";
  const lower = exact ? upper : lo.value;
  return {
    product: 2, trial, upper, lower, exact, kind: lo.kind,
    b2lo: 1 - upper / 2, b2hi: 1 - lower / 2,
    // three copies (proved): a two-copy witness beside a single minimiser, so b₃ >= (2/3) b₂ for the witness
    b3witness: 1 - Math.min(3, trial + 1) / 3,
  };
}

// Statement 9(ii): the least second derivative off the product's orbit, 1 < p < ∞
export function kappa(p) {
  if (!(p > 1 && p < Infinity)) throw new RangeError("kappa: 1 < p < ∞");
  return p / ((p - 1) * LN2);
}

// ── explicit two-copy vectors ──
// term [c, i, j, k, l] is c · e_ij ⊗ e_kl, with e_ij = (|ij⟩ − |ji⟩)/√2 on a rung (Alice's index first).
// Alice's coefficient matrix has rows (a1, a2) and columns (b1, b2).
export function ladderMatrix(d, terms) {
  const M = Array.from({ length: d * d }, () => new Array(d * d).fill(0));
  const legs = (i, j) => [[i, j, Math.SQRT1_2], [j, i, -Math.SQRT1_2]];
  let norm = 0;
  for (const [c, i, j, k, l] of terms) {
    if (!(i < j && k < l && j < d && l < d)) throw new RangeError("ladderMatrix: wedges i < j < d");
    norm += c * c;
    for (const [a1, b1, s1] of legs(i, j)) for (const [a2, b2, s2] of legs(k, l)) M[a1 * d + a2][b1 * d + b2] += c * s1 * s2;
  }
  const keys = terms.map(([, i, j, k, l]) => `${i}${j}${k}${l}`);
  if (new Set(keys).size !== keys.length) throw new RangeError("ladderMatrix: repeated term");
  const r = 1 / Math.sqrt(norm);
  return M.map((row) => row.map((x) => x * r));
}
export function aliceSpectrum(M) {
  const n = M.length;
  const S = Array.from({ length: n }, (_, i) => Array.from({ length: n }, (_, j) => {
    let s = 0;
    for (let k = 0; k < n; k++) s += M[i][k] * M[j][k];
    return s;
  }));
  return symEig(S).values.map((x) => Math.max(0, x)).sort((a, b) => b - a);
}
// the product of rung singlets (mean field) and the leg-pair vector Ψ_T = Σ_{i<j} e_ij ⊗ e_ij / √k
export function productVector(d) { return ladderMatrix(d, [[1, 0, 1, 0, 1]]); }
export function trialVector(d) {
  const terms = [];
  for (let i = 0; i < d; i++) for (let j = i + 1; j < d; j++) terms.push([1, i, j, i, j]);
  return ladderMatrix(d, terms);
}
// Statement 9(iv): ψ(t) = (e01⊗e01 + t e02⊗e02 + t e12⊗e12)/√(1 + 2t²), the same spectrum in every d >= 3
export function familyVector(t, d = 3) { return ladderMatrix(d, t === 0 ? [[1, 0, 1, 0, 1]] : [[1, 0, 1, 0, 1], [t, 0, 2, 0, 2], [t, 1, 2, 1, 2]]); }
export function familyCost(p, t) { return renyi(aliceSpectrum(familyVector(t)), p); }

// Statement 2(f): the house vector (|01⟩|01⟩ + |10⟩|10⟩ + |11⟩|11⟩)/√3 has T_p = 2 H_p(1/3, 2/3) − log₂ 3
export function houseT(p) { return 2 * renyi([1 / 3, 2 / 3], p) - log2(3); }

// the same family by its angle θ from the product: cos θ = 1/√(1 + 2t²), so t = tan θ / √2
export function familyAtAngle(p, theta) {
  if (!(theta >= 0 && theta < Math.PI / 2)) throw new RangeError("familyAtAngle: 0 <= θ < π/2");
  return familyCost(p, Math.tan(theta) / Math.SQRT2);
}
// the least angle on a grid of step h at which the family costs less than two bits (null if none up to max)
export function familyFirstBelow(p, max = 1.2, h = 0.002) {
  for (let th = h; th <= max + 1e-12; th += h) {
    if (familyAtAngle(p, th) < 2 - 1e-12) return bisect((x) => familyAtAngle(p, x) - 2, th - h, th, 1e-9);
  }
  return null;
}
