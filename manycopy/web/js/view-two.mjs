// view-two.mjs: drawing and interaction for demo 8 (two large numbers). No mathematics: every number
// comes from bosons.mjs or data.mjs.
import { el, rich, clear, size, path, linear, logScale, widthOf, grip } from "./svg.mjs";
import { fx, frac, up, down } from "./fmt.mjs";
import { pureLevel, sourceRate, costAtHalf, bellRate, lambdaStar, rayPoints } from "./bosons.mjs";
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
      `<div><dt>Here, yield per site at most</dt><dd class="val">${up(P.upper, 3)}</dd></div>` +
      `<div><dt>Limit on the ray, min(<i>S</i>, <i>γ</i>/2)</dt><dd class="val acc">${fx(P.limit, 3)}</dd></div>`;
    $("two-cap").innerHTML = `<b>Fig. 11</b>  A pure rung of entanglement <i>S</i> = ${fx(st.S, 2)}, <i>n</i> sites, <i>N</i> bosons. Shading: the <i>limit</i> of the yield per site, min(<i>S</i>, <i>γ</i>/2), along the ray of fixed <i>γ</i> through each point (key at the top left). Above the dashed line log₂<i>N</i> = 2<i>Sn</i> the limit is the full entanglement; below it, only <i>γ</i>/2. Going up first (bosons, then sites) gives <i>S</i>; going right first (sites, then bosons) gives 0. At the ring the yield per site has proved upper bound ${up(P.upper, 3)}${P.lowerBell !== null ? `, and for a Bell rung the proved lower bound is ${down(P.lowerBell, 3)}` : ""}. Below, dots give finite upper bounds along the ray through the ring. For a Bell rung, small open rings give lower bounds. The horizontal line gives the limit. Drag the ring or use the arrow keys.`;
    drawRay($("v-two-ray").querySelector("svg"), st);
    drawSources($("v-src").querySelector("svg"), st.lam, lstar);
    $("src-l-out").textContent = fx(st.lam, 3);
    const r = sourceRate(st.lam);
    $("src-cap").innerHTML = `<b>Fig. 12</b>  Distillation from blocks of two bosons, one use each, of the house state at <i>s</i> = ½ (sh-rates-2, Statement 6(ix)). A source is a preparation of the one-boson state: the chord source draws the two chord rays <i>u</i>, <i>v</i> with weight ½ each; the Bell-product source draws Φ<sup>+</sup> with weight ¾ and Φ<sup>−</sup> with weight ¼. Mixing them (weight <i>λ</i> on Bell) changes the rate but not the state. At <i>λ</i> = ${fx(st.lam, 3)} the rate is ${fx(r, 4)} per use per boson; the cost <i>E</i><sub>C</sub> = ${fx(costAtHalf(), 4)} (accent) is reached at <i>λ</i>* ≈ ${fx(lstar, 6)}, and the Bell-product source alone gives ${fx(bellRate(2), 4)}, above it. These are distillation rates, not Schur yields: with two bosons each irreducible representation of the swap has dimension one, so the Schur yield of a two-boson block is 0.`;
  };
  const fromEvent = (e) => {
    const r = svg.getBoundingClientRect(), vb = svg.viewBox.baseVal;
    return inv(((e.clientX - r.left) / r.width) * vb.width, ((e.clientY - r.top) / r.height) * vb.height);
  };
  let drag = false;
  const move = (e) => { const p = fromEvent(e); st.n = p.n; st.l = p.l; draw(); };
  // on the figure, so that a drag starting on the HTML grip over the ring counts too
  fig.addEventListener("pointerdown", (e) => { drag = true; fig.setPointerCapture(e.pointerId); move(e); });
  fig.addEventListener("pointermove", (e) => { if (drag) move(e); });
  fig.addEventListener("pointerup", () => { drag = false; });
  fig.addEventListener("pointercancel", () => { drag = false; });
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
  // the lattice points on the ray through the ring, drawn in the lower figure
  for (const q of rayPoints(st.n, st.l)) if (q.n <= NMAX && q.l <= LMAX) el("circle", { cx: X(q.n), cy: Y(q.l), r: 1.8, class: "dot" }, svg);
  // the key of the shading
  const kx = x0 + 14, ky = y0 + 34; // under "bosons first", where the shading is uniform
  el("rect", { x: kx - 8, y: ky - 4, width: 126, height: 62, class: "fpaper" }, svg);
  rich(svg, kx, ky + 8, ["limit per site"], { class: "small" });
  [[0, "0"], [0.5, "S/2"], [1, "S"]].forEach(([v, t], i) => {
    el("rect", { x: kx + i * 38, y: ky + 16, width: 16, height: 14, class: "f1", "fill-opacity": (0.5 * v).toFixed(3) }, svg);
    el("rect", { x: kx + i * 38, y: ky + 16, width: 16, height: 14, class: "rule" }, svg);
    el("text", { x: kx + i * 38 + 8, y: ky + 46, "text-anchor": "middle", class: "small", text: t }, svg);
  });
  el("circle", { cx, cy, r: 9, class: "hollow handle" }, svg);
  el("circle", { cx, cy, r: 2, class: "dot" }, svg);
  grip(svg, cx, cy);
  return (x, y) => ({ n: Math.max(1, Math.min(NMAX, Math.round(X.invert(x)))), l: Math.max(0, Math.min(LMAX, Math.round(Y.invert(y)))) });
}

function drawSources(svg, lam, lstar) {
  const W = widthOf(svg), H = 190, x0 = 50, x1 = W - 20, y0 = 14, y1 = H - 40;
  clear(size(svg, W, H));
  const X = linear(0, 1, x0, x1), Y = linear(0.15, 0.65, y1, y0);
  el("path", { d: `M${x0} ${y0}V${y1}H${x1}`, class: "axis" }, svg);
  for (const v of [0.2, 0.3, 0.4, 0.5, 0.6]) { el("path", { d: `M${x0 - 4} ${Y(v)}H${x0}`, class: "axis" }, svg); el("text", { x: x0 - 7, y: Y(v) + 4, "text-anchor": "end", class: "small", text: fx(v, 1) }, svg); }
  for (const v of [0, 0.5, 1]) el("text", { x: X(v), y: y1 + 17, "text-anchor": "middle", class: "small", text: fx(v, 1) }, svg);
  el("text", { x: x1, y: y1 + 32, "text-anchor": "end", class: "small", text: "weight λ of the Bell-product source" }, svg);
  const ec = costAtHalf();
  el("path", { d: `M${x0} ${Y(ec)}H${x1}`, class: "accline" }, svg);
  rich(svg, x0 + 6, Y(ec) - 6, ["cost ", { t: "E", it: true }, { t: "C", sub: true }], { class: "acc small" });
  const pts = Array.from({ length: 101 }, (_, i) => [X(i / 100), Y(sourceRate(i / 100))]);
  el("path", { d: path(pts), class: "leg" }, svg);
  el("text", { x: X(0) + 6, y: Y(sourceRate(0)) + 24, class: "ink small", text: "chord: u, v (½ each)" }, svg);
  el("text", { x: X(1) - 14, y: Y(sourceRate(1)) - 2, "text-anchor": "end", class: "ink small", text: "Bell: Φ⁺ (¾), Φ⁻ (¼)" }, svg);
  el("circle", { cx: X(lstar), cy: Y(ec), r: 4.5, class: "accfill" }, svg);
  el("path", { d: `M${X(lstar)} ${Y(ec)}V${y1}`, class: "rule" }, svg);
  el("circle", { cx: X(lam), cy: Y(sourceRate(lam)), r: 6, class: "hollow" }, svg);
}

function drawRay(svg, st) {
  const W = widthOf(svg), H = 180, x0 = 46, x1 = W - 16, y0 = 18, y1 = H - 40;
  clear(size(svg, W, H));
  const pts = rayPoints(st.n, st.l).map((q) => ({ ...q, ...pureLevel(st.S, q.n, q.l) }));
  const nTop = Math.max(10, pts[pts.length - 1].n);
  const X = logScale(1, nTop, x0, x1), Y = linear(0, 1.05, y1, y0);
  el("path", { d: `M${x0} ${y0}V${y1}H${x1}`, class: "axis" }, svg);
  for (const v of [0, 0.5, 1]) { el("path", { d: `M${x0 - 4} ${Y(v)}H${x0}`, class: "axis" }, svg); el("text", { x: x0 - 7, y: Y(v) + 4, "text-anchor": "end", class: "small", text: fx(v, 1) }, svg); }
  for (const v of [1, 10, 100, 400]) if (v <= nTop) { el("path", { d: `M${X(v)} ${y1}v4`, class: "axis" }, svg); el("text", { x: X(v), y: y1 + 17, "text-anchor": "middle", class: "small", text: String(v) }, svg); }
  el("text", { x: x1, y: y1 + 32, "text-anchor": "end", class: "small", text: "sites n along the ray (log scale)" }, svg);
  el("text", { x: x0 + 6, y: y0 - 4, class: "small", text: "yield per site" }, svg);
  const lim = pts[0].limit;
  el("path", { d: `M${x0} ${Y(lim)}H${x1}`, class: "accline" }, svg);
  el("text", { x: x1 - 4, y: Y(lim) - 7, "text-anchor": "end", class: "acc small", text: `limit ${fx(lim, 3)}` }, svg);
  for (const q of pts) el("circle", { cx: X(q.n), cy: Y(q.upper), r: 2.4, class: "dot" }, svg);
  if (st.S === 1) for (const q of pts) el("circle", { cx: X(q.n), cy: Y(q.lowerBell), r: 2.6, class: "hollow" }, svg);
  el("text", { x: x1 - 4, y: y1 - 8, "text-anchor": "end", class: "ink small", text: st.S === 1 ? "upper bounds (dots), Bell lower bounds (rings)" : "upper bounds (dots)" }, svg);
  el("circle", { cx: X(st.n), cy: Y(pureLevel(st.S, st.n, st.l).upper), r: 6, class: "hollow" }, svg);
}
