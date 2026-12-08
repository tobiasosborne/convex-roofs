// specimen.mjs: render the head specimens of the `series` design (D's proof images).
//
//   node print/styles/specimen.mjs [--doc print/build/print/dictionary.html] [--work DIR] [--pages N]
//
// Writes print/out/specimen-head.png (the first page of a print document, paginated by Paged.js
// in headless Chromium at print size, 2 px per CSS px = 192 dpi) and
// print/out/specimen-head-web-light.png / -dark.png (the same document as a web page under
// screen.css, 1280 px wide, light and dark). With --pages N, the first N pages also go to the work
// directory as page-<n>.png, for looking.
//
// The document is B's print HTML when --doc is given (it is copied, not changed in place), else
// print/styles/fixture.html, whose <m>/<md> TeX is rendered here with Temml and print/macros.js.
// Everything is served from a private work directory on 127.0.0.1: styles from print/styles/,
// fonts from design/fonts/web/, Paged.js from print/node_modules. No outside request is made;
// any request that is not to the local server is aborted and reported.
import { createServer } from 'node:http';
import { mkdirSync, readFileSync, writeFileSync, copyFileSync, readdirSync, existsSync } from 'node:fs';
import { join, dirname, resolve, extname, basename } from 'node:path';
import { fileURLToPath } from 'node:url';
import { tmpdir } from 'node:os';

const HERE = dirname(fileURLToPath(import.meta.url));
const PRINT = resolve(HERE, '..');
const ROOT = resolve(PRINT, '..');
const args = process.argv.slice(2);
const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const DOC = opt('--doc', null);
const WORK = resolve(opt('--work', join(tmpdir(), 'roofs-d-specimen')));
const PAGES = +opt('--pages', 0);
const OUT = join(PRINT, 'out');

const temml = (await import(join(PRINT, 'node_modules/temml/dist/temml.mjs'))).default;
const { MACROS } = await import(join(PRINT, 'macros.js'));
const { chromium } = await import(join(PRINT, 'node_modules/playwright/index.mjs'));

// ── the work directory: print/, styles/, fonts/, paged.polyfill.js ───────────
for (const d of ['print', 'styles', 'fonts']) mkdirSync(join(WORK, d), { recursive: true });
for (const f of readdirSync(HERE)) if (f.endsWith('.css')) copyFileSync(join(HERE, f), join(WORK, 'styles', f));
for (const f of readdirSync(join(ROOT, 'design/fonts/web'))) copyFileSync(join(ROOT, 'design/fonts/web', f), join(WORK, 'fonts', f));
copyFileSync(join(PRINT, 'node_modules/pagedjs/dist/paged.polyfill.js'), join(WORK, 'paged.polyfill.js'));

const unescape = (s) => s.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');
const tex = (s, display) => temml.renderToString(unescape(s), { displayMode: display, macros: { ...MACROS }, annotate: true, throwOnError: true });
let html = DOC ? readFileSync(resolve(DOC), 'utf8') : readFileSync(join(HERE, 'fixture.html'), 'utf8')
	.replace(/<md>([\s\S]*?)<\/md>/g, (_, t) => tex(t, true))
	.replace(/<m>([\s\S]*?)<\/m>/g, (_, t) => tex(t, false))
	// as B's renderer does (PicoGPT book.js): an inline formula and the punctuation after it stay together
	.replace(/(<math\b(?![^>]*display="block")[^>]*>(?:(?!<\/math>)[\s\S])*<\/math>)([.,;:!?]+)/g, '<span class="math-punct">$1$2</span>');
const shape = (html.match(/data-shape="(\w+)"/) || [])[1] || 'journal';
if (!html.includes(`page-${shape}.css`)) html = html.replace('</head>', `<link rel="stylesheet" href="../styles/page-${shape}.css">\n</head>`);
const name = DOC ? basename(DOC, '.html') : 'fixture';
// the print version: Paged.js polyfill; the web version: screen.css with the site head
const printHtml = html.replace('</head>', `<script>window.PagedConfig = { auto: true, after: () => { document.documentElement.dataset.paged = '1'; } };</script>\n<script src="../paged.polyfill.js"></script>\n</head>`);
writeFileSync(join(WORK, 'print', `${name}.html`), printHtml);
const article = html.slice(html.indexOf('<article'), html.indexOf('</article>') + '</article>'.length);
const webHtml = `<!doctype html>
<html lang="en" data-direction="series">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark"><title>${name} — Convex roofs</title>
<link rel="stylesheet" href="../styles/screen.css"></head>
<body class="site">
<header class="site-head">
  <a class="site-name" href="index.html">Convex roofs</a>
  <nav class="site-nav" aria-label="Pages"><a href="#">Contents</a><a href="#" aria-current="page">Nodes</a><a href="#">Graph</a><a href="#">Dictionary</a><a href="#">Summary</a><a href="#">Plan</a></nav>
  <button class="theme-toggle" type="button">Dark</button>
</header>
<main class="site-main">${article}</main>
</body></html>`;
writeFileSync(join(WORK, 'print', `${name}-web.html`), webHtml);

// ── a local server ─────────────────────────────────────────────────────────────
const TYPES = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.woff2': 'font/woff2', '.png': 'image/png', '.svg': 'image/svg+xml' };
const server = createServer((req, res) => {
	const p = join(WORK, decodeURIComponent(new URL(req.url, 'http://x').pathname));
	if (!p.startsWith(WORK) || !existsSync(p)) { res.writeHead(404); res.end(); console.error('404', req.url); return; }
	res.writeHead(200, { 'content-type': TYPES[extname(p)] || 'application/octet-stream' });
	res.end(readFileSync(p));
});
await new Promise((r) => server.listen(0, '127.0.0.1', r));
const base = `http://127.0.0.1:${server.address().port}`;

const browser = await chromium.launch();
const guard = async (page) => {
	await page.route('**/*', (route) => {
		if (route.request().url().startsWith(base)) return route.continue();
		console.error('blocked outside request:', route.request().url());
		return route.abort();
	});
	page.on('console', (m) => { if (m.type() === 'error' || m.type() === 'warning') console.error('console:', m.text()); });
};
try {
	// print: Paged.js in screen media, as C's build does
	const ctx = await browser.newContext({ viewport: { width: 1000, height: 1400 }, deviceScaleFactor: 2, colorScheme: 'light' });
	const page = await ctx.newPage();
	await guard(page);
	await page.goto(`${base}/print/${name}.html`);
	await page.waitForSelector('html[data-paged="1"]', { timeout: 120000 });
	await page.evaluate(() => document.fonts.ready);
	const pages = page.locator('.pagedjs_page');
	const n = await pages.count();
	const missing = await page.evaluate(async () => {
		const fams = ['Roofs Serif', 'Roofs Sans', 'Roofs Math', 'Roofs Mono'];
		return fams.filter((f) => !document.fonts.check(`12px "${f}"`));
	});
	console.log(`${name}: ${n} pages (${shape}); fonts not loaded: ${missing.join(', ') || 'none'}`);
	mkdirSync(OUT, { recursive: true });
	await pages.nth(0).screenshot({ path: join(OUT, 'specimen-head.png') });
	for (let i = 0; i < Math.min(PAGES, n); i++) await pages.nth(i).screenshot({ path: join(WORK, `page-${i + 1}.png`) });
	await ctx.close();
	// web, light and dark
	for (const scheme of ['light', 'dark']) {
		const c = await browser.newContext({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1, colorScheme: scheme });
		const p = await c.newPage();
		await guard(p);
		await p.goto(`${base}/print/${name}-web.html`);
		await p.evaluate(() => document.fonts.ready);
		await p.screenshot({ path: join(OUT, `specimen-head-web-${scheme}.png`) });
		const m = await c.newPage();
		await m.setViewportSize({ width: 390, height: 844 });
		await m.goto(`${base}/print/${name}-web.html`);
		await m.evaluate(() => document.fonts.ready);
		await m.screenshot({ path: join(WORK, `web-${scheme}-390.png`), fullPage: false });
		await c.close();
	}
	console.log('wrote', ['specimen-head.png', 'specimen-head-web-light.png', 'specimen-head-web-dark.png'].map((f) => join('print/out', f)).join(', '), '; work:', WORK);
} finally {
	await browser.close();
	server.close();
}
