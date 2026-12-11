// view-lab.mjs: drawing and interaction for demo 6 (the laboratory). No mathematics: every number comes
// from renyi.mjs or data.mjs.
import { el, rich, clear, size, path, linear, widthOf } from "./svg.mjs";
import { fx, up, down } from "./fmt.mjs";
import { twoCopy, trialThreshold, mInf, familyAtAngle, familyFirstBelow, houseT } from "./renyi.mjs";
import { bisect } from "./num.mjs";
import { DATA } from "./data.mjs";

const PMAX = 6, YLO = 1, YHI = 3.2, THMAX = 1.05;

export function initLab(root) {
  const $ = (id) => root.querySelector("#" + id);
  const per = DATA.renyi.perD;
  const st = { d: 3, p: +$("lab-p").value, inf: false };
  const seg = $("lab-d");
  const buttons = per.map((D) => {
    const b = document.createElement("button");
    b.type = "button";
    b.innerHTML = `<i>d</i> = ${D.d}`;
    b.addEventListener("click", () => { st.d = D.d; draw(); });
    seg.appendChild(b);
    return b;
  });
  const pT = {};
  for (const D of per) pT[D.d] = trialThreshold(D.d);
  const draw = () => {
    const D = per.find((x) => x.d === st.d);
    buttons.forEach((b, i) => b.setAttribute("aria-pressed", String(per[i].d === st.d)));
    $("lab-inf").setAttribute("aria-pressed", String(st.inf));
    const p = st.inf ? Infinity : st.p;
    $("lab-p-out").textContent = st.inf ? "∞" : fx(st.p, 3);
    const c = twoCopy(p, st.d, D.zeta2);
    drawPicture($("v-lab-pic").querySelector("svg"));
    drawPlot($("v-lab").querySelector("svg"), D, p, pT[st.d]);
    const row = D.rows.find((r) => (r.p === "inf" ? p === Infinity : Math.abs(r.p - p) < 1e-9));
    // exact rows show their formula; proved intervals are rounded outwards (lower ends down, upper ends up)
    const atInf = p === Infinity;
    const priceTxt = c.exact
      ? (atInf ? `≈ ${fx(c.upper, 4)}<span class="f">= log₂(2<i>d</i>/(<i>d</i> − 1))</span>` : `2<span class="f">exactly</span>`)
      : `<span class="pair"><span>${down(c.lower, 4)} to</span><span>${up(c.upper, 4)}</span></span>`;
    const bindTxt = c.exact
      ? (atInf ? `≈ ${fx(c.b2lo, 4)}<span class="f">= 1 − ½ log₂(2<i>d</i>/(<i>d</i> − 1))</span>` : `0<span class="f">exactly</span>`)
      : `<span class="pair"><span>${down(c.b2lo, 4)} to</span><span>${up(c.b2hi, 4)}</span></span>`;
    $("lab-read").innerHTML =
      `<div><dt>Rung singlets</dt><dd class="val">2</dd></div>` +
      `<div><dt>Leg pairs</dt><dd class="val">≈ ${fx(c.trial, 4)}</dd></div>` +
      `<div><dt>Two copies, proved</dt><dd class="val small">${priceTxt}</dd></div>` +
      `<div><dt>Binding <i>b</i><sub>2</sub> per site, proved</dt><dd class="val small acc">${bindTxt}</dd></div>`;
    const kindWords = { exact: "known exactly", purity: `the certified purity bound (ζ<sub>2</sub> = ${D.zeta2})`, holder: `Hölder’s inequality on the purity bound and the order-∞ value`, qutrit_fourth_moment_holder: "the qutrit fourth moment" };
    $("lab-cap").innerHTML = `<b>Fig. 7</b>  Price of two copies of the antisymmetric state at <i>d</i> = ${st.d}, in bits, against the order <i>p</i>. Grey band: where the true price lies, proved; at this order the lower end is ${kindWords[c.kind]}. Accent: the cheaper of the two candidates, an upper bound. Dots: the best of many searches (<span class="nd">${D.source}</span>; numerical). At <i>p</i><sub>T</sub> ≈ ${fx(pT[st.d], 4)} the candidates’ prices tie. At order ∞ the exact price is log₂(2<i>d</i>/(<i>d</i> − 1)) ≈ ${fx(mInf(st.d), 4)}.${row ? ` The search at this order reached ${fx(row.search, 6)}.` : ""} Three copies: the explicit witness proves <i>b</i><sub>3</sub> ≥ ${down(c.b3witness, 4)}${c.b3witness <= 0 ? ", which says nothing here" : ""}.`;
    const first = p === Infinity ? 0 : familyFirstBelow(p, THMAX);
    drawNear($("v-lab-near").querySelector("svg"), p, first);
    $("lab-near-cap").innerHTML = `<b>Fig. 8</b>  Leaving the singlet product along ψ(<i>θ</i>) = (<i>e</i><sub>01</sub>⊗<i>e</i><sub>01</sub> + <i>t e</i><sub>02</sub>⊗<i>e</i><sub>02</sub> + <i>t e</i><sub>12</sub>⊗<i>e</i><sub>12</sub>)/√(1 + 2<i>t</i>²), with tan <i>θ</i> = √2 <i>t</i>; the same at every <i>d</i>. Height: price minus two bits; the vertical scale follows the curves. ${p === Infinity ? "At order ∞ the price falls at once: the product is not a local minimum." : first === null ? `At order ${fx(p, 3)} the sampled curve stays above two bits away from the product on this interval.` : `At order ${fx(p, 3)} the price first rises and falls below two bits only at <i>θ</i> ≈ ${fx(first, 3)} rad (ring).`} Dashed: order ∞. As the order grows the turn moves in towards the product, so no radius serves every finite order.`;
  };
  $("lab-p").addEventListener("input", () => { st.p = +$("lab-p").value; st.inf = false; draw(); });
  $("lab-inf").addEventListener("click", () => { st.inf = !st.inf; draw(); });
  $("lab-T0").textContent = fx(bisect((q) => houseT(q), 2, 4, 1e-13), 6);
  $("lab-Tinf").textContent = fx(houseT(Infinity), 4);
  return draw;
}

// two copies as a two-rung ladder: Alice above, Bob below
function drawPicture(svg) {
  const W = widthOf(svg), H = 140;
  clear(size(svg, W, H));
  const half = W / 2, yA = 34, yB = 92;
  const panel = (cx, kind) => {
    const xa = cx - 40, xb = cx + 40;
    if (kind === "rung") {
      for (const x of [xa, xb]) el("path", { d: `M${x} ${yA}V${yB}`, class: "leg", "stroke-width": 3 }, svg);
    } else {
      el("path", { d: `M${xa} ${yA}H${xb}M${xa} ${yB}H${xb}`, class: "c3", "stroke-width": 3 }, svg);
      el("path", { d: `M${xa} ${yA}L${xb} ${yB}M${xa} ${yB}L${xb} ${yA}`, class: "c3 dashed" }, svg);
      el("text", { x: cx + 10, y: (yA + yB) / 2 + 4, class: "t3 small", text: "−" }, svg);
    }
    for (const x of [xa, xb]) for (const y of [yA, yB]) el("circle", { cx: x, cy: y, r: 4.5, class: "dot" }, svg);
    rich(svg, xa, yA - 10, [{ t: "A", it: true }, { t: "1", sub: true }], { "text-anchor": "middle", class: "serif" });
    rich(svg, xb, yA - 10, [{ t: "A", it: true }, { t: "2", sub: true }], { "text-anchor": "middle", class: "serif" });
    rich(svg, xa, yB + 20, [{ t: "B", it: true }, { t: "1", sub: true }], { "text-anchor": "middle", class: "serif" });
    rich(svg, xb, yB + 20, [{ t: "B", it: true }, { t: "2", sub: true }], { "text-anchor": "middle", class: "serif" });
    const words = W < 460 ? ["a singlet per rung", "leg pairs − crossed"] : ["a singlet on each rung", "pairs along the legs, minus crossed"];
    el("text", { x: cx, y: H - 4, "text-anchor": "middle", class: kind === "rung" ? "ink small" : "t3 small", text: kind === "rung" ? words[0] : words[1] }, svg);
  };
  panel(half / 2, "rung");
  panel(half + half / 2, "legs");
}

function drawPlot(svg, D, p, pT) {
  const W = widthOf(svg), H = Math.round(Math.min(330, W * 0.7)), x0 = 40, xEnd = W - 14, y0 = 12, y1 = H - 40;
  clear(size(svg, W, H));
  const xP = xEnd - 46, xInf = xEnd - 12;
  const X = linear(0, PMAX, x0, xP), Y = linear(YLO, YHI, y1, y0);
  const px = (q) => (q === Infinity ? xInf : X(q));
  const grid = [];
  for (let i = 10; i <= PMAX * 40; i++) grid.push(i / 40);
  const C = grid.map((q) => [q, twoCopy(q, D.d, D.zeta2)]);
  // the proved band
  const band = C.map(([q, c]) => [X(q), Y(Math.min(YHI, c.upper))]).concat(C.slice().reverse().map(([q, c]) => [X(q), Y(Math.min(YHI, c.lower))]));
  el("path", { d: path(band) + "Z", class: "tint" }, svg);
  const cInf = twoCopy(Infinity, D.d, D.zeta2);
  // axes
  el("path", { d: `M${x0} ${y0}V${y1}H${xP}`, class: "axis" }, svg);
  el("path", { d: `M${xInf - 10} ${y1}H${xInf + 10}`, class: "axis" }, svg);
  for (const v of [1, 1.5, 2, 2.5, 3]) { el("path", { d: `M${x0 - 4} ${Y(v)}H${x0}`, class: "axis" }, svg); el("text", { x: x0 - 7, y: Y(v) + 4, "text-anchor": "end", class: "small", text: fx(v, 1) }, svg); }
  for (const v of [1, 2, 3, 4, 5, 6]) { el("path", { d: `M${X(v)} ${y1}v4`, class: "axis" }, svg); el("text", { x: X(v), y: y1 + 17, "text-anchor": "middle", class: "small", text: String(v) }, svg); }
  el("text", { x: xInf, y: y1 + 17, "text-anchor": "middle", class: "small", text: "∞" }, svg);
  el("text", { x: xEnd, y: y1 + 32, "text-anchor": "end", class: "small", text: "order p" }, svg);
  el("text", { x: x0 + 6, y: y0 + 4, class: "small", text: "bits for two copies" }, svg);
  // p_T
  el("path", { d: `M${X(pT)} ${y0 + 14}V${y1}`, class: "rule" }, svg);
  rich(svg, X(pT) + 6, y0 + 26, [{ t: "p", it: true }, { t: "T", sub: true }, W < 460 ? "" : ": prices tie"], { class: "serif ink" });
  // the two candidates
  el("path", { d: `M${x0} ${Y(2)}H${xP}`, class: "leg" }, svg);
  const tr = C.filter(([, c]) => c.trial <= YHI).map(([q, c]) => [X(q), Y(c.trial)]);
  el("path", { d: path(tr), class: "c3" }, svg);
  el("path", { d: path(C.map(([q, c]) => [X(q), Y(c.upper)])), class: "accline" }, svg);
  el("text", { x: X(0.4), y: Y(2) - 7, class: "ink small", text: "rung singlets" }, svg);
  const lab = C.find(([, c]) => c.trial <= 2.75);
  if (lab) el("text", { x: X(lab[0]) + 6, y: Y(lab[1].trial) - 10, class: "t3 small", text: "leg pairs" }, svg);
  // searches
  for (const r of D.rows) {
    if (r.p === "inf") { el("circle", { cx: xInf, cy: Y(r.search), r: 2, class: "dot" }, svg); continue; }
    if (r.search <= YHI) el("circle", { cx: X(r.p), cy: Y(r.search), r: 1.7, class: "dot" }, svg);
  }
  el("circle", { cx: xInf, cy: Y(cInf.upper), r: 4.5, class: "accfill" }, svg);
  // the chosen order
  const c = twoCopy(p, D.d, D.zeta2);
  el("circle", { cx: px(p), cy: Y(c.upper), r: 7, class: "hollow" }, svg);
}

function drawNear(svg, p, first) {
  const W = widthOf(svg), H = 220, x0 = 46, x1 = W - 16, y0 = 24, y1 = H - 40;
  clear(size(svg, W, H));
  const sample = (q) => Array.from({ length: 201 }, (_, i) => { const th = (i / 200) * THMAX; return [th, familyAtAngle(q, th) - 2]; });
  const inf = sample(Infinity), cur = p === Infinity ? [] : sample(p);
  const all = inf.concat(cur).map((v) => v[1]);
  // the vertical scale follows the data shown, so nothing is clipped
  const lo = Math.min(...all), hi = Math.max(...all), pad = 0.06 * (hi - lo || 1);
  const X = linear(0, THMAX, x0, x1), Y = linear(lo - pad, hi + pad, y1, y0);
  el("rect", { x: x0, y: Y(0), width: x1 - x0, height: y1 - Y(0), class: "acc-tint" }, svg);
  el("path", { d: `M${x0} ${y0}V${y1}H${x1}`, class: "axis" }, svg);
  const step = hi - lo > 1 ? 0.5 : hi - lo > 0.4 ? 0.2 : 0.1;
  for (let v = Math.ceil((lo - pad) / step) * step; v <= hi + pad + 1e-9; v += step) {
    const vv = Math.abs(v) < 1e-9 ? 0 : v;
    el("path", { d: `M${x0 - 4} ${Y(vv)}H${x0}`, class: "axis" }, svg);
    el("text", { x: x0 - 7, y: Y(vv) + 4, "text-anchor": "end", class: "small", text: fx(vv, 1) }, svg);
  }
  for (const v of [0, 0.25, 0.5, 0.75, 1]) el("text", { x: X(v), y: y1 + 17, "text-anchor": "middle", class: "small", text: fx(v, 2) }, svg);
  el("text", { x: x1, y: y1 + 32, "text-anchor": "end", class: "small", text: "angle θ from the product (rad)" }, svg);
  el("path", { d: `M${x0} ${Y(0)}H${x1}`, class: "rule" }, svg);
  el("text", { x: x0 + 8, y: y1 - 8, class: "acc small", text: "cheaper than mean field" }, svg);
  el("path", { d: path(inf.map(([th, v]) => [X(th), Y(v)])), class: "leg dashed" }, svg);
  if (cur.length) el("path", { d: path(cur.map(([th, v]) => [X(th), Y(v)])), class: "leg", "stroke-width": 2 }, svg);
  el("text", { x: x0 - 40, y: 12, class: "small", text: "price − 2 bits" }, svg);
  if (first !== null && first > 0) el("circle", { cx: X(first), cy: Y(0), r: 6, class: "hollow" }, svg);
}
