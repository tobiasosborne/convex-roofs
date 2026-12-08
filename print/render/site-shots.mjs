#!/usr/bin/env node
// print/render/site-shots.mjs — screenshots of the static site, for the eye.
//
//   bin/light -- node print/render/site-shots.mjs
//
// Opens print/build/site/ from disk (file://) in the Chromium of ~/.cache/ms-playwright and writes
// PNGs to print/.work/site-shots/: the contents, the node page with the longest proof, the graph,
// the table, each in light and dark (the dark ones set data-theme="dark", as the toggle does,
// and prefers-color-scheme: dark). Every request that is not a local file is blocked and listed:
// the site must not ask another site for anything. Exits 1 if one was attempted.

import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { chromium } from 'playwright';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const SITE = path.resolve(HERE, '..', 'build', 'site');
const OUT = path.resolve(HERE, '..', '.work', 'site-shots');

if (!fs.existsSync(path.join(SITE, 'index.html'))) {
	console.error('no site: run  node print/render/site.mjs  first');
	process.exit(1);
}
// the node page with the most proof steps (ties: the longest file)
function longestProof() {
	const dir = path.join(SITE, 'nodes');
	let best = null;
	for (const f of fs.readdirSync(dir)) {
		const html = fs.readFileSync(path.join(dir, f), 'utf8');
		const score = (html.match(/class="step\b/g) ?? []).length * 1e7 + html.length;
		if (!best || score > best.score) best = { f, score };
	}
	return `nodes/${best.f}`;
}

const shots = [
	{ name: 'index', page: 'index.html', full: false },
	{ name: 'node', page: longestProof(), full: true },
	{ name: 'graph', page: 'graph.html', full: false, width: 1400 },
	{ name: 'dag', page: 'dag.html', full: false, width: 1400 },
	{ name: 'node-phone', page: longestProof(), full: false, width: 390, height: 844, light: true },
];

fs.mkdirSync(OUT, { recursive: true });
const browser = await chromium.launch();
const remote = [];
try {
	for (const theme of ['light', 'dark']) {
		for (const s of shots) {
			if (s.light && theme === 'dark') continue;
			const ctx = await browser.newContext({ viewport: { width: s.width ?? 1100, height: s.height ?? 1400 }, deviceScaleFactor: 1, colorScheme: theme });
			await ctx.route('**/*', (route) => {
				const u = route.request().url();
				if (u.startsWith('file:') || u.startsWith('data:')) return route.continue();
				remote.push(`${s.page}: ${u}`);
				return route.abort();
			});
			const page = await ctx.newPage();
			await page.goto(pathToFileURL(path.join(SITE, s.page)).href, { waitUntil: 'load' });
			if (theme === 'dark') await page.evaluate(() => document.documentElement.setAttribute('data-theme', 'dark'));
			await page.evaluate(() => document.fonts.ready);
			const file = path.join(OUT, `${s.name}-${theme}.png`);
			// a full page of a long proof can be very tall: cap it at 12000 px
			const h = await page.evaluate(() => document.documentElement.scrollHeight);
			await page.screenshot({ path: file, fullPage: s.full && h <= 12000, clip: s.full && h > 12000 ? { x: 0, y: 0, width: s.width ?? 1100, height: 12000 } : undefined });
			console.log(`${path.relative(process.cwd(), file)}  (${s.page})`);
			await ctx.close();
		}
	}
} finally {
	await browser.close();
}
if (remote.length) {
	console.error(`requests to other sites (blocked):\n  ${[...new Set(remote)].join('\n  ')}`);
	process.exit(1);
}
console.log('no request left the machine');
