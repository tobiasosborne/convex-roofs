/* Light or dark: follow the system unless the reader chose; the choice is kept in localStorage
   (inside try/catch: some browsers refuse it). Without scripts the page follows the system. */
(function () {
  var root = document.documentElement, key = "roofs-theme";
  try { var saved = localStorage.getItem(key); if (saved === "light" || saved === "dark") root.setAttribute("data-theme", saved); } catch (e) {}
  function dark() {
    var t = root.getAttribute("data-theme");
    return t ? t === "dark" : window.matchMedia("(prefers-color-scheme: dark)").matches;
  }
  function label(b) { var d = dark(); b.textContent = d ? "Light" : "Dark"; b.setAttribute("aria-label", d ? "Switch to the light theme" : "Switch to the dark theme"); }
  document.addEventListener("DOMContentLoaded", function () {
    var b = document.querySelector(".theme-toggle");
    if (!b) return;
    b.hidden = false; label(b);
    b.addEventListener("click", function () {
      var next = dark() ? "light" : "dark";
      root.setAttribute("data-theme", next);
      try { localStorage.setItem(key, next); } catch (e) {}
      label(b);
    });
  });
})();
