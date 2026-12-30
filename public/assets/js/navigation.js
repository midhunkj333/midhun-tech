export function initNavigation() {
  const header = document.querySelector(".site-header");
  const onScroll = () => header?.classList.toggle("is-scrolled", window.scrollY > 8);
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  // Mobile drawer: a native <dialog> gives focus trapping, Escape to close and focus return.
  const drawer = document.getElementById("drawer");
  const open = document.querySelector(".menu-btn");
  if (!drawer || !open) return;
  open.addEventListener("click", () => { drawer.showModal(); open.setAttribute("aria-expanded", "true"); });
  drawer.addEventListener("close", () => open.setAttribute("aria-expanded", "false"));
  drawer.addEventListener("click", (e) => {
    if (e.target === drawer || e.target.closest("a, .drawer-close")) drawer.close();
  });
  matchMedia("(min-width: 1041px)").addEventListener("change", (e) => { if (e.matches && drawer.open) drawer.close(); });
}
