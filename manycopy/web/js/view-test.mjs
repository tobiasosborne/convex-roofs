// view-test.mjs: drawing and interaction for demo 5 (the one-rung test). No mathematics: every number
// comes from plane.mjs or from data.mjs.
import { el, rich, clear, size, path, linear, widthOf } from "./svg.mjs";
import { fx, sig } from "./fmt.mjs";
import { gap, planeBound, CONTACTS, onCurve, gapOnCurve, toSimplex, planePrice } from "./plane.mjs";
import { shannon } from "./num.mjs";
import { DATA } from "./data.mjs";

export function initTest(root) {
  const $ = (id) => root.querySelector("#" + id);
  let mu = [0.55, 0.3, 0.15];
  const fig = $("v-tri"), svg = fig.querySelector("svg");
  let geom = null;
  const set = (m) => { mu = toSimplex(m); draw(); };
  const draw = () => {
    geom = drawTriangle(svg, mu);
    drawLine($("v-tri-line").querySelector("svg"), mu);
    const g = gap(mu);
    $("tri-read").innerHTML =
      `<div><dt>Schmidt triple <i>μ</i></dt><dd class="val small">(${mu.map((x) => fx(x, 3)).join(", ")})</dd></div>` +
      `<div><dt>Cost <i>H</i>(<i>μ</i>)</dt><dd class="val">${fx(shannon(mu), 4)}</dd></div>` +
      `<div><dt>Plane, at most</dt><dd class="val">${fx(planeBound(mu), 4)}</dd></div>` +
      `<div><dt>Gap</dt><dd class="val ${g < 5e-4 ? "acc" : ""}">${g < 1e-9 ? "0" : sig(g, 3)}</dd></div>`;
    $("tri-cap").innerHTML = `<b>Fig. 6</b>  Each point of the triangle is a pure qutrit pair, up to local rotations: its squared Schmidt coefficients. Shading shows the gap between the cost and the plane (lighter is a larger gap). The gap is never negative and vanishes only at the four accent points, where the optimal one-copy preparations live; averaging the plane over <i>ρ</i> gives the one-copy price ${fx(planePrice(), 4)} = log₂3 − 1/3. Below: the gap along the curve (<i>t</i>², 1, 1)/(<i>t</i>² + 2) of the proof, through the centre and one contact; between them it rises to only ${sig(gapOnCurve(Math.SQRT2), 2)}.`;
  };
  const fromEvent = (e) => {
    const r = svg.getBoundingClientRect();
    const vb = svg.viewBox.baseVal;
    const x = ((e.clientX - r.left) / r.width) * vb.width, y = ((e.clientY - r.top) / r.height) * vb.height;
    return geom.toMu(x, y);
  };
  let dragging = false;
  svg.addEventListener("pointerdown", (e) => {
    const m = fromEvent(e);
    if (!m) return;
    dragging = true;
    svg.setPointerCapture(e.pointerId);
    set(m);
  });
  svg.addEventListener("pointermove", (e) => { if (dragging) set(fromEvent(e) ?? mu); });
  svg.addEventListener("pointerup", () => { dragging = false; });
  svg.addEventListener("pointercancel", () => { dragging = false; });
  fig.addEventListener("keydown", (e) => {
    const d = e.shiftKey ? 0.05 : 0.01;
    const moves = { ArrowRight: [d, -d / 2, -d / 2], ArrowLeft: [-d, d / 2, d / 2], ArrowUp: [-d / 2, -d / 2, d], ArrowDown: [d / 2, d / 2, -d] };
    const mv = moves[e.key];
    if (!mv) return;
    e.preventDefault();
    set(mu.map((x, i) => x + mv[i]));
  });
  $("tri-centre").addEventListener("click", () => set(CONTACTS[0]));
  $("tri-contact").addEventListener("click", () => set(CONTACTS[1]));
  $("tri-corner").addEventListener("click", () => set([1, 0, 0]));
  const q = DATA.qutritSearch;
  $("tri-search").innerHTML = `A search over all two-copy preparations of this state (${q.runs} runs, every complex amplitude and weight free; <span class="nd">${q.source}</span>) found nothing cheaper than the mean-field price: best ${fx(q.best_all, 10)} against ${fx(q.mean_field, 10)} bits per block. Finding nothing proves nothing about the true minimum. `;
  return draw;
}

// the triangle with vertices (1,0,0) at the bottom left, (0,1,0) at the bottom right, (0,0,1) at the top
function drawTriangle(svg, mu) {
  const W = widthOf(svg), side = Math.min(W - 40, 430), hgt = side * Math.sqrt(3) / 2;
  const H = hgt + 64;
  clear(size(svg, W, H));
  const ox = (W - side) / 2, oy = H - 34;
  const V = [[ox, oy], [ox + side, oy], [ox + side / 2, oy - hgt]];
  const pt = (m) => [m[0] * V[0][0] + m[1] * V[1][0] + m[2] * V[2][0], m[0] * V[0][1] + m[1] * V[1][1] + m[2] * V[2][1]];
  // shading: small triangles of a barycentric grid, opacity falling with the gap (square-root scale)
  const K = 36;
  const tri = (a, b, c) => {
    const cm = [0, 1, 2].map((i) => (a[i] + b[i] + c[i]) / 3);
    const g = Math.max(0, gap(cm));
    const o = 0.5 * Math.max(0, 1 - Math.sqrt(g / 0.12));
    if (o < 0.01) return;
    const P = [a, b, c].map(pt);
    el("path", { d: path(P) + "Z", class: "fink", "fill-opacity": o.toFixed(3) }, svg);
  };
  for (let i = 0; i < K; i++) for (let j = 0; i + j < K; j++) {
    const m = (a, b) => [a / K, b / K, (K - a - b) / K];
    tri(m(i, j), m(i + 1, j), m(i, j + 1));
    if (i + j + 2 <= K) tri(m(i + 1, j), m(i + 1, j + 1), m(i, j + 1));
  }
  el("path", { d: path(V) + "Z", class: "leg" }, svg);
  // the curve of the proof, through the centre and the first contact
  const cur = [];
  for (let k = 0; k <= 80; k++) { const t = Math.tan((k / 80) * Math.PI / 2 * 0.999); cur.push(pt(onCurve(t))); }
  el("path", { d: path(cur), class: "axis dashed" }, svg);
  const lab = [["(1, 0, 0)", V[0], "start", 0, 18], ["(0, 1, 0)", V[1], "end", 0, 18], ["(0, 0, 1)", V[2], "middle", 0, -10]];
  for (const [t, v, a, dx, dy] of lab) el("text", { x: v[0] + dx, y: v[1] + dy, "text-anchor": a, class: "small", text: t }, svg);
  el("text", { x: V[2][0] + 14, y: V[2][1] + 26, class: "small", text: "products sit at the corners" }, svg);
  for (const c of CONTACTS) { const p = pt(c); el("circle", { cx: p[0], cy: p[1], r: 5, class: "accfill" }, svg); }
  const p = pt(mu);
  el("circle", { cx: p[0], cy: p[1], r: 9, class: "hollow handle" }, svg);
  el("circle", { cx: p[0], cy: p[1], r: 2, class: "dot" }, svg);
  const toMu = (x, y) => {
    // invert the barycentric map
    const [x0, y0] = V[2], ax = V[0][0] - x0, ay = V[0][1] - y0, bx = V[1][0] - x0, by = V[1][1] - y0;
    const det = ax * by - ay * bx, dx = x - x0, dy = y - y0;
    const a = (dx * by - dy * bx) / det, b = (ax * dy - ay * dx) / det;
    return toSimplex([a, b, 1 - a - b]);
  };
  return { toMu };
}

function drawLine(svg, mu) {
  const W = widthOf(svg), H = 170, x0 = 66, x1 = W - 18, y0 = 14, y1 = H - 40;
  clear(size(svg, W, H));
  // along the curve, plotted against mu_1 = t^2/(t^2+2) from 0 (the edge) to 1 (the corner);
  // the vertical scale is the cube root of the gap, so the small hump between the contacts shows
  const X = linear(0, 1, x0, x1);
  const gtop = gap([1, 0, 0]);
  const f = (g) => Math.cbrt(Math.max(0, g));
  const Y = linear(0, f(gtop), y1, y0);
  const pts = [];
  for (let k = 0; k <= 400; k++) {
    const u = k / 400;
    const t = u >= 1 ? 1e6 : Math.sqrt((2 * u) / (1 - u));
    pts.push([X(u), Y(f(gapOnCurve(t)))]);
  }
  el("path", { d: `M${x0} ${y0}V${y1}H${x1}`, class: "axis" }, svg);
  el("path", { d: path(pts), class: "leg" }, svg);
  for (const g of [0, 0.001, 0.1, gtop]) {
    el("path", { d: `M${x0 - 4} ${Y(f(g))}H${x0}`, class: "axis" }, svg);
    el("text", { x: x0 - 7, y: Y(f(g)) + 4, "text-anchor": "end", class: "small", text: g === 0 ? "0" : fx(g, g < 0.01 ? 3 : 2) }, svg);
  }
  for (const [u, t] of [[0, "(0, ½, ½)"], [1 / 3, "centre"], [2 / 3, "(⅔, ⅙, ⅙)"], [1, "(1, 0, 0)"]]) {
    el("text", { x: X(u), y: y1 + 17, "text-anchor": u === 0 ? "start" : u === 1 ? "end" : "middle", class: "small", text: t }, svg);
  }
  for (const u of [1 / 3, 2 / 3]) el("circle", { cx: X(u), cy: Y(0), r: 4.5, class: "accfill" }, svg);
  rich(svg, x1, y1 + 32, ["gap (cube-root scale) against ", { t: "μ", it: true }, { t: "1", sub: true }], { "text-anchor": "end", class: "small" });
  if (Math.abs(mu[1] - mu[2]) < 0.004) {
    el("circle", { cx: X(mu[0]), cy: Y(f(gap(mu))), r: 6, class: "hollow" }, svg);
  }
}
