// chain.test.mjs: demo 9 (manycopy/web/js/chain.mjs), the pairings of mc-infinite. Command (from the repo
// root):  node --test test/manycopy/*.test.mjs
//
// 1. Both pairings are perfect matchings of the sites -R+1..R (every site in exactly one pair, R large).
// 2. Reflected pairs: a centred window cuts nothing, a one-sided window of length m cuts m pairs.
// 3. Shell pairs: the centred cut count by enumeration equals the closed form 2·min(m − s + 1, 3s − 1 − m)
//    for m = 1..300; the density is s/(2s − 1) at m = 2s − 1 (tending to the upper density 1/2) and 0 at m = 3s − 1.
import { test } from "node:test";
import assert from "node:assert/strict";
import * as C from "../../manycopy/web/js/chain.mjs";

test("perfect matchings", () => {
  for (const kind of ["shell", "reflect"]) {
    const R = 728, seen = new Map();
    for (const [j, k] of C.pairs(kind, R)) for (const x of [j, k]) seen.set(x, (seen.get(x) || 0) + 1);
    for (let x = -R + 1; x <= R; x++) assert.equal(seen.get(x), 1, `${kind} site ${x}`);
  }
});

test("reflected pairs", () => {
  for (let m = 1; m <= 300; m++) {
    assert.equal(C.windowEntropy("reflect", "centred", m).cuts, 0);
    assert.equal(C.windowEntropy("reflect", "one-sided", m).cuts, m);
  }
});

test("shell pairs, closed form and densities", () => {
  for (let m = 1; m <= 300; m++) assert.equal(C.windowEntropy("shell", "centred", m).cuts, 2 * C.shellCutsPerSide(m));
  for (const s of [3, 9, 27, 81]) {
    assert.ok(Math.abs(C.windowEntropy("shell", "centred", 2 * s - 1).density - s / (2 * s - 1)) < 1e-15);
    assert.equal(C.windowEntropy("shell", "centred", 3 * s - 1).cuts, 0);
  }
});
