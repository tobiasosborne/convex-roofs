// renyi.test.mjs: demo 6 (manycopy/web/js/renyi.mjs), the laboratory of mc-renyi. Command (from the repo
// root):  node --test test/manycopy/*.test.mjs
//
// 1. For d = 3..8, every one of the 300 two-copy rows of runs/mc-renyi/twocopy_d<d>.json is reproduced from
//    the closed forms and the certified zeta_2 of ppt_lp.json: trial cost, both ends, the bound's kind,
//    the exact flag, and the binding interval, to 1e-12. The search value is never below the lower end.
// 2. p_T(d) by bisection equals the run's trial_threshold_closed to 1e-9.
// 3. The explicit vectors: the product has four Schmidt weights 1/4; the leg-pair vector built from wedges
//    has the spectrum of Statement 7(ii) (d = 3, 4, 5).
// 4. The p = ∞ family: S_∞ equals the run's values; at every finite order tried it starts above two bits;
//    its first crossing below two bits moves towards the product as p grows, and is at angle 0 for p = ∞.
// 5. Stiffness: the run's hess_min_normal equals p/((p − 1) ln 2) at every finite p > 1.
// 6. The house vector's T_p is zero at p = 3 and log2(3/4) at p = ∞ (runs/mc-renyi/tsign.json).
// 7. The three-copy witness gives exactly (2/3) of the two-copy candidate's binding.
// 8. The trial cost is continuous next to order 1 (no cancellation in the power-sum formula).
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import * as R from "../../manycopy/web/js/renyi.mjs";

const root = resolve(dirname(fileURLToPath(import.meta.url)), "../..");
const read = (f) => JSON.parse(readFileSync(join(root, f), "utf8"));
const lp = read("runs/mc-renyi/ppt_lp.json");
const zeta = (d) => lp.certificates.find((c) => c.d === d && c.n === 2).zeta;
const P = (p) => (p === "inf" ? Infinity : p);

test("every two-copy row from the closed forms", () => {
  let n = 0;
  for (let d = 3; d <= 8; d++) {
    for (const r of read(`runs/mc-renyi/twocopy_d${d}.json`).rows) {
      const c = R.twoCopy(P(r.p), d, zeta(d));
      for (const [a, b] of [[c.trial, r.trial_closed], [c.upper, r.upper], [c.lower, r.lower], [c.b2lo, r.b2_lo], [c.b2hi, r.b2_hi]]) assert.ok(Math.abs(a - b) < 1e-12, `d=${d} p=${r.p}`);
      assert.equal(c.kind, r.lower_kind);
      assert.equal(c.exact, r.exact);
      assert.ok(r.best_found >= r.lower - 1e-9);
      n++;
    }
  }
  assert.equal(n, 300);
});

test("the trial threshold", () => {
  for (let d = 3; d <= 8; d++) assert.ok(Math.abs(R.trialThreshold(d) - read(`runs/mc-renyi/twocopy_d${d}.json`).trial_threshold_closed) < 1e-9);
});

test("explicit vectors: product and leg pairs", () => {
  const prod = R.aliceSpectrum(R.productVector(4));
  assert.ok(prod.slice(0, 4).every((x) => Math.abs(x - 0.25) < 1e-14) && prod.slice(4).every((x) => Math.abs(x) < 1e-14));
  for (const d of [3, 4, 5]) {
    const s = R.aliceSpectrum(R.trialVector(d));
    const [[a], [b, m]] = R.trialSpectrum(d);
    assert.ok(Math.abs(s[0] - a) < 1e-12);
    assert.ok(s.slice(1, 1 + m).every((x) => Math.abs(x - b) < 1e-12));
    assert.ok(s.slice(1 + m).every((x) => Math.abs(x) < 1e-12));
  }
  assert.throws(() => R.ladderMatrix(3, [[1, 1, 0, 0, 1]]), RangeError);
  assert.throws(() => R.ladderMatrix(3, [[1, 0, 1, 0, 1], [2, 0, 1, 0, 1]]), RangeError);
});

test("the p = ∞ family: soft at ∞, stiff near the product at finite p", () => {
  const x = read("runs/mc-renyi/twocopy_d3.json").pinf_instability;
  x.t.forEach((t, i) => assert.ok(Math.abs(R.familyCost(Infinity, t) - x.S_inf[i]) < 1e-12));
  const s3 = R.aliceSpectrum(R.familyVector(0.03, 3)), s5 = R.aliceSpectrum(R.familyVector(0.03, 5));
  s3.forEach((v, i) => assert.ok(Math.abs(v - s5[i]) < 1e-14)); // the same in every d
  let last = Infinity;
  for (const p of [5, 6, 10, 30, 100]) {
    assert.ok(R.familyAtAngle(p, 1e-3) > 2);
    const c = R.familyFirstBelow(p);
    assert.ok(c !== null && c < last);
    last = c;
  }
  assert.ok(R.familyFirstBelow(Infinity) < 0.002);
  assert.ok(R.familyAtAngle(Infinity, 1e-3) < 2);
  for (const p of [1.5, 2, 4]) assert.equal(R.familyFirstBelow(p), null);
});

test("stiffness of the product, from the run's Hessian", () => {
  let n = 0;
  for (let d = 3; d <= 8; d++) for (const r of read(`runs/mc-renyi/twocopy_d${d}.json`).rows) {
    if (typeof r.hess_min_normal !== "number" || !(P(r.p) > 1 && P(r.p) < Infinity)) continue;
    assert.ok(Math.abs(r.hess_min_normal - R.kappa(r.p)) < 1e-6 * R.kappa(r.p), `d=${d} p=${r.p}`);
    n++;
  }
  assert.ok(n > 100);
});

test("the house vector's correlation changes sign at p = 3", () => {
  const ts = read("runs/mc-renyi/tsign.json").house;
  assert.ok(Math.abs(R.houseT(3)) < 1e-14);
  assert.ok(Math.abs(R.houseT(Infinity) - ts.T_inf_closed) < 1e-14);
  assert.ok(Math.abs(ts.zero_of_T_p - 3) < 1e-9);
  assert.ok(R.houseT(2) > 0 && R.houseT(4) < 0);
});

test("three copies: the witness gives (2/3) of the two-copy candidate", () => {
  for (const d of [3, 4, 5]) for (const p of [1, 3, 5, 8, Infinity]) {
    const c = R.twoCopy(p, d, zeta(d));
    assert.ok(Math.abs(c.b3witness - (2 / 3) * c.b2lo) < 1e-14);
  }
  for (const d of [3, 4, 5]) for (const r of read(`runs/mc-renyi/threecopy_d${d}.json`).rows) {
    const c = R.twoCopy(P(r.p), d, zeta(d));
    assert.ok(Math.abs(c.b3witness - r.b3_lo) < 1e-12, `d=${d} p=${r.p}`);
  }
});

test("no cancellation next to order 1", () => {
  // the power-sum formula divides by 1 − p; next to p = 1 the value must stay continuous
  for (const d of [3, 5, 8]) {
    const s = R.trialCost(1, d);
    for (const e of [4e-16, 1e-12, 1e-9, 1e-7, 1e-6]) {
      assert.ok(Math.abs(R.trialCost(1 + e, d) - s) < 1e-5);
      assert.ok(Math.abs(R.trialCost(1 - e, d) - s) < 1e-5);
    }
  }
});
