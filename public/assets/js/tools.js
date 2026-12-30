/* Tool interfaces. Each page has <... data-tool="name">; calculation lives in calculators.js. */
import * as calc from "./calculators.js";
import { setStatus } from "./content.js";

const $ = (id) => document.getElementById(id);
const num = (id) => { const v = $(id).value.trim(); return v === "" ? NaN : Number(v); };
const fmt = (n, digits = 2) => {
  if (!Number.isFinite(n)) return "–";
  return new Intl.NumberFormat("en-IN", { maximumFractionDigits: digits }).format(n === 0 ? 0 : n);
};
const plural = (n, word) => `${fmt(n, 0)} ${word}${n === 1 ? "" : "s"}`;
const longDate = (d) => new Intl.DateTimeFormat("en-GB", { weekday: "long", day: "numeric", month: "long", year: "numeric", timeZone: "UTC" }).format(d);
const todayISO = () => { const d = new Date(); return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`; };
const set = (id, value) => { $(id).textContent = value; };

function invalid(ids, statusId, message) {
  ids.forEach((id) => $(id).setAttribute("aria-invalid", "true"));
  setStatus($(statusId), message, "error");
}
function clearInvalid(form, statusId) {
  form.querySelectorAll("[aria-invalid]").forEach((el) => el.removeAttribute("aria-invalid"));
  setStatus($(statusId), "");
}
function onSubmit(formId, statusId, resultId, handler) {
  const form = $(formId);
  form.addEventListener("submit", (e) => {
    e.preventDefault();
    clearInvalid(form, statusId);
    $(resultId).hidden = true;
    try { if (handler() !== false) $(resultId).hidden = false; }
    catch (err) { setStatus($(statusId), err instanceof RangeError ? err.message + "." : "Those values could not be calculated.", "error"); }
  });
}

const tools = {
  emi() {
    onSubmit("emi-form", "emi-status", "emi-result", () => {
      const p = num("principal"), rate = num("rate"), tenure = num("tenure");
      const months = Math.round($("unit").value === "years" ? tenure * 12 : tenure);
      const bad = [];
      if (!(p > 0 && p <= 1e12)) bad.push("principal");
      if (!(rate >= 0 && rate <= 100)) bad.push("rate");
      if (!(months >= 1 && months <= 600)) bad.push("tenure");
      if (bad.length) { invalid(bad, "emi-status", "Enter a loan amount above 0, a rate from 0 to 100, and a tenure of 1 to 600 months."); return false; }
      const r = calc.emi(p, rate, months);
      set("emi-monthly", fmt(r.payment));
      set("emi-interest", fmt(r.interest));
      set("emi-total", fmt(r.total));
      const share = (p / r.total) * 100;
      $("emi-bar-principal").setAttribute("width", share);
      set("emi-split", `Principal ${fmt(share, 1)}% · Interest ${fmt(100 - share, 1)}% of ${plural(months, "monthly payment")}`);
      $("emi-rows").replaceChildren(...r.years.map((y) => {
        const tr = document.createElement("tr");
        [y.year, fmt(y.principal), fmt(y.interest), fmt(y.balance)].forEach((v) => tr.insertCell().textContent = v);
        return tr;
      }));
    });
  },

  age() {
    $("dob").max = todayISO();
    onSubmit("age-form", "age-status", "age-result", () => {
      const dob = calc.parseDate($("dob").value);
      if (!dob) { invalid(["dob"], "age-status", "Choose your date of birth."); return false; }
      const r = calc.age(dob, calc.parseDate(todayISO()));
      set("age-main", `${plural(r.years, "year")}, ${plural(r.months, "month")}, ${plural(r.days, "day")}`);
      set("age-days", fmt(r.totalDays, 0));
      set("age-countdown", r.daysToNext === 0 ? "Today. Happy birthday!" : plural(r.daysToNext, "day"));
      set("age-next", longDate(r.next));
    });
  },

  percentage() {
    const bind = (name, ids, compute) => onSubmit(`${name}-form`, `${name}-status`, `${name}-result`, () => {
      const values = ids.map(num);
      const bad = ids.filter((_, i) => !Number.isFinite(values[i]));
      if (bad.length) { invalid(bad, `${name}-status`, "Enter a number in both fields."); return false; }
      set(`${name}-result`, compute(...values));
    });
    bind("of", ["of-pct", "of-value"], (p, v) => `${fmt(p, 6)}% of ${fmt(v, 6)} = ${fmt(calc.percentOf(p, v), 6)}`);
    bind("change", ["change-from", "change-to"], (a, b) => {
      const c = calc.percentChange(a, b);
      return c === 0 ? "No change (0%)" : `${fmt(Math.abs(c), 4)}% ${c > 0 ? "increase" : "decrease"}`;
    });
    bind("diff", ["diff-a", "diff-b"], (a, b) => `${fmt(calc.percentDifference(a, b), 4)}% difference`);
  },

  date() {
    $("start").value = $("base").value = todayISO();
    onSubmit("diff-form", "diff-status", "diff-result", () => {
      const a = calc.parseDate($("start").value), b = calc.parseDate($("end").value);
      if (!a || !b) { invalid([!a && "start", !b && "end"].filter(Boolean), "diff-status", "Choose both dates."); return false; }
      const r = calc.dateDifference(a, b, $("include-end").checked);
      set("diff-days", plural(r.totalDays, "day"));
      set("diff-calendar", `${plural(r.years, "year")}, ${plural(r.months, "month")}, ${plural(r.days, "day")}`);
      set("diff-weeks", `${plural(r.weeks, "week")}, ${plural(r.extraDays, "day")}`);
      set("diff-weekdays", fmt(r.weekdays, 0));
      set("diff-weekends", fmt(r.weekendDays, 0));
    });
    onSubmit("shift-form", "shift-status", "shift-result", () => {
      const base = calc.parseDate($("base").value), n = num("amount");
      if (!base || !Number.isInteger(n) || n < 0 || n > 3650000) {
        invalid([!base ? "base" : "amount"], "shift-status", "Choose a date and a whole number of days, 0 or more."); return false;
      }
      set("shift-result", longDate(calc.shiftDate(base, $("direction").value === "subtract" ? -n : n)));
    });
  },

  text() {
    const area = $("text-input");
    const update = () => {
      const s = calc.textStats(area.value);
      ["characters", "noSpaces", "words", "sentences", "paragraphs"].forEach((k) => set(`t-${k}`, fmt(s[k], 0)));
      set("t-time", s.seconds < 60 ? `${s.seconds} sec` : `${Math.floor(s.seconds / 60)} min ${s.seconds % 60} sec`);
    };
    area.addEventListener("input", update);
    $("text-copy").addEventListener("click", async () => {
      if (!area.value) return setStatus($("text-status"), "There is no text to copy.", "error");
      try { await navigator.clipboard.writeText(area.value); setStatus($("text-status"), "Text copied.", "ok"); }
      catch { area.select(); setStatus($("text-status"), "Copying is blocked here. The text is selected so you can copy it manually.", "error"); }
    });
    $("text-clear").addEventListener("click", () => { area.value = ""; update(); setStatus($("text-status"), ""); area.focus(); });
    update();
  },

  qr() {
    const canvas = $("qr-canvas");
    let modulePromise;
    const form = $("qr-form");
    form.addEventListener("input", () => { $("qr-result").hidden = true; });
    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      clearInvalid(form, "qr-status");
      $("qr-result").hidden = true;
      const text = $("qr-text").value;
      if (!text.trim()) return invalid(["qr-text"], "qr-status", "Enter some text or a URL first.");
      try {
        modulePromise ||= import("./vendor/qrcode.js");
        const { QRCode, QRErrorCorrectLevel } = await modulePromise;
        const qr = new QRCode(0, QRErrorCorrectLevel[$("qr-level").value]);
        qr.addData(text);
        qr.make();
        const count = qr.getModuleCount(), quiet = 4;
        const scale = Math.max(2, Math.floor(Number($("qr-size").value) / (count + quiet * 2)));
        canvas.width = canvas.height = (count + quiet * 2) * scale;
        const ctx = canvas.getContext("2d");
        ctx.fillStyle = "#fff";
        ctx.fillRect(0, 0, canvas.width, canvas.height);
        ctx.fillStyle = "#000";
        for (let r = 0; r < count; r++) for (let c = 0; c < count; c++) {
          if (qr.isDark(r, c)) ctx.fillRect((c + quiet) * scale, (r + quiet) * scale, scale, scale);
        }
        $("qr-download").href = canvas.toDataURL("image/png");
        $("qr-result").hidden = false;
        setStatus($("qr-status"), "QR code ready. Scan it once before printing or sharing.", "ok");
      } catch {
        invalid(["qr-text"], "qr-status", "That is too long for a QR code. Shorten it or choose a lower error correction level.");
      }
    });
  },
};

export function initTool() {
  const name = document.querySelector("[data-tool]").dataset.tool;
  tools[name]?.();
}
