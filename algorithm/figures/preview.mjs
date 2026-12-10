// preview.mjs: PNG previews of the algorithm figures, light and dark, exactly as the renderer shows them.
//
// Question: does each algorithm/figures/<name>.svg pass the renderer's figure checks (palette colours
// only, house faces only, a viewBox), and how does it look on the cream page and in dark mode?
//
// Command (repo root): node algorithm/figures/preview.mjs [name ...]
//   → algorithm/figures/png/<name>-light.png and <name>-dark.png at 2× print size, on the page's paper.
// It inlines each SVG with print/render/render.mjs (inlineSvg), the same code the documents use,
// sets it in a page with print/build/styles/tokens.css, and screenshots it in Chromium (Playwright).
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath, pathToFileURL } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const REPO = path.resolve(HERE, '../..');
const require = createRequire(path.join(REPO, 'print/package.json'));
const { chromium } = require('playwright');
const { inlineSvg } = await import(pathToFileURL(path.join(REPO, 'print/render/render.mjs')).href);

const names = process.argv.slice(2).length ? process.argv.slice(2)
	: fs.readdirSync(HERE).filter((f) => f.endsWith('.svg')).map((f) => f.slice(0, -4)).sort();
const tokens = pathToFileURL(path.join(REPO, 'print/build/styles/tokens.css')).href;
const outDir = path.join(HERE, 'png');
fs.mkdirSync(outDir, { recursive: true });
const scratch = path.join(REPO, 'scratch/algorithm-figures');
fs.mkdirSync(scratch, { recursive: true });

const browser = await chromium.launch();
let failed = 0;
for (const name of names) {
	const problems = [];
	const svg = inlineSvg(fs.readFileSync(path.join(HERE, `${name}.svg`), 'utf8'), `fig-${name}`, problems);
	if (problems.length) { console.error(`FAIL ${name}:\n  ${problems.join('\n  ')}`); failed++; continue; }
	const w = svg.match(/max-width:\s*([\d.]+)pt/)[1];
	for (const theme of ['light', 'dark']) {
		const html = `<!doctype html><html data-theme="${theme}"><head><meta charset="utf-8">
<link rel="stylesheet" href="${tokens}">
<style>html,body{margin:0;background:var(--c-paper);color:var(--c-ink)}
#f{padding:12pt;width:${w}pt}#f svg{display:block;width:100%;height:auto}</style></head>
<body><div id="f">${svg}</div></body></html>`;
		const file = path.join(scratch, `${name}-${theme}.html`);
		fs.writeFileSync(file, html);
		const page = await browser.newPage({ deviceScaleFactor: 2 });
		await page.goto(pathToFileURL(file).href);
		await page.evaluate(() => document.fonts.ready);
		const el = await page.$('#f');
		const out = path.join(outDir, `${name}-${theme}.png`);
		await el.screenshot({ path: out });
		await page.close();
		console.log(`ok   ${path.relative(REPO, out)}`);
	}
}
await browser.close();
process.exit(failed ? 1 : 0);
