// view-ladder.mjs: drawing and interaction for the opening picture and demos 1–2. No mathematics:
// every number comes from ladder.mjs.
import { el, rich, clear, size, path, linear, widthOf } from "./svg.mjs";
import { fx } from "./fmt.mjs";
import { dial, fairBit } from "./ladder.mjs";

// a ladder of `k` rungs at (x0, y0), width w, height h; returns the rung x positions
function drawLadder(g, x0, y0, w, h, k, opts = {}) {
  const xs = Array.from({ length: k }, (_, j) => x0 + (k === 1 ? w / 2 : (j + 0.5) * (w / k)));
  const pad = Math.min(14, w / (2 * k));
  el("path", { d: `M${x0} ${y0}H${x0 + w}`, class: "leg" }, g);
  el("path", { d: `M${x0} ${y0 + h}H${x0 + w}`, class: "leg" }, g);
  xs.forEach((x, j) => {
    el("path", { d: `M${x} ${y0}V${y0 + h}`, class: "rung" }, g);
    el("circle", { cx: x, cy: y0, r: 3.2, class: "dot" }, g);
    el("circle", { cx: x, cy: y0 + h, r: 3.2, class: "dot" }, g);
    if (opts.labels) el("text", { x, y: y0 + h + 17, "text-anchor": "middle", class: "small", text: opts.labels[j] }, g);
  });
  void pad;
  return xs;
}

// ── Fig. 0 ─────────────────────────────────────────────────────────────────────────────────────────
export function hero(svg) {
  const W = widthOf(svg), narrow = W < 420;
  const H = narrow ? 170 : 190;
  clear(size(svg, W, H));
  const x0 = narrow ? 64 : 90, w = W - x0 - 24, y0 = 48, h = 72;
  const xs = drawLadder(svg, x0, y0, w, h, 4);
  el("text", { x: x0 - 10, y: y0 + 4, "text-anchor": "end", class: "ink", text: "Alice" }, svg);
  el("text", { x: x0 - 10, y: y0 + h + 4, "text-anchor": "end", class: "ink", text: "Bob" }, svg);
  xs.forEach((x, j) => {
    rich(svg, x + 6, y0 + h / 2 + 4, ["rung ", { t: String(j + 1) }], { class: "small" });
    rich(svg, x, y0 - 10, [{ t: "A", it: true }, { t: String(j + 1), sub: true }], { "text-anchor": "middle", class: "serif small" });
    rich(svg, x, y0 + h + 20, [{ t: "B", it: true }, { t: String(j + 1), sub: true }], { "text-anchor": "middle", class: "serif small" });
  });
  // the bracket over Alice's whole leg
  const yb = 18;
  el("path", { d: `M${x0} ${yb + 8}V${yb}H${x0 + w}V${yb + 8}`, class: "accline" }, svg);
  rich(svg, x0 + w / 2, yb - 5, ["cost of a pure ladder = entropy of ", { t: "A", it: true }, { t: "1", sub: true }, "⋯", { t: "A", it: true }, { t: "4", sub: true }], { "text-anchor": "middle", class: "acc small" });
}

// ── Demo 1 ─────────────────────────────────────────────────────────────────────────────────────────
export function initLadder(root) {
  const $ = (id) => root.querySelector("#" + id);
  const tIn = $("ladder-t"), sIn = $("ladder-s");
  const state = { s: +sIn.value, t: +tIn.value * Math.PI };
  const draw = () => {
    const D = dial(state.s, state.t);
    $("ladder-t-out").textContent = fx(state.t / Math.PI, 3);
    $("ladder-s-out").textContent = fx(state.s, 2);
    drawAtoms($("v-ladder-atoms").querySelector("svg"), D.atoms, (a) => `weight ${fx(a.p, 3)}`, null);
    drawBars($("v-ladder-bars").querySelector("svg"), D);
    drawCurve($("v-ladder-curve").querySelector("svg"), state);
    const excess = D.free - D.product;
    const empty = D.atoms.filter((a) => a.empty).length;
    $("ladder-cap").innerHTML = `<b>Fig. 1</b>  Above: the atoms of a preparation of two copies of <i>ρ<sub>s</sub></i>, each a pure two-rung ladder drawn with the probability (weight) of its draw; a curve joins the rungs when the atom entangles them. ${empty ? "Here one column has weight 0: it is no atom, and it enters no average. " : ""}Below: the averages over the draw. The on-site part exceeds the least price by ${fx(excess, 4)}; the correlation recovers ${fx(D.corr, 4)} of it, never more, so the price ${fx(D.cost, 4)} stays at or above the least price ${fx(D.product, 4)} (accent).`;
    $("ladder-curve-cap").innerHTML = `<b>Fig. 2</b>  The same three averages for every dial angle, at <i>s</i> = ${fx(state.s, 2)}; the ring is the angle chosen above. At <i>t</i> = 0 the preparation is the product of two optimal one-copy preparations.`;
  };
  tIn.addEventListener("input", () => { state.t = +tIn.value * Math.PI; draw(); });
  sIn.addEventListener("input", () => { state.s = +sIn.value; draw(); });
  return draw;
}

function drawAtoms(svg, atoms, top, labels) {
  const W = widthOf(svg), narrow = W < 460;
  const cols = narrow ? 2 : 4, rows = Math.ceil(atoms.length / cols);
  const cw = W / cols, rh = labels ? 172 : 150;
  clear(size(svg, W, rows * rh));
  atoms.forEach((a, i) => {
    const g = el("g", {}, svg);
    const cx = (i % cols) * cw, cy = Math.floor(i / cols) * rh;
    const lw = Math.min(96, cw - 44), lx = cx + (cw - lw) / 2, ly = cy + 30, lh = 46;
    el("text", { x: cx + cw / 2, y: cy + 16, "text-anchor": "middle", class: "ink", text: top(a, i) }, g);
    if (a.empty) {
      el("rect", { x: lx, y: ly, width: lw, height: lh, class: "rule dashed" }, g);
      el("text", { x: cx + cw / 2, y: ly + lh / 2 + 4, "text-anchor": "middle", class: "small", text: "no atom" }, g);
      return;
    }
    const xs = drawLadder(g, lx, ly, lw, lh, 2);
    if (a.entangled) {
      const mid = ly + lh / 2;
      el("path", { d: `M${xs[0]} ${mid}C${xs[0] + 12} ${mid - 22},${xs[1] - 12} ${mid - 22},${xs[1]} ${mid}`, class: "c3" }, g);
    }
    if (labels) el("text", { x: cx + cw / 2, y: ly + lh + 18, "text-anchor": "middle", class: "serif ink", text: labels(a, i) }, g);
    const yy = ly + lh + (labels ? 38 : 22);
    el("text", { x: cx + cw / 2, y: yy, "text-anchor": "middle", class: "t1 small", text: `on-site ${fx(a.S1 + a.S2, 3)}` }, g);
    el("text", { x: cx + cw / 2, y: yy + 16, "text-anchor": "middle", class: "t3 small", text: `correlation ${fx(a.T, 3)}` }, g);
    el("text", { x: cx + cw / 2, y: yy + 32, "text-anchor": "middle", class: "ink small", text: `price ${fx(a.cost, 3)}` }, g);
  });
}

function drawBars(svg, D) {
  const W = widthOf(svg), narrow = W < 460;
  const lab = narrow ? 92 : 128, x0 = lab + 8, x1 = W - 52, H = 150; // room right of 2 bits for a value
  clear(size(svg, W, H));
  const X = linear(0, 2, x0, x1);
  const rows = [
    { y: 26, name: "on-site", cls: "f1", a: 0, b: D.free, v: D.free },
    { y: 62, name: "correlation", cls: "f3", a: D.free - D.corr, b: D.free, v: D.corr },
    { y: 98, name: "price", cls: "fink", a: 0, b: D.cost, v: D.cost },
  ];
  // bars, then the least-price line, then the labels (whose paper outline keeps them legible over the line)
  for (const r of rows) el("rect", { x: X(r.a), y: r.y - 9, width: Math.max(1, X(r.b) - X(r.a)), height: 18, class: r.cls }, svg);
  el("path", { d: `M${X(D.product)} 12V114`, class: "accline" }, svg);
  for (const r of rows) {
    el("text", { x: lab, y: r.y + 5, "text-anchor": "end", class: "ink", text: r.name }, svg);
    const tx = r.cls === "f3" ? X(r.a) - 6 : X(r.b) + 6;
    el("text", { x: tx, y: r.y + 5, "text-anchor": r.cls === "f3" ? "end" : "start", class: "serif small ink", text: fx(r.v, 3) }, svg);
  }
  const near = X(D.product) > x1 - 70; // near 2 bits the label is set to the left of the line, so it is not cut
  rich(svg, near ? X(D.product) - 4 : X(D.product), 132, ["least price 2", { t: "E", it: true }, { t: "F", sub: true }, ` = ${fx(D.product, 3)}`], { "text-anchor": near ? "end" : "middle", class: "acc small" });
  el("path", { d: `M${x0} 140H${x1}`, class: "axis" }, svg);
  for (const v of [0, 0.5, 1, 1.5, 2]) {
    el("path", { d: `M${X(v)} 140v4`, class: "axis" }, svg);
    el("text", { x: X(v), y: H + 0, "text-anchor": "middle", class: "small", text: v === 2 ? "2 bits" : String(v) }, svg);
  }
  svg.setAttribute("viewBox", `0 0 ${W} ${H + 6}`);
}

function drawCurve(svg, state) {
  const W = widthOf(svg), H = 190, x0 = 40, x1 = W - (W < 460 ? 64 : 96), y0 = 14, y1 = H - 30;
  clear(size(svg, W, H));
  const K = 60;
  const pts = Array.from({ length: K + 1 }, (_, i) => dial(state.s, (i / K) * Math.PI / 4));
  const X = linear(0, 0.25, x0, x1), Y = linear(0, 2, y1, y0);
  el("path", { d: `M${x0} ${y1}H${x1}M${x0} ${y1}V${y0}`, class: "axis" }, svg);
  for (const v of [0, 1, 2]) el("text", { x: x0 - 6, y: Y(v) + 4, "text-anchor": "end", class: "small", text: String(v) }, svg);
  for (const v of [0, 0.125, 0.25]) el("text", { x: X(v), y: y1 + 16, "text-anchor": "middle", class: "small", text: v === 0 ? "0" : `${v}π` }, svg);
  el("text", { x: x1, y: y1 + 28, "text-anchor": "end", class: "small", text: "dial angle t" }, svg);
  // end labels, pushed apart where the curves end close together (at s = 1 on-site and price both end at 2)
  const ends = [["free", "t1", "on-site"], ["cost", "ink", "price"], ["corr", "t3", "T"]].map(([k, cls, t]) => ({ y: Y(pts[K][k]) + 4, cls, t }));
  ends.sort((a, b) => a.y - b.y);
  for (let i = 1; i < ends.length; i++) ends[i].y = Math.max(ends[i].y, ends[i - 1].y + 14);
  const line = (k, cls) => el("path", { d: path(pts.map((p, i) => [X(i / K / 4), Y(p[k])])), class: cls }, svg);
  el("path", { d: `M${x0} ${Y(pts[0].product)}H${x1}`, class: "accline dashed" }, svg);
  el("text", { x: x0 + 6, y: Y(pts[0].product) + 16, class: "acc small", text: "least price" }, svg);
  line("free", "c1");
  line("corr", "c3");
  line("cost", "leg");
  for (const e of ends) el("text", { x: x1 + 6, y: e.y, class: `${e.cls} small`, text: e.t }, svg);
  const cur = dial(state.s, state.t);
  for (const k of ["free", "corr", "cost"]) el("circle", { cx: X(state.t / Math.PI), cy: Y(cur[k]), r: 4.5, class: "hollow" }, svg);
}

// ── Demo 2 ─────────────────────────────────────────────────────────────────────────────────────────
export function initSites(root) {
  const $ = (id) => root.querySelector("#" + id);
  let mode = "order";
  const draw = () => {
    const F = fairBit(mode);
    $("sites-order").setAttribute("aria-pressed", String(mode === "order"));
    $("sites-sign").setAttribute("aria-pressed", String(mode === "sign"));
    drawAtoms($("v-sites").querySelector("svg"), F.atoms, (a) => `|${a.label}⟩, weight ${a.p === 0.25 ? "¼" : fx(a.p, 3)}`, (a) => a.sign === 1 ? "swap sign +" : a.sign === -1 ? "swap sign −" : "no swap sign");
    $("sites-read").innerHTML =
      `<div><dt>On-site, mean</dt><dd class="val">${fx(F.free, 3)}</dd></div>` +
      `<div><dt>Correlation, mean</dt><dd class="val">${fx(F.corr, 3)}</dd></div>` +
      `<div><dt>Price per block</dt><dd class="val acc">${fx(F.cost, 3)}</dd></div>`;
    $("sites-cap").innerHTML = mode === "order"
      ? `<b>Fig. 3</b>  Reading the two bits in order: four product atoms, each with probability ¼, all free. Two of them, 01 and 10, are neither symmetric nor antisymmetric under the swap of the copies: they are not states of two identical particles.`
      : `<b>Fig. 3</b>  Reading the swap sign first, then the letters: every atom has a sign, as a state of two identical particles would. This is one refinement that reaches the least price for sign-first readings; others exist. The two unlike-letter atoms each cost one bit and together have weight ½; the average state is the same, the price is ${fx(F.cost, 3)} bit per block.`;
  };
  $("sites-order").addEventListener("click", () => { mode = "order"; draw(); });
  $("sites-sign").addEventListener("click", () => { mode = "sign"; draw(); });
  return draw;
}
