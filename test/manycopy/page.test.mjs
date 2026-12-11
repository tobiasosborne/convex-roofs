// page.test.mjs: sentences of manycopy/web/index.html against the accepted nodes (the round-1 critique,
// reviews/critic-explainer-r1.md). Command (from the repo root):  node --test test/manycopy/*.test.mjs
//
// 1. None of the nine sentences the critique found stronger than the nodes is back.
// 2. The referee sentence for two qubits is present word for word (its numerical checks and Fang's dependency
//    included), and the Shou–Gorshkov conditional names Propositions 4.2–4.3.
// 3. Demo 1 starts at zero tilt; every figure and control the page's scripts address exists once.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync, readdirSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const root = resolve(dirname(fileURLToPath(import.meta.url)), "../..");
const web = join(root, "manycopy/web");
const html = readFileSync(join(web, "index.html"), "utf8");
const text = html.replace(/<[^>]+>/g, "").replace(/\s+/g, " ");

test("the over-strong sentences are gone", () => {
  for (const bad of [
    "it must jump", "shrinks as it grows", "No demo can compute", "Nobody can write down",
    "Shells of 1, 3, 9", "swings between 0 and ½", // (round 2 restores the universal almost-sure bound, for the upper density)
    "on antisymmetric supports (Matsumoto and Yura)", "must use (01 + 10)/√2", "the inequality becomes",
    "all together by a pure state of all", "that raises the on-site part", "binding arrives by a jump",
    "that pays back more", "in n it is not;", "rises along the whole family",
  ]) assert.ok(!text.includes(bad), bad);
});

test("the referee sentence and the conditional", () => {
  const referee = "For two qubits, formation is additive with any finite-dimensional partner, so entanglement cost equals Wootters’ formation, EC = EF = W(C). This is the claim of the preprint of Dong, Song, Ye, Adesso and Wang (arXiv:2611.40180, not refereed). Our referee checked its proof step by step and found no gap. Two published inputs were checked only numerically: Hanner’s inequality for Schatten norms and the Ruskai–Szarek–Werner normal form. For Bell-diagonal states an independent proof is given by Fang (arXiv:2610.00187, not refereed). It rests on a tensorization theorem in a third preprint (arXiv:2606.17729, Theorem 3.14), whose proof our referee reconstructed but did not check in full.";
  assert.ok(text.includes(referee));
  assert.ok(text.includes("Bell-input comparison in Propositions 4.2–4.3"));
  assert.ok(text.includes("totally antisymmetric subspace of d′ − 1 systems of dimension d′"));
});

test("demo 1 starts at zero tilt, and every addressed element exists once", () => {
  assert.match(html, /id="ladder-t"[^>]*value="0"/);
  const js = readdirSync(join(web, "js")).filter((f) => f.startsWith("view-") || f === "app.mjs").map((f) => readFileSync(join(web, "js", f), "utf8")).join("\n");
  const ids = new Set();
  for (const m of js.matchAll(/\$\("([\w-]+)"\)/g)) ids.add(m[1]);
  for (const m of js.matchAll(/\$\("([\w-]+)" \+ k\)/g)) void m;
  for (const id of ids) assert.equal((html.match(new RegExp(`id="${id}"`, "g")) || []).length, 1, id);
});

test("round 2: the corrected sentences are in, the over-strong ones out", () => {
  for (const bad of [
    "The draw is a preparation", "the entropy gains about", "From an order p* on", "every tilt shown",
    "is reached exactly at", "large orders look only at the largest weight", "The known examples are random constructions",
    "For preparations that look the same after a shift", "A negative slack anywhere would prove",
  ]) assert.ok(!text.includes(bad), bad);
  for (const good of [
    "The probability law for the draws is a preparation.",
    "called atoms. At s = 1 their states coincide.",
    "is a contact; here the contacts are the aligned pairs",
    "the aligned centre contact has overlap 1 with Φ. Every other contact has overlap 8/9",
    "A ray with rigorously negative slack would prove that two copies bind.",
    "strict local minimum modulo rotations of the two occupied planes at every finite order",
    "The summed plane cancels the entropy’s linear change at a product of contacts.",
    "The entropy alone can fall at first order; the slack cannot.",
    "For orders from p* through p₀, while the one-copy plane supports the price,",
    "In every preparation, even one whose outcomes are mixed states, almost every draw has density at least the cost.",
    "Two preprints give deterministic algorithms",
    "p₀ ≈",
  ]) assert.ok(text.includes(good), good);
  const js = ["view-soft.mjs", "view-two.mjs", "view-test.mjs", "view-chain.mjs"].map((f) => readFileSync(join(web, "js", f), "utf8")).join("\n");
  for (const good of ["every selectable tilt (up to π/4)", "fx(wedgeRadius(2), 8)", "is reached at <i>λ</i>* ≈", "Number = pair drawn. Arc = entangled rungs.",
    "candidate negative slack; verify before concluding binding", "At the ring the yield per site has proved upper bound", "log₂3 − 1/3 ≈", "mc-ladder</span>, Statement 9)"]) assert.ok(js.includes(good), good);
});
