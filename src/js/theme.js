// Modified from the upstream project (Apache-2.0); see NOTICE.
// Runs before first paint (loaded synchronously in <head>) so the theme never flashes.
(function () {
  var theme = null;
  try { theme = localStorage.getItem("theme"); } catch (e) { /* storage blocked: follow the system */ }
  // A pinned choice wins. Otherwise follow the system, and use dark when it gives no answer.
  if (theme !== "light" && theme !== "dark") {
    theme = window.matchMedia && window.matchMedia("(prefers-color-scheme: light)").matches ? "light" : "dark";
  }
  document.documentElement.setAttribute("data-theme", theme);
  // Animations that start hidden are scoped to .js, so without JavaScript everything is visible.
  document.documentElement.classList.add("js");
})();
