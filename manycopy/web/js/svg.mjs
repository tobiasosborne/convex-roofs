// svg.mjs: a few helpers to draw into an <svg>; no mathematics. Colours only through CSS classes.
const NS = "http://www.w3.org/2000/svg";

export function el(tag, attrs = {}, parent = null) {
  const e = document.createElementNS(NS, tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (v === undefined || v === null || v === false) continue;
    if (k === "text") e.textContent = v;
    else e.setAttribute(k, String(v));
  }
  if (parent) parent.appendChild(e);
  return e;
}

// a text element whose content may hold <tspan> pieces: parts is a list of strings or
// {t, sub|sup|it} objects
export function rich(parent, x, y, parts, attrs = {}) {
  const t = el("text", { x, y, ...attrs }, parent);
  for (const p of [].concat(parts)) {
    if (typeof p === "string") { t.appendChild(document.createTextNode(p)); continue; }
    const a = {};
    if (p.it) a["font-style"] = "italic";
    if (p.sub) { a["baseline-shift"] = "sub"; a["font-size"] = "0.75em"; }
    if (p.sup) { a["baseline-shift"] = "super"; a["font-size"] = "0.75em"; }
    if (p.cls) a.class = p.cls;
    el("tspan", { ...a, text: p.t }, t);
  }
  return t;
}

export function clear(svg) { while (svg.firstChild) svg.removeChild(svg.firstChild); return svg; }

export function size(svg, w, h) {
  svg.setAttribute("viewBox", `0 0 ${w} ${h}`);
  svg.setAttribute("preserveAspectRatio", "xMidYMid meet");
  return svg;
}

export function path(points) {
  return points.map((p, i) => `${i ? "L" : "M"}${p[0].toFixed(2)} ${p[1].toFixed(2)}`).join("");
}

export function linear(d0, d1, r0, r1) {
  const k = (r1 - r0) / (d1 - d0);
  const f = (x) => r0 + (x - d0) * k;
  f.invert = (y) => d0 + (y - r0) / k;
  return f;
}

export function logScale(d0, d1, r0, r1) {
  const a = Math.log(d0), b = Math.log(d1);
  const f = (x) => r0 + (Math.log(x) - a) / (b - a) * (r1 - r0);
  f.invert = (y) => Math.exp(a + (y - r0) / (r1 - r0) * (b - a));
  return f;
}

// the width in CSS pixels at which an svg is drawn (its parent's width), for choosing a layout
export function widthOf(svg) { return Math.max(240, Math.round(svg.parentElement.getBoundingClientRect().width || 600)); }

// place an HTML grip (class "grip", created once) over the point (x, y) of an svg's viewBox, inside the
// figure element that holds the svg; a touch that starts on it is not taken by the page for scrolling
export function grip(svg, x, y) {
  const fig = svg.parentElement;
  let g = fig.querySelector(".grip");
  if (!g) { g = document.createElement("div"); g.className = "grip"; g.setAttribute("aria-hidden", "true"); fig.appendChild(g); }
  const vb = svg.viewBox.baseVal, r = svg.getBoundingClientRect();
  const k = r.width && vb.width ? r.width / vb.width : 1;
  g.style.left = `${(x * k).toFixed(1)}px`;
  g.style.top = `${(y * k).toFixed(1)}px`;
  return g;
}
