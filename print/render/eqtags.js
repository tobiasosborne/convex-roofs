// print/render/eqtags.js — numbers of multi-line displays flush right, in Chromium.
//
// Temml sets the numbers of an align/gather (\tag) in a last column of the <mtable>, with an empty
// first column of width 50 %, and asks for the table to be 100 % wide. Chromium's MathML ignores
// that width, so the numbers sit beside the formula. This script gives the first and the last
// column the padding that spreads the table over its <math> (the measure): the lines stay
// centred and every number ends at the right edge. Padding is a horizontal change only, so a
// laid-out page keeps its height.
//
//   window.roofsSpreadTags(scope)   scope: an element or document; every tagged display inside
//
// Loaded by print/build.mjs before print/paginate.js (which calls it on each laid-out page) and
// inlined into the single-file pages (print/single.mjs), which call it on load and on resize.
(() => {
	function spread(math) {
		const t = math.querySelector(':scope > semantics > mtable, :scope > mtable');
		if (!t) return;
		const rows = [...t.children].filter((r) => r.localName === 'mtr');
		if (!rows.length || !rows[0].firstElementChild?.getAttribute('style')?.includes('width:50%')) return;
		for (const r of rows) { r.firstElementChild.style.paddingLeft = ''; r.lastElementChild.style.paddingLeft = ''; }
		const W = math.getBoundingClientRect().width;
		const T = t.getBoundingClientRect().width;
		const tagW = Math.max(...rows.map((r) => r.lastElementChild.getBoundingClientRect().width));
		const free = W - T;
		if (free <= 1) return;
		const pad1 = (free + tagW) / 2, pad2 = Math.max(0, (free - tagW) / 2);
		for (const r of rows) {
			r.firstElementChild.style.paddingLeft = `${pad1.toFixed(2)}px`;
			r.lastElementChild.style.paddingLeft = `${pad2.toFixed(2)}px`;
		}
	}
	window.roofsSpreadTags = (scope = document) => {
		for (const m of scope.querySelectorAll('.equation math[display="block"]')) spread(m);
	};
})();
