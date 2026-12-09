// site-check.mjs: checks the two versions of the front page built by `node rebit/web/build.mjs site`.
//
// Question: does every link of each version resolve, does the film play with its captions, does the page fit
// a phone, and what does it look like?
// Command (from the repo root):  node rebit/web/js/site-check.mjs
// Checks:
//   links  print/out/site/index.html: every href and src is a data: URI or a relative path to a file that
//          exists; print/out/artifacts/rebit-site.html: its addresses are exactly the four published ones
//          below (typed here again from the task, not read from the builder, so that a slip in either shows)
//          and the paper's, once js/site-build.mjs has one
//   film   in Chromium, in each version: the video decodes (readyState ≥ 1, the length of the film) and the
//          caption track has its cues
//   phone  in each version at 320, 360 and 390 px, light and dark: no sideways scroll, a 16 px gutter
//   keys   Tab reaches the theme switch, every link and the film, in reading order; the switch works by key
//   shots  rebit/web/shots/site-{360,1280}-{light,dark}.png (the single file, whole page)
// Exit status 1 if any check fails.
import { readFileSync, existsSync, mkdirSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { PAPER } from "./site-build.mjs";

const web = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const root = resolve(web, "../..");
const { chromium } = await import(pathToFileURL(join(root, "print/node_modules/playwright/index.mjs")).href);
const LOCAL = join(root, "print/out/site/index.html");
const SINGLE = join(root, "print/out/artifacts/rebit-site.html");
const EXPECTED = [
  "https://claude.ai/artifact/8GWao67ubH1gLeCg7gHtVx", // summary
  "https://claude.ai/artifact/SpGhMRVxyyhJLW1aBAGqq7", // page 1, The roof
  "https://claude.ai/artifact/KpJLq4rJJc8bATinKoCyxR", // page 2, Bosons on a circle
  "https://claude.ai/artifact/DZ6dgAcKhUveh9xaKaY5xg", // page 3, Cooling
  ...(PAPER ? [PAPER] : []),
];

let bad = 0;
const ok = (cond, msg) => { console.log(`${cond ? "  ok  " : "  FAIL"} ${msg}`); if (!cond) bad++; };
const refs = (html) => [...html.matchAll(/<(\w+)\b[^>]*?\s(href|src|poster)="([^"]*)"/g)].map((m) => ({ el: m[1], attr: m[2], v: m[3] }));

// ── links ─────────────────────────────────────────────────────────────────────────────────────────────
{
  console.log("links, print/out/site/index.html");
  const html = readFileSync(LOCAL, "utf8");
  for (const r of refs(html)) {
    if (r.v.startsWith("data:")) continue;
    if (/^[a-z]+:/i.test(r.v)) { ok(false, `<${r.el} ${r.attr}> is absolute: ${r.v}`); continue; }
    const file = resolve(dirname(LOCAL), r.v.split("#")[0]);
    ok(existsSync(file), `<${r.el} ${r.attr}="${r.v}"> → ${file.slice(root.length + 1)}`);
  }
  console.log("links, print/out/artifacts/rebit-site.html");
  const one = readFileSync(SINGLE, "utf8");
  const abs = [];
  for (const r of refs(one)) {
    if (r.v.startsWith("data:")) continue;
    if (r.el === "a" && /^https:/.test(r.v)) { abs.push(r.v); continue; }
    ok(false, `<${r.el} ${r.attr}="${r.v.slice(0, 60)}"> is neither data: nor a published address`);
  }
  const got = [...new Set(abs)].sort(), want = [...EXPECTED].sort();
  ok(JSON.stringify(got) === JSON.stringify(want), `the published addresses are exactly the ${want.length} expected (found ${got.length}: ${got.join(" ")})`);
  ok(/The paper <span class="status">\(being revised\)<\/span>/.test(one) === !PAPER, PAPER ? "the paper is linked" : "the paper has its place, marked (being revised)");
}

// ── film, phone, keys, shots ──────────────────────────────────────────────────────────────────────────
const browser = await chromium.launch();
for (const [name, file] of [["index.html", LOCAL], ["rebit-site.html", SINGLE]]) {
  const url = pathToFileURL(file).href;
  console.log(`film, phone and keys, ${name}`);
  {
    const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 } });
    const page = await ctx.newPage();
    await page.goto(url, { waitUntil: "load" });
    const v = await page.evaluate(async () => {
      const v = document.querySelector("video");
      v.preload = "auto";
      const t = v.textTracks[0];
      t.mode = "hidden"; // make the browser load the cues without showing them over the burnt-in ones
      for (let i = 0; i < 60 && (v.readyState < 1 || !t.cues || !t.cues.length); i++) await new Promise((r) => setTimeout(r, 100));
      return { ready: v.readyState, dur: v.duration, cues: t.cues ? t.cues.length : 0, err: v.error && v.error.code };
    });
    ok(v.ready >= 1 && !v.err && Math.abs(v.dur - 166) < 1, `the film decodes: readyState ${v.ready}, ${v.dur} s`);
    ok(v.cues === 20, `the caption track has ${v.cues} cues`);
    // keys: Tab through the page, from the top
    const stops = [];
    for (let i = 0; i < 60; i++) { // the film's own controls take several presses; they show as one stop
      await page.keyboard.press("Tab");
      const s = await page.evaluate(() => { const e = document.activeElement; return e === document.body ? null : `${e.tagName.toLowerCase()}${e.id ? "#" + e.id : ""}${e.textContent.trim() ? ":" + e.textContent.trim().slice(0, 24) : ""}`; });
      if (!s || (s === stops[0] && stops.length > 1)) break;
      if (s !== stops[stops.length - 1]) stops.push(s);
    }
    const nLinks = await page.evaluate(() => document.querySelectorAll("a[href]").length);
    ok(stops[0] === "button#theme:Dark" && stops.some((s) => s.startsWith("video")) && stops.filter((s) => s.startsWith("a")).length === nLinks,
      `Tab reaches the switch, the film and all ${nLinks} links: ${stops.join(" | ")}`);
    await page.evaluate(() => window.scrollTo(0, 0));
    await page.focus("#theme");
    await page.keyboard.press("Enter");
    ok(await page.evaluate(() => document.documentElement.dataset.theme === "dark" && getComputedStyle(document.body).backgroundColor === "rgb(20, 22, 28)"), "Enter on the switch turns the page dark");
    await ctx.close();
  }
  for (const w of [320, 360, 390]) for (const scheme of ["light", "dark"]) {
    const ctx = await browser.newContext({ viewport: { width: w, height: 800 }, colorScheme: scheme });
    const page = await ctx.newPage();
    await page.goto(url, { waitUntil: "load" });
    await page.evaluate(() => document.fonts.ready.then(() => null));
    const r = await page.evaluate(() => {
      let left = Infinity, right = -Infinity;
      for (const t of document.querySelectorAll("p, li, h1, h2, h3, figcaption, figure img, video")) { const b = t.getBoundingClientRect(); if (b.width) { left = Math.min(left, b.left); right = Math.max(right, b.right); } }
      return { sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth, left, right, pic: [...document.querySelectorAll("figure img")].filter((i) => getComputedStyle(i).display !== "none").map((i) => i.className) };
    });
    ok(r.sw <= r.cw && r.left >= 15.5 && r.right <= w - 15.5 && r.pic.length === 1 && r.pic[0] === `pic-${scheme}`,
      `${w} px ${scheme}: scroll ${r.sw}/${r.cw}, content ${Math.round(r.left)}–${Math.round(r.right)}, picture ${r.pic.join(",")}`);
    await ctx.close();
  }
}

// shots of the single file
mkdirSync(join(web, "shots"), { recursive: true });
for (const w of [360, 1280]) for (const scheme of ["light", "dark"]) {
  const ctx = await browser.newContext({ viewport: { width: w, height: w < 500 ? 780 : 900 }, colorScheme: scheme, deviceScaleFactor: w < 500 ? 2 : 1 });
  const page = await ctx.newPage();
  await page.goto(pathToFileURL(SINGLE).href, { waitUntil: "load" });
  await page.evaluate(() => document.fonts.ready.then(() => null));
  await page.evaluate(async () => { const v = document.querySelector("video"); for (let i = 0; i < 60 && v.readyState < 2; i++) await new Promise((r) => setTimeout(r, 100)); });
  await page.waitForTimeout(400);
  const out = join(web, "shots", `site-${w}-${scheme}.png`);
  await page.screenshot({ path: out, fullPage: true });
  console.log(`  shot ${out.slice(root.length + 1)}`);
  await ctx.close();
}
await browser.close();
console.log(bad ? `${bad} check(s) failed` : "all checks hold");
process.exit(bad ? 1 : 0);
