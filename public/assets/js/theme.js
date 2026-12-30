export function initTheme() {
  const root = document.documentElement;
  const buttons = document.querySelectorAll(".theme-toggle");
  const sync = () => {
    const light = root.dataset.theme === "light";
    buttons.forEach((b) => b.setAttribute("aria-label", light ? "Switch to dark theme" : "Switch to light theme"));
    document.querySelector('meta[name="theme-color"]')?.setAttribute("content", light ? "#f7f9fd" : "#080d19");
  };
  buttons.forEach((b) => b.addEventListener("click", () => {
    root.dataset.theme = root.dataset.theme === "light" ? "dark" : "light";
    try { localStorage.setItem("theme", root.dataset.theme); } catch { /* storage blocked: theme lasts for this page */ }
    sync();
  }));
  window.addEventListener("storage", (e) => {
    if (e.key === "theme" && e.newValue) { root.dataset.theme = e.newValue === "light" ? "light" : "dark"; sync(); }
  });
  sync();
}
