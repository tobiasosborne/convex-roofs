// bosons.mjs: demo 8, two large numbers (bo-limits Statements 2–3, mc-bosons, sh-rates-2 Statement 6(ix)).
// No drawing code.
import { log2Factorial, log2, symEig, shannon, h2, Fhouse, bisect } from "./num.mjs";
import { chord } from "./ladder.mjs";

// The fixed-N cap of bo-limits Statement 2: the yield per site is at most log2(N!)/(2 N n), any state.
export function fixedNCap(N, n) {
  if (!(N >= 1 && n >= 1)) throw new RangeError("fixedNCap: N, n >= 1");
  return log2Factorial(N) / (2 * N * n);
}

const LOG2E = log2(Math.E);
// For N = 2^L with L > 40 (where N! is out of reach, and N itself overflows past L = 1023), an upper bound
// on the cap from L alone. ln k ≤ ∫_k^{k+1} ln x dx for k ≥ 1 gives ln N! = Σ_{k=2}^{N-1} ln k + ln N ≤
// ∫_1^N ln x dx + ln N = N ln N − N + 1 + ln N, so in bits log2(N!) ≤ N L − (N − 1) log2 e + L and
// log2(N!)/(2Nn) ≤ (L − log2 e + (L + log2 e) 2^−L)/(2n). The last term is below 10^−10 at L > 40.
export function capFromLog2N(L, n) {
  if (!(L >= 0 && n >= 1)) throw new RangeError("capFromLog2N: L >= 0, n >= 1");
  return (L - LOG2E + (L + LOG2E) * Math.pow(2, -L)) / (2 * n);
}
// bo-limits Statement 3 for a pure rung of entanglement S: the upper bound min(S, log2(N!)/(2Nn)), and
// the scaled limit min(S, gamma/2) when log2 N / n -> gamma. For a maximally entangled rung (a Bell pair,
// S = 1) also the absolute lower bound min(n S, log2(N)/2) - c0, divided by n, c0 = 1 + log2(e)/2.
export const C0 = 1 + 0.5 * log2(Math.E);
export function pureLevel(S, n, log2N) {
  if (!(S >= 0 && S <= 1)) throw new RangeError("pureLevel: S in [0, 1] (a qubit rung)");
  const upper = Math.min(S, log2N > 40 ? capFromLog2N(log2N, n) : fixedNCap(Math.pow(2, log2N), n));
  const gamma = log2N / n;
  const lowerBell = S === 1 ? Math.max(0, Math.min(1, log2N / (2 * n)) - C0 / n) : null;
  return { gamma, limit: Math.min(S, gamma / 2), upper: Math.max(0, upper), lowerBell };
}

// ── sh-rates-2 Statement 6(ix): two sources of rho_{1/2} = (I + X/2)/2 on the house support, two bosons ──
// Logical words 00, 01, 10, 11 of the two bosons' rungs; a ray r gives the two-boson block r ⊗ r.
function outer(v) { return v.map((x) => v.map((y) => x * y)); }
function kron2(v) { return [v[0] * v[0], v[0] * v[1], v[1] * v[0], v[1] * v[1]]; }
function addTo(M, A, w) { for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) M[i][j] += w * A[i][j]; }

export function blockOf(atoms) {
  const M = Array.from({ length: 4 }, () => [0, 0, 0, 0]);
  for (const [w, v] of atoms) addTo(M, outer(kron2(v)), w);
  return M;
}
// the Bell source: Phi+ with probability 3/4, Phi- with 1/4 (logical (1, ±1)/sqrt 2)
export function bellSource() { const r = Math.SQRT1_2; return [[0.75, [r, r]], [0.25, [r, -r]]]; }
// the flat source: the two chord rays of rho_{1/2}, probability 1/2 each (their overlap is 1/2)
export function flatSource() { const { u, v } = chord(0.5); return [[0.5, u], [0.5, v]]; }

// distillation rate per use per boson of the mixed block lambda·Bell + (1 - lambda)·flat (n = 1, N = 2):
// on a correlated support it is S(Bob) - S(block) (sh-rates Statement 7), Bob's state the diagonal.
export function sourceRate(lambda) {
  if (!(lambda >= 0 && lambda <= 1)) throw new RangeError("sourceRate: lambda in [0, 1]");
  const G = Array.from({ length: 4 }, () => [0, 0, 0, 0]);
  addTo(G, blockOf(bellSource()), lambda);
  addTo(G, blockOf(flatSource()), 1 - lambda);
  const bob = shannon([G[0][0], G[1][1], G[2][2], G[3][3]]);
  const whole = shannon(symEig(G).values.map((x) => Math.max(0, x)));
  return (bob - whole) / 2;
}
export function costAtHalf() { return Fhouse(0.5); } // E_C = E_F = F(1/2) on the house support
export function bellRate(N) { return 1 - h2(0.25) / N; } // the Bell-product source, every n
export function lambdaStar() { return bisect((l) => sourceRate(l) - costAtHalf(), 0, 1, 1e-13); }

// the lattice points (n, log₂N) = k·(n′, l′), k = 1, 2, …, on the ray of fixed γ = l/n through (n, l), with
// (n′, l′) the reduced direction and n up to nMax: the finite readings whose limit is min(S, γ/2)
export function rayPoints(n, l, nMax = 400) {
  if (!(Number.isInteger(n) && n >= 1 && Number.isInteger(l) && l >= 0)) throw new RangeError("rayPoints: integers n >= 1, l >= 0");
  if (l === 0) return Array.from({ length: Math.min(40, nMax) }, (_, k) => ({ n: k + 1, l: 0 }));
  let a = n, b = l;
  while (b) [a, b] = [b, a % b];
  const dn = n / a, dl = l / a, out = [];
  for (let k = 1; k * dn <= nMax; k++) out.push({ n: k * dn, l: k * dl });
  return out;
}
