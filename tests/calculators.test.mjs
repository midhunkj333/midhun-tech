// Run with: node --test tests/*.test.mjs
import test from "node:test";
import assert from "node:assert/strict";
import * as c from "../public/assets/js/calculators.js";
const d = c.parseDate;
const close = (a, b, t = 0.01) => assert.ok(Math.abs(a - b) < t, `${a} != ${b}`);

test("EMI", () => {
  const r = c.emi(1000000, 8.5, 240);
  close(r.payment, 8678.23);
  close(r.total - r.interest, 1000000);
  close(r.years.reduce((s, y) => s + y.principal, 0), 1000000);
  close(r.years.at(-1).balance, 0);
  close(c.emi(1200, 0, 12).payment, 100);
  assert.throws(() => c.emi(0, 5, 12), RangeError);
});
test("age, including leap day and month ends", () => {
  let r = c.age(d("2000-02-29"), d("2026-12-30"));
  assert.deepEqual([r.years, r.months, r.days], [26, 10, 1]);
  assert.equal(r.next.toISOString().slice(0, 10), "2027-02-28");
  r = c.age(d("1990-12-30"), d("2026-12-30"));
  assert.deepEqual([r.years, r.daysToNext], [36, 0]);
  r = c.calendarDiff(d("2026-01-31"), d("2026-03-01"));
  assert.deepEqual([r.months, r.days], [1, 1]);
  assert.throws(() => c.age(d("2030-01-01"), d("2026-01-01")), RangeError);
});
test("dates", () => {
  assert.equal(d("2026-02-30"), null);
  const r = c.dateDifference(d("2026-03-01"), d("2026-03-15"));
  assert.deepEqual([r.totalDays, r.weekdays, r.weekendDays], [14, 10, 4]);
  assert.equal(c.dateDifference(d("2026-03-02"), d("2026-03-01"), true).totalDays, 2);
  assert.equal(c.shiftDate(d("2028-02-28"), 1).toISOString().slice(0, 10), "2028-02-29");
});
test("percentages", () => {
  assert.equal(c.percentOf(15, 200), 30);
  assert.equal(c.percentChange(80, 100), 25);
  assert.equal(c.percentChange(-100, -50), 50);
  assert.equal(c.percentDifference(40, 60), 40);
  assert.throws(() => c.percentChange(0, 5), RangeError);
});
test("text counts", () => {
  const s = c.textStats("Hello world. Is it 3.5 now?\n\nYes!");
  assert.deepEqual([s.words, s.sentences, s.paragraphs], [7, 3, 2]);
  assert.equal(c.textStats("   ").words, 0);
  assert.equal(c.textStats("👨‍👩‍👧").characters, 1);
});
