// view-test.mjs: drawing and interaction for demo 5 (the one-rung test). No mathematics: every number
// comes from plane.mjs or from data.mjs.
import { el, rich, clear, size, path, linear, widthOf, grip } from "./svg.mjs";
import { fx, sig, slackText } from "./fmt.mjs";
import { gap, planeBound, CONTACTS, onCurve, gapOnCurve, toSimplex, planePrice, direction, tilted, twoRungStats, tiltCurve } from "./plane.mjs";
import { shannon } from "./num.mjs";
import { DATA } from "./data.mjs";

export function initTest(root) {
  const $ = (id) => root.querySelector("#" + id);
  let mu = [0.55, 0.3, 0.15], exact = false; // exact: mu is a contact set by a button, so its slack is 0 analytically
  const fig = $("v-tri"), svg = fig.querySelector("svg");
  let geom = null;
  const set = (m, isContact = false) => { mu = isContact ? m.slice() : toSimplex(m); exact = isContact; draw(); };
  const draw = () => {
    geom = drawTriangle(svg, mu);
    drawLine($("v-tri-line").querySelector("svg"), mu);
    const g = gap(mu);
    $("tri-read").innerHTML =
      `<div><dt>Schmidt triple <i>μ</i></dt><dd class="val small">(${mu.map((x) => fx(x, 3)).join(", ")})</dd></div>` +
      `<div><dt>Cost <i>H</i>(<i>μ</i>)</dt><dd class="val">${fx(shannon(mu), 4)}</dd></div>` +
      `<div><dt>Plane, aligned (its largest value)</dt><dd class="val">${fx(planeBound(mu), 4)}</dd></div>` +
      `<div><dt>Least slack</dt><dd class="val ${g < 5e-4 ? "acc" : ""}">${slackText(g, exact)}</dd></div>`;
    $("tri-cap").innerHTML = `<b>Fig. 6</b>  Each point of the triangle is a Schmidt triple: all pure qutrit pairs with these squared Schmidt coefficients, in every orientation. The shading is the least slack over those orientations, cost minus plane at the aligned one: the denser the shade, the smaller the least slack (key at the corner). It is never negative and vanishes only at the four accent points: the centre and the three permutations of (2/3, 1/6, 1/6). The optimal one-copy preparation uses the last type only; averaging the plane over <i>ρ</i> gives the one-copy price log₂3 − 1/3 ≈ ${fx(planePrice(), 4)}. Below: the least slack along the curve (<i>t</i>², 1, 1)/(<i>t</i>² + 2) of the proof, through the centre and one contact; between them it rises to only ${sig(gapOnCurve(Math.SQRT2), 2)}.`;
  };
  const fromEvent = (e) => {
    const r = svg.getBoundingClientRect();
    const vb = svg.viewBox.baseVal;
    const x = ((e.clientX - r.left) / r.width) * vb.width, y = ((e.clientY - r.top) / r.height) * vb.height;
    return geom.toMu(x, y);
  };
  let dragging = false;
  // on the figure, so that a drag starting on the HTML grip over the handle counts too
  fig.addEventListener("pointerdown", (e) => {
    const m = fromEvent(e);
    if (!m) return;
    dragging = true;
    fig.setPointerCapture(e.pointerId);
    set(m);
  });
  fig.addEventListener("pointermove", (e) => { if (dragging) set(fromEvent(e) ?? mu); });
  fig.addEventListener("pointerup", () => { dragging = false; });
  fig.addEventListener("pointercancel", () => { dragging = false; });
  fig.addEventListener("keydown", (e) => {
    const d = e.shiftKey ? 0.05 : 0.01;
    // (1, 0, 0) is the bottom-left corner and (0, 1, 0) the bottom-right: Right moves weight from μ₁ to μ₂
    const moves = { ArrowRight: [-d, d, 0], ArrowLeft: [d, -d, 0], ArrowUp: [-d / 2, -d / 2, d], ArrowDown: [d / 2, d / 2, -d] };
    const mv = moves[e.key];
    if (!mv) return;
    e.preventDefault();
    set(mu.map((x, i) => x + mv[i]));
  });
  $("tri-centre").addEventListener("click", () => set(CONTACTS[0], true));
  $("tri-contact").addEventListener("click", () => set(CONTACTS[1], true));
  $("tri-corner").addEventListener("click", () => set([1, 0, 0]));
  const drawTwo = initTwoRung(root);
  const q = DATA.qutritSearch;
  $("tri-search").innerHTML = `A search over all two-copy preparations of this state (${q.runs} runs, every complex amplitude and weight free; <span class="nd">${q.source}</span>) found nothing cheaper than the mean-field price: best ${fx(q.best_all, 10)} against ${fx(q.mean_field, 10)} bits per block. Finding nothing proves nothing about the true minimum. `;
  // the section redraw (also on resize) covers both figures
  return () => { draw(); drawTwo(); };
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
  // the key of the shading: three swatches with the least slack they stand for
  const kx = ox, ky = V[2][1] + 4;
  el("text", { x: kx, y: ky, class: "small", text: "least slack" }, svg);
  [0, 0.01, 0.05].forEach((g, i) => {
    const o = 0.5 * Math.max(0, 1 - Math.sqrt(g / 0.12));
    el("rect", { x: kx, y: ky + 8 + i * 20, width: 14, height: 14, class: "fink", "fill-opacity": o.toFixed(3) }, svg);
    el("rect", { x: kx, y: ky + 8 + i * 20, width: 14, height: 14, class: "rule" }, svg);
    el("text", { x: kx + 20, y: ky + 19 + i * 20, class: "small", text: g === 0 ? "0" : fx(g, 2) }, svg);
  });
  el("text", { x: kx + 20, y: ky + 79, class: "small", text: "≥ 0.12: paper" }, svg);
  for (const c of CONTACTS) { const p = pt(c); el("circle", { cx: p[0], cy: p[1], r: 5, class: "accfill" }, svg); }
  const p = pt(mu);
  el("circle", { cx: p[0], cy: p[1], r: 9, class: "hollow handle" }, svg);
  grip(svg, p[0], p[1]);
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
  rich(svg, x1, y1 + 32, ["least slack (cube-root scale) against ", { t: "μ", it: true }, { t: "1", sub: true }], { "text-anchor": "end", class: "small" });
  if (Math.abs(mu[1] - mu[2]) < 0.004) {
    el("circle", { cx: X(mu[0]), cy: Y(f(gap(mu))), r: 6, class: "hollow" }, svg);
  }
}

// ── the two-rung test: tilt c⊗c towards a direction and compare the entropy with the summed plane ─────
const DIRS = {
  one: { name: "Tilt one rung", y: "<i>u</i> ⊗ <i>c</i>", note: "Only the first rung moves, so every ladder of this family is a product, and its slack is the one-rung slack of the first rung: never negative, by the triangle." },
  entangle: { name: "Entangle the rungs", y: "(<i>u</i> ⊗ <i>v</i> + <i>v</i> ⊗ <i>u</i>)/√2", note: "For <i>θ</i> strictly between 0 and π/2 the two rungs are entangled with each other." },
  random: { name: "A random direction", y: "a random real vector orthogonal to <i>c</i> ⊗ <i>c</i>", note: "" },
};
function initTwoRung(root) {
  const $ = (id) => root.querySelector("#" + id);
  const st = { kind: "entangle", seed: 1, th: +$("tr-t").value * Math.PI };
  let y = direction(st.kind, st.seed), curve = tiltCurve(y);
  const reset = () => { y = direction(st.kind, st.seed); curve = tiltCurve(y); };
  const draw = () => {
    for (const k of Object.keys(DIRS)) $("tr-" + k).setAttribute("aria-pressed", String(st.kind === k));
    $("tr-new").disabled = st.kind !== "random";
    $("tr-t-out").textContent = fx(st.th / Math.PI, 4);
    const now = twoRungStats(tilted(y, st.th));
    drawTilt($("v-two-rung").querySelector("svg"), curve, st.th, now);
    const least = Math.min(...curve.slice(1).map((c) => c.slack));
    $("tr-read").innerHTML =
      `<div><dt>Entropy of Alice’s two sites</dt><dd class="val">${fx(now.cost, 4)}</dd></div>` +
      `<div><dt>Summed plane</dt><dd class="val">${fx(now.plane, 4)}</dd></div>` +
      `<div><dt>Slack</dt><dd class="val ${now.slack < 0 ? "acc" : ""}">${slackText(now.slack, st.th === 0 && "a product of contacts")}</dd></div>`;
    const D = DIRS[st.kind];
    $("tr-cap").innerHTML = `<b>Fig. 6b</b>  Two rungs. The family is <i>x</i>(<i>θ</i>) = cos <i>θ</i> · <i>c</i> ⊗ <i>c</i> + sin <i>θ</i> · <i>y</i>, with <i>c</i> the aligned pair of weights (2/3, 1/6, 1/6), <i>u</i> = (|01⟩ + |10⟩)/√2, <i>v</i> = (|12⟩ + |21⟩)/√2, and here <i>y</i> = ${D.y}${st.kind === "random" ? ` (seed ${st.seed})` : ""}. ${D.note} Above: the entropy of Alice’s two sites (ink) and the plane <i>W</i> summed over both rungs (blue). Below: their difference, the slack, on a cube-root scale. At <i>θ</i> = 0 the product meets the summed plane. Among the ${curve.length - 1} nonzero angles sampled on this family, the smallest computed slack is ${sig(least, 3)}${least >= 0 ? ": no binding found here" : ": candidate negative slack; verify before concluding binding"}. One family is not every ladder: whether <i>b</i><sub>2</sub> = 0 for this state stays open.`;
  };
  for (const k of Object.keys(DIRS)) $("tr-" + k).addEventListener("click", () => { st.kind = k; reset(); draw(); });
  $("tr-new").addEventListener("click", () => { st.kind = "random"; st.seed += 1; reset(); draw(); });
  $("tr-t").addEventListener("input", () => { st.th = +$("tr-t").value * Math.PI; draw(); });
  return draw;
}

function drawTilt(svg, curve, th, now) {
  const W = widthOf(svg), narrow = W < 460;
  const x0 = 46, x1 = W - (narrow ? 14 : 110), H = 330;
  const a0 = 12, a1 = 168, b0 = 196, b1 = 290;
  clear(size(svg, W, H));
  const X = linear(0, Math.PI / 2, x0, x1);
  const Ya = linear(-3, 3.5, a1, a0);
  const f = (v) => Math.sign(v) * Math.cbrt(Math.abs(v));
  const top = Math.max(1, ...curve.map((c) => c.slack));
  const Yb = linear(f(-0.1), f(top), b1, b0);
  // the chosen tilt, under everything else
  el("path", { d: `M${X(th)} ${a0}V${b1}`, class: "rule" }, svg);
  // upper panel: entropy and summed plane, the slack between them tinted
  el("path", { d: `M${x0} ${a0}V${a1}H${x1}`, class: "axis" }, svg);
  for (const v of [-2, 0, 2]) { el("path", { d: `M${x0 - 4} ${Ya(v)}H${x0}`, class: "axis" }, svg); el("text", { x: x0 - 7, y: Ya(v) + 4, "text-anchor": "end", class: "small", text: fx(v, 0) }, svg); }
  el("path", { d: `M${x0} ${Ya(0)}H${x1}`, class: "rule" }, svg);
  const band = curve.map((c) => [X(c.theta), Ya(c.cost)]).concat(curve.slice().reverse().map((c) => [X(c.theta), Ya(c.plane)]));
  el("path", { d: path(band) + "Z", class: "tint" }, svg);
  el("path", { d: path(curve.map((c) => [X(c.theta), Ya(c.cost)])), class: "leg", "stroke-width": 2 }, svg);
  el("path", { d: path(curve.map((c) => [X(c.theta), Ya(c.plane)])), class: "c1" }, svg);
  const last = curve[curve.length - 1];
  if (narrow) {
    el("text", { x: X(0.9), y: Ya(curve[Math.round(curve.length * 0.57)].cost) - 9, class: "ink small", text: "entropy" }, svg);
    el("text", { x: X(0.2), y: Ya(-2.2), class: "t1 small", text: "summed plane" }, svg);
  } else {
    el("text", { x: x1 + 6, y: Ya(last.cost) + 4, class: "ink small", text: "entropy" }, svg);
    el("text", { x: x1 + 6, y: Ya(last.plane) + 4, class: "t1 small", text: "summed plane" }, svg);
  }
  el("text", { x: x0 + 6, y: a0 + 4, class: "small", text: "bits" }, svg);
  // lower panel: the slack on a signed cube-root scale; below zero would be binding
  el("rect", { x: x0, y: Yb(0), width: x1 - x0, height: b1 - Yb(0), class: "acc-tint" }, svg);
  el("path", { d: `M${x0} ${b0}V${b1}`, class: "axis" }, svg);
  el("path", { d: `M${x0} ${Yb(0)}H${x1}`, class: "axis" }, svg);
  for (const v of [0, 0.1, 1]) if (f(v) <= f(top)) { el("path", { d: `M${x0 - 4} ${Yb(f(v))}H${x0}`, class: "axis" }, svg); el("text", { x: x0 - 7, y: Yb(f(v)) + 4, "text-anchor": "end", class: "small", text: v === 0 ? "0" : String(v) }, svg); }
  el("path", { d: path(curve.map((c) => [X(c.theta), Yb(f(c.slack))])), class: "leg" }, svg);
  el("text", { x: x0 + 6, y: b0 - 6, class: "small", text: "slack (cube-root scale)" }, svg);
  el("text", { x: x1 - 4, y: b1 - 4, "text-anchor": "end", class: "acc small", text: "below 0: two copies bind" }, svg);
  for (const [v, t] of [[0, "0"], [Math.PI / 8, "π/8"], [Math.PI / 4, "π/4"], [3 * Math.PI / 8, "3π/8"], [Math.PI / 2, "π/2"]]) {
    el("path", { d: `M${X(v)} ${b1}v4`, class: "axis" }, svg);
    el("text", { x: X(v), y: b1 + 18, "text-anchor": "middle", class: "small", text: t }, svg);
  }
  el("text", { x: x1, y: b1 + 34, "text-anchor": "end", class: "small", text: "tilt θ" }, svg);
  for (const [cy] of [[Ya(now.cost)], [Ya(now.plane)], [Yb(f(now.slack))]]) el("circle", { cx: X(th), cy, r: 4.5, class: "hollow" }, svg);
}
