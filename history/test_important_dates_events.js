// node history/test_important_dates_events.js [--compare]   (--compare: also the real history against the last sheet snapshot)
const assert = require('assert');
const fs = require('fs');
const path = require('path');
const { build, checkFeeds, readCsv, COLUMNS } = require('./important_dates_events.js');

const json = p => JSON.parse(fs.readFileSync(path.join(__dirname, '..', p), 'utf8'));
const pd = json('principal_dates_rules.json'), id = json('dashboard/important_dates_rules.json');
const row = (feed, campus, category, start, title, end) => ({ key: feed + start + title, feed, campus, category, start, end_incl: end || start, title, status: 'confirmed' });
const day = d => [d.getFullYear(), d.getMonth() + 1, d.getDate()].map(n => String(n).padStart(2, '0')).join('-');
const noDecisions = Object.assign({}, id, { decisions: {} });
const run = (rows, rules = noDecisions) => build(rows, pd, rules, checkFeeds()).map(r => Object.fromEntries(COLUMNS.map((c, i) => [c, r[i] instanceof Date ? day(r[i]) : r[i]])));

// The page's own wording: an opening and its closing are one period, per teaching period.
let e = run([
  row('au-principal-dates', 'AUS', 'Principal date', '2027-03-01', 'Teaching starts: Semester one (S1-01)'),
  row('au-principal-dates', 'AUS', 'Principal date', '2027-05-28', 'Teaching ends: Semester one (S1-01)'),
]);
assert.strictEqual(e.length, 1);
assert.deepStrictEqual([e[0].start_date, e[0].end_date, e[0].is_period, e[0].milestone, e[0].teaching_period, e[0].theme],
  ['2027-03-01', '2027-05-28', 1, 'Teaching', 'Semester 1', 'Teaching periods']);

// Holidays: the calendar's prefix is not repeated, a closure listed twice is one event, reopening is no closure.
e = run([
  row('non-university-holidays', 'AUS', 'Non-university holiday', '2026-11-03', 'Public holiday (university open): Melbourne Cup Day'),
  row('au-holidays', 'AUS', 'Monash holiday', '2027-01-01', "University closed: New Year's Day"),
  row('au-principal-dates', 'AUS', 'Principal date', '2027-01-01', "University closed: New Year's Day"),
  row('au-holidays', 'AUS', 'Monash holiday', '2026-12-29', 'University closed'),
  row('au-holidays', 'AUS', 'Monash holiday', '2027-01-04', 'University reopens'),
]);
assert.deepStrictEqual(e.map(x => [x.start_date, x.event, x.type, x.milestone]), [
  ['2026-11-03', 'Public holiday (university open): Melbourne Cup Day', 'Public holiday (university open)', 'Public holiday (university open)'],
  ['2026-12-29', 'University closed', 'University closed', 'University closed'],
  ['2027-01-01', "University closed: New Year's Day", 'University closed', 'University closed'],
  ['2027-01-04', 'University reopens', 'Principal date', 'University reopens'],
]);

// A date that moved: the official ICS still holds the old day, the page has the new one.
e = run([
  row('au-principal-dates-ics', 'AUS', 'Principal date', '2026-12-17', 'Results released: Semester two (S2-01)'),
  row('au-principal-dates', 'AUS', 'Principal date', '2026-12-18', 'Results released: Semester two (S2-01)'),
]);
assert.deepStrictEqual(e.map(x => x.start_date), ['2026-12-18']);

console.log('OK: periods, holidays and moved dates');
if (!process.argv.includes('--compare')) process.exit(0);

// Real history: every past Australian event of the last sheet snapshot is there with the same id, theme and dates.
// Openings whose closing the sheet didn't have yet are periods here, so only events that ended are compared.
const events = run(readCsv(fs.readFileSync(path.join(__dirname, 'important_dates_current.csv'), 'utf8')), id);
const byId = new Map(events.map(x => [x.event_id, x]));
assert.strictEqual(byId.size, events.length);
const old = json('dashboard/snapshot/events.json').records.filter(x => x.campuses.includes('AUS') && x.end < '2026-12-01'
  && !x.flags.includes('opening-without-closing'));
const lost = old.filter(x => {
  const m = byId.get(x.id);
  return !m || m.theme !== x.theme || m.milestone !== x.milestone || m.start_date !== x.start || m.end_date !== x.end;
});
assert.ok(old.length > 600);
assert.deepStrictEqual(lost.map(x => x.event), []);
console.log(`OK: ${events.length} events, ${old.length} compared with the sheet`);
