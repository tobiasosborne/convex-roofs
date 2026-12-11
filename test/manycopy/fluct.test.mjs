// fluct.test.mjs: demo 7 (manycopy/web/js/fluct.mjs), mc-fluct Statements 4 and 5. Command (from the repo
// root):  node --test test/manycopy/*.test.mjs
//
// 1. p* = 2 ln 3/(2 ln 3 − 1) and p₀ = ln 3/(ln 3 − 1) equal the run's threshold and field end
//    (runs/mc-fluct/revision.json); the t² coefficient vanishes at p*.
// 2. The run's soft example (p = 2, angle 0.05; runs/mc-fluct/checks.json): coefficient and saving.
// 3. The slack along the ray is never negative for p <= p* (grid in s), is negative near s = 0 for p slightly
//    above p*, and the one-site slack is never negative up to p₀. At p = 1 the slack is h2(s) exactly.
// 4. The wedge mode counts equal the run's for d = 3..6; the wedge radius at k = 2 is 3/256.
// 5. The slack formed by log1p/expm1 agrees with the spectrum's Rényi entropy for s ≥ 10⁻⁴, and next to the
//    product follows its series s·k(p) − 9^{1−p} s^p/((p − 1) ln 2) + p s²/(2(p − 1) ln 2) (relative 10⁻³ at s = 10⁻⁸).
// 6. Exactly at p*: the slack is negative at t = 0.003 and positive at t = 0.01; the soft edge is 0.004945 to
//    10⁻⁶, the slack changes sign there, and below it the slack is above −10⁻¹⁰ (the caption's claim). No soft
//    edge at orders 1 and 1.8; at order 3 the slack is negative on the whole slider range (to π/4).
// 7. The pair's weights: all ¼ of uu and m·s of vv leave, m = 1/(4(1 − s)), half to each sign; the saving is m
//    times minus the slack.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import * as F from "../../manycopy/web/js/fluct.mjs";
import { h2, renyi } from "../../manycopy/web/js/num.mjs";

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

test("the slack keeps its digits next to the product", () => {
  for (const p of [1.5, F.pStar(), 2, 2.5]) {
    for (const s of [1e-4, 1e-3, 0.1, 0.5, 0.9]) {
      const viaSpectrum = renyi(F.twoCopySpectrum(s), p) - 2 * s * F.LOG2_3;
      assert.ok(Math.abs(F.twoCopySlack(p, s) - viaSpectrum) < 1e-12, `p=${p} s=${s}`);
    }
    const s = 1e-8, L = Math.LN2;
    const series = s * F.rankTwoCoefficient(p) - Math.pow(9, 1 - p) * Math.pow(s, p) / ((p - 1) * L) + p * s * s / (2 * (p - 1) * L);
    assert.ok(Math.abs(F.twoCopySlack(p, s) - series) < 1e-3 * Math.abs(series), `series at p=${p}`);
  }
});

test("at p* the next term binds, very close to the product", () => {
  const ps = F.pStar();
  assert.ok(F.slackAtAngle(ps, 0.003) < 0);
  assert.ok(F.slackAtAngle(ps, 0.01) > 0);
  const e = F.softEdge(ps);
  assert.ok(Math.abs(e - 0.004945) < 1e-6, `edge ${e}`);
  assert.ok(F.slackAtAngle(ps, e * 0.999) < 0 && F.slackAtAngle(ps, e * 1.001) > 0);
  for (let k = 1; k <= 400; k++) {
    const t = 1e-6 * Math.pow(e / 1e-6, k / 400);
    assert.ok(F.slackAtAngle(ps, t) > -1e-10);
  }
  assert.equal(F.softEdge(1), null);
  assert.equal(F.softEdge(1.8), null);
  assert.equal(F.softEdge(3), Math.PI / 4);
});

test("the tilted pair keeps the target", () => {
  for (const t of [1e-4, 0.05, 0.3, Math.PI / 4]) {
    const W = F.pairWeights(t), s = Math.sin(t) ** 2;
    assert.ok(Math.abs(W.fromUU - 0.25) < 1e-15);
    assert.ok(W.fromVV <= 0.25 + 1e-15 && Math.abs(W.fromVV - W.moved * s) < 1e-15);
    assert.ok(Math.abs(W.perSign * 2 - W.moved) < 1e-15);
    for (const p of [1.5, 2, 2.5]) assert.ok(Math.abs(F.savingAtAngle(p, t) + W.moved * F.slackAtAngle(p, t)) < 1e-15);
  }
  assert.throws(() => F.pairWeights(1));
});

test("Fig. 9 has one tilt range, 0 to π/4, and its magnified panel holds the dip at p*", () => {
  const ps = F.pStar();
  // the binding range of Statement 4 is [p*, p0]; the order slider ends at 3 < p0
  assert.ok(ps < 3 && 3 < F.fieldEnd());
  // at order 3 the slack is negative on the whole selectable range (so "every selectable tilt"), and
  // positive further out on the great circle, off the figure (the critic's +0.30289659 at t = 1)
  for (let k = 1; k <= 200; k++) assert.ok(F.slackAtAngle(3, (k / 200) * Math.PI / 4) < 0);
  assert.equal(F.softEdge(3), Math.PI / 4);
  assert.ok(Math.abs(F.slackAtAngle(3, 1) - 0.30289659) < 5e-9);
  // the magnified panel, 0 to 0.006 rad: at p* the slack dips below zero and crosses inside it
  const e = F.softEdge(ps);
  assert.ok(e < 0.006);
  assert.ok(F.slackAtAngle(ps, 0.003) < 0 && F.slackAtAngle(ps, 0.006) > 0);
  // the wedge radius is printed in full: 3/256 = 0.01171875
  assert.equal(F.wedgeRadius(2), 3 / 256);
});

test("§7: the entropy can fall at first order while a Schmidt amplitude opens (the slack cannot)", () => {
  // the critic's example: the chord ray c = (√0.9, √0.1, 0) of ρ_0.6 in the basis |ii⟩, tilted towards
  // (√0.1, −√0.9, 1)/√2; its Schmidt weights are the squared amplitudes, the third one opening as sin²t/2
  const H = (t) => {
    const a = Math.cos(t) * Math.sqrt(0.9) + Math.sin(t) * Math.sqrt(0.1) / Math.SQRT2;
    const b = Math.cos(t) * Math.sqrt(0.1) - Math.sin(t) * Math.sqrt(0.9) / Math.SQRT2;
    const c = Math.sin(t) / Math.SQRT2;
    return [a * a, b * b, c * c].reduce((s, w) => (w > 0 ? s - w * Math.log2(w) : s), 0);
  };
  assert.ok(Math.abs(H(0) - h2(0.1)) < 1e-15);
  assert.ok(Math.abs(H(0.001) - H(0) + 0.00133411) < 5e-9); // the entropy falls
  const slope = (H(1e-7) - H(-1e-7)) / 2e-7;
  assert.ok(Math.abs(slope + 1.34488528) < 1e-6);
  assert.ok(Math.abs(slope + (0.6 / Math.SQRT2) * Math.log2(9)) < 1e-6); // −(2·0.3/√2) log2 9
});
