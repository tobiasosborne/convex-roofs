// build.test.mjs: the data module and the built page. Command (from the repo root):  node --test test/manycopy/*.test.mjs
//
// 1. manycopy/web/js/data.mjs is exactly what manycopy/web/build.mjs writes from runs/ now (so no number
//    in it was typed by hand, and it is not stale).
// 2. The built page print/out/artifacts/manycopy-explainer.html (when it exists) contains every maths
//    module verbatim, but for the word `export` at the start of a line and its import lines, and loads
//    no script or font from outside.
// 3. The bundler refuses an import or export form it does not understand.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync, existsSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { dataModule, stripExport, importsOf, exportsOf, OUT } from "../../manycopy/web/build.mjs";

const root = resolve(dirname(fileURLToPath(import.meta.url)), "../..");
const web = join(root, "manycopy/web");
export const MATHS = ["num.mjs", "fmt.mjs", "ladder.mjs", "meanfield.mjs", "plane.mjs", "bosons.mjs", "chain.mjs", "flags.mjs", "renyi.mjs", "fluct.mjs"];

test("data.mjs is the build's output from runs/", () => {
  assert.equal(readFileSync(join(web, "js/data.mjs"), "utf8"), dataModule());
});

test("the built page inlines the maths modules unchanged", (t) => {
  if (!existsSync(OUT)) { t.skip("page not built: node manycopy/web/build.mjs"); return; }
  const html = readFileSync(OUT, "utf8");
  for (const f of MATHS) {
    const p = join(web, "js", f);
    if (!existsSync(p)) continue;
    const src = readFileSync(p, "utf8");
    let body = stripExport(src);
    for (const im of importsOf(src)) body = body.replace(im.line, "");
    for (const chunk of body.split(/\n\s*\n/).filter((c) => c.trim().length > 40)) {
      assert.ok(html.includes(chunk.trim()), `${f}: a paragraph of the module is missing from the page`);
    }
  }
  assert.ok(!/<script[^>]+src=/.test(html), "no external script");
  assert.ok(!/url\("(?!data:)/.test(html), "no external font");
});

test("the bundler refuses unknown forms", () => {
  assert.throws(() => importsOf('import x from "./a.mjs";'));
  assert.throws(() => exportsOf("export default 3;"));
  assert.deepEqual(exportsOf("export function a() {}\nexport const b = 1;"), ["a", "b"]);
});
