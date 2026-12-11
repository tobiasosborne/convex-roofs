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
