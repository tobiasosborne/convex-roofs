// view-soft.mjs: drawing and interaction for demo 7 (soft or stiff). No mathematics: every number comes
// from fluct.mjs or data.mjs.
import { el, clear, size, path, linear, widthOf } from "./svg.mjs";
import { fx, sig } from "./fmt.mjs";
import { pStar, fieldEnd, slackAtAngle, rankTwoCoefficient, wedgeCoefficient, savingAtAngle, wedgeRadius } from "./fluct.mjs";
import { DATA } from "./data.mjs";

const TILT = DATA.fluct.soft.angle;
// a signed logarithmic scale, linear within a few thousandths of zero, so that a dip of a thousandth of a
// bit is visible beside a full bit and a crossing of zero stays smooth
const SYM = 0.003;
const cbrt = (v) => Math.sign(v) * Math.log10(1 + Math.abs(v) / SYM);

export function initSoft(root) {
  const $ = (id) => root.querySelector("#" + id);
  let p = +$("soft-p").value;
  const ps = pStar();
  const draw = () => {
    $("soft-p-out").textContent = fx(p, 3);
    drawSlack($("v-soft").querySelector("svg"), p);
    drawCoefficients($("v-soft-coef").querySelector("svg"), p, ps);
    const soft = p > ps;
    const coef = p > 1 ? fx(rankTwoCoefficient(p), 3) : p === 1 ? "log" : "∞";
    const save = savingAtAngle(p, TILT);
    $("soft-read").innerHTML =
      `<div><dt>Coefficient of <i>t</i>²</dt><dd class="val">${coef}</dd></div>` +
      `<div><dt>Soft above <i>p</i>*</dt><dd class="val">${fx(ps, 4)}</dd></div>` +
      `<div><dt>At this order</dt><dd class="val ${soft ? "acc" : ""}">${soft ? "soft" : "stiff"}</dd></div>` +
      `<div><dt>Saving per pair, tilt ${fx(TILT, 2)}</dt><dd class="val small">${save > 0 ? sig(save, 3) : "none"}</dd></div>`;
    $("soft-cap").innerHTML = `<b>Fig. 9</b>  The rank-two example: one copy is <i>u</i> = |00⟩ or <i>v</i> = (|11⟩ + |22⟩ + |33⟩)/√3 with equal weights. Two copies are tilted from <i>uu</i> towards <i>vv</i> by the angle <i>t</i>. Height: the price of the tilted vector minus the mean-field price of its parts (the <i>slack</i>), on a scale that is linear near zero and logarithmic away from it. Below zero (accent) the tilted vector, mixed in with a little weight, makes two copies cheaper than mean field. At order ${fx(p, 3)} the coefficient of <i>t</i>² is ${p > 1 ? fx(rankTwoCoefficient(p), 4) : "infinite"}${p === 1 ? " (the entropy opens as <i>t</i>² log₂(1/<i>t</i>²))" : ""}. Blue: order 1, where the slack is the binary entropy of sin²<i>t</i>.`;
    $("soft-coef-cap").innerHTML = `<b>Fig. 10</b>  The coefficient of <i>t</i>² against the order. Solid: the rank-two example; it crosses zero at <i>p</i>* = 2 ln 3/(2 ln 3 − 1) = ${fx(ps, 6)}, and the example binds next to the product from there up to <i>p</i>₀ = ${fx(fieldEnd(), 3)}. Dashed: two antisymmetric rungs (§6), <i>p</i>/(2(<i>p</i> − 1) ln 2), above ${fx(wedgeCoefficient(1e12), 3)} at every finite order; that product goes soft only at order ∞, which sees just the largest Schmidt weight. At order 1 both coefficients are infinite.`;
  };
  $("soft-p").addEventListener("input", () => { p = +$("soft-p").value; draw(); });
  const radii = DATA.fluct.smooth.map((x) => x.radius);
  $("soft-radii").innerHTML = `from ${sig(Math.min(...radii), 2)} to ${sig(Math.max(...radii), 2)} rad in the node’s examples (<span class="nd">${DATA.fluct.source}</span>)`;
  $("soft-wedge").textContent = `3/256 = ${fx(wedgeRadius(2), 5)}`;
  $("soft-p0").textContent = fx(fieldEnd(), 3);
  return draw;
}

function drawSlack(svg, p) {
  const W = widthOf(svg), H = 230, x0 = 50, x1 = W - 16, y0 = 12, y1 = H - 40;
  clear(size(svg, W, H));
  const TMAX = Math.PI / 2;
  const X = linear(0, TMAX, x0, x1), Y = linear(cbrt(-0.3), cbrt(1.8), y1, y0);
  el("rect", { x: x0, y: Y(0), width: x1 - x0, height: y1 - Y(0), class: "acc-tint" }, svg);
  el("path", { d: `M${x0} ${y0}V${y1}H${x1}`, class: "axis" }, svg);
  for (const v of [-0.1, -0.01, 0, 0.01, 0.1, 1]) {
    el("path", { d: `M${x0 - 4} ${Y(cbrt(v))}H${x0}`, class: "axis" }, svg);
    el("text", { x: x0 - 7, y: Y(cbrt(v)) + 4, "text-anchor": "end", class: "small", text: fx(v, Math.abs(v) < 0.05 && v !== 0 ? 2 : v === 0 ? 0 : 1) }, svg);
  }
  for (const v of [0, 0.5, 1, 1.5]) el("text", { x: X(v), y: y1 + 17, "text-anchor": "middle", class: "small", text: fx(v, 1) }, svg);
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
  el("circle", { cx: X(TILT), cy: Y(cbrt(slackAtAngle(p, TILT))), r: 5, class: "hollow" }, svg);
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
  el("text", { x: x1 - 4, y: Y(wedgeCoefficient(PH)) - 8, "text-anchor": "end", class: "ink small", text: "antisymmetric rungs" }, svg);
  el("circle", { cx: X(ps), cy: Y(0), r: 4.5, class: "accfill" }, svg);
  el("text", { x: X(ps) - 8, y: Y(0) - 8, "text-anchor": "end", class: "acc small", text: "p*" }, svg);
  el("text", { x: x0 + 6, y: y0 + 6, class: "small", text: "coefficient of t² (bits)" }, svg);
  if (p >= PL && p <= PH) {
    for (const f of [rankTwoCoefficient, wedgeCoefficient]) { const v = f(p); if (v <= 4) el("circle", { cx: X(p), cy: Y(v), r: 5.5, class: "hollow" }, svg); }
  }
}
