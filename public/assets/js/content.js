/* Page behaviour driven by configuration and markup: placeholders, forms, filters, sharing. */
import { config } from "./config.js";

const EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

export function setStatus(el, message, state = "") {
  if (!el) return;
  el.textContent = message;
  el.dataset.state = state;
}

function applyConfig() {
  const { email } = config.contact;
  if (email) {
    document.querySelectorAll("[data-email]").forEach((el) => {
      const a = document.createElement("a");
      a.href = `mailto:${email}`;
      a.textContent = email;
      el.replaceChildren(a);
    });
  }
}

function initNewsletter() {
  document.querySelectorAll("form[data-newsletter]").forEach((form) => {
    const input = form.querySelector("input[type=email]");
    const status = form.parentElement.querySelector(".form-status");
    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      const value = input.value.trim();
      const valid = EMAIL.test(value);
      input.setAttribute("aria-invalid", String(!valid));
      if (!valid) return setStatus(status, "Enter a valid email address, like name@example.com.", "error");
      const { endpoint } = config.newsletter;
      if (!endpoint) return setStatus(status, "You have not been subscribed. The newsletter is not connected yet, and your address was not sent or saved.", "error");
      try {
        const res = await fetch(endpoint, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ email: value }) });
        if (!res.ok) throw new Error(res.status);
        form.reset();
        setStatus(status, "Request received. Check your inbox to confirm.", "ok");
      } catch {
        setStatus(status, "Subscription failed. Please try again later.", "error");
      }
    });
  });
}

function initContact() {
  const form = document.getElementById("contact-form");
  if (!form) return;
  const type = new URLSearchParams(location.search).get("type");
  if (type && [...form.elements.type.options].some((o) => o.value === type)) form.elements.type.value = type;
  const status = document.getElementById("contact-status");
  form.addEventListener("submit", (e) => {
    e.preventDefault();
    let firstBad = null;
    ["name", "email", "message"].forEach((n) => {
      const f = form.elements[n];
      const bad = !f.value.trim() || (n === "email" && !EMAIL.test(f.value.trim()));
      f.setAttribute("aria-invalid", String(bad));
      if (bad) firstBad = firstBad || f;
    });
    if (firstBad) { firstBad.focus(); return setStatus(status, "Fill in your name, a valid email and a message.", "error"); }
    const { email } = config.contact;
    if (!email) return setStatus(status, "Nothing was sent. A contact email has not been configured yet, and this form does not store messages.", "error");
    const d = new FormData(form);
    const subject = `[${form.elements.type.selectedOptions[0].text}] from ${d.get("name")}`;
    const body = `${d.get("message")}\n\n${d.get("name")}\n${d.get("email")}`;
    location.href = `mailto:${email}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
    setStatus(status, "Opening your email app. The message is only sent once you press send there.", "ok");
  });
}

/* Generic filtering: [data-filter-root] holds controls ([data-filter=key]) and items ([data-item]). */
function initFilters() {
  document.querySelectorAll("[data-filter-root]").forEach((root) => {
    const controls = [...root.querySelectorAll("[data-filter]")];
    const items = [...root.querySelectorAll("[data-item]")];
    const count = root.querySelector("[data-count]");
    const pager = root.querySelector(".pager");
    const size = Number(root.dataset.pageSize) || Infinity;
    let page = 1;
    const render = () => {
      const matches = items.filter((item) => controls.every((c) => {
        const q = c.value.trim().toLowerCase();
        if (!q) return true;
        if (c.dataset.filter === "search") return item.textContent.toLowerCase().includes(q);
        return (item.dataset[c.dataset.filter] || "").toLowerCase().split("|").includes(q);
      }));
      const pages = Math.max(1, Math.ceil(matches.length / size));
      page = Math.min(page, pages);
      items.forEach((i) => { i.hidden = true; });
      matches.slice((page - 1) * (size === Infinity ? 0 : size), size === Infinity ? undefined : page * size).forEach((i) => { i.hidden = false; });
      if (count) count.textContent = matches.length ? `${matches.length} shown` : "Nothing matches. Try another search or filter.";
      if (pager) {
        pager.hidden = pages < 2;
        pager.querySelector("span").textContent = `Page ${page} of ${pages}`;
        pager.querySelector("[data-prev]").disabled = page === 1;
        pager.querySelector("[data-next]").disabled = page === pages;
      }
    };
    controls.forEach((c) => c.addEventListener("input", () => { page = 1; render(); }));
    pager?.addEventListener("click", (e) => {
      if (e.target.matches("[data-prev]")) page -= 1;
      else if (e.target.matches("[data-next]")) page += 1;
      else return;
      render();
      root.scrollIntoView();
    });
    const q = new URLSearchParams(location.search);
    controls.forEach((c) => { const v = q.get(c.dataset.filter === "search" ? "q" : c.dataset.filter); if (v) c.value = v; });
    render();
  });
}

function initShare() {
  const box = document.querySelector("[data-share]");
  if (!box) return;
  const url = encodeURIComponent(document.querySelector('link[rel="canonical"]')?.href || location.href);
  const title = encodeURIComponent(document.querySelector("h1").textContent);
  const links = {
    X: `https://twitter.com/intent/tweet?url=${url}&text=${title}`,
    LinkedIn: `https://www.linkedin.com/sharing/share-offsite/?url=${url}`,
    WhatsApp: `https://wa.me/?text=${title}%20${url}`,
  };
  Object.entries(links).forEach(([name, href]) => {
    const a = Object.assign(document.createElement("a"), { className: "btn", href, textContent: name, target: "_blank", rel: "noopener noreferrer" });
    box.append(a);
  });
  const copy = Object.assign(document.createElement("button"), { className: "btn", type: "button", textContent: "Copy link" });
  copy.addEventListener("click", async () => {
    try { await navigator.clipboard.writeText(decodeURIComponent(url)); copy.textContent = "Link copied"; }
    catch { copy.textContent = "Copy failed"; }
  });
  box.append(copy);
}

export function initContent() {
  applyConfig();
  initNewsletter();
  initContact();
  initFilters();
  initShare();
  document.querySelectorAll("[data-year]").forEach((el) => { el.textContent = new Date().getFullYear(); });
}
