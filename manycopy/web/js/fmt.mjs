// fmt.mjs: number formatting for the page (a true minus sign, fixed decimals, small fractions).
export function fx(x, d = 3) {
  if (!Number.isFinite(x)) return x > 0 ? "∞" : x < 0 ? "−∞" : "—";
  let s = x.toFixed(d);
  if (/^-0\.?0*$/.test(s)) s = s.slice(1);
  return s.replace(/^-/, "−");
}
// significant digits; the power of ten as HTML (<sup>), for captions and readouts only
export function sig(x, d = 3) {
  if (!Number.isFinite(x)) return fx(x);
  if (x === 0) return "0";
  const e = Math.floor(Math.log10(Math.abs(x)));
  if (e >= -3 && e < 5) return fx(x, Math.max(0, d - 1 - e));
  const m = x / 10 ** e;
  return `${fx(m, d - 1)}×10<sup>${fx(e, 0)}</sup>`;
}
const SUP = { "-": "⁻", "0": "⁰", "1": "¹", "2": "²", "3": "³", "4": "⁴", "5": "⁵", "6": "⁶", "7": "⁷", "8": "⁸", "9": "⁹" };
export function sup(n) { return String(n).split("").map((c) => SUP[c] ?? c).join(""); }
export function frac(s) { return String(s).replace(/^-/, "−"); }

// directed rounding for printed bounds: an upper bound is rounded up, a lower bound down, so the printed
// interval contains the computed one. Exact values are printed with fx, not with these.
export function up(x, d = 3) {
  if (!Number.isFinite(x)) return fx(x, d);
  const k = 10 ** d;
  return fx(Math.ceil(x * k) / k, d);
}
export function down(x, d = 3) {
  if (!Number.isFinite(x)) return fx(x, d);
  const k = 10 ** d;
  return fx(Math.floor(x * k) / k, d);
}

// A computed slack near zero. "0" only where the zero is analytic (a contact, passed as exact); a value
// below the rounding level of the computation is not printed as a digit; a small value carries that level.
// ROUNDING bounds the double-precision error of the slacks of plane.mjs (test/manycopy/fmt.test.mjs).
export const ROUNDING = 1e-13;
export function slackText(v, exact = false) {
  if (exact) return `0<span class="f">exactly: ${exact === true ? "a contact" : exact}</span>`;
  if (Math.abs(v) < ROUNDING) return `|·| &lt; 10<sup>−13</sup><span class="f">rounding level</span>`;
  if (Math.abs(v) < 1e-6) return `${sig(v, 3)}<span class="f">computed, error below 10<sup>−13</sup></span>`;
  return sig(v, 3);
}

// ticks for a linear axis on [lo, hi], written in a unit 10^e (e from the larger end): steps of 1, 2 or 5
// tenths, units or tens of units, at most `most` ticks. Returns e, the step and the tick values.
export function unitTicks(lo, hi, most = 5) {
  if (!(hi > lo)) throw new RangeError("unitTicks: hi > lo");
  const e = Math.floor(Math.log10(Math.max(Math.abs(lo), Math.abs(hi))));
  const u = 10 ** e;
  let step = 10 * u;
  for (const m of [0.1, 0.2, 0.5, 1, 2, 5]) if ((hi - lo) / (m * u) <= most) { step = m * u; break; }
  const ticks = [];
  for (let k = Math.ceil(lo / step - 1e-9); k * step <= hi * (1 + 1e-12) + 1e-300; k++) ticks.push(k * step || 0);
  return { e, step, ticks, decimals: step < u ? 1 : 0 };
}
