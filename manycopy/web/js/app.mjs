// app.mjs: the page script of the explainer. Wires each demo's view to its section, keeps the
// light/dark toggle, redraws on resize. No mathematics here.
import { hero, initLadder, initSites } from "./view-ladder.mjs";
import { initMeanfield, initWindow } from "./view-meanfield.mjs";
import { initTest } from "./view-test.mjs";
import { initLab } from "./view-lab.mjs";
import { initSoft } from "./view-soft.mjs";
import { initTwo } from "./view-two.mjs";
import { initChain } from "./view-chain.mjs";
import { initFail } from "./view-fail.mjs";
import { DATA } from "./data.mjs";

const docEl = document.documentElement;
const themeBtn = document.getElementById("theme");
function currentDark() {
  const t = docEl.getAttribute("data-theme");
  if (t) return t === "dark";
  return window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches;
}
function syncThemeBtn() { themeBtn.textContent = currentDark() ? "Light" : "Dark"; }
themeBtn.addEventListener("click", () => { docEl.setAttribute("data-theme", currentDark() ? "light" : "dark"); syncThemeBtn(); });
syncThemeBtn();

const sec = (id) => document.getElementById(id);
const draws = [];
draws.push(() => hero(document.querySelector("#v-hero svg")));
draws.push(initLadder(sec("s-ladder")));
draws.push(initSites(sec("s-sites")));
draws.push(initMeanfield(sec("s-meanfield")));
draws.push(initWindow(sec("s-window")));
draws.push(initTest(sec("s-test")));
draws.push(initLab(sec("s-lab")));
draws.push(initSoft(sec("s-soft")));
draws.push(initTwo(sec("s-two")));
draws.push(initChain(sec("s-chain")));
draws.push(initFail(sec("s-fail")));

// the run files behind the page, with the commit each records
{
  const R = DATA.renyi, F = DATA.fluct;
  const items = [
    [DATA.ladder.source, DATA.ladder.commit], [DATA.qutritSearch.source, DATA.qutritSearch.commit],
    [DATA.meanfield.source, DATA.meanfield.commit], [DATA.bosons.source, DATA.bosons.commit],
    [`${R.source} (twocopy, ppt_lp, trial_branch)`, R.revision], [F.source, F.commit], [F.revSource, F.revCommit],
  ];
  sec("foot-data").innerHTML = "Run files embedded: " + items.map(([f, c]) => `<span class="nd">${f}</span> (${c})`).join(", ") + ".";
}

function drawAll() {
  for (const d of draws) {
    try { d(); } catch (e) { console.error(e); }
  }
}
drawAll();
let lastW = window.innerWidth;
window.addEventListener("resize", () => {
  if (Math.abs(window.innerWidth - lastW) < 2) return;
  lastW = window.innerWidth;
  drawAll();
});
if (document.fonts && document.fonts.ready) document.fonts.ready.then(drawAll);
window.manycopy = { drawAll };
