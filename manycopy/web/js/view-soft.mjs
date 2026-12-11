// view-soft.mjs: drawing and interaction for demo 7 (soft or stiff). No mathematics: every number comes
// from fluct.mjs or data.mjs.
import { el, rich, clear, size, path, linear, widthOf } from "./svg.mjs";
import { fx, sig, unitTicks } from "./fmt.mjs";
import { pStar, fieldEnd, slackAtAngle, rankTwoCoefficient, wedgeCoefficient, savingAtAngle, wedgeRadius, softEdge, pairWeights } from "./fluct.mjs";
import { DATA } from "./data.mjs";

// a signed logarithmic scale, linear within a few thousandths of zero, so that a dip of a thousandth of a
// bit is visible beside a full bit and a crossing of zero stays smooth
const SYM = 0.003;
// the tilt slider is logarithmic: u in [0, 1] gives t from 10⁻⁴ to π/4 (the pair can be mixed in while s = sin²t ≤ ½)
const T_LO = 1e-4, T_HI = Math.PI / 4;
// the magnified panel: the first ZOOM radians, where the dip at p* lives (it ends at t ≈ 0.0049)
const ZOOM = 0.006;
const tiltOf = (u) => T_LO * Math.pow(T_HI / T_LO, u);
const cbrt = (v) => Math.sign(v) * Math.log10(1 + Math.abs(v) / SYM);

export function initSoft(root) {
  const $ = (id) => root.querySelector("#" + id);
  const ps = pStar();
  // the order: a slider value, or exactly p* or exactly 1 from a preset (p* is not on the slider's grid)
  const st = { p: +$("soft-p").value, preset: null, t: tiltOf(+$("soft-t").value) };
  const draw = () => {
    const p = st.preset === "star" ? ps : st.preset === "one" ? 1 : st.p;
    $("soft-at-star").setAttribute("aria-pressed", String(st.preset === "star"));
    $("soft-at-one").setAttribute("aria-pressed", String(st.preset === "one"));
    $("soft-p-out").textContent = st.preset === "star" ? "p*" : fx(p, 3);
    $("soft-t-out").innerHTML = sig(st.t, 2);
    const edge = softEdge(p);
    drawSlack($("v-soft").querySelector("svg"), p, st.t);
    drawZoom($("v-soft-zoom").querySelector("svg"), p, st.t, edge);
    drawCoefficients($("v-soft-coef").querySelector("svg"), p, ps);
    // soft: the slack is negative right next to the product, which holds for p* <= p <= p0 (Statement 4)
    const soft = p >= ps && p <= fieldEnd();
    const k = p > 1 ? rankTwoCoefficient(p) : null;
    const coef = st.preset === "star" ? "0" : p > 1 ? fx(k, 3) : p === 1 ? "log" : "∞";
    const sl = slackAtAngle(p, st.t), save = savingAtAngle(p, st.t), Wt = pairWeights(st.t);
    $("soft-read").innerHTML =
      `<div><dt>Coefficient of <i>t</i>²</dt><dd class="val">${coef}</dd></div>` +
      `<div><dt>Next to the product</dt><dd class="val ${soft ? "acc" : ""}">${soft ? "soft" : "stiff"}</dd></div>` +
      `<div><dt>Slack negative for</dt><dd class="val small">${edge === null ? "no tilt" : edge >= T_HI ? "every selectable tilt (up to π/4)" : `<i>t</i> &lt; ${sig(edge, 2)}`}</dd></div>` +
      `<div><dt>Slack at this tilt</dt><dd class="val small">${sig(sl, 3)}</dd></div>` +
      `<div><dt>Saving per pair</dt><dd class="val small ${save > 0 ? "acc" : ""}">${save > 0 ? sig(save, 3) : "none"}</dd></div>`;
    $("soft-cap").innerHTML = `<b>Fig. 9</b>  The rank-two example: one copy is <i>u</i> = |00⟩ or <i>v</i> = (|11⟩ + |22⟩ + |33⟩)/√3 with equal weights. Two copies are tilted from <i>uu</i> towards <i>vv</i> by the angle <i>t</i>: √(1 − <i>s</i>) <i>uu</i> ± √<i>s</i> <i>vv</i>, <i>s</i> = sin²<i>t</i>. Height: the price of the tilted vector minus the one-copy plane summed over both rungs (the <i>slack</i>), on a scale that is linear near zero and logarithmic away from it. Below zero (accent) mixing in the tilted pair makes two copies cheaper than mean field. How the pair is mixed in: take weight 1/(4(1 − <i>s</i>)) ≈ ${fx(Wt.moved, 4)} from the product preparation’s atoms <i>uu</i> (all of its ¼) and <i>vv</i> (${sig(Wt.fromVV, 3)}), and give half of it to each sign. The two signs cancel each other’s coherence between <i>uu</i> and <i>vv</i>, so the average stays <i>ρ</i> ⊗ <i>ρ</i>; the price changes by that weight times the slack. At order ${st.preset === "star" ? "<i>p</i>*" : fx(p, 3)} the coefficient of <i>t</i>² is ${st.preset === "star" ? `exactly 0, and the next term, of order <i>t</i><sup>2<i>p</i>*</sup>, binds, but only very close to the product: on this ray the slack is negative for <i>t</i> below ${sig(edge, 2)}, by less than 10<sup>−10</sup> bits, too little for the upper panel; the lower panel shows it` : p > 1 ? fx(k, 4) : "infinite"}${p === 1 ? " (the entropy opens as <i>t</i>² log₂(1/<i>t</i>²))" : ""}. Blue: order 1, where the slack is the binary entropy of sin²<i>t</i>. Both panels stop at <i>t</i> = π/4, where <i>s</i> = ½, the end of the slider: beyond it the pair can no longer be mixed in this way. Lower panel: the first ${fx(ZOOM, 3)} rad at this order, magnified, on a linear scale fitted to the curve${edge !== null && edge <= ZOOM ? "; the accent dot is where the slack crosses zero" : ""}.`;
    $("soft-coef-cap").innerHTML = `<b>Fig. 10</b>  The coefficient of <i>t</i>² against the order. Solid: the rank-two example; it crosses zero at <i>p</i>* = 2 ln 3/(2 ln 3 − 1) ≈ ${fx(ps, 6)}, and the example binds next to the product from there up to <i>p</i>₀ ≈ ${fx(fieldEnd(), 3)}. Dashed: two antisymmetric rungs (§6), <i>p</i>/(2(<i>p</i> − 1) ln 2), above ${fx(wedgeCoefficient(1e12), 3)} at every finite order; that product goes soft only at order ∞, which sees just the largest Schmidt weight. At order 1 both coefficients are infinite.`;
  };
  $("soft-p").addEventListener("input", () => { st.p = +$("soft-p").value; st.preset = null; draw(); });
  $("soft-t").addEventListener("input", () => { st.t = tiltOf(+$("soft-t").value); draw(); });
  // a preset also moves the slider to the nearest step, so the two never disagree in what they show
  const preset = (k, v) => { st.preset = st.preset === k ? null : k; if (st.preset) $("soft-p").value = String(v); st.p = +$("soft-p").value; draw(); };
  $("soft-at-star").addEventListener("click", () => preset("star", ps));
  $("soft-at-one").addEventListener("click", () => preset("one", 1));
  const radii = DATA.fluct.smooth.map((x) => x.radius);
  $("soft-radii").innerHTML = `from ${sig(Math.min(...radii), 2)} to ${sig(Math.max(...radii), 2)} rad`;
  $("soft-wedge").textContent = `3/256 = ${fx(wedgeRadius(2), 8)}`;
  $("soft-p0").textContent = fx(fieldEnd(), 3);
  return draw;
}

function drawSlack(svg, p, tilt) {
  const W = widthOf(svg), H = 230, x0 = 50, x1 = W - 16, y0 = 12, y1 = H - 40;
  clear(size(svg, W, H));
  const TMAX = T_HI; // the slider's range: the pair can be mixed in while s = sin²t ≤ ½
  const X = linear(0, TMAX, x0, x1), Y = linear(cbrt(-0.3), cbrt(1.8), y1, y0);
  el("rect", { x: x0, y: Y(0), width: x1 - x0, height: y1 - Y(0), class: "acc-tint" }, svg);
  el("path", { d: `M${x0} ${y0}V${y1}H${x1}`, class: "axis" }, svg);
  for (const v of [-0.1, -0.01, 0, 0.01, 0.1, 1]) {
    el("path", { d: `M${x0 - 4} ${Y(cbrt(v))}H${x0}`, class: "axis" }, svg);
    el("text", { x: x0 - 7, y: Y(cbrt(v)) + 4, "text-anchor": "end", class: "small", text: fx(v, Math.abs(v) < 0.05 && v !== 0 ? 2 : v === 0 ? 0 : 1) }, svg);
  }
  for (const [v, s] of [[0, "0"], [0.2, "0.2"], [0.4, "0.4"], [0.6, "0.6"], [TMAX, "π/4"]]) {
    el("path", { d: `M${X(v)} ${y1}v4`, class: "axis" }, svg);
    el("text", { x: X(v), y: y1 + 17, "text-anchor": "middle", class: "small", text: s }, svg);
  }
  el("text", { x: x1, y: y1 + 32, "text-anchor": "end", class: "small", text: "tilt t from uu (rad)" }, svg);
  el("path", { d: `M${x0} ${Y(0)}H${x1}`, class: "rule" }, svg);
  const curve = (q) => {
    const pts = [];
    for (let i = 0; i <= 240; i++) { const t = (i / 240) * TMAX; pts.push([X(t), Y(cbrt(slackAtAngle(q, t)))]); }
    return path(pts);
  };
  el("path", { d: curve(1), class: "c1" }, svg);
  el("path", { d: curve(p), class: "leg", "stroke-width": 2 }, svg);
  el("text", { x: x0 + 6, y: y0 + 6, class: "small", text: "slack in bits" }, svg);
  el("text", { x: x1 - 4, y: y1 - 8, "text-anchor": "end", class: "acc small", text: "cheaper than mean field" }, svg);
  el("path", { d: `M${X(tilt)} ${y0}V${y1}`, class: "rule" }, svg);
  el("circle", { cx: X(tilt), cy: Y(cbrt(slackAtAngle(p, tilt))), r: 5, class: "hollow" }, svg);
}

function drawCoefficients(svg, p, ps) {
  const W = widthOf(svg), H = 210, x0 = 50, x1 = W - 16, y0 = 12, y1 = H - 40;
  clear(size(svg, W, H));
  const PL = 1.05, PH = 3;
  const X = linear(1, PH, x0, x1), Y = linear(-1.6, 4, y1, y0);
  el("rect", { x: x0, y: Y(0), width: x1 - x0, height: y1 - Y(0), class: "acc-tint" }, svg);
  el("path", { d: `M${x0} ${y0}V${y1}H${x1}`, class: "axis" }, svg);
  for (const v of [-1, 0, 1, 2, 3, 4]) { el("path", { d: `M${x0 - 4} ${Y(v)}H${x0}`, class: "axis" }, svg); el("text", { x: x0 - 7, y: Y(v) + 4, "text-anchor": "end", class: "small", text: v < 0 ? "−" + -v : String(v) }, svg); }
  for (const v of [1, 1.5, 2, 2.5, 3]) el("text", { x: X(v), y: y1 + 17, "text-anchor": "middle", class: "small", text: fx(v, 1) }, svg);
  el("text", { x: x1, y: y1 + 32, "text-anchor": "end", class: "small", text: "order p" }, svg);
  el("path", { d: `M${x0} ${Y(0)}H${x1}`, class: "rule" }, svg);
  const line = (f, cls) => {
    const pts = [];
    for (let i = 0; i <= 200; i++) { const q = PL + ((PH - PL) * i) / 200, v = f(q); if (v <= 4) pts.push([X(q), Y(v)]); }
    el("path", { d: path(pts), class: cls }, svg);
  };
  line(rankTwoCoefficient, "leg");
  line(wedgeCoefficient, "leg dashed");
  el("text", { x: x1 - 4, y: Y(rankTwoCoefficient(PH)) + 18, "text-anchor": "end", class: "ink small", text: "rank-two example" }, svg);
  el("text", { x: x1 - 4, y: Y(wedgeCoefficient(PH)) - 16, "text-anchor": "end", class: "ink small", text: "antisymmetric rungs" }, svg);
  el("circle", { cx: X(ps), cy: Y(0), r: 4.5, class: "accfill" }, svg);
  el("text", { x: X(ps) - 8, y: Y(0) - 8, "text-anchor": "end", class: "acc small", text: "p*" }, svg);
  el("text", { x: x0 + 6, y: y0 + 6, class: "small", text: "coefficient of t² (bits)" }, svg);
  if (p >= PL && p <= PH) {
    for (const f of [rankTwoCoefficient, wedgeCoefficient]) { const v = f(p); if (v <= 4) el("circle", { cx: X(p), cy: Y(v), r: 5.5, class: "hollow" }, svg); }
  }
}

// the first ZOOM radians at order p, on a linear scale fitted to the curve, in a unit 10^e
function drawZoom(svg, p, tilt, edge) {
  const W = widthOf(svg), H = 156, x0 = 50, x1 = W - 16, y0 = 26, y1 = H - 40;
  clear(size(svg, W, H));
  const pts = Array.from({ length: 241 }, (_, i) => { const t = (i / 240) * ZOOM; return [t, slackAtAngle(p, t)]; });
  let lo = Math.min(0, ...pts.map((q) => q[1])), hi = Math.max(0, ...pts.map((q) => q[1]));
  const pad = 0.1 * (hi - lo || 1e-30);
  if (lo < 0) lo -= pad;
  if (hi > 0 || lo === 0) hi += pad;
  const T = unitTicks(lo, hi, 4), u = 10 ** T.e;
  const X = linear(0, ZOOM, x0, x1), Y = linear(lo, hi, y1, y0);
  if (lo < 0) el("rect", { x: x0, y: Y(0), width: x1 - x0, height: y1 - Y(0), class: "acc-tint" }, svg);
  el("path", { d: `M${x0} ${y0}V${y1}H${x1}`, class: "axis" }, svg);
  for (const v of T.ticks) {
    el("path", { d: `M${x0 - 4} ${Y(v)}H${x0}`, class: "axis" }, svg);
    el("text", { x: x0 - 7, y: Y(v) + 4, "text-anchor": "end", class: "small", text: fx(v / u, T.decimals) }, svg);
  }
  for (const v of [0, 0.002, 0.004, 0.006]) {
    el("path", { d: `M${X(v)} ${y1}v4`, class: "axis" }, svg);
    el("text", { x: X(v), y: y1 + 17, "text-anchor": "middle", class: "small", text: v === 0 ? "0" : fx(v, 3) }, svg);
  }
  el("text", { x: x1, y: y1 + 32, "text-anchor": "end", class: "small", text: "the first 0.006 rad, magnified" }, svg);
  rich(svg, x0 + 6, y0 - 10, ["slack in units of 10", { t: fx(T.e, 0), sup: true }, " bits"], { class: "small" });
  el("path", { d: `M${x0} ${Y(0)}H${x1}`, class: "rule" }, svg);
  el("path", { d: path(pts.map(([t, v]) => [X(t), Y(v)])), class: "leg", "stroke-width": 2 }, svg);
  if (edge !== null && edge <= ZOOM) el("circle", { cx: X(edge), cy: Y(0), r: 4.5, class: "accfill" }, svg);
  if (tilt <= ZOOM) el("circle", { cx: X(tilt), cy: Y(slackAtAngle(p, tilt)), r: 5, class: "hollow" }, svg);
}
