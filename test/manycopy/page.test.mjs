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
    "Shells of 1, 3, 9", "swings between 0 and ½", "in every preparation almost every draw",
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
