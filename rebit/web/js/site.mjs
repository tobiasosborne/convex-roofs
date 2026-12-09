// site.mjs: the one script of the front page (rebit/web/site.html): the light/dark switch in the masthead.
// The page follows the reader's system setting until the button is pressed; then data-theme on <html> decides.
const root = document.documentElement;
const btn = document.getElementById("theme");
const darkMQ = matchMedia("(prefers-color-scheme: dark)");
const isDark = () => (root.dataset.theme ? root.dataset.theme === "dark" : darkMQ.matches);
const sync = () => { btn.textContent = isDark() ? "Light" : "Dark"; };
btn.addEventListener("click", () => { root.dataset.theme = isDark() ? "light" : "dark"; sync(); });
darkMQ.addEventListener("change", sync);
sync();
