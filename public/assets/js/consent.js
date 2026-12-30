/* Nothing non-essential loads until (a) an ID is set in config.js and (b) the visitor agrees. */
import { config } from "./config.js";

const KEY = "consent-v1";
const needs = {
  analytics: Boolean(config.analytics.ga4Id || config.analytics.gtmId),
  advertising: Boolean(config.ads.enabled && config.ads.adsenseClient),
};

const read = () => { try { return JSON.parse(localStorage.getItem(KEY)); } catch { return null; } };

function addScript(src, attrs = {}) {
  if (document.querySelector(`script[src="${src}"]`)) return;
  const s = Object.assign(document.createElement("script"), { src, async: true });
  Object.entries(attrs).forEach(([k, v]) => s.setAttribute(k, v));
  document.head.append(s);
}

function loadAnalytics() {
  const { ga4Id, gtmId } = config.analytics;
  window.dataLayer = window.dataLayer || [];
  if (gtmId) {
    window.dataLayer.push({ "gtm.start": Date.now(), event: "gtm.js" });
    addScript(`https://www.googletagmanager.com/gtm.js?id=${encodeURIComponent(gtmId)}`);
  }
  if (ga4Id) {
    function gtag() { window.dataLayer.push(arguments); }
    gtag("js", new Date());
    gtag("config", ga4Id);
    addScript(`https://www.googletagmanager.com/gtag/js?id=${encodeURIComponent(ga4Id)}`);
  }
}

function loadAds() {
  const { adsenseClient, slots } = config.ads;
  const targets = [...document.querySelectorAll("[data-ad-slot]")].filter((el) => slots[el.dataset.adSlot]);
  if (!targets.length) return;
  addScript(`https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=${encodeURIComponent(adsenseClient)}`, { crossorigin: "anonymous" });
  targets.forEach((el) => {
    if (el.childElementCount) return;
    const label = Object.assign(document.createElement("p"), { className: "ad-label", textContent: "Advertisement" });
    const ins = Object.assign(document.createElement("ins"), { className: "adsbygoogle" });
    ins.style.display = "block";
    Object.assign(ins.dataset, { adClient: adsenseClient, adSlot: slots[el.dataset.adSlot], adFormat: "auto", fullWidthResponsive: "true" });
    el.append(label, ins);
    el.hidden = false;
    (window.adsbygoogle = window.adsbygoogle || []).push({});
  });
}

function apply(choice) {
  if (needs.analytics && choice.analytics) loadAnalytics();
  if (needs.advertising && choice.advertising) loadAds();
}

function showBanner() {
  document.querySelector(".consent")?.remove();
  const current = read() || {};
  const box = document.createElement("section");
  box.className = "consent";
  box.setAttribute("aria-label", "Privacy choices");
  const options = Object.keys(needs).filter((k) => needs[k]);
  box.innerHTML = options.length
    ? `<h2>Your privacy choices</h2><p>Optional technologies stay off unless you allow them. <a href="/privacy-policy/">Privacy Policy</a></p>
       ${options.map((k) => `<label><input type="checkbox" name="${k}" ${current[k] ? "checked" : ""}> ${k[0].toUpperCase() + k.slice(1)}</label>`).join("")}
       <div class="actions"><button type="button" class="btn" data-c="save">Save choices</button><button type="button" class="btn" data-c="none">Reject all</button><button type="button" class="btn" data-c="all">Accept all</button></div>`
    : `<h2>Privacy choices</h2><p>No analytics or advertising services are active, so there is nothing to opt into. Only your theme preference is saved on this device.</p><button type="button" class="btn" data-c="close">Close</button>`;
  box.addEventListener("click", (e) => {
    const action = e.target.dataset?.c;
    if (!action) return;
    if (action !== "close") {
      const choice = {};
      options.forEach((k) => { choice[k] = action === "all" || (action === "save" && box.querySelector(`[name="${k}"]`).checked); });
      try { localStorage.setItem(KEY, JSON.stringify(choice)); } catch { /* ignore */ }
      const revoked = options.some((k) => current[k] && !choice[k]);
      if (revoked) location.reload(); else apply(choice);
    }
    box.remove();
  });
  document.body.append(box);
}

export function initConsent() {
  document.querySelectorAll("[data-privacy-choices]").forEach((b) => b.addEventListener("click", showBanner));
  if (!needs.analytics && !needs.advertising) return;
  const saved = read();
  if (saved) apply(saved); else showBanner();
}
