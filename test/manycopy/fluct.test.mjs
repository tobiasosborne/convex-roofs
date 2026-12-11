// fluct.test.mjs: demo 7 (manycopy/web/js/fluct.mjs), mc-fluct Statements 4 and 5. Command (from the repo
// root):  node --test test/manycopy/*.test.mjs
//
// 1. p* = 2 ln 3/(2 ln 3 − 1) and p₀ = ln 3/(ln 3 − 1) equal the run's threshold and field end
//    (runs/mc-fluct/revision.json); the t² coefficient vanishes at p*.
// 2. The run's soft example (p = 2, angle 0.05; runs/mc-fluct/checks.json): coefficient and saving.
// 3. The slack along the ray is never negative for p <= p* (grid in s), is negative near s = 0 for p slightly
//    above p*, and the one-site slack is never negative up to p₀. At p = 1 the slack is h2(s) exactly.
// 4. The wedge mode counts equal the run's for d = 3..6; the wedge radius at k = 2 is 3/256.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import * as F from "../../manycopy/web/js/fluct.mjs";
import { h2 } from "../../manycopy/web/js/num.mjs";

const root = resolve(dirname(fileURLToPath(import.meta.url)), "../..");
const read = (f) => JSON.parse(readFileSync(join(root, f), "utf8"));
const checks = read("runs/mc-fluct/checks.json"), rev = read("runs/mc-fluct/revision.json");

test("thresholds", () => {
  assert.ok(Math.abs(F.pStar() - rev.flags.threshold) < 1e-12);
  assert.ok(Math.abs(F.fieldEnd() - rev.flags.field_end) < 1e-12);
  assert.ok(Math.abs(F.rankTwoCoefficient(F.pStar())) < 1e-12);
  assert.ok(F.rankTwoCoefficient(1.8) > 0 && F.rankTwoCoefficient(1.9) < 0);
});

test("the run's soft example", () => {
  const s = checks.soft_example;
  assert.ok(Math.abs(F.rankTwoCoefficient(2) - s.coefficient) < 1e-12);
  assert.ok(Math.abs(F.savingAtAngle(2, s.angle) - s.gain_bits_per_pair) < 1e-12);
});

test("slack signs", () => {
  for (let i = 1; i < 2000; i++) {
    const s = i / 2000;
    for (const p of [0.5, 1, 1.5, 1.8, F.pStar()]) assert.ok(F.twoCopySlack(p, s) >= -1e-12, `p=${p} s=${s}`);
    for (const p of [1.5, 2, 4, 10, F.fieldEnd()]) assert.ok(F.oneSiteSlack(p, s) >= -1e-12, `one site p=${p} s=${s}`);
    assert.ok(Math.abs(F.twoCopySlack(1, s) - h2(s)) < 1e-12);
  }
  assert.ok(F.twoCopySlack(1.9, 1e-3) < 0 && F.twoCopySlack(3, 1e-2) < 0);
  assert.ok(F.oneSiteSlack(12, 1e-3) < 0 || F.oneSiteSlack(12, 0.5) < 0 || [...Array(999)].some((_, i) => F.oneSiteSlack(12, (i + 1) / 1000) < 0));
  assert.throws(() => F.twoCopySlack(2, 1.5), RangeError);
});

test("wedge modes and radius", () => {
  for (const w of checks.wedge) {
    const m = F.wedgeModes(w.d);
    for (const k of ["0", "0.5", "1"]) assert.equal(m[k], w.multiplicities[k]);
    assert.equal(w.local_threshold, null);
  }
  assert.equal(F.wedgeRadius(2), 3 / 256);
  for (const p of [1.01, 2, 10, 1e6]) assert.ok(F.wedgeCoefficient(p) > 1 / (2 * Math.LN2) - 1e-12);
});
