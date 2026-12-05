/* Runs synchronously in <head>, before first paint:
   - applies the saved colour theme (light by default) so there is no flash
   - flags that JS is on so reveal animations can start hidden */
(function () {
  var root = document.documentElement;
  var theme = "light";
  try {
    var saved = window.localStorage.getItem("99c-theme");
    if (saved === "light" || saved === "dark") theme = saved;
  } catch (e) { /* storage blocked: use default */ }
  root.classList.add("js", "theme-" + theme);
})();
