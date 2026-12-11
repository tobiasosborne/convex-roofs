// flags.test.mjs: demo 10 (manycopy/web/js/flags.mjs), the flag formula of mc-ladder Statement 5.
// Command (from the repo root):  node --test test/manycopy/*.test.mjs
//
// 1. The four flag words have probabilities summing to 1.
// 2. b2Flag reproduces p² b₂(α) + (1 − p)² b₂(β) + p(1 − p) Δ for random inputs.
// 3. The unconditional bound p(1 − p) is largest, 1/4, at p = 1/2, and zero at p = 0, 1.
import { test } from "node:test";
import assert from "node:assert/strict";
import { flagWords, b2Flag, lowerBound } from "../../manycopy/web/js/flags.mjs";

test("flag words", () => {
  for (const p of [0, 0.2, 0.5, 0.9, 1]) assert.ok(Math.abs(flagWords(p).reduce((a, w) => a + w.prob, 0) - 1) < 1e-15);
  assert.throws(() => flagWords(1.1), RangeError);
});

test("the flag formula", () => {
  let seed = 7;
  const rnd = () => ((seed = (seed * 16807) % 2147483647) / 2147483647);
  for (let i = 0; i < 1000; i++) {
    const p = rnd(), a = rnd(), b = rnd(), D = rnd();
    assert.ok(Math.abs(b2Flag(p, a, b, D) - (p * p * a + (1 - p) * (1 - p) * b + p * (1 - p) * D)) < 1e-15);
  }
});

test("the bound", () => {
  assert.equal(lowerBound(0.5), 0.25);
  assert.equal(lowerBound(0), 0);
  assert.equal(lowerBound(1), 0);
  for (let i = 0; i <= 100; i++) assert.ok(lowerBound(i / 100) <= 0.25);
});
