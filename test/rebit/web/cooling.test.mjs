// cooling.test.mjs: the page's own mathematics (rebit/web/js/cooling.mjs and roof.mjs, the code the page
// "Cooling" inlines) against runs/rebit/rb-analysis/cooling.json and checks.json (written by
// test/rebit/rb-analysis/check_rb_analysis.py, which shares no code with the page) and against
// runs/rebit/core/roof.csv.
// Command (from the repo root):  node --test test/rebit/web/cooling.test.mjs
//
// 1. cooling.json: for the five costs at m = 0.35 + 0.2i and its twelve temperatures (1 to 10⁻³), the
//    page's fit on 8192 angles gives the data's intercept a, slope b, price, average cost (1e-9) and
//    relative entropy (1e-8), and its density at the data's 720 angles (relative to max(1, p): 1e-8).
// 2. roof.csv: the roof under the page (coldLimit's roof) at every spec point with |m| < 1, within 1e-6
//    (polynomials) and 1e-5 (entropy); where the roof's mixture is the only one, the weights cooling
//    selects are the data's atoms; where it ties (cos 4θ inside its square), the data's mixture lies
//    inside the page's ranges of weights.
// 3. checks.json (the node's own checks): the four corner masses of cos 4θ at τ = 10⁻⁴ (at m = 0 and at
//    0.35 + 0.2i) and the node's product formula ¼(1 + s√2 z)(1 + t√2 x) for the selected weights; the
//    unequal wells at m = 0, τ = 10⁻⁵ (narrow pair 1/3 in all); the von Mises k for |m| = 0.45, 0.99;
//    the corrected price of cos 4θ at the centre, (R_τ + 1)/τ − ½ log(1/τ), at τ = 10⁻², 10⁻³, 10⁻⁴.
// 4. The node's statements on the page's functions (numerical, not proofs): the price and the average
//    cost fall as τ falls and the relative entropy rises (Statement 5); at τ = 10⁻⁵ the price is
//    ½τ log(1/τ) + τ Σ w log(w/A) above the roof to within 10⁻⁴ τ, the average cost τ/2 (10⁻⁴ τ) above it, and
//    the mass near each contact is the selected weight to 10⁻⁵ (Statements 3, 4), for all six costs;
//    very hot (τ = 10⁶) the spread is the von Mises law (Statement 2, f = 0) to 10⁻⁵.
// 5. The built page print/out/artifacts/rebit-cooling.html inlines roof.mjs and cooling.mjs verbatim
//    (but `export`, and cooling.mjs's import line), and no longer says "narrower wells win less".
// 6. Critique r1 (reviews/critic-web-cooling-r1.md), blocking findings 1 and 2 (both failed on the r1 page:
//    scratch/rebit-web-cooling/block-maths.mjs): the quartic at m = 0.6 − 0.1i has a certified roof at most the
//    cost of the critic's feasible mixture (a linear programme on 36 000 angles, −1.0461869254700882) and three
//    contacts; on a grid of states in |m| ≤ 0.95 (step 0.05), for all six costs, every roof the page shows is
//    certified to 10⁻⁹ and every set of cold weights is a mixture with mean m; the unequal wells at
//    m = −0.35 + 0.6i select weights with mean m, the largest at the upper corner (≈ 0.617); the four-corner
//    solver agrees with Newton's method on the dual wherever both run (10⁻⁸).
// 7. Critique r2 (reviews/critic-web-cooling-r2.md), finding 4 (failed on the r2 page: the contact objects had no
//    per-well test, and the page's own test read the entropy's floating-point g″ at π as finite): the entropy at
//    m = ±0.2 (and on its whole real axis) touches at 0 and π, and neither well counts as a parabola at the
//    bottom, so the page states no √τ width there; every contact of the five trigonometric costs on the grid does.
// 8. Critique r3 (reviews/critic-web-cooling-r3.md), finding 4 between grid points (failed on the r3 page: its
//    contacts had no notion of a kink, and fixed difference steps crossed the entropy's kink at π): the sentence
//    "not a parabola" only on a kink, nothing where the check is unsure.
// 9. Critique r3 in the browser (headless Chrome; failed on the r3 page, scratch/rebit-web-cooling/r4/before.html):
//    finding 4 on the critic's keyboard path, and the new finding: either line of a plate-4 end label lights its own
//    point, at 1280, 360 and 320 px.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync, existsSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { spawnSync } from "node:child_process";
import { EXAMPLES, trigCost, buildHull, specPoints } from "../../../rebit/web/js/roof.mjs";
import { costGrid, fitGibbs, densityAt, coldLimit, arcMasses, leadingGap, vonMises, vonMisesK, WELLS, hullsOf, checkWeights, maxEntWeights, ROOF_TOL, quadraticWell } from "../../../rebit/web/js/cooling.mjs";
import * as CM from "../../../rebit/web/js/cooling.mjs";
import { inlineMaths, inlineApp } from "../../../rebit/web/build.mjs";

const root = resolve(dirname(fileURLToPath(import.meta.url)), "../../..");
const RUNS = join(root, "runs/rebit/rb-analysis");
const CSV = join(root, "runs/rebit/core/roof.csv");
const BUILT = join(root, "print/out/artifacts/rebit-cooling.html");
const cooling = JSON.parse(readFileSync(join(RUNS, "cooling.json"), "utf8"));
const checks = JSON.parse(readFileSync(join(RUNS, "checks.json"), "utf8"));
const COSTS = { ...EXAMPLES, wells: { make: () => trigCost(WELLS.a) } };
const made = {};
const get = (key) => (made[key] ||= (() => { const cost = COSTS[key].make(); return { cost, hull: buildHull(cost, 360) }; })());

// 1 ─────────────────────────────────────────────────────────────────────────────────────────────
test("cooling.json: the page's fit is the data's, at every cost and temperature", () => {
  const [mx, my] = cooling.mean;
  const worst = { a: 0, b: 0, value: 0, meanCost: 0, relEnt: 0, density: 0 };
  for (const [key, rows] of Object.entries(cooling.series)) {
    const { cost } = get(key), G = costGrid(cost, 8192);
    let b = null;
    for (const row of rows) {
      const F = fitGibbs(G, mx, my, row.tau, b);
      b = F.b;
      const e = {
        a: Math.abs(F.a - row.a), b: Math.hypot(F.b[0] - row.b[0], F.b[1] - row.b[1]), value: Math.abs(F.value - row.value),
        meanCost: Math.abs(F.meanCost - row.mean_cost), relEnt: Math.abs(F.relEnt - row.relative_entropy), density: 0,
      };
      cooling.theta.forEach((t, i) => { e.density = Math.max(e.density, Math.abs(densityAt(cost, F, t, row.tau) - row.density[i]) / Math.max(1, row.density[i])); });
      for (const k in e) worst[k] = Math.max(worst[k], e[k]);
    }
  }
  console.log("  cooling.json, largest differences:", Object.entries(worst).map(([k, v]) => `${k} ${v.toExponential(1)}`).join(", "));
  for (const k of ["a", "b", "value", "meanCost"]) assert.ok(worst[k] < 1e-9, `${k}: ${worst[k]}`);
  assert.ok(worst.relEnt < 1e-8, `relEnt: ${worst.relEnt}`);
  assert.ok(worst.density < 1e-8, `density: ${worst.density}`);
});

// 2 ─────────────────────────────────────────────────────────────────────────────────────────────
test("roof.csv: the roof and the cold weights under the page", (t) => {
  if (!existsSync(CSV)) { t.skip("runs/rebit/core/roof.csv does not exist: comparison not run"); return; }
  const lines = readFileSync(CSV, "utf8").split(/\r?\n/).filter((l) => l && !l.startsWith("#"));
  const head = lines[0].split(","), col = (n) => head.indexOf(n);
  const [ic, ix, iy, iv, ia] = ["cost", "re_m", "im_m", "roof", "atoms"].map(col);
  const worst = {}, wErr = {};
  let n = 0, ties = 0;
  for (const line of lines.slice(1)) {
    const f = line.split(","), key = f[ic], mx = +f[ix], my = +f[iy];
    if (!EXAMPLES[key] || Math.hypot(mx, my) >= 1 - 1e-9) continue;
    const { cost, hull } = get(key), C = coldLimit(cost, mx, my, hull);
    worst[key] = Math.max(worst[key] || 0, Math.abs(C.roof.value - +f[iv]));
    const atoms = f[ia].split(";").map((s) => s.split(":").map(Number)).filter(([, w]) => w > 1e-9);
    const find = (t) => C.contacts.find((c) => Math.abs(Math.atan2(Math.sin(c.t - t), Math.cos(c.t - t))) < 1e-5);
    for (const [t, w] of atoms) {
      const c = find(t);
      assert.ok(c, `${key} at ${mx},${my}: the data's atom at ${t} is not a contact of the page`);
      if (C.tie) assert.ok(w >= c.lo - 1e-7 && w <= c.hi + 1e-7, `${key} at ${mx},${my}: weight ${w} outside [${c.lo}, ${c.hi}]`);
      else wErr[key] = Math.max(wErr[key] || 0, Math.abs(c.w - w));
    }
    if (C.tie) ties++;
    n++;
  }
  console.log(`  roof.csv: ${n} points (${ties} ties); roof differences`, Object.entries(worst).map(([k, v]) => `${k} ${v.toExponential(1)}`).join(", "),
    "; weight differences", Object.entries(wErr).map(([k, v]) => `${k} ${v.toExponential(1)}`).join(", "));
  for (const [k, v] of Object.entries(worst)) assert.ok(v <= (k === "ent" ? 1e-5 : 1e-6), `${k}: ${v}`);
  for (const [k, v] of Object.entries(wErr)) assert.ok(v <= 1e-6, `${k} weights: ${v}`);
  assert.ok(ties > 0, "some spec points of cos 4θ lie strictly inside its square");
});

// 3 ─────────────────────────────────────────────────────────────────────────────────────────────
test("checks.json: the square's corners, the node's product formula", () => {
  const { cost, hull } = get("c4"), G = costGrid(cost, 16384);
  for (const ex of checks.examples.square) {
    const [mx, my] = ex.mean, F = fitGibbs(G, mx, my, ex.tau);
    const C = coldLimit(cost, mx, my, hull);
    assert.ok(C.tie && C.contacts.length === 4, "a flat square with four corners");
    // the data's quadrants are [0, π/2), [π/2, π), ...: corners 0.25π, 0.75π, 1.25π, 1.75π, in order
    const m = arcMasses(G, F.w, C.contacts.map((c) => c.t));
    ex.masses.forEach((v, q) => assert.ok(Math.abs(m[q] - v) < 1e-6, `mass ${q}: ${m[q]} vs ${v}`));
    ex.limiting_masses.forEach((v, q) => assert.ok(Math.abs(C.contacts[q].w - v) < 1e-12, `selected ${q}: ${C.contacts[q].w} vs ${v}`));
    const s2 = Math.SQRT2, prod = [[1, 1], [-1, 1], [-1, -1], [1, -1]].map(([s, t]) => 0.25 * (1 + s * s2 * mx) * (1 + t * s2 * my));
    prod.forEach((v, q) => assert.ok(Math.abs(C.contacts[q].w - v) < 1e-12));
  }
});

test("checks.json: unequal wells, von Mises, the sharp rate at the centre", () => {
  const W = get("wells"), G = costGrid(W.cost, 16384), u = checks.examples.unequal_widths;
  const F = fitGibbs(G, 0, 0, u.tau), C = coldLimit(W.cost, 0, 0, W.hull);
  const m = arcMasses(G, F.w, C.contacts.map((c) => c.t));
  const horiz = C.contacts.reduce((s, c, j) => s + (Math.abs(Math.sin(c.t)) < 1e-6 ? m[j] : 0), 0);
  const horizSel = C.contacts.reduce((s, c) => s + (Math.abs(Math.sin(c.t)) < 1e-6 ? c.w : 0), 0);
  assert.ok(Math.abs(horiz - u.horizontal_mass) < 1e-7, `horizontal mass ${horiz} vs ${u.horizontal_mass}`);
  assert.ok(Math.abs(horizSel - u.limiting_mass) < 1e-12, `selected ${horizSel} vs ${u.limiting_mass}`);
  for (const b of checks.examples.bessel) assert.ok(Math.abs(vonMisesK(b.radius) - b.k) < 1e-9 * Math.max(1, b.k), `k at r = ${b.radius}`);
  const c4 = get("c4"), G4 = costGrid(c4.cost, 16384);
  for (const r of checks.examples.sharp_rate) {
    const F4 = fitGibbs(G4, 0, 0, r.tau), corr = (F4.value + 1) / r.tau - 0.5 * Math.log(1 / r.tau);
    assert.ok(Math.abs(corr - r.corrected_gap) < 1e-7, `τ = ${r.tau}: ${corr} vs ${r.corrected_gap}`);
  }
});

// 4 ─────────────────────────────────────────────────────────────────────────────────────────────
test("Statements 2–5 on the page's functions: monotone, the leading terms, the selected weights", () => {
  const states = [[0.35, 0.2]];
  const report = [];
  for (const key of Object.keys(COSTS)) {
    const { cost, hull } = get(key);
    for (const [mx, my] of key === "c4" || key === "wells" ? [...states, [0, 0]] : states) {
      const C = coldLimit(cost, mx, my, hull), R = C.roof.value, G = costGrid(cost, 16384), Gs = costGrid(cost, 4096);
      // monotone along the page's own sweep
      let b = null, prev = null;
      for (let i = 0; i <= 40; i++) {
        const t = 10 ** (1 - i / 8), F = fitGibbs(Gs, mx, my, t, b, 1e-9);
        b = F.b;
        assert.ok(F.value >= R - 1e-12 && F.meanCost >= R - 1e-12, `${key}: below the roof at τ = ${t}`);
        if (prev) {
          assert.ok(F.value < prev.value, `${key}: the price rises at τ = ${t}`);
          assert.ok(F.meanCost < prev.meanCost, `${key}: the average cost rises at τ = ${t}`);
          assert.ok(F.relEnt > prev.relEnt, `${key}: the relative entropy falls at τ = ${t}`);
        }
        prev = F;
      }
      // the cold end
      const tau = 1e-5, F = fitGibbs(G, mx, my, tau, b);
      const lead = (F.value - R - leadingGap(tau, C.H)) / tau, costGap = (F.meanCost - R) / tau;
      const mass = arcMasses(G, F.w, C.contacts.map((c) => c.t));
      const wErr = Math.max(...C.contacts.map((c, j) => Math.abs(mass[j] - c.w)));
      report.push(`${key}@${mx},${my}: lead ${lead.toExponential(1)}, cost/τ ${costGap.toFixed(5)}, weights ${wErr.toExponential(1)}`);
      assert.ok(C.ok, `${key}: quadratic wells`);
      assert.ok(Math.abs(lead) < 1e-4, `${key}: price − roof − leading terms = ${lead} τ`);
      assert.ok(Math.abs(costGap - 0.5) < 1e-4, `${key}: average cost − roof = ${costGap} τ`);
      assert.ok(wErr < 1e-5, `${key}: masses ${mass} vs selected ${C.contacts.map((c) => c.w)}`);
    }
  }
  console.log("  at τ = 10⁻⁵:\n   " + report.join("\n   "));
});

test("very hot, every cost gives the von Mises law", () => {
  for (const key of Object.keys(COSTS)) {
    const { cost } = get(key), G = costGrid(cost, 4096);
    for (const [mx, my] of [[0.35, 0.2], [-0.6, 0.1], [0, 0]]) {
      const F = fitGibbs(G, mx, my, 1e6), V = vonMises(mx, my);
      let e = 0;
      for (let j = 0; j < 360; j++) { const t = (2 * Math.PI * j) / 360; e = Math.max(e, Math.abs(densityAt(cost, F, t, 1e6) - V.p(t))); }
      assert.ok(e < 1e-5, `${key} at ${mx},${my}: ${e}`);
    }
  }
});

// 5 ─────────────────────────────────────────────────────────────────────────────────────────────
test("the built page inlines the modules tested here", (t) => {
  if (!existsSync(BUILT)) { t.skip("print/out/artifacts/rebit-cooling.html not built yet (node rebit/web/build.mjs cooling)"); return; }
  const html = readFileSync(BUILT, "utf8");
  const roof = inlineMaths(readFileSync(join(root, "rebit/web/js/roof.mjs"), "utf8"));
  const cool = inlineApp(inlineMaths(readFileSync(join(root, "rebit/web/js/cooling.mjs"), "utf8")));
  assert.ok(html.includes(roof), "roof.mjs inlined verbatim");
  assert.ok(html.includes(cool), "cooling.mjs inlined verbatim");
  assert.ok(!/^import /m.test(html), "no import left");
  assert.ok(!/narrower wells win less/.test(html), "the r1 width rule is gone");
});

// 6 ─────────────────────────────────────────────────────────────────────────────────────────────
test("critique r1, findings 1 and 2: every roof certified, every set of cold weights a mixture with mean m", () => {
  {
    const { cost, hull } = get("q4"), C = coldLimit(cost, 0.6, -0.1, hull);
    assert.ok(C.certified && C.roof.err <= ROOF_TOL, `quartic at 0.6 − 0.1i: err ${C.roof.err}`);
    assert.ok(C.roof.value <= -1.0461869254700882 + 1e-12, `quartic roof ${C.roof.value} above a feasible mixture`);
    assert.equal(C.contacts.length, 3, "three contacts");
  }
  {
    const { cost, hull } = get("wells"), C = coldLimit(cost, -0.35, 0.6, hull);
    const w = C.contacts.map((c) => c.w), ts = C.contacts.map((c) => c.t);
    assert.ok(C.wOk && checkWeights(w, ts, -0.35, 0.6, 1e-9), `wells weights ${w}`);
    const top = C.contacts.reduce((p, q) => (q.w > p.w ? q : p));
    assert.ok(Math.abs(top.t - Math.PI / 2) < 1e-6 && Math.abs(top.w - 0.617) < 1e-3, `largest ${top.w} at ${top.t}`);
  }
  let n = 0, ties = 0, dual = 0;
  for (const key of Object.keys(COSTS)) {
    const { cost, hull } = get(key), H = hullsOf(cost, hull);
    for (let x = -0.95; x <= 0.95 + 1e-9; x += 0.05) for (let y = -0.95; y <= 0.95 + 1e-9; y += 0.05) {
      if (Math.hypot(x, y) > 0.95) continue;
      const C = coldLimit(cost, x, y, H);
      n++;
      assert.ok(C.certified, `${key} at ${x},${y}: roof bracket ${C.roof.err}`);
      const w = C.contacts.map((c) => c.w), ts = C.contacts.map((c) => c.t);
      assert.ok(C.wOk && checkWeights(w, ts, x, y, 1e-7), `${key} at ${x},${y}: weights ${w}`);
      if (C.tie) {
        ties++;
        const d = maxEntWeights(ts, C.contacts.map((c) => c.A), x, y);
        if (d && checkWeights(d, ts, x, y, 1e-9)) dual = Math.max(dual, ...d.map((v, j) => Math.abs(v - w[j])));
      }
    }
  }
  assert.ok(dual < 1e-8, `four corners vs dual Newton: ${dual}`);
  console.log(`  ${n} states, all certified; ${ties} ties; four-corner vs dual ${dual.toExponential(1)}`);
});

// 7 ─────────────────────────────────────────────────────────────────────────────────────────────
test("critique r2, finding 4: a width only where the well is a parabola at the bottom", () => {
  const { cost, hull } = get("ent"), H = hullsOf(cost, hull);
  for (let x = -0.95; x <= 0.95 + 1e-9; x += 0.05) {
    const C = coldLimit(cost, x, 0, H);
    assert.ok(C.certified, `entropy at ${x}: roof`);
    for (const c of C.contacts) {
      const d = Math.min(Math.abs(Math.sin(c.t / 2)), Math.abs(Math.cos(c.t / 2)));
      assert.ok(d < 1e-6, `entropy at ${x}: contact ${c.t} not at 0 or π`);
      assert.equal(c.quad, false, `entropy at ${x}: the well at ${c.t} (g″ read as ${c.g2}) is not a parabola`);
    }
    assert.equal(C.ok, false, `entropy at ${x}: the node's quadratic-well rule does not apply`);
  }
  // off the real axis the entropy's contacts are smooth points, and their wells are parabolas
  for (const [x, y] of [[-0.3, 0.5], [0.35, 0.2], [0, 0.6]]) {
    const C = coldLimit(cost, x, y, H);
    assert.ok(C.contacts.length && C.contacts.every((c) => c.quad === true), `entropy at ${x},${y}: ${C.contacts.map((c) => c.g2)}`);
  }
  for (const key of ["sq", "c3", "c4", "q4", "wells"]) {
    const { cost: f, hull: h } = get(key), Hf = hullsOf(f, h);
    for (let x = -0.9; x <= 0.9 + 1e-9; x += 0.15) for (let y = -0.9; y <= 0.9 + 1e-9; y += 0.15) {
      if (Math.hypot(x, y) > 0.95) continue;
      for (const c of coldLimit(f, x, y, Hf).contacts) assert.equal(c.quad, true, `${key} at ${x},${y}: well at ${c.t}, g″ ${c.g2}`);
    }
  }
  // the test itself: a parabola passes, θ² log(1/θ) does not
  const par = { f: (t) => 1 - Math.cos(t) }, flat = { a: 0, b1: 0, b2: 0 };
  assert.ok(quadraticWell(par, flat, 0, 1));
  const steep = { f: (t) => { const u = Math.abs(Math.sin(t / 2)); return u ? -u * u * Math.log(u) : 0; } };
  assert.ok(!quadraticWell(steep, flat, 0, 52), "a well steeper than a parabola, read with a finite g″");
});

// 8 ─────────────────────────────────────────────────────────────────────────────────────────────
// Critique r3 (reviews/critic-web-cooling-r3.md), finding 4, between grid points. The sentence "well not a
// parabola" belongs only to a contact on a kink of the cost (the entropy at 0 and π, i.e. on its real axis,
// where rb-analysis Statement 4's hypothesis fails); it is decided from the cost and the contact, not from
// difference steps. Near a kink the curvature check is run with steps that stay on the contact's side of it,
// and a width is stated only where that check passes and the peak lies well inside the checked part; else
// nothing. The critic's state: the keyboard path to m = 0.94478 − 0.00054945i, τ = 10⁻⁴, whose contacts
// (sin θ = Im m) are smooth wells of curvature 10.387 that r3 labelled "not a parabola".
test("critique r3, finding 4: 'not a parabola' only on the entropy's real axis, nothing where unsure", () => {
  const peakWidth = CM.peakWidth;
  assert.equal(typeof peakWidth, "function", "cooling.mjs states what may be said of a peak (peakWidth)");
  const { cost, hull } = get("ent"), H = hullsOf(cost, hull);
  const exact = (t) => -1 / Math.LN2 - Math.log2(Math.abs(Math.tan(t / 2))) / Math.cos(t);  // g″ off the axis (sin θ = Im m)
  const offAxis = [[0.9447801802753358, -0.0005494547078593731], [-0.2, 0.001], [-0.2, -0.002], [0.5, 1e-7], [0.3, -1e-9], [-0.6, 0.004]];
  for (const [x, y] of offAxis) {
    const C = coldLimit(cost, x, y, H);
    assert.ok(C.certified && C.contacts.length === 2, `entropy at ${x},${y}: two contacts`);
    for (const c of C.contacts) {
      assert.ok(Math.abs(Math.sin(c.t) - y) < 1e-7, `entropy at ${x},${y}: contact ${c.t} has sin θ = Im m`);
      assert.notEqual(c.well, "kink", `entropy at ${x},${y}: the contact ${c.t} is not on a kink`);
      for (const tau of [1e-4, 1e-3, 1e-2]) {
        const P = peakWidth(c, tau);
        assert.ok(!P || !P.notParabola, `entropy at ${x},${y}, τ ${tau}: "not a parabola" at the smooth contact ${c.t}`);
        if (P) {
          assert.ok(c.well === "parabola" && P.width <= c.kinkDist / 4, `entropy at ${x},${y}, τ ${tau}: width ${P.width} beside a kink ${c.kinkDist} away`);
          assert.ok(Math.abs(c.g2 / exact(c.t) - 1) < 1e-4, `g″ ${c.g2} vs ${exact(c.t)}`);
        }
      }
    }
  }
  // the critic's state itself: the peaks (√(τ/g″) ≈ 0.003) are wider than the distance to the kink: say nothing
  const K = coldLimit(cost, 0.9447801802753358, -0.0005494547078593731, H);
  for (const c of K.contacts) {
    assert.ok(Math.abs(c.g2 / 10.387 - 1) < 1e-3, `curvature ${c.g2}`);
    assert.equal(peakWidth(c, 1e-4), null, `at the critic's state the contact ${c.t} gets no width and no sentence`);
  }
  // on the real axis both contacts are kinks, at every temperature
  for (const x of [-0.95, -0.2, 0, 0.2, 0.9]) for (const c of coldLimit(cost, x, 0, H).contacts) {
    assert.equal(c.well, "kink", `entropy at ${x}: ${c.t}`);
    for (const tau of [1e-4, 1e-2]) assert.ok(peakWidth(c, tau)?.notParabola === true, `entropy at ${x}: sentence at ${c.t}`);
  }
  // far from the axis the entropy's wells keep their width; the polynomial costs never meet a kink
  for (const c of coldLimit(cost, 0.35, 0.2, H).contacts) assert.ok(peakWidth(c, 1e-4)?.width > 0, `entropy at 0.35 + 0.2i: ${c.t}`);
  for (const key of ["sq", "c3", "c4", "q4", "wells"]) {
    const { cost: f, hull: h } = get(key), Hf = hullsOf(f, h);
    for (const [x, y] of [[0, 0], [0.35, 0.2], [-0.5, 0.4], [0.6, -0.1]]) for (const c of coldLimit(f, x, y, Hf).contacts) {
      assert.equal(c.well, "parabola", `${key} at ${x},${y}: ${c.t}`);
      assert.ok(peakWidth(c, 1e-4)?.width > 0, `${key} at ${x},${y}: width at ${c.t}`);
    }
  }
});

// 9 ─────────────────────────────────────────────────────────────────────────────────────────────
// Critique r3 in the browser, on the built page (headless Chrome through the repository's Python playwright;
// skipped where that is missing): (finding 4) the critic's keyboard path to the entropy near its real axis
// prints neither "not a parabola" nor a width, and m = −0.2 still prints the sentence; (new) for cos 4θ at
// m = 0.69 + 0.64i, τ = 10⁻⁴, pointing at either line of the plate-4 label "0.047 / at 1.75π" lights 1.75π
// and plate 2 reports its own shaded area 0.047, at 1280 px (light) and 360 and 320 px (dark).
const PROBE = String.raw`
import json, sys
from playwright.sync_api import sync_playwright
url = sys.argv[1]
def frame(p): p.evaluate('() => new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))')
out = {}
with sync_playwright() as pw:
    b = pw.chromium.launch(channel='chrome')
    p = b.new_page(viewport={'width':1280,'height':800}, reduced_motion='reduce')
    p.goto(url); p.evaluate('document.fonts.ready')
    p.locator('[data-k=wells]').click(); p.locator('[data-k=ent]').click(); p.locator('#tslider').press('End')
    disc = p.locator('#v-circ')
    for _ in range(10): disc.press('Shift+ArrowRight')
    disc.press('Shift+ArrowUp'); disc.press('Shift+ArrowDown'); frame(p)
    txt = lambda: p.evaluate("() => [...document.querySelectorAll('#v-unr text')].map(t=>t.textContent).join(' | ')")
    out['keyboard'] = {'m': p.evaluate('() => coolingPage.state().m'), 'text': txt()}
    p.evaluate("() => {coolingPage.setM(-0.2, 0)}"); frame(p)
    out['axis'] = txt()
    p.close()
    out['hover'] = []
    for w, scheme in [(1280,'light'),(360,'dark'),(320,'dark')]:
        p = b.new_page(viewport={'width':w,'height':800}, color_scheme=scheme, reduced_motion='reduce')
        p.goto(url); p.evaluate('document.fonts.ready')
        p.evaluate("() => {coolingPage.setExample('c4');coolingPage.setM(.69,.64);coolingPage.setLt(-4)}"); frame(p)
        p.locator('#v-wts').evaluate('e=>scrollTo(0,e.getBoundingClientRect().top+scrollY-105)'); frame(p)
        label = p.locator('#v-wts svg > text').filter(has_text='1.75π')
        boxes = p.evaluate("""() => { const t=[...document.querySelectorAll('#v-wts svg > text')].find(e=>e.textContent.includes('1.75π'));
          const r=[], ts=t.querySelector('tspan'), a=t.getBoundingClientRect(), s=ts.getBoundingClientRect();
          // line 1: the part of the text above its tspan; line 2: the tspan
          r.push({x:a.x+Math.min(a.width,20)/2, y:(a.top+s.top)/2}); r.push({x:s.x+s.width/2, y:s.y+s.height/2}); return r; }""")
        for k, pt in enumerate(boxes):
            p.mouse.move(0, 0); frame(p)
            p.mouse.move(pt['x'], pt['y']); frame(p)
            out['hover'].append(dict(width=w, line=k+1, **p.evaluate("""() => { const s=coolingPage.state();
              return {lit: s.hov===null?null:s.ts[s.hov]/Math.PI, area:[...document.querySelectorAll('#v-unr text')].map(t=>t.textContent).find(t=>t.startsWith('shaded area'))||null}; }""")))
        p.close()
    b.close()
print(json.dumps(out))
`;
let probed = null;
function probe(t) {
  const py = join(root, ".venv/bin/python");
  if (!existsSync(BUILT) || !existsSync(py)) { t.skip("needs the built page and .venv/bin/python with playwright"); return null; }
  if (!probed) {
    const r = spawnSync(py, ["-I", "-c", PROBE, pathToFileURL(BUILT).href], { encoding: "utf8", timeout: 180000 });
    probed = r.status === 0 ? JSON.parse(r.stdout) : { error: r.stderr || String(r.error) };
  }
  if (probed.error && /ModuleNotFoundError|Executable doesn't exist|Failed to launch/.test(probed.error)) { t.skip(`no headless Chrome: ${probed.error.slice(-200)}`); return null; }
  assert.ok(!probed.error, probed.error);
  return probed;
}
test("critique r3 in the browser, finding 4: no 'not a parabola' on the critic's keyboard path near the axis", (t) => {
  const out = probe(t);
  if (!out) return;
  assert.ok(Math.abs(out.keyboard.m.y + 0.00054945) < 1e-7, `keyboard path reached ${JSON.stringify(out.keyboard.m)}`);
  assert.ok(!/not a parabola/.test(out.keyboard.text), `near the axis: ${out.keyboard.text}`);
  assert.ok(!/ wide/.test(out.keyboard.text), `near the axis no width: ${out.keyboard.text}`);
  assert.ok(/well not a parabola/.test(out.axis), `on the axis: ${out.axis}`);
});
test("critique r3 in the browser, new finding: either line of a plate-4 label lights its own point", (t) => {
  const out = probe(t);
  if (!out) return;
  assert.equal(out.hover.length, 6);
  const bad = out.hover.filter((h) => !(h.lit != null && Math.abs(h.lit - 1.75) < 1e-6 && h.area === "shaded area 0.047"));
  assert.deepEqual(bad, [], "pointing at \"0.047 / at 1.75π\" lights 1.75π with shaded area 0.047");
});
