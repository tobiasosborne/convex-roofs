// view-two.mjs: drawing and interaction for demo 8 (two large numbers). No mathematics: every number
// comes from bosons.mjs or data.mjs.
import { el, rich, clear, size, path, linear, widthOf } from "./svg.mjs";
import { fx, frac } from "./fmt.mjs";
import { pureLevel, sourceRate, costAtHalf, bellRate, lambdaStar } from "./bosons.mjs";
import { DATA } from "./data.mjs";

const NMAX = 40, LMAX = 80;

export function initTwo(root) {
  const $ = (id) => root.querySelector("#" + id);
  const st = { n: 12, l: 18, S: +$("two-S").value, lam: +$("src-l").value };
  const fig = $("v-two"), svg = fig.querySelector("svg");
  let inv = null;
  const lstar = lambdaStar();
  const draw = () => {
    inv = drawPlane(svg, st);
    const P = pureLevel(st.S, st.n, st.l);
    $("two-S-out").textContent = fx(st.S, 2);
    $("two-read").innerHTML =
      `<div><dt>Sites <i>n</i></dt><dd class="val">${st.n}</dd></div>` +
      `<div><dt>Bosons <i>N</i></dt><dd class="val">2<sup>${st.l}</sup></dd></div>` +
      `<div><dt><i>γ</i> = log₂<i>N</i>/<i>n</i></dt><dd class="val">${fx(P.gamma, 2)}</dd></div>` +
      `<div><dt>Yield per site, at most</dt><dd class="val">${fx(P.upper, 3)}</dd></div>` +
      `<div><dt>Limit min(<i>S</i>, <i>γ</i>/2)</dt><dd class="val acc">${fx(P.limit, 3)}</dd></div>`;
    $("two-cap").innerHTML = `<b>Fig. 11</b>  A pure rung of entanglement <i>S</i> = ${fx(st.S, 2)}, <i>n</i> sites, <i>N</i> bosons. Shading: the limiting yield per site min(<i>S</i>, <i>γ</i>/2) along rays of fixed <i>γ</i> (darker is more). Above the dashed line log₂<i>N</i> = 2<i>Sn</i> the bosons recover the full entanglement; below it they recover only <i>γ</i>/2. Going up first (bosons, then sites) gives <i>S</i>; going right first (sites, then bosons) gives 0. At the ring the proved upper bound per site is ${fx(P.upper, 3)}${P.lowerBell !== null ? `, and for a Bell rung the proved lower bound is ${fx(P.lowerBell, 3)}` : ""}. Drag the ring or use the arrow keys.`;
    drawSources($("v-src").querySelector("svg"), st.lam, lstar);
    $("src-l-out").textContent = fx(st.lam, 3);
    const r = sourceRate(st.lam);
    $("src-cap").innerHTML = `<b>Fig. 12</b>  Distillation from blocks of two bosons, one use each, of the house state at <i>s</i> = ½ (sh-rates-2, Statement 6(ix)). A source is a preparation of the one-boson state; mixing the Bell-product source (weight <i>λ</i>) with the two-ray chord source changes the rate but not the state. At <i>λ</i> = ${fx(st.lam, 3)} the rate is ${fx(r, 4)} per use per boson; the cost <i>E</i><sub>C</sub> = ${fx(costAtHalf(), 4)} (accent) is reached exactly at <i>λ</i>* = ${fx(lstar, 6)}, and the Bell-product source alone gives ${fx(bellRate(2), 4)}, above it.`;
  };
  const fromEvent = (e) => {
    const r = svg.getBoundingClientRect(), vb = svg.viewBox.baseVal;
    return inv(((e.clientX - r.left) / r.width) * vb.width, ((e.clientY - r.top) / r.height) * vb.height);
  };
  let drag = false;
  const move = (e) => { const p = fromEvent(e); st.n = p.n; st.l = p.l; draw(); };
  svg.addEventListener("pointerdown", (e) => { drag = true; svg.setPointerCapture(e.pointerId); move(e); });
  svg.addEventListener("pointermove", (e) => { if (drag) move(e); });
  svg.addEventListener("pointerup", () => { drag = false; });
  svg.addEventListener("pointercancel", () => { drag = false; });
  fig.addEventListener("keydown", (e) => {
    const k = { ArrowRight: [1, 0], ArrowLeft: [-1, 0], ArrowUp: [0, 1], ArrowDown: [0, -1] }[e.key];
    if (!k) return;
    e.preventDefault();
    const f = e.shiftKey ? 5 : 1;
    st.n = Math.max(1, Math.min(NMAX, st.n + k[0] * f));
    st.l = Math.max(0, Math.min(LMAX, st.l + k[1] * f));
    draw();
  });
  $("two-S").addEventListener("input", () => { st.S = +$("two-S").value; draw(); });
  $("src-l").addEventListener("input", () => { st.lam = +$("src-l").value; draw(); });
  $("two-bell").textContent = fx(bellRate(2), 3);
  $("two-ec").textContent = fx(costAtHalf(), 4);
  const b = DATA.bosons.rows.find((r) => r.N === 3);
  $("two-bosons").innerHTML = ` Exact example: two Bell sites with <i>N</i> = 3 bosons at each site; the joint yield is ${frac(b.joint[0])} bit per row and the sum of the two site yields ${frac(b.sum[0])} (<span class="nd">${DATA.bosons.source}</span>): one measurement of the whole row recovers less than one at each site.`;
  return draw;
}

function drawPlane(svg, st) {
  const W = widthOf(svg), H = Math.round(Math.min(350, W * 0.64)), x0 = 46, x1 = W - 16, y0 = 26, y1 = H - 40;
  clear(size(svg, W, H));
  const X = linear(0, NMAX, x0, x1), Y = linear(0, LMAX, y1, y0);
  const cols = 40, rows = 40;
  for (let i = 0; i < cols; i++) for (let j = 0; j < rows; j++) {
    const n = ((i + 0.5) / cols) * NMAX, l = ((j + 0.5) / rows) * LMAX;
    const v = Math.min(st.S, l / n / 2) / Math.max(st.S, 1e-9);
    const o = 0.5 * v;
    if (o < 0.01) continue;
    el("rect", { x: X((i / cols) * NMAX), y: Y(((j + 1) / rows) * LMAX), width: (x1 - x0) / cols + 0.4, height: (y1 - y0) / rows + 0.4, class: "f1", "fill-opacity": o.toFixed(3) }, svg);
  }
  el("path", { d: `M${x0} ${y0}V${y1}H${x1}`, class: "axis" }, svg);
  for (const v of [1, 10, 20, 30, 40]) { el("path", { d: `M${X(v)} ${y1}v4`, class: "axis" }, svg); el("text", { x: X(v), y: y1 + 17, "text-anchor": "middle", class: "small", text: String(v) }, svg); }
  for (const v of [0, 20, 40, 60, 80]) { el("path", { d: `M${x0 - 4} ${Y(v)}H${x0}`, class: "axis" }, svg); el("text", { x: x0 - 7, y: Y(v) + 4, "text-anchor": "end", class: "small", text: String(v) }, svg); }
  el("text", { x: x1, y: y1 + 32, "text-anchor": "end", class: "small", text: "sites n" }, svg);
  rich(svg, x0 - 40, 12, ["log", { t: "2", sub: true }, " ", { t: "N", it: true }, ", bosons"], { class: "small" });
  // the crossover line log2 N = 2 S n
  const nEnd = Math.min(NMAX, LMAX / (2 * st.S));
  el("path", { d: `M${X(0)} ${Y(0)}L${X(nEnd)} ${Y(2 * st.S * nEnd)}`, class: "leg dashed" }, svg);
  el("text", { x: X(nEnd) - 6, y: Y(2 * st.S * nEnd) + (nEnd < NMAX ? 16 : -8), "text-anchor": "end", class: "ink small", text: "log₂N = 2Sn" }, svg);
  el("text", { x: X(NMAX) - 4, y: Y(4) - 4, "text-anchor": "end", class: "ink small", text: "sites first → 0" }, svg);
  el("text", { x: X(0.6), y: Y(LMAX) + 18, class: "ink small", text: "bosons first → S" }, svg);
  const cx = X(st.n), cy = Y(st.l);
  el("circle", { cx, cy, r: 9, class: "hollow handle" }, svg);
  el("circle", { cx, cy, r: 2, class: "dot" }, svg);
  return (x, y) => ({ n: Math.max(1, Math.min(NMAX, Math.round(X.invert(x)))), l: Math.max(0, Math.min(LMAX, Math.round(Y.invert(y)))) });
}

function drawSources(svg, lam, lstar) {
  const W = widthOf(svg), H = 190, x0 = 50, x1 = W - 20, y0 = 14, y1 = H - 40;
  clear(size(svg, W, H));
  const X = linear(0, 1, x0, x1), Y = linear(0.25, 0.65, y1, y0);
  el("path", { d: `M${x0} ${y0}V${y1}H${x1}`, class: "axis" }, svg);
  for (const v of [0.3, 0.4, 0.5, 0.6]) { el("path", { d: `M${x0 - 4} ${Y(v)}H${x0}`, class: "axis" }, svg); el("text", { x: x0 - 7, y: Y(v) + 4, "text-anchor": "end", class: "small", text: fx(v, 1) }, svg); }
  for (const v of [0, 0.5, 1]) el("text", { x: X(v), y: y1 + 17, "text-anchor": "middle", class: "small", text: fx(v, 1) }, svg);
  el("text", { x: x1, y: y1 + 32, "text-anchor": "end", class: "small", text: "weight λ of the Bell-product source" }, svg);
  const ec = costAtHalf();
  el("path", { d: `M${x0} ${Y(ec)}H${x1}`, class: "accline" }, svg);
  rich(svg, x0 + 6, Y(ec) - 6, ["cost ", { t: "E", it: true }, { t: "C", sub: true }], { class: "acc small" });
  const pts = Array.from({ length: 101 }, (_, i) => [X(i / 100), Y(sourceRate(i / 100))]);
  el("path", { d: path(pts), class: "leg" }, svg);
  el("text", { x: X(0) + 6, y: Y(sourceRate(0)) + 16, class: "ink small", text: "chord source" }, svg);
  el("text", { x: X(1) - 6, y: Y(sourceRate(1)) + 18, "text-anchor": "end", class: "ink small", text: "Bell-product source" }, svg);
  el("circle", { cx: X(lstar), cy: Y(ec), r: 4.5, class: "accfill" }, svg);
  el("path", { d: `M${X(lstar)} ${Y(ec)}V${y1}`, class: "rule" }, svg);
  el("circle", { cx: X(lam), cy: Y(sourceRate(lam)), r: 6, class: "hollow" }, svg);
}
