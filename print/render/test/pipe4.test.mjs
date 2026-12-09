import { after, before, test } from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { renderDoc } from '../render.mjs';
import { chromium } from 'playwright';

const file = (name) => new URL('../../' + name, import.meta.url);
let browser;
before(async () => { browser = await chromium.launch(); });
after(async () => { await browser?.close(); });

async function paginate(body, inspect, css = '', opts = {}) {
	const page = await browser.newPage();
	try {
		const style = `@page {size: 300px 170px; margin: 30px}
			 p {orphans:1;widows:1} * {box-sizing:border-box} body,p,figure,table {margin:0}
			.doc {font:16px/20px Arial} ${css}`;
		await page.route('http://fixture.test/doc', (route) => route.fulfill({
			contentType: 'text/html', body: `<!doctype html><style>${style}</style><article class="doc">${body}</article>`,
		}));
		await page.goto('http://fixture.test/doc');
		await page.addScriptTag({path: file('node_modules/pagedjs/dist/paged.js').pathname});
		await page.addScriptTag({path: file('paginate.js').pathname});
		const result = await page.evaluate((o) => window.__roofsPaginate(o), opts);
		assert.ifError(result.error);
		return {result, data: await page.evaluate(inspect)};
	} finally { await page.close(); }
}

test('a break before a repeated text node resumes at that occurrence', async () => {
	const body = '<p><b>start</b> first (extended)<br>second<br>third<br>fourth<br><b style="display:inline-block;width:100%">fifth</b> (<b>end</b>).</p>';
	const {data} = await paginate(body, () => [...document.querySelectorAll('.pagedjs_page_content p')].map(p => p.textContent));
	assert.equal(data.length, 2);
	assert.equal(data.join(''), 'start first (extended)secondthirdfourthfifth (end).');
});

test('a table keeps its first row and repeats its header on every continuation', async () => {
	const rows = Array.from({length: 12}, (_, i) => `<tr><td>row ${i}</td></tr>`).join('');
	const {data} = await paginate(`<p style="height:84px">Introduction</p>
		<table><thead><tr><th id="col">Heading</th></tr></thead><tbody>${rows}</tbody></table>`,
		() => [...document.querySelectorAll('.pagedjs_page_content table')].map(t => ({
			head: t.tHead?.innerText.trim(), rows: [...t.querySelectorAll('tbody tr')].map(r => r.innerText),
			ids: t.querySelectorAll('#col').length,
		})), 'table {border-collapse:collapse} th,td {padding:0; height:20px} tr {break-inside:avoid}');
	assert.ok(data.length >= 3);
	assert.ok(data.every(t => t.head === 'Heading' && t.rows.length), JSON.stringify(data));
	assert.deepEqual(data.flatMap(t => t.rows), Array.from({length: 12}, (_, i) => 'row ' + i));
	assert.equal(data.reduce((n, t) => n + t.ids, 0), 1);
});

test('a statement title travels with its opening claim', async () => {
	const {data} = await paginate('<p style="height:84px">Introduction</p><div class="theorem"><p>' +
		'<span class="env-label">Theorem 1</span> <span class="env-title">(Title)</span>. ' +
		'<span style="display:inline-block;width:100%">First claim.</span></p></div>',
		() => [...document.querySelectorAll('.pagedjs_page_content')].map(e => e.innerText));
	assert.deepEqual(data.map(s => s.includes('Theorem')), data.map(s => s.includes('First claim')));
});

test('a figure between a statement and a proof follows the proof, including run-in proofs', async () => {
	for (const proof of ['<div class="proof"><p>Proof.</p></div>', '<p><em>Idea of the proof.</em> Here.</p>']) {
		const {data} = await paginate(`<div class="proposition"><p>Claim.</p></div><figure id="f">Picture.</figure>${proof}`,
			() => document.querySelector('.pagedjs_pages figure').previousElementSibling.textContent);
		assert.match(data, /proof/i);
	}
});

test('the proof square stays on the page with the last line', async () => {
	const {data} = await paginate('<p style="height:68px">Introduction</p><div class="proof">' +
		'<div class="step"><div class="step-body"><p>Premise.<br>Conclusion.</p></div></div><span class="qed-mark"></span></div>',
		() => {
			const mark = document.querySelector('.pagedjs_pages .qed-mark');
			const page = mark.closest('.pagedjs_page_content');
			const r = mark.getBoundingClientRect(), a = page.getBoundingClientRect();
			return r.bottom <= a.bottom + 1 && r.left >= a.left && r.right <= a.right + 1 ? page.innerText : 'outside the page';
		},
		'.qed-mark {display:block;width:8px;height:8px}');
	assert.match(data, /Conclusion/);
});

test('all parts of an inline formula and its punctuation stay on the same line and page', async () => {
	const {data} = await paginate('<p style="height:84px">Intro.</p><p><b style="display:inline-block;width:165px">Lead</b> ' +
		'<math><semantics><mrow><mi>alpha</mi><mo>=</mo></mrow></semantics></math><wbr><span class="math-punct"><math class="math-cont"><mrow><mi>beta</mi></mrow></math>.</span></p>',
		() => [...document.querySelectorAll('.pagedjs_pages mi')].map(e => [e.closest('.pagedjs_page').dataset.pageNumber, Math.round(e.getBoundingClientRect().top)]));
	assert.equal(data.length, 2);
	assert.deepEqual(data[0], data[1]);
});

test('a hole over 30 percent identifies the kept block', async () => {
	const {result} = await paginate('<p style="height:58px">Start.</p>' +
		'<figure class="figure" id="fig-kept" style="height:80px;break-inside:avoid">A picture</figure>', () => null);
	assert.ok(result.diagnostics.warnings.some(w => /p\. 1:.*empty.*fig-kept/.test(w)), JSON.stringify(result.diagnostics));
});

test('a later figure can fill the gap before a kept block', async () => {
	const body = '<p style="height:55px">First.</p><div class="hyp" style="break-inside:avoid;height:82px"><p>Kept block.</p></div>' +
		'<figure class="figure" id="fig-fit" style="break-inside:avoid;height:40px">Picture</figure>';
	const first = await paginate(body, () => null);
	const second = await paginate(body, () => document.querySelector('.pagedjs_pages #fig-fit').closest('.pagedjs_page').dataset.pageNumber,
		'', {defer:first.result.defer});
	assert.equal(second.data, '1');
	assert.equal(second.result.diagnostics.warnings.length, 0);
});

test('native theorem citations survive both sides of fidelity checking', t => {
	const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'roofs-thm-'));
	t.after(() => fs.rmSync(dir, {recursive:true, force:true}));
	const md = path.join(dir, 'test.md'), html = path.join(dir, 'test.html');
	fs.writeFileSync(md, '::: {.theorem #thm-one number="1"}\nThe first claim.\n:::\n\nSee @thm-one.\n');
	const document = renderDoc(md, {kind:'doc', index:{present:[],dag:[]}});
	fs.writeFileSync(html, document.html);
	const check = () => JSON.parse(execFileSync(file('../.venv/bin/python').pathname, ['-c',
		'import sys,json; sys.path.insert(0,sys.argv[1]); import fidelity; from pathlib import Path; ' +
		'r=fidelity.check_pair(Path(sys.argv[2]),Path(sys.argv[3]),macros={}); print(json.dumps([r.ok,r.n_refs]))',
		file('check').pathname, md, html], {encoding:'utf8'}));
	assert.deepEqual(check(), [true,1]);
	fs.writeFileSync(html, document.html.replace(/<a class="ref ref-theorem"[^>]*>[^<]*<\/a>/, 'Theorem 1'));
	assert.deepEqual(check(), [false,1]);
});

test('a bold run-in ending in a colon has a visible word space', t => {
	const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'roofs-run-in-'));
	t.after(() => fs.rmSync(dir, {recursive:true, force:true}));
	const md = path.join(dir, 'test.md');
	fs.writeFileSync(md, '**Bosons:**with a preparation.\n\n**Cost:** with a witness.\n');
	const {html} = renderDoc(md, {kind:'doc', index:{present:[],dag:[]}});
	assert.match(html, /<strong>Bosons:<\/strong>\u00a0with a preparation/);
	assert.match(html, /<strong>Cost:<\/strong>\u00a0with a witness/);
});

function buildFixture(t, name, body) {
	const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'roofs-print-'));
	t.after(() => fs.rmSync(dir, {recursive: true, force: true}));
	const input = path.join(dir, 'print'), work = path.join(dir, 'work');
	fs.mkdirSync(input);
	fs.symlinkSync(file('styles').pathname, path.join(dir, 'styles'));
	fs.symlinkSync(file('../design/fonts/web').pathname, path.join(dir, 'fonts'));
	fs.writeFileSync(path.join(input, name + '.html'), `<!doctype html><link rel="stylesheet" href="../styles/print.css">
		<article class="doc" data-shape="journal">${body}</article>`);
	fs.writeFileSync(path.join(input, name + '.report.json'), '{}');
	execFileSync(process.execPath, [file('build.mjs').pathname, name, '--root=' + dir, '--work=' + work, '--out=' + path.join(dir, 'out')], {stdio:'pipe'});
	return JSON.parse(fs.readFileSync(path.join(work, name, 'report.json')));
}

test('a reduced display warns with its identity, page and final scale', t => {
	const r = buildFixture(t, 'scale', `<p>${'A display reduction must name the formula. '.repeat(7)}</p>
		<div class="equation" id="eq-scale"><math display="block"><mrow><mi>x</mi><mspace width="40em"></mspace><mi>y</mi></mrow></math></div>`);
	assert.equal(r.scaled.length, 1);
	assert.ok(r.warnings.some(w => w.includes('eq-scale') && w.includes('p. 1') && w.includes(' %')), JSON.stringify(r.warnings));
});

test('a final step tag goes over with its justification', async () => {
	const {data} = await paginate('<p style="height:84px">Intro.</p><div class="proof"><div class="step qed">' +
		'<span class="step-tag" style="display:block">Step QED.</span><div class="step-body"><p>Justified.</p></div></div></div>',
		() => [...document.querySelectorAll('.pagedjs_page_content')].map(e => e.innerText));
	assert.deepEqual(data.map(s => s.includes('Step QED.')), data.map(s => s.includes('Justified.')));
});

test('the PDF-text check catches a repeated line even when it wraps differently', () => {
	const code = `from page_repeats import repeated_tail
assert repeated_tail(["previous text","which needs an affine cost", "for this prepa‐", "ration"], ["which needs an affine", "cost for this preparation and more"])
assert not repeated_tail(["previous paragraph"], ["another paragraph"])`;
	execFileSync(file('../.venv/bin/python').pathname, ['-c', code], {cwd:file('check').pathname});
});

test('a figure can settle after more than six measured passes', t => {
	const blocks = Array.from({length: 14}, (_, i) => `<p style="height:34px;margin:0">Paragraph ${i+1} travels as one block.</p>`);
	const r = buildFixture(t, 'convergence', `<p style="height:130px;margin:0">Introduction.</p>
		<figure class="figure" id="fig-tall" style="height:590px;margin:0"><figcaption>A tall figure.</figcaption></figure>${blocks.join('')}`);
	assert.ok(r.passes > 6, JSON.stringify(r.floats));
	assert.deepEqual(r.warnings, []);
});

test('a continuing page with a quarter of its height free passes the foot check', async () => {
	const body = '<p style="height:84px">Start.</p><div style="height:48px;break-inside:avoid"><p>Kept paragraph.</p></div>';
	const {result} = await paginate(body, () => null);
	assert.equal(result.pages, 2);
	assert.deepEqual(result.diagnostics.warnings, []);
});

test('moving a figure preserves the page-reference keys of its caption and the following text', async () => {
	const body = '<h2 id="s">Section</h2><figure class="figure" id="fig-a"><figcaption>' +
		'<a href="#s" class="ref-sec">Caption link</a></figcaption></figure><p><a href="#s" class="ref-sec">Text link</a></p>';
	const keys = () => Object.fromEntries([...document.querySelectorAll('.pagedjs_pages a[data-xi]')].map(a => [a.textContent, a.dataset.xi]));
	const initial = await paginate(body, keys);
	const floated = await paginate(body, keys, '', {defer:{'fig-a':1}});
	assert.deepEqual(floated.data, initial.data);
	assert.ok(floated.result.diagnostics.notes.some(n => n.includes('fig-a floats past')));
});

