#!/usr/bin/env node
// print/render/site.mjs — the static site of convex-roofs, written to print/build/site/.
//
//   node print/render/site.mjs [--tolerant] [--md DIR]
//
// Reads  print/build/md/        house Markdown (delegate A): dictionary, summary, plan, overview, nodes/<id>.md
//        dag.md, NORTHSTAR.md   plain Markdown, by pandoc and Temml
//        print/render/render.mjs   renderDoc(mdPath, opts) of delegate B, when it exists (else a stub here)
//        print/styles/screen.css   delegate D's stylesheet, when it exists (else templates/stub.css)
// Writes print/build/site/: index.html, nodes/<id>.html, graph.html, dag.html, dictionary.html,
//        summary.html, plan.html, overview.html (if present), northstar.html, styles/, fonts/.
//
// After writing, it checks every built file: no resource from another site (a src, a stylesheet,
// a url() or @import that starts with http(s):// or //; plain <a href> links to references are
// allowed), every internal link and #fragment resolves, every page has a title. A failed check
// fails the build. --tolerant lets missing inputs and maths errors through as marked warnings;
// it never lets a remote resource through.

import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { fileURLToPath, pathToFileURL } from 'node:url';
import temml from 'temml';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const PRINT = path.resolve(HERE, '..');
const REPO = path.resolve(PRINT, '..');
const argAfter = (flag) => { const i = process.argv.indexOf(flag); return i > 0 ? process.argv[i + 1] : null; };
const MD = path.resolve(argAfter('--md') ?? path.join(PRINT, 'build', 'md'));   // --md DIR: another tree (e.g. B's fixtures)
const OUT = path.join(PRINT, 'build', 'site');
const TPL = path.join(HERE, 'templates');
const FONTS = path.join(REPO, 'design', 'fonts', 'web');

const TOLERANT = process.argv.includes('--tolerant');
const warnings = [];
const warn = (m) => { warnings.push(m); console.warn('warning: ' + m); };
function fail(m) { if (TOLERANT) warn(m); else throw new Error(m); }

// ── small helpers ────────────────────────────────────────────────────────────

const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const unesc = (s) => s.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&amp;/g, '&');
const stripTags = (s) => unesc(String(s).replace(/<annotation[\s\S]*?<\/annotation>/g, '').replace(/<[^>]+>/g, '')).replace(/\s+/g, ' ').trim();
const read = (p) => fs.readFileSync(p, 'utf8');
const ID_RE = /(?<![\w-])[a-z]{2}-[a-z0-9]+(?:-[a-z0-9]+)*(?![\w-])/g;

function pandoc(args, input) {
	return execFileSync('pandoc', args, { input, encoding: 'utf8', maxBuffer: 256 << 20, stdio: ['pipe', 'pipe', 'pipe'] });
}
// relative URL from one site page to another site path (both relative to OUT)
function rel(fromPage, to) {
	const r = path.posix.relative(path.posix.dirname(fromPage), to);
	return r === '' ? path.posix.basename(to) : r;
}

// ── maths (for the plain Markdown files and for the stub renderer) ──────────

let MACROS = {};
async function loadMacros() {
	const p = path.join(PRINT, 'macros.js');
	if (!fs.existsSync(p)) { warn('print/macros.js (delegate A) does not exist yet: maths has no house macros'); return; }
	const m = await import(pathToFileURL(p).href);
	MACROS = { ...(m.MACROS ?? m.default ?? {}) };
}
function tex(src, display, where, extra = {}) {
	try {
		return temml.renderToString(src, { displayMode: display, macros: { ...MACROS, ...extra }, throwOnError: true, annotate: true });
	} catch (e) {
		fail(`maths error in ${where}: ${e.message}\n    ${src}`);
		return `<span class="math-error" data-tex="${esc(src)}">${esc(src)}</span>`;
	}
}
// pandoc's html5 writer leaves maths as <span class="math inline">\(…\)</span>; Temml makes it MathML
function renderMath(html, where, extra) {
	return html
		.replace(/<span class="math display">\\\[([\s\S]*?)\\\]<\/span>/g, (_, b) => `<span class="eq-scroll">${tex(unesc(b), true, where, extra)}</span>`)
		.replace(/<span class="math inline">\\\(([\s\S]*?)\\\)<\/span>/g, (_, b) => tex(unesc(b), false, where, extra));
}

// ── the renderer: delegate B's renderDoc, or a stub until it exists ─────────

let renderer = { name: 'stub', renderDoc: stubRenderDoc };
async function loadRenderer() {
	const p = path.join(HERE, 'render.mjs');
	if (!fs.existsSync(p)) { warn('print/render/render.mjs (delegate B) does not exist yet: using the stub renderer'); return; }
	const m = await import(pathToFileURL(p).href);
	if (typeof m.renderDoc !== 'function') { warn('print/render/render.mjs exports no renderDoc: using the stub renderer'); return; }
	renderer = { name: 'B', renderDoc: m.renderDoc };
	if (m.MACROS) MACROS = { ...m.MACROS };      // the same table B uses (print/macros.js or B's stub)
}
function readMeta(mdPath) {
	const out = pandoc(['-f', 'markdown', '-t', 'html5', '--template', path.join(TPL, 'meta-json.tpl'), mdPath]);
	try { return JSON.parse(out); } catch { return {}; }
}
// Stub: pandoc + Temml, the titleblock and node head of the HTML contract, nothing more.
function stubRenderDoc(mdPath, opts = {}) {
	opts = { ...opts, doc: opts.kind === 'node' ? 'nodes' : opts.name };
	const meta = readMeta(mdPath);
	const extra = {};
	for (const [k, v] of Object.entries(meta.macros ?? {})) extra[k] = stripTags(String(v));
	let body = pandoc(['-f', 'markdown+smart', '-t', 'html5', '--wrap=none', mdPath]);
	body = renderMath(body, path.relative(REPO, mdPath), extra);
	const title = meta.title ?? '';
	let head = '';
	if (meta.id) {
		head = `<header class="nodehead"><span class="node-id">${esc(meta.id)}</span><h2 class="node-title">${title}</h2>` +
			`<dl class="node-meta"><dt>Status</dt><dd class="status" data-status="${esc(stripTags(meta.status ?? ''))}">${meta.status ?? ''}</dd>` +
			(meta.depends ? `<dt>Depends on</dt><dd class="depends">${meta.depends}</dd>` : '') + `</dl></header>`;
		body = `<section class="node" id="${esc(meta.id)}" data-status="${esc(stripTags(meta.status ?? ''))}">${head}${body}</section>`;
	} else if (title) {
		head = `<header class="titleblock">` + (meta.docnumber ? `<p class="idbox">${meta.docnumber}</p>` : '') +
			(meta.date ? `<p class="dateline">${meta.date}</p>` : '') + `<h1 class="title" id="title">${title}</h1>` +
			(meta.subtitle ? `<p class="subtitle">${meta.subtitle}</p>` : '') + `<hr class="title-rule"></header>`;
		body = head + body;
	}
	return { html: `<article class="doc" data-doc="${esc(opts.doc ?? meta.doc ?? '')}">${body}</article>`, meta, title };
}
// B's renderDoc (or the stub) → { html, title, titleHtml }. B's opts: kind, name, status, nodeHref, dictHref, mdRoot.
// Links from a node page go to its neighbours (%s.html); from a document to nodes/%s.html.
async function renderHouse(mdPath, { kind, name, status, page }) {
	const nodeHref = kind === 'node' ? '%s.html' : 'nodes/%s.html';
	const dictHref = page === 'dictionary.html' ? '#%s' : rel(page, 'dictionary.html') + '#%s';
	let r = await renderer.renderDoc(mdPath, { kind, name, status, nodeHref, dictHref, mdRoot: MD, tolerant: TOLERANT, site: true });
	if (typeof r === 'string') r = { html: r };
	for (const w of r.warnings ?? []) warn(w);
	for (const u of r.unresolved ?? []) fail(`${kind === 'node' ? 'nodes/' : ''}${name}: unresolved reference ${u}`);
	let html = r.html ?? '';
	const b = html.match(/<body\b[^>]*>([\s\S]*)<\/body>/);
	if (b) html = b[1];
	const titleHtml = r.meta?.titleHtml ?? r.meta?.title ?? (html.match(/<h1\b[^>]*>([\s\S]*?)<\/h1>/) ?? html.match(/class="node-title"[^>]*>([\s\S]*?)<\/h2>/) ?? [])[1] ?? '';
	return { html, titleHtml, title: stripTags(titleHtml), status: r.status };
}

// ── dag.md: the rows, the groups, the dependencies ──────────────────────────

function inlineText(x) {
	if (Array.isArray(x)) return x.map(inlineText).join('');
	if (!x || typeof x !== 'object') return '';
	switch (x.t) {
		case 'Str': return x.c;
		case 'Space': case 'SoftBreak': case 'LineBreak': return ' ';
		case 'Code': return x.c[1];
		case 'Math': return x.c[1];
		case 'Link': case 'Image': return inlineText(x.c[1]);
		case 'Span': case 'Quoted': case 'Cite': return inlineText(x.c[x.c.length - 1]);
		case 'Plain': case 'Para': return inlineText(x.c);
		default: return Array.isArray(x.c) ? inlineText(x.c) : '';
	}
}
const STATUS_WORDS = ['accepted', 'draft', 'open', 'rejected', 'input', 'merged', 'folded', 'renamed'];
function statusOf(text) {
	const words = text.toLowerCase().match(/[a-z]+/g) ?? [];
	if (STATUS_WORDS.includes(words[0])) return words[0];
	return words.find((w) => STATUS_WORDS.includes(w)) ?? 'other';
}
function stripParens(s) {
	let prev;
	do { prev = s; s = s.replace(/\([^()]*\)/g, ''); } while (s !== prev);
	return s;
}

function readDag() {
	const ast = JSON.parse(pandoc(['-f', 'markdown', '-t', 'json', path.join(REPO, 'dag.md')]));
	const ti = ast.blocks.findIndex((b) => b.t === 'Table');
	if (ti < 0) throw new Error('dag.md: no table');
	const table = ast.blocks[ti];
	const bodyRows = table.c[4].flatMap((tb) => [...tb[2], ...tb[3]]);
	const rows = [];
	const groups = [];
	let group = { title: '', titleHtml: '', ids: [] };
	bodyRows.forEach((row, r) => {
		const cells = row[1].map((cell) => cell[4]);
		const first = inlineText(cells[0]).trim();
		const restEmpty = cells.slice(1).every((c) => !inlineText(c).trim());
		if (restEmpty && first) {               // a group row: **Line A. …**
			group = { title: first, ids: [], row: r };
			groups.push(group);
			row[0] = [row[0][0], [...row[0][1], 'group'], row[0][2]];
			return;
		}
		const m = first.match(/^([a-z]{2}-[a-z0-9]+(?:-[a-z0-9]+)*)\s*(★)?\s*$/);
		if (!m) return;                         // e.g. "(bo-freebose)": a cross-reference row
		if (rows.some((x) => x.id === m[1])) { warn(`dag.md: ${m[1]} appears twice; the first row is used`); return; }
		row[0] = [`row-${m[1]}`, row[0][1], row[0][2]];
		if (!groups.length) groups.push(group);
		const statusText = inlineText(cells[3]).trim();
		rows.push({
			id: m[1], star: !!m[2], group: group.title, r,
			statementText: inlineText(cells[1]).replace(/\s+/g, ' ').trim(),
			dependsText: inlineText(cells[2]).replace(/\s+/g, ' ').trim(),
			statusText, status: statusOf(statusText),
		});
		group.ids.push(m[1]);
	});
	return { ast, ti, rows, groups };
}

// Dependencies from the "depends on" cell: ids of other rows, outside parentheses.
// "— (…)" means none; "all" means every other node (drawn without edges, in the last layer).
function linkDeps(rows) {
	const ids = new Set(rows.map((x) => x.id));
	const missing = new Set();
	for (const row of rows) {
		const t = row.dependsText;
		row.all = /^all\b/i.test(t);
		row.deps = [];
		if (/^[—–]/.test(t) || row.all || !t) continue;
		for (const id of stripParens(t).match(ID_RE) ?? []) {
			if (id === row.id) continue;
			if (ids.has(id)) { if (!row.deps.includes(id)) row.deps.push(id); } else missing.add(`${row.id} → ${id}`);
		}
	}
	const byId = new Map(rows.map((x) => [x.id, x]));
	for (const row of rows) row.users = [];
	for (const row of rows) for (const d of row.deps) byId.get(d).users.push(row.id);
	if (missing.size) warn(`dag.md: dependencies naming no row of the table (not drawn): ${[...missing].join(', ')}`);
	return byId;
}

// ── the graph: layers by dependency depth, plain lines, boxes coloured by status ──

function depths(rows, byId) {
	const depth = new Map();
	const visiting = new Set();
	const go = (id) => {
		if (depth.has(id)) return depth.get(id);
		if (visiting.has(id)) { warn(`dag.md: a cycle through ${id}`); return 0; }
		visiting.add(id);
		const r = byId.get(id);
		const d = r.deps.length ? 1 + Math.max(...r.deps.map(go)) : 0;
		visiting.delete(id);
		depth.set(id, d);
		return d;
	};
	rows.forEach((r) => go(r.id));
	const max = Math.max(0, ...[...depth.values()]);
	for (const r of rows) if (r.all) depth.set(r.id, max + 1);
	return depth;
}

function graphSvg(rows, byId, titles) {
	const depth = depths(rows, byId);
	const nLayers = Math.max(...depth.values()) + 1;
	const layers = Array.from({ length: nLayers }, () => []);
	rows.forEach((r) => layers[depth.get(r.id)].push(r.id));
	// order within a layer: dag.md order, then barycentre sweeps against both neighbours
	const pos = new Map();
	const setPos = () => layers.forEach((l) => l.forEach((id, i) => pos.set(id, i)));
	setPos();
	const bary = (id, nbrs) => (nbrs.length ? nbrs.reduce((s, n) => s + pos.get(n), 0) / nbrs.length : pos.get(id));
	for (let it = 0; it < 6; it++) {
		for (let k = 1; k < nLayers; k++) layers[k].sort((a, b) => bary(a, byId.get(a).deps) - bary(b, byId.get(b).deps)), setPos();
		for (let k = nLayers - 2; k >= 0; k--) layers[k].sort((a, b) => bary(a, byId.get(a).users) - bary(b, byId.get(b).users)), setPos();
	}
	const longest = Math.max(...rows.map((r) => r.id.length));
	const W = Math.ceil(longest * 6.6 + 16), H = 18, ROW = 26, GAP = 64, PAD = 12, TOP = 30;
	const tall = Math.max(...layers.map((l) => l.length));
	const width = PAD * 2 + nLayers * W + (nLayers - 1) * GAP;
	const height = TOP + tall * ROW + PAD;
	const xy = new Map();
	layers.forEach((l, k) => {
		const off = ((tall - l.length) * ROW) / 2;   // centre each layer vertically
		l.forEach((id, i) => xy.set(id, [PAD + k * (W + GAP), TOP + off + i * ROW]));
	});
	const f = (v) => Math.round(v * 10) / 10;
	const edges = [];
	for (const r of rows) for (const d of r.deps) {
		const [x1, y1] = xy.get(d), [x2, y2] = xy.get(r.id);
		edges.push(`<line class="edge" data-from="${d}" data-to="${r.id}" x1="${f(x1 + W)}" y1="${f(y1 + H / 2)}" x2="${f(x2)}" y2="${f(y2 + H / 2)}"/>`);
	}
	const labels = layers.map((_, k) => `<text class="layer-label" x="${PAD + k * (W + GAP)}" y="14">${k === 0 ? 'depth 0' : k}</text>`);
	const boxes = rows.map((r) => {
		const [x, y] = xy.get(r.id);
		const t = `${r.id}${r.star ? ' ★' : ''} — ${titles.get(r.id) ?? ''} (${r.status})`;
		return `<a class="n" href="nodes/${r.id}.html" data-id="${r.id}" data-status="${r.status}"><title>${esc(t)}</title>` +
			`<rect x="${x}" y="${y}" width="${W}" height="${H}"/><text x="${x + 6}" y="${y + 12.8}">${esc(r.id)}${r.star ? ' ★' : ''}</text></a>`;
	});
	return {
		svg: `<svg class="dag" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${width} ${height}" width="${width}" height="${height}" role="img" aria-labelledby="graph-caption">\n` +
			`<g class="edges">\n${edges.join('\n')}\n</g>\n<g class="labels">${labels.join('')}</g>\n<g class="nodes">\n${boxes.join('\n')}\n</g>\n</svg>`,
		nLayers, nEdges: edges.length,
	};
}

// ── page assembly ────────────────────────────────────────────────────────────

const PAGE = read(path.join(TPL, 'page.html'));
const THEMEJS = read(path.join(TPL, 'theme.js'));
const pages = new Map();     // site path → { html, srcDir }
let NAV = [];

function navHtml(page) {
	return NAV.map(([href, label]) => `<a href="${rel(page, href)}"${href === page ? ' aria-current="page"' : ''}>${label}</a>`).join(' ');
}
function emit(page, { title, kind, body, srcDir = REPO, wide = false }) {
	const root = rel(page, 'index.html').replace(/index\.html$/, '');
	const vars = {
		title: esc(title ? `${title} · Convex roofs` : 'Convex roofs'),
		kind: kind + (wide ? ' site-wide' : ''), root, themejs: THEMEJS, nav: navHtml(page), body,
		colophon: `Built ${new Date().toISOString().slice(0, 16).replace('T', ' ')}Z by <code>print/render/site.mjs</code> from <code>dag.md</code>, <code>NORTHSTAR.md</code> and <code>print/build/md/</code>. ` +
			'Set in TeX Gyre Schola and Schola Math, League Spartan and Courier Prime.',
	};
	const html = PAGE.replace(/\{\{(\w+)\}\}/g, (_, k) => vars[k] ?? '');
	pages.set(page, { html, srcDir });
}
function titleblock({ idbox, dateline, title, subtitle, id = 'title' }) {
	return `<header class="titleblock">` + (idbox ? `<p class="idbox">${idbox}</p>` : '') + (dateline ? `<p class="dateline">${dateline}</p>` : '') +
		`<h1 class="title" id="${id}">${title}</h1>` + (subtitle ? `<p class="subtitle">${subtitle}</p>` : '') + `<hr class="title-rule"></header>`;
}
const statusMark = (s, text = s) => `<span class="status-mark" data-status="${esc(s)}">${esc(text)}</span>`;
const today = new Date().toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' });

// plain Markdown (dag.md, NORTHSTAR.md, or a pandoc AST) → HTML fragment with MathML; drops the first H1
function renderPlain(input, where, { ast = false } = {}) {
	let html = ast ? pandoc(['-f', 'json', '-t', 'html5', '--wrap=none'], JSON.stringify(input))
		: pandoc(['-f', 'markdown+smart', '-t', 'html5', '--wrap=none'], input);
	let h1 = '';
	html = html.replace(/^\s*<h1\b[^>]*>([\s\S]*?)<\/h1>\s*/, (_, t) => { h1 = t; return ''; });
	return { html: renderMath(html, where), h1 };
}

// ── main ─────────────────────────────────────────────────────────────────────

async function main() {
	await loadMacros();
	await loadRenderer();
	const { ast, ti, rows, groups } = readDag();
	renderCells(ast, ti);          // before the table page adds its links to the same AST
	const byId = linkDeps(rows);

	// node sources: A's house Markdown; until it exists, the plain .md files in nodes/
	const sources = new Map();
	const mdNodes = path.join(MD, 'nodes');
	if (fs.existsSync(mdNodes)) {
		for (const f of fs.readdirSync(mdNodes)) if (f.endsWith('.md')) sources.set(f.slice(0, -3), { path: path.join(mdNodes, f), house: true });
	} else {
		fail('print/build/md/nodes/ (delegate A) does not exist: node pages show their row of dag.md only');
		for (const f of fs.readdirSync(path.join(REPO, 'nodes'))) {
			const id = f.replace(/\.md$/, '');
			if (f.endsWith('.md') && /^[a-z]{2}-/.test(f) && !fs.existsSync(path.join(REPO, 'nodes', id + '.tex'))) sources.set(id, { path: path.join(REPO, 'nodes', f), house: false });
		}
	}
	// node order: dag.md rows, then source files with no row
	const extras = [...sources.keys()].filter((id) => !byId.has(id)).sort();
	const order = [...rows.map((r) => r.id), ...extras];

	// render every node first (titles are needed by the contents and the graph)
	const rendered = new Map();
	for (const id of order) {
		const src = sources.get(id);
		if (!src) continue;
		try {
			rendered.set(id, src.house ? await renderHouse(src.path, { kind: 'node', name: id, status: byId.get(id)?.status, page: `nodes/${id}.html` })
				: (() => { const r = renderPlain(read(src.path), `nodes/${id}.md`); return { html: `<article class="doc" data-doc="nodes">${r.html}</article>`, title: stripTags(r.h1).replace(new RegExp(`^${id}\\s*[—–-]\\s*`), '') }; })());
		} catch (e) { fail(`node ${id}: ${e.message.split('\n')[0]}`); }
	}
	const titles = new Map();
	for (const id of order) {
		const r = byId.get(id);
		let t = rendered.get(id)?.title;
		if (!t && r) t = oneLine(r.statementText);
		titles.set(id, t || id);
	}

	// documents (house Markdown from A); overview only if present
	const DOCS = [
		['dictionary', 'Dictionary', 'The terms, one entry each'],
		['summary', 'Summary', 'What is proved so far'],
		['plan', 'Plan', 'The plan of the work'],
		['overview', 'Overview', 'Formation from every point of view'],
	];
	const docSrcDir = { dictionary: REPO, summary: path.join(REPO, 'summary'), plan: path.join(REPO, 'plan'), overview: path.join(REPO, 'overview') };
	const docs = [];
	for (const [doc, label, blurb] of DOCS) {
		const p = path.join(MD, `${doc}.md`);
		if (!fs.existsSync(p)) {
			if (doc === 'overview') continue;
			fail(`print/build/md/${doc}.md does not exist: no ${doc}.html`);
			continue;
		}
		try { docs.push({ doc, label, blurb, ...(await renderHouse(p, { kind: 'doc', name: doc, page: `${doc}.html` })) }); }
		catch (e) { fail(`${doc}: ${e.message.split('\n')[0]}`); }
	}

	NAV = [['index.html', 'Contents'], ['graph.html', 'Graph'], ['dag.html', 'Table'],
		...docs.map((d) => [`${d.doc}.html`, d.label]), ['northstar.html', 'North star']];

	// documents
	for (const d of docs) emit(`${d.doc}.html`, { title: d.title || d.label, kind: 'doc', body: d.html, srcDir: docSrcDir[d.doc] });

	// NORTHSTAR.md
	{
		const r = renderPlain(read(path.join(REPO, 'NORTHSTAR.md')), 'NORTHSTAR.md');
		const title = r.h1 || 'North star';
		emit('northstar.html', { title: stripTags(title), kind: 'doc', body: `<article class="doc" data-doc="northstar">${titleblock({ idbox: 'North star', dateline: 'NORTHSTAR.md', title })}${r.html}</article>` });
	}

	// dag.md as a page: ids in the first and "depends on" columns, and code spans naming a row, link to nodes
	{
		const ids = new Set(rows.map((x) => x.id));
		const link = (inl, id) => ({ t: 'Link', c: [['', ['ref', 'ref-node'], []], inl, [`nodes/${id}.html`, '']] });
		const linkStrs = (inls) => inls.flatMap((x) => {
			if (x.t === 'Str') {
				const out = []; let last = 0;
				for (const m of x.c.matchAll(ID_RE)) {
					if (!ids.has(m[0])) continue;
					if (m.index > last) out.push({ t: 'Str', c: x.c.slice(last, m.index) });
					out.push(link([{ t: 'Str', c: m[0] }], m[0])); last = m.index + m[0].length;
				}
				if (last === 0) return [x];
				if (last < x.c.length) out.push({ t: 'Str', c: x.c.slice(last) });
				return out;
			}
			if (x.t === 'Code' && ids.has(x.c[1].trim())) return [link([x], x.c[1].trim())];
			if (x.t === 'Code') { const m = x.c[1].match(/^nodes\/([a-z]{2}-[a-z0-9-]+)\.(tex|md)$/); if (m && ids.has(m[1])) return [link([x], m[1])]; }
			if (['Strong', 'Emph', 'Span'].includes(x.t)) { const c = x.c; if (x.t === 'Span') return [{ t: 'Span', c: [c[0], linkStrs(c[1])] }]; return [{ t: x.t, c: linkStrs(c) }]; }
			return [x];
		});
		const table = ast.blocks[ti];
		for (const tb of table.c[4]) for (const row of tb[3]) {
			if (row[0][1].includes('group')) continue;
			row[1].forEach((cell, c) => {
				const f = c === 0 || c === 2 ? linkStrs : (inls) => codeLinksOnly(inls, ids, link);
				cell[4] = cell[4].map((b) => (b.t === 'Plain' || b.t === 'Para') ? { t: b.t, c: f(b.c) } : b);
			});
		}
		let { html, h1 } = renderPlain(ast, 'dag.md', { ast: true });
		html = html.replace(/<colgroup>[\s\S]*?<\/colgroup>\s*/g, '')
			.replace(/<table>/, '<div class="table-frame" tabindex="0" role="region" aria-label="The node table of dag.md"><table>')
			.replace(/<\/table>/, '</table></div>');
		emit('dag.html', { title: stripTags(h1) || 'Node graph', kind: 'dag', wide: true,
			body: `<article class="doc" data-doc="dag">${titleblock({ idbox: 'dag.md', dateline: `${rows.length} rows · ${today}`, title: 'The node table', subtitle: 'dag.md as it stands; the drawing is on the <a href="graph.html">graph</a> page.' })}${html}</article>` });
	}

	// graph.html
	{
		const g = graphSvg(rows, byId, titles);
		const counts = {};
		rows.forEach((r) => (counts[r.status] = (counts[r.status] ?? 0) + 1));
		const legend = ['accepted', 'draft', 'open', 'input', 'merged', 'other'].filter((s) => counts[s])
			.map((s) => `<li>${statusMark(s)} ${counts[s]}</li>`).join('');
		const allRows = rows.filter((r) => r.all).map((r) => `<a href="nodes/${r.id}.html">${r.id}</a>`).join(', ');
		const script = `<script>
document.querySelectorAll('svg.dag a.n').forEach(function (a) {
  var id = a.getAttribute('data-id');
  function mark(on) { document.querySelectorAll('svg.dag line[data-from="' + id + '"], svg.dag line[data-to="' + id + '"]').forEach(function (l) { l.classList.toggle('hl', on); }); }
  a.addEventListener('mouseenter', function () { mark(true); }); a.addEventListener('mouseleave', function () { mark(false); });
  a.addEventListener('focus', function () { mark(true); }); a.addEventListener('blur', function () { mark(false); });
});
</script>`;
		emit('graph.html', { title: 'The node graph', kind: 'graph', wide: true, body:
			`<article class="doc" data-doc="graph">${titleblock({ idbox: 'Graph', dateline: `${rows.length} nodes · ${g.nEdges} dependencies · ${today}`, title: 'The node graph' })}` +
			`<p id="graph-caption">Each box is a row of <a href="dag.html">dag.md</a>; a line joins a node (right) to a node it depends on (left). ` +
			`Columns are the depth of the dependency: a node with no dependency stands in the first column, every other node one column to the right of the deepest node it depends on.` +
			(allRows ? ` ${allRows} depends on all nodes and stands alone in the last column, without lines.` : '') +
			` Solid black: accepted; red outline: draft; outline: open; dotted: input; dashed grey: merged or folded. ★ marks a question of the north star. Each box links to its node.</p>` +
			`<ul class="graph-legend">${legend}</ul>` +
			`<div class="graph-frame" tabindex="0" role="region" aria-label="The node graph, scrolls sideways">${g.svg}</div></article>${script}` });
	}

	// node pages
	order.forEach((id, i) => {
		const page = `nodes/${id}.html`;
		const r = byId.get(id);
		const prev = order[i - 1], next = order[i + 1];
		const nodeLink = (n) => `<a href="${n}.html" title="${esc(titles.get(n))}">${n}</a>`;
		let body;
		if (rendered.has(id)) {
			const n = rendered.get(id);
			body = n.html;
			if (!/class="titleblock"/.test(body)) {
				// the page's head is the series title block; the node head below keeps its status and dependencies
				body = body.replace(/(<header class="nodehead">)\s*<span class="node-id">[\s\S]*?<\/span>\s*<h2 class="node-title"[^>]*>[\s\S]*?<\/h2>/, '$1');
				body = titleblock({ idbox: esc(id), dateline: r ? `${esc(r.status)} · ${esc(r.group)}` : 'not a row of dag.md', title: n.titleHtml || esc(id), id: `${id}-title` }) + body;
			}
		} else {
			body = titleblock({ idbox: esc(id), dateline: `${esc(r.status)} · ${esc(r.group)}`, title: esc(titles.get(id)) }) +
				`<p class="note-nosource">${sources.size ? 'No source file for this node in <code>nodes/</code>: its row of <code>dag.md</code> follows.' : 'Its row of <code>dag.md</code>:'}</p>` +
				`<dl class="dag-row"><dt>Statement</dt><dd>${cellHtml(r, 1)}</dd><dt>Depends on</dt><dd>${cellHtml(r, 2)}</dd><dt>Status</dt><dd>${cellHtml(r, 3)}</dd></dl>`;
		}
		const links = `<nav class="node-links" aria-label="This node in the graph"><dl>` +
			(r ? `<dt>Status</dt><dd>${statusMark(r.status)} <a href="../dag.html#row-${id}">row in the table</a></dd>` : `<dt>Status</dt><dd>not a row of dag.md</dd>`) +
			(r ? `<dt>Depends on</dt><dd>${r.all ? 'all nodes' : r.deps.length ? r.deps.map(nodeLink).join(' ') : 'nothing in the graph'}</dd>` : '') +
			(r ? `<dt>Used by</dt><dd>${r.users.length ? r.users.map(nodeLink).join(' ') : 'no node yet'}</dd>` : '') +
			`</dl><p class="prevnext">` +
			(prev ? `<a class="prev" href="${prev}.html" rel="prev"><small>Previous</small>← ${prev}</a>` : '') +
			(next ? `<a class="next" href="${next}.html" rel="next"><small>Next</small>${next} →</a>` : '') + `</p></nav>`;
		emit(page, { title: `${id} — ${titles.get(id)}`, kind: 'node', body: body + links, srcDir: sources.get(id) ? (sources.get(id).house ? path.join(REPO, 'nodes') : path.dirname(sources.get(id).path)) : path.join(REPO, 'nodes') });
	});

	// index.html
	{
		const docItems = [
			['northstar.html', 'North star', 'The aim of the work'],
			...docs.map((d) => [`${d.doc}.html`, d.label, d.blurb]),
			['graph.html', 'The node graph', `${rows.length} nodes in layers by dependency`],
			['dag.html', 'The node table', 'dag.md, row by row'],
		].map(([h, l, b]) => `<li><a href="${h}">${l}</a><span>${b}</span></li>`).join('');
		const item = (id) => {
			const r = byId.get(id);
			const has = rendered.has(id);
			return `<li><a class="nid" href="nodes/${id}.html">${id}</a><span class="ntitle${has ? '' : ' nosource'}">${esc(titles.get(id))}${r?.star ? ' <span class="star" title="a question of the north star">★</span>' : ''}</span>` +
				(r ? statusMark(r.status) : statusMark('other', 'no row')) + `</li>`;
		};
		let nodes = groups.filter((g) => g.ids.length).map((g) => `<h2 class="contents-group">${esc(g.title)}</h2><ul class="contents-nodes">${g.ids.map(item).join('')}</ul>`).join('\n');
		if (extras.length) nodes += `<h2 class="contents-group">Source files without a row in dag.md</h2><ul class="contents-nodes">${extras.map(item).join('')}</ul>`;
		const nAcc = rows.filter((r) => r.status === 'accepted').length;
		emit('index.html', { title: '', kind: 'index', body:
			`<article class="doc" data-doc="index">${titleblock({ idbox: 'Convex roofs', dateline: today, title: 'Convex roofs as measures on projective space', subtitle: `${rows.length} nodes, ${nAcc} accepted; ${rendered.size} with a source.` })}` +
			`<nav class="contents" aria-label="Contents"><h2 class="contents-group">Documents</h2><ul class="contents-docs">${docItems}</ul>\n${nodes}</nav></article>` });
	}

	// cell HTML for node pages without source: rendered once, all cells in one pandoc call
	function cellHtml(r, c) { return CELLS.get(`${r.r}:${c}`) ?? ''; }

	// write, fix links, copy assets, check
	fixLinks(new Set(order));
	fs.rmSync(OUT, { recursive: true, force: true });
	for (const [p, { html }] of pages) {
		fs.mkdirSync(path.join(OUT, path.dirname(p)), { recursive: true });
		fs.writeFileSync(path.join(OUT, p), html);
	}
	copyAssets();
	const problems = check();
	console.log(`site: ${pages.size} pages in ${path.relative(REPO, OUT)}/ (renderer: ${renderer.name}; stylesheet: ${STYLE}); ` +
		`${rows.length} rows of dag.md, ${rendered.size} node sources, ${docs.length} documents; ${warnings.length} warnings`);
	if (problems.length) {
		console.error(`site check failed, ${problems.length} problems:\n  ` + problems.slice(0, 60).join('\n  ') + (problems.length > 60 ? `\n  … and ${problems.length - 60} more` : ''));
		process.exit(1);
	}
	console.log('site check: no outside request, every internal link resolves, every page has a title');
}

// The node-row cells (statement, depends, status) as HTML, for node pages without a source.
const CELLS = new Map();
function renderCells(ast, ti) {
	const table = ast.blocks[ti];
	const blocks = [];
	table.c[4].flatMap((tb) => [...tb[2], ...tb[3]]).forEach((row, r) => row[1].forEach((cell, c) => {
		blocks.push({ t: 'Div', c: [[`cell-${r}-${c}`, [], []], cell[4]] });
	}));
	const html = pandoc(['-f', 'json', '-t', 'html5', '--wrap=none'], JSON.stringify({ ...ast, blocks }));
	for (const m of html.matchAll(/<div id="cell-(\d+)-(\d+)">([\s\S]*?)<\/div>(?=\s*(?:<div id="cell-|$))/g)) CELLS.set(`${m[1]}:${m[2]}`, renderMath(m[3], 'dag.md'));
}
function codeLinksOnly(inls, ids, link) {
	return inls.flatMap((x) => {
		if (x.t === 'Code' && ids.has(x.c[1].trim())) return [link([x], x.c[1].trim())];
		if (x.t === 'Code') { const m = x.c[1].match(/^nodes\/([a-z]{2}-[a-z0-9-]+)\.(tex|md)$/); if (m && ids.has(m[1])) return [link([x], m[1])]; }
		if (x.t === 'Strong' || x.t === 'Emph') return [{ t: x.t, c: codeLinksOnly(x.c, ids, link) }];
		return [x];
	});
}
function oneLine(s) {
	s = s.replace(/^\*+|\*+$/g, '');
	const first = s.split(/(?<=[.;])\s/)[0];
	const t = first.length < 20 ? s : first;
	return t.length > 110 ? t.slice(0, 107).replace(/\s+\S*$/, '') + ' …' : t;
}

// ── links: in-page anchors that live elsewhere, and links to repo files ─────

function fixLinks(nodeIds) {
	const idsOf = new Map();
	const where = new Map();    // id → [pages]
	for (const [p, { html }] of pages) {
		const ids = new Set([...html.matchAll(/\sid="([^"]+)"/g)].map((m) => unesc(m[1])));
		idsOf.set(p, ids);
		for (const id of ids) { if (!where.has(id)) where.set(id, []); where.get(id).push(p); }
	}
	const special = new Map([
		['dag.md', 'dag.html'], ['NORTHSTAR.md', 'northstar.html'],
		['dictionary.tex', 'dictionary.html'], ['dictionary.pdf', 'dictionary.html'], ['dictionary.md', 'dictionary.html'],
		['summary/summary.tex', 'summary.html'], ['summary/summary.pdf', 'summary.html'],
		['plan/plan.tex', 'plan.html'], ['plan/plan.pdf', 'plan.html'],
		['overview/overview.tex', 'overview.html'], ['overview/overview.pdf', 'overview.html'],
	]);
	for (const [p, rec] of pages) {
		const own = idsOf.get(p);
		rec.html = rec.html.replace(/(<a\b[^>]*?\shref=")([^"]*)(")/g, (all, a, href, b) => {
			const raw = unesc(href);
			if (/^[a-z][a-z0-9+.-]*:/i.test(raw) || raw.startsWith('//')) return all;    // http, mailto: left alone
			const [file, frag = ''] = raw.split('#');
			if (!file) {                                       // #frag
				if (own.has(frag)) return all;
				let target = null;
				if (nodeIds.has(frag) && pages.has(`nodes/${frag}.html`)) target = `nodes/${frag}.html`;
				else {
					const pre = [...nodeIds].find((n) => frag.startsWith(n + '-') && idsOf.get(`nodes/${n}.html`)?.has(frag));
					if (pre) target = `nodes/${pre}.html#${frag}`;
					else if (where.get(frag)?.length) target = `${where.get(frag)[0]}#${frag}`;
				}
				return target ? a + esc(rel(p, target)) + b : all;     // left unresolved: the check reports it
			}
			if (pages.has(path.posix.normalize(path.posix.join(path.posix.dirname(p), file)))) return all;  // already a site link
			// a link written against the source's own directory (e.g. "fd-ensembles.tex", "../refs/x/paper.pdf")
			const abs = path.resolve(rec.srcDir, decodeURI(file));
			const repoRel = path.relative(REPO, abs).split(path.sep).join('/');
			const node = repoRel.match(/^nodes\/([a-z]{2}-[a-z0-9-]+)\.(tex|md|pdf)$/);
			let target = null;
			if (node && pages.has(`nodes/${node[1]}.html`)) target = `nodes/${node[1]}.html`;
			else if (special.has(repoRel) && pages.has(special.get(repoRel))) target = special.get(repoRel);
			if (target) return a + esc(rel(p, target) + (frag ? '#' + frag : '')) + b;
			if (fs.existsSync(abs) && !repoRel.startsWith('..')) {        // a file of the checkout outside the site
				const fromDir = path.dirname(path.join(OUT, p));
				return a.replace(/<a\b/, '<a data-repo-file="' + esc(repoRel) + '"') + esc(path.relative(fromDir, abs).split(path.sep).join('/') + (frag ? '#' + frag : '')) + b;
			}
			return all;
		});
	}
}

// ── assets ───────────────────────────────────────────────────────────────────

let STYLE = 'stub';
function copyAssets() {
	const styles = path.join(OUT, 'styles');
	const fonts = path.join(OUT, 'fonts');
	fs.mkdirSync(styles, { recursive: true });
	fs.mkdirSync(fonts, { recursive: true });
	const dScreen = path.join(PRINT, 'styles', 'screen.css');
	if (fs.existsSync(dScreen)) {
		STYLE = 'print/styles/screen.css';
		// screen.css and anything it imports from print/styles/
		for (const f of fs.readdirSync(path.join(PRINT, 'styles'))) if (f.endsWith('.css') && f !== 'print.css' && !f.startsWith('page-')) fs.copyFileSync(path.join(PRINT, 'styles', f), path.join(styles, f));
	} else {
		warn('print/styles/screen.css (delegate D) does not exist yet: using templates/stub.css');
		fs.copyFileSync(path.join(TPL, 'stub.css'), path.join(styles, 'screen.css'));
	}
	fs.copyFileSync(path.join(TPL, 'site.css'), path.join(styles, 'site.css'));
	// every font a stylesheet names is copied from design/fonts/web into fonts/, and its url() pointed there
	for (const f of fs.readdirSync(styles)) {
		const p = path.join(styles, f);
		const css = read(p).replace(/url\(\s*(['"]?)([^'")]+)\1\s*\)/g, (all, q, u) => {
			if (/^(data:|#)/.test(u) || /^(https?:)?\/\//.test(u)) return all;     // remote ones are caught by the check
			const name = path.basename(u.split(/[?#]/)[0]);
			if (/\.(woff2?|otf|ttf)$/i.test(name)) {
				const src = path.join(FONTS, name);
				if (!fs.existsSync(src)) { fail(`styles/${f}: font ${name} is not in design/fonts/web/`); return all; }
				fs.copyFileSync(src, path.join(fonts, name));
				return `url("../fonts/${name}")`;
			}
			return all;
		});
		fs.writeFileSync(p, css);
	}
}

// ── checks ───────────────────────────────────────────────────────────────────

function walk(dir) {
	return fs.readdirSync(dir, { withFileTypes: true }).flatMap((e) => e.isDirectory() ? walk(path.join(dir, e.name)) : [path.join(dir, e.name)]);
}
function check() {
	const problems = [];
	const files = walk(OUT);
	const idCache = new Map();
	const idsIn = (f) => {
		if (!idCache.has(f)) idCache.set(f, new Set([...read(f).matchAll(/\sid="([^"]+)"/g)].map((m) => unesc(m[1]))));
		return idCache.get(f);
	};
	const remote = (u) => /^\s*(https?:)?\/\//i.test(u);
	for (const f of files) {
		const relf = path.relative(OUT, f);
		if (!/\.(html|css|js|svg)$/.test(f)) continue;
		const text = read(f);
		// url() and @import anywhere (stylesheets, style attributes, <style>)
		for (const m of text.matchAll(/url\(\s*(['"]?)([^'")]+)\1\s*\)/g)) {
			if (remote(m[2])) problems.push(`${relf}: remote url(${m[2]})`);
			else if (!/^(data:|#)/.test(m[2]) && !fs.existsSync(path.resolve(path.dirname(f), m[2].split(/[?#]/)[0]))) problems.push(`${relf}: url(${m[2]}) does not resolve`);
		}
		for (const m of text.matchAll(/@import\s+(?:url\()?\s*['"]?([^'")\s;]+)/g)) if (remote(m[1])) problems.push(`${relf}: remote @import ${m[1]}`);
		if (!f.endsWith('.html')) continue;
		const html = text.replace(/<annotation\b[\s\S]*?<\/annotation>/g, '');
		const title = html.match(/<title>([\s\S]*?)<\/title>/);
		if (!title || !stripTags(title[1])) problems.push(`${relf}: no title`);
		for (const m of html.matchAll(/<([a-zA-Z][\w:-]*)\b([^>]*)>/g)) {
			const tag = m[1].toLowerCase();
			for (const a of m[2].matchAll(/\s(href|src|srcset|data|action|poster|xlink:href|formaction)\s*=\s*("([^"]*)"|'([^']*)')/gi)) {
				const attr = a[1].toLowerCase();
				const val = unesc(a[3] ?? a[4] ?? '');
				const urls = attr === 'srcset' ? val.split(',').map((s) => s.trim().split(/\s+/)[0]) : [val];
				for (const u of urls) {
					if (remote(u)) {
						if (tag === 'a' && attr === 'href') continue;   // a plain link to a reference
						problems.push(`${relf}: remote resource <${tag} ${attr}="${u}">`);
						continue;
					}
					if (/^(mailto:|data:|javascript:)/i.test(u)) { if (/^javascript:/i.test(u)) problems.push(`${relf}: javascript: URL`); continue; }
					if (/^[a-z][a-z0-9+.-]*:/i.test(u)) { problems.push(`${relf}: unexpected URL scheme ${u}`); continue; }
					if (attr !== 'href' && attr !== 'src' && attr !== 'xlink:href') continue;
					const [file, frag] = u.split('#');
					const target = file ? path.resolve(path.dirname(f), decodeURI(file)) : f;
					if (!fs.existsSync(target)) { problems.push(`${relf}: link ${u} does not resolve`); continue; }
					if (frag && target.endsWith('.html') && !idsIn(target).has(decodeURIComponent(frag))) problems.push(`${relf}: link ${u}: no id "${frag}" there`);
				}
			}
		}
	}
	return problems;
}

main().catch((e) => {
	console.error('site build failed: ' + (TOLERANT ? e.stack : e.message));
	process.exit(1);
});
