import os, sys, unittest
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
        return h.upsert(hist, FEED, evs, today)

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

    def test_seed_adoption_uses_normalised_titles(self):
        seed = [{"key": "t|seed-1|", "feed": "t", "uid": "seed-1", "instance": "", "campus": "AUS", "category": "Principal date",
                 "start": "2026-06-02", "end_incl": "2026-06-02", "all_day": "1", "title": "Course transfer preferences close: Semester 2 (S2-01)",
                 "description": "", "status": "confirmed", "first_seen": "seed", "last_seen": "seed", "removed_on": "", "source": "seed"}]
        ev = [{"uid": "page-1", "instance": "", "start": "2026-06-02", "end_incl": "2026-06-02", "all_day": "1", "status": "confirmed",
               "description": "", "title": "Course transfers: Change of preference deadline at 11.59pm (Melbourne time) for semester two (S2-01)"}]
        hist, _, st = h.upsert(seed, {"id": "t", "campus": "AUS", "category": "Principal date"}, ev, date(2026, 6, 1))
        self.assertEqual(len(hist), 1)
        self.assertEqual(hist[0]["uid"], "page-1")


class Own(unittest.TestCase):
    def test_validate(self):
        ok = {"start": "2026-12-01", "end_incl": "", "title": "Network outage", "kind": "outage", "campus": "ALL", "impact": "", "status": "proposed"}
        self.assertEqual(h.validate_own([ok]), [])
        bad = dict(ok, start="01/12/2026", kind="party")
        self.assertEqual(len(h.validate_own([bad])), 2)


if __name__ == "__main__":
    unittest.main()
