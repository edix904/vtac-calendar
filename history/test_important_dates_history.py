import os, sys, tempfile, unittest
from unittest import mock
from datetime import date
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import important_dates_history as h

ICS = b"""BEGIN:VCALENDAR
VERSION:2.0
PRODID:-//test//EN
BEGIN:VEVENT
UID:a1@test
DTSTART;VALUE=DATE:20260105
DTEND;VALUE=DATE:20260106
SUMMARY:University reopens
END:VEVENT
BEGIN:VEVENT
UID:a2@test
DTSTART;VALUE=DATE:20260302
DTEND;VALUE=DATE:20260307
SUMMARY:Week 1
END:VEVENT
BEGIN:VEVENT
UID:a3@test
DTSTART;VALUE=DATE:20260401
DTEND;VALUE=DATE:20260402
RRULE:FREQ=MONTHLY;COUNT=3
SUMMARY:Pay day
END:VEVENT
END:VCALENDAR
"""
FEED = {"id": "t", "campus": "AUS", "category": "Principal date"}
TODAY = date(2026, 1, 1)


class Ics(unittest.TestCase):
    def test_parse(self):
        ev = {e["title"] + e["start"]: e for e in h.parse_ics(ICS, date(2026, 1, 1), date(2026, 12, 31))}
        self.assertEqual(ev["University reopens2026-01-05"]["end_incl"], "2026-01-05")
        self.assertEqual(ev["Week 12026-03-02"]["end_incl"], "2026-03-06")     # exclusive DTEND
        pay = [e for e in ev.values() if e["title"] == "Pay day"]
        self.assertEqual(len(pay), 3)
        self.assertTrue(all(e["instance"] for e in pay))


class Upsert(unittest.TestCase):
    def run_once(self, hist, ics, today):
        evs = h.parse_ics(ics, date(2026, 1, 1), date(2026, 12, 31))
        return h.upsert(hist, FEED, evs, today)[:3]

    def test_add_change_remove(self):
        hist, ch, st = self.run_once([], ICS, TODAY)
        self.assertEqual(st["added"], 5)
        changed = ICS.replace(b"Week 1", b"Week 1 (moved)")
        hist, ch, st = self.run_once(hist, changed, date(2026, 1, 2))
        self.assertEqual([c["field"] for c in ch], ["title"])
        self.assertEqual(st["added"], 0)
        # a future event drops out of the feed: kept, marked removed
        shorter = ICS.replace(b"BEGIN:VEVENT\nUID:a1@test\nDTSTART;VALUE=DATE:20260105\nDTEND;VALUE=DATE:20260106\nSUMMARY:University reopens\nEND:VEVENT\n", b"")
        hist, ch, st = self.run_once(hist, shorter, date(2026, 1, 3))
        gone = [r for r in hist if r["removed_on"]]
        self.assertEqual([r["title"] for r in gone], ["University reopens"])
        self.assertEqual(len(hist), 5)

    def test_past_events_are_not_removed(self):
        hist, _, _ = self.run_once([], ICS, TODAY)
        shorter = ICS.replace(b"BEGIN:VEVENT\nUID:a1@test\nDTSTART;VALUE=DATE:20260105\nDTEND;VALUE=DATE:20260106\nSUMMARY:University reopens\nEND:VEVENT\n", b"")
        hist, _, st = self.run_once(hist, shorter, date(2026, 6, 1))
        self.assertEqual(st["removed"], 0)

    def test_shrink_guard(self):
        hist, _, _ = self.run_once([], ICS, TODAY)
        tiny = b"BEGIN:VCALENDAR\nVERSION:2.0\nPRODID:x\nBEGIN:VEVENT\nUID:z\nDTSTART;VALUE=DATE:20260901\nSUMMARY:Only\nEND:VEVENT\nEND:VCALENDAR\n"
        with self.assertRaises(ValueError):
            self.run_once(hist, tiny, TODAY)

    def test_seed_is_adopted(self):
        seed = [{"key": "t|seed-1|", "feed": "t", "uid": "seed-1", "instance": "", "campus": "AUS", "category": "Principal date",
                 "start": "2026-01-05", "end_incl": "2026-01-05", "all_day": "1", "title": "University reopens", "description": "",
                 "status": "confirmed", "first_seen": "seed", "last_seen": "seed", "removed_on": "", "source": "seed"}]
        hist, _, st = self.run_once(seed, ICS, TODAY)
        self.assertEqual(len([r for r in hist if r["title"] == "University reopens"]), 1)
        r = [r for r in hist if r["title"] == "University reopens"][0]
        self.assertEqual((r["uid"], r["first_seen"], r["last_seen"]), ("a1@test", "seed", "2026-01-01"))


class AuPage(unittest.TestCase):
    def rows(self):
        html = open(os.path.join(os.path.dirname(h.HERE), "tests/fixtures/au_principal_dates_sample.html"), encoding="utf-8").read()
        return h.parse_au_page(html)

    def test_parse(self):
        rows = self.rows()
        self.assertEqual(rows[0], {"date": "2026-01-01", "title": "University closed: New Year's Day"})
        self.assertEqual(rows[-1]["date"], "2026-03-02")

    def test_layout_change_fails_loudly(self):
        with self.assertRaises(ValueError):
            h.parse_au_page("<html><table></table></html>")

    def test_compare(self):
        rows = self.rows() * 20      # satisfy the minimum-rows guard
        base = {"feed": "au-principal-dates-ics", "removed_on": "", "last_seen": "2026-01-01"}
        hist = [dict(base, start="2026-01-01", end_incl="2026-01-01", title="University closed: New Year's Day", key="k1"),
                dict(base, start="2026-02-10", end_incl="2026-02-10", title="Extra ICS only item", key="k2")]
        kinds = {(c["kind"]) for c in h.compare_au(rows, hist, date(2026, 1, 1))}
        self.assertIn("on page, missing from ICS", kinds)
        self.assertIn("in ICS, missing from page", kinds)
        self.assertIn("coverage", kinds)


class PageFeed(unittest.TestCase):
    def test_page_events(self):
        path = os.path.join(os.path.dirname(h.HERE), "tests/fixtures/au_principal_dates_sample.html")
        with self.assertRaises(ValueError):       # the sample has fewer than 50 rows
            h.fetch_page_events({"url": "x"}, path)

    def test_holidays_page(self):
        path = os.path.join(os.path.dirname(h.HERE), "tests/fixtures/monash_holidays_sample.html")
        rows = h.parse_holidays_page(open(path, encoding="utf-8").read())
        by = {(r["date"], r["title"]) for r in rows}
        self.assertIn(("2026-12-24", "University closed"), by)
        self.assertIn(("2027-01-01", "University closed: New Year's Day"), by)    # in both tables, once
        self.assertIn(("2027-01-04", "University reopens"), by)
        self.assertIn(("2027-03-30", "University closed: Easter Tuesday (University only)"), by)
        self.assertIn(("2028-01-03", "University closed: New Year's Day (replacement holiday)"), by)
        self.assertNotIn("2027-03-05", {r["date"] for r in rows})                 # table under another heading
        self.assertFalse(any("Grand Final" in r["title"] for r in rows))          # TBC
        self.assertEqual(len(rows), len(by))
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(h, "HERE", tmp):
            events = h.fetch_page_events({"url": "x", "id": "au-holidays", "parser": "holidays"}, path)
            self.assertTrue(os.path.exists(os.path.join(tmp, "pages", "au-holidays.txt")))
        self.assertEqual(len({e["uid"] for e in events}), len(events))            # each year's day its own row

    def test_seed_adoption_uses_normalised_titles(self):
        seed = [{"key": "t|seed-1|", "feed": "t", "uid": "seed-1", "instance": "", "campus": "AUS", "category": "Principal date",
                 "start": "2026-06-02", "end_incl": "2026-06-02", "all_day": "1", "title": "Course transfer preferences close: Semester 2 (S2-01)",
                 "description": "", "status": "confirmed", "first_seen": "seed", "last_seen": "seed", "removed_on": "", "source": "seed"}]
        ev = [{"uid": "page-1", "instance": "", "start": "2026-06-02", "end_incl": "2026-06-02", "all_day": "1", "status": "confirmed",
               "description": "", "title": "Course transfers: Change of preference deadline at 11.59pm (Melbourne time) for semester two (S2-01)"}]
        hist, _, st, _ = h.upsert(seed, {"id": "t", "campus": "AUS", "category": "Principal date"}, ev, date(2026, 6, 1))
        self.assertEqual(len(hist), 1)
        self.assertEqual(hist[0]["uid"], "page-1")


def ev(uid, start, title):
    return {"uid": uid, "instance": "", "start": start, "end_incl": start, "all_day": "1", "title": title, "description": "", "status": "confirmed"}


class Review(unittest.TestCase):
    F = {"id": "t", "campus": "AUS", "category": "Principal date"}

    def seed_live(self, today=date(2026, 12, 1)):
        hist, _, _, _ = h.upsert([], self.F, [ev("a", "2026-12-20", "Results released: Semester 2 (S2-01)"), ev("b", "2026-12-22", "Census date: Summer A (SSA-02)")], today)
        return hist

    def test_same_uid_moved_date_updates_in_place(self):
        hist = self.seed_live()
        hist, ch, st, rv = h.upsert(hist, self.F, [ev("a", "2026-12-23", "Results released: Semester 2 (S2-01)"), ev("b", "2026-12-22", "Census date: Summer A (SSA-02)")], date(2026, 12, 2))
        self.assertEqual(len(hist), 2)
        self.assertEqual([(r["kind"], r["old"], r["new"]) for r in rv], [("moved", "2026-12-20", "2026-12-23")])
        self.assertEqual([r["start"] for r in hist if r["uid"] == "a"], ["2026-12-23"])

    def test_vanish_and_appear_with_same_title_is_one_move(self):
        hist = self.seed_live()
        hist, ch, st, rv = h.upsert(hist, self.F, [ev("z", "2026-12-23", "Results released: Semester 2 (S2-01)"), ev("b", "2026-12-22", "Census date: Summer A (SSA-02)")], date(2026, 12, 2))
        self.assertEqual(len(hist), 2)
        self.assertEqual([r["kind"] for r in rv], ["moved"])
        self.assertFalse([r for r in hist if r["removed_on"]])

    def test_rekeyed_feed_is_silent(self):
        hist = self.seed_live()
        hist, ch, st, rv = h.upsert(hist, self.F, [ev("a2", "2026-12-20", "Results released: Semester 2 (S2-01)"), ev("b2", "2026-12-22", "Census date: Summer A (SSA-02)")], date(2026, 12, 2))
        self.assertEqual((len(hist), rv, ch), (2, [], []))
        self.assertEqual(sorted(r["uid"] for r in hist), ["a2", "b2"])
        self.assertFalse([r for r in hist if r["removed_on"]])

    def test_removed_and_added_are_review_items(self):
        hist = self.seed_live()
        hist, ch, st, rv = h.upsert(hist, self.F, [ev("b", "2026-12-22", "Census date: Summer A (SSA-02)"), ev("n", "2027-01-05", "University reopens")], date(2026, 12, 2))
        self.assertEqual(sorted(r["kind"] for r in rv), ["added", "removed"])
        self.assertEqual([r["removed_on"] for r in hist if r["uid"] == "a"], ["2026-12-02"])

    def test_current_table_drops_removed_and_decided(self):
        hist = self.seed_live()
        hist[0]["removed_on"] = "2026-12-02"
        import tempfile
        d = tempfile.mkdtemp()
        old = (h.REVIEW, h.DECISIONS, h.CURRENT)
        h.REVIEW, h.DECISIONS, h.CURRENT = (os.path.join(d, n) for n in ("r.csv", "d.csv", "c.csv"))
        try:
            h.write_csv(h.REVIEW, h.REVIEW_COLS, [{"item_id": "x1", "key": hist[1]["key"]}])
            h.write_csv(h.DECISIONS, h.DECISION_COLS, [{"item_id": "x1", "decision": "drop"}])
            self.assertEqual(h.write_current(hist), 0)
        finally:
            h.REVIEW, h.DECISIONS, h.CURRENT = old


class PageYears(unittest.TestCase):
    F = {"id": "au-principal-dates", "campus": "AUS", "category": "Principal date", "type": "page"}

    def events(self, *rows):
        html = "".join(f'<tr data-date-year="{d[:4]}" data-date-month="{int(d[5:7])}"><th>m</th></tr>'
                       f"<tr><td>{int(d[8:])}</td><td>{t}</td></tr>" for d, t in rows)
        filler = '<tr data-date-year="2027" data-date-month="1"><th>m</th></tr>' + "".join(f"<tr><td>1</td><td>Filler {i}</td></tr>" for i in range(50))
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(h, "HERE", tmp):
            path = os.path.join(tmp, "p.html")
            with open(path, "w", encoding="utf-8") as f:
                f.write(f'<table id="datesTable">{html}{filler}</table>')
            return [e for e in h.fetch_page_events(self.F, path) if not e["title"].startswith("Filler")]

    def test_next_year_keeps_last_year(self):
        old = self.events(("2026-03-02", "University reopens"), ("2026-12-25", "University closed: Christmas Day"))
        hist, _, _, _ = h.upsert([], self.F, old, date(2026, 12, 1))
        new = self.events(("2027-03-02", "University reopens"), ("2027-12-25", "University closed: Christmas Day"))
        hist, ch, st, _ = h.upsert(hist, self.F, new, date(2026, 12, 20))
        self.assertEqual(ch, [])
        self.assertEqual(st["removed"], 0)
        self.assertEqual(sorted(r["start"] for r in hist), ["2026-03-02", "2026-12-25", "2027-03-02", "2027-12-25"])

    def test_move_within_a_year_updates_the_row(self):
        hist, _, _, _ = h.upsert([], self.F, self.events(("2027-03-02", "University reopens")), date(2026, 12, 20))
        hist, _, _, rv = h.upsert(hist, self.F, self.events(("2027-03-04", "University reopens")), date(2026, 12, 21))
        self.assertEqual([r["start"] for r in hist], ["2027-03-04"])
        self.assertEqual([r["kind"] for r in rv], ["moved"])

    def test_seed_matching_does_not_take_a_listed_row(self):
        a, b = "Census date: Semester 2 (S2-01)", "Census date: Term 3 (T3-57)"
        first = self.events(("2027-07-28", a))
        hist, _, _, _ = h.upsert([], self.F, first, date(2026, 12, 20))
        hist[0]["first_seen"] = "seed"
        hist, _, _, _ = h.upsert(hist, self.F, self.events(("2027-07-28", b), ("2027-07-28", a)), date(2026, 12, 21))
        self.assertEqual(sorted(r["title"] for r in hist), [a, b])


class Own(unittest.TestCase):
    def test_validate(self):
        ok = {"start": "2026-12-01", "end_incl": "", "title": "Network outage", "kind": "outage", "campus": "ALL", "impact": "", "status": "proposed"}
        self.assertEqual(h.validate_own([ok]), [])
        bad = dict(ok, start="01/12/2026", kind="party")
        self.assertEqual(len(h.validate_own([bad])), 2)


class CompareAuDisabled(unittest.TestCase):
    def test_cmd_compare_au_skips_when_ics_disabled(self):
        cfg = {"feeds": [{"id": "au-principal-dates-ics", "disabled": "HTTP 503"}]}
        with mock.patch.object(h, "load_config", return_value=cfg):
            self.assertEqual(h.cmd_compare_au(None), 0)

    def test_compare_au_still_raises_without_ics_rows(self):
        rows = [{"date": "2027-01-26", "title": f"Row {i}"} for i in range(60)]
        with self.assertRaises(ValueError):
            h.compare_au(rows, [], date(2027, 1, 1))


if __name__ == "__main__":
    unittest.main()
