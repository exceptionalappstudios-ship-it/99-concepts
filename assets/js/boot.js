/* Runs synchronously in <head>, before first paint:
   - applies the visitor's device colour theme (light or dark) so there is no flash
   - flags that JS is on so reveal animations can start hidden */
(function () {
  var root = document.documentElement;
  var dark = false;
  try {
    dark = window.matchMedia("(prefers-color-scheme: dark)").matches;
    /* The header used to have a theme switch; forget any old saved choice so the device setting wins */
    window.localStorage.removeItem("99c-theme");
  } catch (e) { /* matchMedia or storage unavailable: use light */ }
  root.classList.add("js", "theme-" + (dark ? "dark" : "light"));
})();
