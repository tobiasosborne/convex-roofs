// node --test print/render/test/   — phase 2 of wave 4 (waves/wave-04-tasks/pipe-2.md): the faults
// the rebit summary found, each held by a test.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { renderDoc, inlineSvg, docContents, buildAll } from '../render.mjs';

const tmp = () => fs.mkdtempSync(path.join(os.tmpdir(), 'roofs-pipe2-'));
const md = (dir, name, text) => { const f = path.join(dir, name); fs.writeFileSync(f, text); return f; };
const SVG = '<svg xmlns="http://www.w3.org/2000/svg" width="200pt" height="100pt" viewBox="0 0 200 100">' +
	'<title>The roof &amp; its chord</title><desc>a test</desc><g id="p1"><title>inner</title><path d="M0 0L1 1" style="stroke: #161514"/></g></svg>';

test('fault 1: an inlined SVG keeps no <title>; its first title is the aria-label', () => {
	const s = inlineSvg(SVG, 'fig-x');
	assert.doesNotMatch(s, /<title/);
	assert.match(s, /^<svg[^>]* role="img" aria-label="The roof &amp; its chord"/);
	assert.match(s, /<desc>a test<\/desc>/);
});

test('fault 2: toc: in the front matter decides the contents list', () => {
	const toc = [1, 2, 3].map((n) => ({ level: 2, id: `s${n}`, num: String(n), html: `S${n}` }));
	assert.equal(docContents(toc, false), '');
	assert.match(docContents(toc, null), /<nav class="contents"/);          // unset: three numbered sections
	assert.match(docContents(toc.slice(0, 1), true), /<nav class="contents"/);
	assert.equal(docContents(toc.slice(0, 2), null), '');
	const d = tmp();
	const body = '\n## One {#sec-a}\n\nx\n\n## Two {#sec-b}\n\ny\n\n## Three {#sec-c}\n\nz\n';
	for (const [v, want] of [['false', false], ['true', true], [null, true]]) {
		const f = md(d, `t-${v}.md`, `---\ntitle: "T"\n${v === null ? '' : `toc: ${v}\n`}---\n${body}`);
		const r = renderDoc(f, { kind: 'doc', index: { present: [], dag: [] } });
		assert.equal(/<nav class="contents"/.test(r.html), want, `toc: ${v}`);
	}
});

test('fault 3: {width=60%}, a length and {width=wide} reach the figure; a bad width is a warning', () => {
	const d = tmp();
	fs.writeFileSync(path.join(d, 'f.svg'), SVG);
	const f = md(d, 'w.md', '---\ntitle: "W"\n---\n\n![A.](f.svg){#fig-a width=60%}\n\n![B.](f.svg){#fig-b width=wide}\n\n' +
		'![C.](f.svg){#fig-c width=3in}\n\n![D.](f.svg){#fig-d width=huge}\n\nSee @fig-a, @fig-b, @fig-c, @fig-d.\n');
	const r = renderDoc(f, { kind: 'doc', index: { present: [], dag: [] } });
	assert.match(r.html, /<figure class="figure" id="fig-a"[^>]* style="--fig-w: 60%"/);
	assert.match(r.html, /<figure class="figure figure-wide" id="fig-b"/);
	assert.match(r.html, /<figure class="figure" id="fig-c"[^>]* style="--fig-w: 3in"/);
	assert.ok(r.warnings.some((w) => /width "huge"/.test(w)));
	const css = fs.readFileSync(new URL('../../styles/doc.css', import.meta.url), 'utf8');
	assert.match(css, /\.figure-art \{[^}]*width: var\(--fig-w, 100%\)/);
});

test('a line starting @label. (pandoc example list) fails as an unresolved reference', () => {
	const d = tmp();
	const f = md(d, 'ex.md', '---\ntitle: "E"\n---\n\nSee @eq-a.\n\n@eq-a. Then.\n');
	const r = renderDoc(f, { kind: 'doc', tolerant: true, index: { present: [], dag: [] } });
	assert.ok(r.unresolved.some((u) => /example list/.test(u)));
});

test('fault 5: --only renders just its documents, and a failed render leaves no older page', () => {
	const out = tmp();
	const mdRoot = tmp();
	fs.mkdirSync(path.join(mdRoot, 'nodes'));
	md(mdRoot, 'summary.md', '---\ndoc: summary\ntitle: "S"\n---\n\nText.\n');
	md(mdRoot, 'plan.md', '---\ndoc: plan\ntitle: "P"\n---\n\n$\\nosuchmacro x$\n');   // Temml refuses this
	fs.mkdirSync(path.join(out, 'print'), { recursive: true });
	md(path.join(out, 'print'), 'plan.html', 'OLD');
	md(path.join(out, 'print'), 'dictionary.html', 'OTHER');
	const rep = buildAll({ mdRoot, outRoot: out, only: ['summary', 'plan'], dag: new Map() });
	assert.deepEqual(Object.keys(rep.docs).sort(), ['plan', 'summary']);
	assert.ok(rep.docs.summary.ok && !rep.docs.plan.ok);
	assert.ok(fs.existsSync(path.join(out, 'print', 'summary.report.json')));
	assert.ok(!fs.existsSync(path.join(out, 'print', 'plan.html')), 'the stale plan.html is gone');
	assert.equal(fs.readFileSync(path.join(out, 'print', 'dictionary.html'), 'utf8'), 'OTHER', 'other documents untouched');
});
