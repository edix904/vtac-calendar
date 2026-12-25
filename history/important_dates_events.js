// node history/important_dates_events.js
// history/important_dates_current.csv (one row per campus and source) -> history/important_dates_events.csv:
// every event once, with theme, type, milestone, teaching period and campus flags, and an opening and its
// closing as one period. Same rules and columns as the Calendar Dashboard's Important_Dates tab (it runs
// dashboard/ImportantDates.js), but from the full history, so it needs no Google Sheet. The lakehouse
// loads it as Bronze.important_dates.
const fs = require('fs');
const path = require('path');
const vm = require('vm');

process.env.TZ = 'Australia/Melbourne';
const ROOT = path.join(__dirname, '..');
const OUT = path.join(__dirname, 'important_dates_events.csv');
const HOLIDAY_PREFIX = /^(?:Public holiday \(university open\)|University closed|University holiday):\s*/i;
const COLUMNS = [
  'event_id', 'start_date', 'end_date', 'days', 'theme', 'event', 'type', 'milestone', 'is_period', 'teaching_period',
  'start_time', 'end_time', 'is_aus', 'is_my', 'is_id', 'is_shared', 'campuses', 'aus_title', 'my_title', 'id_title',
  'source_calendars', 'review_note',
];

function dashboard() {
  const ctx = vm.createContext({
    console, Date, TZ: process.env.TZ,
    Utilities: {
      formatDate: d => [d.getFullYear(), d.getMonth() + 1, d.getDate()].map(n => String(n).padStart(2, '0')).join('-'),
      DigestAlgorithm: { MD5: 'md5' },
      computeDigest: (_, s) => [...require('crypto').createHash('md5').update(s).digest()],
    },
  });
  ['Normalise.js', 'PrincipalDates.js', 'ImportantDates.js'].forEach(f =>
    vm.runInContext(fs.readFileSync(path.join(ROOT, 'dashboard', f), 'utf8'), ctx, { filename: f }));
  return ctx;
}

function readCsv(text) {
  const rows = [];
  let row = [], cell = '', quoted = false;
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (quoted) {
      if (c !== '"') cell += c;
      else if (text[i + 1] === '"') { cell += '"'; i++; } else quoted = false;
    } else if (c === '"') quoted = true;
    else if (c === ',') { row.push(cell); cell = ''; }
    else if (c === '\n') { row.push(cell.replace(/\r$/, '')); rows.push(row); row = []; cell = ''; }
    else cell += c;
  }
  if (cell || row.length) { row.push(cell); rows.push(row); }
  const head = rows.shift();
  return rows.map(r => Object.fromEntries(head.map((h, i) => [h, r[i] || ''])));
}

const writeCsv = rows => [COLUMNS].concat(rows).map(r => r.map(v => {
  const s = v instanceof Date ? [v.getFullYear(), v.getMonth() + 1, v.getDate()].map(n => String(n).padStart(2, '0')).join('-') : String(v);
  return /[",\r\n]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s;
}).join(',')).join('\n') + '\n';

const checkFeeds = () => JSON.parse(fs.readFileSync(path.join(__dirname, 'feeds.json'), 'utf8')).feeds.filter(f => f.role === 'check').map(f => f.id);

/** One history row as the dashboard's listing, or null when it is not an important date. */
function listing(ctx, r, rules) {
  let category = r.category, title = r.title, n = null;
  if (category === 'Monash holiday' || category === 'Non-university holiday') {
    title = title.replace(HOLIDAY_PREFIX, '');
    // Not a named holiday: "University reopens" is an open day, and a bare "University closed" needs no prefix.
    if (/^University (?:reopens|closed)/i.test(title)) category = 'Principal date';
  }
  if (category === 'Principal date') n = ctx.pdNormalise_(title, rules, {});
  const fields = {
    'Category': category, 'Start Date': ctx.idDate_(r.start), 'End Date (incl.)': ctx.idDate_(r.end_incl), 'Status': r.status,
    'Title': title, 'Calendar': r.feed, 'Campus': r.campus, 'Milestone': n ? (n.exclude ? 'Excluded' : n.milestone) : '',
    'Normalised Title': n ? n.title : '', 'Milestone Time': n ? n.time : '', 'Teaching Period': n ? n.periodNames : '',
    'Period Codes': n ? n.periodCodes : '', 'Classified': n ? n.classified : '',
  };
  const names = Object.keys(fields);
  return ctx.idItem_(Object.values(fields), Object.fromEntries(names.map((h, i) => [h, i])));
}

/**
 * History rows -> the event rows of COLUMNS. checkFeeds only check another feed (feeds.json role "check"): the page
 * is right where they differ, and they keep the old day of a date that moved.
 */
function build(rows, principalRules, eventRules, checkFeeds = []) {
  const ctx = dashboard();
  const rules = ctx.pdCompileRules_(principalRules);
  const items = rows.filter(r => !checkFeeds.includes(r.feed)).map(r => listing(ctx, r, rules)).filter(Boolean);
  return Array.from(ctx.idBuild_(items, ctx.idCompileRules_(eventRules), null).events, e => Array.from(ctx.idSheetRow_(e)));
}

if (require.main === module) {
  const read = p => fs.readFileSync(path.join(ROOT, p), 'utf8');
  const events = build(readCsv(read('history/important_dates_current.csv')),
    JSON.parse(read('principal_dates_rules.json')), JSON.parse(read('dashboard/important_dates_rules.json')),
    checkFeeds());
  const ids = new Set(events.map(e => e[0]));
  if (!events.length || ids.size !== events.length) throw new Error(`${events.length} events, ${ids.size} ids: every event needs its own id`);
  fs.writeFileSync(OUT, writeCsv(events));
  console.log(`${events.length} events written to ${path.relative(ROOT, OUT)}`);
}

module.exports = { build, checkFeeds, readCsv, COLUMNS };
