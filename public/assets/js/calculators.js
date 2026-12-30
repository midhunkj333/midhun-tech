/* Pure calculation logic. No DOM access, so it can be unit tested in Node. */
const DAY = 86400000;

export function emi(principal, annualRate, months) {
  if (!(principal > 0) || !(annualRate >= 0) || !(months >= 1) || !Number.isInteger(months)) throw new RangeError("Invalid loan values");
  const r = annualRate / 1200;
  const payment = r === 0 ? principal / months : (principal * r) / (1 - Math.pow(1 + r, -months));
  let balance = principal;
  const years = [];
  for (let m = 1; m <= months; m++) {
    const interest = balance * r;
    const repaid = m === months ? balance : payment - interest;
    balance -= repaid;
    const y = Math.ceil(m / 12) - 1;
    years[y] ||= { year: y + 1, principal: 0, interest: 0, balance: 0 };
    years[y].principal += repaid;
    years[y].interest += interest;
    years[y].balance = Math.max(0, balance);
  }
  const total = payment * months;
  return { payment, total, interest: total - principal, years };
}

/* Dates are handled as UTC midnight so daylight saving never shifts a day. */
export function parseDate(value) {
  const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(value || "");
  if (!m) return null;
  const [y, mo, d] = [Number(m[1]), Number(m[2]) - 1, Number(m[3])];
  const date = makeDate(y, mo, d);
  return y >= 1 && date.getUTCMonth() === mo && date.getUTCDate() === d ? date : null;
}
function makeDate(y, mo, d) {
  const date = new Date(Date.UTC(2000, 0, 1));
  date.setUTCFullYear(y, mo, d);
  return date;
}
const lastDay = (y, mo) => makeDate(y, mo + 1, 0).getUTCDate();
function addMonths(date, n) {
  const total = date.getUTCFullYear() * 12 + date.getUTCMonth() + n;
  const y = Math.floor(total / 12), mo = total - y * 12;
  return makeDate(y, mo, Math.min(date.getUTCDate(), lastDay(y, mo)));
}
export const daysBetween = (a, b) => Math.round((b - a) / DAY);

/* Whole years, months and days from a to b (a <= b). Month ends are clamped (31 Jan + 1 month = end of Feb). */
export function calendarDiff(a, b) {
  let months = (b.getUTCFullYear() - a.getUTCFullYear()) * 12 + b.getUTCMonth() - a.getUTCMonth();
  if (addMonths(a, months) > b) months -= 1;
  return { years: Math.floor(months / 12), months: months % 12, days: daysBetween(addMonths(a, months), b) };
}

export function age(birth, today) {
  if (birth > today) throw new RangeError("Date of birth is in the future");
  const birthdayIn = (y) => makeDate(y, birth.getUTCMonth(), Math.min(birth.getUTCDate(), lastDay(y, birth.getUTCMonth())));
  let next = birthdayIn(today.getUTCFullYear());
  if (next < today) next = birthdayIn(today.getUTCFullYear() + 1);
  return { ...calendarDiff(birth, today), totalDays: daysBetween(birth, today), next, daysToNext: daysBetween(today, next) };
}

export function dateDifference(a, b, includeEnd = false) {
  const [start, end] = a <= b ? [a, b] : [b, a];
  const last = includeEnd ? new Date(end.getTime() + DAY) : end;
  const days = daysBetween(start, last);
  let weekdays = Math.floor(days / 7) * 5;
  for (let i = 0; i < days % 7; i++) {
    const dow = new Date(start.getTime() + i * DAY).getUTCDay();
    if (dow !== 0 && dow !== 6) weekdays += 1;
  }
  return { ...calendarDiff(start, last), totalDays: days, weeks: Math.floor(days / 7), extraDays: days % 7, weekdays, weekendDays: days - weekdays };
}

export function shiftDate(date, days) {
  const result = new Date(date.getTime() + days * DAY);
  const y = result.getUTCFullYear();
  if (!(y >= 1 && y <= 9999)) throw new RangeError("Result is outside the supported years");
  return result;
}

export const percentOf = (pct, value) => (pct / 100) * value;
export function percentChange(from, to) {
  if (from === 0) throw new RangeError("Percentage change from zero is undefined");
  return ((to - from) / Math.abs(from)) * 100;
}
export function percentDifference(a, b) {
  const mean = (Math.abs(a) + Math.abs(b)) / 2;
  if (mean === 0) throw new RangeError("Percentage difference of two zeros is undefined");
  return (Math.abs(a - b) / mean) * 100;
}

export function textStats(text, wordsPerMinute = 200) {
  const trimmed = text.trim();
  const words = trimmed ? trimmed.split(/\s+/).filter((w) => /[\p{L}\p{N}]/u.test(w)).length : 0;
  const graphemes = typeof Intl !== "undefined" && Intl.Segmenter
    ? [...new Intl.Segmenter().segment(text)].map((s) => s.segment) : [...text];
  const sentences = trimmed ? trimmed.split(/(?:[.!?…।]+["'”’)\]]*(?=\s|$))|\n+/).filter((s) => /[\p{L}\p{N}]/u.test(s)).length : 0;
  return {
    characters: graphemes.length,
    noSpaces: graphemes.filter((c) => !/^\s+$/.test(c)).length,
    words,
    sentences,
    paragraphs: trimmed ? trimmed.split(/\n\s*\n/).filter((p) => p.trim()).length : 0,
    seconds: Math.round((words / wordsPerMinute) * 60),
  };
}
