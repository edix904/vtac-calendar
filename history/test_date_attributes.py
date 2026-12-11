import json
import os
import re
import shutil
import subprocess
import sys
import unittest
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import date_attributes as da  # noqa: E402

ROOT = os.path.dirname(HERE)


def row(feed, campus, start, title, end=None):
    return {"feed": feed, "campus": campus, "start": start, "end_incl": end or start, "title": title, "description": ""}


AU = "au-principal-dates"
ROWS = [
    row(AU, "AUS", "2026-02-23", "Orientation starts: Semester 1 (S1-01)"),
    row(AU, "AUS", "2026-03-02", "Teaching starts: Semester one (S1-01), full-year (FY-01)"),
    row(AU, "AUS", "2026-03-31", "Census date: Semester one (S1-01). Last day to withdraw from units without incurring fees."),
    row(AU, "AUS", "2026-04-06", "Mid-semester break starts: Semester one (S1-01)"),
    row(AU, "AUS", "2026-04-10", "Mid-semester break ends: Semester one (S1-01)"),
    row(AU, "AUS", "2026-05-29", "Teaching ends: Semester one (S1-01). Last day to withdraw from units"),
    row(AU, "AUS", "2026-06-01", "Swot vac starts: Semester one (S1-01)"),
    row(AU, "AUS", "2026-06-05", "Swot vac ends: Semester one (S1-01)"),
    row(AU, "AUS", "2026-06-08", "Final assessments start: Semester one (S1-01)"),
    row(AU, "AUS", "2026-06-26", "Final assessments end: Semester one (S1-01)"),
    row(AU, "AUS", "2026-07-13", "Results released: Semester one (S1-01)"),
    row(AU, "AUS", "2026-07-14", "Results released: Trimester 2 (T2-58)"),
    row(AU, "AUS", "2026-04-03", "University closed: Good Friday"),
    row(AU, "AUS", "2026-12-23", "University closed: Reopens Monday 4 January 2027"),
    row("university-holidays", "AUS", "2026-04-07", "Easter Tuesday"),
    row("non-university-holidays", "AUS", "2026-06-08", "King's Birthday"),
]


class Build(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.days = {r["Date"]: r for r in da.build(ROWS, date(2026, 1, 1))}

    def test_weeks(self):
        d = self.days
        self.assertEqual(d["2026-02-23"]["AcademicWeekLabelAU"], "S1 Orientation")
        self.assertEqual(d["2026-02-23"]["AcademicWeekIndexAU"], 1)
        self.assertEqual(d["2026-03-04"]["AcademicWeekAU"], 1)
        self.assertEqual(d["2026-03-04"]["AcademicWeekIndexAU"], 2)
        self.assertEqual(d["2026-03-04"]["AcademicYearAU"], 2026)
        self.assertEqual(d["2026-04-08"]["AcademicPhaseAU"], "Mid-semester break")
        self.assertEqual(d["2026-04-08"]["AcademicWeekAU"], "")
        self.assertEqual(d["2026-04-15"]["AcademicWeekLabelAU"], "S1 Wk 6")
        self.assertEqual(d["2026-06-03"]["AcademicPhaseAU"], "Swot vac")
        self.assertEqual(d["2026-06-10"]["AcademicWeekLabelAU"], "S1 Exams")
        self.assertEqual(d["2026-07-01"]["AcademicPhaseAU"], "Non-teaching")
        self.assertEqual(d["2026-07-01"]["AcademicPeriodAU"], "")

    def test_flags(self):
        d = self.days
        self.assertIs(d["2026-03-31"]["IsCensusDateAU"], True)
        self.assertIs(d["2026-03-31"]["IsKeyDateAU"], True)
        self.assertIs(d["2026-07-13"]["IsResultsReleaseDateAU"], True)
        self.assertIs(d["2026-07-14"]["IsResultsReleaseDateAU"], False)  # not a Semester 1/2 release
        self.assertEqual(d["2026-03-02"]["KeyDateLabelAU"], "S1 teaching starts")

    def test_closures(self):
        d = self.days
        self.assertIs(d["2026-04-03"]["IsUniversityClosedAU"], True)
        self.assertIs(d["2026-04-07"]["IsUniversityClosedAU"], True)  # Monash holidays calendar
        self.assertIs(d["2026-04-07"]["IsBusinessDayAU"], False)
        self.assertIs(d["2026-06-08"]["IsUniversityClosedAU"], False)  # non-university holiday: open
        self.assertIs(d["2026-06-09"]["IsBusinessDayAU"], True)
        self.assertIs(d["2026-12-24"]["IsUniversityClosedAU"], True)  # shutdown until it reopens
        self.assertIs(d["2026-06-13"]["IsBusinessDayAU"], False)  # Saturday

    def test_unknown_future_is_blank(self):
        last = max(self.days)
        self.assertEqual(last, "2027-01-03")  # the shutdown's last closed day
        self.assertEqual(self.days["2027-01-03"]["IsUniversityClosedAU"], True)
        self.assertEqual(self.days["2026-12-23"]["IsBusinessDayMY"], "")  # no MY dates at all


class Closures(unittest.TestCase):
    def test_bare_closed_runs_until_reopens(self):
        rows = [row(AU, "AUS", "2024-03-01", "Teaching starts: Semester one (S1-01)"),
                row(AU, "AUS", "2024-12-23", "University closed"),
                row(AU, "AUS", "2024-12-25", "University closed: Christmas Day"),
                row(AU, "AUS", "2025-01-02", "University reopens"),
                row(AU, "AUS", "2025-02-03", "Results released: Summer A (SSA-02)"),
                row(AU, "AUS", "2025-05-01", "University closed"),       # no reopening nearby: one day
                row(AU, "AUS", "2025-06-02", "University reopens")]
        d = {r["Date"]: r for r in da.build(rows, date(2024, 12, 1))}
        for day in ("2024-12-23", "2024-12-24", "2024-12-27", "2024-12-30", "2024-12-31", "2025-01-01"):
            self.assertIs(d[day]["IsUniversityClosedAU"], True, day)
            self.assertIs(d[day]["IsBusinessDayAU"], False, day)
        self.assertIs(d["2025-01-02"]["IsBusinessDayAU"], True)
        self.assertIs(d["2025-05-01"]["IsUniversityClosedAU"], True)
        self.assertIs(d["2025-05-02"]["IsUniversityClosedAU"], False)

    def test_holidays_page_runs_past_principal_dates(self):
        sys.path.insert(0, HERE)
        import important_dates_history as h
        html = open(os.path.join(ROOT, "tests/fixtures/monash_holidays_sample.html"), encoding="utf-8").read()
        page = [row("au-holidays", "AUS", r["date"], r["title"]) for r in h.parse_holidays_page(html)]
        d = {r["Date"]: r for r in da.build(ROWS + page, date(2026, 1, 1))}
        self.assertEqual(max(d), "2028-01-04")
        self.assertIs(d["2027-01-26"]["IsBusinessDayAU"], False)      # Australia Day
        self.assertIs(d["2027-03-30"]["IsUniversityClosedAU"], True)  # Easter Tuesday (University only)
        self.assertIs(d["2027-03-08"]["IsBusinessDayAU"], True)       # Labour Day: university open
        self.assertIs(d["2027-01-04"]["IsBusinessDayAU"], True)       # reopens
        self.assertIs(d["2027-12-29"]["IsBusinessDayAU"], False)      # shutdown
        self.assertEqual(d["2027-12-29"]["KeyDateLabelAU"], "Uni closed")
        self.assertEqual(d["2027-03-08"]["AcademicPhaseAU"], "")      # academic columns unknown in 2027
        self.assertEqual(d["2027-03-08"]["IsCensusDateAU"], "")


@unittest.skipUnless(shutil.which("node"), "node not installed")
class MatchesSheet(unittest.TestCase):
    """The Python weeks equal the sheet's Academic_Weeks (dashboard/PrincipalDates.js) on the real history."""

    def test_same_weeks_as_javascript(self):
        import csv
        import principal_dates as pd
        with open(da.CURRENT, newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        items = da.read_items(rows, pd.load_rules())
        with open(os.path.join(ROOT, "principal_dates_rules.json"), encoding="utf-8") as f:
            sheet_main = json.load(f)["main_periods"]
        main = {"AUS": sheet_main["AUS"], "MY": sheet_main["MY"]}
        payload = {"main": main, "items": [
            {"campus": i["campus"], "start": i["start"].isoformat(), "classified": i["n"].classified,
             "phase": i["n"].phase, "periods": i["n"].periods} for i in items]}
        js = json.loads(subprocess.run(["node", "-e", JS, os.path.join(ROOT, "dashboard", "PrincipalDates.js")],
                                       input=json.dumps(payload), capture_output=True, text=True, check=True).stdout)
        py = []
        for campus, pattern in main.items():
            for inst in da.academic_weeks(items, campus, re.compile(pattern)):
                py.append({"campus": campus, "code": inst["code"], "start": inst["start"].isoformat(),
                           "weeks": [[w["start"].isoformat(), w["index"], w["phase"], w["week_no"]] for w in inst["weeks"]]})
        key = lambda x: (x["campus"], x["code"], x["start"])  # noqa: E731
        self.assertGreater(len(py), 10)
        self.assertEqual(sorted(js, key=key), sorted(py, key=key))


JS = r"""
const fs = require('fs');
global.Utilities = { formatDate: d => d.toISOString().slice(0, 10) };
const pd = require(process.argv[1]);
const inp = JSON.parse(fs.readFileSync(0, 'utf8'));
const D = s => { const [y, m, d] = s.split('-').map(Number); return new Date(y, m - 1, d); };
const K = d => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
const items = inp.items.map(it => ({ campus: it.campus, start: D(it.start), n: { classified: it.classified, phase: it.phase, periods: it.periods } }));
const rules = { mainPeriods: {} };
Object.entries(inp.main).forEach(([c, re]) => { rules.mainPeriods[c] = new RegExp(re); });
process.stdout.write(JSON.stringify(pd.pdAcademicWeeks_(items, rules).map(i => ({ campus: i.campus, code: i.code, start: K(i.start),
  weeks: i.weeks.map(w => [K(w.start), w.index, w.phase, w.weekNo === '' ? null : w.weekNo]) }))));
"""

if __name__ == "__main__":
    unittest.main()
