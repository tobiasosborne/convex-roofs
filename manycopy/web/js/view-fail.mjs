// view-fail.mjs: drawing and interaction for demo 10 (where mean field fails). No mathematics: every
// number comes from flags.mjs or data.mjs; the literature sizes are quoted, with their sources, from
// nodes/mc-meanfield.md (cited, not computed).
import { el, clear, size, path, linear, widthOf } from "./svg.mjs";
import { fx, down } from "./fmt.mjs";
import { flagWords, lowerBound } from "./flags.mjs";
import { DATA } from "./data.mjs";

export function initFail(root) {
  const $ = (id) => root.querySelector("#" + id);
  let p = +$("fl-p").value;
  const draw = () => {
    $("fl-p-out").textContent = fx(p, 2);
    const W = flagWords(p);
    drawMosaic($("v-flags").querySelector("svg"), p, W);
    $("fl-read").innerHTML =
      `<div><dt>Unlike words</dt><dd class="val">${fx(W[1].prob + W[2].prob, 3)}</dd></div>` +
      `<div><dt>Saving per site, at least</dt><dd class="val acc">${down(lowerBound(p), 3)} Δ</dd></div>`;
    $("fl-cap").innerHTML = `<b>Fig. 14</b>  Two copies of the flagged state: the flag word is <i>αα</i>, <i>αβ</i>, <i>βα</i> or <i>ββ</i> with the areas shown. Alice can read the flags for free, so the price of two copies is the average of the four words’ prices. Each unlike word saves Δ for its block of two sites; the like words save 2<i>b</i><sub>2</sub>(<i>α</i>) and 2<i>b</i><sub>2</sub>(<i>β</i>) ≥ 0. So <i>b</i><sub>2</sub> ≥ <i>p</i>(1 − <i>p</i>)Δ ≥ ${down(lowerBound(p), 3)} Δ, largest at <i>p</i> = ½. The curve ${widthOf($("v-flags").querySelector("svg")) < 460 ? "below the squares" : "on the right"} is that bound.`;
  };
  $("fl-p").addEventListener("input", () => { p = +$("fl-p").value; draw(); });
  const B = DATA.meanfield.bell;
  $("fl-exp").textContent = B.exponent;
  $("fl-E").textContent = B.E;
  return draw;
}

function drawMosaic(svg, p, W) {
  const width = widthOf(svg), narrow = width < 460;
  const side = narrow ? Math.min(width - 40, 260) : 220;
  const H = narrow ? side + 56 + 190 : side + 56;
  clear(size(svg, width, H));
  const x0 = narrow ? (width - side) / 2 : 30, y0 = 28;
  const a = side * p;
  // copy 1 runs across (α, then β) and copy 2 down (α, then β); a word is copy 1's flag, then copy 2's,
  // so the top-right cell is βα and the bottom-left αβ
  const cells = [
    [x0, y0, a, a, W[0], false], [x0 + a, y0, side - a, a, W[2], true],
    [x0, y0 + a, a, side - a, W[1], true], [x0 + a, y0 + a, side - a, side - a, W[3], false],
  ];
  for (const [x, y, w, h, word, unlike] of cells) {
    if (w < 0.5 || h < 0.5) continue;
    el("rect", { x, y, width: w, height: h, class: unlike ? "acc-tint" : "fpaper" }, svg);
    el("rect", { x, y, width: w, height: h, class: "axis" }, svg);
    if (w > 34 && h > 30) {
      el("text", { x: x + w / 2, y: y + h / 2, "text-anchor": "middle", class: "serif ink big", text: word.word }, svg);
      el("text", { x: x + w / 2, y: y + h / 2 + 16, "text-anchor": "middle", class: unlike ? "acc small" : "small", text: unlike ? "saves Δ" : fx(word.prob, 2) }, svg);
    }
  }
  el("text", { x: x0 + a / 2, y: y0 - 8, "text-anchor": "middle", class: "small", text: p > 0.08 ? "α" : "" }, svg);
  el("text", { x: x0 + a + (side - a) / 2, y: y0 - 8, "text-anchor": "middle", class: "small", text: p < 0.92 ? "β" : "" }, svg);
  el("text", { x: x0 + side / 2, y: y0 + side + 20, "text-anchor": "middle", class: "small", text: "copy 1 →, copy 2 ↓" }, svg);
  // the row labels: copy 2's flag
  el("text", { x: x0 - 8, y: y0 + a / 2 + 4, "text-anchor": "end", class: "small", text: p > 0.08 ? "α" : "" }, svg);
  el("text", { x: x0 - 8, y: y0 + a + (side - a) / 2 + 4, "text-anchor": "end", class: "small", text: p < 0.92 ? "β" : "" }, svg);
  // the bound p(1 - p) against p: to the right on a desk, below on a phone
  const [gx0, gx1, gy0, gy1] = narrow
    ? [44, width - 16, y0 + side + 72, H - 40]
    : [x0 + side + 60, width - 16, y0 + 30, y0 + side - 20];
  if (gx1 - gx0 < 120) return;
  const X = linear(0, 1, gx0, gx1), Y = linear(0, 0.25, gy1, gy0);
  el("path", { d: `M${gx0} ${gy0}V${gy1}H${gx1}`, class: "axis" }, svg);
  const pts = Array.from({ length: 101 }, (_, i) => [X(i / 100), Y(lowerBound(i / 100))]);
  el("path", { d: path(pts), class: "accline" }, svg);
  el("circle", { cx: X(p), cy: Y(lowerBound(p)), r: 5.5, class: "hollow" }, svg);
  for (const v of [0, 0.5, 1]) el("text", { x: X(v), y: gy1 + 16, "text-anchor": "middle", class: "small", text: fx(v, 1) }, svg);
  el("text", { x: gx0 - 6, y: Y(0.25) + 4, "text-anchor": "end", class: "small", text: "Δ/4" }, svg);
  el("text", { x: gx0 - 6, y: Y(0) + 4, "text-anchor": "end", class: "small", text: "0" }, svg);
  el("text", { x: gx1, y: gy1 + 32, "text-anchor": "end", class: "small", text: "p, the weight of α" }, svg);
  el("text", { x: gx0, y: gy0 - 14, class: "acc small", text: "b₂ is at least p(1 − p)Δ" }, svg);
}
