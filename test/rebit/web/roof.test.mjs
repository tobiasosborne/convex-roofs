// roof.test.mjs: the page's own mathematics (rebit/web/js/roof.mjs, the code the page inlines)
// on the five example costs at the points of waves/wave-04-tasks/_numerics-spec.md.
// Command (from the repo root):  node --test test/rebit/web/roof.test.mjs
//
// 1. Every answer carries its own certificate (an ensemble: upper bound; a witness lowered by the
//    least value of f - y on the circle: lower bound); the gap must be < 1e-9 at every spec point.
// 2. Against runs/rebit/core/roof.csv when it exists: |difference| <= 1e-6 (polynomial costs),
//    <= 1e-5 (entropy). Skipped, with a message, while that file does not exist.
// 3. Checks against closed formulas that the page does not use (claims of explore/rebit/rebit.md §5,
//    compared after the fact): cos^2: R = z^2; entropy: R = F(|x|); cos 3θ and cos 4θ: R = -1 at m = 0.
// 4. The rival the page shows (the two eigenstates of m): mean m, cost >= the roof (to 1e-12) at every
//    spec point, and = cos^2(arg m) for cos^2 (r > 0), so the page's "more" is never negative.
// 5. The built page print/out/artifacts/rebit-roof.html inlines roof.mjs verbatim (but `export`).
// 6. Where the plane touches f (critique r2, finding 1): every atom is a contact at every spec point
//    inside the disc; cos 4θ at m = 0 has four contacts, at the corners 0.25π, 0.75π, 1.25π, 1.75π,
//    though the mixture uses two; cos 3θ at m = 0.5 (an edge of its triangle) has three.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync, existsSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { EXAMPLES, buildHull, roofAt, specPoints, eigenMix, contacts } from "../../../rebit/web/js/roof.mjs";
import { inlineMaths } from "../../../rebit/web/build.mjs";

const root = resolve(dirname(fileURLToPath(import.meta.url)), "../../..");
const CSV = join(root, "runs/rebit/core/roof.csv");
const BUILT = join(root, "print/out/artifacts/rebit-roof.html");

const solved = {};
function table(key) {
  if (solved[key]) return solved[key];
  const cost = EXAMPLES[key].make(), hull = buildHull(cost, 360);
  return (solved[key] = specPoints().map((P) => ({ ...P, R: roofAt(cost, P.mx, P.my, hull) })));
}

for (const key of Object.keys(EXAMPLES)) {
  test(`${key}: every spec point is certified to 1e-9`, () => {
    let worst = 0;
    for (const P of table(key)) {
      worst = Math.max(worst, P.R.err);
      const W = P.R.atoms.reduce((s, A) => s + A.w, 0);
      assert.ok(Math.abs(W - 1) < 1e-12, `weights sum to ${W}`);
      assert.ok(P.R.atoms.length <= 3, "at most three atoms are reported");
    }
    assert.ok(worst < 1e-9, `${key}: largest certificate gap ${worst}`);
  });
}

test("closed formulas (compared after the fact, not used by the page)", () => {
  const h2 = (p) => (p <= 0 || p >= 1 ? 0 : -(p * Math.log2(p) + (1 - p) * Math.log2(1 - p)));
  const F = (s) => h2((1 + Math.sqrt(Math.max(0, 1 - s * s))) / 2);
  for (const P of table("sq")) assert.ok(Math.abs(P.R.value - P.mx * P.mx) < 1e-12, `sq at r=${P.r} j=${P.j}`);
  for (const P of table("ent")) assert.ok(Math.abs(P.R.value - F(Math.abs(P.my))) < 1e-10, `ent at r=${P.r} j=${P.j}`);
  for (const k of ["c3", "c4"]) assert.ok(Math.abs(table(k)[0].R.value + 1) < 1e-12, `${k} at m = 0`);
});

test("the rival mixture (two eigenstates of m): mean m, never cheaper than the roof", () => {
  for (const key of Object.keys(EXAMPLES)) {
    const cost = EXAMPLES[key].make();
    for (const P of table(key)) {
      const E = eigenMix(cost, P.mx, P.my);
      const ex = E.atoms.reduce((s, A) => s + A.w * Math.cos(A.t), 0), ey = E.atoms.reduce((s, A) => s + A.w * Math.sin(A.t), 0);
      assert.ok(Math.hypot(ex - P.mx, ey - P.my) < 1e-12, `${key}: rival mean at r=${P.r} j=${P.j}`);
      assert.ok(E.value >= P.R.value - 1e-12, `${key}: rival ${E.value} below roof ${P.R.value} at r=${P.r} j=${P.j}`);
      if (key === "sq" && P.r > 0) assert.ok(Math.abs(E.value - Math.cos(Math.atan2(P.my, P.mx)) ** 2) < 1e-12);
    }
  }
});

test("agreement with runs/rebit/core/roof.csv", (t) => {
  if (!existsSync(CSV)) { t.skip(`runs/rebit/core/roof.csv does not exist yet: comparison not run`); return; }
  const lines = readFileSync(CSV, "utf8").split(/\r?\n/).filter((l) => l && !l.startsWith("#"));
  const head = lines[0].split(",");
  const col = (name) => { const i = head.indexOf(name); assert.ok(i >= 0, `column ${name}`); return i; };
  const [ic, ir, ij, ix, iy, iv] = ["cost", "r", "j", "re_m", "im_m", "roof"].map(col);
  const hulls = {}, worst = {};
  let n = 0;
  for (const line of lines.slice(1)) {
    const f = line.split(","), key = f[ic];
    if (!EXAMPLES[key]) continue;
    const cost = (hulls[key] ||= { cost: EXAMPLES[key].make() }).cost;
    hulls[key].hull ||= buildHull(cost, 360);
    const R = roofAt(cost, +f[ix], +f[iy], hulls[key].hull);
    const d = Math.abs(R.value - +f[iv]), tol = key === "ent" ? 1e-5 : 1e-6;
    worst[key] = Math.max(worst[key] || 0, d);
    assert.ok(d <= tol, `${key} r=${f[ir]} j=${f[ij]}: page ${R.value}, core ${f[iv]}, difference ${d}`);
    n++;
  }
  assert.ok(n >= 5 * 577, `compared ${n} rows, expected 2885`);
  t.diagnostic(`largest differences: ${JSON.stringify(worst)}`);
});

test("the built page inlines roof.mjs verbatim", (t) => {
  if (!existsSync(BUILT)) { t.skip("print/out/artifacts/rebit-roof.html not built (node rebit/web/build.mjs)"); return; }
  const html = readFileSync(BUILT, "utf8");
  const maths = inlineMaths(readFileSync(join(root, "rebit/web/js/roof.mjs"), "utf8"));
  assert.ok(html.includes(maths), "the built page's maths differs from rebit/web/js/roof.mjs: rebuild it");
});

test("contacts of the plane: every atom, and the unused corners of a flat face", () => {
  const near = (s, t) => Math.abs(Math.atan2(Math.sin(s - t), Math.cos(s - t))) < 1e-6;
  for (const key of Object.keys(EXAMPLES)) {
    const H = buildHull(EXAMPLES[key].make(), 360).H, cost = EXAMPLES[key].make();
    const tol = 1e-7 * Math.max(Math.max(...H) - Math.min(...H), 1e-6);
    for (const P of table(key)) {
      if (P.r >= 1) continue;
      const C = contacts(cost, P.R.plane, tol);
      for (const A of P.R.atoms) if (A.w > 1e-9) assert.ok(C.some((t) => near(t, A.t)), `${key}: atom ${A.t} not a contact at r=${P.r} j=${P.j}`);
    }
  }
  const c4 = table("c4")[0].R, C4 = contacts(EXAMPLES.c4.make(), c4.plane, 1e-7 * 2);
  assert.equal(C4.length, 4);
  [0.25, 0.75, 1.25, 1.75].forEach((u, n) => assert.ok(near(C4[n], u * Math.PI), `corner ${u}π`));
  assert.ok(c4.atoms.length < 4, "the solver's mixture uses fewer than the four corners");
  const c3 = roofAt(EXAMPLES.c3.make(), 0.5, 0), C3 = contacts(EXAMPLES.c3.make(), c3.plane, 1e-7 * 2);
  assert.equal(C3.length, 3);
});
