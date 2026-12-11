// fmt.test.mjs: printed numbers (manycopy/web/js/fmt.mjs) and the bounds of demos 6 and 10 as the page prints
// them. Command (from the repo root):  node --test test/manycopy/*.test.mjs
//
// 1. Directed rounding: down(x) ≤ x ≤ up(x) as numbers, on 20,000 values and at 2 to 5 decimals, with a true
//    minus sign; at a value that is exactly on the grid both give that value.
// 2. Demo 6 at d = 7, p = 4: the proved binding interval 0.18507859… to 0.32251054… prints as 0.1850 to 0.3226
//    (outwards); the proved two-copy interval prints outwards too. At order ∞ the exact value is log₂(14/6).
// 3. Demo 6, Fig. 8: at order 1 the family is not monotone (2.91830 at 0.95532 rad, 2.90104 at 1.05 rad), and
//    stays above two bits for θ ≥ 0.05; it never goes below two bits on [0, 1.05] (no ring).
// 4. Demo 10: the flag bound p(1 − p) prints rounded down.
import { test } from "node:test";
import assert from "node:assert/strict";
import { up, down, fx } from "../../manycopy/web/js/fmt.mjs";
import { twoCopy, familyAtAngle, familyFirstBelow, mInf } from "../../manycopy/web/js/renyi.mjs";
import { lowerBound } from "../../manycopy/web/js/flags.mjs";
import { DATA } from "../../manycopy/web/js/data.mjs";

const num = (t) => +t.replace("−", "-");

test("directed rounding", () => {
  let seed = 7;
  const R = () => { seed = (seed * 1103515245 + 12345) % 2147483648; return seed / 2147483648; };
  for (let i = 0; i < 20000; i++) {
    const x = (R() - 0.5) * 10 ** (4 * R() - 2), d = 2 + (i % 4);
    assert.ok(num(down(x, d)) <= x && x <= num(up(x, d)), `${x} at ${d}`);
    assert.ok(num(up(x, d)) - num(down(x, d)) <= 10 ** -d + 1e-12);
  }
  assert.equal(up(0.25, 3), "0.250");
  assert.equal(down(0.25, 3), "0.250");
  assert.equal(down(-0.1234, 2), "−0.13");
});

test("demo 6 prints its intervals outwards", () => {
  const D7 = DATA.renyi.perD.find((x) => x.d === 7);
  const c = twoCopy(4, 7, D7.zeta2);
  assert.ok(Math.abs(c.b2lo - 0.18507859) < 1e-8 && Math.abs(c.b2hi - 0.32251054) < 1e-8);
  assert.equal(down(c.b2lo, 4), "0.1850");
  assert.equal(up(c.b2hi, 4), "0.3226");
  assert.ok(num(down(c.lower, 4)) <= c.lower && num(up(c.upper, 4)) >= c.upper);
  const inf = twoCopy(Infinity, 7, D7.zeta2);
  assert.ok(inf.exact && Math.abs(inf.upper - Math.log2(14 / 6)) < 1e-15 && inf.upper === mInf(7));
  assert.equal(fx(inf.upper, 4), "1.2224");
  for (const D of DATA.renyi.perD) for (const p of [0.5, 1, 2, 3, 5]) {
    const k = twoCopy(p, D.d, D.zeta2);
    assert.ok(num(down(k.b3witness, 4)) <= k.b3witness);
  }
});

test("Fig. 8 at order 1", () => {
  assert.ok(Math.abs(familyAtAngle(1, 0.95532) - 2.91830) < 2e-5);
  assert.ok(Math.abs(familyAtAngle(1, 1.05) - 2.90104) < 2e-5);
  for (let i = 0; i <= 200; i++) { const th = 0.05 + (i / 200) * 1.0; assert.ok(familyAtAngle(1, th) > 2); }
  assert.equal(familyFirstBelow(1, 1.05), null);
});

test("demo 10 prints its bound rounded down", () => {
  for (let i = 0; i <= 100; i++) { const p = i / 100; assert.ok(num(down(lowerBound(p), 3)) <= lowerBound(p)); }
  assert.equal(down(lowerBound(0.5), 3), "0.250");
});

test("near-zero slacks: exact zero only at contacts, the rounding level, and the ticks of Fig. 9's panel", async () => {
  const { slackText, ROUNDING, unitTicks } = await import("../../manycopy/web/js/fmt.mjs");
  const P = await import("../../manycopy/web/js/plane.mjs");
  // the double-precision slacks are within 10⁻¹⁴ of their analytic values, so 10⁻¹³ is a safe floor:
  // at the four contacts and at the two-rung products of contacts (analytic 0) ...
  for (const c of P.CONTACTS) assert.ok(Math.abs(P.gap(c)) < 1e-14);
  for (const k of ["one", "entangle", "random"]) assert.ok(Math.abs(P.twoRungStats(P.tilted(P.direction(k, 1), 0)).slack) < 1e-14);
  // ... and next to the centre, where the slack is (9/4 − 3/(2 ln 2)) ε² + O(ε⁴) along (1, −1, 0)/√2
  const q = 0.5 * (4.5 - 3 / Math.LN2), v = [Math.SQRT1_2, -Math.SQRT1_2, 0];
  for (const e of [1e-4, 1e-5, 1e-6, 1e-7]) {
    const g = P.gap(v.map((x) => 1 / 3 + e * x));
    assert.ok(Math.abs(g - q * e * e) < 1e-14 + 2 * e ** 4, `ε=${e}`);
  }
  assert.ok(ROUNDING >= 10 * 1e-14);
  assert.equal(slackText(3e-16, true), `0<span class="f">exactly: a contact</span>`);
  assert.match(slackText(3e-16), /^\|·\| &lt; 10<sup>−13<\/sup>/);
  assert.match(slackText(1.54e-10), /^1\.54×10<sup>−10<\/sup><span class="f">computed/); // the critic's pointer reading
  assert.equal(slackText(0.00992), "0.00992");
  // ticks in a unit 10^e
  const T = unitTicks(-0.3e-10, 1.4e-10, 4);
  assert.equal(T.e, -10);
  assert.deepEqual(T.ticks.map((x) => +(x / 1e-10).toFixed(6)), [0, 0.5, 1]);
  assert.deepEqual(unitTicks(-3.9e-5, 0, 4).ticks.map((x) => Math.round(x / 1e-5)), [-3, -2, -1, 0]);
});
